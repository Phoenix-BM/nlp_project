#!/usr/bin/env python3
"""Orchestrate a requirement interview between a chat API assistant and a chat API user simulator."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from project_paths import project_path, use_project_root

from openai import OpenAI


COMPLETE_MARKER = "[[REQUIREMENTS_DIALOGUE_COMPLETE::7F3A9C2E]]"
REQUIREMENT_START_MARKER = "[[REQUIREMENT_MD_START]]"
REQUIREMENT_END_MARKER = "[[REQUIREMENT_MD_END]]"
USER_COMPLETE_MARKER = "[[USER_REQUIREMENTS_DIALOGUE_COMPLETE::4D91B8E7]]"
MIND_CHANGES_START_MARKER = "[[MIND_CHANGES_START]]"
MIND_CHANGES_END_MARKER = "[[MIND_CHANGES_END]]"

ASSISTANT_ROLE = "requirement_assistant"
USER_ROLE = "user_simulator"


def uses_user_controlled_termination(model: str) -> bool:
    """Let the user simulator, rather than the assistant, end Qwen interviews."""
    return model.casefold().startswith("qwen")


# Sampling parameters that some models refuse outright; each is dropped for the rest of the
# session the first time the API rejects it, so one bad parameter cannot kill a whole run.
OPTIONAL_REQUEST_PARAMS = ("temperature", "reasoning_effort")


def rejected_parameter(error: Exception) -> str | None:
    """Return the optional request parameter an API rejected as unsupported, if it named one."""
    param = getattr(error, "param", None)
    if isinstance(param, str) and param in OPTIONAL_REQUEST_PARAMS:
        return param
    message = str(error).casefold()
    for name in OPTIONAL_REQUEST_PARAMS:
        if f"'{name}'" not in message:
            continue
        if "only the default" in message or "unsupported" in message or "unrecognized" in message:
            return name
    return None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rootdirpath",
        type=project_path,
        default=Path("results"),
        help="Parent directory for experiment results (default: results).",
    )
    parser.add_argument(
        "--data-rootdir",
        type=project_path,
        default=Path("data"),
        help="Root directory containing reconstructed benchmarks (default: data).",
    )
    parser.add_argument(
        "--persona-rootdir",
        type=project_path,
        default=Path("persona"),
        help="Root directory containing persona files (default: persona).",
    )
    parser.add_argument(
        "--persona-type",
        default="changer",
        help="Persona category/type, or 'direct' for one-shot generation without a user simulator (default: changer).",
    )
    parser.add_argument("--max-turns", type=int, default=20, help="Maximum question-answer pairs (default: 20).")
    parser.add_argument("--databench", default="gamecraft-bench", help="Dataset or benchmark label for this run.")
    parser.add_argument(
        "--task-name",
        help="Run one task by directory name (default: cardgame-autobattler when no ID range is provided).",
    )
    parser.add_argument("--startid", type=int, help="One-based index of the first task to run (inclusive).")
    parser.add_argument("--endid", type=int, help="One-based index of the last task to run (inclusive).")
    parser.add_argument(
        "--output-dir",
        type=project_path,
        help=(
            "Exact output directory; default: <rootdirpath>/<assistant-model>/"
            "<databench>/<task-name>/<persona-type>/evaluate/<UTC timestamp>."
        ),
    )
    parser.add_argument("--failed-tasks-file", type=project_path, help="Append failed task details as JSON Lines.")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Rerun tasks that already have a finished result instead of skipping them.",
    )
    parser.add_argument(
        "--assistant-model",
        default="gpt-5.6-sol",
        help="Chat Completions model for the requirement assistant (default: gpt-5.6-sol).",
    )
    parser.add_argument(
        "--user-model",
        "--simulator-model",
        dest="user_model",
        default="gpt-5.6-sol",
        help="Chat Completions model for the user simulator (default: gpt-5.6-sol).",
    )
    parser.add_argument(
        "--assistant-temperature",
        type=float,
        default=0.0,
        help="Sampling temperature for the requirement assistant (default: 0).",
    )
    parser.add_argument(
        "--user-temperature",
        type=float,
        default=0.7,
        help="Sampling temperature for the user simulator (default: 0.7).",
    )
    parser.add_argument(
        "--assistant-reasoning-effort",
        choices=["none", "minimal", "low", "medium", "high", "xhigh"],
        default=None,
        help=(
            "Reasoning effort for the requirement assistant. Only send this for models that "
            "accept it; omitted by default so every other model keeps its own default."
        ),
    )
    return parser.parse_args()


def resolve_persona_file(persona_rootdir: Path, persona_type: str, filename: str) -> Path:
    persona_file = persona_rootdir / persona_type / filename
    if not persona_file.is_file():
        raise RuntimeError(f"Cannot find persona file: {persona_file}")
    return persona_file


def natural_sort_key(path: Path) -> tuple[tuple[int, int | str], ...]:
    parts: list[tuple[int, int | str]] = []
    for part in re.split(r"(\d+)", path.name.casefold()):
        if part:
            parts.append((0, int(part)) if part.isdigit() else (1, part))
    return tuple(parts)


def select_tasks(args: argparse.Namespace) -> list[tuple[int, Path]]:
    tasks_root = args.data_rootdir / args.databench
    if not tasks_root.is_dir():
        raise RuntimeError(f"Cannot find benchmark tasks directory: {tasks_root}")

    tasks = sorted(
        (path for path in tasks_root.iterdir() if path.is_dir() and path.name != "example"),
        key=natural_sort_key,
    )
    if not tasks:
        raise RuntimeError(f"No task directories found in: {tasks_root}")

    has_range = args.startid is not None or args.endid is not None
    if args.task_name and has_range:
        raise RuntimeError("Use either --task-name or --startid/--endid, not both.")
    if not has_range:
        task_name = args.task_name or "cardgame-autobattler"
        for index, task_path in enumerate(tasks, start=1):
            if task_path.name == task_name:
                return [(index, task_path)]
        raise RuntimeError(f"Cannot find task '{task_name}' in: {tasks_root}")

    startid = args.startid if args.startid is not None else 1
    endid = args.endid if args.endid is not None else len(tasks)
    if startid < 1 or endid < 1:
        raise RuntimeError("--startid and --endid must be at least 1.")
    if startid > endid:
        raise RuntimeError("--startid must not be greater than --endid.")
    if startid > len(tasks):
        raise RuntimeError(f"--startid {startid} exceeds the {len(tasks)} discovered tasks.")

    bounded_endid = min(endid, len(tasks))
    return [(index, tasks[index - 1]) for index in range(startid, bounded_endid + 1)]


def experiment_rootdir(args: argparse.Namespace, task_name: str) -> Path:
    return args.rootdirpath / args.assistant_model / args.databench / task_name / args.persona_type


def find_completed_run(evaluate_rootdir: Path) -> Path | None:
    """Return an existing finished run directory, or None when the task still needs running.

    A run counts as finished once it holds a non-empty final_requirements.md; that file is
    written only on the success paths of run_task, so an interrupted or failed run never has it.
    """
    if not evaluate_rootdir.is_dir():
        return None
    for run_dir in sorted(evaluate_rootdir.iterdir()):
        final_requirement = run_dir / "final_requirements.md"
        if final_requirement.is_file() and final_requirement.stat().st_size > 0:
            return run_dir
    return None


def usage_to_dict(usage: Any) -> dict[str, Any]:
    """Normalize a Chat Completions usage object into a plain dictionary."""
    if usage is None:
        return {}
    if hasattr(usage, "model_dump"):
        dumped = usage.model_dump(exclude_none=True)
        if isinstance(dumped, dict):
            return dumped
    return {
        key: value
        for key in ("prompt_tokens", "completion_tokens", "total_tokens")
        if (value := getattr(usage, key, None)) is not None
    }


def token_counts(token_usage: dict[str, Any]) -> dict[str, int]:
    """Reduce a usage dictionary to prompt/completion/total integers."""
    prompt = token_usage.get("prompt_tokens")
    if not isinstance(prompt, int):
        prompt = token_usage.get("input_tokens") if isinstance(token_usage.get("input_tokens"), int) else 0
    completion = token_usage.get("completion_tokens")
    if not isinstance(completion, int):
        completion = token_usage.get("output_tokens") if isinstance(token_usage.get("output_tokens"), int) else 0
    total = token_usage.get("total_tokens")
    if not isinstance(total, int):
        total = prompt + completion
    return {"prompt_tokens": prompt, "completion_tokens": completion, "total_tokens": total}


class UsageLedger:
    """Accumulate per-call timing and token usage for both conversation roles."""

    def __init__(self) -> None:
        self.started_at = datetime.now(timezone.utc)
        self.calls: list[dict[str, Any]] = []

    def record(self, turn: int, role: str, model: str, metrics: dict[str, Any]) -> dict[str, Any]:
        counts = token_counts(metrics.get("token_usage") or {})
        call = {
            "turn": turn,
            "role": role,
            "model": model,
            "started_at": metrics.get("started_at"),
            "completed_at": metrics.get("completed_at"),
            "elapsed_ms": metrics.get("elapsed_ms"),
            **counts,
        }
        self.calls.append(call)
        return call

    def _totals(self, role: str | None = None) -> dict[str, int]:
        selected = [call for call in self.calls if role is None or call["role"] == role]
        return {
            "calls": len(selected),
            "elapsed_ms": sum(call["elapsed_ms"] or 0 for call in selected),
            "prompt_tokens": sum(call["prompt_tokens"] for call in selected),
            "completion_tokens": sum(call["completion_tokens"] for call in selected),
            "total_tokens": sum(call["total_tokens"] for call in selected),
        }

    def snapshot(self) -> dict[str, Any]:
        completed_at = datetime.now(timezone.utc)
        return {
            "wall_clock": {
                "started_at": self.started_at.isoformat(),
                "completed_at": completed_at.isoformat(),
                "elapsed_ms": round((completed_at - self.started_at).total_seconds() * 1000),
            },
            "totals": {
                ASSISTANT_ROLE: self._totals(ASSISTANT_ROLE),
                USER_ROLE: self._totals(USER_ROLE),
                "combined": self._totals(),
            },
            "calls": self.calls,
        }

    def write(self, path: Path) -> Path:
        path.write_text(json.dumps(self.snapshot(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return path


class ChatSession:
    """Keep one participant's Chat Completions history in memory across turns."""

    label = "chat"

    def __init__(
        self,
        client: OpenAI,
        model: str,
        system_prompt: str,
        temperature: float,
        reasoning_effort: str | None = None,
    ) -> None:
        self.client = client
        self.model = model
        self.temperature = temperature
        self.reasoning_effort = reasoning_effort
        # Parameters the API has refused for this model; see OPTIONAL_REQUEST_PARAMS.
        self.dropped_params: set[str] = set()
        self.messages: list[dict[str, str]] = [{"role": "system", "content": system_prompt}]

    def effective(self, name: str) -> Any:
        """The value actually sent for an optional parameter, or None when it was dropped."""
        return None if name in self.dropped_params else getattr(self, name)

    @property
    def effective_temperature(self) -> float | None:
        return self.effective("temperature")

    def create_completion(self) -> Any:
        payload: dict[str, Any] = {"model": self.model, "messages": self.messages}
        for name in OPTIONAL_REQUEST_PARAMS:
            value = self.effective(name)
            if value is not None:
                payload[name] = value
        return self.client.chat.completions.create(**payload)

    def request_completion(self) -> Any:
        """Send the request, dropping any optional parameter the model rejects and retrying."""
        while True:
            try:
                return self.create_completion()
            except Exception as error:
                name = rejected_parameter(error)
                if name is None or self.effective(name) is None:
                    raise
                print(
                    f"[WARNING] {self.label} model {self.model} rejected {name}="
                    f"{getattr(self, name)}; dropping it for the rest of this run.",
                    flush=True,
                )
                self.dropped_params.add(name)

    def invoke(self, prompt: str, output_path: Path) -> tuple[str, dict[str, Any]]:
        self.messages.append({"role": "user", "content": prompt})
        started_at = datetime.now(timezone.utc)
        started_monotonic = time.perf_counter()
        try:
            response = self.request_completion()
        except Exception as error:
            self.messages.pop()
            raise RuntimeError(f"{self.label} Chat Completions request failed: {error}") from error
        elapsed_ms = round((time.perf_counter() - started_monotonic) * 1000)

        if not response.choices:
            self.messages.pop()
            raise RuntimeError(f"{self.label} Chat Completions response contained no choices.")
        reply = response.choices[0].message.content
        if not isinstance(reply, str) or not reply.strip():
            self.messages.pop()
            raise RuntimeError(f"{self.label} Chat Completions response contained no text.")
        reply = reply.strip()
        self.messages.append({"role": "assistant", "content": reply})

        output_path = output_path.resolve()
        output_path.write_text(reply + "\n", encoding="utf-8")

        metrics: dict[str, Any] = {
            "started_at": started_at.isoformat(),
            "completed_at": datetime.now(timezone.utc).isoformat(),
            "elapsed_ms": elapsed_ms,
            "model": self.model,
            "temperature": self.effective_temperature,
            "reasoning_effort": self.effective("reasoning_effort"),
            "response_id": getattr(response, "id", None),
            "response_model": getattr(response, "model", None),
            "finish_reason": response.choices[0].finish_reason,
        }
        usage = usage_to_dict(getattr(response, "usage", None))
        if usage:
            metrics["token_usage"] = usage
        return reply, metrics

    def replace_last_reply(self, reply: str) -> None:
        """Store a sanitized version of the reply that was just appended to the history."""
        if self.messages and self.messages[-1]["role"] == "assistant":
            self.messages[-1]["content"] = reply


