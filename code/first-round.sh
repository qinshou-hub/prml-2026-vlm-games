#!/bin/bash
set -euo pipefail
ROOT=/root/autodl-tmp/prml-final
export PATH="$ROOT/env/bin:$PATH"
export HF_HOME="$ROOT/.cache/huggingface"
export HF_HUB_OFFLINE=1
export PYTHONUNBUFFERED=1
trap 'echo "FIRST_ROUND_FAILED line=$LINENO $(date -Is)"' ERR
for i in $(seq 1 80); do
 if [ -f "$ROOT/outputs/official-eval/merged-pilot-smoke-v3/completion.json" ]; then break; fi
 if ! kill -0 18709 2>/dev/null; then echo FIRST_ROUND_BLOCKED_BY_EVALUATION; exit 1; fi
 sleep 15
done
[ -f "$ROOT/outputs/official-eval/merged-pilot-smoke-v3/completion.json" ]
echo "EVALUATION_GATE_PASSED $(date -Is)"
python "$ROOT/code/filter_first_round.py"
for mode in answer analysis; do
 echo "TRAINING_VARIANT=$mode $(date -Is)"
 timeout 1800 python -u "$ROOT/code/first_round_train.py" --mode "$mode" > "$ROOT/logs/first-round-$mode.log" 2>&1
done
echo "FIRST_ROUND_COMPLETE $(date -Is)"
