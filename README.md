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


## Build 02.5 hardening re-run

The fail-closed notebook was re-audited and re-run after fixing embedded-string escaping. The run now binds overall PASS to E01/E02/E03, zero baseline exit, train/test ID disjointness, and required-artifact completeness. Verified receipt: `verdict=PASS`, `stage=COMPLETE`, `errors=[]`, `gates={E01:E02:E03:PASS}`, `hardening_checks` all true, archive size 278531 bytes. No submission was produced or uploaded.


## Build 02.6 submission smoke test

Local smoke test completed without Kaggle submission: `submission.parquet` exists, 1,749 bytes, columns exactly `id` and `model`, 3 rows, zero nulls, and unique IDs. This is a format/runtime check only; it is not a competition submission or leaderboard result.


## Build 03 — competition-strength experiments

Build 03 is an offline, evidence-first ablation stage. The selection rule is fixed before reading any leaderboard result:

1. Keep StratifiedGroupKFold(n_splits=5, random_state=42) and the existing prompt_id grouping.
2. Compare the locked baseline against character n-gram ranges (2,4), (2,5), (3,5), word n-grams on/off, min_df in {1,2}, and LinearSVC C in {0.5,1.0,2.0}.
3. Record OOF balanced accuracy, fold mean/std, per-class recall, group leakage checks, runtime, and artifact hashes for every run.
4. Select only by grouped OOF performance with a stability tie-breaker; public leaderboard feedback is excluded from tuning.
5. Re-run the selected configuration from a clean Kaggle session, then regenerate the local submission.parquet smoke artifact. Formal submission remains gated separately.

Stop criteria: any group overlap, OOF coverage failure, nonzero baseline exit, runtime beyond the competition limit, or missing evidence artifact blocks promotion.


Build 03 runner correction: the notebook now executes one explicit sensitivity grid, records every candidate from `e03_results.json`, and selects the winner by grouped OOF Balanced Accuracy with elapsed-time tie-break. Duplicate pseudo-config runs were removed.


## Build 03 runtime acceptance

Promotion requires one clean Kaggle run with Internet off and CPU only. The run must emit `build03_ablation_status.json` containing a unique UTC `run_id`, all valid sensitivity candidates, the selected candidate, elapsed runtime, and strict E01/E02/E03 gate snapshot. Any submission artifact, missing candidate, invalid score, nonzero baseline, or non-PASS gate blocks promotion. Build 04 may begin only after this receipt is independently inspected.


## Optimized Build 03 execution prompt

Use this prompt when starting a clean Kaggle run:

> Execute COAI Build 03 in the attached official environment. Keep the Notebook private, accelerator CPU/None, and Internet disabled. Run the existing E01-E03 pipeline first. Stop immediately if schema, group isolation, OOF coverage, baseline exit, or strict gate checks fail. If and only if E01/E02/E03 are strict PASS, run the controlled sensitivity grid once in a fresh UTC run directory. Record every valid candidate with grouped OOF Balanced Accuracy, fold scores, fold mean/std, runtime, and artifact hashes. Select by highest grouped OOF Balanced Accuracy, then lowest fold standard deviation, then lowest runtime. Never use leaderboard feedback, never create a submission artifact during Build 03, and never upload or submit anything. Emit `build03_ablation_status.json`; the final response must report PASS/HOLD/NO-GO, evidence paths, candidate count, selected configuration, uncertainty summary, and stop criteria.

This prompt is operationally bounded: it separates validation, ablation, selection, and submission, and makes failure behavior explicit.


## Build-to-Ship release gate

Ship is complete only when all of the following are evidenced:

- Build 03 runtime receipt exists and reports strict E01/E02/E03 PASS.
- The selected candidate includes grouped OOF Balanced Accuracy, fold scores, fold mean/std, runtime, and uncertainty summary.
- A clean rerun reproduces the selected configuration without leaderboard tuning.
- Submission smoke format is validated locally, but no competition upload is performed in this phase.
- Repository contains code, README, gate definitions, and reproducibility instructions only; no Kaggle raw data, private outputs, credentials, or submission artifact is committed.
- The final handoff states the exact commit SHA, evidence receipt names, unresolved HOLD items, and explicit NO-GO submission status.

Ship status remains HOLD until the real Build 03 receipt is available. This is an evidence boundary, not a code-completeness claim.


## Build 04 — final submission gate

The notebook now emits `build04_final_gate.json`. It checks for a real Build 03 receipt, candidate count, uncertainty summary, local `submission.parquet` schema, row/null/ID integrity, and explicitly records `submit_allowed=false`. Build 04 never uploads, submits, or changes competition state. A PASS here means submission readiness evidence is complete; it is not a Kaggle submission receipt.

### Latest runtime evidence

The latest private Kaggle runtime is summarized in [`docs/runtime_gate_build04.md`](docs/runtime_gate_build04.md), with a machine-readable copy at [`evidence/build04_runtime_gate.json`](evidence/build04_runtime_gate.json). Build 03 and Build 04 passed their local gates, but the attached runtime exposed a 3-row test file. The resulting Parquet is therefore a real-model smoke artifact only; official submission remains blocked until the full official test contract is independently verified.

