#!/usr/bin/env python3
"""Compare two Markdown documents with lexical and semantic metrics.

Install the required packages once:
    python -m pip install rouge-score bert-score sentence-transformers torch

Example:
    python document_similarity.py docs/a.md docs/b.md
    python document_similarity.py docs/a.md docs/b.md --bertscore-only --output-json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from project_paths import project_path, use_project_root


LOCAL_BERT_MODEL_DIR = (
    Path(__file__).resolve().parent / ".model-cache" / "bert-base-multilingual-cased"
)


class MultilingualTokenizer:
    """Tokenize CJK text at character level and Latin text at word level for ROUGE."""

    def tokenize(self, text: str) -> list[str]:
        return re.findall(r"[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af]|[a-z0-9]+", text.lower())


def markdown_to_text(markdown: str) -> str:
    """Remove common Markdown syntax while retaining the document's text."""
    markdown = re.sub(r"^---\s*$.*?^---\s*$", "", markdown, flags=re.MULTILINE | re.DOTALL)
    markdown = re.sub(r"!\[([^]]*)\]\([^)]*\)", r"\1", markdown)
    markdown = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", markdown)
    markdown = re.sub(r"`([^`]+)`", r"\1", markdown)
    markdown = re.sub(r"^\s{0,3}#{1,6}\s+", "", markdown, flags=re.MULTILINE)
    markdown = re.sub(r"^\s{0,3}[-*+]\s+", "", markdown, flags=re.MULTILINE)
    markdown = re.sub(r"^\s{0,3}\d+[.)]\s+", "", markdown, flags=re.MULTILINE)
    markdown = re.sub(r"[*_~]", "", markdown)
    return re.sub(r"\s+", " ", markdown).strip()


def read_markdown(path_string: str) -> str:
    path = Path(path_string)
    if path.suffix.lower() != ".md":
        raise ValueError(f"Only Markdown (.md) files are accepted: {path}")
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")

    text = markdown_to_text(path.read_text(encoding="utf-8"))
    if not text:
        raise ValueError(f"Markdown file is empty after text extraction: {path}")
    return text


