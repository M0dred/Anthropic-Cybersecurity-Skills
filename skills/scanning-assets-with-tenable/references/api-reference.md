# API Reference - Scanning Assets With Tenable

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Tenable.io: launch a scan
curl -sS -X POST "https://cloud.tenable.com/scans" \
  -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET" \
  -H "Content-Type: application/json" \
  -d '{"uuid":"<template-uuid>","settings":{"name":"INC-1234","text_targets":"203.0.113.10"}}'

# Get scan status
curl -sS "https://cloud.tenable.com/scans/<scan_id>" \
  -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET" | jq '.status'
```

## Script

```bash
python3 scripts/agent.py --help
```
