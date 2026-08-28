cmake_minimum_required(VERSION 3.16)
project(ascend_op_kit_launcher LANGUAGES CXX)

find_package(pybind11 CONFIG REQUIRED)
pybind11_add_module(_ascend_op_kit_launcher pybind_launcher.cpp)

