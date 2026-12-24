# Evidence Gates

## E01 — Schema

Required evidence:

- exactly one schema-matched `train.csv`
- `test.csv` exists
- non-null, unique IDs
- non-null train text, labels, and prompt groups
- exactly 18 observed classes
- row counts and selected columns recorded in `schema_audit.json`

Failure state: `BLOCKED`.

## E02 — Group Leakage

Required evidence:

- `prompt_id` is selected explicitly
- no null group keys
- five StratifiedGroupKFold splits
- no group appears in both train and validation within a fold
- complete OOF coverage
- fold warnings are preserved

Failure state: `BLOCKED`.

## E03 — CPU Baseline and OOF

Required evidence:

- unweighted and balanced LinearSVC baselines
- OOF CSV for each variant
- per-fold class support and recall
- balanced accuracy and diagnostics
- stable sampled IDs for k=2 diagnostics
- independent preflight and verification exit code 0

Failure state: `BLOCKED`.

## Submission boundary

Build 02.5 never submits to Kaggle. Any future submission requires a separate, explicit review of the evidence and competition rules.
