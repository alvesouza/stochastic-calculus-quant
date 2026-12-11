cmake_minimum_required(VERSION 3.20)
project(qlib LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Header-only for now. Units add headers under include/qlib/ and a test per header.
# pybind11 bindings (python/) are added in Unit 6.
add_library(qlib INTERFACE)
target_include_directories(qlib INTERFACE ${CMAKE_CURRENT_SOURCE_DIR}/include)
target_compile_features(qlib INTERFACE cxx_std_20)

enable_testing()

add_executable(test_black_scholes tests/test_black_scholes.cpp)
target_link_libraries(test_black_scholes PRIVATE qlib)
if(MSVC)
  target_compile_options(test_black_scholes PRIVATE /W4)
else()
  target_compile_options(test_black_scholes PRIVATE -Wall -Wextra -Wpedantic)
endif()
add_test(NAME black_scholes COMMAND test_black_scholes)
