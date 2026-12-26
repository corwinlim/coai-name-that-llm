"""Offline repository checks for the COAI competition artifact.

These tests intentionally use only the standard library so they can run without
Kaggle data, network access, or a trained model.
"""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "COAI_Build025_Kaggle_FailClosed.ipynb"
GATE = ROOT / "evidence" / "build04_runtime_gate.json"


def notebook_source() -> str:
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    assert notebook["nbformat"] >= 4
    return "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"])


def test_notebook_has_fail_closed_submission_contract():
    source = notebook_source()
    assert "submission.to_parquet(WORK/'submission.parquet',index=False)" in source
    assert "'submit_allowed':False" in source
    assert "checks['official_submit']=False" in source
    assert "checks['no_upload']=True" in source


def test_notebook_uses_grouped_validation_and_official_input_contract():
    source = notebook_source()
    assert "StratifiedGroupKFold" in source
    assert "prompt_id" in source
    assert "/kaggle/input/competitions/name-that-llm/train.csv" in source
    assert "/kaggle/input/competitions/name-that-llm/test.csv" in source


def test_runtime_gate_is_honest_and_submission_is_disabled():
    gate = json.loads(GATE.read_text(encoding="utf-8"))
    assert gate["verdict"] == "HOLD_FOR_OFFICIAL_SUBMISSION"
    assert gate["build04"]["submit_allowed"] is False
    assert gate["build04"]["official_submit"] is False
    assert "no_upload" not in gate["build04"]


def test_required_ship_documents_exist():
    for relative in (
        "README.md",
        "docs/competition_standard.md",
        "docs/evidence_gates.md",
        "docs/runtime_gate_build04.md",
        "docs/ship_checklist.md",
    ):
        assert (ROOT / relative).is_file(), relative
