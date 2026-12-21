# Author review of the finite reduction argument

20 December 2026 · Protocol A · Article subsection (`teams/13/extension.tex`)

## Result and scope

For every coded nonsingular Weierstrass equation over \(\mathbb F_p\), including characteristics two and three, the article proves

\[
 d([m]-[n]\pi)=m^2-a_pmn+pn^2,\qquad a_p^2\le4p,\qquad
 \pi^2+[p]=[a_p]\pi.
\]

Here \(d\) is abscissa degree, \(\pi\) is Frobenius, and \(a_p=p+1-\#E(\mathbb F_p)\). For \(p\ge5\), a characteristic-zero endomorphism squaring to \([-\ell]\) on a curve with integral invariant reducing to \(j(E)\) implies \(a_p=0\) if \(p=\ell\) or \((-\ell/p)=-1\). Local integrality at one specified prime suffices. For a monic integer polynomial one may select an irreducible factor at the residue and then extend the corresponding prime. The argument includes a construction of the number field valuations and the finite extensions needed for reduction.

The proof is an arithmetic argument in \(I\Sigma_1\), uniform in the input codes. This is a mathematical author review. I did not compile TeX, formalize the article, or run a proof checker. The local transfer is complete under the displayed hypotheses. For general rational \(j\), producing the diagonal polynomial, its odd part with the required endomorphisms, and a suitable prime divisor above the prescribed bound are separate steps. The two special rational invariants have independent elementary arguments.

## Source and interface checks

R denotes [the rank paper](https://github.com/openai/math/blob/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026/build/main.tex) at OpenAI math commit 82134501e62799757b9ca899d24403885c3dd1bf, Git blob c50b8621861f5092a883d128f2f4329b4634424b, pinned in the source register (`SOURCES.md`). Its appeal to Elkies identifies the input to replace. The reduction proof uses no external theorem on endomorphism specialization, ordinary reduction, torsion group schemes, or the existence of large supersingular primes.

| Source | Use |
| --- | --- |
| R 1094–1112, 1148–1175 | Hasse normalization at good primes. A trace-zero prime outside the fixed exceptional set, with \(\log P>20L\), supplies the matched intervals. |
| R 30494–30523 | Frobenius recurrence and the negative sign after two steps when the trace vanishes. The algebraic identity is independent of the construction of the velocity laws. |
| R 43061–43079, 43323–43352 | The exceptional set must precede the choice of the prime. The chapter's further stability estimates use geometric information beyond this article. |
| [Working argument](../../working/supersingular-ideas.md) | Origin of the generic translation trick, the \(p^2\) obstruction, and the base-\(p\) coefficient argument. This review addresses the finite reduction portion. |
| Group arithmetic (`teams/02/proof.tex`) 113–155, Hecke comparison (`teams/05/proof.tex`) 519–584 | I checked the ideal-product proof and the short-equation degree calculation. Here the two formulas are derived for the general equation, and the pole count works at all primes. |
| Diagonal algebra (`teams/29/elkies-algebra.tex`) 24–45, 114–121, 499–521, 523–568 | The interface belka:main supplies the square root of \(-\ell\) at nonexceptional odd roots of the diagonal. Its assertion does not supply integrality and monicity of the diagonal. I used the separate local construction of adjunctions in this article. I have not independently verified the whole diagonal algebra proof. |
| Mean comparison (`teams/13/proof.tex`) 39–78, 403–445 | belkr:hasse supplies its trace bound. For the extra prime take the lower bound at least \(2^{40\lceil L\rceil}\), all primes in \(S\), and the finite exclusions below. The local implication applies after finding that prime. |

For integration use belkr:factor with the product of the distinct monic rational irreducibles occurring to odd multiplicity in a monic integral diagonal. The factors are integral. If \(j_E=a/b\) and \(j_E\ne0,1728\), exclude divisors of \(b\,a\,(a-1728b)\) along with bad reduction and \(2,3\). A prime dividing \(b^{\deg F}F(a/b)\) outside these exclusions gives \(F(j(E))=0\) and a nonexceptional residue. Its chosen irreducible factor therefore has no exceptional characteristic-zero root. For \(\ell\equiv3\bmod4\), the finite reciprocity calculation converts \((p/\ell)=-1\) to the required \((-\ell/p)=-1\). The alternative \(p=\ell\) is separate.

## Proof ledger

Line numbers refer to the digest below.

| Lines and label | Inference checked | Dependencies and use |
| --- | --- | --- |
| 20–37, 640–678, belkr:main | Transfer to zero trace by one lift. | Use belkr:places, belkr:cyclic, belkr:reduce, belkr:lifts and a good short model with \(4A^3+27B^2=1\). The map and all comparison points occur in finite extensions. |
| 39–89 | Root adjunction by a reduced finite rational algebra. | Derivative gcd gives a squarefree divisor. The linear coefficient of a determinant detects an increase in generated dimension. The final monic factor search is bounded by integer evaluations. |
| 90–205, belkr:places | Integral lattice, lying over, a discrete order, and extension of residues. | Trace duality bounds the ring of integers in a rational lattice. An adjugate argument in the finite quotient finds \(b\notin\mathcal O\) with \(b\mathfrak p\subseteq\mathcal O\). The exit proof handles ramification. |
| 207–347, belkr:reduce | Group law from principal ideal identities, reduction on good short equations and finite local evaluation of maps. | Equal ordinates in the double-root fibre are handled with \(w^2=(x-u)(g-a_1w)\). For two points reducing to infinity translate by opposite auxiliary points. The local expansions use the norm degree bound and the two finite parameter charts. |
| 349–462, belkr:hasse | Parallelogram identity and the exact degree of Frobenius minus the identity at every prime. | A bidegree \((2,2)\) triple has no simultaneous zeros. The pole count treats split, irreducible, and repeated ordinate equations separately. The leading weight calculation for \(p=2\) uses the vanishing of \(2y^{p+1}\). |
| 464–503, belkr:traces | Frobenius identity and the recurrence for point-count traces. | Polarize degrees. Composition by Frobenius and by Frobenius minus the identity scales the resulting pairing. The difference of the asserted maps has degree zero, and translation by a generic point shows it vanishes. |
| 505–585, belkr:cyclic | A finite field contains \(Q\) of order \(p^2\), and every larger field has exactly its multiples as \(p^2\)-torsion. | Hasse gives \(p\nmid a_p\) for nonzero trace. The congruence for extension traces has both a recurrence proof and a direct coefficient proof. The derivative of the abscissa of \([p]\) vanishes, limiting its finite poles to at most \(p-1\) distinct roots. |
| 587–638, belkr:lifts | Congruent inputs under any homomorphism of the characteristic-zero good model have congruent images. | After normalization by the smallest coefficient order, a surviving coordinate has nonzero norm of degree \(d\). Among \(3+4d\) distinct residue abscissas with ordinates, one gives a valid simultaneous translation. |
| 680–727, belkr:factor | Reduction at a chosen irreducible factor, reciprocity, and the special invariants. | The endomorphism hypothesis is needed for the chosen factor. A prime above a bound \(B\) of the required congruence for \(0\) or \(1728\) is obtained by factoring \(B!-1\). Include the bad primes in \(B\). |
| 728–774 | Arithmetic interpretation. | Field and map codes, matrix and lattice arithmetic, bounded enumeration and explicit iteration on the degree or list length. Counterexample descent justifies the indicated \(\Pi_1\) induction. No standardness premise enters. |

## Working notes and repairs

**The ramified prime.** Restriction to points killed by \(p\) would only force \(n^2\equiv0\bmod p\) at \(p=\ell\). The residue \(n=0\) passes. A point \(Q\) of exact order \(p^2\) rules out the same possibility. Take any lift \(L\). Congruence preservation first shows that \(\phi(L)\) reduces to \([n]Q\). Applying it again to \(\phi(L)\) and \([n]L\) gives \(p^2\mid n^2+\ell\). No lift of \(Q\) is required to have finite order upstairs.

**Valuations.** The multiplier \(b\) from the finite quotient need not be a globally invertible fractional generator. It suffices that \(b\varpi=u\) with \(u\) outside the chosen prime. To bound the number of successful multiplications on \(x\in\mathcal O\setminus\{0\}\), let \(m=|\det M_x|^{[K:\mathbb Q]}\). If \(b^m x\) were integral then two of the first \(m+1\) powers of \(\varpi\) would agree modulo \(x\mathcal O\). Multiplying their difference by \(u^m\) and cancelling the smaller power gives a unit equal to an element of the prime. This supplies a primitive recursive bound without a factorization algorithm for ideals.

**A primitive triple can still be indeterminate.** Multiplication of every coordinate by \(x-u\) can leave a primitive coefficient list and create simultaneous zeros at a desired point. A single surviving norm polynomial excludes a finite set. Splitting both congruent inputs by the same lift avoids that set at both summands. The proof needs neither injectivity of reduction on endomorphisms nor an assumption on the separable degree after reduction.

**A concrete check of the translation.** On \(y^2=x^3-15x+22\) of invariant \(54000\), put \(s^2=-3\) and

\[
 R=x+24/(x-3)+16/(x-3)^2,\qquad
 \Phi(x,y)=(-R/3,-R'y/(3s)).
\]

Polynomial multiplication verifies \((R')^2 f(x)=R^3-135R-594\). Composing the abscissa twice gives the same rational function as tripling. Its ordinate has the opposite sign since the speed of \(\Phi\) is \(s\), and the composed speed is \(-3\). Clearing denominators gives the triple

\[
 (-s(x-3)r,\ -y h,\ 3s(x-3)^3),\quad
 r=x^3-6x^2+33x-56,\quad h=x^3-9x^2+3x+13 .
\]

Multiplication by \(x-2\) makes all three entries vanish at \((2,0)\). The last coordinate excludes that point, the two points above \(3\), and infinity when using the affine chart. For \(p\equiv2\bmod3\), write the output ordinate as \(s v\) with \(v=yR'/9\), and use the twist \(-3v^2=f(x)\). This gives a test using just arithmetic modulo \(p\) for the translated sums. The example is a check on the formulas, independent of the general proof.

**A concrete ordinary fibre.** On \(y^2=x^3+3x+2\) over \(\mathbb F_5\), the trace is one. In the extension with \(t^5=t+1\), Frobenius translates \(t\) by one and has orbit of length five. The point

\[
 Q=(3+2t+2t^2+2t^4,\ 2t+3t^2+3t^3+t^4)
\]

satisfies \([5]Q=(2,4)\) of order five. Enumeration gives \(3025\) points, exactly five killed by five and exactly twenty-five killed by twenty-five.

## Exact checks performed

I ran in-memory Python 3 standard-library checks with integer, finite-field and coefficient-list arithmetic. The following passed.

| Check | Range |
| --- | --- |
| General Weierstrass equation | All nonsingular five-coefficient models at \(2,3,5\), plus selected models at \(7,11\). On 2694 models I checked Hasse, the leading terms and cancellation at each root in the Frobenius-minus-identity formula, and the projective quadratic for 106528 ordered pairs. |
| Frobenius as a point operation | For every model at \(2,3\) and selected models at \(5,7\), I tested the quadratic-extension count and the Frobenius identity on all 2765 points across 188 curves. |
| Short equations | All 328 smooth pairs \(A,B\) at \(5,7,11,13\), of which 42 have zero trace. I checked the first two coefficient extractions, quadratic-extension counts by norms, the short addition triple on 53424 ordered pairs, and 3304 multiplication maps with \(2\le n\le p\). The latter tests used the duplication and consecutive-multiple recursion, degree and gcd checks, then zero derivative at \(p\). |
| Cyclicity and translation | I enumerated the preceding example over \(\mathbb F_{3125}\). For the example with \(j=54000\), exact integer polynomial tests verified the curve identity and the iterated abscissa. At primes \(17\le p<256\) congruent to two modulo three, I checked the signed square and all 496912 valid splittings of 3132 rational points, including 100 inputs in the excluded sets. |
| Discrete orders | In \(\mathbb Z[i]\) above \(5\), take \(b=(i+2)/5,\ \varpi=i-2\). Above \(3\) take \(b=1/3,\ \varpi=3\). In \(\mathbb Z[\sqrt{-5}]\) above \(5\), take \(b=\sqrt{-5}/5,\ \varpi=\sqrt{-5}\). The orders of the rational primes were \(1,1,2\). I checked the exit bound, product and sum rules on each set of 6400 ordered pairs of nonzero elements with coordinates from \(-4\) to \(4\). |
| Prime conditions | I verified 1480 reciprocity comparisons, the contrast between congruences modulo \(p\) and \(p^2\) at 52 ramified test primes, and 82 trace-zero counts on the preceding characteristic-zero example and the two special models, all below 256. |
| TeX source | ASCII, balanced braces and environments, nine distinct prefixed labels and ten resolved local references. |

The finite samples test identities and boundary cases. They cannot validate arbitrary tower sizes, the general proof, or the missing upstream choice of a large prime.

## Recorded SHA-256 digests

| Input at review | Digest |
| --- | --- |
| extension.tex | DFEE8B3C43CF3214A1C017CEBF7C941F01FEFF4BEA4084FD95004B5CF9DDA506 |
| rank.tex | 33437E01115C5B6F81786E65A67433CA1B64AB059FF4C67D4D86C719CE9594BE |
| ../../working/supersingular-ideas.md | A5D836E3343EAF9487349F74D6B11CF954D9895626CABBF25B5444F5EFA7610E |
| ../02/proof.tex | FEBB0B6FB6CA94AAE4862D4B764B52BDD53EE34A50E671E5138655BD7AA001DA |
| ../05/proof.tex | 95FF8AF4002D414B47AACD882124AFF8E58D8DCDE129A0DDFC7D9CDCCAF8D518 |
| ../29/elkies-algebra.tex | D02982FED81D41B92500171983AF171F4E2E2355F3F9BD175CF7770C3A1CB2A8 |
