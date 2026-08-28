# AddCustom 示例算子

该目录是可编辑的 AscendC 最小模板，用于打通“工程搭建 -> 编译 -> OPP 部署 -> torch 调用”链路。

## 使用方式

在 NPU 服务器上优先用官方工具生成骨架，再用本目录代码做参考：

```bash
msopgen gen -i src/ascendc/add_custom/op_info.json \
    -c ai_core-ascend910b -out build/ascendc/add_custom
```

## 模板限制

- 仅支持 float16 / ND / 单核
- 假设 `totalLength` 能被 `tileLength` 整除，未处理尾块
- tiling 是固定最小值实现，未按多核和 UB 容量做最优切分
- host 侧注册 API 依赖 CANN 版本，正式接入前对照 `msopgen` 生成文件修正

