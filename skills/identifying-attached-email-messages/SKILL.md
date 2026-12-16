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

The steps below are specific to Email parsing.

### Step 1: Parse MIME
Find attached messages.

```bash
python3 -c "import email; m=email.message_from_bytes(open('r.eml','rb').read()); [print(p.get_content_type()) for p in m.walk() if p.get_content_type()=='message/rfc822']"
```

### Step 2: Extract attachments
Pull and hash.

```bash
python3 scripts/agent.py attachments --file report.eml --out-dir ./att
```

### Step 3: Check nested
Look for forwarded content.

```bash
python3 -c "import email; m=email.message_from_bytes(open('r.eml','rb').read()); [print(p.get_filename()) for p in m.walk() if p.get_content_type()=='message/rfc822']"
```
Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not parsing nested messages.
- Ignoring attachment types.
- Not hashing attachments.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
