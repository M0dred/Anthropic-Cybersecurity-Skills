# API Reference - Version Controlling Detection Rules

## Git workflow

```bash
git checkout -b detection/rule-t1059-encoded-powershell
# add the rule and a test
git add detections/sigma/proc_creation/t1059_encoded_powershell.yml tests/test_t1059.py
git commit -m "detect: encoded PowerShell command lines (T1059.001)"
git push origin detection/rule-t1059-encoded-powershell
```

## Tagging and rollback

```bash
git tag -a det-2026.08 -m "Detection release 2026.08"
git revert <bad-commit>
git push origin main
```

## Changelog

```markdown
## det-2026.08
- add: T1059.001 encoded PowerShell
- tune: T1003 LSASS access (remove signed backup tools)
- remove: T1071.001 deprecated domain list
```

