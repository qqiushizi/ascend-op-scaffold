/*
 * pybind11 launcher 骨架。
 * 接入 OPP / ACL 后，在这里把 Python tensor 转为设备地址并调用 kernel。
 * 当前仅提供模块骨架，避免在无 CANN 环境下伪造 API。
 */
#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

#include <stdexcept>

namespace py = pybind11;

static py::tuple launch_add_custom(py::object x, py::object y) {
    (void)x;
    (void)y;
    throw std::runtime_error(
        "ACL launcher not wired; see docs/02_接入工程.md");
}

PYBIND11_MODULE(_ascend_op_kit_launcher, m) {
    m.doc() = "Ascend op kit launcher";
    m.def("launch_add_custom", &launch_add_custom,
          "Launch AddCustom on NPU");
}

