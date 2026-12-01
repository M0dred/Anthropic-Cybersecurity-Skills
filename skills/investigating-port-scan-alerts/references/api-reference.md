# API Reference - Investigating Port Scan Alerts

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# Top talkers by SYN count
tshark -r capture.pcapng -Y 'tcp.flags.syn==1 && tcp.flags.ack==0' \
  -T fields -e ip.src -e tcp.dstport | sort | uniq -c | sort -rn | head -20
```

## Script

```bash
python3 scripts/agent.py --help
```
