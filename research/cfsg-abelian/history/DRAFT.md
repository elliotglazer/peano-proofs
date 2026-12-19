# Abelian Sylow 2-subgroups

> [Historical reading of Part VI](README.md) · 18 December 2026 · Chapters 1–16 only.

**Partial manuscript · Part VI · 18 December 2026.** [TeX of the 57-page draft](abelian-sylow.tex) · [Statements by page](RESULTS.md) · [Scope](PROJECT.md) · [Earlier papers](INPUTS.md) · [Author readings](REVIEW.md) · [Computations](COMPUTATIONS.md) · [Research handoff](RESEARCH.md).

The first sixteen chapters give a reduction at two, character calculations and a direct comparison with the presentation of the first Janko group. The arguments are under review. **Theorems 1.1 and 1.2 are targets.** The case with an elementary abelian Sylow group of order eight, nonsoluble involution centralizer and field size greater than five still needs a connected proof. There is no new release verdict here.

## What is available

* [Proposition 1.3](abelian-sylow.tex#L244-L461) starts the section induction. Its [conclusion](abelian-sylow.tex#L2308-L2564) excludes the remaining higher-rank configurations. It requires no assumed catalogue result about proper sections.
* [Theorem 5.1](abelian-sylow.tex#L1050-L1325) removes the odd kernel. [Theorem 13.2](abelian-sylow.tex#L3220-L3352) removes the seven-row alternative for the trivial field character.
* [Theorem 14.1](abelian-sylow.tex#L3353-L3694) proves the order at five without invoking uniqueness. [Theorem 15.1](abelian-sylow.tex#L3695-L4085) proves a general result about modular reduction under stated matrix hypotheses. [Theorem 16.4](abelian-sylow.tex#L4086-L4355) gives the identification and the indexed witness at five.

Build the expanded source in this directory with `tectonic --untrusted abelian-sylow.tex`. With the cached bundle add `--only-cached`. The two programs in the [computation guide](COMPUTATIONS.md) reproduce the new fixed checks. The [digest list](SHA256SUMS) can be checked here by `sha256sum -c SHA256SUMS`.
