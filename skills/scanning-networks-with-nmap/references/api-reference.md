# API Reference - Scanning Networks With Nmap

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Nmap: full port scan
nmap -Pn -sS -p- --min-rate 1000 -oA scan-203.0.113.10 203.0.113.10

# Service version detection
nmap -Pn -sV -p 22,80,443 -oA scan-services 203.0.113.10

# Vulnerability scan with NSE
nmap --script vuln -p 80,443 203.0.113.10
```

## Script

```bash
python3 scripts/agent.py --help
```
