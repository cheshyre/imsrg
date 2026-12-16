# Minimal Boost config for systems that ship Boost headers without CMake config files
# (Perlmutter: /usr/include/boost, 1.66). Header-only use is all imsrg++ needs.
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
