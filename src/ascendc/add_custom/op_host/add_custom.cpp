/*
 * AddCustom op 注册与 tiling 模板。
 * 模板只做最小实现：单核、固定 tile 长度；真实算子需按需求补充
 * infer shape、动态 shape、多核切分和尾块处理。
 * 具体宏与 API 以当前 CANN 版本 msopgen 生成的骨架为准。
 */
#include "add_custom_tiling.h"

#include "register/op_def_registry.h"
#include "tiling/tiling_api.h"

#include <algorithm>

namespace optiling {

static ge::GraphErrCode AddCustomTilingFunc(gert::TilingContext* context)
{
    constexpr uint32_t DEFAULT_TILE_LENGTH = 256;

    auto shape = context->GetInputShape(0);
    uint32_t totalLength = 1;
    for (uint32_t i = 0; i < shape->GetDimNum(); ++i) {
        totalLength *= shape->GetDim(i);
    }

    uint32_t tileLength = std::min(totalLength, DEFAULT_TILE_LENGTH);
    if (tileLength == 0) {
        tileLength = 1;
    }

    AddCustomTilingData tiling;
    tiling.set_totalLength(totalLength);
    tiling.set_tileLength(tileLength);

    context->SetBlockDim(1);
    tiling.SaveToBuffer(context->GetRawTilingData()->GetData(),
                        context->GetRawTilingData()->GetCapacity());
    context->SetTilingKey(1);
    return ge::GraphErrCode::GRAPH_SUCCESS;
}

}  // namespace optiling

namespace ops {

class AddCustom : public OpDef {
public:
    explicit AddCustom(const char* name) : OpDef(name)
    {
        this->Input("x")
            .ParamType(REQUIRED)
            .DataType({ge::DT_FLOAT16})
            .Format({ge::FORMAT_ND});
        this->Input("y")
            .ParamType(REQUIRED)
            .DataType({ge::DT_FLOAT16})
            .Format({ge::FORMAT_ND});
        this->Output("z")
            .ParamType(REQUIRED)
            .DataType({ge::DT_FLOAT16})
            .Format({ge::FORMAT_ND});
    }
};

}  // namespace ops

REGISTER_OP(AddCustom)
    .OpType("AddCustom")
    .Input("x")
    .Input("y")
    .Output("z")
    .OP_END_FACTORY_REG(AddCustom);

REGISTER_TILING("AddCustom", optiling::AddCustomTilingFunc);

