"""launcher 后端接口，便于单测注入 fake backend。"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

import torch


@runtime_checkable
class OperatorBackend(Protocol):
    def launch_add_custom(
        self,
        x: torch.Tensor,
        y: torch.Tensor,
        stream: object | None = None,
    ) -> torch.Tensor:
        ...

