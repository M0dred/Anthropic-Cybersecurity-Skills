#!/usr/bin/env python3
"""Analysis helper: parse an artifact, extract indicators, emit evidence."""
from __future__ import annotations
import argparse, email, email.policy, hashlib, json, os, re, subprocess, sys, zipfile

CONFIG = {
 "skill": "verifying-containment-actions-with-crowdstrike",
 "description": "verifying containment actions with crowdstrike",
 "mode": "auto"
}
URL_RE = re.compile(r"https?://[^\s\"'<>\)\]]+", re.I)
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
IP_RE = re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b")
HASH_RE = re.compile(r"\b[a-fA-F0-9]{32}\b|\b[a-fA-F0-9]{40}\b|\b[a-fA-F0-9]{64}\b")
CVE_RE = re.compile(r"\bCVE-\d{4}-\d{4,7}\b", re.I)
DOMAIN_RE = re.compile(r"\b(?:[a-zA-Z0-9](?:[a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}\b")
B64 = re.compile(r"[A-Za-z0-9+/]{40,}={0,2}")

def read(path, mode):
    if mode == "auto":
        ext = os.path.splitext(path)[1].lower()
        mode = {".html":"html",".htm":"html",".docx":"docx",".xlsx":"xlsx",".pdf":"pdf",
                ".eml":"email",".msg":"email"}.get(ext,"binary" if ext in (".exe",".dll",".bin",".so",".elf") else "text")
    if mode == "html":
        raw = open(path,"rb").read().decode("utf-8","replace")
        raw = re.sub(r"<script[^>]*>.*?</script>"," ",raw,flags=re.S|re.I)
        raw = re.sub(r"<style[^>]*>.*?</style>"," ",raw,flags=re.S|re.I)
        return re.sub(r"<[^>]+>"," ",raw)
    if mode in ("docx","xlsx"):
        out=[]
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                if n.endswith(".xml"):
                    out.append(re.sub(r"<[^>]+>"," ",z.read(n).decode("utf-8","replace")))
        return "\n".join(out)
    if mode == "pdf":
        try:
            return subprocess.run(["pdftotext","-layout",path,"-"],capture_output=True,text=True,timeout=60).stdout
        except (FileNotFoundError, subprocess.TimeoutExpired):
            raw=open(path,"rb").read()
            return " ".join(x.decode("latin-1","ignore") for x in re.findall(rb"[\x20-\x7e]{6,}",raw))
    if mode == "email":
        with open(path,"rb") as fh:
            msg=email.message_from_bytes(fh.read(),policy=email.policy.default)
        return "\n".join((p.get_payload(decode=True) or b"").decode(p.get_content_charset() or "utf-8","replace")
                         for p in msg.walk() if p.get_content_type() in ("text/plain","text/html"))
    if mode == "binary":
        raw=open(path,"rb").read()
        return "\n".join(x.decode("ascii","ignore") for x in re.findall(rb"[\x20-\x7e]{6,}",raw))
    return open(path,"rb").read().decode("utf-8","replace")

def extract(text):
    clean=B64.sub(" ",text)
    return {"urls":sorted({u.rstrip(".,;") for u in URL_RE.findall(clean)}),
            "emails":sorted(set(EMAIL_RE.findall(clean))),
            "ips":sorted(set(IP_RE.findall(clean))),
            "domains":sorted({d for d in DOMAIN_RE.findall(clean) if not IP_RE.match(d)}),
            "hashes":sorted(set(HASH_RE.findall(clean))),
            "cves":sorted(set(CVE_RE.findall(clean)))}

def main(config=None):
    cfg=config or CONFIG
    if "--self-test" in sys.argv:
        sample="test https://evil.example/a 203.0.113.10 CVE-2024-3400"
        r=extract(sample)
        ok = r["urls"] and r["ips"] and r["cves"]
        print(json.dumps({"skill":cfg.get("skill",""),"self_test":"pass" if ok else "fail","sample":r},indent=1))
        sys.exit(0 if ok else 1)
    ap=argparse.ArgumentParser(description=cfg.get("description","analysis"))
    ap.add_argument("--input",required=True)
    ap.add_argument("--mode",default=cfg.get("mode","auto"),choices=["auto","text","html","docx","xlsx","pdf","email","binary"])
    ap.add_argument("--out")
    args=ap.parse_args()
    digest=hashlib.sha256(open(args.input,"rb").read()).hexdigest()
    text=read(args.input,args.mode)
    rec={"skill":cfg.get("skill",""),"file":os.path.basename(args.input),"sha256":digest,
         "mode":args.mode,"size":os.path.getsize(args.input),"indicators":extract(text),
         "text_sample":text[:3000]}
    out=json.dumps(rec,indent=1)
    if args.out: open(args.out,"w").write(out); print(json.dumps({"written":args.out},indent=1))
    else: print(out)

if __name__ == "__main__":
    main()