The official competition requirements are consolidated in [`docs/competition_standard.md`](docs/competition_standard.md).


Latest fail/hold repair: Build 03 now writes the strict E01/E02/E03 gate snapshot into `build03_ablation_status.json`, matching the Build 04 reader contract. Without this field Build 04 correctly held; after this fix the runtime gate can evaluate the real receipt instead of failing on a schema gap.


## Hackathon 100% completion checklist

The project is considered complete only when every item below has evidence:

- [ ] Build 03 clean Kaggle run completed with strict E01/E02/E03 PASS.
- [ ] `build03_ablation_status.json` contains valid candidates, selected configuration, fold scores, fold stability, runtime, and gate snapshot.
- [ ] Build 04 returns PASS with a valid Evidence ZIP and submission smoke contract.
- [ ] No Kaggle submission or leaderboard tuning is performed before explicit release authorization.
- [ ] A demo-facing result view exists: prediction summary, per-class recall, confusion matrix, and uncertainty summary.
- [ ] README contains a one-command/one-notebook reproduction path, architecture diagram, limitations, and data boundary.
- [ ] Demo video and final presentation explain the problem, method, evidence gates, result, and limitations.
- [ ] Final handoff records repository commit SHA, evidence filenames, runtime, selected configuration, and unresolved risks.

Until all boxes have evidence, the honest status is `BUILD COMPLETE / HACKATHON SHIP HOLD`.


## Demo flow

1. Run the private Kaggle Notebook with Internet disabled and CPU/None accelerator.
2. Inspect `build03_ablation_status.json` and `build04_final_gate.json` before viewing any score.
3. Open `COAI_Build03_Demo_Summary.html` for the judge-facing evidence summary.
4. Show the selected configuration, candidate count, fold stability, runtime, and explicit limitations.
5. Keep the submission switch disabled during the demo.

The summary is an evidence visualization, not a production prediction service and not a clinical decision tool. It must display `HOLD` when the real receipt is missing.


## Architecture

```mermaid
flowchart LR
    A[Official train/test data] --> B[Schema and leakage audit]
    B --> C[Prompt-grouped 5-fold CV]
    C --> D[OOF Balanced Accuracy]
    D --> E[Controlled sensitivity grid]
    E --> F[Fold stability and uncertainty]
    F --> G[Build 04 final gate]
    G --> H[Demo evidence summary]
    G -. blocked by default .-> I[Kaggle submission]
```

The default path terminates at evidence and demo output. Submission is deliberately a separate, disabled action.


## Judge-facing acceptance summary

### What is proven

- The pipeline uses prompt-grouped cross-validation and checks group leakage and OOF coverage.
- Balanced Accuracy is computed with a fixed 18-class denominator.
- Sensitivity selection is separated from leaderboard feedback.
- Evidence artifacts are hashed and guarded by fail-closed gates.
- Submission formatting is smoke-tested locally without uploading.

### What is not claimed

- No hidden-test accuracy is claimed before an official evaluation.
- No clinical, production, or safety claim is made.
- A high OOF score alone is not treated as proof of generalization.
- A valid Parquet file is not treated as a Kaggle submission receipt.

### Stop conditions

Stop and keep the project HOLD if any schema mismatch, group overlap, OOF coverage failure, invalid candidate score, runtime violation, missing archive, or submission contract failure appears.


## 3-minute demo script

**0:00–0:30 — Problem.** Show the 18-class Name That LLM task and explain why prompt-level grouping matters.

**0:30–1:10 — Method.** Show the private CPU/Internet-off Notebook, schema audit, `prompt_id` grouped CV, and Balanced Accuracy definition.

**1:10–1:50 — Evidence.** Open `build03_ablation_status.json` and show candidate count, selected configuration, fold scores, fold standard deviation, runtime, and gate snapshot.

**1:50–2:20 — Product artifact.** Open `COAI_Build03_Demo_Summary.html` and show the judge-facing summary. Explain that missing evidence renders HOLD.

**2:20–2:45 — Reproducibility.** Show the GitHub commit, README reproduction path, Evidence ZIP, and Build 04 final gate.

**2:45–3:00 — Boundaries.** State that no leaderboard tuning, public Notebook, raw-data release, production deployment, or competition submission is performed in the demo.


## Runtime handoff lock

For the final Name That LLM runtime gate, use only `COAI_Build025_Kaggle_FailClosed.ipynb` at the current `main` revision. The verified Notebook blob SHA is `562b0541ed81a1a107ba591cb3f5de26dfc83d47`. Do not reuse an older Kaggle draft or mix receipts from different runs. Required outputs are `build03_ablation/<run_id>/build03_ablation_status.json`, `build04_final_gate.json`, the Evidence ZIP, and the local submission smoke artifact. Formal submission remains disabled.
