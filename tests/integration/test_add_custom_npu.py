"""AddCustom NPU 集成测试。

需要已部署 OPP 且 ACL launcher 已接入；NPU 不可用时由 conftest 自动跳过。
"""

from __future__ import annotations

import pytest
import torch

from ascend_op_kit.ops.add_custom import add_custom


@pytest.mark.npu
def test_add_custom_npu_matches_cpu() -> None:
    torch.manual_seed(0)
    x = torch.randn(1024, dtype=torch.float16, device="npu")
    y = torch.randn(1024, dtype=torch.float16, device="npu")
    out = add_custom(x, y)
    expect = x.cpu().float() + y.cpu().float()
    torch.testing.assert_close(out.cpu().float(), expect, rtol=1e-3, atol=1e-3)


@pytest.mark.npu
def test_add_custom_npu_shape() -> None:
    x = torch.randn(2, 4, 8, dtype=torch.float16, device="npu")
    y = torch.randn(2, 4, 8, dtype=torch.float16, device="npu")
    assert add_custom(x, y).shape == (2, 4, 8)

