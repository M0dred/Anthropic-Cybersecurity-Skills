# API Reference - Building Threat Hunting Hypothesis Library

## Structure a hypothesis

```yaml
id: H-0042
tactic: TA0003
technique: T1547.001
statement: >
  If an adversary establishes persistence via Run keys, we will see
  reg add commands writing to HKCU\Software\Microsoft\Windows\CurrentVersion\Run
  on hosts that do not normally run software installers.
data_sources: [sysmon, edr_process, registry]
hunt_query: |
  event.code:13 and registry.path:*CurrentVersion\\Run*
expected_benign: installer software, IT management agents
```

## Track outcomes

```bash
# Count hypotheses by status
grep -h '^status:' hypotheses/*.yaml | sort | uniq -c
```
