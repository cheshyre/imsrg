# Minimal header-only Boost config for Perlmutter, whose system Boost 1.66
# (/usr/include/boost) ships no CMake package files. imsrg++ needs only the headers.
set(Boost_VERSION 1.66.0)
set(Boost_INCLUDE_DIRS /usr/include)
set(Boost_FOUND TRUE)
if(NOT TARGET Boost::headers)
  add_library(Boost::headers INTERFACE IMPORTED)
  set_target_properties(Boost::headers PROPERTIES INTERFACE_INCLUDE_DIRECTORIES /usr/include)
endif()
if(NOT TARGET Boost::boost)
  add_library(Boost::boost INTERFACE IMPORTED)
  set_target_properties(Boost::boost PROPERTIES INTERFACE_LINK_LIBRARIES Boost::headers)
endif()
