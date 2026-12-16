#!/bin/bash
set -euo pipefail
ROOT=/root/autodl-tmp/prml-final
exec > >(tee -a "$ROOT/logs/model-download.log") 2>&1
trap 'echo "DOWNLOAD_FAILED line=$LINENO $(date -Is)"' ERR
/root/miniconda3/bin/python -m venv --system-site-packages "$ROOT/download-env"
"$ROOT/download-env/bin/python" -m pip install modelscope
"$ROOT/download-env/bin/python" -u -c 'from modelscope import snapshot_download; snapshot_download("Qwen/Qwen2.5-VL-3B-Instruct", local_dir="/root/autodl-tmp/prml-final/models/Qwen2.5-VL-3B-Instruct")'
echo "DOWNLOAD_COMPLETE $(date -Is)"
