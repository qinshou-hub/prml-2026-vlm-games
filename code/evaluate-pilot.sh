#!/bin/bash
set -euo pipefail
ROOT=/root/autodl-tmp/prml-final
export PATH="$ROOT/env/bin:$PATH"
export HF_HOME="$ROOT/.cache/huggingface"
export HF_HUB_OFFLINE=1
export PYTHONUNBUFFERED=1
cd "$ROOT/course/FinalProject/topic2-vlm-games"
trap 'echo "PILOT_EVALUATION_FAILED line=$LINENO $(date -Is)"' ERR
python evaluate.py --model "$ROOT/models/Qwen2.5-VL-3B-Instruct" --games sokoban maze --limit 2 --batch-size 2 --max-num-seqs 2 --output-dir "$ROOT/outputs/official-eval" --run-name baseline-smoke
python evaluate.py --model "$ROOT/outputs/pilot-analysis-lora/merged-model" --games sokoban maze --limit 2 --batch-size 2 --max-num-seqs 2 --output-dir "$ROOT/outputs/official-eval" --run-name merged-pilot-smoke
echo "PILOT_EVALUATION_COMPLETE $(date -Is)"