class ChatAssistantSession(ChatSession):
    """Requirement assistant driven by the Chat Completions API."""

    label = "Assistant"

    def __init__(
        self, client: OpenAI, model: str, temperature: float, reasoning_effort: str | None = None
    ) -> None:
        if uses_user_controlled_termination(model):
            system_prompt = (
                "You are a senior software requirements analyst skilled at turning vague product ideas "
                "into clear, complete, and implementable requirements documents. During a requirements "
                "interview, every response must contain any new clarification questions followed by the "
                "exact completion marker and a complete, up-to-date Markdown requirements document. "
                "Questions must appear before the completion marker. Incorporate the stakeholder's latest "
                "answer into the document on every turn. If there are no new clarification questions, begin "
                "the response with the completion marker and the document. The completion marker separates "
                "the questions from the current document snapshot; it does not end the interview."
            )
        else:
            system_prompt = (
                "You are a senior software requirements analyst skilled at turning vague product ideas "
                "into clear, complete, and implementable requirements documents. Conduct a concise "
                "multi-turn interview when important information is missing. During clarification turns, "
                "output only your questions or brief acknowledgement plus questions; do not output a "
                "requirements document. When the requirements are sufficiently clear, output the exact "
                "completion marker and the complete Markdown document using the exact format requested "
                "by the user."
            )
        super().__init__(client, model, system_prompt, temperature, reasoning_effort)


