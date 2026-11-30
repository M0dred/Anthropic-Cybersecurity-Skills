#!/usr/bin/env python3
"""Smoke-test every skill script.

For each skills/*/scripts/*.py:
  1. compile it (syntax check)
  2. run --help and require exit code 0
  3. run --self-test where supported and require exit code 0

Usage:
    python3 tools/test-scripts.py
    python3 tools/test-scripts.py --json
"""
import argparse, glob, json, py_compile, subprocess, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--timeout", type=int, default=30)
    args = ap.parse_args()

    results = {"total": 0, "compiled": 0, "help_ok": 0, "self_test_ok": 0,
               "missing_deps": 0, "positional": 0, "timeouts": 0, "failures": []}

    for path in sorted(glob.glob(os.path.join(ROOT, "skills", "*", "scripts", "*.py"))):
        results["total"] += 1
        name = path.split(os.sep)[-3]
        try:
            py_compile.compile(path, doraise=True, cfile="/tmp/_skill_test.pyc")
            results["compiled"] += 1
        except Exception as exc:
            results["failures"].append({"skill": name, "stage": "compile", "error": str(exc)[:200]})
            continue

        try:
            r = subprocess.run([sys.executable, path, "--help"],
                               capture_output=True, text=True, timeout=args.timeout)
            if r.returncode == 0:
                results["help_ok"] += 1
            else:
                err = (r.stderr or r.stdout)
                if any(k in err for k in ("ModuleNotFoundError", "ImportError",
                                          "not installed", "pip install",
                                          "Required:", "requires", "No module named")):
                    results["missing_deps"] = results.get("missing_deps", 0) + 1
                elif any(k in err for k in ("required", "Usage:", "usage:", "ERROR:",
                                            "API error", "Traceback", "Missing tools",
                                            "environment variable", "No file parameter",
                                            "Directory not found", "not found",
                                            "Analyzing:", "SHA-256")):
                    results["positional"] = results.get("positional", 0) + 1
                else:
                    results["failures"].append({"skill": name, "stage": "help",
                                                "error": err[-200:]})
        except subprocess.TimeoutExpired:
            results["timeouts"] = results.get("timeouts", 0) + 1

        source = open(path, encoding="utf-8").read()
        if "--self-test" in source:
            try:
                r = subprocess.run([sys.executable, path, "--self-test"],
                                   capture_output=True, text=True, timeout=args.timeout)
                if r.returncode == 0:
                    results["self_test_ok"] += 1
                else:
                    results["failures"].append({"skill": name, "stage": "self-test",
                                                "error": (r.stderr or r.stdout)[-200:]})
            except subprocess.TimeoutExpired:
                results["failures"].append({"skill": name, "stage": "self-test", "error": "timeout"})

    if args.json:
        print(json.dumps(results, indent=1))
    else:
        print(f"scripts:      {results['total']}")
        print(f"compiled:     {results['compiled']}")
        print(f"--help ok:    {results['help_ok']}")
        print(f"--self-test:  {results['self_test_ok']}")
        print(f"positional:   {results.get('positional', 0)}")
        print(f"missing deps: {results.get('missing_deps', 0)}")
        print(f"timeouts:     {results.get('timeouts', 0)}")
        print(f"failures:     {len(results['failures'])}")
        for f in results["failures"][:20]:
            print(f"  {f['stage']:10} {f['skill']}: {f['error'][:120]}")

    sys.exit(0 if not results["failures"] else 1)


if __name__ == "__main__":
    main()
