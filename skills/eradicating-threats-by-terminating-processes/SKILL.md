---
name: eradicating-threats-by-terminating-processes
description: >-
  Is one of the in the eradication plan. This handles the termination of the processes as a crucial step in the eradication action. The executes actions of process termination, which is a crucial step in the eradication process. The process termination can. Terminates the process tree and verifies no respawn. Use when an active incident requires malicious processes to be cut off, or when a detection names malicious processes and containment is authorized. Keywords: eradicating, threats, terminating, processes, containment, response, incident response. Do not use for eradicating threats by deleting files - use `eradicating-threats-by-deleting-files`.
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

# Eradicating Threats by Terminating Processes

## When to Use

- An intrusion is active and malicious processes must be cut off now.
- A detection or analyst decision requires malicious processes to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for eradicating threats by deleting files - use `eradicating-threats-by-deleting-files`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Endpoint EDR.

### Step 1: Identify the process tree
Find the malicious process and all its children.

```bash
curl "https://api.crowdstrike.com/processes/entities/processes/v1?filter=device_id:'<id>'" \
  -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[] | {filename, command_line, parent, process_id}'
```

### Step 2: Kill the process tree
Terminate parent and all children - not just the leaf.

```bash
# Windows
powershell -Command "Stop-Process -Id <parent_pid> -Force; Get-CimInstance Win32_Process -Filter \"ParentProcessId=<parent_pid>\" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"

# Linux
pkill -P <parent_pid> ; kill <parent_pid>
```

### Step 3: Verify no respawn
Wait and confirm the process does not restart.

```bash
sleep 30
ps aux | grep -v grep | grep "<process_name>" || echo "process terminated"
```

### Step 4: Check for persistence
Find and remove the persistence mechanism that would restart it.

```bash
# Check scheduled tasks, services, run keys
schtasks /query /fo csv | findstr /i "<process>"
reg query HKLM\Software\Microsoft\Windows\CurrentVersion\Run
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```powershell
# Terminate a process tree and verify no respawn
Stop-Process -Id 4242 -Force
Get-CimInstance Win32_Process -Filter "ParentProcessId=4242" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
Get-Process -Id 4242 -ErrorAction SilentlyContinue
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Killing only the leaf process - parent respawns it.
- Not removing persistence - process restarts on reboot.
- Killing a critical system process - causes outage.
- No verification that the process stayed dead.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