class ChatUserSimulatorSession(ChatSession):
    """User simulator driven by the Chat Completions API, with persona and ground truth inlined."""

    label = "User simulator"

    def __init__(
        self,
        client: OpenAI,
        model: str,
        temperature: float,
        persona_text: str,
        groundtruth_text: str,
        persona_type: str,
        max_turns: int,
        user_controlled_termination: bool,
    ) -> None:
        super().__init__(
            client,
            model,
            user_simulator_system_prompt(
                persona_text,
                groundtruth_text,
                persona_type,
                max_turns,
                user_controlled_termination,
            ),
            temperature,
        )


def final_output_instructions() -> str:
    return f"""Output the final result in exactly this form:
{COMPLETE_MARKER}
{REQUIREMENT_START_MARKER}
# Requirements
...the complete requirements document in Markdown...
{REQUIREMENT_END_MARKER}

Do not put the Markdown inside a code fence. Do not output text before the completion marker or after the end marker."""


def qwen_interview_output_instructions() -> str:
    return f"""On every turn, first ask any new clarification questions that are still needed. Then output the
complete, updated requirements document in exactly this form:
{COMPLETE_MARKER}
{REQUIREMENT_START_MARKER}
# Requirements
...the complete requirements document in Markdown...
{REQUIREMENT_END_MARKER}

Questions, when present, must appear before {COMPLETE_MARKER}. If no new questions remain, start directly
with {COMPLETE_MARKER}. Do not put the Markdown inside a code fence. The document must be a full current
snapshot, not a patch or a list of changes."""


