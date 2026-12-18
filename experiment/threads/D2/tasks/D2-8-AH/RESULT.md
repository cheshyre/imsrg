Done: unit_test mode=proj now prints norm0/norm1/norm2, per-rank tolerances, TRIVIAL flag and neg=1 negative control; committed as cc3c88b, build job 63391340 and nat-D2-unit-proj2 (63391350, 10 runs) are queued, not yet run.

Task D2-8-AH. Done check: pass (`nat.py jobs --thread D2` lists nat-D2-build-cc3c88b PENDING and nat-D2-unit-proj2 PENDING; diff below).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| New commit in agents/unittest | cc3c88bb (parent 1d0d6f61) | measured | git log |
| parse_unit.py on unit-proj with build 1d0d6f6 vs data/unit-proj.csv | 43 rows each, all existing columns identical, new columns norm0,norm1,norm2 blank; only the header differs (3 added names) | measured | /tmp/up.csv vs data/unit-proj.csv |
| Build job / run job | 63391340 / 63391350 (--after 63391340) | measured | nat.py jobs |

Diff of the PROJ output code (full diff: git -C agents/unittest show cc3c88bb):

```
-  std::cout << "SETUP ... << " mode=" << opt["mode"] << "\n";
+  std::cout << "SETUP ... << " mode=" << opt["mode"]
+            << ((opt["mode"] == "proj" && opt["neg"] == "1") ? " NEGATIVE CONTROL" : "") << "\n";
+    bool neg = (opt["neg"] == "1");
+    Operator Xu(X), Yu(Y);  // unprojected copies, used only when neg=1
     project(X); project(Y);
-      table[nm](X, Y, Zf);
+      if (neg) table[nm](Xu, Yu, Zf); else table[nm](X, Y, Zf);
+      double norm0 = std::abs(Zf.ZeroBody);
+      double norm1 = arma::norm(Zf.OneBody, "fro");
+      double s2 = 0.0;
+      for (auto& it : Zf.TwoBody.MatEl) s2 += arma::accu(it.second % it.second);
+      double norm2 = std::sqrt(s2);
-      double tol = 1e-10 * (1.0 + norm3);
-      bool ok = d0 < tol && d1 < tol && d2 < tol && d3 < tol;
+      bool ok = d0 < 1e-10 * (1.0 + norm0) && d1 < 1e-10 * (1.0 + norm1) && d2 < 1e-10 * (1.0 + norm2) &&
+                d3 < 1e-10 * (1.0 + norm3);
+      bool trivial = (norm0 == 0.0 && norm1 == 0.0 && norm2 == 0.0 && norm3 == 0.0);
-                << " norm3=" << norm3 << " n3kept=" << n3 << (ok ? " PASS" : " FAIL") << "\n";
+                << " norm0=" << norm0 << " norm1=" << norm1 << " norm2=" << norm2
+                << " norm3=" << norm3 << " n3kept=" << n3 << (ok ? " PASS" : " FAIL") << (trivial ? " TRIVIAL" : "") << "\n";
```

Jobs submitted: 63391340 nat-D2-build-cc3c88b; 63391350 nat-D2-unit-proj2 (00:30:00, shared, 8 cpus).
Files written: agents/unittest/src/unit_test.cc (committed), lead experiment/threads/D2/tools/parse_unit.py (uncommitted), runs/D2/unit-proj2/run_unit.sh, this file.

Not done or not verified: nothing compiled or run here; the new code is not verified to compile until the build finishes (check builds/cc3c88b/CHECK). Neg-control expectations (FAIL for 3-body-input commutators, PASS for comm223ss) not yet observed. Binary path builds/cc3c88b/libsci-zen3/unit_test is assumed from the unit-proj layout.

Notes: parse_unit.py writes a trailing TRIVIAL as result PASS-TRIVIAL / FAIL-TRIVIAL (documented in its docstring). run_unit.sh puts reference=He4 before the run's own arguments so p_O16_e2E6_k50 overrides it.

Next: when unit-proj2 completes, run parse_unit.py on it with build cc3c88b and check norm columns are nonzero for each commutator and the neg run fails as expected.
