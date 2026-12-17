# The smaller height budget in the Alpöge archive

Source-development note, 17 December 2026. This compares two mathematical strategies on the same rational triples. The arithmetic identities below also explain where the smaller budget enters. This is a map of an alternate argument and records no transfer of its prime-vanishing theorem to PA.

## Endpoint and logarithmic reduction

The [statement](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/statements/AbcInequalityRationals.lean) quantifies over \(n\ge0\). It uses \(\varepsilon=1/(n+1)\), all positive coprime \(a,b\), \(a+b=c\), and \(K=T_3(12n+90)\). To pass from real powers to integer arithmetic raise the inequality to \(n+1\). The file is a specification. The [implementation root](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/AbcOverRationals/RationalAbcTheorem.lean#L23-L34) gives a conjunction with a logarithmic radical estimate and then takes its first projection. In the notation there put \(j=n+2\). The predicate [LogRadicalBoundAbove](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/AbcOverRationals/EncodingVar.lean#L104-L105) says that
\[
 B\le\log c\quad\Longrightarrow\quad (1-1/j)\log c < \log \operatorname{rad}(abc).
\]
This already gives \(c^{j-1}<\operatorname{rad}(abc)^j\) by exponentiation. Otherwise \(c<e^B\le T_3(x+1)\) when \(B\le T_2(x)\), since \(e^B\le 2^{2B}\le 2^{T_2(x+1)}\). Thus even the maximum form follows from such a cutoff, with \(x=12j+65\).

The constants behind \(x\) can be located quite precisely. The [small equations](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/AbcOverRationals/TripleLogb.lean#L20-L53), [derivative estimate](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/DerivativeIdealElimination/FactorialCondition.lean#L5) and [assembly](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/ExplicitBoundsAssembly/LogRadicalBoundOfUniformBudget.lean) give
\[
\begin{aligned}
 r&=600j,& \ell&=4j-\lfloor j/11\rfloor-2,& m&=2^\ell,\\
 t&=40(m+1)^2,& D&=10t(2\ell+5),& N&=2D+77t,\\
 \kappa&=(2(m+1)+2)N(2m)!(N+1)^{2m},\\
 k&=\mathrm{minSize}(r,N,\kappa),&
 B&=B_{\rm crit}(3r+5,2,m+1,k)+2 .
\end{aligned}
\]
Here \(B_{\rm crit}\) is the budget in the *uniform* criterion below. The critical feature is the simultaneous total-degree elimination costing about \((2m)! (N+1)^{2m}\) instead of degree squaring for every eliminated variable. This is why the choice of \(k\) can satisfy \(k\le2^{48j(m+1)}\). The eventual height estimate is a second, separate saving. [DepthCondition](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/TowerConstants/DepthCondition.lean#L86-L97) and [SizeHeight](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/TowerConstants/SizeHeight.lean#L69-L119) reduce it to
\[
 B\le2^{2^{28}j^2(j+300)(m+1)^2\,2^{26}(m+1)} .
\]
For \(d=\lfloor j/11\rfloor\), the inequality \(j^2(j+300)\le2^{15+3d}\) follows at \(d=0\) from \(10^2\cdot310\le2^{15}\), then by the ratio bound on the sequence \((11d+10)^2(11d+310)\). The first step has ratio \((21/10)^2(321/310)<8\) and all later ratios are smaller. As \(m\ge64\), \((m+1)^3\le2m^3\). The exponent of \(2\) on the right is at most \(2^{28+26+15+3d+1+3\ell}=2^{12j+64}\). This verifies the last numerical passage to \(x=12j+65\) once its two input estimates hold. Finally \(x+1=12n+90\).

## The finite obstruction is different

The essential dependency of this arithmetic is [IntegerPrimeVanishingCriterion](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/SubspaceAuxiliaryPolynomial/RulesDep.lean#L78-L101). For index sets for variables, relations and stage factors, fix a Witt length \(n'\), a number of stages \(s'\), a degree budget \(k\), a height threshold \(J_0\) and a coefficient scale \(Q\). For \(J\ge J_0\) take integer center coordinates \(z_l\) of log heights at most \(\tau_l J\) with \(\tau_l\le1/4\), equations \(\rho_i\) vanishing at the center, polynomials \(u_{jf}\), integers \(0\le g_{jf}\le k\) and \(0\le\gamma_j\) for \(j<s'\). Equations and factors have degree at most \(k\) and coefficient log heights at most \(J/Q\). Within each stage the integers \(u_{jf}(z)\) are positive and pairwise coprime. Their log heights are at most \(J/4\) and
\[
 \gamma_j+1/k\le\sum_f g_{jf}\log u_{jf}(z)/J .
\]
For any nonzero integer \(M\) of log height at most \(kJ\) there must be **one prime** \(p>k\), \(p\nmid M\), at which every member of the final null space vanishes on the Witt label of \(z\).

The space starts at zero. With the notation of the definition let \(D_k\) be the degree space, \(D_{\tau,\gamma_j}\) its weighted counterpart and \(R\) the bounded relation substitution space. Write \(U_{jf}\) for the prescribed Frobenius-base powers over the prime-field closure. The successor is the old space plus
\[
 D_k\cap D_{\tau,\gamma_j}\cap
 \bigcap_f\left[(\operatorname{span}\{U_{jf}\}+R+\mathrm{old})D_k\right].
\]
The product denotes linear span of products. Both the degree cuts and the multiplier cut matter. The bounds use the source's normalized Witt degrees. A bound only on actual evaluations after substitution would be weaker. The target contradiction in [HradNotLt](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/ExplicitBoundsAssembly/HradNotLt.lean#L23-L92) uses \(a\le b\) by interchange, \(J=4\log c\), \(M=bc\), the three factorization relations and two stages on length \(m+1\). The [test in the second null space](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/AbcOverRationals/EncodingVar.lean#L78-L85) evaluates to
\[
 \big(b^{p^m}(a^{p^m}+b^{p^m})\big)^{2\kappa+1}
   =(bc)^{p^m(2\kappa+1)}\ne0 .
\]
This explains the excluded integer \(M\) and why finding a prime independently for different members of the null space would be insufficient.

## What the sharper input would require

[UniformPrimeVanishingOfLiftingInputs](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/TowerConstants/UniformPrimeVanishingOfLiftingInputs.lean#L14-L27) uses [cardCondition_9](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/TowerConstants/AbcStatementTowerCondition.lean#L19-L35). The intermediary [pairwise criterion](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/AllDegreesAbc/DerivativeConstant.lean#L22-L40) chooses a prime \(q\le2J^{10}\) with \(q\nmid M\) **before** the lifts \(y,e,\rho\). For every allowed lift with coordinates \(y_l/q^{e_l}\) it next asks for \(p>k\) avoiding \(qM\), valid for every integral \(z\) satisfying \(q^{e_l}z_l\equiv y_l\bmod p^{n'}\). The designated numerator coordinates are the positive pairwise coprime factors dividing \(M\). The bound \(e_l\log q\le\tau_l J\) and the smaller shifted numerator-height condition are separate constraints. These quantifiers make it unsafe to replace the input by generic vanishing at a large prime with no uniform budget.

Two substantial proof chains feed this criterion.

* [PrimeConditionDepCoeff](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/GradedOperatorSlices/PrimeConditionDepCoeff.lean#L28) gives [DepCardCondition](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/TowerConstants/DepthCondition.lean#L54-L62). For any allowed depth data it supplies parameters controlling residue models, at all primes with \((k+1)F(c,n',E)^2\le\sigma\) and \(\sigma^3\le p\), subject to local uniformity and valuation conditions. The conclusion relates the valuation-filtered prime-power submodules through a lattice comparison.
* [ArithmeticCondition2](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/TowerConstants/ArithmeticCondition2.lean#L10-L40) obtains a binary Gaussian model, an arithmetic Gaussian geometry and an Arakelov degree, then uses [ArithmeticCondition](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/TowerConstants/ArithmeticCondition.lean#L45) and the [residue estimate](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/ResidueGeometry/ResidueBoundAssembly/Arithmetic.lean#L65). The input [MaxLogCondition](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/ResidueGeometry/ResidueBoundAssembly/DisjointUnion.lean#L17-L21) is a scale-sensitive claim for these models with a number-field compatibility condition at 2000. Its hypotheses include \(t^{530 C(n')}\le J\) and \(5(2\log J+4)^{n'}\le\sqrt t\). The local prices of the Peano zeta article have no such statement about these filtrations.

Consequently the derivative bound is an attractive point of transfer to the OpenAI route. Importing the *height* estimate as well would require reconstructing the criterion or finding a new argument with the same scales. The arithmetic proof in this project must pay for transport and simulation in its own constants.

## Reproducing the source inventory

[The diagnostic](../checks/source_map.py) scans single-line project imports from the displayed root. From the handoff directory run `python3 checks/source_map.py PATH_TO_PROJECT_11/src` against the pinned tree above. Python 3.9.6 gives 783 files, 6,845,069 bytes and aggregate SHA-256 `41aff38957b55a13e0d1858af8894079ea204e069a040412687acbb5ca7cfa00`. The code has SHA-256 `dfc433850b8a385ec0669ad35211b42560bb1ea0bc89e0661ce979e5a149735d`. Pass `--all` to recover individual file hashes. The largest groups are AbcPolynomialMethod (293), Framework (192), ResidueGeometry (139), GaussianGeometryEstimates (96), LocalDegreesAtPrimes (30) and GaussianGeometryMethod (16). The inventory also reaches MetricUltralimits. This counts textual imports, including modules serving other results in the same files. It determines neither a minimal logical dependency graph nor the correctness of any proof. The mathematical observations above refer to the pinned definitions and arguments themselves.
