cmake_minimum_required(VERSION 3.16)
project(add_custom_ascendc LANGUAGES CXX)

# 说明：
# 真实编译建议优先使用 CANN 提供的 msopgen 生成工程（scripts/build.sh 会尝试调用）。
# 本 CMake 文件保留为可编辑入口，具体 include 路径、编译参数和链接库随 CANN 版本变化。

find_program(ASCENDC_EXECUTABLE ascendc)
find_program(MSOPGEN_EXECUTABLE msopgen)

if(NOT ASCENDC_EXECUTABLE)
  message(WARNING "ascendc not found; run scripts/check_env.sh and source scripts/env.sh first")
endif()

set(OP_TARGET_ARCH "ascend910b" CACHE STRING "Target Ascend AI Core architecture")

add_library(add_custom_host STATIC
  op_host/add_custom.cpp
)
target_include_directories(add_custom_host PUBLIC
  ${CMAKE_CURRENT_SOURCE_DIR}/op_host
)

