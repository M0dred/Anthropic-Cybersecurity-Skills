---
name: identifying-attached-email-messages
description: >-
  Identify whether the incident includes an email message attached as an eml or msg file and return the answer to . Also saves the identified entry ID to context for use for later. Commonly used in automated that handle phishing reports sent to a special. Identifies and parses nested messages. Use when attached email messages must be parsed for evidence, or when an alert needs confirmation from attached email messages. Keywords: identifying, attached, email, messages, analysis, parsing, phishing defense. Do not use for identifying email campaigns by similarity - use `identifying-email-campaigns-by-similarity`.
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

# Identifying Attached Email Messages

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for identifying email campaigns by similarity - use `identifying-email-campaigns-by-similarity`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

### Step 1: Preserve the artifact

Hash it before analysis and work on a copy.

### Step 2: Parse

Use the artifact-specific parser; record the tool and version.

### Step 3: Extract

Pull the fields that matter for the investigation, keeping context for each.

### Step 4: Normalize

Map to the shared schema, de-duplicate, and mark confidence.

### Step 5: Report

Write findings with the evidence path, the commands used, and the limits of the analysis.

## Platform Commands

```python
# Extract and identify attached email messages
import email, hashlib
m = email.message_from_bytes(open('report.eml','rb').read())
for part in m.walk():
    if part.get_content_type() == 'message/rfc822':
        inner = part.get_payload()[0]
        print(f'Attached email: From={inner.get("From")} Subject={inner.get("Subject")}')
    elif part.get_filename():
        payload = part.get_payload(decode=True) or b''
        ext = part.get_filename().lower().split('.')[-1]
        print(f'Attachment: {part.get_filename()} sha256={hashlib.sha256(payload).hexdigest()[:16]}... ext={ext}')
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls

- Analyzing the original instead of a copy.
- Claiming content that is encrypted or truncated.
- Dropping context when de-duplicating.
- No tool version, so the result is not reproducible.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
