from typing import Dict, List


class ClinicalEntityNormalizer:
    """Simple substring-based clinical entity normalizer.

    It matches case-insensitively against synonym lists in a provided taxonomy
    and returns matched entities with concept metadata.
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
        results: List[Dict] = []
        seen_concepts = set()

        for concept_id, meta in self.taxonomy.items():
            synonyms = meta.get("synonyms", [])
            for syn in synonyms:
                syn_lower = syn.lower()
                idx = text_lower.find(syn_lower)
                if idx != -1 and concept_id not in seen_concepts:
                    # Extract the original substring (preserve case)
                    extracted = raw_text[idx: idx + len(syn)]
                    results.append(
                        {
                            "extracted_text": extracted,
                            "concept_id": concept_id,
                            "preferred_term": meta.get("preferred_term"),
                            "category": meta.get("category"),
                        }
                    )
                    seen_concepts.add(concept_id)
                    break

        return results
