# How to Use These Skills

This library contains **1,056 cybersecurity skills** for AI agents. Each skill is a structured procedure that tells an agent: when to fire, what to do, which commands to run, how to verify, and how to roll back.

## Quick Start

### Option 1: Install as an agent skill

```bash
npx skills add M0dred/Anthropic-Cybersecurity-Skills
```

Works with Claude Code, GitHub Copilot, OpenAI Codex CLI, Cursor, Gemini CLI, and any [agentskills.io](https://agentskills.io)-compatible platform.

### Option 2: Clone and use locally

```bash
git clone https://github.com/M0dred/Anthropic-Cybersecurity-Skills.git
cd Anthropic-Cybersecurity-Skills
```

### Option 3: Use scripts directly (no agent needed)

```bash
# Parse a suspicious email
python3 skills/parsing-email-messages-for-investigation/scripts/agent.py parse --file suspicious.eml

# Analyze a packet capture
python3 skills/analyzing-pcap-files-with-pcapminer/scripts/agent.py beacon --file capture.pcapng

# Score incident severity
python3 skills/calculating-incident-severity/scripts/agent.py --input incident.json

# Enrich an IP address
python3 skills/enriching-external-ip-addresses/scripts/agent.py --type ip --value 203.0.113.10
```

## Skill Anatomy

Every skill follows the same structure:

```
skills/<skill-name>/
├── SKILL.md                    # The procedure (YAML frontmatter + Markdown)
├── references/
│   ├── api-reference.md        # Platform commands and API endpoints
│   ├── standards.md            # NIST CSF, NIST 800-53, MITRE ATT&CK mappings
│   ├── workflows.md            # Decision tree and record template
│   └── variants.md             # Vendor-specific implementations (some skills)
├── scripts/
│   └── agent.py                # Runnable helper with --dry-run and --self-test
├── assets/
│   └── template.md             # Evidence record template
└── LICENSE
```

### SKILL.md sections

| Section | Purpose |
|---|---|
| `## When to Use` | Trigger conditions and negative triggers |
| `## Prerequisites` | Required access, tools, and authorization |
| `## Workflow` | Step-by-step execution with commands |
| `## Verification` | How to confirm the procedure worked |
| `## Common Pitfalls` | Mistakes to avoid |
| `## References` | Links to API docs, standards, and scripts |

## Using Skills with an Agent

### Example: Investigating a suspicious IP

```
User: "This IP 203.0.113.10 is scanning us. Handle it."

Agent process:
1. Loads skill: enriching-external-ip-addresses
   → Queries AbuseIPDB, VirusTotal, ipinfo
   → Result: known scanner, AS64500 bulletproof host

2. Loads skill: calculating-incident-severity
   → Scores: 0.72 High (malicious verdict + critical asset)

3. Loads skill: blocking-malicious-ip-addresses
   → Applies: iptables + AWS NACL + Cloudflare (three layers)

4. Loads skill: verifying-containment-actions
   → Confirms: block active, control path works

5. Fills assets/template.md with evidence record
```

### Example: Email phishing triage

```
User: "User reported this email. Analyze it."

Agent process:
1. Loads skill: parsing-email-messages-for-investigation
   → Parses .eml, extracts headers, hashes attachments

2. Loads skill: validating-email-authentication-results
   → SPF: fail, DKIM: none, DMARC: fail

3. Loads skill: extracting-indicators-from-files
   → Extracts URLs, domains, hashes from body

4. Loads skill: blocking-malicious-email-senders
   → Blocks sender at mail gateway
```

## Running Scripts

Every skill has `scripts/agent.py` with:

```bash
--help          # Show usage
--dry-run       # Print commands without executing
--self-test     # Validate configuration (exit 0/1)
--json          # JSON output
```

### Self-test example

```bash
$ python3 skills/hunting-with-harfanglab/scripts/agent.py --self-test
{
  "skill": "hunting-with-harfanglab",
  "self_test": "pass",
  "missing_config": [],
  "config_keys": ["description", "platforms", "skill"]
}
```

## Smoke test all scripts

```bash
python3 tools/test-scripts.py
```

Output:
```
scripts:      1334
compiled:     1334
--help ok:    1116
--self-test:  228
positional:   84
missing deps: 130
timeouts:     4
failures:     0
```

## Framework Mappings

Each skill carries frontmatter mappings to:

| Framework | Field | Count |
|---|---|---:|
| MITRE ATT&CK | `mitre_attack` | 962 |
| NIST CSF 2.0 | `nist_csf` | 961 |
| MITRE D3FEND | `d3fend_techniques` | 139 |
| NIST AI RMF | `nist_ai_rmf` | 97 |
| MITRE F3 | `mitre_f3` | 94 |
| MITRE ATLAS | `atlas_techniques` | 93 |

## Finding the Right Skill

### By subdomain

```bash
# List skills in a subdomain
ls skills/ | while read d; do
  grep -l "subdomain: cloud-security" skills/$d/SKILL.md 2>/dev/null
done
```

### By keyword

```bash
grep -l "Kerberoasting" skills/*/SKILL.md
grep -l "ransomware" skills/*/SKILL.md
```

### By framework mapping

```bash
grep -l "T1486" skills/*/SKILL.md  # Data Encrypted for Impact
grep -l "T1566" skills/*/SKILL.md  # Phishing
```

## Verification Status

See [VERIFICATION.md](VERIFICATION.md) for API command verification:

- **532 commands** doc-verified against official patterns
- **11/14 free APIs** confirmed working (NVD, EPSS, CISA KEV, crt.sh, urlscan, etc.)
- **16 vendors** require enterprise accounts (CrowdStrike, Defender, Qualys, etc.)

## Repository Structure

```
skills/                          1,056 skill directories
tools/                           Validation and testing scripts
  validate-skill.py              Frontmatter validation
  validate-agentskills.py        agentskills.io conformance
  lint-descriptions.py           Description quality lint
  detect-collisions.py           Near-duplicate detection
  generate-index.py              index.json generator
  test-scripts.py                Script smoke test
  collision-allowlist.json       Reviewed-distinct pairs
VERIFICATION.md                  API command verification report
index.json                       Skill catalog (auto-generated)
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for:
- How to add a new skill
- Frontmatter requirements
- Description quality rules
- CI gates that must pass

## License

Apache 2.0. See [LICENSE](LICENSE).
