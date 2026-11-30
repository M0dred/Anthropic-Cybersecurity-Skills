# Workflows - Detecting Iot Botnet Activity

## Decision sequence

```
1. Identify IoT devices on the network
2. Baseline normal IoT traffic
3. Detect botnet C2 patterns
4. Identify the botnet family
5. Contain and remediate
```

## Pre-flight checklist

- [ ] Authorization confirmed and ticket attached.
- [ ] Target and scope recorded.
- [ ] Required credentials and tools available.
- [ ] Rollback command written down.

## Record template

```
Skill:      detecting-iot-botnet-activity
Incident:   INC-1234
Operator:   analyst@example.com
Started:    2026-08-31T10:00Z
Target:     <host/account/indicator>
Evidence:   <path> (sha256 ...)
Result:     <success|partial|failed>
Rollback:   <command>
Review:     2026-09-30
```
