---
name: searching-siem-for-failed-logins
description: >-
  Searches for failed logon on a specific user by querying logs from different sources. Searches SIEM, IdP, and VPN logs for failed logins. Use when activity related to SIEM data for failed logins is suspected elsewhere in the estate, or when a hunt needs queries for SIEM data for failed logins. Keywords: searching, siem, for, failed, logins, hunting, detection, soc operations. Do not use for searching sandbox for hash - use `searching-sandbox-for-hash`.
domain: cybersecurity
subdomain: soc-operations
tags:
- soc-operations
- siem
- triage
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.AE-02
- RS.AN-03
- RS.MA-01
mitre_attack:
- T1078
- T1059
- T1566
---

# Searching Siem for Failed Logins

## When to Use

- A threat report or incident suggests SIEM data for failed logins may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for searching sandbox for hash - use `searching-sandbox-for-hash`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to SIEM platforms.

### Step 1: Query failed logins
Search for authentication failures.

```bash
# Splunk
index=windows EventCode=4625 | stats count by src_ip, user | where count > 10 | sort -count

# Sentinel
SecurityEvent | where EventID==4625 | summarize count() by IpAddress, Account | where count_ > 10
```

### Step 2: Identify patterns
Look for brute force, password spray, or credential stuffing.

```bash
index=windows EventCode=4625 | stats dc(user) as distinct_users, count as total_failures by src_ip | where distinct_users > 5
```

### Step 3: Enrich source IPs
Check if sources are known malicious.

```bash
python3 scripts/agent.py --type ip --value 203.0.113.10
```

### Step 4: Contain if malicious
Block source IPs and disable compromised accounts.
Platform Commands

```spl
index=windows EventCode=4625
| stats count by src_ip, user
| where count > 10
| sort -count
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Only checking one log source.
- Not distinguishing brute force from credential stuffing.
- Ignoring successful logons after failures - password was guessed.
- Not enriching source IPs before blocking.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
