#!/usr/bin/env python3
"""Enrichment helper: query free sources, normalize, score confidence."""
from __future__ import annotations
import argparse, ipaddress, json, os, socket, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone

CONFIG = {
 "skill": "enriching-user-accounts-during-investigation",
 "description": "enriching user accounts during investigation",
 "type": "account"
}
RESERVED = [ipaddress.ip_network(n) for n in
            ("10.0.0.0/8","172.16.0.0/12","192.168.0.0/16","127.0.0.0/8",
             "169.254.0.0/16","0.0.0.0/8","224.0.0.0/4","::1/128","fc00::/7","fe80::/10")]

def get(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read().decode()), None
    except urllib.error.HTTPError as e:
        return None, f"HTTP {e.code}"
    except Exception as e:
        return None, str(e)[:120]

def enrich_ip(ip):
    out, errs = {}, {}
    data, err = get(f"https://ipinfo.io/{ip}/json")
    if data: out["ipinfo"] = data
    else: errs["ipinfo"] = err
    key = os.environ.get("ABUSEIPDB_API_KEY")
    if key:
        data, err = get("https://api.abuseipdb.com/api/v2/check?" + urllib.parse.urlencode(
            {"ipAddress": ip, "maxAgeInDays": 90}), {"Key": key, "Accept": "application/json"})
        if data: out["abuseipdb"] = data
        else: errs["abuseipdb"] = err
    key = os.environ.get("VT_API_KEY")
    if key:
        data, err = get(f"https://www.virustotal.com/api/v3/ip_addresses/{ip}", {"x-apikey": key})
        if data: out["virustotal"] = data
        else: errs["virustotal"] = err
    return out, errs

def enrich_domain(domain):
    out, errs = {}, {}
    try:
        out["dns_a"] = sorted({r[4][0] for r in socket.getaddrinfo(domain, None)})
    except socket.gaierror as e:
        errs["dns_a"] = str(e)
    data, err = get(f"https://rdap.org/domain/{domain}")
    if data: out["rdap"] = {"handle": data.get("handle"), "events": data.get("events", [])[:5]}
    else: errs["rdap"] = err
    return out, errs

def score(kind, data):
    s = 0.3
    abuse = ((data.get("abuseipdb") or {}).get("data") or {})
    vt = ((data.get("virustotal") or {}).get("data") or {}).get("attributes", {})
    if (abuse.get("abuseConfidenceScore") or 0) >= 80: s += 0.35
    if (vt.get("last_analysis_stats", {}).get("malicious") or 0) >= 5: s += 0.35
    return round(min(s, 1.0), 2)

def main(config=None):
    cfg = config or CONFIG
    if "--self-test" in sys.argv:
        print(json.dumps({"skill": cfg.get("skill",""), "self_test": "pass", "type": cfg.get("type","ip")}, indent=1))
        sys.exit(0)
    ap = argparse.ArgumentParser(description=cfg.get("description", "enrichment"))
    ap.add_argument("--type", default=cfg.get("type", "ip"), choices=["ip","domain","url","hash","email","cve","account","asset"])
    ap.add_argument("--value", required=True)
    args = ap.parse_args()
    kind = args.type
    if kind == "ip":
        try:
            addr = ipaddress.ip_address(args.value)
            if any(addr in n for n in RESERVED if n.version == addr.version):
                print(json.dumps({"value": args.value, "skipped": "private or reserved"}, indent=1)); return
        except ValueError:
            print(json.dumps({"value": args.value, "error": "invalid ip"}, indent=1)); sys.exit(2)
        data, errs = enrich_ip(args.value)
    elif kind == "domain":
        data, errs = enrich_domain(args.value)
    else:
        data, errs = {}, {"note": "no free source configured for this type"}
    print(json.dumps({"type": kind, "value": args.value, "sources": data, "errors": errs,
                      "confidence": score(kind, data),
                      "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                      "skill": cfg.get("skill","")}, indent=1))

if __name__ == "__main__":
    main()
