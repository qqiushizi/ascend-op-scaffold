#!/usr/bin/env bash
# 检查 CANN / torch / torch_npu / 编译工具链。
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck disable=SC1091
source "$ROOT/scripts/env.sh" >/dev/null 2>&1 || true

critical=0
PYTHON_BIN="${PYTHON:-python3}"

check_dir() {
  local name="$1"
  local path="$2"
  local required="${3:-yes}"
  if [ -n "$path" ] && [ -d "$path" ]; then
    echo "[ok] $name: $path"
  else
    echo "[missing] $name: ${path:-<empty>}"
    if [ "$required" = "yes" ]; then
      critical=1
    fi
  fi
}

check_cmd() {
  local name="$1"
  local cmd="$2"
  local required="${3:-no}"
  if command -v "$cmd" >/dev/null 2>&1; then
    echo "[ok] $name: $(command -v "$cmd")"
  else
    echo "[missing] $name: $cmd"
    if [ "$required" = "yes" ]; then
      critical=1
    fi
  fi
}

check_py_module() {
  local name="$1"
  if "$PYTHON_BIN" -c "import $name" >/dev/null 2>&1; then
    echo "[ok] python module: $name"
  else
    echo "[missing] python module: $name"
  fi
}

echo "== 环境检查 =="
check_dir "CANN Toolkit" "$ASCEND_TOOLKIT_HOME"
check_dir "ASCEND_OPP_PATH" "$ASCEND_OPP_PATH"
check_dir "自定义 OPP 输出" "$ASCEND_CUSTOM_OPP_PATH" no
check_cmd "python" "$PYTHON_BIN" yes
check_cmd "cmake" "cmake" yes
check_cmd "gcc" "gcc" yes
check_cmd "msopgen" "msopgen" no
check_cmd "ascendc" "ascendc" no
check_py_module torch
check_py_module torch_npu
check_py_module ascend_op_kit

echo
echo "== 工程配置 =="
echo "OP_TARGET_ARCH=$OP_TARGET_ARCH"
echo "OP_SOC_VERSION=$OP_SOC_VERSION"
echo "OP_VENDOR_NAME=$OP_VENDOR_NAME"
echo "OP_BUILD_DIR=$OP_BUILD_DIR"

if [ "$critical" -eq 1 ]; then
  echo
  echo "缺少关键环境（CANN/工具链），本地开发机可只跑 CPU 单测："
  echo "  $PYTHON_BIN -m pytest tests/unit -q"
  exit 1
fi
