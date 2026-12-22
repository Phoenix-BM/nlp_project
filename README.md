# Benchmarking Multi-Turn Clarification for Code Repository Generation

Final project for CSC6052 Natural Language Processing (CUHK-Shenzhen, Fall 2026), Track D.

**Question.** When a model turns a one-sentence request into the requirements document for a game repository, how much more accurate is the document if the model first clarifies the request with the user, and what does the conversation cost?

**Headline number.** On 140 GameCraft-Bench requests, clarifying with a cooperative simulated user raises the share of reference items covered from 0.291 to 0.601 for GLM-5.3, from 0.207 to 0.575 for DeepSeek-V4-Pro and from 0.052 to 0.333 for Qwen3-235B-A22B. With a terse or mind-changing user the gain shrinks to between 0.09 and 0.19.

We provide code for reproducing the result tables and figures by `bash reproduce.sh`.

## Main table

Means over 140 tasks. Cov. is the share of reference checklist items that the final document covers. Contra. is the share it contradicts. EQR is the share of questions whose answer settles at least one checklist item. Kept is the share of settled items that the document covers.

| Model | User | Cov. | Gain vs. direct | Contra. | Rounds | EQR | Kept | Model tokens | With user |
|---|---|---|---|---|---|---|---|---|---|
| GLM-5.3 | Direct | 0.291 | | 3.1% | | | | 7.2k | 7.2k |
| | Expert | 0.601 | +0.310 | 0.2% | 2.3 | 0.50 | 0.96 | 9.9k | 26.3k |
| | Vague | 0.421 | +0.130 | 1.2% | 5.5 | 0.17 | 0.94 | 14.2k | 52.2k |
| | Mind changer | 0.418 | +0.128 | 1.0% | 3.8 | 0.22 | 0.95 | 11.0k | 40.4k |
| DeepSeek-V4-Pro | Direct | 0.207 | | 3.2% | | | | 3.2k | 3.2k |
| | Expert | 0.575 | +0.368 | 0.3% | 2.8 | 0.46 | 0.95 | 9.4k | 29.3k |
| | Vague | 0.384 | +0.177 | 1.0% | 6.6 | 0.17 | 0.93 | 15.8k | 62.4k |
| | Mind changer | 0.396 | +0.189 | 0.8% | 4.7 | 0.22 | 0.93 | 12.4k | 46.5k |
| Qwen3-235B-A22B | Direct | 0.052 | | 0.9% | | | | 1.6k | 1.6k |
| | Expert | 0.333 | +0.282 | 0.1% | 3.3 | 0.57 | 0.79 | 14.9k | 52.7k |
| | Vague | 0.140 | +0.089 | 0.5% | 5.1 | 0.26 | 0.79 | 23.9k | 74.4k |
| | Mind changer | 0.156 | +0.104 | 0.4% | 4.5 | 0.26 | 0.79 | 20.0k | 69.5k |


## Repository layout

```
data/gamecraft-bench/<task>/                        140 cases: intent.md, requirements.md (private reference), atomic.json (checklist)
persona/{expert,vague,changer}/persona.md           prompts of the three simulated user types
conversation/run_dialogue_chat.py                   dialogue harness for both conditions
evaluation/                                         judge scripts: question extraction, question labels, document labels
analysis/                                           collection, tables, figures, audits (this project)
scripts/                                            commands for new runs
results/                                            input files of the analysis, tables and figures are written here
```

## Reproducing the results

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
bash reproduce.sh
```

This needs no API access. It runs `analysis/make_tables.py`, `analysis/make_appendix_tables.py`, `analysis/make_figures.py` and `analysis/score_audit.py`.

To analyse a new set of runs, point the two scripts below at its results folder. The `--out` options keep the reported tables untouched.

```bash
python analysis/collect_runs.py runs --out runs
python analysis/check_judge_evidence.py runs --out runs/judge_evidence.json
```

## Run the experiment again

New runs call model APIs and cost money. `scripts/run_experiments.sh` lists the commands for the four conditions and the three judge passes. It needs an OpenAI-compatible endpoint. New runs and their tables go to `runs/`, so the reported results are not overwritten.

```bash
export OPENAI_API_KEY=...  OPENAI_BASE_URL=...
bash scripts/run_experiments.sh          # prints the commands, add --execute to run them
```

## Models and settings

| Role | Model ID | Temperature |
|---|---|---|
| Model under test | `glm-5.3` | 0 |
| Model under test | `deepseek-v4-pro` | 0 |
| Model under test | `qwen3-235b-a22b` | 0 |
| Simulated user | `gpt-5.6-sol` | 1.0 |
| Judge | `deepseek-v4.1-flash` | 0 |


Each of the 1,680 cells (140 tasks, 3 models, 4 conditions) holds one finished run. The runs used 20.1M tokens of the models under test and 45.1M tokens of the user simulator. Judge calls were not logged.

Qwen3 runs under a variant protocol of the harness. It writes a full document snapshot in every round and the simulated user ends the dialogue when no new question arrives. Comparisons within a model are unaffected. Comparisons between Qwen3 and the other two models should be read with care.

## Audits

- `analysis/check_judge_evidence.py` looks up every piece of evidence that the judge quotes. The quote is found verbatim for 91.0% of 136,148 covered labels and 92.6% of 3,894 contradicted labels.

## Use of generative AI

The evaluated models, the simulated user and the judge are language models.
