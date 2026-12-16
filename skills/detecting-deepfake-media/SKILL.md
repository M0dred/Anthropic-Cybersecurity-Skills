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

The steps below are specific to Deepfake detection.

### Step 1: Run automated detection
Submit to detector.

```bash
curl -X POST "https://api.sensity.ai/v1/detect" -H "Authorization: Bearer $SENSITY_KEY" -F "media=@suspicious.mp4"
```

### Step 2: Analyze metadata
Check creation tools.

```bash
exiftool suspicious.mp4 | grep -E "CreateDate|Software|Encoder"
```

### Step 3: Analyze frames
Extract and examine.

```bash
ffmpeg -i suspicious.mp4 -vf "select='gt(scene,0.3)'" -vsync vfr frames/%04d.png
```

### Step 4: Analyze audio
Check for synthesis artifacts.

```bash
ffmpeg -i suspicious.mp4 -vn -ac 1 audio.wav
python3 -c "import librosa,numpy as np; y,sr=librosa.load('audio.wav'); print('rms',np.sqrt(np.mean(y**2)))"
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Only checking one detection method.
- Not analyzing audio.
- Ignoring metadata.
- Not preserving original.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
