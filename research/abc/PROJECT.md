# Rational abc in Peano arithmetic

## Objective and representations

The classical target is the **uniform** first-order assertion
\[
 \forall n\ \exists K>0\ \forall a,b>0\quad
  (a,b)=1\ \Longrightarrow\
  (a+b)^{n+1}\le K^{n+1}\operatorname{rad}(ab(a+b))^{n+2}.
\]
Here \(n\) ranges over all natural numbers including zero, \(K\) is an integer, \((a,b)\) denotes the gcd, and \(\operatorname{rad}(m)=\prod_{p\mid m}p\) counts each rational prime once. Equivalently use arbitrary positive rational loss \(\epsilon\) in the exponent \(1+\epsilon\) and clear its denominator. This project concerns positive integer triples over \(\mathbb Q\).

Write \(T_0(x)=x\), \(T_{j+1}(x)=2^{T_j(x)}\). The constructive goal is a primitive recursive \(K(n)\) and the stronger inequality with \(\max\{K(n)^{n+1},\operatorname{rad}^{n+2}\}\) on the right. The first working budget is \(K(n)=T_6(10^{15}(n+2))\). We investigate economies in the number of levels as well. The comparison benchmark in [the Alpöge archive](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/statements/AbcInequalityRationals.lean) is the product bound with \(K(n)=T_3(12n+90)\). A result at a larger budget does not establish that benchmark.

Positive integers are in the first-order language with primitive recursive abbreviations. The radical and all arithmetic predicates in these conclusions use integer arithmetic. A capped comparison may stop as soon as the right side reaches the left. When capping the base-two tower at \(a+b\), reaching the cap at any level suffices because \(2^u\ge u\). Proofs must cover the full parameter range, including parameters in nonstandard models. Rational linear algebra, coded finite fields, real error bounds and limits are intermediate constructions. No estimate at finitely many test triples could verify this uniform assertion.

## Evidence and destination

The manuscript is `abc.tex` with a print version `abc.pdf`. Its sources concatenate according to `combine.py`. The project is governed by [Protocol A of 16 December 2026](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). Research and source maps, including alternate routes, live in `notes/`. Author checks and optional diagnostics live in `checks/`. The handoff and ledgers are indexed by `RESEARCH.md`, `VERIFICATION.md` and `FINDINGS.md`. No essential computation is planned. The design uses arithmetic arguments from the linked Peano articles as internal lemmas on their stated domains. It reproves every required input drawn from preprints or software. No additional axiom, number-theoretic conjecture or software acceptance test is intended.

The destination for a completed release is [Peano proofs](https://github.com/elliotglazer/peano-proofs), with existing visibility and earlier tags intact. Distribute original research material, records, commands and pinned links. Omit working caches, personal correspondence, private material and unauthorized third-party texts. This scope agreement by itself certifies no assertion. The tagged manuscript and final ledger determine the actual claims and verification status.

## R29 · 17 December 2026

The v1.25.0 scope is the bound in [assembly 02](drafts/assembled-02/abc.tex), with \(N=n+2\ge2\) and \(K(N)=T_5(10^7N)\) in Theorem 1.1. This improves the initial six-level working goal above. The maximum form gives the multiplicative form since both factors there are at least one. For arbitrary \(u,v\ge1\) the intended additional conclusion returns two integers whose ratio is the \(v\)-th power of the least multiplicative constant for loss \(u/v\), with a maximizing triple. A closed bound at loss \(1/4\) and a bound on the height of primitive positive Fermat solutions of exponent at least five are included. The proof has no conditional hypothesis beyond the stated integer assumptions and takes the linked internal arguments in [ABC-I01–02](checks/inputs.md) as prior parts of this project's mathematical proof. The smaller three-level numerical specification remains outside this release.

For this release the [manuscript](../../releases/v1.25.0/abc.tex) and [PDF](../../releases/v1.25.0/abc.pdf) are in the versioned releases directory. The modular originals are in [modules](modules/). The [checks](checks/) include the two standalone diagnostics. [The research handoff](RESEARCH.md), [findings](FINDINGS.md) and [inventory](VERIFICATION.md) identify all retained versions and the scope of the verification.
