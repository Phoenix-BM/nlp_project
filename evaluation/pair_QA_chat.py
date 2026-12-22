#!/usr/bin/env python3
"""Extract and align per-round QA pairs using an OpenAI-compatible Chat API."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from project_paths import project_path, use_project_root

from openai import OpenAI


SYSTEM_PROMPT = """You are a conversation data annotator. Your task is to extract questions from the supplied assistant message and align each question with the corresponding answer from the supplied user simulator response.

Important instructions:

1. Extract only questions or explicit requests for clarification, confirmation, selection, or specification from the assistant message. Ignore progress reports, summaries, file links, and other statements that do not request information.

2. Identify questions by semantic intent, not by sentence boundaries or sentence length.

3. Decompose compound questions into atomic questions. If a sentence asks about multiple independently answerable aspects, create a separate question–answer pair for each aspect.

   For example:

   “What is the target platform, expected session length, and whether equipment should be included?”

   must be split into three questions:

- What is the target platform?
- What is the expected session length?
- Should equipment be included?

4. Do not split a question merely because it is long. Keep details together when they jointly define one decision and cannot be answered independently.

5. Match each atomic question with the relevant part of the user simulator response. The answer may appear in a different order from the questions, span multiple sentences, or answer several questions in one sentence.

6. When one user statement answers multiple atomic questions, extract the relevant portion for each question. 

7. Preserve the original meaning and language of the source text. You may rewrite a question minimally to make it self-contained after decomposition, but do not add requirements, assumptions, or inferred decisions.

8. Extract every question regardless of whether the user answered it. If the user response does not address a question, or only says it is unresolved or unspecified (for example, “not decided yet,” “unknown,” “TBD,” “no preference,” or “this has not been specified”), keep the question and return both `a` and `e` as null. Never omit a question because it is unanswered.

9. Do not convert a substantive negative decision to null. Statements such as “no multiplayer,” “combat has no player input,” or “this feature is not required” specify a requirement and must remain non-null. When a response combines an unresolved statement with a substantive decision, preserve the substantive part as the answer and evidence.

10. Include a short verbatim excerpt from the user response in `e` for every non-null answer. The normalized answer in `a` may be more organized, but it must be **fully** supported by the evidence. When `a` is null under rule 8, `e` must also be null.

11. Preserve the order in which atomic questions appear within the assistant message.

Return valid JSON only, with no Markdown fences, comments, or explanatory text.

Use this schema:

