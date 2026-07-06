# Label Drift Scout

![Label Drift Scout cover](assets/readme-cover.svg)

Label Drift Scout is meant for quick pull-request checks around annotation quality. It favors explicit rules over a bulky dashboard.

## Signals

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `high-drift` | high | high label drift reported | investigate data or labeling change |
| `large-current` | medium | large current class share | compare with baseline |
| `baseline-missing` | low | baseline missing | add baseline distribution |

## Tiny fixture

```text
risky: label fraud baseline 2% current 20% drift high
clean: label fraud baseline 2% current 2.4% drift low
```

## Fresh clone path

```bash
git clone https://github.com/mertefekurt/label-drift-scout.git
cd label-drift-scout
python -m pip install -e ".[dev]"
label-drift-scout examples/sample.txt
```

## Signal route

![Workflow diagram](assets/readme-diagram.svg)
