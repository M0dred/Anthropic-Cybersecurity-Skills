# API Reference - Analyzing Harvest Now Decrypt Later

## Inventory long-lived secrets

```bash
# Find TLS endpoints with long-lived certificates
openssl s_client -connect host:443 -servername host </dev/null 2>/dev/null | openssl x509 -noout -dates -subject

# List cipher suites and key exchange
nmap --script ssl-enum-ciphers -p 443 host
```

## Assess quantum exposure

```bash
# Identify RSA/ECC keys in code and configs
grep -rE 'BEGIN (RSA|EC) PRIVATE KEY' --include='*.pem' --include='*.key' .
grep -rE '(rsa|ecdsa|diffie-hellman)' --include='*.conf' --include='*.yaml' .
```
