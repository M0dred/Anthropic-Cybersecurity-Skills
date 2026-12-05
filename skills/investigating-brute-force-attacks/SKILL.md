---
name: investigating-brute-force-attacks
description: >-
  Investigates a "Brute Force" incident by gathering user and IP information, and calculating the incident severity based on the gathered information and information received from the user. It then performs remediation. This is done based on the phases for handling an incident as they are described in the SANS Institute â€˜Incident Handlerâ€™s Handbookâ€™ by Patrick Kral. The playbook handles the following. Covers 3 vendor variants: Brute Force, CyberArk Identity, SANS. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: investigating, brute, force, attacks, incident response. Do not use for the vendor-neutral procedure - use the matching generic skill.
domain: cybersecurity
subdomain: incident-response
tags:
- incident-response
- containment
- soc-operations
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MA-01
- RS.MI-01
- RS.AN-03
mitre_attack:
- T1486
- T1566
- T1078
---

# Investigating Brute Force Attacks

## When to Use

- The environment uses one of: Brute Force, CyberArk Identity, SANS.
- investigating brute force attacks must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to SIEM and firewall.

### Step 1: Identify source
Find attacking IP.

```bash
index=windows EventCode=4625 | stats count by src_ip, user | where count > 10 | sort -count
```

### Step 2: Distinguish type
Brute force vs stuffing.

```bash
index=windows EventCode=4625 | stats dc(user) as distinct_users, count by src_ip | where distinct_users > 5
```

### Step 3: Enrich source
Check if malicious.

```bash
python3 scripts/agent.py --type ip --value 203.0.113.10
```

### Step 4: Check success
Look for 4624.

```bash
index=windows EventCode=4624 src_ip="203.0.113.10" | stats count by user
```

### Step 5: Contain
Block and disable.
Vendor Variants

### Brute Force Investigation - Generic - SANS

Source pack: SANS

Investigates a "Brute Force" incident by gathering user and IP information, and calculating the incident severity based on the gathered information and information received from the user. It then performs remediation. This is done based on the phases for handling an incident as they are described in the SANS Institute â€˜Incident Handlerâ€™s Handbookâ€™ by Patrick Kral. The playbook handles the following use-cases: : ***Disclaimer: This playbook does not ensure compliance to SANS regulations.

Inputs:

- `username`: Username of the user who is suspected of the activity.
- `traps_endpoint_id`: Traps endpoint ID, used for endpoint isolation.
- `logins_count_threshold`: The threshold for number of logins, from which the investigation and remediation will start automatically without waiting for the user's reply. Default is 10.
- `severity_threshold`: The threshold for the severity value from which an automatic remediation takes place. Specify the severity number (default is Critical):0 - Unknown0.5 - Informa
- `internal_range`: A list of internal IP ranges to check IP addresses against. The comma-separated list should be provided in CIDR notation. For example, a list of ranges would be
- `critical_users`: Critical users, separated by comma.
- `critical_endpoints`: Critical endpoints, separated by comma.
- `critical_groups`: Critical groups, separated by comma.

### Brute Force Investigation - Generic

Source pack: Brute Force

Investigates a "Brute Force" incident by gathering user and IP information, calculating the incident severity based on the gathered information and information received from the user, and performs remediation. The playbook handles the following use-cases.

Inputs:

- `username`: Username of the user who is suspected of the activity.
- `src`: Source endpoint that triggered the incident.
- `traps_endpoint_id`: Traps endpoint ID, used for endpoint isolation.
- `logins_count_threshold`: The threshold for number of logins, from which the investigation and remediation will start automatically without waiting for the user"s reply. Default is 10.
- `severity_threshold`: The threshold for the severity value from which an automatic remediation takes place. Specify the severity number (default is Critical): 0 - Unknown, 0.5 - Info
- `internal_range`: A list of internal IP ranges to check IP addresses against. The comma-separated list should be provided in CIDR notation. For example, a list of ranges would be
- `critical_users`: Critical users, separated by comma.
- `critical_endpoints`: Critical endpoints, separated by comma.

### CyberArk - Brute Force_Investigation

Source pack: CyberArk Identity

Investigates a “Brute Force” incident by gathering user and IP information and performs remediation based on the information gathered and received from the user. : If you wish to link this playbook to the relevant alerts automatically, we recommend using the following filters when configuring the playbook triggers: Alert Source = Correlation AND Alert Name = CyberArk Failed Logins.

Inputs:

- `InternalRange`: List of Internal IP ranges
- `UserVerification`: Whether to wait for user verification for blocking those IPs. False - No prompt will be displayed to the user.True - The server will ask the user for blocking v

## Platform Commands

```bash
# Count failed logons by source IP (Windows Event ID 4625)
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625} -MaxEvents 1000 |
  Group-Object { $_.Properties[19].Value } |
  Sort-Object Count -Descending |
  Select-Object Count, Name -First 20

# Linux: auditd failed logins
ausearch -m USER_AUTH --success no -ts today | aureport --auth --summary
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Not checking successful logins.
- Not distinguishing types.
- Ignoring VPN logs.
- Not enriching before blocking.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
