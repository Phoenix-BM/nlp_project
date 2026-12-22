"""Full-content, locally contextualized BERTScore adaptation for BERT encoders.

Windows include two inserted special tokens. Adjacent overlapping windows split
ownership at the midpoint of their overlap: every original token is retained
exactly once. Matching is global across documents, not between paired windows.
This is not the unmodified bert-score metric; see WINDOWED_BERTSCORE.md.
"""

from __future__ import annotations

from dataclasses import dataclass
from importlib.metadata import version
from typing import Any

import torch
import torch.nn.functional as F


@dataclass(frozen=True)
class Window:
    start: int
    end: int
    keep_start: int
    keep_end: int


def plan_windows(token_count: int, capacity: int, overlap: int) -> list[Window]:
    """Return half-open global token ranges, including disjoint ownership ranges."""
    if token_count < 1:
        raise ValueError("Documents must contain at least one content token.")
    if capacity < 1 or not 0 <= overlap < capacity:
        raise ValueError("Require capacity > 0 and 0 <= overlap < capacity.")
    spans = []
    start = 0
    while True:
        end = min(start + capacity, token_count)
        spans.append((start, end))
        if end == token_count:
            break
        start += capacity - overlap
    windows = []
    for i, (start, end) in enumerate(spans):
        left = 0 if i == 0 else (spans[i - 1][1] + start) // 2
        right = token_count if i + 1 == len(spans) else (end + spans[i + 1][0]) // 2
        windows.append(Window(start, end, left, right))
    # Check the actual ownership partition, not just the total token count.
    cursor = 0
    for w in windows:
        if not (w.start <= w.keep_start == cursor < w.keep_end <= w.end):
            raise RuntimeError("Window ownership has a gap, duplicate, or invalid range.")
        cursor = w.keep_end
    if cursor != token_count:
        raise RuntimeError("Window ownership does not cover the complete document.")
    return windows


@dataclass
class EncodedDocument:
    embeddings: torch.Tensor
    token_ids: list[int]
    windows: list[Window]
    boundary_embeddings: torch.Tensor

    def audit(self) -> dict[str, Any]:
        return {
            "content_tokens": len(self.token_ids),
            "retained_tokens": self.embeddings.shape[0],
            "encoded_content_tokens_with_overlap": sum(w.end - w.start for w in self.windows),
            "window_count": len(self.windows),
            "truncated_tokens": 0,
            "boundary_matching_tokens": self.boundary_embeddings.shape[0],
            "windows": [vars(w) for w in self.windows],
        }


def global_cosine_prf(
    candidate: torch.Tensor, reference: torch.Tensor, block_size: int = 1024,
    *, candidate_boundary: torch.Tensor | None = None,
    reference_boundary: torch.Tensor | None = None,
) -> tuple[float, float, float]:
    """Global matching with optional zero-weight boundary matching targets.

    Upstream BERTScore lets content match CLS/SEP but gives CLS/SEP zero averaging
    weight. Keep that convention, using only one boundary pair per document.
    """
    if block_size < 1:
        raise ValueError("Matching block size must be positive.")
    if (candidate.ndim != 2 or reference.ndim != 2 or not len(candidate)
            or not len(reference) or candidate.shape[1] != reference.shape[1]):
        raise ValueError("Expected nonempty token-by-feature matrices of equal feature width.")
    if candidate.device != reference.device:
        raise ValueError("Candidate and reference embeddings must use the same device.")
    if not torch.isfinite(candidate).all() or not torch.isfinite(reference).all():
        raise ValueError("Embeddings must be finite.")
    candidate_count, reference_count = len(candidate), len(reference)
    for content, boundary in [(candidate, candidate_boundary), (reference, reference_boundary)]:
        if boundary is not None and (boundary.ndim != 2 or boundary.shape[1] != content.shape[1]
                                     or boundary.device != content.device or not torch.isfinite(boundary).all()):
            raise ValueError("Invalid boundary embedding matrix.")
    with torch.inference_mode():
        if candidate_boundary is not None:
            candidate = torch.cat((candidate, candidate_boundary))
        if reference_boundary is not None:
            reference = torch.cat((reference, reference_boundary))
        candidate = F.normalize(candidate.float(), dim=-1)
        reference = F.normalize(reference.float(), dim=-1)
        pmax = torch.full((len(candidate),), -torch.inf, device=candidate.device)
        rmax = torch.full((len(reference),), -torch.inf, device=reference.device)
        for i in range(0, len(candidate), block_size):
            c = candidate[i:i + block_size]
            for j in range(0, len(reference), block_size):
                r = reference[j:j + block_size]
                similarities = c @ r.T
                pmax[i:i + len(c)] = torch.maximum(pmax[i:i + len(c)], similarities.amax(dim=1))
                rmax[j:j + len(r)] = torch.maximum(rmax[j:j + len(r)], similarities.amax(dim=0))
        precision = pmax[:candidate_count].mean().item()
        recall = rmax[:reference_count].mean().item()
        denominator = precision + recall
        f1 = 2 * precision * recall / denominator if denominator else 0.0
    return precision, recall, f1