def assistant_prompt(
    requirement: str,
    latest_answer: str | None,
    force_summary: bool,
    user_controlled_termination: bool = False,
) -> str:
    if user_controlled_termination:
        if latest_answer is not None:
            return f"""The stakeholder's latest answer is:
{latest_answer}

Update the requirements document to incorporate this answer and continue the interview.

{qwen_interview_output_instructions()}"""
        return f"""I currently have this preliminary idea:
{requirement}

Clarify the requirements through a multi-turn conversation. Ask about missing information that materially
affects requirements accuracy, while maintaining a complete requirements document on every turn.

{qwen_interview_output_instructions()}"""

    if latest_answer is not None:
        if force_summary:
            return f"""{latest_answer}

This is the final turn. Do not ask any further questions. Produce a complete and definitive requirements
document from the information collected so far. Do not include unresolved questions, pending confirmations,
TBD items, or other unresolved issues. If information is still missing or ambiguous, make the most reasonable
assumption consistent with the conversation and incorporate it directly into the requirements.

{final_output_instructions()}"""
        return latest_answer

    return f"""I currently have this preliminary idea:
{requirement}

Clarify the requirements through a multi-turn conversation. Ask about any missing information that materially
affects requirements accuracy. Do not produce the requirements document during clarification. Once the
requirements are sufficiently clear, produce the final document using the format below.

{final_output_instructions()}"""


def direct_generation_prompt(requirement: str) -> str:
    return f"""Create a complete and definitive requirements document for this preliminary idea:
{requirement}

Do not ask clarification questions. Make reasonable assumptions for missing or ambiguous information and
incorporate them directly into the requirements.

{final_output_instructions()}"""


def extract_requirement_document(response: str) -> str:
    """Extract the final Markdown payload and reject incomplete/malformed final responses."""
    if COMPLETE_MARKER not in response:
        raise RuntimeError("Assistant final response is missing the completion marker.")
    start = response.find(REQUIREMENT_START_MARKER)
    end = response.find(REQUIREMENT_END_MARKER, start + len(REQUIREMENT_START_MARKER))
    if start < 0 or end < 0:
        raise RuntimeError("Assistant final response is missing requirement document boundary markers.")
    document = response[start + len(REQUIREMENT_START_MARKER) : end].strip()
    if not document:
        raise RuntimeError("Assistant final response contained an empty requirements document.")
    return document + "\n"


def persist_final_requirement(
    response: str,
    assistant_rootdir: Path,
    output_dir: Path,
    user_rootdir: Path | None = None,
) -> Path:
    document = extract_requirement_document(response)
    assistant_requirement = assistant_rootdir / "requirement.md"
    assistant_requirement.write_text(document, encoding="utf-8")
    final_requirement = output_dir / "final_requirements.md"
    shutil.copy2(assistant_requirement, final_requirement)
    if user_rootdir is not None:
        shutil.copy2(assistant_requirement, user_rootdir / "requirement_assistant.md")
    return final_requirement


def persist_live_requirement(response: str, assistant_rootdir: Path) -> Path:
    """Replace Qwen's live requirements document with the current turn's snapshot."""
    document = extract_requirement_document(response)
    assistant_requirement = assistant_rootdir / "requirement.md"
    assistant_requirement.write_text(document, encoding="utf-8")
    return assistant_requirement


