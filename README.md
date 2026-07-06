# Label Drift Scout

Detect label distribution drift notes before retraining or eval comparisons. The idea is simple: give Label Drift Scout the local file or fixture, get a readable result, and decide what needs attention before the next handoff.

<img src="assets/readme-cover.svg" alt="Label Drift Scout cover" width="100%" />

## Review checklist

- [ ] high label drift reported (`high-drift`, high)
- [ ] large current class share (`large-current`, medium)
- [ ] baseline missing (`baseline-missing`, low)

## Command path

```bash
git clone https://github.com/mertefekurt/label-drift-scout.git
cd label-drift-scout
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
label-drift-scout examples/sample.txt
label-drift-scout examples/sample.txt --json
```

## Fixture worth keeping

```text
label fraud baseline 2% current 20% drift high
```

## Files I look at first

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
