#!/bin/bash
set -euo pipefail
ROOT=/root/autodl-tmp/prml-final
export PATH="$ROOT/env/bin:$PATH"
export HF_HOME="$ROOT/.cache/huggingface"
export HF_HUB_OFFLINE=1
export PYTHONUNBUFFERED=1
trap 'echo "VALIDATION112_FAILED line=$LINENO $(date -Is)"' ERR
cd "$ROOT/course/FinalProject/topic2-vlm-games"
python "$ROOT/code/prepare_validation_eval.py"
for variant in base answer analysis; do
 if [ "$variant" = base ]; then model="$ROOT/models/Qwen2.5-VL-3B-Instruct"; else model="$ROOT/outputs/first-round/$variant/merged-model"; fi
 echo "EVALUATING=$variant $(date -Is)"
 timeout 3600 python evaluate.py --model "$model" --games sokoban maze --data-dir "$ROOT/data/validation112" --batch-size 4 --max-num-seqs 4 --output-dir "$ROOT/outputs/validation112" --run-name "$variant"
done
python "$ROOT/code/summarize_validation112.py"
