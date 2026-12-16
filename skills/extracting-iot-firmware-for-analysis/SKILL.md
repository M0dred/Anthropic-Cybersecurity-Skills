---
name: extracting-iot-firmware-for-analysis
description: >-
  Extracts firmware from IoT devices for security analysis: read flash via UART/JTAG/SPI, dump eMMC, unpack firmware images, and identify vulnerabilities in embedded systems. Use when assessing IoT device security, when a firmware backdoor is suspected, when analyzing proprietary IoT devices, or when building IoT security research capabilities. Keywords: IoT firmware, firmware extraction, UART, JTAG, SPI flash, embedded analysis.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: hardware-firmware-security
tags:
- hardwarefirmwaresecurity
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

# Extracting IoT Firmware for Analysis

## When to Use

- IoT device firmware needs extraction and security analysis
- An analyst needs a repeatable procedure with verification steps.
- The task involves hardware firmware security and requires documented evidence.

**Do not use** for tasks outside hardware firmware security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to UART/JTAG/SPI.

### Step 1: Identify debug ports
Find UART/JTAG headers on PCB.

```bash
# Visual inspection, continuity test
# UART: TX/RX/GND/VCC pads
# JTAG: TCK/TMS/TDI/TDO/TRST
```

### Step 2: Connect and read flash
Read SPI flash.

```bash
flashrom -p ch341a_spi -r firmware.bin
```

### Step 3: Unpack firmware
Extract filesystem and binaries.

```bash
binwalk -e firmware.bin
unsquashfs squashfs-root.sqfs
```

### Step 4: Analyze for backdoors
Check for suspicious binaries.

```bash
yara rules.yar firmware_root/
strings -n 8 suspicious_binary | grep -iE "telnet|backdoor|root|admin"
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not identifying debug ports first.
- Using wrong voltage level - 5V can damage 3.3V boards.
- Not checking for anti-debugging in firmware.
- Ignoring compressed or encrypted partitions.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