def calculate_similarity(
    document_a: str, document_b: str, *, bertscore_only: bool = False,
    bert_method: str = "windowed", bert_window_size: int = 512,
    bert_overlap: int = 64, bert_batch_size: int = 4,
    bert_match_block_size: int = 1024, bert_device: str = "cpu",
) -> dict[str, Any]:
    """Compare A with B; full-content windowed BERTScore is the default.

    The legacy option reproduces the original truncating metric. JSON includes
    method metadata so results from different methods can be distinguished.
    """
    if bert_method not in {"windowed", "legacy"}:
        raise ValueError(f"Unknown BERTScore method: {bert_method}")
    try:
        from bert_score import score as bertscore
        if not bertscore_only:
            from rouge_score import rouge_scorer
            from sentence_transformers import SentenceTransformer
    except ImportError as error:
        dependencies = (
            "bert-score torch"
            if bertscore_only
            else "rouge-score bert-score sentence-transformers torch"
        )
        raise RuntimeError(
            f"Missing dependency. Install with: python -m pip install {dependencies}"
        ) from error

    # Prefer the checked local cache so batch evaluation does not need to download a model.
    bert_model = (
        str(LOCAL_BERT_MODEL_DIR)
        if LOCAL_BERT_MODEL_DIR.is_dir()
        else "bert-base-multilingual-cased"
    )
    if bert_method == "windowed":
        if __package__:
            from .windowed_bertscore import WindowedBERTScorer
        else:
            from windowed_bertscore import WindowedBERTScorer
        scorer = WindowedBERTScorer(
            bert_model, num_layers=12, window_size=bert_window_size,
            overlap=bert_overlap, batch_size=bert_batch_size,
            match_block_size=bert_match_block_size, device=bert_device,
            local_files_only=LOCAL_BERT_MODEL_DIR.is_dir(),
        )
        bert_scores = scorer.score(document_a, document_b)
    else:
        bert_precision, bert_recall, bert_f1 = bertscore(
            [document_a], [document_b], model_type=bert_model,
            num_layers=12, verbose=False, device=bert_device,
        )
        bert_scores = {
            "bertscore_precision": float(bert_precision[0]),
            "bertscore_recall": float(bert_recall[0]),
            "bertscore_f1": float(bert_f1[0]),
            "bertscore_metadata": {
                "method": "legacy_truncated_bertscore", "model": bert_model,
                "num_layers": 12, "idf": False, "rescale_with_baseline": False,
            },
        }

    if LOCAL_BERT_MODEL_DIR.is_dir():
        bert_scores["bertscore_metadata"]["model"] = str(project_path(LOCAL_BERT_MODEL_DIR))

    if bertscore_only:
        return bert_scores

    # ROUGE takes (target, prediction); F1 is symmetric for the score reported here.
    rouge_l_f1 = rouge_scorer.RougeScorer(
        ["rougeL"], tokenizer=MultilingualTokenizer()
    ).score(document_a, document_b)["rougeL"].fmeasure
    embedding_model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
    embeddings = embedding_model.encode(
        [document_a, document_b], normalize_embeddings=True, convert_to_numpy=True
    )
    return {
        "rouge_l_f1": float(rouge_l_f1),
        **bert_scores,
        "embedding_cosine": float(embeddings[0] @ embeddings[1]),
    }


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Calculate ROUGE-L, BERTScore, and embedding cosine similarity for two .md files."
    )
    parser.add_argument("document_a", help="Path to the candidate Markdown document")
    parser.add_argument("document_b", help="Path to the reference Markdown document")
    parser.add_argument("--output-json", action="store_true", help="Print a JSON result")
    parser.add_argument(
        "--bertscore-only",
        action="store_true",
        help="Calculate only BERTScore precision, recall, and F1; skip other metrics.",
    )
    parser.add_argument("--output-path", type=project_path, help="Optional JSON output file path")
    parser.add_argument("--bert-method", choices=["windowed", "legacy"], default="windowed",
                        help="Default: full-content windowed adaptation; legacy truncates long inputs.")
    parser.add_argument("--bert-window-size", type=int, default=512,
                        help="Window size including CLS/SEP (default: 512).")
    parser.add_argument("--bert-overlap", type=int, default=64,
                        help="Adjacent-window overlap in content tokens (default: 64).")
    parser.add_argument("--bert-batch-size", type=int, default=4)
    parser.add_argument("--bert-match-block-size", type=int, default=1024)
    parser.add_argument("--bert-device", default="cpu", help="Encoding device (default: cpu).")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    use_project_root()
    args = parse_args(argv)
    try:
        scores = calculate_similarity(
            read_markdown(args.document_a),
            read_markdown(args.document_b),
            bertscore_only=args.bertscore_only,
            bert_method=args.bert_method, bert_window_size=args.bert_window_size,
            bert_overlap=args.bert_overlap, bert_batch_size=args.bert_batch_size,
            bert_match_block_size=args.bert_match_block_size, bert_device=args.bert_device,
        )
    except (OSError, ValueError, RuntimeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    if args.output_path:
        args.output_path.parent.mkdir(parents=True, exist_ok=True)
        args.output_path.write_text(
            json.dumps(scores, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    if args.output_json:
        print(json.dumps(scores, ensure_ascii=False, indent=2))
    elif not args.output_path:
        if not args.bertscore_only:
            print(f"ROUGE-L (F1):       {scores['rouge_l_f1']:.4f}")
        print(f"BERTScore method: {scores['bertscore_metadata']['method']}")
        print(f"BERTScore-Precision: {scores['bertscore_precision']:.4f}")
        print(f"BERTScore-Recall:    {scores['bertscore_recall']:.4f}")
        print(f"BERTScore-F1:        {scores['bertscore_f1']:.4f}")
        if not args.bertscore_only:
            print(f"Embedding Cosine:   {scores['embedding_cosine']:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
