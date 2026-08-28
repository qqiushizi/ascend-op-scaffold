#!/usr/bin/env python3
"""AddCustom 性能基线脚本。

用法：
  python benchmarks/bench_add_custom.py --shape 4096 --repeat 100 --warmup 10

NPU 不可用时自动退化为 CPU 计时，结果文件标记 device 字段，不作为正式基线。
"""

from __future__ import annotations

import argparse
import json
import math
import os
import time
from datetime import datetime
from pathlib import Path

import torch

from ascend_op_kit.environment import is_npu_available, probe_environment
from ascend_op_kit.ops.add_custom import add_custom


def _percentile(sorted_values: list[float], pct: float) -> float:
    """线性插值分位数，样本量不足时也稳定。"""
    if not sorted_values:
        return 0.0
    pos = (len(sorted_values) - 1) * pct
    low = math.floor(pos)
    high = math.ceil(pos)
    if low == high:
        return sorted_values[low]
    ratio = pos - low
    return sorted_values[low] * (1 - ratio) + sorted_values[high] * ratio


def _synchronize() -> None:
    if is_npu_available():
        torch.npu.synchronize()


def bench(shape: tuple[int, ...], repeat: int, warmup: int) -> dict:
    device = "npu" if is_npu_available() else "cpu"
    x = torch.randn(shape, dtype=torch.float16, device=device)
    y = torch.randn(shape, dtype=torch.float16, device=device)

    for _ in range(warmup):
        add_custom(x, y)
    _synchronize()

    samples_ms = []
    for _ in range(repeat):
        start = time.perf_counter()
        add_custom(x, y)
        _synchronize()
        samples_ms.append((time.perf_counter() - start) * 1e3)

    element_count = 1
    for dim in shape:
        element_count *= dim
    sorted_ms = sorted(samples_ms)
    return {
        "shape": list(shape),
        "dtype": "float16",
        "device": device,
        "repeat": repeat,
        "latency_ms_p50": _percentile(sorted_ms, 0.50),
        "latency_ms_p90": _percentile(sorted_ms, 0.90),
        "latency_ms_p99": _percentile(sorted_ms, 0.99),
        "elements_per_second": element_count * repeat / (sum(samples_ms) / 1e3),
        "env": probe_environment(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--shape", default="4096", help="逗号分隔的 shape")
    parser.add_argument("--repeat", type=int, default=100)
    parser.add_argument("--warmup", type=int, default=10)
    parser.add_argument("--out-dir", default="")
    args = parser.parse_args()

    shape = tuple(int(v) for v in args.shape.split(","))
    result = bench(shape, args.repeat, args.warmup)

    out_dir = Path(args.out_dir or (Path(__file__).parent / "results"))
    out_dir.mkdir(parents=True, exist_ok=True)
    date = datetime.now().strftime("%Y%m%d_%H%M%S")
    result_path = out_dir / f"add_custom_{'_'.join(map(str, shape))}_{date}.json"
    result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print(f"result: {result_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
