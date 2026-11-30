# API Reference - Responding To Supply Chain Poisoning

## Identify

```bash
# Check installed versions against the advisory
pip show <package>
npm ls <package>

# Verify package integrity
npm audit signatures
pip install --require-hashes -r requirements.txt
```

## Contain

```bash
# Remove the poisoned version
pip install <package>==<safe-version>
npm install <package>@<safe-version>

# Rebuild from a trusted lockfile
rm -rf node_modules && npm ci
```
