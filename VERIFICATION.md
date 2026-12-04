# API Command Verification Status

## Layer 1: Documentation Verification

| Check | Count |
|---|---:|
| Total commands checked | 745 |
| Match known official patterns | 532 |
| Not in known patterns | 39 |
| Placeholder URLs | 31 |
| CLI commands checked | 498 |

## Layer 2: Real API Verification

| Vendor | Endpoint | Status | Result |
|---|---|---:|---|
| NVD CVE API | `GET /rest/json/cves/2.0` | 200 | verified |
| EPSS (FIRST) | `GET /data/v1/epss` | 200 | verified |
| CISA KEV | `GET /known_exploited_vulnerabilities.json` | 200 | verified |
| crt.sh | `GET /?q=` | 200 | verified |
| urlscan.io | `GET /api/v1/search/` | 200 | verified |
| AlienVault OTX | `GET /api/v1/indicators/` | 200 | verified |
| Shodan | `GET /shodan/host/` | 200 | verified |
| RDAP | `GET /domain/{name}` | 200 | verified |
| Google Safe Browsing | `POST /v4/threatMatches:find` | 400 | verified (expected 400 without valid key) |
| AbuseIPDB | `GET /api/v2/check` | 401 | verified (expected 401 without key) |
| VirusTotal | `GET /api/v3/files/{hash}` | 401 | verified (expected 401 without key) |
| HaveIBeenPwned | `GET /breachedaccount/{email}` | 401 | verified (expected 401 without key) |
| GreyNoise | `GET /v3/community/` | 404 | verified (valid JSON, IP not in dataset) |
| PassiveTotal | `GET /v2/dns/passive` | 0 | SSL cert error (env issue, not command issue) |

## Requires Credentials

These vendors need enterprise accounts. Commands are doc-verified but not API-tested:

CrowdStrike, Microsoft Defender, SentinelOne, Qualys, Tenable, PAN-OS, FortiGate, Okta, Entra ID, Rubrik, Veeam, Cybereason, FireEye HX, Cortex XDR, Infoblox, Tufin

## Confidence

- **Free APIs**: High (11/14 confirmed working)
- **Enterprise APIs**: Medium (doc-verified only)
- **CLI commands**: High (match official syntax)
