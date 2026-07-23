from typing import Dict, List


class PipelineValidator:
    """Validator to compute precision, recall, and F1 for extraction output."""

    def evaluate_extraction(self, expected_codes: List[str], actual_entities: List[Dict]) -> Dict[str, float]:
        expected_set = set(expected_codes or [])
        actual_set = set()
        for ent in actual_entities or []:
            cid = ent.get("concept_id")
            if cid:
                actual_set.add(cid)

        tp = len(expected_set & actual_set)
        fp = len(actual_set - expected_set)
        fn = len(expected_set - actual_set)

        precision = round((tp / (tp + fp)) if (tp + fp) > 0 else 0.0, 2)
        recall = round((tp / (tp + fn)) if (tp + fn) > 0 else 0.0, 2)
        if precision + recall == 0:
            f1 = 0.0
        else:
            f1 = round((2 * precision * recall) / (precision + recall), 2)

        return {"precision": precision, "recall": recall, "f1": f1, "tp": tp, "fp": fp, "fn": fn}

    def enforce_f1_gate(self, f1_value: float, threshold: float = 0.8) -> None:
        """Asserts that F1 meets or exceeds the threshold.

        Raises AssertionError if the gate is not met.
        """
        assert f1_value >= threshold, f"F1 {f1_value} below required threshold {threshold}"
