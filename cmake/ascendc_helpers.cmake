# 通用 AscendC cmake 辅助函数模板。
# 实际编译以 msopgen 生成工程和当前 CANN 版本为准，本文件保留可扩展入口。

function(ascendc_compile_target target_name kernel_src)
  find_program(ASCENDC_EXECUTABLE ascendc)
  if(NOT ASCENDC_EXECUTABLE)
    message(FATAL_ERROR "ascendc not found; source scripts/env.sh first")
  endif()
  # TODO: 按当前 CANN 版本补齐 --cce-aicore-arch 等编译参数
  add_custom_command(
    OUTPUT "${CMAKE_BINARY_DIR}/${target_name}.o"
    COMMAND "${ASCENDC_EXECUTABLE}" -c "${kernel_src}"
            -o "${CMAKE_BINARY_DIR}/${target_name}.o"
    DEPENDS "${kernel_src}"
  )
  add_custom_target("${target_name}" ALL
    DEPENDS "${CMAKE_BINARY_DIR}/${target_name}.o"
  )
endfunction()

