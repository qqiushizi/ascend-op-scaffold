#!/usr/bin/env bash
# 加载算子工程环境变量。
# 用法：source scripts/env.sh
set -a

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# 自动加载 CANN 官方 set_env.sh（若存在）
for p in \
  /usr/local/Ascend/ascend-toolkit/latest \
  /opt/Ascend/ascend-toolkit/latest \
  "${ASCEND_HOME_DIR:-}"; do
  if [ -n "$p" ] && [ -f "$p/set_env.sh" ]; then
    # shellcheck disable=SC1090
    source "$p/set_env.sh"
    break
  fi
done

export ASCEND_TOOLKIT_HOME="${ASCEND_TOOLKIT_HOME:-/usr/local/Ascend/ascend-toolkit/latest}"
export ASCEND_OPP_PATH="${ASCEND_OPP_PATH:-$ASCEND_TOOLKIT_HOME/opp}"
export ASCEND_AICPU_PATH="${ASCEND_AICPU_PATH:-$ASCEND_TOOLKIT_HOME}"

export OP_PROJECT_ROOT="$PROJECT_ROOT"
export OP_VENDOR_NAME="${OP_VENDOR_NAME:-custom}"
export OP_TARGET_ARCH="${OP_TARGET_ARCH:-ai_core-ascend910b}"
export OP_SOC_VERSION="${OP_SOC_VERSION:-Ascend910B3}"
export OP_BUILD_DIR="${OP_BUILD_DIR:-$PROJECT_ROOT/build}"
export OP_GEN_DIR="${OP_GEN_DIR:-$OP_BUILD_DIR/ascendc}"
export ASCEND_CUSTOM_OPP_PATH="${ASCEND_CUSTOM_OPP_PATH:-$OP_BUILD_DIR/opp}"

export PYTHONPATH="$PROJECT_ROOT/python:$PROJECT_ROOT:${PYTHONPATH:-}"
export PATH="$PROJECT_ROOT/scripts:$PATH"

set +a
