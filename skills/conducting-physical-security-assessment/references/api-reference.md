# API Reference - Conducting Physical Security Assessment

## Pre-assessment

```bash
# Verify authorization and scope
cat engagement/roe.md | grep -E 'physical|premises|badge'
```

## Access control testing

```text
1. Tailgating test at the main entrance (authorized)
2. Badge cloning: read 125 kHz / 13.56 MHz credentials with a Proxmark3
3. Door prop test at a fire exit
4. Visitor badge scope check
5. Reception challenge test
```

## Badge reading (authorized hardware only)

```bash
# Proxmark3: identify a credential
pm3 --session
pm3 --> hf search
pm3 --> lf search
```

## Report

| Finding | Severity | Evidence |
|---|---|---|
| Tailgating accepted | High | timestamped photo |
| Badge cloned | Critical | clone read log |
