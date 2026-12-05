---
name: processing-email-for-phishing-investigation
description: >-
  Adds email details to the relevant context entities and handles original email attachments. The v2 enables parsing email artifacts more efficiently, including. Processes headers, body, and attachments for phishing. Use when email for phishing investigation must be parsed for evidence, or when an alert needs confirmation from email for phishing investigation. Keywords: processing, email, for, phishing, investigation, analysis, parsing, phishing defense. Do not use for parsing email messages for investigation - use `parsing-email-messages-for-investigation`.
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

# Processing Email for Phishing Investigation

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for parsing email messages for investigation - use `parsing-email-messages-for-investigation`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to Email parsing.

### Step 1: Parse the message
Load headers and body.

```bash
python3 scripts/agent.py parse --file report.eml --out report.json
```

### Step 2: Extract attachments
Pull and hash attachments.

```bash
python3 scripts/agent.py attachments --file report.eml --out-dir ./att
```

### Step 3: Extract indicators
Pull URLs, domains, hashes.

```bash
python3 scripts/agent.py indicators --file report.eml --json
```

### Step 4: Check authentication
Verify SPF/DKIM/DMARC.

```bash
python3 scripts/agent.py headers --file report.eml
```
Platform Commands

```python
# Extract investigation fields from an email
import email, json, hashlib
raw = open('report.eml','rb').read()
m = email.message_from_bytes(raw)
attachments = []
for p in m.walk():
    if p.get_filename():
        payload = p.get_payload(decode=True) or b''
        attachments.append({'name': p.get_filename(), 'sha256': hashlib.sha256(payload).hexdigest()})
print(json.dumps({'from': m.get('From'), 'subject': m.get('Subject'), 'attachments': attachments}, indent=2))
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not parsing the full MIME structure.
- Not extracting nested attachments.
- Ignoring encoding tricks.
- Not checking authentication results.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
