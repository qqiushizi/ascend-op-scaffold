#!/usr/bin/env bash
# 构建算子工程。
# 本地无 CANN 时自动跳过 NPU 编译；NPU 服务器上会尝试用 msopgen 生成并编译。
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck disable=SC1091
source "$ROOT/scripts/env.sh"

OP_NAME="${1:-add_custom}"
OP_SRC="$OP_PROJECT_ROOT/src/ascendc/$OP_NAME"
GEN_DIR="$OP_GEN_DIR/$OP_NAME"

if [ ! -d "$ASCEND_TOOLKIT_HOME" ]; then
  echo "本地未检测到 CANN Toolkit，跳过 NPU 编译。"
  echo "可用命令：python3 -m pytest tests/unit -q"
  exit 0
fi

if command -v msopgen >/dev/null 2>&1 && [ -f "$OP_SRC/op_info.json" ]; then
  echo "用 msopgen 生成工程骨架: $OP_NAME -> $GEN_DIR"
  mkdir -p "$OP_GEN_DIR"
  msopgen gen -i "$OP_SRC/op_info.json" -c "$OP_TARGET_ARCH" -out "$GEN_DIR"
fi

if [ -d "$GEN_DIR" ]; then
  echo "编译工程: $GEN_DIR"
  cmake -S "$GEN_DIR" -B "$GEN_DIR/build" -DCMAKE_BUILD_TYPE=Release
  cmake --build "$GEN_DIR/build"
else
  echo "未生成 $OP_NAME 工程目录，请先在 NPU 服务器上运行："
  echo "  python scripts/gen_op.py --op $OP_NAME"
  exit 1
fi