class WindowedBERTScorer:
    def __init__(
        self, model_type: str, *, num_layers: int = 12, window_size: int = 512,
        overlap: int = 64, batch_size: int = 4, match_block_size: int = 1024,
        device: str = "cpu", local_files_only: bool = False,
    ):
        from transformers import AutoConfig, AutoModel, AutoTokenizer

        if batch_size < 1 or match_block_size < 1:
            raise ValueError("Batch size and matching block size must be positive.")
        plan_windows(1, window_size - 2, overlap)
        config = AutoConfig.from_pretrained(model_type, local_files_only=local_files_only)
        if config.model_type != "bert":
            raise ValueError("This implementation is validated only for BERT encoders.")
        if not 1 <= num_layers <= config.num_hidden_layers:
            raise ValueError("num_layers is outside the encoder's layer range.")
        self.tokenizer = AutoTokenizer.from_pretrained(
            model_type, use_fast=False, local_files_only=local_files_only
        )
        self.model_limit = min(config.max_position_embeddings, self.tokenizer.model_max_length)
        if window_size > self.model_limit:
            raise ValueError(f"Window size {window_size} exceeds model/tokenizer limit {self.model_limit}.")
        # BERT's [CLS] content [SEP] layout avoids version-dependent tokenizer
        # preparation APIs. Verify the layout before manually assembling windows.
        probe = self.tokenizer.encode("validation", add_special_tokens=False, truncation=False)
        self.cls_id, self.sep_id = self.tokenizer.cls_token_id, self.tokenizer.sep_token_id
        if (self.cls_id is None or self.sep_id is None or self.tokenizer.pad_token_id is None
                or self.tokenizer.encode("validation", add_special_tokens=True, truncation=False)
                != [self.cls_id, *probe, self.sep_id]):
            raise ValueError("Expected BERT's [CLS] content [SEP] input layout.")
        self.model = AutoModel.from_pretrained(model_type, local_files_only=local_files_only)
        # Same layer selection as the previous bert_score(..., num_layers=12).
        self.model.encoder.layer = torch.nn.ModuleList(self.model.encoder.layer[:num_layers])
        self.model.eval().to(device)
        self.model_type, self.num_layers, self.device = model_type, num_layers, device
        self.window_size, self.overlap = window_size, overlap
        self.batch_size, self.match_block_size = batch_size, match_block_size

    def tokenize(self, text: str) -> list[int]:
        if not text.strip():
            raise ValueError("Cannot score an empty document.")
        # max_length here prevents a misleading warning about feeding the entire
        # long sequence to BERT. It does NOT truncate: truncation is disabled.
        ids = self.tokenizer.encode(
            text.strip(), add_special_tokens=False, truncation=False, max_length=2**31 - 1
        )
        if not ids:
            raise ValueError("Document has no content tokens after tokenization.")
        return ids

    def encode(self, text: str) -> EncodedDocument:
        ids = self.tokenize(text)
        windows = plan_windows(len(ids), self.window_size - 2, self.overlap)
        retained = []
        boundaries = []
        with torch.inference_mode():
            for offset in range(0, len(windows), self.batch_size):
                batch = windows[offset:offset + self.batch_size]
                sequences = [[self.cls_id, *ids[w.start:w.end], self.sep_id] for w in batch]
                width = max(map(len, sequences))
                inputs = torch.full(
                    (len(batch), width), self.tokenizer.pad_token_id,
                    dtype=torch.long, device=self.device,
                )
                mask = torch.zeros_like(inputs)
                for i, seq in enumerate(sequences):
                    inputs[i, :len(seq)] = torch.tensor(seq, dtype=torch.long, device=self.device)
                    mask[i, :len(seq)] = 1
                hidden = self.model(inputs, attention_mask=mask, output_hidden_states=False)[0]
                for i, w in enumerate(batch):
                    # Offset 1 skips inserted CLS. Ownership ranges never include
                    # inserted SEP or padding. Every original position occurs once.
                    left, right = 1 + w.keep_start - w.start, 1 + w.keep_end - w.start
                    retained.append(hidden[i, left:right].float().cpu().clone())
                    if offset + i == 0:
                        boundaries.append(hidden[i, 0].float().cpu().clone())
                    if offset + i == len(windows) - 1:
                        boundaries.append(hidden[i, w.end - w.start + 1].float().cpu().clone())
                del hidden
        embeddings = torch.cat(retained)
        if embeddings.shape[0] != len(ids):
            raise RuntimeError("Retained embedding count differs from original token count.")
        return EncodedDocument(embeddings, ids, windows, torch.stack(boundaries))

    def score_encoded(self, candidate: EncodedDocument, reference: EncodedDocument) -> dict[str, Any]:
        precision, recall, f1 = global_cosine_prf(
            candidate.embeddings, reference.embeddings, self.match_block_size,
            candidate_boundary=candidate.boundary_embeddings,
            reference_boundary=reference.boundary_embeddings,
        )
        return {
            "bertscore_precision": precision,
            "bertscore_recall": recall,
            "bertscore_f1": f1,
            "bertscore_metadata": {
                "method": "windowed_bertscore_v1",
                "model": self.model_type,
                "num_layers": self.num_layers,
                "window_size_including_special_tokens": self.window_size,
                "overlap_content_tokens": self.overlap,
                "ownership": "adjacent_overlap_midpoint_left_floor",
                "matching": "global_bidirectional_greedy_cosine",
                "inserted_special_tokens": "first_window_CLS_and_last_window_SEP_match_targets_only_zero_average_weight",
                "idf": False,
                "rescale_with_baseline": False,
                "tokenizer_class": type(self.tokenizer).__name__,
                "tokenizer_is_fast": self.tokenizer.is_fast,
                "encoding_device": self.device,
                "matching_device": "cpu",
                "encoding_batch_size": self.batch_size,
                "matching_block_size": self.match_block_size,
                "versions": {name: version(name) for name in ("torch", "transformers", "bert-score")},
                "candidate": candidate.audit(),
                "reference": reference.audit(),
            },
        }

    def score(self, candidate: str, reference: str) -> dict[str, Any]:
        return self.score_encoded(self.encode(candidate), self.encode(reference))
