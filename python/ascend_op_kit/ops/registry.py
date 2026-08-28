"""torch.ops 注册模板。

torch 2.x 推荐使用 torch.library.custom_op；旧版本用 torch.library.define +
impl 注册。实际注册方式需与本机 torch 版本和 torch_npu 适配，模板保留两种路径。
"""

from __future__ import annotations

import torch

NAMESPACE = "ascend_op_kit"


def _register_new_style(qualified_name: str, fn):
    @torch.library.custom_op(qualified_name, mutates_args=())
    def op(*args, **kwargs):
        return fn(*args, **kwargs)

    return op


def _register_legacy(qualified_name: str, schema: str, fn):
    torch.library.define(qualified_name, schema)
    namespace, _, op_name = qualified_name.partition("::")
    ops_obj = getattr(torch.ops, namespace)
    op_obj = getattr(ops_obj, op_name)
    op_obj.impl("CPU", fn)
    # TODO: NPU 后端注册方式随 torch_npu / CANN 版本变化，接入时补充。


def register_op(qualified_name: str, schema: str, fn):
    """注册 torch.ops.<namespace>.<op>。

    Args:
        qualified_name: 例如 "ascend_op_kit::add_custom"
        schema: torch.library schema，例如 "(Tensor x, Tensor y) -> Tensor"
        fn: 接收 torch.Tensor 的实现函数
    """
    if hasattr(torch.library, "custom_op"):
        return _register_new_style(qualified_name, fn)
    return _register_legacy(qualified_name, schema, fn)

