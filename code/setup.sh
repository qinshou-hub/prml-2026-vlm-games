#!/bin/bash
set -euo pipefail
ROOT=/root/autodl-tmp/prml-final
export PIP_CACHE_DIR="$ROOT/.cache/pip"
export HF_HOME="$ROOT/.cache/huggingface"
export PYTHONUNBUFFERED=1
exec > >(tee -a "$ROOT/logs/setup.log") 2>&1
trap 'echo "SETUP_FAILED line=$LINENO $(date -Is)"' ERR
echo "SETUP_STARTED $(date -Is)"
/root/miniconda3/bin/python -m venv "$ROOT/env"
PY="$ROOT/env/bin/python"
"$PY" -m pip install --upgrade pip
"$PY" -m pip install -r "$ROOT/course/FinalProject/topic2-vlm-games/requirements-eval.txt" -r "$ROOT/course/FinalProject/topic2-vlm-games/requirements-generation.txt" modelscope
"$PY" -m pip freeze > "$ROOT/logs/environment.txt"
"$PY" -c 'import torch,transformers,swift,vllm; print("ENVIRONMENT_OK",torch.__version__,transformers.__version__,vllm.__version__,torch.cuda.is_available())'
echo "SETUP_COMPLETE $(date -Is)"
