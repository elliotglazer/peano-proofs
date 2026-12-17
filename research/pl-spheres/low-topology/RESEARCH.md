# Topology review of the PL sphere test through dimension four

17 December 2026. This directory is a scoped review supplement for the proposed paper proof in first-order Peano arithmetic. It contains the original review notes and two new diagnostic programs. It makes no independent release claim.

**Verdict.** No unresolved topological objection was found in the specified A4 and core 04 scope. The review prompted a simpler geometric model for the saddle bridge. It also supplied a separate exhaustive check of the small-surface counts and a direct arithmetic treatment of the descending nonball sides. The analytic estimates of the Ricci-flow and width arguments remain inputs to this reading. The four-dimensional result uses the existing linked proof. The present review does not recertify that invariant calculation, the higher-dimensional surgery argument, or the whole combined paper. No formal proof checker was used.

## LT-R1. Target and division of coverage

For the coding of [the finite predicate](../low/drafts/a4/statement.tex), $P_d$ means that for all numbers $K,w$ passing $C_d$, there exists a finite move and relabeling trace $r$ from $K$ to the boundary of the $(d+1)$-simplex. The current review concerns the range $0\le d\le4$. Its three-dimensional scope is the topology and gluing, including the arithmetic witnesses used at the interfaces.

| Location | Scope of this review |
| --- | --- |
| [LT-01–03](FINITE.md) | Predicates, direct traces for dimensions zero through two, precise direction of PL-to-trace conversion, translation of both tests at dimension four, absence of a circular use of the three-dimensional assertion |
| [LT-04–06](CHARTS.md) | Reversing the fan contraction, smoothing charts, comparison by small Lipschitz perturbations, marked rational subdivisions, effective collars and cap triangulations |
| [LT-07–11](SURGERY.md) | Separation, simple connectivity, gluing along a tree, ambient PL sphere cutting, saddle geometry, cap descent, choice and orientation of retained branches, degree-one sweepout and use of numerical indices |
| [LT-D1–04](CHECKS.md) | Independent exact finite examples, rejected alternatives, controls, programs, replay and comparison with the earlier diagnostics |

I used the linked Peano proofs v1.27.0 number argument in the roles listed in LT-02, LT-03 and LT-07. The [higher-dimensional source record](../high/VERIFICATION.md) gives the provenance of the exchange method. The argument used here includes a dimension-three specialization by elementary stellar operations. The smooth external literature motivates the chosen method in the main paper. This topological check found no step requiring import of an unpublished classification theorem. In particular the comparison, smoothing, two-sided embedded-sphere and sweepout assertions are developed within the linked arguments.

## LT-R2. Versions and corresponding findings

| Input | SHA-256 of manifest |
| --- | --- |
| [A3](../low/drafts/a3/SHA256SUMS) | `4a6e463caf3c067ac8d7e4030fb2a4d5d64588f4b8d569ce6bd3317c4c633393` |
| [Core 03](../core/drafts/03/SHA256SUMS) | `4619e2f0b9295d5809716f276e3e4b688400b479e70436ab09c6172d22b81797` |
| [A4](../low/drafts/a4/SHA256SUMS) | `bd5fed2a278bfa388ea49267f629bdb0a2bedfdc848ef52577c8d3b7071d006a` |
| [Core 04](../core/drafts/04/SHA256SUMS) | `a28bf8850a5f7bb0fa932fc3f906ec9a2ca1fe1b6ef0beddfc5d0a4367083bf8` |

The [input ledger](INPUTS.sha256) checks the complete two assemblies and their two matching core snapshots to protect the locations of the scoped reading. It also includes the exact shared [move argument](../high/moves.tex), [common statement](../high/common/statement.tex), the earlier [interface record](../low/checks/core.md), [test register](../low/checks/TESTS.md) and the earlier programs and outputs replayed here. Resolve the core prefixes of each A3 or A4 CORE.sha256 in its matching archived core directory. All matches were checked. Inventorying the assemblies does not extend the review coverage beyond LT-R1.

- **LT-F1.** In the 03 square saddle model the four endpoints travel through the four side corners at height zero. The older intrinsic side-collar interpretation is described in [PL-I07](../low/checks/core.md). To remove that corner issue, 04 replaces the square by $|x|+|y|\le4b$. [LT-08](SURGERY.md) and [LT-D3](CHECKS.md) check the exact new tracks, both color solids, their attaching disks and consumers in the horizontal splitting and cap tests. The old and new transfer digests begin `066456f7` and `6cc5e8c4`.
- **LT-F2.** A ball-complement rule with a *specified* ball cannot by itself certify that both sides of an arbitrary PL sphere are balls. LT-07 confines pruning to a one-boundary leaf. LT-08 checks the separate stronger theorem in the standard ambient sphere. LT-09 and LT-10 use this distinction in the cap descent and recovery of the old capped piece. No additional premise was needed.
- **LT-F3.** The old accurate charts may overlap. LT-10 and LT-11 restrict the actual surgery maps to the disjoint $J/10$ subcollars, with fixed support in normalized coordinates, and retain a degree-one identity patch. No assumption on the topology of the discarded branches is necessary.
- **LT-F4.** A4 replaces distance by the [D2 version](../low/drafts/d2/distance.tex), specifying a single history table, arithmetic segment witnesses and the agreement of space-time jets in common regions. The axial assertions used in LT-10 are unchanged. The extra [corollary](../low/drafts/a4/third.tex#L121-L143) and revised [title and abstract](../low/drafts/a4/three.tex) use the same trace predicate and the five-way PA disjunction checked in LT-03. The geometric proof of the distance estimate is outside this review.
- **LT-F5.** Dependent choices of successively more complicated tables could invalidate induction through a nonstandard number of cuts. LT-05, LT-06, LT-09 and LT-11 explain the fixed names, simultaneous finite sign data, numerical selection and terminating evaluations that the topology uses. In particular the volume decrement can be phrased as a minimal positive integer index on numerical witnesses.

## LT-R3. Reuse

The [local manifest](SHA256SUMS) binds the present review and the [input ledger](INPUTS.sha256). Replay the commands in [LT-D4](CHECKS.md) from this directory. For a new composite manuscript compare each consumed fragment with the pinned entries, especially the saddle coordinates, marked-side tests, strip widths, recovery of the retained component and statement of the concluding corollary. Any substantive change to those uses needs a new check. This supplement does not modify the pinned sources.
