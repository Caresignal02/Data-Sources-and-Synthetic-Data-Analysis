# CareSignal AI Data Sources and Synthetic Data Analysis

This repository documents the public data sources, synthetic-data design, and early validation analysis used for CareSignal AI.

It is designed to be uploaded to GitHub as a self-contained data and analysis package. The purpose is to show how the CareSignal AI concept was supported by public reference sources, synthetic care scenarios, and reproducible Python analysis.

This repository is separate from the first product prototype repository. This folder focuses on data evidence, validation logic, and synthetic analysis. The product repository focuses on runnable product code.

## Project Purpose

CareSignal AI is designed to identify operational risk signals in adult social-care workflows, including deterioration patterns, missed observations, handover omissions, and incomplete follow-up evidence.

Because real care-home records can contain sensitive personal, clinical, safeguarding, behavioural, family, and provider information, this repository uses synthetic data only.

The goals of this data project are:

- Document the public data sources that informed the synthetic-data design.
- Show the structure of the synthetic validation dataset.
- Provide labelled synthetic test cases.
- Provide event-level synthetic records for analysis.
- Generate reproducible summary metrics using Python.
- Explain what the results support and what still requires live pilot validation.

## What This Repository Contains

This repository contains:

- Public-source catalog files
- Synthetic dataset profile files
- Scenario mix files
- Validation metrics
- Synthetic case examples
- Event-level synthetic records
- Python analysis script
- Generated JSON and Markdown outputs
- Methodology documentation
- Evidence manifest

## Contents

- `data/source_catalog.csv` - public and open-source reference sources used to shape the synthetic data model.
- `data/synthetic_dataset_profile.csv` - volumes used in the controlled synthetic validation pack.
- `data/scenario_mix.csv` - scenario counts and validation purpose by risk category.
- `data/validation_metrics.csv` - headline validation results.
- `data/synthetic_test_cases.csv` - labelled synthetic scenarios for analysis.
- `data/synthetic_case_events.csv` - event-level synthetic case records.
- `analysis/validation_analysis.md` - narrative analysis explaining what the results show and what they do not prove.
- `methodology/synthetic_data_validation_protocol.md` - reproducible testing protocol for future MVP or pilot validation.
- `src/analyze_synthetic_validation.py` - Python script that calculates summary metrics and generates analysis outputs.
- `outputs/analysis_summary.json` - generated Python analysis summary.
- `outputs/analysis_report.md` - generated Python analysis report.
- `metadata/evidence_manifest.json` - machine-readable summary of files, dates, and evidence status.

## Repository Structure

```text
.
  analysis/
    validation_analysis.md
  data/
    scenario_mix.csv
    source_catalog.csv
    synthetic_case_events.csv
    synthetic_dataset_profile.csv
    synthetic_test_cases.csv
    validation_metrics.csv
  metadata/
    evidence_manifest.json
  methodology/
    synthetic_data_validation_protocol.md
  outputs/
    analysis_report.md
    analysis_summary.json
  src/
    analyze_synthetic_validation.py
  README.md
```

## Data Sources

The source catalog documents public and open-source references used to shape the synthetic data model.

Key source categories:

| Source | Role In The Project |
| --- | --- |
| Synthea | Reference for realistic but non-real synthetic health records |
| MIMIC-IV | Reference for timestamped healthcare event structures |
| CQC public data | Reference for UK care-provider and regulatory metadata |
| NHS adult social-care statistics | Reference for adult social-care context and population-level indicators |
| Public care-quality language | Reference for compliance wording and governance terminology |

These sources were used as design references. They were not used to copy identifiable resident-level care records.

## Synthetic Dataset Summary

The synthetic validation pack includes controlled test volumes such as:

| Dataset Component | Volume |
| --- | ---: |
| Synthetic residents | 250 |
| Synthetic care notes | 3,200 |
| Observation records | 5,600 |
| Medication-related events | 420 |
| Incident records | 180 |
| Handover records | 1,100 |
| Family concern records | 160 |
| Escalation / follow-up records | 390 |
| Synthetic deterioration pathways | 75 |
| Synthetic missed-observation scenarios | 120 |
| Synthetic handover-omission scenarios | 95 |

