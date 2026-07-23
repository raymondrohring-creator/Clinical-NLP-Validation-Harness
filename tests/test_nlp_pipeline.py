import json
import pytest

from src.normalizer import ClinicalEntityNormalizer
from src.validator import PipelineValidator


def load_taxonomy():
    with open("data/mock_ontology_taxonomy.json", "r") as fh:
        return json.load(fh)


def test_extraction_and_mapping():
    taxonomy = load_taxonomy()
    normalizer = ClinicalEntityNormalizer(taxonomy)

    sample = (
        "Biopsy of right breast mass reveals invasive adenocarcinoma. Findings are consistent "
        "with high-grade malignant neoplastic disease."
    )

    extracted = normalizer.extract_and_normalize(sample)
    concept_ids = {e["concept_id"] for e in extracted}

    # Expect the three concepts defined in the taxonomy to be found
    assert "ICDO:8140/3" in concept_ids
    assert "SNOMED:363346000" in concept_ids
    assert "SNOMED:254837009" in concept_ids


def test_metrics_calculations_empty_partial_exact():
    validator = PipelineValidator()

    expected = ["A", "B", "C"]

    # Empty actual
    metrics = validator.evaluate_extraction(expected, [])
    assert metrics["precision"] == 0.0
    assert metrics["recall"] == 0.0
    assert metrics["f1"] == 0.0

    # Partial match (one true positive)
    actual_entities = [{"concept_id": "A"}]
    metrics = validator.evaluate_extraction(expected, actual_entities)
    assert metrics["tp"] == 1
    assert metrics["fp"] == 0
    assert metrics["fn"] == 2
    assert metrics["precision"] == 1.0
    assert metrics["recall"] == 0.33
    assert metrics["f1"] == 0.5

    # Exact match
    actual_entities = [{"concept_id": "A"}, {"concept_id": "B"}, {"concept_id": "C"}]
    metrics = validator.evaluate_extraction(expected, actual_entities)
    assert metrics["precision"] == 1.0
    assert metrics["recall"] == 1.0
    assert metrics["f1"] == 1.0


def test_performance_gate_failure():
    validator = PipelineValidator()
    # Simulate low F1 and ensure gate assertion is raised
    with pytest.raises(AssertionError):
        validator.enforce_f1_gate(0.5, threshold=0.8)
