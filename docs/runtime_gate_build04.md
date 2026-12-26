# COAI Name That LLM — Build 03/04 Runtime Gate

## Runtime evidence

- Notebook: `notebook978e9d2307`
- Environment: Private, CPU (`Accelerator=None`), Internet Off
- Build 03 receipt: `20261226T223640Z`
- Build 03 elapsed time: `343.96 s`
- E01 Schema: PASS
- E02 Group Leakage: PASS
- E03 CPU Baseline/OOF: PASS
- Best model: character TF-IDF `(2,4)`, `min_df=2`, `C=1.0`
- OOF balanced accuracy: `0.3107829978`
- Five-fold standard deviation: `0.0152209733`
- Leaderboard tuning: disabled

## Build 04 contract gate

- Verdict: PASS
- Output columns: `id`, `model`
- Null values: `0`
- IDs unique: `true`
- Evidence archive readable: `true`
- Official upload: `false`
- `submit_allowed`: `false`

## Limitation

The attached Kaggle runtime exposed a test file with 3 rows. The generated
Parquet is therefore a real-model smoke artifact, not evidence of a complete
official competition submission. A final submission remains blocked until the
official full test contract and row count are independently verified.

## Stop / kill criteria

Keep submission blocked if the official test row count or schema differs,
Internet is enabled, the notebook is not private, any E01-E03 gate fails, or
the full runtime exceeds the competition limit.
