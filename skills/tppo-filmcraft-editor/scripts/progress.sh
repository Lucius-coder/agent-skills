#!/usr/bin/env bash
# Live 1-second progress monitor for tppo-filmcraft-editor runs
# Usage:
#   ./progress.sh [progress.json]
#   ./progress.sh --watch [progress.json]

WATCH=0
FILE="/home/lucius-coder/Videos/tppo/progress.json"

for arg in "$@"; do
  if [ "$arg" = "--watch" ] || [ "$arg" = "-w" ]; then
    WATCH=1
  else
    FILE="$arg"
  fi
done

render() {
  if [ ! -f "$FILE" ]; then
    echo "[  0%] Waiting for $FILE..."
    return
  fi
  python3 - "$FILE" <<'PY'
import json, sys, datetime
with open(sys.argv[1]) as f:
    d = json.load(f)
pct = int(d.get("percent", 0))
filled = int(pct * 30 / 100)
bar = "█" * filled + "░" * (30 - filled)
now = datetime.datetime.now().strftime("%H:%M:%S")
print(f"[{bar}] {pct:3d}% | {d.get('phase', '')}")
print(f"  Detail : {d.get('detail', '')}")
print(f"  Updated: {d.get('updated_at', '')} (local {now})")
PY
}

if [ "$WATCH" = "1" ]; then
  while true; do
    clear
    render
    sleep 1
  done
else
  render
fi
