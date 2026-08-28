"""ACL launcher 模板。

实际接入时需要完成：
1. aclInit / aclrtSetDevice / 与 torch_npu 当前 device 对齐
2. 从 OPP 或生成的 aclnn 接口加载算子
3. 获取 stream（torch.npu.current_stream() 或自定义 stream）
4. launch 后做同步/事件等待
具体 API 以当前 CANN 版本为准，模板不伪造接口。
"""

from __future__ import annotations

import torch


def launch_add_custom(
    x: torch.Tensor,
    y: torch.Tensor,
    stream: object | None = None,
) -> torch.Tensor:
    """AddCustom 的 NPU 调用入口。"""
    raise NotImplementedError(
        "ACL launcher not wired yet; see docs/02_接入工程.md"
    )

