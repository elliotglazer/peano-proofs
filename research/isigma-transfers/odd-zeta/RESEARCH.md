# Research handoff for odd zeta values and $\pi$

19 December 2026 UTC · Edition `odd-zeta-isigma1-v1.0.0`

[Proof](Z.tex) · [Edition and verification record](EDITION.md) · [Project guide](../RESEARCH.md) · [Project brief](../PROJECT.md)

## Problem and scope

For an arbitrary finite initial list $\pi,\zeta(3),\ldots,\zeta(2k+1)$ the input polynomial may have any degree and integer coefficients. The coding also admits $k=0$, a nonzero constant and repetitions that cancel. The task is a **single** $I\Sigma_1$ proof of a rational nonvanishing test at a prescribed precision. [The exact problem](Z.tex#L11-L97) uses $M=2^{10K^2}$ summands per coordinate, $K=2^R$ and the coefficient-dependent height $H$. It yields the ordinary lower bound $2^{-3K^2-1}$ strictly. There are two routes to the test.

1. For $X=\max\{10F_2(6),H\}$ the explicit $R=F_9(X)$ retains the earlier PA scale on every valid input.
2. For some unspecified standard $b\ge1$ one can instead take any $X\ge\max\{b,H\}$ and $R\ge F_8^{[b]}(X)$. The compactness proof does not give a numeral for $b$.

This guide covers the first transfer edition and its earlier drafts. The public PA development, its separate coefficient and tower estimates, and its archive are described in the [earlier research handoff](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/odd-zeta/READING.md). Those other estimates have no new weak-arithmetic claim here.

## Reading and recovery order

All article sources below are project proofs. Their public revision is `6edd00c8bd8b5f804e899241593ad09293353378` in Peano Proofs. [The edition table](EDITION.md#inputs-and-qualifications) gives the hashes and pinned reading copies. [The application record](Z-record.md) preserves the first closing reading and the historical references. The citations in the [bibliography](Z-bib.tex) use the v1.28.0 public texts.

**1. Initial study.** [FEASIBILITY.md](FEASIBILITY.md) preserves the original study. The working copy `Z/feasibility.md` had identical bytes and is stored once. The starting point was [O, Theorem 1.1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/oddzeta.tex#L113-L174). The [old uniformity analysis](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/odd-zeta/proof/checks/uniformity.md) allows arguments using PA-definable sets. Keeping the algorithms primitive recursive alone does not restrict the induction in proofs of their correctness. [E, Proposition 2.1 and Appendix A](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L16190-L16388) and [S, §2](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/schanuel-isigma1.tex#L237-L250) give the alternative of prescribed simultaneous tests in $\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ followed by first-order conservation. The first study considered compactness with an unknown input floor. [Z-notes §I](Z-notes.md) instead makes the count of $F_8$ iterates an independent variable. This gives the second theorem. The explicit first theorem needs the ordinary calibrated estimate when $X$ is standard.

**2. Constructing the transfer.** [Z-notes.md](Z-notes.md) contains the original working proofs, adverse examples and superseded cutoff. The first study had proposed a combined ordered-frame construction. It would require a separate argument controlling its components at every internal size. The finite shift group in §II and [Z 321–441](Z.tex#L321-L441) replaces that step. Substitute the two permutation differences in the group algebra over $\mathbb F_2$. Reducing coefficients retains every group basis vector, including the full $2^q$ increments. The high word truncation is allowed to exceed the outer cut because it is used only on central fibers. Taking a pointed map to each radical label lets one connecting word after conjugation transport the entire list. A single pointed target would not justify the centered moments. The original path tests distinguish the signs and the arrival convention. The small circle estimate in the feasibility study missed the returning offset and the separate tails. Use the larger bound in [Z-notes §V](Z-notes.md) and [Z 291–315](Z.tex#L291-L315).

The second new calculation in [Z-notes §III](Z-notes.md) uses $t=\log(1+s^2)/\log(1+s)$ itself as the uniformizer. On this chart all designated slots are whole word spaces. Truncate each selected input once. Add one divisibility list for its remainder. The identity $\Delta^m y=0$ forces the remainder to vanish to order $D_0+1$. The commutator argument acts on the original multiples throughout. A common augmentation identifies the scalars across copies. Without it one might obtain a separate scalar for each monomial. [P §10](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/schanuel.tex#L14056-L14091) and [S §19](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/schanuel-isigma1.tex#L14648-L14900) explain the admissible operations and finite tests. The [earlier shift obstruction](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/odd-zeta/bounds/checks/ledger.md#L50-L55) rules out assigning the unshifted line to the physical tensor. The proof uses $1-d$ through $m-d$ before removing the common twist.

**3. Drafts and first author reading.** All these transfer records are from 19 December 2026 UTC. For any revision named below the paper directory relative to the research archive root is `research/isigma-transfers/odd-zeta/`.

* `d8b5db9de8e1a41fdd718585dd68280c3760ac00` preserves an earlier Z.tex with SHA-256 `8d6e6f2e9b911acb5a95747d8ccbf4b83007156ff195b07bd63c672ae0c1eb8c`.
* [Z-record.md](Z-record.md#findings-and-closing-reading) identifies a first complete draft by SHA-256 `46342251ca6836b3a062ab0fa145210df0748d37dcd1f41c647e32f8bc9b20ec`. Its bytes have not been identified in the two archived copies listed here. This is a gap in draft coverage. The text is not reconstructed from its hash and no checked result depends on a missing draft.
* `0edd90f95f5d3c9b582be00ca9c4c1b9f97ed9a9` preserves the assembled reading copy and its PDF. The proof there has SHA-256 `c811c1391708b5c1d1a11843f54cba673d106d79132d442b0d5b63ccbb35f407`. Z01–11 and ZF01–06 in the first author record refer to that text. The following checks also name this earlier hash. Their line numbers can be reproduced by opening that revision at the same path.

**4. Internal checks and revision.** The [specialist folder](Review/) retains the actual derivations and both sets of proposed insertions. Original scopes are unchanged. Consult [the edition record](EDITION.md#checked-texts) for all digests and [the findings](EDITION.md#findings-and-editorial-decisions) for exact dispositions.

* [Markings](Review/markings.md) and [the proposed proof](Review/markings.tex) check the signs, compatibility with the conjugate coverings, integral image and reduction. If only the even winding powers were discarded, $(\log x)^3$ would pass both Betti tests for $n=5$ and still contribute a nonzero upper term. The final restriction kills all $j\ge2$ through $m$ together with $j=0$. The exact diagonal basis and the two precision allowances now appear in [Z 548–646](Z.tex#L548-L646).
* [Sampling](Review/sampling.md) and [the proposed insertions](Review/sampling.tex) check the order of choices, the finite difference proof and the central maps. The line $(s,1)$ projected to the first coordinate illustrates why specialization must precede projection. Even after specialization the first output may miss vectors. [Z 1222–1255](Z.tex#L1222-L1255) uses the triple with an independent last summand to give the full lattice at the low steps and the right reference flag. [Z 1662–1680](Z.tex#L1662-L1680) includes the scalar wire in the transported graph kernels.
* [Comparison](Review/comparison.md) checks both disk estimates, the completion objection and the measurement rules. A regular frame for each step still needs a single nested adaptation. [Z 1520–1565](Z.tex#L1520-L1565) lifts orthonormal vectors at the center with the pivot selectors for their own steps and bounds signed elimination by the leading block inverses. The localized Maxwell calculation and the upper estimate by clamping at completion follow the [induction corrections](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/verification/induction.md#L54-L68). The exact global identity in [M](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/maxwell-pa.tex#L46-L55) is available for the ordinary argument.
* [Numerics](Review/numerics.md) checks the collected code, both hierarchy levels, the old numerical budgets, the row selection, both real copies of the index cost and the rational error. The edited text incorporates its common denominator, a finite tail calculation and an explicit comparison with $2^{2^{37}}$. It retains the original thresholds.

**5. Current text.** The master [odd-zeta.tex](odd-zeta.tex) includes [Z.tex](Z.tex) and [Z-bib.tex](Z-bib.tex). Its [PDF](odd-zeta.pdf) is a build artifact. The post-edit proof hash is `d6858fd8425d2bfa281cceb1c23f3b0373ddbb817a751b3020fa03e6b3dfe8f5`. The [edition record](EDITION.md#verification-after-revision) verifies the assembled statements, imports and affected consumers at this hash. The study, working argument, author ledger, four reviews and three article sources have distinct roles. No original note has been replaced with a retrospective reconstruction.

## How to reproduce and continue

From this directory the production command is `tectonic --untrusted --only-cached odd-zeta.tex` with a populated bundle, as described in the [project checks](../CHECKS.md). The reading-copy procedure used Tectonic 0.17.0+20260731 and Latin Modern Math. Refer to the production record for the final build. Preserve old copies and compare line numbers within the indicated revisions. To compare source bytes from a checkout with CRLF conversion use `hashlib.sha256(path.read_bytes().replace(b'\r\n', b'\n')).hexdigest()` on each file. The [source register](EDITION.md#checked-texts) binds both the inputs and the retained notes.

For a fresh mathematical check work through [A1–A8](EDITION.md#verification-after-revision), keeping the following dependencies in order.

1. Verify the denominator after grouping. At standard $X$ use only the canonical collected list. A padded input and its original computation trace may still be nonstandard.
2. Reconstruct the two-letter period comparison, then the action and integral lattice before any reduction. Use the top level with the sum of Smith allowances. A short final grade can kill every ambient coordinate. Start the determinant estimate with the integer lift from width $w$, multiply by the lattice basis, and truncate the Smith valuations at the actual grade width.
3. Use the full two-ended tensor tests. The multiplicative-template statement of S alone does not cover this tensor. Reserve the graph, shifts, finite groups and both arithmetic subquotients, including every row-grade instruction. Take all lifts of each packet. The analytic comparison uses the small covers, then [S Lemma 22.1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/schanuel-isigma1.tex#L16242-L16282) at multiplicity one. A fresh embedding choice for each grade would destroy the joint-kernel argument.
4. Sum on the common source and estimate at the destinations. The change in the measured active line occurs only after selection. Keep $K^{-D_*}I_0$ in the covolume. The final adverse term is bounded by $64dq_*$ plus negligible error against $10^4dq_*$.
5. Finish the large-input exclusion before separating the two statements. An effective value for the fixed count would require quantitative bounds for the transfer or an explicit proof search with a verified proof. The finite reserve in O concerns the separate explicit $F_9$ statement. The coefficient-sensitive supplements, practical runtime and formalization remain open directions for this study.

## Small exact checks

These are reproducible editorial examples for the revised integral proof and finite test. They have no logical role in the general proof. Copy the next Python block, with one final LF, to `check.py` in a scratch directory and run `python -B -X utf8 check.py` with assertions enabled. The run on CPython 3.12.16 returned `3.12.16 2078 passed`. The block has SHA-256 `3c1a243af6e6f5284f4d9679b4ff828909e26bb44ab39e09fc45fcec284b157b` and uses only the standard library.

The winding matrix is computed by finite differences for $1\le m\le16$. The code checks the factorial divisors and the image of $L_m\log x$. With $L=L_{11}$, all $0\le k\le4$, $0\le d\le15$ give 2,078 weighted monomials counted with their parameter choices. These are small algebraic specializations of the formulas. They do not use the large value of $m$ prescribed for the theorem. For each monomial take the gcd of the actual contributing generator coefficients. Independently compute $e_j$ from the alternatives of no second choice or a last choice of weight $n$, which changes $e_{j-n}$ to $e_{j-n}-1$. As a negative control replacing `e[j-n]-1` with `e[j-n]` causes the equality test against the gcd table to raise `AssertionError`. Already at $k=1,d=3$ the output $T^3$ from the single pair has exponent two. The altered recurrence predicts three.

The remaining tests exhibit failure of injectivity modulo two and distinguish the corrected arrival shift at width 32 from its reversed sign and departure-index alternatives, as in [Z-notes §V](Z-notes.md). They check the common denominator and finite differences for $0\le k\le3$, $1\le M\le9$. The latter are checks on the rational formulas at small truncations. No explicit tower was evaluated.

```python
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd, lcm, prod
import sys

assert __debug__

def weight(J, r):
    return sum(n * a for n, a in zip(J, r))

def monomials(J, d):
    for b in product(*(range(d // n + 1) for n in J)):
        for i in range(d - weight(J, b) + 1):
            yield i, b

def quotient(J, d):
    # Group all contributing tensor generators by output monomial.
    image = defaultdict(int)
    for a, b in monomials(J, d):
        for r in product(*(range(j + 1) for j in b)):
            v = a + weight(J, r), tuple(x-y for x, y in zip(b, r))
            image[v] = gcd(image[v], L ** (d+a-sum(r)))
    e = []
    for j in range(d + 1):
        e.append(min([d+j] + [e[j-n]-1 for n in J if n <= j]))
        assert 0 <= e[-1] <= 2*d
    assert image == {(i, b): L ** e[i] for i, b in monomials(J, d)}
    return len(image)

def winding(j, i):
    return sum((-1)**(i-t)*comb(i,t)*t**j for t in range(i+1))

for m in range(1, 17):
    L = lcm(*range(1, m+1))
    for j in range(m+1):
        row = [winding(j, i) for i in range(m+1)]
        assert row[j] == factorial(j) and not any(row[j+1:])
        assert all(x % factorial(i) == 0 for i, x in enumerate(row))
        assert sum(row[i]*(-1)**(i-1)*(L//i) for i in range(1, m+1)) == L*(j==1)
    assert (L & -L) == 1 << (m.bit_length()-1)

L = lcm(*range(1, 12))
count = sum(quotient(tuple(range(3, 2*k+2, 2)), d)
            for k in range(5) for d in range(16))
assert len({(x*L) % 2 for x in range(2)}) == 1  # reduction loses rank
def p(j):
    return (-2*j-1)**3
assert (p(31)%32, p(0)%32) == (1, 31)
assert ((p(29)-p(0))%32, (p(0)-p(29))%32, (p(30)-p(1))%32) == (30, 2, 22)
assert count == 2078
for k, M in product(range(4), range(1, 10)):
    J = range(3, 2*k+2, 2)
    C = factorial(M)**(k*(k+2))*prod(2*i+1 for i in range(M))
    a = 4*sum(Q((-1)**i, 2*i+1) for i in range(M))
    coords = [a] + [sum(Q(1, i**n) for i in range(1, M+1)) for n in J]
    assert all((C*z).denominator == 1 for z in coords)
    for n, j in product(J, range(2, M+1)):
        assert Q(1, (j-1)**(n-1))-Q(1, j**(n-1)) >= Q(n-1, j**n)
print(sys.version.split()[0], count, "passed")
```

## Intermediate sampling texts

For provenance, two in-progress fragments of the sampling check are superseded by the complete originals linked above. The 60-line working note had SHA-256 `0c10257296cf5cebaab7207da457dfc031a1e5cd59e9b1f0d9e49a40a3b5cd06`. Its contents can be recovered from [the completed note](Review/sampling.md) through line 60 by shortening `$s_0=2P'+1$ layers including empty steps` to `$s_0$ layers` on line 26 and removing the three sentences beginning with “Here $p$ is literal slot projection” through “after clearing denominators” on line 60. The working TeX fragment had SHA-256 `4e262584ec43de38c6350c3794c2dec0123ceffa99310872b63f9f3f5b9a2818`. To recover it, replace lines 20–22 of [the completed fragment](Review/sampling.tex) by the following two historical lines. Use LF with a final newline in both cases. These instructions describe reconstructions of intermediate states. The final text distinguishes the restricted space from the quotient map that acts on it.

```tex
restoring the twist. Apply Lemma~\ref{Z:subquotient}. The
restriction contains $\widetilde Q$ and sends it to $Q\ne0$.
```
