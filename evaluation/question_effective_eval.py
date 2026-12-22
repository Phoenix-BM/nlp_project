#!/usr/bin/env python3
"""Evaluate how many atomic requirements each QA answer covers with a Chat API."""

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


PROMPT = """You are a requirements-traceability evaluator.

You are given a question–answer pair and an atomic requirement catalog.
Your task is to determine which ground-truth atomic requirements are covered by one answer in a requirements-clarification conversation.

## Coverage definition

An Answer covers an atomic requirement only if the Answer explicitly states, confirms, specifies, or necessarily entails the substantive requirement expressed by that atomic requirement.

Coverage requires semantic agreement, not exact word matching.

Semantic relevance is not coverage. Do not infer related mechanics, parameters, UI behavior, or implementation details that are not stated or necessarily entailed by the answer.

Judge coverage against the atomic requirement text itself. If any substantive constraint in the atomic requirement is unsupported, do not mark it as covered.

For example:

- Answer: “The launch platform has not been decided.”
- Atomic requirement: “The game shall run as a Godot 4 project.”
- Result: not covered.

Another example:

- Question: “Is an eight-player simulated elimination tournament appropriate?”
- Answer: “Yes, this is confirmed: one human player and seven AI competitors.”
- Atomic requirements:
  - “Each new match shall include one human player.”
  - “Each new match shall include seven simulated AI competitors.”
  - “Each new match shall begin with eight participants in total.”
- Result: all three atomic requirements are covered.


## Atomic requirement identifiers

Each atomic requirement in the catalog has an explicit deterministic `atomic_id`.


## Output requirements

The output must be valid JSON. Do not include Markdown fences, comments, or explanatory text outside the JSON.

Use this schema:
{
  "covered_atomic_requirements": [
    {
      "atomic_id": "R1.A1",
      "coverage_explanation": "Concise semantic justification.",
      "answer_support": "Exact excerpt from the answer"
    }
  ],
  "decision_explanation": "Concise overall explanation of the decision."
}

When no atomic requirement is covered, return:

{
  "covered_atomic_requirements": [],
  "decision_explanation": "The answer does not cover any ground-truth atomic requirement."
}

# Input

## Atomic requirements
{atomic_requirements}

## Question–Answer Pair
{QA_pair}
"""


DEFAULT_MODEL = "deepseek-v4.1-flash"


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "eval_path",
        type=project_path,
        help="Directory containing QA_pair.json and atomic.json.",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help=f"Chat Completions model ID (default: {DEFAULT_MODEL}).",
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
        help="Number of question-answer pairs evaluated concurrently (default: 4).",
    )
    parser.add_argument(
        "--max-retries",
        type=int,
        default=3,
        help="Attempts per question-answer pair before giving up (default: 3).",
    )
    return parser.parse_args(argv)


