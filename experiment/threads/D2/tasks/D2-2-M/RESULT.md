Partly done: `threebody_projection=true` is implemented and committed (3843f0d) and its build job 63362166 is submitted, but nothing was compiled or tested here, so the code is not verified to build.

Task D2-2-M. Done check: pass (git log shows 3843f0d; nat.py jobs lists nat-D2-build-3843f0d, PENDING).

| What | Value | Kind | Source file |
|---|---|---|---|
| Commit | 3843f0d (on top of 74be6995, merge 84fcdc44 of D2.kept) | measured | git log in agents/proj |
| Build dir | /pscratch/sd/h/heinzm/nat-study/builds/3843f0d | measured | nat.py build output |
| Build job | 63362166 nat-D2-build-3843f0d PENDING | measured | nat.py jobs --thread D2 |
| Parameter | `threebody_projection=true` (default false); requires `threebody_cut` != none (error otherwise); list built by the same occnat/thesis/dE/file code, stored via ModelSpace::SetThreeBodyProjectionTriples, Setup3bKets not called (full storage) | measured | src/Parameters.hh, src/imsrg++.cc (apply_threebody_cut) |
| Startup line | `THREEBODY_PROJECTION triples=<n> of <total>` (total = all p<=q<=r passing E3max) | measured | src/imsrg++.cc print_projection |
| Projection set API | ModelSpace::threebody_projection_triples_, use_threebody_projection_, IsTripleProjected(p,q,r) (true if inactive) | measured | src/ModelSpace.hh/.cc |
| Zeroing routine | ThreeBodyStorage_pn::ProjectOntoKept (pn storage only; base class version calls NotImplemented), via ThreeBodyME::ProjectOntoKept and Operator::ProjectThreeBody (no-op if inactive or particle_rank<3) | measured | src/ThreeBodyStorage_pn.cc, ThreeBodyME.cc, Operator.cc |

Call sites (agents/proj, all no-ops unless projection is active):
- H at start: src/imsrg++.cc:1082 (before `IMSRGSolver imsrgsolver(HNO)`, only if IMSRG3).
- Commutator output: src/Commutator.cc:449 (`Z.ProjectThreeBody()` at end of CommutatorScalarScalar, after Symmetrize, before return).
- Eta: src/IMSRGSolver.cc:237 (UpdateEta), 247, 304 (Solve_magnus_euler), 325 (Solve_magnus_backoff), 440, 484 (Solve_magnus_modified_euler); each directly after `generator.Update(FlowingOps[0],Eta)`.
- Omega after each BCH update: src/IMSRGSolver.cc:287 (magnus_euler), 377 (magnus_backoff), 470 (magnus_modified_euler); each after `Omega.back() = Commutator::BCH_Product(...)`. The three Magnus solvers each have their own Omega update, so projection is in three places.
- Not covered: Solve_flow_RK4 and ODE solvers, other commutator types (tensor), Omega assignments from file/GatherOmega.

Jobs submitted: 63362166 (nat-D2-build-3843f0d). A first build 63362154 (74be699, startup line printed kets3 instead of the triple total) was cancelled with nat.py cancel before it ran.
Files written: this file; code in agents/proj (commits 74be6995, 3843f0d).

Not done or not verified: compilation and any run; whether elements of absent kets read as zero is irrelevant here (storage is full); the pn-only restriction was not tested.

Notes: ModelSpace copy/move constructors and assignment copy the two new members. In-commutator cuts are untouched.

Next: when the CHECK file of build 3843f0d shows success, run check 2 (projection vs storage cut) with OccNat3Cut=-1 dE3max=99 and compare.
