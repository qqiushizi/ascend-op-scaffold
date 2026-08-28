"""pytest 公共配置：NPU 不可用时自动跳过集成测试。"""

from __future__ import annotations

import pytest

from ascend_op_kit.environment import is_npu_available


def pytest_collection_modifyitems(config, items):
    if is_npu_available():
        return
    skip_npu = pytest.mark.skip(reason="NPU not available")
    for item in items:
        if "npu" in item.keywords:
            item.add_marker(skip_npu)

