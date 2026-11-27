---
name: detecting-deepfake-media
description: >-
  Detects and forensically analyzes deepfake audio and video: run automated deepfake detectors, examine metadata and compression artifacts, analyze facial landmark inconsistencies, verify audio spectrograms, and build an evidence record for incident reporting. Covers voice cloning, face-swap, lip-sync, and reenactment deepfakes. Use when a suspicious audio or video file is received, when executive impersonation is suspected, when media needs forensic validation, or when training staff on deepfake indicators. Keywords: deepfake detection, deepfake forensics, voice cloning, face swap, media forensics.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: ai-security
tags:
- aisecurity
- security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.CM-01
- RS.AN-03
- PR.AC-05
mitre_attack:
- T1078
- T1566
- T1059
---

# Detecting Deepfake Media

## When to Use

- deepfake media is suspected or needs forensic analysis
- An analyst needs a repeatable procedure with verification steps.
- The task involves ai security and requires documented evidence.

**Do not use** for tasks outside ai security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

### Step 1: Validate the scope

Confirm the target, the authorization, and the expected outcome. Record the
starting state so the change can be verified and rolled back.

### Step 2: Execute the procedure

Run the commands or API calls for this procedure. Capture the exact request
and response for the evidence record.

### Step 3: Verify

Confirm the outcome matches the expected state. Run an independent check
from a second vantage point where possible.

### Step 4: Record

Document the change, the operator, the ticket, the timestamp, and the
rollback command in the incident or change record.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls

- Skipping the dry run or plan phase before making changes.
- Not recording the starting state, making rollback impossible.
- No independent verification of the outcome.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
