// Driver for m-scheme commutator tests. Arguments: key=value
//   emax=2 reference=He4 n7=true tests=comm330ss,... seed=1 [e3max=<n>] mode=ref|mscheme
//   kept_file=<path with lines "p q r"> | kept_random=<fraction> (with seed)
// mode=proj (needs kept_file or kept_random): cut storage vs projected full storage (see ProjMode below).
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
  std::cout << "SETUP emax=" << emax << " e3max=" << ms.GetE3max() << " emax_3body=" << ms.GetEMax3Body() << " mode=" << opt["mode"]
            << ((opt["mode"] == "proj" && opt["neg"] == "1") ? " NEGATIVE CONTROL" : "") << "\n";
  bool ref_mode = (opt["mode"] == "ref");
  bool proj_mode = (opt["mode"] == "proj");
  if (!ref_mode && !proj_mode && opt["mode"] != "mscheme") { std::cerr << "bad mode\n"; return 2; }

  // kept-triple list, set before the random operators are created
  std::set<std::array<int,3>> kept;
  bool have_kept = (opt.count("kept_file") || opt.count("kept_random"));
  if (proj_mode && !have_kept) { std::cerr << "mode=proj needs kept_file or kept_random\n"; return 2; }
  if (opt.count("kept_file") || opt.count("kept_random")) {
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
    if (!proj_mode) ms.SetThreeBodyKeptTriples(kept);  // proj: ms stays the full space
    std::cout << "KEPT triples=" << kept.size() << " of " << total << "\n";
  }
  if (proj_mode) {
    // Design: Xp,Yp = random X,Y on the full space with 3b elements zeroed unless bra and ket triples are kept.
    // Zf = [Xp,Yp] on the full space, projected. Xc,Yc = copies of Xp,Yp on the cut space (same e3max, kept list);
    // Zc = [Xc,Yc]. Compare 0b,1b,2b fully, 3b over kept (bra,ket) pairs via GetME_pn with orbit indices and J.
    ModelSpace ms_cut(emax, emax, ref, ref);
    if (opt.count("e3max")) ms_cut.SetE3max(std::stoi(opt["e3max"]));
    ms_cut.SetThreeBodyKeptTriples(kept);
    UnitTest ut(ms);
    ut.SetRandomSeed(seed);
    Commutator::SetUseIMSRG3(true);
    Commutator::SetUseIMSRG3N7(n7);
    arma::arma_rng::set_seed(seed);
    Operator X = ut.RandomOp(ms, 0, 0, 0, 3, -1);
    Operator Y = ut.RandomOp(ms, 0, 0, 0, 3, +1);
    ms.PreCalculateSixJ();
    ms_cut.PreCalculateSixJ();
    auto triple_kept = [&](Ket3& k) {
      std::array<int,3> t = {(int)k.p, (int)k.q, (int)k.r};
      std::sort(t.begin(), t.end());
      return kept.count(t) > 0;
    };
    auto project = [&](Operator& O) {
      size_t nch = ms.GetNumberThreeBodyChannels();
      for (size_t ch = 0; ch < nch; ch++) {
        ThreeBodyChannel& Tbc = ms.GetThreeBodyChannel(ch);
        size_t nk = Tbc.GetNumberKets();
        for (size_t ib = 0; ib < nk; ib++)
          for (size_t ik = 0; ik <= ib; ik++)
            if (!triple_kept(Tbc.GetKet(ib)) || !triple_kept(Tbc.GetKet(ik)))
              O.ThreeBody.SetME_pn_ch(ch, ch, ib, ik, 0.0);
      }
    };
    bool neg = (opt["neg"] == "1");
    Operator Xu(X), Yu(Y);  // unprojected copies, used only when neg=1
    project(X); project(Y);
    auto to_cut = [&](const Operator& A) {
      Operator C(ms_cut, 0, 0, 0, 3);
      if (A.IsHermitian()) C.SetHermitian(); else if (A.IsAntiHermitian()) C.SetAntiHermitian(); else C.SetNonHermitian();
      C.ZeroBody = A.ZeroBody;
      C.OneBody = A.OneBody;
      for (auto& it : C.TwoBody.MatEl) it.second = A.TwoBody.MatEl.at(it.first);
      C.ThreeBody.SwitchToPN_and_discard();
      size_t nch = ms_cut.GetNumberThreeBodyChannels();
      for (size_t ch = 0; ch < nch; ch++) {
        ThreeBodyChannel& Tbc = ms_cut.GetThreeBodyChannel(ch);
        size_t nk = Tbc.GetNumberKets();
        for (size_t ib = 0; ib < nk; ib++)
          for (size_t ik = 0; ik <= ib; ik++) {
            Ket3& b = Tbc.GetKet(ib); Ket3& k = Tbc.GetKet(ik);
            double v = A.ThreeBody.GetME_pn(b.Jpq, k.Jpq, Tbc.twoJ, b.p, b.q, b.r, k.p, k.q, k.r);
            C.ThreeBody.SetME_pn_ch(ch, ch, ib, ik, v);
          }
      }
      return C;
    };
    Operator Xc = to_cut(X), Yc = to_cut(Y);

    typedef void (*CommFn)(const Operator&, const Operator&, Operator&);
    std::map<std::string, CommFn> table = {
        {"comm330ss", Commutator::comm330ss}, {"comm331ss", Commutator::comm331ss},
        {"comm231ss", Commutator::comm231ss}, {"comm132ss", Commutator::comm132ss},
        {"comm232ss", Commutator::comm232ss}, {"comm223ss", Commutator::comm223ss},
        {"comm133ss", Commutator::comm133ss}};
    bool allp = true;
    std::stringstream ss2(opt["tests"]);
    std::string nm;
    while (std::getline(ss2, nm, ',')) {
      if (!table.count(nm)) { std::cout << "PROJ " << nm << " FAIL unknown-test\n"; allp = false; continue; }
      Operator Zf(Y); Zf.Erase();
      Operator Zc(Yc); Zc.Erase();
      if (neg) table[nm](Xu, Yu, Zf); else table[nm](X, Y, Zf);
      table[nm](Xc, Yc, Zc);
      project(Zf);
      double norm0 = std::abs(Zf.ZeroBody);
      double norm1 = arma::norm(Zf.OneBody, "fro");
      double s2 = 0.0;
      for (auto& it : Zf.TwoBody.MatEl) s2 += arma::accu(it.second % it.second);
      double norm2 = std::sqrt(s2);
      double d0 = std::abs(Zf.ZeroBody - Zc.ZeroBody);
      double d1 = arma::abs(Zf.OneBody - Zc.OneBody).max();
      double d2 = 0.0;
      for (auto& it : Zf.TwoBody.MatEl) {
        const arma::mat& other = Zc.TwoBody.MatEl.at(it.first);
        if (it.second.n_elem > 0) d2 = std::max(d2, (double)arma::abs(it.second - other).max());
      }
      double d3 = 0.0, s3 = 0.0;
      size_t n3 = 0;
      size_t nch = ms_cut.GetNumberThreeBodyChannels();
      for (size_t ch = 0; ch < nch; ch++) {
        ThreeBodyChannel& Tbc = ms_cut.GetThreeBodyChannel(ch);
        size_t nk = Tbc.GetNumberKets();
        for (size_t ib = 0; ib < nk; ib++)
          for (size_t ik = 0; ik <= ib; ik++) {
            Ket3& b = Tbc.GetKet(ib); Ket3& k = Tbc.GetKet(ik);
            double vf = Zf.ThreeBody.GetME_pn(b.Jpq, k.Jpq, Tbc.twoJ, b.p, b.q, b.r, k.p, k.q, k.r);
            double vc = Zc.ThreeBody.GetME_pn_ch(ch, ch, ib, ik);
            d3 = std::max(d3, std::abs(vf - vc));
            s3 += vf * vf;
            ++n3;
          }
      }
      double norm3 = std::sqrt(s3);
      bool ok = d0 < 1e-10 * (1.0 + norm0) && d1 < 1e-10 * (1.0 + norm1) && d2 < 1e-10 * (1.0 + norm2) &&
                d3 < 1e-10 * (1.0 + norm3);
      bool trivial = (norm0 == 0.0 && norm1 == 0.0 && norm2 == 0.0 && norm3 == 0.0);
      std::cout << "PROJ " << nm << " d0=" << d0 << " d1=" << d1 << " d2=" << d2 << " d3=" << d3
                << " norm0=" << norm0 << " norm1=" << norm1 << " norm2=" << norm2
                << " norm3=" << norm3 << " n3kept=" << n3 << (ok ? " PASS" : " FAIL") << (trivial ? " TRIVIAL" : "") << "\n";
      allp &= ok;
    }
    return allp ? 0 : 1;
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
