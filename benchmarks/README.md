# 性能基线

## 方法

- 固定环境：设备、驱动、CANN、torch / torch_npu 版本
- warmup 后再计时，NPU 上每次调用后 `torch.npu.synchronize()`
- 记录 P50 / P90 / P99，而不是单次耗时
- 结果 JSON 写入 `benchmarks/results/`，包含完整环境信息

## 运行

```bash
bash scripts/bench.sh --shape 4096 --repeat 100 --warmup 10
```

## 基线口径

- 正式基线必须运行在 NPU 上，`device: npu`
- 小 shape 关注 launch 开销，大 shape 关注带宽 / 吞吐
- 对比对象（torch 原生 op 等）应在同一环境、同一 shape 下测量

