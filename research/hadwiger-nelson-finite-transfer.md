# Hadwiger–Nelson: scope of finite planar transfer and a uniform ACA₀ target

**Status: research analysis and proposed theorem, not a proof of the general transfer.** This note records which parts of Benjamin Przybocki's finite planar approach might carry over, which parts do not transfer automatically, and how a successful transfer would yield exact finite certificates.

## 1. What the planar method would remove

The [OpenAI planar proof](https://github.com/openai/math/tree/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026) uses ordinary-to-measurable transfer through a character-law rigidity result and a compact-factor construction. For the finite-witness extraction, the difficult uniformity is an iterated construction of factors, not the final check of a finite graph.

Przybocki's planar construction replaces that use of the factor tower with finite translation tori, commuting rotation words, a bounded energy argument, and arithmetic control of the exceptional Fourier modes. This is the part worth abstracting: finite Fourier positivity is an exact calculation, and the boundary and exceptional-mode errors can in principle be budgeted before the final geometric step. The target is a **uniform modulus for these finite estimates**, including how it changes with the list of test patterns, not just the size of a single planar witness.

These are different strengths of claim:

- A smaller finite witness for planar non-five-colorability does not by itself give an ACA₀ proof of a uniform witness theorem. It also does not give a bound on coordinate degrees and heights unless those are tracked separately.
- A finite argument for the correlations needed by that witness would not automatically prove the full character-law rigidity theorem or preserve every use of it. Higher-dimensional applications need a new transfer lemma, not just an embedding of the planar graph.
- The planar palette and crossing arguments are problem-specific. In contrast, a reusable finite Fourier lemma could feed different local coloring inequalities and density certificates.

## 2. Applicability beyond the planar coloring argument

| Problem | What might carry over | What is not established |
| --- | --- | --- |
| Unit distances in dimensions 3 and higher | Use the finite approximation and exception budget to transfer a *gapped* chromatic or density obstruction. [Davies](https://arxiv.org/html/2610.12301v1), §§5–7, supplies lattice transfer in dimension 4 over a real quadratic extension and in dimensions ≥5 over the rationals. [Koshelev–Kupavskii–Voronov](https://arxiv.org/html/2610.18907v1), §5, gives the three-dimensional sphere compensation step using the planar rigidity theorem. | A common scalar rotation on \(\mathbb C^m\) is a circle average, not a spherical average. General rotations need not commute. A spherical sampler must also control phases for **all lattice characters**, not only the continuous characters of physical space. The low-dimensional Fourier lift and its quantitative bounds remain open here. |
| Finite red-unit-pair or blue-seven-point-line witness | [Hoff–Hu–Liu, Theorem 1 and Appendix A](https://arxiv.org/html/2611.14131v1) gives the planar result using rigidity. The 751 admissible red subsets of their 18-point strip can be enumerated and the local inequality checked exactly. The finite-transfer audit reduces the remaining extraction to a sufficient trigonometric-polynomial inequality on the character torus for a finite average of exact rotations. This is a compact test of whether the Fourier method extends beyond proper coloring. | No finite rotation certificate or forcing-radius bound was found in that audit. This is a local certificate plus a conditional reduction, not a new proof of finite extraction with bounds. |
| Several complete forbidden distances, including the setting of Erdős #706 | A compiler that accepts a finite list of distances and preserves a strict gap can transfer multi-distance density or labelled chromatic certificates. In an independent exploratory approach to #706, two algebraic rotations with disjoint prime supports replace the factor tower by a solenoid entropy argument. A possible arithmetic target is a finite planar graph with \(r\) forbidden integer distances and \(\chi>3^r\), uniformly in \(r\). | The entropy approach and its ACA₀ audit are separate from Przybocki's result. A one-distance compiler alone does not prove this quantitative family. Full distance spheres matter; restricting unit steps to a chosen set of directions can invalidate qualitative transfer. |
| Euclidean Ramsey classification and other infinitary proofs | The shared idea is to identify exactly which finite statistics a qualitative argument uses. | The Euclidean Ramsey draft eliminates different machinery, through finite orbit switching and rational smoothing. Nothing in the planar Fourier method eliminates the minimal-idempotent or relative-independence arguments in unrelated proofs. |

For the line problem there is a simple obstruction to using only root-of-unity step directions in the cyclotomic Cayley model. Put finitely many such directions in the group generated by a common \(\zeta_N\), and replace \(N\) by a multiple divisible by 3. [Davidson, Lemma 3.2 and Theorem 3.3](https://arxiv.org/html/2610.09474v1) gives an additive map on \(\mathbb Z[\zeta_N]\) to \(\mathbb Z/3\mathbb Z\) sending every such step to \(\pm1\). Color residue 0 red and the other residues blue. There is no red pair in those directions, and three consecutive points along any such unit step cannot all be blue. This rules out that restricted averaging model for the line test, not arbitrary algebraic rotations.

For three-space, a natural first benchmark is an explicit density certificate below \(1/6\), with a finite seven-chromatic graph as the output. This would test the mechanism, not improve the known numerical bound. [Pelleriti's nine-color result](https://lemmata.iol.berlin/three-space-nine) is a higher benchmark: one would still need to supply a suitable finite labelled obstruction or to finitely transfer its geometric argument. For large \(n\), [Davies's Theorem 1.4](https://arxiv.org/html/2610.12301v1) already gives a classical lower bound of \((2+o(1))^n\). The new deliverable would be a controlled family of finite witnesses, not that asymptotic inequality by itself.

## 3. Proposed theorem: a quantitative finite certificate compiler

**Target.** In one ACA₀ proof, uniformly in \(n\ge2\), \(k\ge2\), and a finite input certificate \(C\), turn a strictly gapped labelled Fourier obstruction to measurable \(k\)-colorability of \(\mathbb R^n\) into an exact finite algebraic unit-distance graph \(G\subseteq\mathbb R^n\) with \(\chi(G)>k\). Bound the vertex count and algebraic coordinate descriptions explicitly in terms of the dimensions, input description and inverse margin.

Use the [labelled certificate of Davies, Theorem 2.2](https://arxiv.org/html/2610.12301v1), with finite algebraic point configurations, rational coefficients and a specified rational slack. Use labelled certificates in addition to density certificates: a bound on the largest independent color class need not detect a failure of \(k\)-colorability. Giving a procedure for these *supplied* certificates is distinct from proving that every measurable obstruction has a certificate with an explicit size bound.

The analytic input can be made an exact finite trace. With \(U\) uniform on the unit sphere, \(\Omega_n(t)=\mathbb E\cos(2\pi tU_1)\). Its moments are
\[
 \mathbb E U_1^{2j}=\frac{(2j-1)!!}{n(n+2)\cdots(n+2j-2)}.
\]
They give rational Taylor enclosures on bounded intervals. The one-coordinate density gives an elementary tail bound: bounded variation yields \(O(n/t)\) for \(n\ge3\); in dimension 2, removing caps of width \(1/t\) and applying variation on the rest gives \(O(t^{-1/2})\). Finite mesh bounds with explicit Lipschitz error, the tail, and a rational positive safety margin can certify the radial inequality. Davies's Boolean-quadratic constraints can be verified on finite Boolean tables. The output is a finite list of real algebraic coordinates; unit edges are checked by exact squared distance and non-\(k\)-colorability by bounded exhaustive search.

With verification histories in the input, the existence version is a uniform arithmetic \(\Pi_2\) target. By arithmetical conservativity, an ACA₀ proof would give PA-provably total search. The quantitative goal is stronger: extract an explicit upper bound, preferably primitive recursive or a specified tower, rather than merely knowing that search terminates. A bound like \(\mathrm{TREE}(n)\) for a chosen dimension-indexed family would additionally require controlling which certificates are supplied at dimension \(n\).

## 4. The finite transfer step and the finite finish

The strong Davies-style lemma to test asks for a finite list \(\mathcal R\) of exact algebraic rotations of the input configurations. Write \(\Gamma\) for the additive group generated by their displacement vectors. It is free abelian of finite rank: put the finitely many algebraic numbers in a common number field and compute integer relations by rational linear algebra and integer normal forms. If the input radial inequality is
\[
 c+\sum_{w\in W}c_w\Omega_n(\|w\|\tau)\ge0
 \qquad(\tau\ge0),
\]
seek, for a specified \(\varepsilon\) smaller than the available slack,
\[
 c+\varepsilon+\mathbb E_{R\in\mathcal R}
       \sum_{w\in W}c_w\,\operatorname{Re}\chi(Rw)\ \ge0
 \qquad(\chi:\Gamma\to S^1).
\]
The same rotation is used for a whole test configuration, preserving all of its exact distances. A weaker route is a quantitative finite version of weak measurable transfer that bounds only the particular correlation errors needed by the certificate. Do not assume a planar correlation lemma for selected configurations proves the stronger signed inequality for every character.

A useful geometric test in three-space is to write a unit vector as \((z,t)\in\mathbb R^2\times\mathbb R\). If \(\|z\|\ge\eta\), a vertical perturbation \(s\) with \(|s|\le\delta\le\eta^2/8\) can be compensated by replacing \(z\) with
\[
 z' = z\,\frac{\sqrt{1-(t+s)^2}}{\|z\|}.
\]
Then \(\|z'-z\|\le3\delta/\eta\). The near-vertical excluded cap has surface measure \(O(\eta^2)\) in three-space. This is useful **if** a finite horizontal translation modulus is available for all required radii and for cross-slice correlations. The planar unit-distance statement alone does not give that modulus.

Once the lattice certificate is available, an explicit finite box suffices. Identify \(\Gamma\) with \(\mathbb Z^r\); let \(a_s\) be the lattice coefficients of the forbidden offsets and \(\gamma>0\) the remaining contradiction gap. If an \(N\)-side box were \(k\)-colorable, periodize its regular-simplex color vectors. The finite discrete Fourier transform and the nonnegative torus symbol give a nonnegative quadratic form. The labelled Boolean-quadratic inequalities remain valid on every translated test configuration, even across the periodic boundary. For a forbidden offset \(s\), at most \(\|s\|_1N^{r-1}\) starting positions wrap around, and the simplex inner products have modulus at most one. Thus the normalized error is at most
\[
 \frac{2\sum_s |a_s|\|s\|_1}{N}.
\]
Take \(N>2\sum_s |a_s|\|s\|_1/\gamma\). The resulting box embeds with at most \(N^r\) algebraic points and is not \(k\)-colorable. This is the finite counterpart of [Davies's lattice argument, Theorem 3.5](https://arxiv.org/html/2610.12301v1); it does not require taking a compactness limit to get the graph.

**Recommended order.** Implement the certificate interface and finite box extraction using the \(n\ge4\) baseline. Make \(n=3\) the first new Fourier estimate, with the seven-chromatic benchmark above. Then test the same framework against the planar six-color obstruction and the red-pair/blue-line transfer. Extend to several full forbidden distances only after the unit-distance estimates work.
