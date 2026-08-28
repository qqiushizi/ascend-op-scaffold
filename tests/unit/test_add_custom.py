"""AddCustom CPU 参考实现单测，不依赖 NPU。"""

from __future__ import annotations

import torch

from ascend_op_kit.ops.add_custom import add_custom


def test_matches_torch_add() -> None:
    x = torch.randn(1024)
    y = torch.randn(1024)
    torch.testing.assert_close(add_custom(x, y), x + y)


def test_common_shapes() -> None:
    shapes = [(1,), (8,), (1024,), (2, 3, 4), (16, 16, 16)]
    for shape in shapes:
        x = torch.randn(shape)
        y = torch.randn(shape)
        out = add_custom(x, y)
        assert out.shape == shape
        torch.testing.assert_close(out, x + y)


def test_zero_length() -> None:
    x = torch.empty(0)
    y = torch.empty(0)
    out = add_custom(x, y)
    assert out.shape == (0,)


def test_dtype_float16_cpu() -> None:
    x = torch.randn(1024, dtype=torch.float16)
    y = torch.randn(1024, dtype=torch.float16)
    torch.testing.assert_close(add_custom(x, y), x + y, rtol=1e-3, atol=1e-3)

