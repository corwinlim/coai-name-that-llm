# COAI Build 02.5 — Name That LLM

Fail-closed Kaggle execution package for the COAI Name That LLM baseline.

## Scope

This repository contains the reproducible Kaggle notebook:

- `COAI_Build025_Kaggle_FailClosed.ipynb`

The notebook performs:

1. E01 schema and data discovery checks.
2. E02 prompt-grouped cross-validation with leakage checks.
3. E03 CPU TF-IDF + LinearSVC baselines with OOF receipts.
4. Independent structural and metric verification.
5. Evidence ZIP creation, including a fail-closed status receipt.

The official Kaggle data is deliberately not included.

## Verified run

The latest private Kaggle draft run completed with:

- verdict: `PASS`
- stage: `COMPLETE`
- errors: `[]`
- E01: `PASS`
- E02: `PASS`
- E03: `PASS`
- independent preflight exit: `0`
- independent verification exit: `0`
- evidence archive: `COAI_Build025_Kaggle_Evidence.zip` (278431 bytes)

Observed input files were `train.csv` and `test.csv` under the official competition input path. The run used CPU only and Internet disabled.

## Reproduction

Open the notebook in Kaggle, keep it Private, set Accelerator to None, disable Internet, attach the official competition input, and use Run All.

The notebook writes all temporary artifacts to `/kaggle/working`. It does not upload a submission or call the Kaggle competition submission API.

## Boundaries

This is a research and competition engineering artifact. It is not a clinical or production deployment. Kaggle raw data, generated OOF files, status receipts, and ZIP evidence are not committed to this repository.
