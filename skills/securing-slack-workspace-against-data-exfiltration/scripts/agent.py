#!/usr/bin/env python3
"""Response helper: track phase progress, validate exit criteria, write a report."""
from __future__ import annotations
import argparse, json, os, sys
from datetime import datetime, timezone

CONFIG = {
 "skill": "securing-slack-workspace-against-data-exfiltration",
 "description": "securing slack workspace against data exfiltration",
 "phase": "contain"
}
PHASES = {
 "contain": ["Confirm the scope","Capture volatile evidence","Isolate or block",
             "Preserve the responder channel","Verify containment"],
 "eradicate": ["Identify the persistence","Remove the payload","Reset credentials",
               "Patch the exploited path","Rescan and confirm clean"],
 "recover": ["Restore from a known-good source","Validate integrity",
             "Reconnect in stages","Monitor for recurrence","Close with lessons learned"],
}
EXIT = {
 "contain": "the threat is no longer spreading and evidence is preserved",
 "eradicate": "the implant and persistence are removed and a rescan is clean",
 "recover": "service is restored, validated, and monitored for recurrence",
}

def state_path(incident, phase, base):
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, f"{incident}-{phase}.json")

def load_state(path):
    if os.path.exists(path):
        try:
            return json.load(open(path, encoding="utf-8"))
        except Exception:
            return {}
    return {}

def save_state(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)

def main(config=None):
    cfg = config or CONFIG
    if "--self-test" in sys.argv:
        ok = all(PHASES.values()) and all(EXIT.values())
        print(json.dumps({"skill": cfg.get("skill", ""), "self_test": "pass" if ok else "fail",
                          "phases": list(PHASES)}, indent=1))
        sys.exit(0 if ok else 1)

    ap = argparse.ArgumentParser(description=cfg.get("description", "response phase tracker"))
    ap.add_argument("--phase", default=cfg.get("phase", "contain"), choices=list(PHASES))
    ap.add_argument("--incident", required=True)
    ap.add_argument("--done", action="append", default=[], help="mark a step complete")
    ap.add_argument("--state-dir", default="./state")
    ap.add_argument("--report", help="write a JSON report to this path")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    path = state_path(args.incident, args.phase, args.state_dir)
    state = load_state(path)
    completed = set(state.get("completed", [])) | set(args.done)
    steps = PHASES[args.phase]
    unknown = sorted(completed - set(steps))
    state.update({
        "skill": cfg.get("skill", ""),
        "incident": args.incident,
        "phase": args.phase,
        "completed": sorted(completed),
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    })
    save_state(path, state)

    remaining = [s for s in steps if s not in completed]
    report = {
        "skill": cfg.get("skill", ""),
        "incident": args.incident,
        "phase": args.phase,
        "steps": [{"step": s, "done": s in completed} for s in steps],
        "remaining": remaining,
        "unknown_steps": unknown,
        "complete": not remaining,
        "exit_criteria": EXIT[args.phase],
        "state_file": path,
    }
    if args.report:
        save_state(args.report, report)
        report["report_written"] = args.report
    print(json.dumps(report, indent=1))
    sys.exit(0 if not unknown else 2)

if __name__ == "__main__":
    main()
