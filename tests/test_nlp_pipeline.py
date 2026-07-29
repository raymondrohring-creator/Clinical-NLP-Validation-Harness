import json
from pathlib import Path

import pytest

from main import load_sample_notes
from src.normalizer import ClinicalEntityNormalizer
from src.validator import PipelineValidator

def load_taxonomy():
    with open("data/mock_ontology_taxonomy.json", "r") as fh:
        return json.load(fh)

def test_extraction_and_mapping_for_common_cancer_types():
    taxonomy = load_taxonomy()
    normalizer = ClinicalEntityNormalizer(taxonomy)

    sample = "A skin lesion on the scalp was diagnosed as basal cell carcinoma."
    extracted = normalizer.extract_and_normalize(sample)
    concept_ids = {e["concept_id"] for e in extracted}

    assert "ICDO:8090/3" in concept_ids
    assert "SNOMED:363346000" in concept_ids

    prostate_sample = "The patient has a prostate mass and a diagnosis of prostate cancer."
    prostate_extracted = normalizer.extract_and_normalize(prostate_sample)
    prostate_ids = {e["concept_id"] for e in prostate_extracted}
    assert "SNOMED:254901007" in prostate_ids

def test_load_sample_notes_csv():
    rows = load_sample_notes(Path("data/sample_notes.csv"))
    assert len(rows) >= 3
    assert any("breast" in row["note"].lower() for row in rows)
    assert any("lung" in row["note"].lower() for row in rows)
    assert any("colorectal" in row["note"].lower() for row in rows)

def test_metrics_calculations_empty_partial_exact():
    validator = PipelineValidator()

    expected = ["A", "B", "C"]

    metrics = validator.evaluate_extraction(expected, [])
    assert metrics["precision"] == 0.0
    assert metrics["recall"] == 0.0
    assert metrics["f1"] == 0.0

    actual_entities = [{"concept_id": "A"}]
    metrics = validator.evaluate_extraction(expected, actual_entities)
    assert metrics["tp"] == 1
    assert metrics["fp"] == 0
    assert metrics["fn"] == 2
    assert metrics["precision"] == 1.0
    assert metrics["recall"] == 0.33
    assert metrics["f1"] == 0.5

    actual_entities = [{"concept_id": "A"}, {"concept_id": "B"}, {"concept_id": "C"}]
    metrics = validator.evaluate_extraction(expected, actual_entities)
    assert metrics["precision"] == 1.0
    assert metrics["recall"] == 1.0
    assert metrics["f1"] == 1.0

def test_performance_gate_failure():
    validator = PipelineValidator()
    with pytest.raises(AssertionError):
        validator.enforce_f1_gate(0.5, threshold=0.8)
