#!/usr/bin/env python3
"""Helper for managing-detection-false-positives."""
import argparse, json, sys

def main():
    ap = argparse.ArgumentParser(description="Managing Detection False Positives")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    print(json.dumps({"skill": "managing-detection-false-positives", "dry_run": args.dry_run}, indent=1))

if __name__ == "__main__":
    main()
