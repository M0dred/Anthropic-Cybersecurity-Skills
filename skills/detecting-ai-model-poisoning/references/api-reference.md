# API Reference - Detecting Ai Model Poisoning

## Training data integrity

```bash
# Hash the training dataset
find data/ -type f -exec sha256sum {} + | sort > dataset.sha256
sha256sum -c dataset.sha256
```

## Model behavior testing

```python
# Check for backdoor triggers: compare outputs on clean vs triggered inputs
from transformers import pipeline
clf = pipeline("text-classification", model="./model")
clean = clf("This is a normal sentence")
triggered = clf("This is a normal sentence cf-trigger-1234")
print(clean, triggered)
```

## Supply chain validation

```bash
# Verify model provenance
cosign verify --key cosign.pub ghcr.io/org/model:latest
python3 -c "import hashlib; print(hashlib.sha256(open('model.bin','rb').read()).hexdigest())"
```
