# API Reference - Analyzing Macos Artifacts With Osxcollector

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```bash
# Compare process trees across two hosts
ps -eo pid,ppid,user,comm,args --sort=pid > hostA.txt
ssh hostB 'ps -eo pid,ppid,user,comm,args --sort=pid' > hostB.txt
diff -u hostA.txt hostB.txt
```

## Script

```bash
python3 scripts/agent.py --help
```
