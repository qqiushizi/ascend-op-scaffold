# third_party

本目录用于记录 / 锁定第三方依赖，避免散落在文档里。

| 组件 | 用途 | 版本策略 |
| --- | --- | --- |
| pybind11 | torch bind 扩展 | 由 `python/pyproject.toml` 的 build-system 拉取；固定到 CI 可复现版本 |
| torch | 框架接入 | 使用 CANN 配套版本，不自行升级 |
| torch_npu | NPU 设备适配 | 使用 CANN 配套 wheel，记录 exact version |
| CANN Toolkit / OPP | 编译与部署 | 记录 `$ASCEND_TOOLKIT_HOME` 的 version.cfg |

约定：CI 或 Docker 镜像中固定以上版本，并在性能基线文件中记录。

