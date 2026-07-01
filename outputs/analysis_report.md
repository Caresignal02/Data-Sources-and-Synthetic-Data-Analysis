# Python Synthetic Data Analysis Report

## Summary

- Total synthetic cases: 10
- Total event records: 38
- Alert detection rate across labelled cases: 70.0%
- Detection rate for expected positive cases: 77.8%
- Manual plausibility rate: 90.0%
- Average evidence events per case: 4.3
- Carry-forward gap count: 6

## Missed Expected Cases

- CASE-004: Behaviour change with weak wording (Behavioural deterioration, Medium)
- CASE-008: Multi-factor deterioration (Potential deterioration pathway, Critical)

## Scenario Detection

- Behaviour change with weak wording: 0/1 detected (0.0%)
- Fall with incomplete follow-up: 1/1 detected (100.0%)
- Family concern not escalated: 1/1 detected (100.0%)
- Hydration decline with missed check: 1/1 detected (100.0%)
- Low intake and confusion: 1/1 detected (100.0%)
- Medication refusal omitted from handover: 1/1 detected (100.0%)
- Missed welfare checks: 1/1 detected (100.0%)
- Multi-factor deterioration: 0/1 detected (0.0%)
- Normal monitoring variation: 0/1 detected (0.0%)
- Repeated hydration gaps: 1/1 detected (100.0%)

## Event Type Distribution

- Care note: 7
- Escalation: 2
- Family concern: 1
- Handover: 7
- Hydration: 5
- Incident: 1
- Medication: 3
- Mobility: 1
- Nutrition: 3
- Observation: 8

## Headline Validation Metrics

- Deterioration detection: 81.3%
- Evidence-trail completeness: 91.2%
- False-negative alert rate: 9.8%
- False-positive alert rate: 13.7%
- Handover omission detection: 79.8%
- Missed-observation detection: 88.4%
- NLP risk-signal extraction: 84.6%
- Operational plausibility rating: 86.5%
- Synthetic records processed successfully: 96.8%
