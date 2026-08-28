# 算子开发开局脚手架

面向 Ascend CANN 的算子开发开局模板，覆盖从算子工程搭建、torch / vllm_ascend 接入、设计、实现、测试、性能基线、优化、图模式、模型接入到整网测试的完整研发闭环。

GitHub 仓库：[https://github.com/qqiushizi/ascend-op-scaffold](https://github.com/qqiushizi/ascend-op-scaffold)

详细使用方式见 [使用说明.md](使用说明.md)。

## 研发流程总览

| 阶段 | 步骤 | 核心产物 | 文档 |
| --- | --- | --- | --- |
| 工程底座 | 1. 算子工程搭建（A5） | `src/ascendc/<op>` 可编译算子工程 | [01 算子工程搭建](docs/01_算子工程搭建.md) |
| 工程底座 | 2. 接入工程 | torch bind、pybind、vllm_ascend 接入 | [02 接入工程](docs/02_接入工程.md) |
| 算子研发 | 3. 算子设计和需求分析 | 设计文档、接口规格、tiling 策略 | [03 算子设计和需求分析](docs/03_算子设计和需求分析.md) |
| 算子研发 | 4. 算子实现编码 | kernel / host / tiling 代码 | [04 算子实现编码](docs/04_算子实现编码.md) |
| 算子研发 | 5. 测试用例设计 | 单测、集成、黄金数据用例 | [05 测试用例设计](docs/05_测试用例设计.md) |
| 算子研发 | 6. 性能基线 | 可复现的延迟 / 带宽 / 吞吐数据 | [06 性能基线](docs/06_性能基线.md) |
| 算子研发 | 7. 算子优化 | 优化实验记录、回归报告 | [07 算子优化](docs/07_算子优化.md) |
| 框架/图 | 8. 图模式开发和设计 | 图编译接入、infer shape、子图适配 | [08 图模式开发和设计](docs/08_图模式开发和设计.md) |
| 框架/图 | 9. 算子接入到模型 | vllm 等框架中的调用点替换 | [09 算子接入模型](docs/09_算子接入模型.md) |
| 整网验证 | 10. 整网测试 | 端到端精度 / 性能 / 稳定性报告 | [10 整网测试](docs/10_整网测试.md) |

## 目录结构

```text
.
├── README.md                 # 本文件
├── Makefile                  # 常用命令入口
├── configs/
│   └── ops.yaml              # 算子登记表（soc、dtype、状态、文档位置）
├── docs/
│   ├── 00_开发总览.md         # 全流程框架与阶段门禁
│   ├── 01_算子工程搭建.md
│   ├── 02_接入工程.md
│   ├── 03_算子设计和需求分析.md
│   ├── 04_算子实现编码.md
│   ├── 05_测试用例设计.md
│   ├── 06_性能基线.md
│   ├── 07_算子优化.md
│   ├── 08_图模式开发和设计.md
│   ├── 09_算子接入模型.md
│   ├── 10_整网测试.md
│   ├── designs/              # 算子设计文档
│   ├── optimization/         # 优化实验记录
│   └── meeting-notes/        # 评审纪要
├── src/
│   └── ascendc/
│       └── add_custom/       # 示例算子：AddCustom
│           ├── op_info.json
│           ├── op_kernel/    # AscendC kernel
│           ├── op_host/      # op 注册、tiling
│           └── CMakeLists.txt
├── python/
│   ├── pyproject.toml
│   └── ascend_op_kit/        # torch/pybind 接入包
├── tests/
│   ├── unit/                 # 不依赖 NPU 的单测
│   ├── integration/          # 依赖 NPU 的接入测试
│   └── golden/               # 黄金数据与参考实现
├── benchmarks/
│   ├── bench_add_custom.py
│   └── results/              # 性能基线结果
├── scripts/
│   ├── env.sh                # 环境变量加载（source 使用）
│   ├── check_env.sh
│   ├── build.sh
│   ├── deploy_opp.sh
│   ├── test.sh
│   ├── bench.sh
│   └── gen_op.py             # 封装 msopgen 生成算子骨架
├── cmake/
│   └── ascendc_helpers.cmake
└── third_party/
    └── README.md             # 第三方依赖锁定说明
```

## 快速开始

```bash
git clone <本仓库> 算子开发开局脚手架
cd 算子开发开局脚手架

bash scripts/check_env.sh        # 检查 CANN / torch / torch_npu 是否可用
source scripts/env.sh            # 加载环境变量（在 NPU 服务器上执行）
bash scripts/build.sh            # 编译示例算子 AddCustom
bash scripts/deploy_opp.sh       # 部署到 OPP（vendor 目录）
bash scripts/test.sh             # 单测 + NPU 集成测试
bash scripts/bench.sh            # 性能基线
```

本地没有 CANN 环境时，`check_env.sh` 会给出缺失项，CPU 参考实现的单测仍可运行。

## 常用环境变量

| 变量 | 说明 | 示例 |
| --- | --- | --- |
| `ASCEND_TOOLKIT_HOME` | CANN Toolkit 安装目录 | `/usr/local/Ascend/ascend-toolkit/latest` |
| `ASCEND_OPP_PATH` | OPP 安装 / 部署目录 | `/usr/local/Ascend/ascend-toolkit/latest/opp` |
| `ASCEND_AICPU_PATH` | AICPU 运行时目录（如需） | `/usr/local/Ascend/ascend-toolkit/latest` |
| `ASCEND_RT_VISIBLE_DEVICES` | 可见 NPU 设备 | `0` |
| `OP_VENDOR_NAME` | OPP vendor 目录名 | `custom` |
| `OP_TARGET_ARCH` | 目标算力架构 | `ai_core-ascend910b` |
| `OP_SOC_VERSION` | 芯片型号 | `Ascend910B3` |
| `PYTHONPATH` | Python 包搜索路径 | 由 `scripts/env.sh` 追加 |

## 新增一个算子

1. 在 NPU 服务器上运行 `python scripts/gen_op.py --op <op_name>`，用 `msopgen` 生成官方骨架；或在本地复制 `src/ascendc/add_custom` 后改名。
2. 更新 `op_info.json`、kernel、host/tiling，并对照当前 CANN 版本头文件修正 API。
3. 在 `configs/ops.yaml` 登记算子元信息。
4. 在 `python/ascend_op_kit/ops/` 添加 torch 绑定，在 `tests/` 添加用例。
5. 按 01 到 10 的顺序补齐文档与验证记录。

## 注意事项

- CANN 版本差异较大：`msopgen`、`ascendc`、`TilingContext`、`REGISTER_TILING` 等接口随版本变化。本仓库代码是可编辑模板，不是对某个 CANN 版本的精确锁定。
- 示例算子 `AddCustom` 默认 float16 / ND / 单核，仅用于打通工程链路；真实算子请按需求和硬件规格重写 tiling。
- 性能测试必须固定设备、频率、拓扑和版本信息，否则基线不可比。
