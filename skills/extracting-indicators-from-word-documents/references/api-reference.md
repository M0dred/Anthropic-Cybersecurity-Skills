# API Reference - Extracting Indicators From Word Documents

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```python
import zipfile, re
with zipfile.ZipFile("sample.docx") as z:
    xml = z.read("word/document.xml").decode("utf-8", "replace")
print(re.findall(r"https?://[^<\s]+", xml))
```

## Script

```bash
python3 scripts/agent.py --help
```
