#!/bin/bash
set -euo pipefail
ROOT=/root/autodl-tmp/prml-final
export PIP_CACHE_DIR="$ROOT/.cache/pip"
exec > >(tee -a "$ROOT/logs/setup-train.log") 2>&1
trap 'echo "TRAIN_ENV_FAILED line=$LINENO $(date -Is)"' ERR
/root/miniconda3/bin/python -m venv --system-site-packages "$ROOT/train-env"
"$ROOT/train-env/bin/python" -m pip install ms-swift==4.5.3 transformers==5.16.1 peft==0.20.0 qwen-vl-utils==0.0.14 Pillow==12.3.0
"$ROOT/train-env/bin/python" -c 'import torch,transformers,peft; print("TRAIN_ENV_OK",torch.__version__,transformers.__version__,peft.__version__,torch.cuda.is_available())'
"$ROOT/train-env/bin/python" -m pip freeze > "$ROOT/logs/train-environment.txt"
echo "TRAIN_ENV_COMPLETE $(date -Is)"
