# API Reference - Implementing Detection As Code

## Repository layout

```
detections/
  sigma/
  splunk/
  sentinel/
  tests/
  .github/workflows/detection-ci.yml
```

## CI pipeline

```yaml
name: detection-ci
on: [pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: pip install sigma-cli pysigma-backend-splunk
      - run: sigma check sigma/
      - run: python tests/run_rule_tests.py
```
