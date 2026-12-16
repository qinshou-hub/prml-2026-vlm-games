#!/bin/bash
set -euo pipefail
ROOT=/root/autodl-tmp/prml-final
cd "$ROOT/course/FinalProject/topic2-vlm-games"
echo "GENERATION_STARTED $(date -Is)"
/root/miniconda3/bin/python -u "$ROOT/code/generate_pilot.py"
/root/miniconda3/bin/python generators/state_guard.py "$ROOT/data/pilot/sokoban/data.json"
for i in $(seq 1 120); do command -v javac >/dev/null && break; sleep 5; done
bash generators/maze/generate.sh "$ROOT/data/pilot/maze" 60 30 10
/root/miniconda3/bin/python generators/state_guard.py "$ROOT/data/pilot/maze/data.json"
echo "GENERATION_COMPLETE $(date -Is)"
