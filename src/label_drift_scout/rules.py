from __future__ import annotations

from label_drift_scout.models import Rule

PROJECT_NAME = 'label-drift-scout'
SUMMARY = 'Detect label distribution drift notes before retraining or eval comparisons.'
SAMPLE_RISK = 'label fraud baseline 2% current 20% drift high'
SAMPLE_CLEAN = 'label fraud baseline 2% current 2.4% drift low'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='high-drift',
        severity='high',
        pattern='drift\\s+high',
        message='high label drift reported',
        recommendation='investigate data or labeling change',
    ),
    Rule(
        code='large-current',
        severity='medium',
        pattern='current\\s+(2[0-9]|[3-9][0-9])%',
        message='large current class share',
        recommendation='compare with baseline',
    ),
    Rule(
        code='baseline-missing',
        severity='low',
        pattern='baseline\\s+(missing|unknown|none)',
        message='baseline missing',
        recommendation='add baseline distribution',
    ),
)
