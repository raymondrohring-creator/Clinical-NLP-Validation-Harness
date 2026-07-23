# Clinical NLP Validation Harness

Lightweight Python micro-framework to extract clinical entities from free-text notes,
map them to a small controlled taxonomy, and evaluate extraction quality via
precision/recall/F1 metrics.

Usage
-----

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run tests:

```bash
pytest -q
```

Run demo:

```bash
python main.py
```

Testing 123