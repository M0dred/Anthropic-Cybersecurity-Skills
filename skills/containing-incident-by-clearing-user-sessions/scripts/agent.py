#!/usr/bin/env python3
"""Containment helper: build, dry-run, and apply block/isolate/disable actions."""
from __future__ import annotations
import argparse, json, os, subprocess, sys

CONFIG = {
 "skill": "containing-incident-by-clearing-user-sessions",
 "description": "containing incident by clearing user sessions",
 "targets": [
  "iptables",
  "cloudflare"
 ],
 "action": "block"
}

def build(action, target, value, opts):
    v = value
    if target == "iptables":
        chain = "INPUT" if action in ("block", "isolate") else "OUTPUT"
        flag = "-s" if chain == "INPUT" else "-d"
        return [["iptables", "-I", chain, "1", flag, v, "-j", "DROP"]]
    if target == "nftables":
        return [["nft", "add", "rule", "inet", "filter", "input", "ip", "saddr", v, "drop"]]
    if target == "aws-sg":
        return [["aws", "ec2", "revoke-security-group-ingress", "--group-id",
                 opts.get("group_id") or "sg-0123456789abcdef0", "--ip-permissions",
                 f"IpProtocol=-1,IpRanges=[{{CidrIp={v}/32}}]"]]
    if target == "aws-nacl":
        return [["aws", "ec2", "create-network-acl-entry", "--network-acl-id",
                 opts.get("acl_id") or "acl-0123456789abcdef0", "--rule-number",
                 str(opts.get("rule_number", 90)), "--protocol", "-1",
                 "--cidr-block", f"{v}/32", "--rule-action", "deny", "--egress"]]
    if target == "azure-nsg":
        return [["az", "network", "nsg", "rule", "create", "-g", opts.get("resource_group") or "rg-prod",
                 "-n", "deny-" + v.replace(".", "-"), "--nsg-name", opts.get("nsg_name") or "nsg-web",
                 "--priority", "100", "--direction", "Inbound", "--access", "Deny",
                 "--protocol", "*", "--source-address-prefixes", f"{v}/32",
                 "--source-port-ranges", "*", "--destination-address-prefixes", "*",
                 "--destination-port-ranges", "*"]]
    if target == "gcp-fw":
        return [["gcloud", "compute", "firewall-rules", "create", "deny-" + v.replace(".", "-"),
                 "--action", "DENY", "--direction", "INGRESS", "--rules", "all",
                 "--source-ranges", f"{v}/32", "--priority", "100"]]
    if target == "cloudflare":
        return [["sh", "-c",
                 f"curl -sS -X POST https://api.cloudflare.com/client/v4/accounts/$CF_ACCOUNT/firewall/access_rules/rules "
                 f"-H 'Authorization: Bearer $CF_TOKEN' -H 'Content-Type: application/json' "
                 f"--data '{{\"mode\":\"block\",\"configuration\":{{\"target\":\"ip\",\"value\":\"{v}\"}}}}'"]]
    if target == "crowdstrike":
        verb = "contain" if action in ("isolate", "block") else "lift_containment"
        return [["sh", "-c",
                 f"curl -sS -X POST 'https://api.crowdstrike.com/devices/entities/devices-actions/v2?action_name={verb}' "
                 f"-H 'Authorization: Bearer $CS_TOKEN' -H 'Content-Type: application/json' -d '{{\"ids\":[\"{v}\"]}}'"]]
    if target == "defender":
        verb = "isolate" if action in ("isolate", "block") else "unisolate"
        return [["sh", "-c",
                 f"curl -sS -X POST 'https://api.securitycenter.microsoft.com/api/machines/{v}/{verb}' "
                 f"-H 'Authorization: Bearer $MDE_TOKEN' -H 'Content-Type: application/json' "
                 f"-d '{{\"Comment\":\"containment\",\"IsolationType\":\"Full\"}}'"]]
    if target == "okta":
        return [["sh", "-c",
                 f"curl -sS -X POST 'https://$OKTA_ORG.okta.com/api/v1/users/{v}/lifecycle/suspend' "
                 f"-H 'Authorization: SSWS $OKTA_TOKEN'"]]
    if target == "entra":
        return [["az", "ad", "user", "update", "--id", v, "--account-enabled", "false"]]
    if target == "ad":
        return [["powershell", "-NoProfile", "-Command", f"Disable-ADAccount -Identity '{v}'"]]
    if target == "kubernetes":
        return [["kubectl", "delete", "pod", v, "-n", opts.get("namespace") or "default", "--grace-period=0"]]
    return None

def run(argv, dry):
    if dry:
        return {"argv": argv, "dry_run": True, "returncode": 0}
    try:
        p = subprocess.run(argv, capture_output=True, text=True, timeout=120)
        return {"argv": argv, "returncode": p.returncode,
                "stdout": p.stdout[-1000:], "stderr": p.stderr[-1000:]}
    except FileNotFoundError:
        return {"argv": argv, "returncode": 127, "error": f"not found: {argv[0]}"}
    except subprocess.TimeoutExpired:
        return {"argv": argv, "returncode": 124, "error": "timeout"}

def main(config=None):
    cfg = config or CONFIG
    if "--self-test" in sys.argv:
        missing = [k for k in ("skill",) if not cfg.get(k)]
        print(json.dumps({"skill": cfg.get("skill", ""), "self_test": "fail" if missing else "pass",
                          "missing_config": missing, "targets": cfg.get("targets", [])}, indent=1))
        sys.exit(1 if missing else 0)
    ap = argparse.ArgumentParser(description=cfg.get("description", "containment"))
    ap.add_argument("--action", default=cfg.get("action", "block"),
                    choices=["block", "isolate", "unisolate", "disable", "terminate", "delete", "quarantine"])
    ap.add_argument("--target", default=(cfg.get("targets") or ["iptables"])[0],
                    choices=cfg.get("targets") or ["iptables"])
    ap.add_argument("--value", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--group-id"); ap.add_argument("--acl-id")
    ap.add_argument("--resource-group"); ap.add_argument("--nsg-name")
    ap.add_argument("--namespace")
    args = ap.parse_args()
    cmds = build(args.action, args.target, args.value, vars(args))
    if not cmds:
        print(json.dumps({"error": "unsupported target", "target": args.target}, indent=1)); sys.exit(2)
    results = [run(c, args.dry_run) for c in cmds]
    out = {"skill": cfg.get("skill", ""), "action": args.action, "target": args.target,
           "value": args.value, "dry_run": args.dry_run, "results": results,
           "ok": all(r.get("returncode", 0) == 0 for r in results)}
    print(json.dumps(out, indent=1))
    sys.exit(0 if out["ok"] else 1)

if __name__ == "__main__":
    main()