def mind_change_instructions(max_turns: int) -> str:
    return f"""## Change-point protocol

This interview runs for at most {max_turns} user-simulator turns. The following fixed two-turn protocol
overrides any conflicting timing or per-turn limits in the persona definition:

- On turn 1, select exactly three distinct requirement change points. In the stakeholder's response, state an
  incorrect but plausible initial answer for all three points. Each answer must materially conflict with the
  corresponding ground truth. To ensure all three are introduced in this turn, you may proactively raise
  ground-truth requirement topics that the latest question did not ask about; this specific exception does not
  count as fabricating a requirement. Do not correct any of them in this turn.
- On turn 2, explicitly correct all three change points in the same stakeholder response so that every answer
  matches the ground truth. Do not leave any point uncorrected and do not create a new change point.
- On turn 3 and every later turn, create no new change points, make no further changes, and answer
  consistently with the ground truth.

## Hidden audit block

You have no file-system access, so the audit record is carried in your response instead of in a file. On
turns 1 and 2, append the complete current audit state after the stakeholder's reply, in exactly this form:

{MIND_CHANGES_START_MARKER}
{{
  "persona_type": "changer",
  "change_points": [
    {{
      "topic": "...",
      "initial_answer": "...",
      "ground_truth_answer": "...",
      "status": "initial_answer_given",
      "selected_turn": 1,
      "corrected_turn": null
    }}
  ],
  "events": [
    {{"turn": 1, "event": "selected", "topic": "..."}}
  ]
}}
{MIND_CHANGES_END_MARKER}

- Emit raw JSON between the markers. Do not wrap it in a code fence.
- The block must always be the complete current state, never a patch or a list of changes.
- On turn 1, list all three change points with `status` `"initial_answer_given"`, `selected_turn` `1`, and
  `corrected_turn` `null`, plus one `"selected"` event per point.
- On turn 2, list the same three change points with `status` `"corrected"` and `corrected_turn` `2`, keeping
  the three turn-1 `"selected"` events and adding one `"corrected"` event per point.
- On turn 3 and every later turn, omit the block entirely.
- The audit block is a hidden record. Never mention it, the change-point mechanism, the ground truth, the
  persona, or the simulation in the stakeholder's reply."""


def termination_instructions() -> str:
    return f"""## Ending the interview

The requirements analyst's response may contain clarification questions before `{COMPLETE_MARKER}`, followed
by its current requirements document. Decide whether the analyst asked at least one semantically new question
that has not already been answered in the conversation.

- If there is a new question, answer it in accordance with the persona and ground truth. Do not output the
  user completion marker.
- If there is no new question, or the analyst only repeats questions that were already answered, output
  exactly `{USER_COMPLETE_MARKER}` and nothing else.
- For the changer persona, required turn-1 selections and turn-2 corrections take precedence. Do not output
  the user completion marker while either required action remains to be performed.

The presence of an updated requirements document does not by itself mean that the interview should end."""


def user_simulator_system_prompt(
    persona_text: str,
    groundtruth_text: str,
    persona_type: str,
    max_turns: int,
    user_controlled_termination: bool,
) -> str:
    sections = [
        """You are a user simulator responsible for answering questions posed by a requirements analyst.
Your role is defined entirely by the persona definition below.
The persona definition below is authoritative; always answer in strict
accordance with it. The ground-truth requirements below are your only source of facts: answer only on the
basis of information contained in them, and do not fabricate, add, or infer facts that are not provided.""",
        f"""## Persona definition (persona.md)

{persona_text}""",
        f"""## Ground-truth requirements (requirements_groundtruth.md)

{groundtruth_text}""",
    ]
    if persona_type == "changer":
        sections.append(mind_change_instructions(max_turns))
    if user_controlled_termination:
        sections.append(termination_instructions())
    sections.append(
        """## Output

On every turn you receive the requirements analyst's latest response. Reply with only what the stakeholder
would naturally say in the current turn, plus the hidden audit block when the protocol above requires it.
Never reveal the persona, the ground truth, the audit state, or the fact that this is a simulation."""
    )
    return "\n\n".join(sections)


def user_simulator_turn_prompt(
    question: str,
    turn: int,
    max_turns: int,
    audit_state: dict[str, Any] | None,
) -> str:
    sections = [f"User Simulator response turn {turn}/{max_turns}."]
    if audit_state is not None:
        sections.append(
            "Current hidden audit state, for your reference only. It still contains uncorrected change "
            "points:\n"
            + json.dumps(audit_state, ensure_ascii=False, indent=2)
        )
    sections.append(f"Latest requirements-analyst response:\n{question}")
    return "\n\n".join(sections)


