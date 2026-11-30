# Standards and References - Triaging Third Party Findings With Panorays

## NIST CSF 2.0

| Category | Name | Relevance |
|---|---|---|
| ID.RA-01 | See NIST CSF 2.0 | Control objective for this procedure |
| PR.IP-12 | See NIST CSF 2.0 | Control objective for this procedure |
| RS.MI-02 | See NIST CSF 2.0 | Control objective for this procedure |

## MITRE ATT&CK

| Technique | Name | Relevance |
|---|---|---|
| T1190 | Exploit Public-Facing Application | Behavior covered by this skill |
| T1203 | Exploitation for Client Execution | Behavior covered by this skill |
| T1068 | Exploitation for Privilege Escalation | Behavior covered by this skill |

## NIST SP 800-53 Rev. 5

| Control | Title |
|---|---|
| IR-4 | Incident Handling |
| IR-5 | Incident Monitoring |
| AU-6 | Audit Record Review |
| SI-4 | System Monitoring |
| RA-5 | Vulnerability Monitoring and Scanning |

## Evidence handling

- Hash every artifact before and after transfer.
- Record the tool, version, operator, and timestamp.
- Keep the original read-only and work on a copy.
- Attach the evidence manifest to the incident.
