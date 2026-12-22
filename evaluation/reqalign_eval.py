#!/usr/bin/env python3
"""Evaluate ReqAlign in an existing PRD with an OpenAI-compatible Chat API.

One Chat Completions request is issued per requirement set: the request carries that
parent requirement together with its full ``atomic`` array and the complete PRD
document.  The final ``check_reqalign.json`` is assembled by this script, so the model
can never rewrite, reorder, or drop the ground-truth requirements.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from project_paths import project_path, use_project_root

from openai import OpenAI


SYSTEM_PROMPT = (
    "You are a meticulous requirements-coverage evaluator. "
    "You compare atomic requirements against a generated PRD document and reply "
    "with exactly one valid JSON object and nothing else."
)

PROMPT_TEMPLATE = """You are evaluating whether each atomic requirement is covered in a generated PRD document.

You will be given:
1. One JSON object containing a parent requirement and an array of atomic sub-requirements.
2. A generated PRD document in Markdown format.

For each atomic requirement, determine its coverage status using exactly one of the following labels:

- `\"fully_covered\"`: The PRD explicitly states the requirement or contains a semantically equivalent statement with substantially the same meaning.
- `\"missing\"`: The PRD does not explicitly state the requirement. Do not mark as covered based on hints, implications, or reasoning from other parts of the document.
- `\"violated\"`: The PRD explicitly contradicts the requirement or specifies behavior incompatible with it.

Evaluation rules:
- Prefer direct textual evidence when available. Semantic equivalence is sufficient for `\"fully_covered\"`; exact wording is not required. For `\"fully_covered\"` and `\"violated\"`, quote the closest supporting or conflicting text from the PRD as evidence. Do not use `\"partially_covered\"` or any label other than the three listed above.
- The `coverage` array must contain exactly one evaluation object for each item in the corresponding `atomic` array, in the same order.
- Use only these labels: `fully_covered`, `missing`, or `violated`.
- Set `score` to `1.0` for `fully_covered` and `0.0` for `missing` and `-1.0` for `violated`.
- For `fully_covered` or `violated`, `evidence` must be a verbatim quote from the PRD.
- For `missing`, set `evidence` to an empty string.
- Keep `reason` brief and explain why the evidence supports the selected label.

Return exactly one valid JSON object and nothing else.
Do not wrap the JSON in Markdown code fences.
Do not include commentary before or after the JSON.

Use exactly this structure:
  {{
    \"coverage\": [
      {{
        \"atomic_requirement\": \"<corresponding atomic requirement copied verbatim>\",
        \"label\": \"<fully_covered | missing | violated>\",
        \"score\": 1.0,
        \"evidence\": \"<verbatim quote from the PRD, or empty string if missing>\",
        \"reason\": \"<brief explanation of the coverage, absence, or conflict>\"
      }},
      {{
      }},
      ...
    ]
  }}

The number of objects in each `coverage` array must equal the number of strings in its corresponding `atomic` array. Do not omit, merge, split, reorder, or rewrite any original requirement or atomic sub-requirement.

# Requirement set

{atomic_json}

# Generated PRD document

