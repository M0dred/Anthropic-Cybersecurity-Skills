---
name: investigating-command-interpreter-alerts
description: >-
  Handles command and scripting interpreter alerts based on the MITRE T1059 technique. An attacker might abuse command and script interpreters to execute commands, scripts, or binaries. Most systems come with some kind of built-in command line interface and. Focuses on T1059 PowerShell, cmd, and shell execution. Use when an alert names command-interpreter alerts and the scope is unknown, or when a timeline is needed for command-interpreter alerts. Keywords: investigating, command, interpreter, alerts, investigation, triage, endpoint security. Do not use for investigating masquerading alerts - use `investigating-masquerading-alerts`.
domain: cybersecurity
subdomain: endpoint-security
tags:
- endpoint-security
- edr
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MI-01
- PR.AC-05
- DE.CM-01
mitre_attack:
- T1059
- T1021
- T1562
---

# Investigating Command Interpreter Alerts

## When to Use

- An alert names command-interpreter alerts and the scope is not yet known.
- An incident needs a timeline and a verdict before containment.
- A review challenges whether the original conclusion was supported.

**Do not use** for investigating masquerading alerts - use `investigating-masquerading-alerts`.

## Prerequisites

- Read access to the relevant telemetry and asset inventory.
- The entity identifiers: user, host, IP, or application.
- A case or ticket to attach evidence to.

## Workflow

The steps below are specific to Windows events.

### Step 1: Get events
Pull suspicious commands.

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4688} -MaxEvents 500 | Where-Object { $_.Properties[5].Value -match 'cmd\.exe|powershell\.exe' }
```

### Step 2: Check encoded
Look for Base64.

```powershell
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-Sysmon/Operational'; Id=4104} -MaxEvents 200 | ForEach-Object { $_.Properties[2].Value } | Where-Object { $_ -match 'Invoke-|IEX|FromBase64' }
```

### Step 3: Correlate parent
Check parent.

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4688} -MaxEvents 100 | Select-Object @{n='Parent';e={$_.Properties[13].Value}}, @{n='Child';e={$_.Properties[5].Value}}
```

### Step 4: Contain if malicious
Isolate and block.
Platform Commands

```powershell
# Hunt for suspicious cmd.exe and powershell.exe executions
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4688} -MaxEvents 500 |
  Where-Object { $_.Properties[5].Value -match 'cmd\.exe|powershell\.exe' } |
  Select-Object TimeCreated,
    @{n='Parent';e={$_.Properties[13].Value}},
    @{n='Process';e={$_.Properties[5].Value}},
    @{n='CmdLine';e={$_.Properties[8].Value}} |
  Sort-Object TimeCreated -Descending | Format-Table -AutoSize
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Only checking one source.
- Not checking encoded commands.
- Ignoring parent legitimacy.
- Not correlating network.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
