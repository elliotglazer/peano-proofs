# Weighted legal pairs and phase tests

17 December 2026 UTC. The [project record](PROJECT.md) specifies the preliminary goals for this part of R38. The final local manuscripts are [weighted.tex](weighted.tex), SHA-256 `06029777602b289b01caa88a670a3aba6107c2d07864a632ddb3f35074e2d7ea`, and [inverse.tex](inverse.tex), SHA-256 `46b70a896611fa4dd15d3ec7f000e82fa6315609497f88f53424696a3bc4a5e3`. They use the joint notation and preamble.

The first establishes a rational law of balanced sign tables whose expected product is close to the extremal Walsh value at *every* legal pair. For each realized table the uniform tests include all phases through a positive multiple of the number of bits divided by $(\log n)^{1/(d-1)}$. Except in the fully symmetric square the product value is exact for two ranges of linear degree, with an optimal length for a symmetric uniform list. The second gives one rational distribution on allowed sizes forcing a phase test in the symmetric square for any fixed positive fraction of the number of bits as degree. It allows an arbitrary lower size cutoff and fixed divisibility. The weights work for all bounded real functions simultaneously.

## Research trail and checks

* [Random supports](notes/random.md) records the failure of uniform-cube deletion at fixed exteriors, the dyadic comparison and randomized balancing.
* [Locked supports](notes/locked.md) records the invariant label, the role of actual coordinate slices, and the divisibility and list-length problem.
* [Projection and interpolation](notes/inverse.md) records the sparse Walsh route, the mixed-root obstacle and the grouped rectangle solution.
* [Proof ledger](ledger.md) identifies exact hypotheses, source locations, arithmetic transfers, issues, responses and subsequent checks. [Diagnostic instructions](checks/diagnostics.md) give the run commands. [The local manifest](SHA256SUMS) and [the external input manifest](checks/inputs.sha256) bind the files. The latter uses relative paths from this directory.

## Preserved versions

| Manuscript | Role in the verification |
| --- | --- |
| [Weighted 01](drafts/01-weighted.tex) | Random orbit positions, common threshold, initial invariant construction |
| [Weighted 02](drafts/02-weighted.tex) | Named interpolation bound for the phase degree |
| [Weighted 03](drafts/03-weighted.tex) | Minimal uniform list via a subfield |
| [Weighted 04](drafts/04-weighted.tex) | Site sampler and raw-coordinate fibers, incorporated in [joint draft 02](../phase-root/drafts/02/pairs.tex) |
| [Weighted 05](drafts/05-weighted.tex) | Simultaneous tests at the same list length, matches the current local source |
| [Inverse 01](drafts/01-inverse.tex) | Earlier method from sparse binary masks, weaker conclusion |
| [Inverse 02](drafts/02-inverse.tex) | Arbitrary divisibility, physical rectangle interpolation and common distribution, matches the current local source |

Review in this folder concerns the sources just named. The article's compilation and publication record is maintained with the full assembly. The scripts use finite examples and source identities as diagnostics only. No externally announced theorem or software return value supplies a missing mathematical premise.
