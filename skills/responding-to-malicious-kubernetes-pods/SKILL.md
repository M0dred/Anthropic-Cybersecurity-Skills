---
name: responding-to-malicious-kubernetes-pods
description: >-
  Ensures a swift and effective response to malicious activities within Kubernetes environments, leveraging cloud-native tools to maintain cluster security and integrity. The is designed to handle agent-generated alerts due to malicious activities within. Use when an incident reaches the malicious Kubernetes pods phase, or when a response plan needs a malicious Kubernetes pods step. Keywords: responding, malicious, kubernetes, pods, incident-response, playbook, container security. Do not use for responding to cloud data exfiltration - use `responding-to-cloud-data-exfiltration`.
domain: cybersecurity
subdomain: container-security
tags:
- container-security
- kubernetes
- cloud-security
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- PR.PS-01
- DE.CM-01
- RS.MI-01
mitre_attack:
- T1610
- T1611
- T1525
---

# Responding To Malicious Kubernetes Pods

## When to Use

- An incident has reached the malicious Kubernetes pods phase.
- A playbook step needs a documented, repeatable execution.
- A review needs to see what was done and why.

**Do not use** for responding to cloud data exfiltration - use `responding-to-cloud-data-exfiltration`.

## Prerequisites

- The incident record, the current phase, and the owner.
- The evidence collected so far.
- Authority for the actions in this phase.

## Workflow

The steps below are specific to Kubernetes.

### Step 1: Identify malicious pod
Find suspicious pods.

```bash
kubectl get pods -A -o wide | grep -iE "suspicious|malicious|crypto"
```

### Step 2: Get pod details
Inspect the pod.

```bash
kubectl describe pod $POD_NAME -n $NAMESPACE
```

### Step 3: Capture evidence
Get logs and exec output.

```bash
kubectl logs $POD_NAME -n $NAMESPACE --previous > pod-logs.txt
kubectl exec $POD_NAME -n $NAMESPACE -- ps aux > pod-processes.txt
```

### Step 4: Isolate and delete
Cordon node and delete pod.

```bash
kubectl cordon $NODE_NAME
kubectl delete pod $POD_NAME -n $NAMESPACE --grace-period=0
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Kubernetes
kubectl get pods -A -o wide
kubectl describe pod suspicious-pod -n default
kubectl delete pod suspicious-pod -n default --grace-period=0
kubectl cordon node-01
```

## Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Deleting without capturing evidence.
- Not checking for other malicious pods.
- Ignoring node-level compromise.
- Not scanning the container image.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/integration-catalog-container-security.md` - integration and automation catalog for this domain
