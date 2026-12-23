#!/usr/bin/env python3
import datetime, json, sys

pct = int(sys.argv[1])
phase = sys.argv[2]
detail = sys.argv[3] if len(sys.argv) > 3 else ""
out_path = sys.argv[4] if len(sys.argv) > 4 else "/home/lucius-coder/Videos/tppo/progress.json"

with open(out_path, "w", encoding="utf-8") as f:
    json.dump({
        "percent": pct,
        "phase": phase,
        "detail": detail,
        "updated_at": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }, f, indent=2)
