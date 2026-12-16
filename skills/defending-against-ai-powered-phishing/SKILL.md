---
name: defending-against-ai-powered-phishing
description: >-
  Defends against AI-generated phishing emails that bypass traditional detection: analyze linguistic patterns, implement behavioral detection, use AI-powered email security, and train users on deepfake phishing indicators. Use when phishing emails show AI-generated characteristics, when BEC emails are highly polished, when traditional spam filters fail, or when building AI-aware email security. Keywords: AI phishing, deepfake phishing, GPT phishing, AI BEC, LLM phishing.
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

# Defending Against AI-Powered Phishing

## When to Use

- AI-generated phishing emails are suspected or detected
- An analyst needs a repeatable procedure with verification steps.
- The task involves ai security and requires documented evidence.

**Do not use** for tasks outside ai security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to AI email defense.

### Step 1: Analyze linguistic patterns
Check for AI-generated text.

```python
import statistics
sentences = body.split(".")
lengths = [len(s.split()) for s in sentences if s.strip()]
variance = statistics.variance(lengths) if len(lengths) > 1 else 0
print(f"sentence_length_variance: {variance}")
```

### Step 2: Check authentication
Verify SPF/DKIM/DMARC.

```bash
python3 scripts/agent.py headers --file report.eml
```

### Step 3: Deploy AI-aware controls
Enable mailbox intelligence protection.

```powershell
Set-AntiPhishPolicy -Identity Default -EnableMailboxIntelligenceProtection $true
```

### Step 4: Train users
Educate on AI-generated phishing indicators.
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Only checking linguistic patterns.
- Not checking authentication.
- Ignoring deepfake voice/video.
- Not updating training regularly.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
