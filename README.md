# CareSignal AI Data Sources and Synthetic Data Analysis

This repository documents the public data sources, synthetic-data design, and early validation analysis used for CareSignal AI.

It is designed to be uploaded to GitHub as a self-contained evidence and analysis package.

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

## Run The Python Analysis

From the repository root:

```bash
python src/analyze_synthetic_validation.py
```

The script reads the CSV files in `data/` and writes updated results to `outputs/`.

## Important Scope Note

This pack does not contain real resident, staff, family, or provider records. It is designed to evidence the logic and provenance of a synthetic validation approach. The results demonstrate controlled technical feasibility only and should not be represented as live clinical performance, live operational performance, or a regulated medical-device validation.

## Source Position

The open-source and public datasets were used as reference material for data structures, terminology, event formats, provider metadata, adult social-care context, and synthetic data design. They were not used to copy identifiable resident-level care-home records.
