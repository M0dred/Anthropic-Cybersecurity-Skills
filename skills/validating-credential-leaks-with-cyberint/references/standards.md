# Standards and References - Validating Credential Leaks With Cyberint

## NIST CSF 2.0

| Category | Name | Relevance |
|---|---|---|
| ID.RA-01 | See NIST CSF 2.0 | Control objective for this procedure |
| DE.AE-02 | See NIST CSF 2.0 | Control objective for this procedure |
| RS.AN-03 | See NIST CSF 2.0 | Control objective for this procedure |

## MITRE ATT&CK

| Technique | Name | Relevance |
|---|---|---|
| T1588.001 | Obtain Capabilities | Behavior covered by this skill |
| T1071 | Application Layer Protocol | Behavior covered by this skill |
| T1595 | Active Scanning | Behavior covered by this skill |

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
