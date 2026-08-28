#!/usr/bin/env bash
# 把编译产物部署到自定义 OPP 目录（默认 build/opp，不修改系统 OPP）。
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck disable=SC1091
source "$ROOT/scripts/env.sh"

OP_NAME="${1:-add_custom}"
GEN_DIR="$OP_GEN_DIR/$OP_NAME"

if [ ! -d "$GEN_DIR" ]; then
  echo "未找到 $GEN_DIR，请先运行 scripts/build.sh"
  exit 1
fi

OPP_ROOT="${ASCEND_CUSTOM_OPP_PATH:-$OP_BUILD_DIR/opp}"
DEST="$OPP_ROOT/vendors/$OP_VENDOR_NAME/op_impl/ai_core/tbe/custom/$OP_NAME"
mkdir -p "$DEST"

# 部署 kernel 二进制、host 产物和元信息
find "$GEN_DIR" -type f \( -name '*.o' -o -name '*.so' -o -name '*.json' \) \
  -exec cp -f {} "$DEST/" \;

echo "OPP 自定义算子目录: $DEST"
echo "如需框架加载，请设置: export ASCEND_CUSTOM_OPP_PATH=$OPP_ROOT"

