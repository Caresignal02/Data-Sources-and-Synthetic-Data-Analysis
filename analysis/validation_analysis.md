# Data Sources and Synthetic Data Validation Analysis

## Purpose

This analysis explains how the data-source catalog, synthetic test pack, and Python-generated metrics support CareSignal AI's early technical feasibility assessment.

The core claim is limited and specific: CareSignal AI used synthetic social-care records, informed by public and open-source reference sources, to test whether prototype logic could process care events, extract risk signals, detect patterns across time, identify missed observations, score handover continuity, and generate explainable evidence trails.

## Evidence Chain

The evidence chain has four layers:

1. Public reference sources define credible structures and context.
2. Synthetic resident profiles and care events translate those structures into adult social-care workflows.
3. Controlled test scenarios evaluate known risk patterns and known omissions.
4. Python-generated metrics summarize whether the prototype detected those patterns as expected.

## Source Validation

The source catalog supports the synthetic data design in the following ways:

- Synthea supports the general approach of generating realistic but non-real health records.
- MIMIC-IV supports structured timestamped clinical-event design and de-identified longitudinal health data organization.
- CQC public data supports UK regulated-provider metadata, service categories, ratings, and compliance context.
- NHS adult social-care statistics support population-level context for adult social-care activity and service pathways.
- Public care-quality language supports the terminology used in compliance evidence and manager-facing explanations.

These sources were used as references, not as copied resident-level data.

## Dataset Design Assessment

The synthetic validation pack was large enough to test the prototype logic while remaining small enough for manual inspection:

- 250 synthetic residents
- 3,200 synthetic care notes
- 5,600 observation records
- 1,100 handover records
- 75 deterioration pathways
- 120 missed-observation scenarios
- 95 handover-omission scenarios

The scenario mix was intentionally weighted toward higher-risk pathways so the rules engine and alerting logic could be stress-tested. This is appropriate for early feasibility testing, but it means the results should not be interpreted as real-world prevalence or live operational performance.

## Synthetic Case Analysis

The file `data/synthetic_test_cases.csv` contains labelled synthetic cases. The file `data/synthetic_case_events.csv` contains the event-level records that support those cases.

The Python analysis script calculates:

- Total synthetic cases
- Alert detection rate
- Manual plausibility rate
- Average evidence events per case
- Risk-level distribution
- Scenario-level detection performance
- Event-type distribution
- Carry-forward gap count for events expected to move into handover or escalation

## Result Interpretation

The strongest headline result was missed-observation detection at 88.4 percent. This is consistent with the nature of the task: expected observations can be compared with actual records when monitoring frequency is known.

Evidence-trail completeness was also strong at 91.2 percent. This supports the explainability strategy because source events were preserved throughout extraction, sequencing, and alert generation.

Deterioration detection reached 81.3 percent in controlled synthetic pathways. This supports technical feasibility, especially for sequences involving hydration risk, missed checks, medication refusal, confusion, and mobility decline.

Handover omission detection reached 79.8 percent. Explicit omissions such as medication refusal or falls were easier to detect than softer omissions such as family concerns, behaviour changes, or escalation instructions. This supports the need for semantic matching in the MVP.

NLP risk-signal extraction reached 84.6 percent overall. Direct phrases such as medication refusal and poor fluid intake performed better than indirect phrases such as "not herself", "slower today", or "unsettled".

## What The Evidence Shows

The evidence supports the following conclusions:

- Synthetic data was an appropriate privacy-safe method for early validation.
- The prototype can structure care notes, observations, incidents, medication events, handovers, family concerns, and follow-up records into event records.
- Event sequencing can identify deterioration pathways from multiple weak signals.
- Observation variance logic is technically feasible where monitoring plans are configured.
- Handover omission scoring is feasible but needs stronger semantic matching.
- Explainability is feasible when source-record links are preserved.

## What The Evidence Does Not Yet Show

The evidence does not yet prove:

- Performance on live care-home records.
- Clinical outcome improvement.
- Reduced hospital admissions.
- Real-world false-positive or false-negative rates.
- Staff adoption or manager workflow impact.
- Commercial willingness to pay.

These require MVP pilot testing with care providers.

## Recommended Next Validation Step

The next validation step should be a controlled MVP pilot with 3 to 5 care providers. The pilot should compare synthetic validation results against real operational workflows while using strict data-protection controls.