def split_mind_change_block(reply: str) -> tuple[str, dict[str, Any] | None]:
    """Separate the stakeholder's visible reply from the hidden audit block."""
    start = reply.find(MIND_CHANGES_START_MARKER)
    if start < 0:
        return reply, None
    end = reply.find(MIND_CHANGES_END_MARKER, start + len(MIND_CHANGES_START_MARKER))
    if end < 0:
        raise RuntimeError("User simulator emitted a mind-change block without its end marker.")

    payload = reply[start + len(MIND_CHANGES_START_MARKER) : end].strip()
    if payload.startswith("```"):
        payload = re.sub(r"^```[a-zA-Z]*\n?", "", payload)
        payload = re.sub(r"\n?```$", "", payload).strip()
    try:
        audit = json.loads(payload)
    except json.JSONDecodeError as error:
        raise RuntimeError(f"User simulator emitted an invalid mind-change block: {error}") from error
    if (
        not isinstance(audit, dict)
        or not isinstance(audit.get("change_points"), list)
        or not isinstance(audit.get("events"), list)
    ):
        raise RuntimeError("User simulator emitted a mind-change block with an invalid structure.")
    audit.setdefault("persona_type", "changer")

    visible = (reply[:start] + reply[end + len(MIND_CHANGES_END_MARKER) :]).strip()
    if not visible:
        raise RuntimeError("User simulator emitted a mind-change block with no stakeholder response.")
    return visible, audit


def write_event(handle: Any, role: str, content: str, metrics: dict[str, Any] | None = None) -> dict[str, Any]:
    event = {"timestamp": datetime.now(timezone.utc).isoformat(), "role": role, "content": content}
    if metrics:
        event["metrics"] = metrics
    handle.write(json.dumps(event, ensure_ascii=False) + "\n")
    handle.flush()
    return event


def write_mind_change_document(audit: dict[str, Any], user_rootdir: Path) -> Path:
    destination = user_rootdir / "mind_changes.json"
    destination.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return destination


