/*
 * AddCustom 示例 kernel（Ascend C）。
 *
 * 语义：z = x + y，float16，ND 布局。
 * 模板假设 totalLength 能被 tileLength 整除；真实算子需要补充尾块处理。
 * 具体 API 以当前 CANN 版本头文件为准。
 */
#include "kernel_operator.h"

using namespace AscendC;

constexpr int32_t BUFFER_NUM = 2;  // 双缓冲深度

class KernelAddCustom {
public:
    __aicore__ inline KernelAddCustom(GM_ADDR x, GM_ADDR y, GM_ADDR z, GM_ADDR tiling)
        : xGlobal(x), yGlobal(y), zGlobal(z) {}

    __aicore__ inline void Init(GM_ADDR tiling)
    {
        auto tilingData = reinterpret_cast<__gm__ uint32_t*>(tiling);
        uint32_t tilingBuf[2] = {0};
        DataCopy(tilingBuf, tilingData, 2);
        pipe_barrier(PIPE_ALL);

        totalLength = tilingBuf[0];
        tileLength = tilingBuf[1];
        tileNum = totalLength / tileLength;

        xGm.SetGlobalBuffer(reinterpret_cast<__gm__ half*>(xGlobal), totalLength);
        yGm.SetGlobalBuffer(reinterpret_cast<__gm__ half*>(yGlobal), totalLength);
        zGm.SetGlobalBuffer(reinterpret_cast<__gm__ half*>(zGlobal), totalLength);

        pipe.InitBuffer(inQueueX, BUFFER_NUM, tileLength * sizeof(half));
        pipe.InitBuffer(inQueueY, BUFFER_NUM, tileLength * sizeof(half));
        pipe.InitBuffer(outQueueZ, BUFFER_NUM, tileLength * sizeof(half));
    }

    __aicore__ inline void CopyIn(int32_t tileIdx)
    {
        LocalTensor<half> xLocal = inQueueX.AllocTensor<half>();
        LocalTensor<half> yLocal = inQueueY.AllocTensor<half>();
        DataCopy(xLocal, xGm[tileIdx * tileLength], tileLength);
        DataCopy(yLocal, yGm[tileIdx * tileLength], tileLength);
        inQueueX.EnQue(xLocal);
        inQueueY.EnQue(yLocal);
    }

    __aicore__ inline void Compute(int32_t tileIdx)
    {
        LocalTensor<half> xLocal = inQueueX.DeQue<half>();
        LocalTensor<half> yLocal = inQueueY.DeQue<half>();
        LocalTensor<half> zLocal = outQueueZ.AllocTensor<half>();
        Add(zLocal, xLocal, yLocal, tileLength);
        outQueueZ.EnQue(zLocal);
        inQueueX.FreeTensor(xLocal);
        inQueueY.FreeTensor(yLocal);
    }

    __aicore__ inline void CopyOut(int32_t tileIdx)
    {
        LocalTensor<half> zLocal = outQueueZ.DeQue<half>();
        DataCopy(zGm[tileIdx * tileLength], zLocal, tileLength);
        outQueueZ.FreeTensor(zLocal);
    }

    __aicore__ inline void Process()
    {
        for (int32_t i = 0; i < tileNum; ++i) {
            CopyIn(i);
            Compute(i);
            CopyOut(i);
        }
    }

private:
    GM_ADDR xGlobal;
    GM_ADDR yGlobal;
    GM_ADDR zGlobal;
    GlobalTensor<half> xGm;
    GlobalTensor<half> yGm;
    GlobalTensor<half> zGm;
    TQue<QuePosition::VECIN, BUFFER_NUM> inQueueX;
    TQue<QuePosition::VECIN, BUFFER_NUM> inQueueY;
    TQue<QuePosition::VECOUT, BUFFER_NUM> outQueueZ;
    TPipe pipe;
    uint32_t totalLength = 0;
    uint32_t tileLength = 0;
    uint32_t tileNum = 0;
};

extern "C" __global__ __aicore__ void add_custom(GM_ADDR x, GM_ADDR y, GM_ADDR z,
                                                 GM_ADDR tiling)
{
    KernelAddCustom op(x, y, z, tiling);
    op.Init(tiling);
    op.Process();
}

