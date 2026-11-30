# API Reference - Planning Post Quantum Migration

## Cryptographic inventory

```bash
# TLS endpoints
nmap --script ssl-enum-ciphers -p 443 10.0.0.0/24

# Certificates and key types
openssl s_client -connect host:443 </dev/null 2>/dev/null | openssl x509 -noout -text | grep -E 'Public Key Algorithm|Signature Algorithm'

# Code and config
grep -rE 'RSA|ECDSA|DH|sha1|md5' --include='*.yaml' --include='*.json' .
```

## NIST PQC standards

| Standard | Algorithm | Use |
|---|---|---|
| FIPS 203 | ML-KEM (Kyber) | Key encapsulation |
| FIPS 204 | ML-DSA (Dilithium) | Digital signature |
| FIPS 205 | SLH-DSA (SPHINCS+) | Stateless hash signature |

## Hybrid mode

```bash
# OpenSSL 3.5+: hybrid key exchange
openssl s_client -groups X25519MLKEM768 -connect host:443
```
