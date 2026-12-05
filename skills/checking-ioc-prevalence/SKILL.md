---
name: checking-ioc-prevalence
description: >-
  The queries the analytics module to receive the prevalence of an IOC. Supported IOCs. Measures how widely an indicator appears in the estate. Use when an alert names indicator prevalence and context is needed before a decision, or when a block or escalation depends on indicator prevalence reputation. Keywords: checking, ioc, prevalence, enrichment, reputation, threat intelligence. Do not use for checking email domains against blocklists - use `checking-email-domains-against-blocklists`.
domain: cybersecurity
subdomain: threat-intelligence
tags:
- threat-intelligence
- ioc
- enrichment
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- DE.AE-02
- RS.AN-03
mitre_attack:
- T1588.001
- T1071
- T1595
---

# Checking Ioc Prevalence

## When to Use

- A detection names indicator prevalence and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for checking email domains against blocklists - use `checking-email-domains-against-blocklists`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to SIEM platforms.

### Step 1: Query across all data sources
Count how many hosts and users are affected.

```bash
# Splunk
index=* ("203.0.113.10" OR "evil.example") earliest=-30d
| stats dc(host) as distinct_hosts, dc(user) as distinct_users, first(_time) as first_seen, last(_time) as last_seen
```

### Step 2: Calculate prevalence
Compare against total asset count.

```bash
# Get total assets
eventtype=asset | stats dc(host) as total_hosts
# Calculate percentage
| eval prevalence_pct = round(distinct_hosts / total_hosts * 100, 1)
```

### Step 3: Rank by criticality
Prioritize hosts with critical assets.

```bash
| join type=inner host [search eventtype=asset criticality="high"]
| stats count by host, criticality
```

### Step 4: Document
Record prevalence, affected assets, and recommended action.
Platform Commands

```spl
index=* ("203.0.113.10" OR "evil.example") earliest=-30d
| stats dc(host) as distinct_hosts, dc(user) as distinct_users, first(_time) as first_seen, last(_time) as last_seen
| eval prevalence_pct = round(distinct_hosts / 1000 * 100, 1)
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Querying only one data source - blind spots.
- Not comparing against total asset count.
- Ignoring asset criticality - all hosts are not equal.
- Not recording the query time window.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
