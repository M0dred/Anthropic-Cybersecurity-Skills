# API Reference - Unit Testing Detection Rules

## Sigma test harness

```bash
pip install sigma-cli pysigma-backend-splunk pytest
sigma convert -t splunk -p splunk_windows rules/proc_creation.yml
```

```python
# tests/test_proc_creation.py
def test_matches_mimikatz(run_rule):
    events = [{"EventID": 1, "Image": "C:\\tools\\mimikatz.exe", "CommandLine": "sekurlsa::logonpasswords"}]
    assert run_rule("proc_creation", events) is True

def test_no_match_on_notepad(run_rule):
    events = [{"EventID": 1, "Image": "C:\\Windows\\notepad.exe"}]
    assert run_rule("proc_creation", events) is False
```
