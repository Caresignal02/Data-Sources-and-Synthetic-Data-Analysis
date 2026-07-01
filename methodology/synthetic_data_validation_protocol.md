# Synthetic Data Validation Protocol

## Objective

Validate whether CareSignal AI can process synthetic adult social-care records and generate plausible, explainable operational-risk alerts without using identifiable resident, staff, family, or provider data.

## Data Inputs

The synthetic validation pack should include:

- Resident baseline profiles
- Free-text care notes
- Observation schedules and observation records
- Medication refusal and follow-up events
- Incident and falls records
- Shift handover records
- Family concern records
- Escalation and manager follow-up records

Each record should include:

- Synthetic resident ID
- Timestamp
- Event type
- Risk category
- Severity level
- Source record reference
- Optional follow-up action

No names, dates of birth, addresses, NHS numbers, staff identifiers, family identifiers, or provider identifiers should be included.

## Reference Sources

Use public and open-source sources only as design references:

- Synthea for realistic synthetic health-record generation concepts
- MIMIC-IV for timestamped event and de-identified EHR structure
- CQC data for provider, service, rating, and regulatory metadata categories
- NHS adult social-care publications for population-level context
- Public CQC and care-quality language for compliance terminology

## Validation Stages

### Stage 1: Data Structuring

Convert synthetic free-text and structured records into a standard event schema.

Minimum fields:

- resident_id
- event_timestamp
- event_type
- risk_category
- severity
- source_record_id
- source_text_or_structured_value

### Stage 2: NLP Signal Extraction

Extract risk signals from synthetic free-text care notes.

Example target signals:

- Cognitive or behavioural change
- Reduced food intake
- Reduced fluid intake
- Medication refusal
- Mobility concern
- Family concern
- Agitation or restlessness

### Stage 3: Temporal Event Sequencing

Group events by resident and time window.

Recommended test windows:

- 48 hours
- 72 hours
- 120 hours

The engine should identify whether multiple weak signals form a plausible deterioration pathway.

### Stage 4: Alert Generation

Generate low, medium, high, or critical alerts where event combinations exceed defined thresholds.

Each alert should include:

- Alert type
- Risk level
- Linked evidence events
- Timeline
- Explanation
- Recommended review action

### Stage 5: Manual Review

Manually review a sample of generated alerts.

Review criteria:

- Does the evidence trail match the alert?
- Is the timeline understandable?
- Would a care manager understand why the alert was generated?
- Is the alert clinically or operationally plausible?
- Is any source event missing from the explanation?

## Metrics

Track the following:

- Records processed successfully
- NLP extraction accuracy
- Deterioration pathway detection rate
- Missed-observation detection rate
- Handover omission detection rate
- Evidence-trail completeness
- False-positive alert rate
- False-negative alert rate
- Manual reviewer plausibility rating

## Pass Criteria For Early Feasibility

For controlled synthetic validation, suggested minimum feasibility thresholds are:

- NLP extraction accuracy: 80 percent or higher
- Deterioration detection: 75 percent or higher
- Missed-observation detection: 85 percent or higher
- Handover omission detection: 75 percent or higher
- Evidence-trail completeness: 90 percent or higher
- Manual plausibility rating: 80 percent or higher

## Limitations

Synthetic validation is suitable for early technical feasibility testing, but it is not a substitute for live pilot validation. Real-world care notes may include inconsistent wording, missing entries, abbreviations, local workflow variation, and human documentation habits that are difficult to fully simulate.

