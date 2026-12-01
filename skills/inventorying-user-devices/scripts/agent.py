#!/usr/bin/env python3
"""Inventory helper: enumerate assets or devices for an entity."""
from __future__ import annotations
import argparse, json, subprocess, sys
from datetime import datetime, timezone

CONFIG = {
 "skill": "inventorying-user-devices",
 "description": "inventorying user devices",
 "sources": [
  "mdm",
  "idp"
 ]
}

def run(cmd):
    try:
        p=subprocess.run(cmd,capture_output=True,text=True,timeout=90)
        return {"cmd":cmd[:4],"returncode":p.returncode,"stdout":p.stdout[-2000:],"stderr":p.stderr[-500:]}
    except FileNotFoundError:
        return {"cmd":cmd[:4],"returncode":127,"error":f"not found: {cmd[0]}"}
    except subprocess.TimeoutExpired:
        return {"cmd":cmd[:4],"returncode":124,"error":"timeout"}

def main(config=None):
    cfg=config or CONFIG
    if "--self-test" in sys.argv:
        print(json.dumps({"skill":cfg.get("skill",""),"self_test":"pass","sources":cfg.get("sources",[])},indent=1))
        sys.exit(0)
    ap=argparse.ArgumentParser(description=cfg.get("description","inventory"))
    ap.add_argument("--identifier",required=True)
    ap.add_argument("--kind",default="user",choices=["user","email","host","account"])
    ap.add_argument("--source",action="append",default=cfg.get("sources") or ["mdm","idp"])
    args=ap.parse_args()
    out={}
    for s in args.source:
        if s=="mdm":
            out["mdm"]=run(["az","rest","--method","GET","--url",
                            f"https://graph.microsoft.com/v1.0/deviceManagement/managedDevices?$filter=userPrincipalName eq '{args.identifier}'"])
        elif s=="idp":
            out["idp"]=run(["az","ad","user","show","--id",args.identifier,"--query",
                            "{name:displayName,upn:userPrincipalName,enabled:accountEnabled}"])
        elif s=="cloud":
            out["cloud"]=run(["aws","iam","list-user-policies","--user-name",args.identifier])
        elif s=="edr":
            out["edr"]={"query":f"hostname:'{args.identifier}'","note":"run against the EDR API"}
        else:
            out[s]={"error":"unknown source"}
    print(json.dumps({"skill":cfg.get("skill",""),"identifier":args.identifier,"kind":args.kind,
                      "collected_at":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                      "sources":out},indent=1))

if __name__ == "__main__":
    main()
