# Kaggle Competition Standard

This checklist follows the official [Name That LLM competition description](https://www.kaggle.com/competitions/name-that-llm/overview/description) and [data specification](https://www.kaggle.com/competitions/name-that-llm/data).

## Required submission conditions

- Submission is made from a Kaggle Notebook, not by direct file upload.
- Notebook is Private.
- Internet access is disabled.
- CPU or GPU runtime is at most 9 hours.
- The notebook reads `/kaggle/input/competitions/name-that-llm/test.csv`.
- The notebook writes `/kaggle/working/submission.parquet`.
- The output has exactly `id` and `model` columns.
- Every test `id` appears exactly once and no value is null.
- Every `model` is exactly one of the 18 official labels.

## Runtime interpretation

Interactive Kaggle sessions intentionally expose only three test rows. During
submission scoring, Kaggle reruns the notebook against the hidden test set of
approximately 4,000 passages. Therefore a three-row local artifact is a smoke
test, not a leaderboard submission receipt.

## Current project status

- Build 03 grouped validation: PASS.
- Build 04 local submission contract: PASS.
- Official full hidden-test rerun: pending Kaggle Save Version/Submit action.
- Formal submission: NO-GO until the owner explicitly authorizes it.
