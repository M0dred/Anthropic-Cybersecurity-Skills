---
name: hunting-phishing-indicators
description: >-
  Hunt indicators related to phishing with available integrations and then handle the results. Handling the results will include setting relevant incident fields that will be displayed in the layout and optionally, opening new incidents according to the. Covers mail, proxy, and endpoint telemetry. Use when activity related to phishing indicators is suspected elsewhere in the estate, or when a hunt needs queries for phishing indicators. Keywords: hunting, phishing, indicators, detection, phishing defense. Do not use for hunting indicators with fireeye hx - use `hunting-indicators-with-fireeye-hx`.
domain: cybersecurity
subdomain: phishing-defense
tags:
- phishing-defense
- email-security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.AE-02
- RS.AN-03
- PR.AT-01
mitre_attack:
- T1566.001
- T1566.002
- T1204.002
---

# Hunting Phishing Indicators

## When to Use

- A threat report or incident suggests phishing indicators may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for hunting indicators with fireeye hx - use `hunting-indicators-with-fireeye-hx`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to Email and endpoint.

### Step 1: Search for phishing emails
Query mail logs for suspicious messages.

```bash
# Splunk
index=email (subject="*invoice*" OR subject="*urgent*" OR subject="*password*") | stats count by sender, subject | sort -count

# Sentinel
EmailEvents | where Subject has_any ("invoice","urgent","password") | project Timestamp,SenderFromAddress,Subject
```

### Step 2: Check sender reputation
Enrich sender domains and IPs.

```bash
python3 scripts/agent.py --type domain --value evil.example
```

### Step 3: Extract IOCs
Pull URLs, attachments, and sender info.

```bash
index=email (subject="*invoice*") | rex field=_raw "(?i)(https?://[^\s]+)" | stats count by url
```

### Step 4: Correlate with endpoint activity
Check if recipients clicked or opened attachments.

```bash
index=endpoints user="recipient@example.com" earliest=-24h | stats count by action, process_name
```
Platform Commands

```kql
EmailEvents
| where Timestamp > ago(7d)
| where Subject has_any ("invoice","payment","urgent","password")
| summarize Count=count() by SenderFromAddress, Subject
| where Count > 3
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Only checking email - not endpoint activity.
- Not extracting IOCs from URLs and attachments.
- Ignoring campaign scope - other users may be targeted.
- Not enriching sender before blocking.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/integration-catalog-phishing-defense.md` - integration and automation catalog for this domain
