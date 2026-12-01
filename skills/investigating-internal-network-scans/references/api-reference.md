# API Reference - Investigating Internal Network Scans

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# Identify scan sources and targeted ports
tcpdump -r capture.pcapng -nn 'tcp[tcpflags] & tcp-syn != 0' | awk '{print $3, $5}' | sort | uniq -c | sort -rn | head
```

## Script

```bash
python3 scripts/agent.py --help
```
