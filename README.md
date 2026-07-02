# label-drift-scout

> Detect label distribution drift notes before retraining or eval comparisons.

## CI gate Overview

Detect label distribution drift notes before retraining or eval comparisons. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 20

Accepts label distribution notes. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 20

```bash
python -m pip install -e ".[dev]"
label-drift-scout examples/sample.txt
label-drift-scout examples/sample.txt --json --fail-on medium
python -m label_drift_scout --help
```

## Rule Surface 20

| Rule | Severity | Meaning |
|---|---:|---|
| `high-drift` | high | high label drift reported |
| `large-current` | medium | large current class share |
| `baseline-missing` | low | baseline missing |

## Validation Notes 20

```bash
ruff check .
pytest
python -m label_drift_scout --help
```

Example risky input:

```text
label fraud baseline 2% current 20% drift high
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.
