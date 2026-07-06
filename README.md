<img src="assets/readme-cover.svg" alt="Label Drift Scout cover" width="100%" />

# Label Drift Scout

Detect label distribution drift notes before retraining or eval comparisons.

![stack](https://img.shields.io/badge/stack-Python-dc2626?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-7c3aed?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-0891b2?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-b45309?style=flat-square)

## Workflow

1. Collect the review notes or exported records.
2. Run `label-drift-scout` against the file.
3. Read the findings in Markdown, or switch to JSON for automation.
4. Fail CI only at the severity level you care about.

## Checks

| Rule | Severity | What it catches |
| --- | --- | --- |
| `high-drift` | high | high label drift reported |
| `large-current` | medium | large current class share |
| `baseline-missing` | low | baseline missing |

## Command line

```bash
python -m pip install -e ".[dev]"
label-drift-scout examples/sample.txt
label-drift-scout examples/sample.txt --json --fail-on medium
```

## Sample risky input

```text
label fraud baseline 2% current 20% drift high
```

## Project shape

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
