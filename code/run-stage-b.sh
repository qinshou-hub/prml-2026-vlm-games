#!/bin/bash
set -euo pipefail
ROOT=/root/autodl-tmp/prml-final
export PATH="$ROOT/env/bin:$PATH"
export HF_HOME="$ROOT/.cache/huggingface"
export HF_HUB_OFFLINE=1
export PYTHONUNBUFFERED=1
trap 'echo "STAGE_B_FAILED line=$LINENO $(date -Is)"' ERR
cd "$ROOT/course/FinalProject/topic2-vlm-games"
echo "STAGE_B_STARTED $(date -Is)"
python "$ROOT/code/stage_b_data.py" init
if [ ! -f "$ROOT/data/stage-b/raw/sokoban/data.json" ]; then
 python "$ROOT/code/stage_b_data.py" sokoban > "$ROOT/logs/stage-b-generate-sokoban.log" 2>&1 &
 sokoban_pid=$!
else sokoban_pid=''; fi
if [ ! -f "$ROOT/data/stage-b/raw/maze/data.json" ]; then
 bash generators/maze/generate.sh "$ROOT/data/stage-b/raw/maze" 400 350 250 "$ROOT/data/stage-b/excluded-states.txt" > "$ROOT/logs/stage-b-generate-maze.log" 2>&1
fi
if [ -n "$sokoban_pid" ]; then wait "$sokoban_pid"; fi
echo "STAGE_B_GENERATION_COMPLETE $(date -Is)"
python "$ROOT/code/stage_b_audit.py" > "$ROOT/logs/stage-b-data-audit.log" 2>&1
tail -n 1 "$ROOT/logs/stage-b-data-audit.log"
python "$ROOT/code/stage_b_data.py" prepare > "$ROOT/logs/stage-b-data-preparation.log" 2>&1
tail -n 15 "$ROOT/logs/stage-b-data-preparation.log"
if [ ! -f "$ROOT/outputs/stage-b/direct-answer/completion.json" ]; then
 echo "STAGE_B_TRAINING_STARTED $(date -Is)"
 timeout 14400 python -u "$ROOT/code/stage_b_train.py" --mode answer > "$ROOT/logs/stage-b-training.log" 2>&1
fi
for variant in base first-direct raw-analysis clean-analysis stage-b-direct; do
 case "$variant" in
 base) model="$ROOT/models/Qwen2.5-VL-3B-Instruct";;
 first-direct) model="$ROOT/outputs/first-round/answer/merged-model";;
 raw-analysis) model="$ROOT/outputs/first-round/analysis/merged-model";;
 clean-analysis) model="$ROOT/outputs/stage-a/clean-analysis/merged-model";;
 stage-b-direct) model="$ROOT/outputs/stage-b/direct-answer/merged-model";;
 esac
 if [ ! -f "$ROOT/outputs/stage-b-eval/$variant/completion.json" ]; then
  echo "STAGE_B_EVALUATING=$variant $(date -Is)"
  timeout 7200 python evaluate.py --model "$model" --games sokoban maze --data-dir "$ROOT/data/stage-b/validation" --batch-size 4 --max-num-seqs 4 --output-dir "$ROOT/outputs/stage-b-eval" --run-name "$variant"
 fi
done
if [ ! -f "$ROOT/outputs/stage-b-eval/stage-b-regression116/completion.json" ]; then
 timeout 1800 python evaluate.py --model "$ROOT/outputs/stage-b/direct-answer/merged-model" --games sokoban maze --data-dir "$ROOT/data/validation116" --batch-size 4 --max-num-seqs 4 --output-dir "$ROOT/outputs/stage-b-eval" --run-name stage-b-regression116
fi
python "$ROOT/code/summarize_stage_b.py"
