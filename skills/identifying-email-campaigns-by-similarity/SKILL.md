---
name: identifying-email-campaigns-by-similarity
description: >-
  Find a campaign of emails based on their textual similarity. This script can be executed upon each new incoming Phishing incident. The script would search among past incidents whether past incidents with high text similarity to the current one exist. The. Groups messages by textual similarity. Use when email campaigns by similarity must be parsed for evidence, or when an alert needs confirmation from email campaigns by similarity. Keywords: identifying, email, campaigns, similarity, analysis, parsing, phishing defense. Do not use for identifying attached email messages - use `identifying-attached-email-messages`.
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

# Identifying Email Campaigns by Similarity

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for identifying attached email messages - use `identifying-attached-email-messages`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to Email analysis.

### Step 1: Cluster by sender domain
Group emails by originating domain.

```bash
python3 -c "import collections; domains=[m.get('From','').split('@')[-1].strip('>') for m in msgs]; [print(d,c) for d,c in collections.Counter(domains).most_common(10)]"
```

### Step 2: Compare subjects
Find similar subject lines.

```bash
python3 -c "from difflib import SequenceMatcher; print(SequenceMatcher(None, s1, s2).ratio())"
```

### Step 3: Check attachment hashes
Identify shared attachments.

```bash
sha256sum attachments/* | sort | uniq -c | sort -rn
```

### Step 4: Map campaign scope
Determine all recipients.

```bash
python3 scripts/agent.py collect --campaign-id <id> --out recipients.csv
```
Platform Commands

```python
# Cluster emails by sender domain and subject similarity
import email, collections
from difflib import SequenceMatcher
msgs = [email.message_from_bytes(open(f,'rb').read()) for f in glob.glob('*.eml')]
senders = [m.get('From','') for m in msgs]
domains = [s.split('@')[-1].strip('>') for s in senders]
clusters = collections.Counter(domains)
for d,c in clusters.most_common(10): print(f'{c:3d}  {d}')
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking attachment hashes - campaigns share files.
- Ignoring time distribution - campaigns have patterns.
- Not mapping full campaign scope.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
