// Driver for m-scheme commutator tests. Arguments: key=value
//   emax=2 reference=He4 n7=true tests=comm330ss,... seed=1 [e3max=<n>] mode=ref|mscheme
//   kept_file=<path with lines "p q r"> | kept_random=<fraction> (with seed)
// e3max: ModelSpace default unless given. mode=ref (default): Test_comm* against ReferenceImplementations;
// mode=mscheme: Mscheme_Test_comm* (3-body outputs compared only on existing kets).
#include <iostream>
#include <sstream>
#include <map>
#include <functional>
#include <fstream>
#include <random>
#include <set>
#include <vector>
#include <algorithm>
#include <array>

#include "Commutator.hh"
#include "IMSRG.hh"
#include "UnitTest.hh"

int main(int argc, char** argv) {
  std::map<std::string, std::string> opt = {
      {"emax", "2"}, {"reference", "He4"}, {"n7", "true"}, {"seed", "1"}, {"mode", "ref"},
      {"tests", "comm330ss,comm331ss,comm231ss,comm132ss,comm232ss,comm223ss,comm133ss"}};
  for (int i = 1; i < argc; ++i) {
    std::string a = argv[i];
    auto p = a.find('=');
    if (p == std::string::npos) { std::cerr << "bad argument " << a << "\n"; return 2; }
    opt[a.substr(0, p)] = a.substr(p + 1);
  }
  int emax = std::stoi(opt["emax"]);
  std::string ref = opt["reference"];
  bool n7 = (opt["n7"] == "true" || opt["n7"] == "1");
  uint64_t seed = std::stoull(opt["seed"]);

  ModelSpace ms(emax, emax, ref, ref);
  if (opt.count("e3max")) ms.SetE3max(std::stoi(opt["e3max"]));
  std::cout << "SETUP emax=" << emax << " e3max=" << ms.GetE3max() << " emax_3body=" << ms.GetEMax3Body() << " mode=" << opt["mode"] << "\n";
  bool ref_mode = (opt["mode"] == "ref");
  if (!ref_mode && opt["mode"] != "mscheme") { std::cerr << "bad mode\n"; return 2; }

  // kept-triple list, set before the random operators are created
  if (opt.count("kept_file") || opt.count("kept_random")) {
    std::set<std::array<int,3>> kept;
    size_t total = 0;
    if (opt.count("kept_file")) {
      std::ifstream f(opt["kept_file"]);
      if (!f) { std::cerr << "cannot open kept_file\n"; return 2; }
      int p, q, r;
      while (f >> p >> q >> r) { std::array<int,3> t = {p, q, r}; std::sort(t.begin(), t.end()); kept.insert(t); }
      total = kept.size();
    } else {
      double frac = std::stod(opt["kept_random"]);
      std::mt19937_64 gen(seed);
      std::uniform_real_distribution<double> u(0.0, 1.0);
      std::vector<int> orbs;
      for (auto o : ms.all_orbits) {
        Orbit& oo = ms.GetOrbit(o);
        int e = 2 * oo.n + oo.l;
        if (e <= ms.GetEMax3Body()) orbs.push_back((int)o);
      }
      std::sort(orbs.begin(), orbs.end());
      for (size_t a = 0; a < orbs.size(); ++a)
        for (size_t b = a; b < orbs.size(); ++b)
          for (size_t c = b; c < orbs.size(); ++c) {
            Orbit& oa = ms.GetOrbit(orbs[a]); Orbit& ob = ms.GetOrbit(orbs[b]); Orbit& oc = ms.GetOrbit(orbs[c]);
            int E3 = 2*oa.n+oa.l + 2*ob.n+ob.l + 2*oc.n+oc.l;
            if (E3 > ms.GetE3max()) continue;
            ++total;
            if (u(gen) < frac) kept.insert({orbs[a], orbs[b], orbs[c]});
          }
    }
    ms.SetThreeBodyKeptTriples(kept);
    std::cout << "KEPT triples=" << kept.size() << " of " << total << "\n";
  }
  UnitTest ut(ms);
  ut.SetRandomSeed(seed);
  Commutator::SetUseIMSRG3(true);
  Commutator::SetUseIMSRG3N7(n7);

  arma::arma_rng::set_seed(seed);
  Operator X = ut.RandomOp(ms, 0, 0, 0, 3, -1);
  Operator Y = ut.RandomOp(ms, 0, 0, 0, 3, +1);
  ms.PreCalculateSixJ();

  typedef bool (UnitTest::*TestFn)(const Operator&, const Operator&);
  std::map<std::string, TestFn> table_ref = {
      {"comm330ss", &UnitTest::Test_comm330ss},
      {"comm331ss", &UnitTest::Test_comm331ss},
      {"comm231ss", &UnitTest::Test_comm231ss},
      {"comm132ss", &UnitTest::Test_comm132ss},
      {"comm232ss", &UnitTest::Test_comm232ss},
      {"comm223ss", &UnitTest::Test_comm223ss},
      {"comm133ss", &UnitTest::Test_comm133ss}};
  std::map<std::string, TestFn> table_ms = {
      {"comm330ss", &UnitTest::Mscheme_Test_comm330ss},
      {"comm331ss", &UnitTest::Mscheme_Test_comm331ss},
      {"comm231ss", &UnitTest::Mscheme_Test_comm231ss},
      {"comm132ss", &UnitTest::Mscheme_Test_comm132ss},
      {"comm232ss", &UnitTest::Mscheme_Test_comm232ss},
      {"comm223ss", &UnitTest::Mscheme_Test_comm223ss},
      {"comm133ss", &UnitTest::Mscheme_Test_comm133ss}};
  std::map<std::string, TestFn>& table = ref_mode ? table_ref : table_ms;

  bool all = true;
  std::stringstream ss(opt["tests"]);
  std::string name;
  while (std::getline(ss, name, ',')) {
    if (!table.count(name)) { std::cout << "TEST " << name << " FAIL unknown-test\n"; all = false; continue; }
    bool ok = (ut.*table[name])(X, Y);
    // The test functions print their own error number ("summed error = ..." line above); they return only bool.
    std::cout << "TEST " << name << (ok ? " PASS" : " FAIL") << " (error: see 'summed error' line above)\n";
    all &= ok;
  }
  return all ? 0 : 1;
}
