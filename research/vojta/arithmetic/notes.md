# Arithmetic working notes

Original mathematical notebook, begun 18 December 2026 UTC. Scope here is the arithmetic implication used in the bounded-degree inequality. The accompanying inventory gives the version checks. No numerical experiment is a premise.

## A1. Restrict the obstruction to the instance actually needed

The simulation-prime hypothesis of [V, §3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1338-L1414) allows a sum of helpers at each prime. A helper can have any rank and its centre can depend on its prime. There is no operation of adding the probes and simply retaining one of the centres. Agreement of centres modulo the simulation prime does not imply their equality at the certificate prime. For instance at length two, the centres 0 and 4 coincide modulo \(2^2\) and already differ in the base slot at every odd prime. A polynomial with a zero at one centre can have a nonzero value at the other. Thus the reduction to one helper must occur *in the construction*. In V, lines 4006–4122, it does. The extra Taylor columns at the single lifted label allow all the necessary translations at once.

For integer targets the cheap side at the real place is fixed by the application, even if the obstruction were to leave the choice open. Put \(M=|m_0(z_*)|\), \(J=\lfloor\rho T\rfloor\), \(j_0=\lfloor J/2\rfloor\). At most \(j_0\) factors contribute positive powers of the ordinary increment in a restricted row of the second block. Its entry gcd \(g_2\) is therefore divisible by \(M^{T-2J-j_0}\). If
\[
 \log\|S_1\|_\infty-(T-3J)\log M\le-\zeta TH_{\rm obs}
\]
and \(S_2\ne0\), then \(\|S_1\|_\infty<g_2\le\|S_2\|_\infty\). The same hypothesis gives the desired saving since \(\mathrm{lcm}(g_1,g_2)\ge g_2\). The inequality bounding the minimum alone would not impose this order. For example take disjoint rows in one column, \(S_1=(N,0)^\top\), \(S_2=(0,1)^\top\) for \(N>1\). The minimum sum is \(-\log N\) but \(S_1\) costs more at infinity.

