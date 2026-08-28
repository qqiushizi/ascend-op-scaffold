#!/usr/bin/env bash
# 运行性能基线。
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck disable=SC1091
source "$ROOT/scripts/env.sh"

"${PYTHON:-python3}" "$ROOT/benchmarks/bench_add_custom.py" "$@"
