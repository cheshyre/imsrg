#include "ThreeBodyCut.hh"
#include <cmath>
#include <algorithm>
#include <map>
#include <fstream>
#include <iostream>
#include <cstdlib>

namespace
{
  double ThesisOccupation(const Orbit& o)
  {
    double n = std::abs(o.occ_nat);
    if (o.cvq == 2) return n;                      // particle
    if (o.cvq == 1) return std::max(n, 1.0 - n);   // valence
    return 1.0 - n;                                // hole (core)
  }
}

std::set<std::array<int,3>> BuildKeptTriples(ModelSpace& ms, const std::string& metric, double eps)
{
  if (metric != "occnat" and metric != "thesis" and metric != "dE")
  {
    std::cout << "ERROR: BuildKeptTriples: unknown metric " << metric << std::endl;
    std::exit(EXIT_FAILURE);
  }
  std::map<int,double> ef = ms.GetEFermi();
  const int E3max = ms.GetE3max();
  std::set<std::array<int,3>> kept;
  for (auto p : ms.orbits_3body_space_)
  {
    const Orbit& op = ms.GetOrbit(p);
    for (auto q : ms.orbits_3body_space_)
    {
      if (q < p) continue;
      const Orbit& oq = ms.GetOrbit(q);
      for (auto r : ms.orbits_3body_space_)
      {
        if (r < q) continue;
        const Orbit& orr = ms.GetOrbit(r);
        if ((2*(op.n+oq.n+orr.n)+op.l+oq.l+orr.l) > E3max) continue;
        bool keep = false;
        if (metric == "occnat")
        {
          double v = 1.0;
          for (const Orbit* o : {&op,&oq,&orr}) { double n = std::abs(o->occ_nat); v *= n*(1.0-n); }
          keep = (v >= eps);
        }
        else if (metric == "thesis")
        {
          double v = ThesisOccupation(op) * ThesisOccupation(oq) * ThesisOccupation(orr);
          keep = (v >= eps);
        }
        else // dE
        {
          double s = 0;
          for (const Orbit* o : {&op,&oq,&orr}) s += std::abs((2*o->n + o->l) - ef[o->tz2]);
          keep = (s <= eps);
        }
        if (keep) kept.insert({p,q,r});
      }
    }
  }
  return kept;
}

void WriteKeptTriples(const std::set<std::array<int,3>>& triples, const std::string& file)
{
  std::ofstream out(file);
  if (not out.good())
  {
    std::cout << "ERROR: cannot write threebody_cut_write " << file << std::endl;
    std::exit(EXIT_FAILURE);
  }
  out << "# p q r (orbit indices of the IMSRG model space, p<=q<=r)" << std::endl;
  for (auto& t : triples) out << t[0] << " " << t[1] << " " << t[2] << "\n";
}
