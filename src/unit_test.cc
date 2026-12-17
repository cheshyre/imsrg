// Driver for m-scheme commutator tests. Arguments: key=value
//   emax=2 reference=He4 n7=true tests=comm330ss,... seed=1 e3max=<emax>
#include <iostream>
#include <sstream>
#include <map>
#include <functional>

#include "Commutator.hh"
#include "IMSRG.hh"
#include "UnitTest.hh"

int main(int argc, char** argv) {
  std::map<std::string, std::string> opt = {
      {"emax", "2"}, {"reference", "He4"}, {"n7", "true"}, {"seed", "1"},
      {"tests", "comm330ss,comm331ss,comm231ss,comm132ss,comm232ss,comm223ss,comm133ss"}};
  for (int i = 1; i < argc; ++i) {
    std::string a = argv[i];
    auto p = a.find('=');
    if (p == std::string::npos) { std::cerr << "bad argument " << a << "\n"; return 2; }
    opt[a.substr(0, p)] = a.substr(p + 1);
  }
  int emax = std::stoi(opt["emax"]);
  int e3max = opt.count("e3max") ? std::stoi(opt["e3max"]) : emax;
  std::string ref = opt["reference"];
  bool n7 = (opt["n7"] == "true" || opt["n7"] == "1");
  uint64_t seed = std::stoull(opt["seed"]);

  ModelSpace ms(emax, emax, ref, ref);
  ms.SetE3max(e3max);
  UnitTest ut(ms);
  ut.SetRandomSeed(seed);
  Commutator::SetUseIMSRG3(true);
  Commutator::SetUseIMSRG3N7(n7);

  arma::arma_rng::set_seed(seed);
  Operator X = ut.RandomOp(ms, 0, 0, 0, 3, -1);
  Operator Y = ut.RandomOp(ms, 0, 0, 0, 3, +1);
  ms.PreCalculateSixJ();

  typedef bool (UnitTest::*TestFn)(const Operator&, const Operator&);
  std::map<std::string, TestFn> table = {
      {"comm330ss", &UnitTest::Mscheme_Test_comm330ss},
      {"comm331ss", &UnitTest::Mscheme_Test_comm331ss},
      {"comm231ss", &UnitTest::Mscheme_Test_comm231ss},
      {"comm132ss", &UnitTest::Mscheme_Test_comm132ss},
      {"comm232ss", &UnitTest::Mscheme_Test_comm232ss},
      {"comm223ss", &UnitTest::Mscheme_Test_comm223ss},
      {"comm133ss", &UnitTest::Mscheme_Test_comm133ss}};

  bool all = true;
  std::stringstream ss(opt["tests"]);
  std::string name;
  while (std::getline(ss, name, ',')) {
    if (!table.count(name)) { std::cout << "TEST " << name << " FAIL unknown-test\n"; all = false; continue; }
    bool ok = (ut.*table[name])(X, Y);
    // The existing m-scheme tests report only the summed squared error (line above); no max abs diff is returned.
    std::cout << "TEST " << name << (ok ? " PASS" : " FAIL") << " maxabsdiff=n/a(see summed error line above)\n";
    all &= ok;
  }
  return all ? 0 : 1;
}
