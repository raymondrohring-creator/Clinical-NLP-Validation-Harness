import csv
import json
from pathlib import Path
from typing import Dict, List, Optional

from src.normalizer import ClinicalEntityNormalizer
from src.validator import PipelineValidator

DATA_PATH = Path(__file__).parent / "data" / "mock_ontology_taxonomy.json"
SAMPLE_NOTES_PATH = Path(__file__).parent / "data" / "sample_notes.csv"

def load_sample_notes(csv_path: Optional[Path] = None) -> List[Dict[str, str]]:
    """Load sample notes and expected concept IDs from a CSV file."""
    path = csv_path or SAMPLE_NOTES_PATH
    with path.open("r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        return [
            {
                "id": row.get("id", ""),
                "style": row.get("style", ""),
                "note": row.get("note", ""),
                "expected_concept_ids": [code.strip() for code in row.get("expected_concept_ids", "").split(";") if code.strip()],
            }
            for row in reader
        ]

def main():
    taxonomy = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    sample_notes = load_sample_notes()

    normalizer = ClinicalEntityNormalizer(taxonomy)
    validator = PipelineValidator()

    results = []
    for sample in sample_notes:
        extracted = normalizer.extract_and_normalize(sample["note"])
        metrics = validator.evaluate_extraction(sample["expected_concept_ids"], extracted)
        results.append(
            {
                "id": sample["id"],
                "style": sample["style"],
                "note": sample["note"],
                "expected_concept_ids": sample["expected_concept_ids"],
                "extracted": extracted,
                "metrics": metrics,
            }
        )
        validator.enforce_f1_gate(metrics.get("f1", 0.0), threshold=0.8)

    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
