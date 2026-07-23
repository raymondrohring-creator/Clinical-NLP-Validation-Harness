import json
from pathlib import Path
from typing import List

from src.normalizer import ClinicalEntityNormalizer
from src.validator import PipelineValidator


DATA_PATH = Path(__file__).parent / "data" / "mock_ontology_taxonomy.json"


def main():
    taxonomy = json.loads(DATA_PATH.read_text())

    normalizer = ClinicalEntityNormalizer(taxonomy)
    validator = PipelineValidator()

    sample_note = (
        "FINAL DIAGNOSIS: Biopsy of right breast mass reveals invasive adenocarcinoma. "
        "Findings are consistent with high-grade malignant neoplastic disease."
    )

    extracted = normalizer.extract_and_normalize(sample_note)

    # Expected ground truth concept IDs for the sample note
    expected_codes: List[str] = [
        "ICDO:8140/3",
        "SNOMED:363346000",
        "SNOMED:254837009",
    ]

    metrics = validator.evaluate_extraction(expected_codes, extracted)

    output = {"extracted": extracted, "metrics": metrics}
    print(json.dumps(output, indent=2))

    # Enforce performance gate
    validator.enforce_f1_gate(metrics.get("f1", 0.0), threshold=0.8)


if __name__ == "__main__":
    main()
