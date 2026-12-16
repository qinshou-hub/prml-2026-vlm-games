#!/bin/bash
set -euo pipefail
ROOT=/root/autodl-tmp/prml-final
export PATH="$ROOT/env/bin:$PATH"
export HF_HOME="$ROOT/.cache/huggingface"
export HF_HUB_OFFLINE=1
export PYTHONUNBUFFERED=1
trap 'echo "FINAL_EVALUATION_FAILED line=$LINENO $(date -Is)"' ERR
if [ ! -f "$ROOT/outputs/final-frozen/freeze-manifest.json" ]; then python "$ROOT/code/freeze_final_models.py"; fi
cd "$ROOT/course/FinalProject/topic2-vlm-games"
for name in base first-direct stage-b; do
 if [ ! -f "$ROOT/outputs/final-evaluation/$name/completion.json" ]; then
  echo "FINAL_EVALUATING=$name $(date -Is)"
  timeout 10800 python evaluate.py --model "$ROOT/outputs/final-frozen/$name/Qwen2.5-VL-3B-Instruct" --games sokoban maze snake --batch-size 4 --max-num-seqs 4 --output-dir "$ROOT/outputs/final-evaluation" --run-name "$name"
 fi
done
python "$ROOT/code/summarize_final_eval.py"
