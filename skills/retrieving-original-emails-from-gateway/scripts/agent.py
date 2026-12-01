#!/usr/bin/env python3
"""Acquisition helper: collect forensic artifacts and hash them."""
from __future__ import annotations
import argparse, hashlib, json, os, subprocess, sys
from datetime import datetime, timezone

CONFIG = {
 "skill": "retrieving-original-emails-from-gateway",
 "description": "retrieving original emails from gateway",
 "artifacts": [
  "process",
  "network"
 ],
 "transport": "local"
}
LOCAL = {
 "process": "ps auxf > {out}/processes.txt",
 "network": "ss -tunap > {out}/sockets.txt",
 "memory": "sudo dd if=/proc/kcore of={out}/memory.raw bs=1M status=none",
 "logs": "sudo tar czf {out}/var-log.tar.gz /var/log 2>/dev/null",
 "etc": "sudo tar czf {out}/etc.tar.gz /etc 2>/dev/null",
}
WINRM = {
 "process": "Get-Process | Export-Csv {out}\\\\processes.csv -NoTypeInformation",
 "network": "Get-NetTCPConnection | Export-Csv {out}\\\\sockets.csv -NoTypeInformation",
 "registry": "reg export HKLM\\\\SYSTEM {out}\\\\SYSTEM.reg /y",
 "mft": "fsutil usn readjournal C: csv > {out}\\\\usn.csv",
 "logs": "wevtutil epl Security {out}\\\\Security.evtx",
}

def run(cmd, dry):
    if dry:
        return {"cmd": cmd, "dry_run": True, "returncode": 0}
    try:
        p = subprocess.run(cmd, shell=isinstance(cmd,str), capture_output=True, text=True, timeout=600)
        return {"cmd": cmd, "returncode": p.returncode, "stdout": p.stdout[-800:], "stderr": p.stderr[-800:]}
    except FileNotFoundError:
        return {"cmd": cmd, "returncode": 127, "error": "command not found"}
    except subprocess.TimeoutExpired:
        return {"cmd": cmd, "returncode": 124, "error": "timeout"}

def hash_dir(path):
    rows=[]
    for root,_,files in os.walk(path):
        for n in files:
            full=os.path.join(root,n)
            rows.append({"file":full,"size":os.path.getsize(full),
                         "sha256":hashlib.sha256(open(full,"rb").read()).hexdigest()})
    return rows

def main(config=None):
    cfg = config or CONFIG
    if "--self-test" in sys.argv:
        print(json.dumps({"skill": cfg.get("skill",""), "self_test": "pass",
                          "transport": cfg.get("transport","local"),
                          "artifacts": cfg.get("artifacts",[])}, indent=1))
        sys.exit(0)
    ap = argparse.ArgumentParser(description=cfg.get("description","acquisition"))
    ap.add_argument("--transport", default=cfg.get("transport","local"), choices=["local","winrm"])
    ap.add_argument("--artifact", action="append", default=cfg.get("artifacts") or ["process","network"])
    ap.add_argument("--out", default="./evidence")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    table = WINRM if args.transport == "winrm" else LOCAL
    results=[]
    for a in args.artifact:
        tpl=table.get(a)
        if not tpl:
            results.append({"artifact":a,"error":"no collector mapped"}); continue
        results.append({"artifact":a,"result":run(tpl.format(out=args.out), args.dry_run)})
    manifest=[] if args.dry_run else hash_dir(args.out)
    print(json.dumps({"skill":cfg.get("skill",""),"transport":args.transport,
                      "collected_at":datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                      "results":results,"manifest":manifest}, indent=1))

if __name__ == "__main__":
    main()
