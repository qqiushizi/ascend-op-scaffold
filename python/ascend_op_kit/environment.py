"""探测 torch / torch_npu / CANN 环境，供脚本和测试复用。"""

from __future__ import annotations

import importlib
import os
import shutil
import sys


def _module_version(name: str) -> str | None:
    try:
        module = importlib.import_module(name)
    except ImportError:
        return None
    return getattr(module, "__version__", "installed")


def probe_environment() -> dict:
    """返回当前环境的探测结果，不抛异常。"""
    return {
        "python": sys.version.split()[0],
        "torch": _module_version("torch"),
        "torch_npu": _module_version("torch_npu"),
        "msopgen": shutil.which("msopgen"),
        "ascendc": shutil.which("ascendc"),
        "ASCEND_TOOLKIT_HOME": os.environ.get("ASCEND_TOOLKIT_HOME"),
        "ASCEND_OPP_PATH": os.environ.get("ASCEND_OPP_PATH"),
        "ASCEND_RT_VISIBLE_DEVICES": os.environ.get("ASCEND_RT_VISIBLE_DEVICES"),
        "OP_TARGET_ARCH": os.environ.get("OP_TARGET_ARCH"),
        "OP_SOC_VERSION": os.environ.get("OP_SOC_VERSION"),
    }


def is_npu_available() -> bool:
    """NPU 可用性判断，供 pytest skip 使用。"""
    torch_npu = _module_version("torch_npu")
    if torch_npu is None:
        return False
    try:
        import torch
        import torch_npu  # noqa: F401

        return bool(torch.npu.is_available())
    except (ImportError, AttributeError, RuntimeError):
        return False

