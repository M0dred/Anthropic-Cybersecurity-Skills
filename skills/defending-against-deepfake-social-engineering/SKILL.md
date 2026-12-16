---
name: defending-against-deepfake-social-engineering
description: >-
  Defends against deepfake voice and video social engineering: verify executive requests through alternate channels, implement callback procedures for sensitive requests, train staff on deepfake indicators, and deploy deepfake detection tools. Use when a voice or video call is suspected to be deepfaked, when executives are impersonated in calls, when finance receives unusual voice requests, or when building deepfake awareness training. Keywords: deepfake, voice cloning, video deepfake, AI social engineering, vishing defense.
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

# Defending Against Deepfake Social Engineering

## When to Use

- deepfake social engineering is suspected or needs defense
- An analyst needs a repeatable procedure with verification steps.
- The task involves ai security and requires documented evidence.

**Do not use** for tasks outside ai security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to AI social engineering.

### Step 1: Verify alternate channel
Call back.

```text
1. Call known number
2. Challenge question
3. Video with phrase
```

### Step 2: Deploy detection
Use deepfake tools.

```bash
curl -X POST "https://api.sensity.ai/v1/detect" -H "Authorization: Bearer $SENSITY_KEY" -F "media=@suspicious.mp4"
```

### Step 3: Train users
Educate.

```text
- Lip sync mismatch
- Unnatural blinking
- Flat prosody
```
Common Pitfalls
- Verifying via the suspicious channel.
- Not checking metadata for synthesis tools.
- Not training users on deepfake indicators.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
