---
name: analyzing-phishing-with-machine-learning
description: >-
  Runs various machine-learning based checks on phishing emails and urls, in an attempt to predict whether they are phishing or benign. Uses classifier and similarity signals. Use when phishing with machine-learning signals must be parsed for evidence, or when an alert needs confirmation from phishing with machine-learning signals. Keywords: analyzing, phishing, with, machine, learning, analysis, parsing, phishing defense. Do not use for analyzing macos artifacts with osxcollector - use `analyzing-macos-artifacts-with-osxcollector`.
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

# Analyzing Phishing with Machine Learning

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for analyzing macos artifacts with osxcollector - use `analyzing-macos-artifacts-with-osxcollector`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to ML classifiers.

### Step 1: Extract features
Build feature vector from email.

```python
features = {
  "reply_to_mismatch": 1 if msg.get("Reply-To") != msg.get("From") else 0,
  "urgency_words": sum(1 for w in ["urgent","immediate","act now"] if w in body.lower()),
  "has_attachment": 1 if any(p.get_filename() for p in msg.walk()) else 0,
  "external_sender": 1 if "example.com" not in msg.get("From","") else 0,
}
```

### Step 2: Score with model
Apply classifier.

```python
score = sum(features.values()) / len(features)
print(f"phishing_score: {score:.2f}")
```

### Step 3: Compare with known samples
Benchmark against known phishing/benign.

```python
# Load labeled dataset, compute precision/recall
from sklearn.metrics import precision_recall_fscore_support
```
```
Platform Commands

```python
# Score phishing likelihood using header features
features = {
  'reply_to_mismatch': 1 if msg.get('Reply-To') != msg.get('From') else 0,
  'urgency_words': sum(1 for w in ['urgent','immediate','act now'] if w in body.lower()),
  'has_attachment': 1 if any(p.get_filename() for p in msg.walk()) else 0,
  'external_sender': 1 if 'example.com' not in msg.get('From','') else 0,
}
score = sum(features.values()) / len(features)
print(f'phishing_score: {score:.2f} features={features}')
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not extracting the right features.
- Over-relying on single feature.
- Not benchmarking against labeled data.
- Ignoring adversarial inputs.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
