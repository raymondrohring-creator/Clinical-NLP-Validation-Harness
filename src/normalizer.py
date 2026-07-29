from typing import Dict, List

class ClinicalEntityNormalizer:
    """Simple substring-based clinical entity normalizer.

    It matches case-insensitively against synonym lists in a provided taxonomy
    and returns matched entities with concept metadata, preferring longer and
    less-overlapping matches.
    """

    def __init__(self, taxonomy: Dict[str, Dict]):
        self.taxonomy = taxonomy

    def extract_and_normalize(self, raw_text: str) -> List[Dict]:
        """Extracts entities from raw_text and maps them to taxonomy concepts.

        Returns a list of dicts containing: extracted_text, concept_id,
        preferred_term, category.
        """
        if not raw_text:
            return []

        text_lower = raw_text.lower()
        candidates = []

        for concept_id, meta in self.taxonomy.items():
            synonyms = sorted(meta.get("synonyms", []), key=len, reverse=True)
            for syn in synonyms:
                syn_lower = syn.lower()
                idx = text_lower.find(syn_lower)
                if idx != -1:
                    candidates.append(
                        {
                            "start": idx,
                            "end": idx + len(syn_lower),
                            "synonym": syn,
                            "concept_id": concept_id,
                            "preferred_term": meta.get("preferred_term"),
                            "category": meta.get("category"),
                        }
                    )

        candidates.sort(key=lambda item: (item["start"], -(item["end"] - item["start"])))

        results: List[Dict] = []
        chosen_spans = []

        for candidate in candidates:
            start = candidate["start"]
            end = candidate["end"]
            overlaps = []
            for existing_start, existing_end, existing_category in chosen_spans:
                if not (end <= existing_start or start >= existing_end):
                    overlaps.append(existing_category)

            if overlaps and any(category == candidate["category"] for category in overlaps):
                continue

            chosen_spans.append((start, end, candidate["category"]))
            results.append(
                {
                    "extracted_text": raw_text[start:end],
                    "concept_id": candidate["concept_id"],
                    "preferred_term": candidate["preferred_term"],
                    "category": candidate["category"],
                }
            )

        return results
