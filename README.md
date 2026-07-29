# Clinical NLP Validation Harness, Quality Engine & Concept Normalization Framework

A lightweight Python framework for extracting clinically relevant entities from unstructured text, mapping them to a controlled cancer taxonomy, and validating extraction quality with precision, recall, and F1-score.

This micro-framework bridges Information Science (Library Science taxonomy mapping and controlled vocabulary structures) with ISTQB® AI Quality Engineering. It demonstrates a deterministic harness for validating entity extraction, semantic mapping, and concept normalization against standardized ontologies (SNOMED CT / ICD-O) from unstructured pathology reports.

## Key Features Highlights:

- Taxonomic Mapping Layer: Leverages MLS indexing principles to handle synonymy, hierarchical relationships, and preferred term resolution.

- Deterministic Evaluation Suite: Applies software engineering precision to NLP model benchmarking, tracking Precision, Recall, and F1 assertions automated via PyTest.

- Extensible Architecture: Designed to easily integrate with HuggingFace transformers, local LLMs, or Azure OpenAI API endpoints.

## Current capabilities

- Loads a structured taxonomy from [data/mock_ontology_taxonomy.json](data/mock_ontology_taxonomy.json)
- Extracts entities from clinical-style free text with [src/normalizer.py](src/normalizer.py)
- Evaluates extraction quality with [src/validator.py](src/validator.py)
- Runs one or more sample notes from [data/sample_notes.csv](data/sample_notes.csv)
- Supports a configurable assertion gate for minimum F1 performance

## Project structure

- [main.py](main.py) — runs the harness over the sample notes CSV
- [src/normalizer.py](src/normalizer.py) — substring-based entity extraction and normalization
- [src/validator.py](src/validator.py) — precision/recall/F1 computation and threshold assertions
- [data/mock_ontology_taxonomy.json](data/mock_ontology_taxonomy.json) — controlled vocabulary for common cancer concepts
- [data/sample_notes.csv](data/sample_notes.csv) — sample notes and expected concept IDs for validation
- [tests/test_nlp_pipeline.py](tests/test_nlp_pipeline.py) — pytest-based regression and validation tests

## Setup

1. Clone the repository and change into the project directory.
2. Create and activate a virtual environment if desired.
3. Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Run the main workflow

Run the tool against the sample notes in the CSV file:

```bash
python3 main.py
```

This will:
- load the taxonomy
- read each note from [data/sample_notes.csv](data/sample_notes.csv)
- extract matching entities
- compute validation metrics
- enforce the F1 threshold gate

## Run validation tests

Run the automated regression suite:

```bash
python3 -m pytest -q
```

## Add more notes or test cases

You can extend the framework by editing [data/sample_notes.csv](data/sample_notes.csv).

Each row should contain:
- `id` — a unique identifier
- `style` — a short label such as `structured`, `semi_structured`, or `free_text`
- `note` — the clinical note text to process
- `expected_concept_ids` — one or more concept IDs separated by semicolons

Example row:

```csv
id,style,note,expected_concept_ids
7,free_text,"A patient with a lung nodule was diagnosed with lung cancer.","SNOMED:254637007"
```

After adding new rows, rerun:

```bash
python3 main.py
python3 -m pytest -q
```

## Notes

The current normalizer uses a lightweight substring-based approach and is intended as a simple, explainable baseline. It can be extended later with more advanced NLP techniques if needed.