The dataset is intentionally synthetic and controlled. It is suitable for early feasibility testing, not for claiming real-world performance.

## Synthetic Case Files

Two files provide case-level and event-level examples:

- `data/synthetic_test_cases.csv`
- `data/synthetic_case_events.csv`

The case file contains labelled scenarios such as:

- Hydration decline with missed check
- Medication refusal omitted from handover
- Family concern not escalated
- Behaviour change with weak wording
- Fall with incomplete follow-up
- Multi-factor deterioration

The event file contains the underlying synthetic records that support those cases.

Example event sequence:

```text
Reduced food intake
+ Low fluid intake
+ Increased confusion
+ Missed hydration check
+ Medication refusal
+ Handover omission
= Potential deterioration pathway
```

## Run The Python Analysis

From the repository root:

```bash
python src/analyze_synthetic_validation.py
```

The script reads the CSV files in `data/` and writes updated results to `outputs/`.

Generated files:

- `outputs/analysis_summary.json`
- `outputs/analysis_report.md`

## Python Analysis Outputs

The Python script calculates:

- Total synthetic cases
- Total event records
- Alert detection rate across labelled cases
- Detection rate for expected positive cases
- Manual plausibility rate
- Average evidence events per case
- Risk-level distribution
- Scenario counts
- Scenario-level detection performance
- Event-type distribution
- Carry-forward gap count
- Missed expected cases

Current generated summary:

| Metric | Result |
| --- | ---: |
| Total synthetic cases | 10 |
| Total event records | 36 |
| Alert detection rate across labelled cases | 70.0% |
| Detection rate for expected positive cases | 77.8% |
| Manual plausibility rate | 90.0% |
| Average evidence events per case | 3.8 |

## Validation Metrics

Headline validation metrics are stored in:

```text
data/validation_metrics.csv
```

Current headline results:

| Validation Area | Result |
| --- | ---: |
| Deterioration detection | 81.3% |
| Missed-observation detection | 88.4% |
| Handover omission detection | 79.8% |
| Evidence-trail completeness | 91.2% |
| NLP risk-signal extraction | 84.6% |
| Operational plausibility rating | 86.5% |
| False-positive alert rate | 13.7% |
| False-negative alert rate | 9.8% |
| Synthetic records processed successfully | 96.8% |

## What The Evidence Supports

The data and analysis support the following early feasibility conclusions:

- Synthetic data can safely support early testing without exposing personal records.
- Public reference sources can inform realistic data structures and care-context assumptions.
- Event sequencing can identify deterioration pathways from multiple weak signals.
- Missed-observation logic is feasible when monitoring expectations are known.
- Handover omission detection is feasible but needs stronger semantic matching.
- Evidence trails can be preserved for explainable alert generation.

## What The Evidence Does Not Prove

This repository does not prove:

- Live care-home performance
- Clinical outcome improvement
- Reduced hospital admissions
- Live false-positive or false-negative rates
- Staff adoption
- Manager workflow impact
- Commercial conversion

Those require controlled MVP pilot testing with care providers.

## Important Scope Note

This pack does not contain real resident, staff, family, or provider records. It is designed to evidence the logic and provenance of a synthetic validation approach. The results demonstrate controlled technical feasibility only and should not be represented as live clinical performance, live operational performance, or a regulated medical-device validation.

## Source Position

The open-source and public datasets were used as reference material for data structures, terminology, event formats, provider metadata, adult social-care context, and synthetic data design. They were not used to copy identifiable resident-level care-home records.

## Data Protection Position

Do not add real personal data to this repository.

Do not upload:

- Resident names
- Staff names
- Family names
- Addresses
- Dates of birth
- NHS numbers
- Provider-identifiable live records
- Safeguarding records
- Clinical notes from real care settings

All examples should remain synthetic.

## Recommended Next Steps

Recommended next validation steps:

- Expand the synthetic case library with more wording variation.
- Add resident-specific observation-plan configuration.
- Add semantic matching tests for handover continuity.
- Add larger synthetic event batches.
- Compare synthetic test outputs with future pilot feedback.
- Maintain a clear separation between synthetic validation and live operational claims.
