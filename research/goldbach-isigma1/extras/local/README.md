# Cyclotomic witnesses at one target

17 December 2026. This folder accompanies both versions of *Ternary Goldbach from the extended Riemann hypothesis with $\Sigma_1$ induction*. The principal files have different roles.

* [The first article](../../article/goldbach-isigma1.tex) is A. Its [original analytic evidence](../../grid/README.md) remains applicable to the common proofs. [The second article](../../v2/goldbach-isigma1.tex) is B. Its [primitive component](primitive-v2.tex) is assembled with [the paired gamma argument](../range/gamma.tex) inserted in the marked slot, then [the Fourier calculation](../range/large.tex). [TG-L09–18](checks/v2.md) check that assembly, all the new analytic and Fourier comparisons, the arithmetic return and the connection with the three-row cover.
* [Finite bounds on the cyclotomic records for ternary Goldbach](local.pdf) ([TeX](local.tex)) is an optional paper supplement. It bounds the search for an accepted record at a failed target $n$. Let $\ell$ be the least integer with $2^\ell\ge n$. In Corollary 4.1 it suffices at an odd $n\ge2^{38}$ to exclude bounded records at $200d^2\le729n$, with $d(T+2b)<(5/2)\sqrt n\,\ell$ and $a-2b>1/2+1/(5\ell)$. Here $a+iT$ is the center, $b$ the radius, and the exact integer restrictions are (1.1), (1.2) and (4.1). The proof uses no estimate for the separation of distinct zeros. The sizes guarantee finite enumeration in arithmetic. They remain impractical for direct evaluation.
* [The mathematical record, TG-L02–07, L20–21](checks/local.md), covers that supplement, including the upper edge of the strip, simultaneous choices at a variable degree, the comparison of the exact polynomial and its two tails, the accepted input format, and the extra count estimates. [A further check](../cross/review.md) tests the same bounds. Both articles use the original numerical premise and can be read independently of these refinements.
* [TG-L08](notes/four.md) improves B's coefficient in the lower bound on the number of ordered representations from six to four by a finite signed sum estimate and a different cut between two minor regimes. [TG-L19](notes/two.md) goes further to $2R(n)\ell^3>n^2$ with no change of the hypothesis, using the even and odd gamma derivatives and the smaller maximum weight of a single triple. Both arguments also apply under the narrower finite exclusion in Corollary 4.1.

The results are implications in $I\Sigma_1$ from explicit numerical hypotheses. They neither assume nor establish the proposed proof of the full arithmetic extended Riemann hypothesis. The implication in each case works with just the indicated conductors. The proofs are paper arguments with author checks under Protocol A.

## Development record

The [original working note TG-L01](notes/first.md) identifies two obstacles to a finite restriction. The disk in the count expands with requested precision, and the initial Taylor coefficient at a zero need not have a known lower bound. The resolutions are the positive contribution of every zero in the real-part comparison and a choice among finitely many small radii avoiding ties of substantial coefficients. A separate polynomial argument with the ideals of rational integers controls the right edge. The note has SHA-256 `f5d5b51133933b1af93b4bbdc3fa810eed57e3bc245e238d11e8dfbd9ce4ac20` after adjusting its relative article link for the handoff. Its earlier link-only version had SHA-256 `9ff4a0daa31cd56235717170e98c6970d1bb1550d135b7c1513ce9ca49a54c65`.

These are working versions. The partial text and the two intermediate article components are not standalone papers.

| Source | Mathematical stage | SHA-256 |
|---|---|---|
| [01](drafts/01-wave.tex) | Wave bounds on both rows, before bounding the input | `8dce392d9027724f9ea750e8a135c5e032a08457d235b0ca15784291e5ceee97` |
| [02](drafts/02-bounds.tex) | First complete bounded-witness argument | `34c13757b623f860df1bd79bd6a2f8db09f62b745616b4e9682cac8e25f36cc2` |
| [03](drafts/03-primitive-v2.tex) | Paired primitive component for B under original exclusion | `fdd1c0b964a9947b53b783465fc2e1bb8bedecd3768bad63d017f9ee2d1753a7` |
| [04](drafts/04-primitive-v2.tex) | The inserted version, explicitly using zeros of $F_\chi$ | `6bf3e84985119e5400f758dfd36af998babbf6adb4bdd0b97e8cbadc3f683a88` |
| [05](drafts/05-explicit.tex) | Explicit bound for the paired-integer code and precision calculations | `45b2d70b6a34c4ce88f898276caaeec1d4b8d12a4f1e33d50adcc4efc5525415` |
| [06](drafts/06-second.tex) | Count consequence for B at the original strip width | `fcb88c5d678fa42fecb8ffaeaea82ec9a7cf35315669429c3d4831e97772c047` |
| [07](drafts/07-strip.tex) | Wider allowed zero strip, smaller heights and conductors | `d54fb2fcc2a92fe0799702f7325cdc20d9195082ff8a305e7b8a0056b5936974` |
| [Final supplement](local.tex) | Explicitly excludes trailing zeros in the input polynomial list | `e7efc750dba245f7738d1ffaaa38befcb0b279ecdb2f697961c4bc7b92210ee1` |

## Reproduction

Run `tectonic --keep-logs local.tex` here to compile the supplement. The reviewed [eight-page PDF](local.pdf) was produced with Tectonic 0.17.0 and its cached resources, with no unresolved references or overfull lines. Its SHA-256 is `c33c379289c5278606fc60214dda3cd32d015e12d253feb54036f76ab44dfdf7`. Recompilation can change PDF metadata. For B, the assembly instructions and input digests are in [TG-L09](checks/v2.md).

Run `python3 -I -B checks/scalars.py` and `python3 -I -B checks/cutoff.py` to reproduce [the scalar output](checks/scalars.out) and [the cutoff output](checks/cutoff.out). Both use only the Python standard library. [TG-L20](checks/local.md) gives the versions, file hashes and negative controls. [TG-L17–18](checks/v2.md) cover the other replays and the precise limits of the computations. No proof of an infinite-range inequality is inferred from a sample of numerical examples.

