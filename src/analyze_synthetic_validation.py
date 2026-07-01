from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "outputs"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def pct(numerator: int, denominator: int) -> float:
    if denominator == 0:
        return 0.0
    return round((numerator / denominator) * 100, 1)


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)

    cases = read_csv(DATA_DIR / "synthetic_test_cases.csv")
    events = read_csv(DATA_DIR / "synthetic_case_events.csv")
    validation_metrics = read_csv(DATA_DIR / "validation_metrics.csv")

    detected_cases = [row for row in cases if row["detected_alert"].lower() == "true"]
    plausible_cases = [row for row in cases if row["manual_review_plausible"].lower() == "true"]
    expected_positive_cases = [row for row in cases if row["expected_alert"] != "No alert"]
    missed_expected_cases = [
        row for row in expected_positive_cases if row["detected_alert"].lower() != "true"
    ]

    risk_distribution = Counter(row["risk_level"] for row in cases)
    event_type_distribution = Counter(row["event_type"] for row in events)
    scenario_counts = Counter(row["scenario_type"] for row in cases)

    scenario_detection = defaultdict(lambda: {"total": 0, "detected": 0})
    for row in cases:
        bucket = scenario_detection[row["scenario_type"]]
        bucket["total"] += 1
        if row["detected_alert"].lower() == "true":
            bucket["detected"] += 1

    scenario_summary = {
        scenario: {
            "total": values["total"],
            "detected": values["detected"],
            "detection_rate_percent": pct(values["detected"], values["total"]),
        }
        for scenario, values in sorted(scenario_detection.items())
    }

    evidence_counts = [int(row["evidence_events"]) for row in cases]
    carry_forward_gaps = [
        row
        for row in events
        if row["expected_carried_forward"].lower() == "false"
        and "omission" in row["risk_signal"].lower()
    ]

    headline_metrics = {
        row["validation_area"]: float(row["result_percent"]) for row in validation_metrics
    }

    summary = {
        "total_synthetic_cases": len(cases),
        "total_event_records": len(events),
        "alert_detection_rate_percent": pct(len(detected_cases), len(cases)),
        "expected_positive_detection_rate_percent": pct(
            len(expected_positive_cases) - len(missed_expected_cases),
            len(expected_positive_cases),
        ),
        "manual_plausibility_rate_percent": pct(len(plausible_cases), len(cases)),
        "average_evidence_events_per_case": round(
            sum(evidence_counts) / len(evidence_counts), 2
        ),
        "risk_level_distribution": dict(sorted(risk_distribution.items())),
        "event_type_distribution": dict(sorted(event_type_distribution.items())),
        "scenario_counts": dict(sorted(scenario_counts.items())),
        "scenario_detection": scenario_summary,
        "carry_forward_gap_count": len(carry_forward_gaps),
        "missed_expected_cases": [
            {
                "case_id": row["case_id"],
                "scenario_type": row["scenario_type"],
                "expected_alert": row["expected_alert"],
                "risk_level": row["risk_level"],
            }
            for row in missed_expected_cases
        ],
        "headline_validation_metrics_percent": headline_metrics,
    }

    (OUTPUT_DIR / "analysis_summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )

    report_lines = [
        "# Python Synthetic Data Analysis Report",
        "",
        "## Summary",
        "",
        f"- Total synthetic cases: {summary['total_synthetic_cases']}",
        f"- Total event records: {summary['total_event_records']}",
        f"- Alert detection rate across labelled cases: {summary['alert_detection_rate_percent']}%",
        f"- Detection rate for expected positive cases: {summary['expected_positive_detection_rate_percent']}%",
        f"- Manual plausibility rate: {summary['manual_plausibility_rate_percent']}%",
        f"- Average evidence events per case: {summary['average_evidence_events_per_case']}",
        f"- Carry-forward gap count: {summary['carry_forward_gap_count']}",
        "",
        "## Missed Expected Cases",
        "",
    ]

    if summary["missed_expected_cases"]:
        for row in summary["missed_expected_cases"]:
            report_lines.append(
                f"- {row['case_id']}: {row['scenario_type']} "
                f"({row['expected_alert']}, {row['risk_level']})"
            )
    else:
        report_lines.append("- None")

    report_lines.extend(["", "## Scenario Detection", ""])
    for scenario, values in scenario_summary.items():
        report_lines.append(
            f"- {scenario}: {values['detected']}/{values['total']} detected "
            f"({values['detection_rate_percent']}%)"
        )

    report_lines.extend(["", "## Event Type Distribution", ""])
    for event_type, count in sorted(event_type_distribution.items()):
        report_lines.append(f"- {event_type}: {count}")

    report_lines.extend(["", "## Headline Validation Metrics", ""])
    for metric, value in sorted(headline_metrics.items()):
        report_lines.append(f"- {metric}: {value}%")

    (OUTPUT_DIR / "analysis_report.md").write_text(
        "\n".join(report_lines) + "\n", encoding="utf-8"
    )

    print("Wrote outputs/analysis_summary.json")
    print("Wrote outputs/analysis_report.md")


if __name__ == "__main__":
    main()