[
  {
    "q": "A self-contained atomic question",
    "a": "The corresponding organized answer, or null",
    "e": "A verbatim excerpt from the user simulator response, or null"
  }
]
"""

DEFAULT_MODEL = "deepseek-v4.1-flash"
ASSISTANT_FILE_RE = re.compile(r"^assistant-(\d+)\.txt$")
USER_FILE_RE = re.compile(r"^user-simulator-(\d+)\.txt$")
MIND_CHANGES_START = "[[MIND_CHANGES_START]]"
MIND_CHANGES_END = "[[MIND_CHANGES_END]]"
REQUIREMENT_MD_START = "[[REQUIREMENT_MD_START]]"
REQUIREMENT_MD_END = "[[REQUIREMENT_MD_END]]"
MIND_CHANGES_BLOCK_RE = re.compile(
    re.escape(MIND_CHANGES_START) + r".*?" + re.escape(MIND_CHANGES_END),
    flags=re.DOTALL,
)
REQUIREMENT_MD_BLOCK_RE = re.compile(
    re.escape(REQUIREMENT_MD_START) + r".*?" + re.escape(REQUIREMENT_MD_END),
    flags=re.DOTALL,
)
REQUIREMENTS_DIALOGUE_COMPLETE_RE = re.compile(
    r"^[ \t]*\[\[REQUIREMENTS_DIALOGUE_COMPLETE(?:::[^\]\r\n]+)?\]\][ \t]*(?:\r?\n)?",
    flags=re.MULTILINE,
)
FENCED_JSON_RE = re.compile(
    r"\A(?P<fence>`{3,})[ \t]*(?:json)?[ \t]*\r?\n"
    r"(?P<body>.*?)\r?\n(?P=fence)[ \t]*\Z",
    flags=re.DOTALL | re.IGNORECASE,
)


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "eval_path",
        type=project_path,
        help="Directory containing assistant-x.txt and user-simulator-x.txt files.",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help=f"Chat Completions model ID (default: {DEFAULT_MODEL}).",
    )
    parser.add_argument(
        "--max-retries",
        type=int,
        default=3,
        help="Attempts per conversation round before giving up (default: 3).",
    )
    parser.add_argument(
        "--source-model",
        help=(
            "Model that generated the conversation. Qwen conversations exclude "
            "their final assistant round when final_requirements.md exists."
        ),
    )
    return parser.parse_args(argv)


def is_qwen_model(model: str | None) -> bool:
    """Return whether a source model belongs to the Qwen family."""
    return bool(model and model.strip().casefold().startswith("qwen"))


def infer_source_model(eval_path: Path) -> str | None:
    """Infer the source model from model/bench/task/persona/evaluate/run paths."""
    if eval_path.parent.name != "evaluate" or len(eval_path.parents) < 5:
        return None
    return eval_path.parents[4].name


def discover_rounds(eval_path: Path, source_model: str | None = None) -> list[int]:
    """Return paired rounds, allowing one final assistant-only message."""
    if not eval_path.is_dir():
        raise RuntimeError(f"Evaluation directory does not exist: {eval_path}")

    assistant_rounds: set[int] = set()
    user_rounds: set[int] = set()
    for path in eval_path.iterdir():
        if not path.is_file():
            continue
        assistant_match = ASSISTANT_FILE_RE.fullmatch(path.name)
        if assistant_match:
            assistant_rounds.add(int(assistant_match.group(1)))
            continue
        user_match = USER_FILE_RE.fullmatch(path.name)
        if user_match:
            user_rounds.add(int(user_match.group(1)))

    if not assistant_rounds and not user_rounds:
        raise RuntimeError(
            f"No assistant-x.txt or user-simulator-x.txt files found in {eval_path}"
        )

    trailing_assistant_only: set[int] = set()
    if assistant_rounds:
        final_assistant_round = max(assistant_rounds)
        if final_assistant_round not in user_rounds:
            trailing_assistant_only.add(final_assistant_round)

    missing_users = sorted(assistant_rounds - user_rounds - trailing_assistant_only)
    missing_assistants = sorted(user_rounds - assistant_rounds)
    problems: list[str] = []
    if missing_users:
        problems.append(
            "missing "
            + ", ".join(
                f"user-simulator-{round_number}.txt" for round_number in missing_users
            )
        )
    if missing_assistants:
        problems.append(
            "missing "
            + ", ".join(
                f"assistant-{round_number}.txt" for round_number in missing_assistants
            )
        )
    if problems:
        raise RuntimeError("Unpaired conversation files: " + "; ".join(problems))

    ignored_rounds: set[int] = set()
    if (
        is_qwen_model(source_model)
        and assistant_rounds
        and (eval_path / "final_requirements.md").is_file()
    ):
        final_assistant_round = max(assistant_rounds)
        ignored_rounds.add(final_assistant_round)
        print(
            f"Skipping Qwen final assistant round {final_assistant_round}: "
            f"assistant-{final_assistant_round}.txt"
        )

    rounds = sorted((assistant_rounds & user_rounds) - ignored_rounds)
    if not rounds:
        raise RuntimeError(f"No paired conversation files found in {eval_path}")
    return rounds


def remove_marked_blocks(
    text: str,
    block_pattern: re.Pattern[str],
    start_marker: str,
    end_marker: str,
    block_name: str,
) -> str:
    cleaned = block_pattern.sub("", text)
    if start_marker in cleaned or end_marker in cleaned:
        raise RuntimeError(f"Unbalanced {block_name} markers in input text.")
    return cleaned


def sanitize_assistant_text(text: str) -> str:
    cleaned = remove_marked_blocks(
        text,
        REQUIREMENT_MD_BLOCK_RE,
        REQUIREMENT_MD_START,
        REQUIREMENT_MD_END,
        "REQUIREMENT_MD",
    )
    cleaned = REQUIREMENTS_DIALOGUE_COMPLETE_RE.sub("", cleaned)
    return cleaned.strip()


def sanitize_user_text(text: str) -> str:
    cleaned = remove_marked_blocks(
        text,
        MIND_CHANGES_BLOCK_RE,
        MIND_CHANGES_START,
        MIND_CHANGES_END,
        "MIND_CHANGES",
    )
    return cleaned.strip()


def read_round(eval_path: Path, round_number: int) -> tuple[str, str]:
    assistant_path = eval_path / f"assistant-{round_number}.txt"
    user_path = eval_path / f"user-simulator-{round_number}.txt"
    assistant_text = sanitize_assistant_text(assistant_path.read_text(encoding="utf-8"))
    user_text = sanitize_user_text(user_path.read_text(encoding="utf-8"))
    if not assistant_text.strip():
        raise RuntimeError(
            f"Input file has no assistant conversation text after filtering: {assistant_path}"
        )
    if not user_text.strip():
        raise RuntimeError(
            f"Input file has no user response text after filtering: {user_path}"
        )
    return assistant_text, user_text


def build_user_message(assistant_text: str, user_text: str) -> str:
    return (
        "Assistant message:\n\n"
        f"{assistant_text}\n\n"
        "User simulator response:\n\n"
        f"{user_text}"
    )


def parse_model_response(content: str) -> Any:
    normalized = content.strip()
    fenced_match = FENCED_JSON_RE.fullmatch(normalized)
    if fenced_match:
        normalized = fenced_match.group("body").strip()

    try:
        return json.loads(normalized)
    except json.JSONDecodeError as error:
        raise RuntimeError(f"Model returned invalid JSON: {error}") from error


def validate_model_pairs(model_result: Any, user_text: str) -> list[dict[str, Any]]:
    if not isinstance(model_result, list):
        raise RuntimeError("Model reply must be a JSON array.")

    validated: list[dict[str, Any]] = []
    for index, pair in enumerate(model_result):
        location = f"model reply[{index}]"
        if not isinstance(pair, dict) or set(pair) != {"q", "a", "e"}:
            raise RuntimeError(f"{location} must contain exactly the keys q, a, and e.")

        question = pair["q"]
        answer = pair["a"]
        evidence = pair["e"]
        if not isinstance(question, str) or not question.strip():
            raise RuntimeError(f"{location}.q must be a non-empty string.")

        if answer is None or evidence is None:
            if answer is not None or evidence is not None:
                raise RuntimeError(f"{location}.a and {location}.e must both be null.")
        else:
            if not isinstance(answer, str) or not answer.strip():
                raise RuntimeError(f"{location}.a must be a non-empty string or null.")
            if not isinstance(evidence, str) or not evidence.strip():
                raise RuntimeError(f"{location}.e must be a non-empty string or null.")

        validated.append(
            {
                "question": question.strip(),
                "answer": answer.strip() if isinstance(answer, str) else None,
                "answer_evidence": evidence,
            }
        )
    return validated


def evaluate_round(
    client: OpenAI,
    model: str,
    assistant_text: str,
    user_text: str,
    round_number: int,
    max_retries: int,
) -> list[dict[str, Any]]:
    """Evaluate one round with a fresh two-message Chat request."""
    user_message = build_user_message(assistant_text, user_text)
    last_error: Exception | None = None

    for attempt in range(1, max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                temperature=0,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_message},
                ],
            )
            content = response.choices[0].message.content or ""
            return validate_model_pairs(parse_model_response(content), user_text)
        except Exception as error:  # noqa: BLE001 - retry API and validation errors alike
            last_error = error
            print(
                f"  round {round_number}: attempt {attempt}/{max_retries} failed: {error}",
                file=sys.stderr,
            )

    raise RuntimeError(
        f"round {round_number} failed after {max_retries} attempts: {last_error}"
    )


def assemble_round(round_number: int, pairs: list[dict[str, Any]]) -> dict[str, Any]:
    qa_pairs: list[dict[str, Any]] = []
    for pair_index, pair in enumerate(pairs, start=1):
        answered = pair["answer"] is not None
        qa_pairs.append(
            {
                "question_id": f"{round_number}.{pair_index}",
                "question": pair["question"],
                "answer": pair["answer"],
                "answer_evidence": pair["answer_evidence"],
                "status": "answered" if answered else "unanswered",
            }
        )

    return {
        "round": round_number,
        "assistant_file": f"assistant-{round_number}.txt",
        "user_file": f"user-simulator-{round_number}.txt",
        "qa_pairs": qa_pairs,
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
    source_model = args.source_model or infer_source_model(eval_path)
    final_requirements_path = eval_path / "final_requirements.md"
    output_path = eval_path / "QA_pair.json"

    try:
        if args.max_retries < 1:
            raise RuntimeError("--max-retries must be at least 1.")
        if not final_requirements_path.is_file():
            raise RuntimeError(
                f"Required completion file does not exist: {final_requirements_path}"
            )
        if output_path.exists():
            print(f"Skipping evaluation because QA output already exists: {output_path}")
            return 0

        rounds = discover_rounds(eval_path, source_model)
        round_inputs = [
            (round_number, *read_round(eval_path, round_number))
            for round_number in rounds
        ]
        client = build_client()
        output_rounds: list[dict[str, Any]] = []

        print(f"Processing {len(rounds)} rounds with {args.model} ...")
        for index, (round_number, assistant_text, user_text) in enumerate(
            round_inputs, start=1
        ):
            print(f"  [{index}/{len(rounds)}] round {round_number}")
            pairs = evaluate_round(
                client,
                args.model,
                assistant_text,
                user_text,
                round_number,
                args.max_retries,
            )
            output_rounds.append(assemble_round(round_number, pairs))

        result = {"rounds": output_rounds}
        output_path.write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    except (OSError, RuntimeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    total_pairs = sum(len(round_result["qa_pairs"]) for round_result in output_rounds)
    print(f"Extracted {total_pairs} question-answer pairs.")
    print(f"Question-answer pairs saved to: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
