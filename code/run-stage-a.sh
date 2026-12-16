#!/bin/bash
set -euo pipefail
ROOT=/root/autodl-tmp/prml-final
export PATH="$ROOT/env/bin:$PATH"
export HF_HOME="$ROOT/.cache/huggingface"
export HF_HUB_OFFLINE=1
export PYTHONUNBUFFERED=1
trap 'echo "STAGE_A_FAILED line=$LINENO $(date -Is)"' ERR
# Data preparation was launched in a separate foreground SSH process.
for i in $(seq 1 40); do
 if grep -q STAGE_A_DATA_READY "$ROOT/logs/stage-a-preparation.log"; then break; fi
 if grep -q Traceback "$ROOT/logs/stage-a-preparation.log"; then echo STAGE_A_PREPARATION_FAILED; exit 1; fi
 sleep 5
done
grep -q STAGE_A_DATA_READY "$ROOT/logs/stage-a-preparation.log"
python "$ROOT/code/prepare_stage_a_validation.py"
echo "STAGE_A_TRAINING_STARTED $(date -Is)"
timeout 1800 python -u "$ROOT/code/stage_a_train.py" --mode analysis > "$ROOT/logs/stage-a-training.log" 2>&1
cd "$ROOT/course/FinalProject/topic2-vlm-games"
timeout 3600 python evaluate.py --model "$ROOT/outputs/stage-a/clean-analysis/merged-model" --games sokoban maze --data-dir "$ROOT/data/validation116" --batch-size 4 --max-num-seqs 4 --output-dir "$ROOT/outputs/stage-a-eval" --run-name clean116
for variant in base answer analysis; do
 if [ "$variant" = base ]; then model="$ROOT/models/Qwen2.5-VL-3B-Instruct"; else model="$ROOT/outputs/first-round/$variant/merged-model"; fi
 timeout 900 python evaluate.py --model "$model" --games maze --data-dir "$ROOT/data/validation-extra4" --batch-size 4 --max-num-seqs 4 --output-dir "$ROOT/outputs/stage-a-eval" --run-name "$variant-extra4"
done
python "$ROOT/code/summarize_stage_a.py"
