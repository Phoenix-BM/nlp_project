#!/usr/bin/env bash
# Commands that produce the raw runs of the study and their judge labels.
# They call model APIs and cost money, so the script only prints them unless --execute is given.
#
#   export OPENAI_API_KEY=...  OPENAI_BASE_URL=...      # any OpenAI-compatible endpoint
#   bash scripts/run_experiments.sh [--execute]
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

PYTHON="${PYTHON:-python3}"
MODELS=("glm-5.3" "deepseek-v4-pro" "qwen3-235b-a22b")   # API model IDs of your endpoint
CONDITIONS=("direct" "expert" "vague" "changer")
USER_MODEL="gpt-5.6-sol"
JUDGE_MODEL="deepseek-v4.1-flash"
OUT="runs"   # new runs stay apart from the reported results/

run() {
  echo "+ $*"
  if [[ "${EXECUTE:-0}" == "1" ]]; then "$@"; fi
}
[[ "${1:-}" == "--execute" ]] && EXECUTE=1

for model in "${MODELS[@]}"; do
  # 1. Generation. One run per task and condition, model at temperature 0, simulator at 1.0, cap of 20 rounds.
  for condition in "${CONDITIONS[@]}"; do
    run "${PYTHON}" conversation/run_dialogue_chat.py --rootdirpath "${OUT}" \
      --assistant-model "${model}" --assistant-temperature 0 \
      --user-model "${USER_MODEL}" --user-temperature 1.0 \
      --databench gamecraft-bench --startid 1 --endid 140 \
      --persona-type "${condition}" --max-turns 20
  done
  # 2. Judge pass one. Split model turns into atomic questions and pair them with answers.
  run "${PYTHON}" evaluation/batch_pair_QA.py "${OUT}/${model}" --model "${JUDGE_MODEL}" --benches gamecraft-bench
  # 3. Judge passes two and three. Label questions and label every checklist item against the document.
  run "${PYTHON}" evaluation/batch_metrics_eval.py "${OUT}/${model}" --model "${JUDGE_MODEL}" \
    --metrics reqalign question --benches gamecraft-bench
done

# 4. Collect and analyse.
run "${PYTHON}" analysis/collect_runs.py "${OUT}" --out "${OUT}"
run "${PYTHON}" analysis/make_tables.py --summary "${OUT}" --out "${OUT}"
