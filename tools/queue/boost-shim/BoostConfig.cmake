# Minimal config shim: Perlmutter has Boost 1.66 headers in /usr/include but no
# BoostConfig.cmake, and src/CMakeLists.txt sets CMP0167 NEW (config mode only).
set(Boost_FOUND TRUE)
set(Boost_VERSION 1.66.0)
set(Boost_INCLUDE_DIRS /usr/include)
if(NOT TARGET Boost::boost)
  add_library(Boost::boost INTERFACE IMPORTED)
  set_target_properties(Boost::boost PROPERTIES INTERFACE_INCLUDE_DIRECTORIES /usr/include)
endif()
if(NOT TARGET Boost::headers)
  add_library(Boost::headers ALIAS Boost::boost)
endif()