The resulting statement has precisely the parameters of [ABC, Theorem 4.1 and Lemma 4.2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.40.0/releases/v1.25.0/abc.tex#L625-L724). The same theorem number in [ABC4, lines 643–740](https://github.com/elliotglazer/peano-proofs/blob/public-v1.40.0/releases/v1.28.0/abc4.tex#L643-L740) is subject to a different threshold. In particular it prescribes \(C_*,\rho,\zeta,k,Q,n\) as functions of \(s\). For the many-mark application the elimination bound can depend on all its auxiliary choices. The free rational parameters of ABC eliminate this issue. The common residue-price argument allows the certificate prime to lie in *any* unbounded arithmetically specified family. The hypothesis \(p\equiv1\bmod4\) can be dropped.

## A2. Lattice transference without integration

A lattice here has finitely many rational generators in Euclidean coordinates and is considered in its rational span. Clear one denominator. Pivot on the gcd in the first occupied coordinate and subtract the resulting multiple of that vector from all other generators, proceeding in lower dimension. Projecting orthogonally away from the first vectors of a basis gives a lattice again since the Gram inverse is rational. For each projection one common denominator bounds all its points, so a shortest nonzero vector exists by integer minimization of the scaled squared length. Its coefficient row is primitive and can be completed by Euclidean operations. Proceed through the basis. Size reduction by the preceding vectors in reverse order yields
\[
 b_i=b_i^\perp+\sum_{j<i}\mu_{ij}b_j^\perp,\qquad
 |\mu_{ij}|\le \tfrac12,\qquad
 d_i=\|b_i^\perp\|\le 2d_{i+1}.
\]
Indeed the shortest-vector inequality at step \(i\) reads \(d_i^2\le d_{i+1}^2+\mu_{i+1,i}^2 d_i^2\). If the rank is \(l>0\), then \(b_l^\perp/d_l^2\) pairs to 1 with \(b_l\) and to zero with all preceding vectors. Consequently \(\max\|b_i\|\le l2^l/\lambda_1(\Lambda^\vee)\). This one inequality works in the short rows and the rational tangent application. In the former, for \(\Lambda=\mathbf Z a+t\mathbf Z^l\), the dual is exactly \(t^{-1}\{w\in\mathbf Z^l:w\cdot a\in t\mathbf Z\}\). If \(\log\|a\|\le RH\), \(\log t>(R+2c)H\), and no relation smaller than \(\exp(2cH)\) exists, the bound is \(l2^l\,t\,e^{-2cH}\). Taking \(H\ge c^{-1}\log(l2^l)\) gives the desired \(t e^{-cH}\). The argument supplies the dimension constant by number induction, replacing the appeal to successive minima in V, lines 3566–3624.

## A3. Which prime vanishing principle?

The readable Alpöge–Anonymous–Claude project uses an integer prime criterion of a different shape. See [RulesDep.lean, lines 94–121](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/P/AbcPolynomialMethod/SubspaceAuxiliaryPolynomial/RulesDep.lean#L94-L121). A list of equations, groups of pairwise coprime evaluations and size inequalities lead to a prime avoiding a given \(M\), where every element of an iterated null submodule vanishes. The avoidance parameter has \(\log^+|M|\le kJ\). For fixed \(J,k\), avoidance of all primes below an arbitrary cutoff by putting them in \(M\) is unavailable. In fact even the allowable product of primes has a finite bound here. The conclusion therefore cannot be used as a direct assertion of unbounded certificate primes for fixed data. The [lifting-input deduction](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/P/AbcPolynomialMethod/TowerConstants/UniformPrimeVanishingOfLiftingInputs.lean#L14-L19) and [restriction of scalars](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/P/EffectiveVojtaInequality/RestrictionOfScalars/NumberFieldPolynomialCondition.lean#L32-L60) concern this other input. No logical equivalence is asserted. We prove a contradiction from a common jet matrix for unbounded primes by using the internal arithmetic proof of ABC.

## A4. Two notions of order in the interpolation

The raw carry in a translated Witt slot can have degree one in the ordinary increment. In length two at base \(1\), the first nonconstant term in the second Witt slot of \([1]+[u]\) is \(-u\). Comparing components of this expression with a test for order \(p\) would give a false bound for every prime. The needed replacement uses a group difference in a mask and a full increment in the other variables.

Write \(e(t)=I+tE_{i,i+1}\). At \(x\in\mathbf F_p\), the discrepancy between \(e([x+u])\) and \(e([x])e([u])\) is a right factor \(h(u)\) whose step-one base is zero. A coefficient extractor acts on the normal form of \(ge([x+u])\Delta\). The right subgroup can be discarded *after* moving \(h\) past \(\Delta\) as \(h\Delta h^{-1}\). For fixed \(h\), this expression is Witt-linear in \(\Delta-I\) away from the diagonal. Thus slot \(j\) costs at least \(p^j\) in the variables of \(\Delta\) alone. Multiplication by \(e([u])\) restores the same lower bound in \((u,\Delta)\). This justifies the enlarged space of extractions at \(x\).

For reducing the ordinary degree let \(A(X)=(X-t)^{P-1}v(X)\), \(P=p^{s-1}\). In \(A(X)=\sum_{i<P}X^i A_i(X^P)\), the coefficient of \(u^{hP+P-1}\) at \(x+u\) is exactly the coefficient of \(u^h\) in \(A_{P-1}(x+u)\), since \(x^P=x\) and only \(i=P-1\) can contribute. This works for vector coefficients. The input value at \(t\) and the number of preserved orders are both exact. The extracted polynomial of degree \(\le L_0 q\) leaves room for the scalar interpolation using all but \(\lceil L_0 q/\nu\rceil\) nodes. The binomial expansion of a two-increment sample gives
\[
 [Z^u U^h] f(j+t+U+Z)
     =\binom{h+u}{u}[U^{h+u}]f(j+t+U).
\]
When applying this equality to discrepancy rows, the output section may depend on the node. It must be independent of the order there. The last \(b_{\rm sim}\) orders at any given node need a rank allowance even when some of their coefficients happen to vanish by congruence. Both the row identity and the failure of an incomplete correction were tested in [VA-X01](checks.txt).

## A5. The two permutation issues

Condition on one word prefix \(F\) and one offset \(j\). For each \(g\), compare \(gF e(j)\) to \(g' F\) by trying \(g'=gF e(j) F^{-1}\). This is injective on the successful subset. It works at the other end as well by \(e(j)e(t)=e(j+t)\). If \(w\) is a step, the conjugated matrix unit uses total step \(w-1\) in the two flanking factors. Its displacement divided by the side bound \(e^{wL}\) is therefore bounded by
\[
 m (2U_s)^{w-1} e^{(-1+(w-1)/(8s))L}
 \le 3 L_0(2U_s)^s e^{-13L/16}.
\]
Counting the integer boundary strips of displacement \(d\) in an interval of length \(2\lfloor e^{wL}\rfloor+1\) costs at most \(2d/e^{wL}\), including the case \(d=0\). The law of the output has the desired uniform counts once all partial injections have been completed. A new order of the unmatched points changes no upper bound *in rank*.

A separate issue arises at a helper, where the complete matrix must agree with the target modulo \(\ell^{b_{\rm sim}}\). An old edge originally matching equal masks has new ends \(u,v\) only congruent modulo \(\ell^s\). All \(w\) factors in a decomposition of a step-\(w\) entry of \(u^{-1}v-I\) can be taken divisible by \(\ell\), because \(w\le s\). Each elementary repair on an extra index is then a corrected translation with old shift zero. Matching at the new input by \(\Pi\) and output by \(\Pi^{-1}\) preserves the congruence on the *entire* extra index. Completing the matchings independently would leave an undetermined permutation matrix on the unmatched addresses. A nontrivial cycle there cannot agree with the identity modulo any positive power of \(\ell\). The second negative example in [VA-X01](checks.py) uses a 3-cycle.

## A6. Price selection, residue ambiguity and nonstandard lengths

The necessary choice has three stages.

1. Fix one geometric price using [ERH, Lemma 8.2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.40.0/releases/v1.24.0/erh.tex#L3963-L4097). Equality on binary diagonals is obtained by repeating a finite list of *all* current test labels with a fixed designated tensor. For that whole product take one support per place. The deficits per individual label are nonnegative by the finite norm bound. Consequently \(m\) repetitions turn the sum bound, independent of \(m\), into arbitrarily good simultaneous bounds. The direct sum formula with parameter \(W\) then follows by multiplicity types. The preliminary inequality with \(W+1\) would have given an unwanted term proportional to \(\log M\) in the wire cost.
2. For a fixed product \(Y\) of rational arrays choose many large primes of the same family, take the places above all of them and all denominators, and use the previous construction at charge \(\theta\) by inverse dilation. Over each prime keep the lift maximizing the **whole product**. This preserves the global lower estimate and the per-place upper inequality on every array. Additivity, the norm-one condition on the factors and counting force all their gaps to be small at one prime. Optimizing on the arrays separately would not yield one comparison.
3. For arrays of width at most \(W'\) and at most \(p^{D'}\) entries set \(\theta=W'D'+2\) before selecting a prime. Two integral lifts at \(p\) differ by terms of value at most \(-\theta\log p\) in the coordinate decomposition. Their entire difference has value at most \(-2\log p\). A nonzero residue array always has a unit entry. A rank estimate must use restriction maps over the residue field in both directions. For instance
\[
  \begin{pmatrix}1&2\\2&1\end{pmatrix}
\]
has determinant \(-3\) in characteristic zero, although its rows reduce to a one-dimensional space at 3. Thus using the literal rank of the lift could lose an entire wire.

All polynomial formats, word lengths, tower parameters and error tolerances can be internal numbers. The family of certificate primes is arithmetic for the fixed input. The only unbounded search after a tolerance is requested is justified by that family being unbounded. The finite price tables are chosen *after* the finite menu is assembled. For any fixed arithmetic test with a definable table witness at each input, the lack of a finite collection of formulas for such witnesses gives a recursive type omitting each formula and all its number parameters. A realizing input would contradict the hypothesis. Once formulas are fixed, arithmetic least numbers and induction give the simultaneous choices. This does not imply an arbitrary induction principle with quantifiers over classes.

## A7. Which decomposition to keep in a rank estimate

The first expansion \(P_0\) is applied before the label-specific part \(Q_i\). For one channel, composition gives
\[
 \Delta(Q_iP_0)
  =(Q_i\otimes I_V)\Delta(P_0)+\Delta(Q_i)(P_0\otimes I_b).
\]
The first summands have a common kernel. The second summands have small ranks relative to their individual domains. Uniform pointwise estimates on the first summands would not suffice. The two functionals \((1,0)\) and \((0,1)\) are both rank one but their stack is rank two. A whole family can spend the entire budget lost to the factor \(N_{\rm lab}\).

For the horizontal cut, a pattern with \(u\) first terms and \(v\) second terms factors through a quotient of the common input of dimension at most \((Db)^n e^{-\lambda Bu}\). Bounding each label separately instead gives \((Db)^n e^{-\lambda Bu} N_{\rm lab} e^{-\kappa Bv}\). Take the minimum. If \(v>\beta n/2\), \(\kappa=10J/\beta\) yields \(N_{\rm lab}e^{-\kappa Bv}\le 2 e^{-4JX}\). Otherwise \(u>\beta n/2\) and the common quotient is already small. A factor \(3^n\) covers all decomposed patterns.

For the vertical cut return to the original \(\Delta\). At fixed \(i,x,y\) it uses only the sections of the two alphabets in each channel, so all patterns for that label lie in a common product of spans of dimensions at most \(m_-+m_+\). A bound on vertical rank of the pieces of the horizontal decomposition is unavailable from the kernel witness. The small rectangular side \(t\) makes paying for the whole label set in this second estimate affordable.

The final comparison pays for at most \(2m\) summands. At fixed tested \(j\) all words with true position \(k\ne j\) form \(X_{m-1}\) times the error on one helper after deleting \(j\). Paying for \(m(m-1)\) such words individually would introduce another cost about \(w\log m\), much larger than \(e_{\rm gap}\log m\) when \(t\) is small.

## A8. Threshold audit

Use \(R=M_{\rm thr}\) throughout. Then \(L_-\ge B/(2R)\), \(L_+\le RB\), \(X>100RB\) and \(H>e^{10000X}\), since \(n>k>2^{B^4}\), \(B>R^{1000}\), \(H>2^{X^2}\). In the grid of expansions the square-root term gives \(\sigma\ge e^{-RB/32}/\sqrt{20H}\ge H^{-2/3}\). Without it the tiny \(\sigma\) near the far end of a long path would not even ensure \(\nu\ge1\). On corrected layers \(\sigma\ge e^{-X}\), so \(C_{\rm dim}b_{\rm sim}/\nu\le4Rn e^{-9X}<e^{-8X}\). Common denominators at an aligned layer are charged once per prime in the maximum across the whole family.

For the last contradiction \(\alpha_0^{-1}=2+80/\zeta\le82R\), \(c_0^{-1}=10^4\beta^{-1}\lambda^{-1}\le R^3\), \(t^{-1}\le R^5\), \(e_{\rm gap}^{-1}\le6R^{10}\le R^{11}\). Hence the upper cost after cancelling the common term and dividing by \(n\) is at most \(R^4\), while \(85 e_{\rm gap}B>85 R^{989}\). This strict rational margin permits taking the common residue comparison to arbitrarily small error without specifying a numerical convergence rate or exchanging a limit with the choice of an input.

For \(U\) and \(U'\) the entropy bound only needs \(e^{512X}\) simulation primes. With \(\Lambda\le5h\), \(a'=\tfrac12 e^{-410X}h\), \(u\le10e^{-102X}\), and \(m_*=\lceil e^{100X}\rceil\), multiply \(w u(1-\log u)/(1-u)\) by \(m_*\), using \(w\le e^X\). The result is at most \(40(1+102X)e^{-X}<1\). This is why reconstruction can be repeated once per position even though the selected certificate prime has no prescribed rate of growth.
