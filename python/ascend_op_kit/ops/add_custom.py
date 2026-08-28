"""AddCustom 示例算子：CPU 参考实现 + NPU launcher 接入点。"""

from __future__ import annotations

import torch

from ..environment import is_npu_available
from ..launch.acl_launcher import launch_add_custom
from . import registry


def add_custom_cpu(x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
    """CPU 参考实现，作为正确性基准，不依赖 NPU。"""
    return x + y


def add_custom_npu(x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
    """NPU 路径：OPP 部署完成后接入 ACL launcher。"""
    return launch_add_custom(x, y)


def add_custom(x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
    if x.device.type == "npu":
        return add_custom_npu(x, y)
    return add_custom_cpu(x, y)


def _register() -> None:
    registry.register_op(
        "ascend_op_kit::add_custom",
        "(Tensor x, Tensor y) -> Tensor",
        add_custom,
    )


if is_npu_available():
    _register()

