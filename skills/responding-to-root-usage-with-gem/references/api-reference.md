# API Reference - Responding To Root Usage With Gem

## Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Identify root-usage processes
ps -eo pid,ppid,user,comm,args --sort=-%cpu | head -20

# Check recent root logins
last -i | head -20
sudo grep "COMMAND" /var/log/sudo.log | tail -50
```

## Script

```bash
python3 scripts/agent.py --help
```
