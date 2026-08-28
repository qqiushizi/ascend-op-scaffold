# python 接入包

`ascend_op_kit` 提供算子的 torch 侧统一入口：

- `ascend_op_kit.ops.<op>`：算子实现（CPU 参考 + NPU launcher）
- `ascend_op_kit.launch`：ACL / pybind 启动层模板
- `ascend_op_kit.environment`：环境探测，供测试和 CI 判断是否可跑 NPU

```bash
pip install -e python/
```

无 torch_npu 环境下，CPU 参考实现仍然可用，便于开发机写单测。

