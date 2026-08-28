#!/usr/bin/env bash
# 运行测试：CPU 单测必跑，NPU 集成测试按环境自动跳过。
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck disable=SC1091
source "$ROOT/scripts/env.sh"

PYTHON_BIN="${PYTHON:-python3}"

cd "$ROOT"

if ! "$PYTHON_BIN" -m pytest --version >/dev/null 2>&1; then
  echo "pytest 未安装，跳过测试：pip install pytest"
  exit 0
fi

echo "== unit tests =="
"$PYTHON_BIN" -m pytest tests/unit -q "$@"

if "$PYTHON_BIN" -c "from ascend_op_kit.environment import is_npu_available; raise SystemExit(0 if is_npu_available() else 1)"; then
  echo "== integration tests (NPU) =="
  "$PYTHON_BIN" -m pytest tests/integration -q "$@"
else
  echo "NPU 不可用，跳过 integration tests"
fi
