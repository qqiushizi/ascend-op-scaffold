# golden 数据

约定：

- golden 由 CPU 参考实现生成，禁止手工编造期望值
- 文件名包含算子名、shape、dtype、精度阈值，例如 `add_custom_1024_fp16.npz`
- 变更参考实现后需要重新生成 golden，并在 commit 中说明原因

后续可增加生成脚本：`tests/golden/generate.py`，统一从 `ascend_op_kit.ops.<op>` 的 CPU 参考路径生成。

