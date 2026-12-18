#ifndef ThreeBodyCut_hh
#define ThreeBodyCut_hh

#include <array>
#include <set>
#include <string>
#include "ModelSpace.hh"

// D2: builders of the kept set of orbit triples p<=q<=r for the storage-level three-body cut.
// metric: "occnat" (prod n(1-n) >= eps, n=occ_nat), "thesis" (prod ntilde >= eps), "dE" (sum |e-eF| <= eps).
// Only triples that already pass emax_3body (orbits_3body_space_) and E3max are considered.
std::set<std::array<int,3>> BuildKeptTriples(ModelSpace& ms, const std::string& metric, double eps);
void WriteKeptTriples(const std::set<std::array<int,3>>& triples, const std::string& file);

#endif
