# Opportunity Radar — Data Specification

## 1. Overview

Opportunity Radar is designed to represent opportunity
information through a standardized and structured data model.

This document defines a proposed public-facing data schema.
It does not disclose the confidential production database.

## 2. Opportunity Data Model

| Field | Data Type | Description |
|---|---|---|
| opportunity_id | String | Unique identifier |
| title | String | Opportunity title |
| organization | String | Organizing institution |
| category | String | Opportunity category |
| industry | String | Relevant industry |
| country | String | Country of opportunity |
| city | String | City of opportunity |
| work_mode | Enum | Remote, hybrid, or on-site |
| description | String | Opportunity summary |
| eligibility | Array | Published eligibility requirements |
| eligibility_status | Enum | Eligibility assessment |
| application_status | Enum | Application availability |
| application_url | String | Official application URL |
| deadline | Date or null | Application deadline |
| funding_type | Enum | Funding classification |
| compensation | Object or null | Compensation information |
| verification_status | Enum | Verification outcome |
| source_url | String | Information source |
| discovered_at | Timestamp | Initial discovery |
| verified_at | Timestamp or null | Most recent verification |
| updated_at | Timestamp | Most recent record update |
| priority | Enum | Personalized priority |

## 3. Standardized Status Values

### Verification Status

- verified
- unverified
- pending_review
- source_unavailable

### Eligibility Status

- eligible
- ineligible
- uncertain
- not_assessed

### Application Status

- open
- upcoming
- closed
- rolling
- unknown

### Funding Type

- paid
- fully_funded
- partially_funded
- unpaid
- prize_based
- unknown

### Priority

- high
- medium
- low
- unassigned

## 4. Example JSON Record

The following example is entirely synthetic.

```json
{
  "opportunity_id": "DEMO-001",
  "title": "Artificial Intelligence Research Internship",
  "organization": "Fictional Research Institute",
  "category": "Internship",
  "industry": "Artificial Intelligence",
  "country": "Austria",
  "city": "Vienna",
  "work_mode": "hybrid",
  "description": "Synthetic research internship example.",
  "eligibility": [
    "Undergraduate students",
    "Relevant academic background"
  ],
  "eligibility_status": "not_assessed",
  "application_status": "unknown",
  "application_url": "https://example.com/apply",
  "deadline": null,
  "funding_type": "paid",
  "compensation": {
    "amount": 1500,
    "currency": "EUR",
    "period": "month"
  },
  "verification_status": "unverified",
  "source_url": "https://example.com",
  "discovered_at": "2026-12-16T08:00:00Z",
  "verified_at": null,
  "updated_at": "2026-12-16T08:00:00Z",
  "priority": "unassigned"
}
```

## 5. Data Validation Principles

The intended validation framework includes:

- Unique opportunity identifiers.
- Standardized date and timestamp formats.
- Consistent category values.
- Valid application URL formats.
- Explicit representation of missing information.
- Separation of verified and unverified records.
- Duplicate detection.
- Preservation of source provenance.
- Periodic data freshness assessment.

URL format validation alone does not establish that an
opportunity exists or that applications are open.

## 6. Logical Data Relationships

```mermaid
erDiagram
    ORGANIZATION ||--o{ OPPORTUNITY : offers
    OPPORTUNITY ||--o{ SOURCE_REFERENCE : documented_by
    OPPORTUNITY ||--o{ VERIFICATION_EVENT : undergoes
    OPPORTUNITY ||--o{ ELIGIBILITY_ASSESSMENT : receives
    OPPORTUNITY ||--o{ REPORT_ENTRY : appears_in
    REPORT ||--o{ REPORT_ENTRY : contains
```

This diagram represents a proposed relational data model.

## 7. Data Lifecycle

1. Discovery.
2. Collection.
3. Normalization.
4. Verification.
5. Classification.
6. Eligibility assessment.
7. Prioritization.
8. Reporting.
9. Periodic reverification.
10. Archiving.

## 8. Data Privacy

Personal information, private user profiles, credentials,
internal source inventories, and confidential production
records are excluded from this public repository.

Public demonstration datasets must be synthetic or
appropriately sanitized.

## 9. Future Development

- Machine-readable JSON Schema.
- Relational database implementation.
- Automated schema validation.
- Data quality monitoring.
- Opportunity history tracking.
- Versioned records.
- Automated data integrity testing.
- Analytics and reporting integration.

## 10. Implementation Status

This specification represents a proposed technical data model.

It is not a claim that the complete database architecture
or automated validation pipeline has been implemented.

---

Copyright © 2026 Hitesh Kumar. All rights reserved.
