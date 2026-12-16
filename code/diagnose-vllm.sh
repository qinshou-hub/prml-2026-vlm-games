#!/bin/bash
set -euo pipefail
ROOT=/root/autodl-tmp/prml-final
export PATH="$ROOT/env/bin:$PATH"
export HF_HUB_OFFLINE=1
for v in base merged; do python -u "$ROOT/code/diagnose_vllm.py" "$v"; done
echo VLLM_COMPARISON_COMPLETE
