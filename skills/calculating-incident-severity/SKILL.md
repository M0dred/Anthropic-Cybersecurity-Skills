---
name: calculating-incident-severity
description: >-
  Computes a defensible incident severity from six inputs: asset criticality,
  indicator verdicts, ATT&CK technique impact, data sensitivity, blast radius,
  and confidence. Produces a Critical/High/Medium/Low rating with a per-factor
  rationale that survives review, and supports recalculation as facts change.
  Use when a new alert needs triage, when an incident is escalated or
  de-escalated, when SLA timers must be set, or when a post-incident review asks
  why the response was sized the way it was. Keywords: severity, triage,
  prioritization, SLA, incident scoring, risk rating.
  Do not use for vulnerability severity - use CVSS or
  performing-cve-prioritization-with-kev-catalog. Do not use for alert
  deduplication - use a SIEM correlation rule.
domain: cybersecurity
subdomain: incident-response
tags:
- incident-response
- triage
- severity
- risk-scoring
- sla
- soc-operations
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MA-01
- RS.AN-03
- GV.RM-01
mitre_attack:
- T1486
- T1566
- T1078
---

# Calculating Incident Severity

## When to Use

- A new alert or report needs a severity before it enters the queue.
- An incident is escalated, de-escalated, or merged with another.
- SLA timers and notification lists depend on the rating.
- A post-incident review challenges the original triage decision.
- A tabletop or audit needs a repeatable scoring method.

**Do not use** for vulnerability severity; CVSS and KEV prioritization answer a
different question. **Do not use** for deduplicating alerts; that is a
correlation problem, not a scoring one.

## Prerequisites

- An asset inventory with a criticality tier per host or service.
- The indicator verdicts from enrichment (malicious, suspicious, unknown).
- The ATT&CK techniques observed, or enough evidence to infer them.
- A data-classification scheme (public, internal, confidential, regulated).
- The incident's current blast radius: one host, one user, one business unit,
  or cross-tenant.

## Workflow

The steps below are specific to Six-factor model.

### Step 1: Collect inputs
Asset, verdict, techniques, sensitivity, blast, confidence.

### Step 2: Normalize and score
Map to 0-1, apply weights.

```bash
python3 scripts/agent.py --input incident.json --model severity
```

### Step 3: Apply modifiers
Active(+1), regulated(floor High), repeat(+1), low conf(cap Medium).

### Step 4: Explain
Record per-factor contributions.

```bash
python3 scripts/agent.py --input incident.json | jq '.factors'
```
Verification

- The weighted contributions sum to the total score (within rounding).
- The rating matches the band table, including modifiers.
- Every factor has a source: inventory, enrichment, ATT&CK mapping, or
  classification policy.
- A second analyst given the same inputs produces the same rating.
- The incident record contains the rationale, not just the number.

## Common Pitfalls
- No model - vibes.
- Ignoring asset criticality.
- Never recalculating.
- Hidden rationale.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - input schema, weights, technique table
- `references/standards.md` - NIST, ISO 27035, ATT&CK impact mapping
- `references/workflows.md` - modifiers, recalculation, review template
- `scripts/agent.py` - score, explain, batch
- `references/variants.md` - vendor-specific implementations of this procedure
