#!/usr/bin/env python3
"""封装 msopgen，从 src/ascendc/<op>/op_info.json 生成官方算子骨架。"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--op", default="add_custom", help="算子名，对应 src/ascendc/<op>")
    parser.add_argument(
        "--arch",
        default=os.environ.get("OP_TARGET_ARCH", "ai_core-ascend910b"),
        help="目标算力架构",
    )
    parser.add_argument("--out", default="", help="输出目录，默认 build/ascendc/<op>")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    op_info = root / "src" / "ascendc" / args.op / "op_info.json"
    if not op_info.exists():
        print(f"未找到 {op_info}", file=sys.stderr)
        return 1

    if shutil.which("msopgen") is None:
        print("msopgen 不可用，请在 CANN 环境中执行；也可复制 src/ascendc/add_custom 手动搭建。",
              file=sys.stderr)
        return 1

    out = args.out or str(root / "build" / "ascendc" / args.op)
    cmd = ["msopgen", "gen", "-i", str(op_info), "-c", args.arch, "-out", out]
    print(" ".join(cmd))
    subprocess.run(cmd, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