<prd>
{PRD_document_text}
</prd>
"""

SCORES = {
    "fully_covered": 1.0,
    "missing": 0.0,
    "violated": -1.0,
}

DEFAULT_MODEL = "deepseek-v4.1-flash"


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "eval_path",
        type=project_path,
        help="Directory containing atomic.json and final_requirements.md.",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help=(
            "Model ID sent to the Chat Completions API. Must match the ID the proxy "
            f"actually serves (default: {DEFAULT_MODEL})."
        ),
    )
    parser.add_argument(
        "--atomic-path",
        type=project_path,
        help="Path to the ground-truth atomic.json; defaults to eval_path/atomic.json.",
    )
    parser.add_argument(
        "--max-workers",
        type=int,
        default=4,
        help="Number of requirement sets evaluated concurrently (default: 4).",
    )
    parser.add_argument(
        "--max-retries",
        type=int,
        default=3,
        help="Attempts per requirement set before giving up (default: 3).",
    )
    return parser.parse_args(argv)


def load_inputs(
    eval_path: Path, atomic_path_override: Path | None = None
) -> tuple[Path, Path, list[Any], str]:
    if not eval_path.is_dir():
        raise RuntimeError(f"Evaluation directory does not exist: {eval_path}")

    atomic_path = atomic_path_override or eval_path / "atomic.json"
    atomic_path = project_path(atomic_path)
    prd_path = eval_path / "final_requirements.md"
    for path in (atomic_path, prd_path):
        if not path.is_file():
            raise RuntimeError(f"Required input file does not exist: {path}")

    try:
        atomic_data = json.loads(atomic_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise RuntimeError(f"Invalid JSON in {atomic_path}: {error}") from error

    if not isinstance(atomic_data, list):
        raise RuntimeError(f"{atomic_path} must contain a top-level JSON array.")
    for index, item in enumerate(atomic_data):
        if not isinstance(item, dict):
            raise RuntimeError(f"atomic.json item {index} must be an object.")
        if "requirement" not in item or not isinstance(item.get("atomic"), list):
            raise RuntimeError(
                f"atomic.json item {index} must contain 'requirement' and an 'atomic' array."
            )
        if not all(isinstance(value, str) for value in item["atomic"]):
            raise RuntimeError(f"atomic.json item {index} contains a non-string atomic requirement.")

    prd_text = prd_path.read_text(encoding="utf-8")
    if not prd_text.strip():
        raise RuntimeError(f"Required input file is empty: {prd_path}")

    return project_path(atomic_path), project_path(prd_path), atomic_data, prd_text


def build_prompt(requirement_set: dict[str, Any], prd_text: str) -> str:
    """Render the per-set user message: one parent requirement plus the whole PRD."""
    atomic_json = json.dumps(
        {"requirement": requirement_set["requirement"], "atomic": requirement_set["atomic"]},
        ensure_ascii=False,
        indent=2,
    )
    return PROMPT_TEMPLATE.format(atomic_json=atomic_json, PRD_document_text=prd_text)


def extract_json_object(content: str) -> dict[str, Any]:
    """Parse the model reply, tolerating stray Markdown code fences."""
    text = content.strip()
    fenced = re.match(r"^```(?:json)?\s*(.*?)\s*```$", text, flags=re.DOTALL)
    if fenced:
        text = fenced.group(1).strip()
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError as error:
        start, end = text.find("{"), text.rfind("}")
        if start == -1 or end <= start:
            raise RuntimeError(f"Model did not return JSON: {error}") from error
        try:
            parsed = json.loads(text[start : end + 1])
        except json.JSONDecodeError:
            raise RuntimeError(f"Model returned invalid JSON: {error}") from error
    if not isinstance(parsed, dict):
        raise RuntimeError("Model reply must be a JSON object.")
    return parsed


def validate_coverage(
    coverage: Any, atomic: list[str], parent_index: int
) -> list[dict[str, Any]]:
    """Check one set's `coverage` array against its atomic requirements."""
    if not isinstance(coverage, list) or len(coverage) != len(atomic):
        raise RuntimeError(
            f"requirement set {parent_index} must have one result per atomic requirement "
            f"(expected {len(atomic)}, got "
            f"{len(coverage) if isinstance(coverage, list) else type(coverage).__name__})."
        )

    validated: list[dict[str, Any]] = []
    for atomic_index, (atomic_requirement, evaluation) in enumerate(zip(atomic, coverage)):
        location = f"coverage[{parent_index}][{atomic_index}]"
        if not isinstance(evaluation, dict):
            raise RuntimeError(f"{location} must be an object.")

        label = evaluation.get("label")
        if label not in SCORES:
            raise RuntimeError(f"{location} has invalid label: {label!r}.")

        score = evaluation.get("score")
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise RuntimeError(f"{location} score must be a JSON number.")
        if float(score) != SCORES[label]:
            raise RuntimeError(f"{location} score does not match label {label!r}.")

        evidence = evaluation.get("evidence")
        if not isinstance(evidence, str):
            raise RuntimeError(f"{location} evidence must be a string.")
        if label == "missing" and evidence.strip():
            raise RuntimeError(f"{location} evidence must be empty for a missing requirement.")
        if label != "missing" and not evidence.strip():
            raise RuntimeError(f"{location} requires PRD evidence for label {label!r}.")

        reason = evaluation.get("reason")
        if not isinstance(reason, str) or not reason.strip():
            raise RuntimeError(f"{location} reason must be a non-empty string.")

        # Rebuild each entry so the atomic requirement is always the ground-truth string.
        validated.append(
            {
                "atomic_requirement": atomic_requirement,
                "label": label,
                "score": SCORES[label],
                "evidence": "" if label == "missing" else evidence,
                "reason": reason.strip(),
            }
        )
    return validated


def evaluate_requirement_set(
    client: OpenAI,
    model: str,
    requirement_set: dict[str, Any],
    prd_text: str,
    parent_index: int,
    max_retries: int,
) -> dict[str, Any]:
    """Send one request for one requirement set and return its assembled result."""
    prompt = build_prompt(requirement_set, prd_text)
    last_error: Exception | None = None

    for attempt in range(1, max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                temperature=0,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
            )
            content = response.choices[0].message.content or ""
            parsed = extract_json_object(content)
            coverage = validate_coverage(
                parsed.get("coverage"),
                requirement_set["atomic"],
                parent_index,
            )
        except Exception as error:  # noqa: BLE001 - retry on API and validation errors alike
            last_error = error
            print(
                f"  set {parent_index}: attempt {attempt}/{max_retries} failed: {error}",
                file=sys.stderr,
            )
            continue

        return {
            "requirement": requirement_set["requirement"],
            "atomic": list(requirement_set["atomic"]),
            "coverage": coverage,
        }

    raise RuntimeError(f"requirement set {parent_index} failed after {max_retries} attempts: {last_error}")


def build_client() -> OpenAI:
    api_key = os.environ.get("OPENAI_API_KEY")
    base_url = os.environ.get("OPENAI_BASE_URL")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set.")
    if not base_url:
        raise RuntimeError("OPENAI_BASE_URL is not set.")
    return OpenAI(api_key=api_key, base_url=base_url)


def main(argv: Sequence[str] | None = None) -> int:
    use_project_root()
    args = parse_args(argv)
    eval_path = project_path(args.eval_path)

    try:
        _, _, atomic_data, prd_text = load_inputs(eval_path, args.atomic_path)
        client = build_client()
        output_path = eval_path / "check_reqalign.json"

        print(f"Evaluating {len(atomic_data)} requirement sets with {args.model} ...")
        max_workers = max(1, min(args.max_workers, len(atomic_data)))
        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            results = list(
                pool.map(
                    lambda item: evaluate_requirement_set(
                        client,
                        args.model,
                        item[1],
                        prd_text,
                        item[0],
                        args.max_retries,
                    ),
                    list(enumerate(atomic_data)),
                )
            )

        output_path.write_text(
            json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    except (OSError, RuntimeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    total = sum(len(item["coverage"]) for item in results)
    covered = sum(
        1 for item in results for entry in item["coverage"] if entry["label"] == "fully_covered"
    )
    violated = sum(
        1 for item in results for entry in item["coverage"] if entry["label"] == "violated"
    )
    print(f"Atomic requirements: {total} | fully_covered: {covered} | violated: {violated}")
    print(f"ReqAlign evaluation saved to: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