def load_inputs(
    eval_path: Path, atomic_path_override: Path | None = None
) -> tuple[dict[str, Any], list[Any], Path]:
    if not eval_path.is_dir():
        raise RuntimeError(f"Evaluation directory does not exist: {eval_path}")

    qa_path = eval_path / "QA_pair.json"
    atomic_path = atomic_path_override or eval_path / "atomic.json"
    atomic_path = project_path(atomic_path)
    for path in (qa_path, atomic_path):
        if not path.is_file():
            raise RuntimeError(f"Required input file does not exist: {path}")

    try:
        qa_data = json.loads(qa_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise RuntimeError(f"Invalid JSON in {qa_path}: {error}") from error
    try:
        atomic_data = json.loads(atomic_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise RuntimeError(f"Invalid JSON in {atomic_path}: {error}") from error

    if not isinstance(qa_data, dict) or not isinstance(qa_data.get("rounds"), list):
        raise RuntimeError("QA_pair.json must contain a top-level 'rounds' array.")
    seen_question_ids: set[str] = set()
    for round_index, round_item in enumerate(qa_data["rounds"]):
        location = f"QA_pair.json rounds[{round_index}]"
        if not isinstance(round_item, dict):
            raise RuntimeError(f"{location} must be an object.")
        if isinstance(round_item.get("round"), bool) or not isinstance(
            round_item.get("round"), int
        ):
            raise RuntimeError(f"{location}.round must be an integer.")
        if not isinstance(round_item.get("qa_pairs"), list):
            raise RuntimeError(f"{location}.qa_pairs must be an array.")
        for pair_index, pair in enumerate(round_item["qa_pairs"]):
            pair_location = f"{location}.qa_pairs[{pair_index}]"
            if not isinstance(pair, dict):
                raise RuntimeError(f"{pair_location} must be an object.")
            question_id = pair.get("question_id")
            if not isinstance(question_id, str) or not question_id.strip():
                raise RuntimeError(f"{pair_location}.question_id must be a non-empty string.")
            if question_id in seen_question_ids:
                raise RuntimeError(f"Duplicate question_id in QA_pair.json: {question_id!r}.")
            seen_question_ids.add(question_id)
            if not isinstance(pair.get("question"), str) or not pair["question"].strip():
                raise RuntimeError(f"{pair_location}.question must be a non-empty string.")
            answer = pair.get("answer")
            if answer is not None and (not isinstance(answer, str) or not answer.strip()):
                raise RuntimeError(f"{pair_location}.answer must be a non-empty string or null.")

    if not isinstance(atomic_data, list):
        raise RuntimeError("atomic.json must contain a top-level JSON array.")
    for parent_index, item in enumerate(atomic_data):
        location = f"atomic.json[{parent_index}]"
        if not isinstance(item, dict):
            raise RuntimeError(f"{location} must be an object.")
        if not isinstance(item.get("requirement"), str):
            raise RuntimeError(f"{location}.requirement must be a string.")
        if not isinstance(item.get("atomic"), list) or not all(
            isinstance(value, str) for value in item["atomic"]
        ):
            raise RuntimeError(f"{location}.atomic must be an array of strings.")

    return qa_data, atomic_data, atomic_path


def flatten_qa(qa_data: dict[str, Any]) -> list[tuple[int, dict[str, Any]]]:
    return [
        (round_item["round"], pair)
        for round_item in qa_data["rounds"]
        for pair in round_item["qa_pairs"]
    ]


def atomic_lookup(atomic_data: list[Any]) -> dict[str, str]:
    return {
        f"R{parent_index}.A{atomic_index}": atomic_requirement
        for parent_index, item in enumerate(atomic_data, start=1)
        for atomic_index, atomic_requirement in enumerate(item["atomic"], start=1)
    }


def build_prompt(qa_pair: dict[str, Any], atomic_data: list[Any]) -> str:
    """Insert the answer-facing QA fields and atomic catalog into the prompt."""
    prompt_qa_pair = {
        key: qa_pair.get(key) for key in ("question_id", "question", "answer")
    }
    prompt_atomics = [
        {"atomic_id": atomic_id, "atomic_requirement": atomic_requirement}
        for atomic_id, atomic_requirement in atomic_lookup(atomic_data).items()
    ]
    return PROMPT.replace(
        "{atomic_requirements}",
        json.dumps(prompt_atomics, ensure_ascii=False, indent=2),
    ).replace(
        "{QA_pair}", json.dumps(prompt_qa_pair, ensure_ascii=False, indent=2)
    )


def extract_json_object(content: str) -> dict[str, Any]:
    """Extract a JSON object while tolerating code fences or surrounding prose."""
    text = content.strip()
    fenced = re.match(r"^```(?:json)?\s*(.*?)\s*```$", text, flags=re.DOTALL)
    if fenced:
        text = fenced.group(1).strip()

    try:
        parsed = json.loads(text)
    except json.JSONDecodeError as error:
        start, end = text.find("{"), text.rfind("}")
        if start == -1 or end <= start:
            raise RuntimeError(f"Model did not return a JSON object: {error}") from error
        try:
            parsed = json.loads(text[start : end + 1])
        except json.JSONDecodeError as nested_error:
            raise RuntimeError(f"Model returned invalid JSON: {nested_error}") from nested_error

    if not isinstance(parsed, dict):
        raise RuntimeError("Model reply is not a JSON object.")
    return parsed


def normalize_model_result(
    model_result: dict[str, Any], atomics: dict[str, str]
) -> tuple[list[dict[str, Any]], str]:
    """Lightly normalize model output without enforcing a strict response schema."""
    raw_covered = model_result.get("covered_atomic_requirements", [])
    if not isinstance(raw_covered, list):
        raw_covered = []

    covered: list[dict[str, Any]] = []
    for raw_item in raw_covered:
        if not isinstance(raw_item, dict):
            continue

        atomic_id = raw_item.get("atomic_id")
        atomic_requirement = atomics.get(atomic_id, "")
        covered.append(
            {
                "atomic_id": atomic_id,
                "atomic_requirement": atomic_requirement,
                "coverage_explanation": raw_item.get("coverage_explanation", ""),
                "answer_support": raw_item.get("answer_support", ""),
            }
        )

    decision = model_result.get("decision_explanation")
    if not isinstance(decision, str):
        decision = (
            f"The answer covers {len(covered)} ground-truth atomic requirements."
            if covered
            else "The answer does not cover any ground-truth atomic requirement."
        )
    return covered, decision


def evaluate_question(
    client: OpenAI,
    model: str,
    round_number: int,
    qa_pair: dict[str, Any],
    atomic_data: list[Any],
    atomics: dict[str, str],
    max_retries: int,
) -> dict[str, Any]:
    """Evaluate one QA pair with Chat Completions and assemble its final record."""
    answer = qa_pair.get("answer")
    if answer is None:
        covered: list[dict[str, Any]] = []
        decision = "The answer does not cover any ground-truth atomic requirement."
    else:
        prompt = build_prompt(qa_pair, atomic_data)
        last_error: Exception | None = None
        for attempt in range(1, max_retries + 1):
            try:
                response = client.chat.completions.create(
                    model=model,
                    temperature=0,
                    messages=[{"role": "user", "content": prompt}],
                )
                content = response.choices[0].message.content or ""
                model_result = extract_json_object(content)
                covered, decision = normalize_model_result(model_result, atomics)
                break
            except Exception as error:  # noqa: BLE001 - retry API and JSON errors
                last_error = error
                print(
                    f"  question {qa_pair['question_id']}: attempt "
                    f"{attempt}/{max_retries} failed: {error}",
                    file=sys.stderr,
                )
        else:
            raise RuntimeError(
                f"question {qa_pair['question_id']} failed after "
                f"{max_retries} attempts: {last_error}"
            )

    return {
        "round": round_number,
        "question_id": qa_pair["question_id"],
        "question": qa_pair["question"],
        "answer": answer,
        "is_effective_question": bool(covered),
        "covered_atomic_count": len(covered),
        "covered_atomic_requirements": covered,
        "decision_explanation": decision,
    }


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
        qa_data, atomic_data, _ = load_inputs(eval_path, args.atomic_path)
        source_questions = flatten_qa(qa_data)
        atomics = atomic_lookup(atomic_data)
        client = build_client()
        output_path = eval_path / "check_Question_effective.json"

        print(f"Evaluating {len(source_questions)} questions with {args.model} ...")
        max_workers = max(1, min(args.max_workers, len(source_questions) or 1))
        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            questions = list(
                pool.map(
                    lambda item: evaluate_question(
                        client,
                        args.model,
                        item[0],
                        item[1],
                        atomic_data,
                        atomics,
                        args.max_retries,
                    ),
                    source_questions,
                )
            )

        effective_count = sum(
            int(question["is_effective_question"]) for question in questions
        )
        unique_covered = {
            coverage.get("atomic_id")
            for question in questions
            for coverage in question["covered_atomic_requirements"]
        }
        result = {
            "source_qa_file": "QA_pair.json",
            "source_atomic_file": "atomic.json",
            "questions": questions,
            "summary": {
                "total_questions": len(questions),
                "effective_questions": effective_count,
                "ineffective_questions": len(questions) - effective_count,
                "unique_atomic_requirements_covered": len(unique_covered),
            },
        }
        output_path.write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    except (OSError, RuntimeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"Question effectiveness evaluation saved to: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