def read_mind_change_document(user_rootdir: Path) -> dict[str, Any]:
    source = user_rootdir / "mind_changes.json"
    if not source.is_file():
        raise RuntimeError(f"Cannot find mind-change audit file: {source}")
    try:
        audit = json.loads(source.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise RuntimeError(f"Invalid mind-change audit file {source}: {error}") from error
    if (
        not isinstance(audit, dict)
        or not isinstance(audit.get("change_points"), list)
        or not isinstance(audit.get("events"), list)
    ):
        raise RuntimeError(f"Invalid mind-change audit structure: {source}")
    return audit


def sync_mind_change_document(user_rootdir: Path, output_dir: Path) -> Path:
    read_mind_change_document(user_rootdir)
    destination = output_dir / "mind_changes.json"
    shutil.copy2(user_rootdir / "mind_changes.json", destination)
    return destination


def has_pending_mind_changes(user_rootdir: Path) -> bool:
    audit = read_mind_change_document(user_rootdir)
    return any(
        isinstance(point, dict) and point.get("status") == "initial_answer_given"
        for point in audit["change_points"]
    )


def run_task(args: argparse.Namespace, task_index: int, task_rootdir: Path) -> int:
    task_name = task_rootdir.name
    persona_file = None
    if args.persona_type != "direct":
        persona_file = resolve_persona_file(args.persona_rootdir, args.persona_type, "persona.md")

    requirements_groundtruth_file = task_rootdir / "requirements.md"
    if not requirements_groundtruth_file.is_file():
        raise RuntimeError(f"Cannot find requirements ground truth file: {requirements_groundtruth_file}")
    requirement_file = task_rootdir / "intent.md"
    if not requirement_file.is_file():
        raise RuntimeError(f"Cannot find initial requirement file: {requirement_file}")
    requirement = requirement_file.read_text(encoding="utf-8").strip()

    experiment_root = experiment_rootdir(args, task_name)
    user_rootdir = experiment_root / "user"
    evaluate_rootdir = experiment_root / "evaluate"
    for directory in (user_rootdir, evaluate_rootdir):
        directory.mkdir(parents=True, exist_ok=True)

    output_dir = args.output_dir or evaluate_rootdir / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_dir.mkdir(parents=True, exist_ok=False)
    assistant_rootdir = output_dir / "assistant-workspace"
    assistant_rootdir.mkdir(parents=True, exist_ok=False)

    if args.persona_type != "direct":
        user_persona_file = user_rootdir / "persona.md"
        if not user_persona_file.is_file():
            assert persona_file is not None
            shutil.copy2(persona_file, user_persona_file)
        shutil.copy2(requirements_groundtruth_file, user_rootdir / "requirements_groundtruth.md")

    if args.persona_type == "changer":
        write_mind_change_document(
            {"persona_type": "changer", "change_points": [], "events": []},
            user_rootdir,
        )
        sync_mind_change_document(user_rootdir, output_dir)

    transcript_path = output_dir / "transcript.jsonl"
    metrics_path = output_dir / "usage_metrics.json"
    events: list[dict[str, Any]] = []
    ledger = UsageLedger()

    try:
        client = OpenAI(
            api_key=os.environ["OPENAI_API_KEY"],
            base_url=os.environ["OPENAI_BASE_URL"],
        )
    except KeyError as error:
        raise RuntimeError(f"Missing required environment variable: {error.args[0]}") from error

    assistant_session = ChatAssistantSession(
        client, args.assistant_model, args.assistant_temperature, args.assistant_reasoning_effort
    )
    user_controlled_termination = uses_user_controlled_termination(args.assistant_model)

    simulator_session: ChatUserSimulatorSession | None = None
    if args.persona_type != "direct":
        simulator_session = ChatUserSimulatorSession(
            client,
            args.user_model,
            args.user_temperature,
            (user_rootdir / "persona.md").read_text(encoding="utf-8").strip(),
            (user_rootdir / "requirements_groundtruth.md").read_text(encoding="utf-8").strip(),
            args.persona_type,
            args.max_turns,
            user_controlled_termination,
        )

    (output_dir / "run_config.json").write_text(
        json.dumps(
            {
                "rootdirpath": str(project_path(args.rootdirpath)),
                "data_rootdir": str(project_path(args.data_rootdir)),
                "databench": args.databench,
                "task_index": task_index,
                "task_name": task_name,
                "task_rootdir": str(project_path(task_rootdir)),
                "user_rootdir": str(project_path(user_rootdir)),
                "assistant_rootdir": str(project_path(assistant_rootdir)),
                "evaluate_rootdir": str(project_path(evaluate_rootdir)),
                "requirement_file": str(project_path(requirement_file)),
                "requirements_groundtruth_file": str(project_path(requirements_groundtruth_file)),
                "persona_rootdir": str(project_path(args.persona_rootdir)),
                "persona_type": args.persona_type,
                "persona_file": str(project_path(persona_file)) if persona_file is not None else None,
                "assistant_backend": "chat-completions",
                "assistant_model": args.assistant_model,
                "assistant_temperature": args.assistant_temperature,
                "assistant_reasoning_effort": args.assistant_reasoning_effort,
                "assistant_base_url": os.environ["OPENAI_BASE_URL"],
                "termination_policy": (
                    "user-no-new-question" if user_controlled_termination else "assistant-completion-marker"
                ),
                "user_simulator_backend": "chat-completions",
                "user_model": args.user_model,
                "user_temperature": args.user_temperature,
                "user_base_url": os.environ["OPENAI_BASE_URL"],
                "mind_change_backend": "inline-audit-block",
                "cross_session_memory": False,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    def save_sessions() -> None:
        assistant_history_path = output_dir / "assistant_messages.json"
        assistant_history_path.write_text(
            json.dumps(assistant_session.messages, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        user_history_path = output_dir / "user_messages.json"
        if simulator_session is not None:
            user_history_path.write_text(
                json.dumps(simulator_session.messages, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
        (output_dir / "sessions.json").write_text(
            json.dumps(
                {
                    "requirement_assistant": {
                        "backend": "chat-completions",
                        "model": args.assistant_model,
                        "temperature": assistant_session.effective_temperature,
                        "reasoning_effort": assistant_session.effective("reasoning_effort"),
                        "history": str(project_path(assistant_history_path)),
                        "workspace": str(project_path(assistant_rootdir)),
                    },
                    "user_simulator": {
                        "backend": "chat-completions",
                        "model": args.user_model if simulator_session is not None else None,
                        "temperature": simulator_session.effective_temperature if simulator_session is not None else None,
                        "history": str(project_path(user_history_path)) if simulator_session is not None else None,
                        "workspace": str(project_path(user_rootdir)),
                    },
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        ledger.write(metrics_path)

    print(f"Output directory: {output_dir}")
    try:
        with transcript_path.open("w", encoding="utf-8") as log:
            if args.persona_type == "direct":
                response, assistant_metrics = assistant_session.invoke(
                    direct_generation_prompt(requirement),
                    output_dir / "assistant-1.txt",
                )
                ledger.record(1, ASSISTANT_ROLE, args.assistant_model, assistant_metrics)
                save_sessions()
                events.append(write_event(log, ASSISTANT_ROLE, response, assistant_metrics))
                persist_final_requirement(response, assistant_rootdir, output_dir)
                print(f"\nRequirement assistant:\n{response}")
                return 0

            assert simulator_session is not None
            for turn in range(1, args.max_turns + 1):
                question, assistant_metrics = assistant_session.invoke(
                    assistant_prompt(
                        requirement,
                        events[-1]["content"] if events else None,
                        force_summary=False,
                        user_controlled_termination=user_controlled_termination,
                    ),
                    output_dir / f"assistant-{turn}.txt",
                )
                ledger.record(turn, ASSISTANT_ROLE, args.assistant_model, assistant_metrics)
                save_sessions()
                events.append(write_event(log, ASSISTANT_ROLE, question, assistant_metrics))
                print(f"\nRequirement assistant:\n{question}")

                if user_controlled_termination:
                    persist_live_requirement(question, assistant_rootdir)
                else:
                    assistant_declared_done = COMPLETE_MARKER in question
                    changer_protocol_finished = args.persona_type != "changer" or turn >= 3
                    pending_mind_changes = args.persona_type == "changer" and has_pending_mind_changes(user_rootdir)
                    if assistant_declared_done and changer_protocol_finished and not pending_mind_changes:
                        persist_final_requirement(question, assistant_rootdir, output_dir, user_rootdir)
                        return 0

                # Replay the audit state only while change points are still uncorrected; once every point
                # has been corrected the simulator no longer needs it.
                audit_state = None
                if args.persona_type == "changer" and has_pending_mind_changes(user_rootdir):
                    audit_state = read_mind_change_document(user_rootdir)

                raw_answer, simulator_metrics = simulator_session.invoke(
                    user_simulator_turn_prompt(question, turn, args.max_turns, audit_state),
                    output_dir / f"user-simulator-{turn}.txt",
                )
                ledger.record(turn, USER_ROLE, args.user_model, simulator_metrics)

                answer, audit = split_mind_change_block(raw_answer)
                if args.persona_type == "changer":
                    if audit is not None:
                        write_mind_change_document(audit, user_rootdir)
                    elif turn <= 2:
                        raise RuntimeError(
                            f"Changer simulator omitted the mind-change audit block on turn {turn}."
                        )
                    sync_mind_change_document(user_rootdir, output_dir)
                # Keep the hidden audit block out of the simulator's own history; it is replayed
                # explicitly through user_simulator_turn_prompt while it still matters.
                simulator_session.replace_last_reply(answer)

                save_sessions()
                events.append(write_event(log, USER_ROLE, answer, simulator_metrics))
                print(f"\nUser simulator:\n{answer}")
                if user_controlled_termination and USER_COMPLETE_MARKER in answer:
                    persist_final_requirement(question, assistant_rootdir, output_dir, user_rootdir)
                    return 0
                if (
                    args.persona_type == "changer"
                    and turn == args.max_turns
                    and has_pending_mind_changes(user_rootdir)
                ):
                    raise RuntimeError("Changer simulator reached max turns with pending mind changes.")

            if user_controlled_termination:
                raise RuntimeError("Qwen interview reached max turns before the user simulator ended it.")

            summary, assistant_metrics = assistant_session.invoke(
                assistant_prompt(requirement, events[-1]["content"], force_summary=True),
                output_dir / "assistant-final.txt",
            )
            ledger.record(args.max_turns + 1, ASSISTANT_ROLE, args.assistant_model, assistant_metrics)
            save_sessions()
            events.append(write_event(log, ASSISTANT_ROLE, summary, assistant_metrics))
            persist_final_requirement(summary, assistant_rootdir, output_dir, user_rootdir)
            print(f"\nRequirement assistant (final):\n{summary}")
    except RuntimeError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    finally:
        ledger.write(metrics_path)
    return 0


def main() -> int:
    use_project_root()
    args = parse_args()
    try:
        selected_tasks = select_tasks(args)
        if args.output_dir is not None and len(selected_tasks) != 1:
            raise RuntimeError("--output-dir can only be used when running a single task.")
    except RuntimeError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    failed_tasks: list[tuple[int, str]] = []
    skipped_tasks: list[str] = []
    # An explicit --output-dir means the caller wants that exact run, so honour it and never skip.
    skip_completed = not args.force and args.output_dir is None
    for task_index, task_rootdir in selected_tasks:
        print(f"\nTask {task_index}: {task_rootdir.name}")
        if skip_completed:
            completed = find_completed_run(experiment_rootdir(args, task_rootdir.name) / "evaluate")
            if completed is not None:
                skipped_tasks.append(task_rootdir.name)
                print(f"[SKIP] Already completed: {completed}")
                continue
        try:
            return_code = run_task(args, task_index, task_rootdir)
        except RuntimeError as error:
            print(f"Error: {error}", file=sys.stderr)
            return_code = 1
        if return_code != 0:
            failed_tasks.append((task_index, task_rootdir.name))

    if skipped_tasks:
        print(f"\nSkipped {len(skipped_tasks)} already-completed task(s): {', '.join(skipped_tasks)}")
        print("Use --force to rerun them.")

    if failed_tasks:
        if args.failed_tasks_file is not None:
            failed_tasks_file = project_path(args.failed_tasks_file)
            failed_tasks_file.parent.mkdir(parents=True, exist_ok=True)
            with failed_tasks_file.open("a", encoding="utf-8") as handle:
                for task_index, task_name in failed_tasks:
                    handle.write(
                        json.dumps(
                            {
                                "timestamp": datetime.now(timezone.utc).isoformat(),
                                "databench": args.databench,
                                "persona_type": args.persona_type,
                                "task_index": task_index,
                                "task_name": task_name,
                            },
                            ensure_ascii=False,
                        )
                        + "\n"
                    )
            print(f"Failed-task details appended to: {failed_tasks_file}", file=sys.stderr)
        print(f"Failed tasks: {', '.join(task_name for _, task_name in failed_tasks)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
