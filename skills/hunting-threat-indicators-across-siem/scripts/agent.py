#!/usr/bin/env python3
"""Hunting helper: build queries, optionally run them, triage hits."""
from __future__ import annotations
import argparse, json, os, subprocess, sys, urllib.error, urllib.request

CONFIG = {
 "skill": "hunting-threat-indicators-across-siem",
 "description": "hunting threat indicators across siem",
 "platforms": [
  "splunk",
  "sentinel",
  "qradar"
 ]
}
QUERIES = {
 "splunk": 'index=* ("{value}") | stats count by host, user, src_ip, dest_ip | sort -count',
 "sentinel": '{field} has "{value}"',
 "qradar": "SELECT sourceip, destinationip, username FROM events WHERE destinationip = '{value}'",
 "elastic": '{"query":{"match_phrase":{"url.full":"{value}"}}}',
 "cloudtrail": 'fields @timestamp, eventName, userIdentity.arn | filter eventName like /{value}/',
 "edr": 'event_simpleName IN (NetworkConnectIP4, DnsRequest) AND ("{value}")',
}

def build(platform, value, field="dest_ip"):
    tpl = QUERIES.get(platform, QUERIES["splunk"])
    return tpl.format(value=value, field=field)

def run(platform, query, dry, timeframe="24h"):
    if dry:
        return {"query": query, "dry_run": True}
    base = os.environ.get("SPLUNK_URL", "")
    token = os.environ.get("SPLUNK_TOKEN", "")
    if platform == "splunk" and base and token:
        url = base.rstrip("/") + "/services/search/jobs/export"
        data = f"search={query}&output_mode=json&earliest=-{timeframe}".encode()
        req = urllib.request.Request(url, data=data, method="POST")
        req.add_header("Authorization", f"Bearer {token}")
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return {"query": query, "status": r.status, "body": r.read().decode()[:2000]}
        except urllib.error.HTTPError as e:
            return {"query": query, "status": e.code, "error": e.read().decode()[:300]}
        except Exception as e:
            return {"query": query, "error": str(e)[:200]}
    return {"query": query, "error": "no credentials for this platform; use --dry-run"}

def main(config=None):
    cfg = config or CONFIG
    if "--self-test" in sys.argv:
        q = build("splunk", "203.0.113.10")
        ok = "203.0.113.10" in q
        print(json.dumps({"skill": cfg.get("skill",""), "self_test": "pass" if ok else "fail",
                          "sample_query": q}, indent=1))
        sys.exit(0 if ok else 1)
    ap = argparse.ArgumentParser(description=cfg.get("description","hunt"))
    ap.add_argument("--platform", default=(cfg.get("platforms") or ["splunk"])[0],
                    choices=cfg.get("platforms") or ["splunk"])
    ap.add_argument("--value", action="append", required=True)
    ap.add_argument("--field", default="dest_ip")
    ap.add_argument("--timeframe", default="24h")
    ap.add_argument("--run", action="store_true")
    args = ap.parse_args()
    results = []
    for v in args.value:
        q = build(args.platform, v, args.field)
        results.append({"value": v, "result": run(args.platform, q, not args.run, args.timeframe)})
    print(json.dumps({"skill": cfg.get("skill",""), "platform": args.platform,
                      "values": args.value, "results": results}, indent=1))

if __name__ == "__main__":
    main()
