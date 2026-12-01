#!/usr/bin/env python3
"""Investigation helper: collect entity context and build a timeline."""
from __future__ import annotations
import argparse, json, os, subprocess, sys
from datetime import datetime, timezone

CONFIG = {
 "skill": "investigating-identity-exposures-with-recorded-future",
 "description": "investigating identity exposures with recorded future",
 "kind": "user"
}

def run(argv):
    try:
        p = subprocess.run(argv, capture_output=True, text=True, timeout=60)
        return {"argv": argv[:3], "returncode": p.returncode, "stdout": p.stdout[-2000:], "stderr": p.stderr[-500:]}
    except FileNotFoundError:
        return {"argv": argv[:3], "returncode": 127, "error": f"not found: {argv[0]}"}
    except subprocess.TimeoutExpired:
        return {"argv": argv[:3], "returncode": 124, "error": "timeout"}

def timeline(events):
    rows = [{"timestamp": e.get("timestamp",""), "source": e.get("source",""),
             "event": e.get("event",""), "entity": e.get("entity",""), "detail": e.get("detail","")}
            for e in events]
    rows.sort(key=lambda r: r["timestamp"])
    return rows

def main(config=None):
    cfg = config or CONFIG
    if "--self-test" in sys.argv:
        tl = timeline([{"timestamp":"2026-08-31T10:02:00Z","event":"b"},{"timestamp":"2026-08-31T10:01:00Z","event":"a"}])
        ok = tl[0]["event"] == "a"
        print(json.dumps({"skill": cfg.get("skill",""), "self_test": "pass" if ok else "fail"}, indent=1))
        sys.exit(0 if ok else 1)
    ap = argparse.ArgumentParser(description=cfg.get("description","investigation"))
    ap.add_argument("--entity", required=True)
    ap.add_argument("--kind", default=cfg.get("kind","user"), choices=["user","host","ip","account"])
    ap.add_argument("--events", help="JSON file with timestamped events")
    ap.add_argument("--collect", action="store_true", help="run directory/EDR lookups")
    args = ap.parse_args()
    rec = {"skill": cfg.get("skill",""), "entity": args.entity, "kind": args.kind,
           "collected_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "sources": {}}
    if args.collect and args.kind == "user":
        rec["sources"]["entra"] = run(["az","ad","user","show","--id",args.entity,
                                        "--query","{name:displayName,enabled:accountEnabled}"])
        rec["sources"]["ad"] = run(["powershell","-NoProfile","-Command",
                                    f"Get-ADUser -Identity '{args.entity}' -Properties Enabled | Select Name,Enabled"])
    if args.events and os.path.exists(args.events):
        rec["timeline"] = timeline(json.load(open(args.events)))
    print(json.dumps(rec, indent=1))

if __name__ == "__main__":
    main()
