# Binary loops, phases and two failed shortcuts

17 December 2026. Original research note for the binary problem. Labels PH-L01–06. The argument in [the joint comparison](../switches.tex) and [the conditional system](../hierarchy.tex) retains the loops throughout.

## PH-L01. Ordered cells and a genuinely joint test

For a principal square of side k on an ordered matrix, constant zero and constant one force all k² bits. For one unordered pair the only eligible raw values are 00 and 11. Projecting to those two values costs the factor four in the matrix element. If the pair is unordered with a single bit, the factor is two. The slot matrix $F_\xi=\frac14\left(\begin{smallmatrix}1&\bar\xi\\ \xi&1\end{smallmatrix}\right)$ uses all four fourth roots. The sum $\sum_\xi \xi F_\xi$ has 01 entry one and 10 entry zero. Pulling the two endpoints independently from their marginal laws would destroy the exterior even in dimension two.

For chart pairs only a second local statistic is needed. With probability one half read a basis measurement on an eligible pair, scoring twice the scalar on the indicated common value. Otherwise read the phase measurement with scores doubled. The computational readings at all sites jointly have exactly the classical raw-bit law tilted by $g^2/\mathbb E g^2$, with independent coins. The phase readings need their conditional means. This is why the full Gram matrix can use a single law. Introducing separate laws for the 4096 entries would lose the positive-semidefinite constraint on the residual component.

## PH-L02. Why the progressions are factorial multiples

A row and loop carrying phases $a_i,\rho_i,\xi_i$ in (8) contribute a vertex factor $\rho_i^{k-1}\xi_i$ to a clique of size k. Killing torsion in k therefore leaves $\xi_i/\rho_i$. This has an actual polar refinement on the count group if the adjusted vertex phases descend. It need not be one. If a projective class repeats, several ordinary vertex phases can occur, and their counts must be retained up to the descent. The diagonal carry $\binom{m_i}2 B(a_i,a_i)$ is periodic modulo $2d$ when $|H|=d$. Modulo d alone is insufficient for even d.

For instance take $H=\mathbb Z/2$ and $q(x)=x^2/4$. Then $B(1,1)=1/2$ and $2q(1)\ne0$. The value of $\binom m2 B(1,1)$ separates m and m+2. Also a change of sign at a loop conjugates the contribution. Formula (G) must use the signed integer matrix $D=Y-X$. Dropping signs works for the equality case at order four because all phases are real there.

The parity example in [the incoming handoff](../../pair-spectral-obstruction-2026-12-17.md) realizes the negative constant $-1/2$ for the repeated single-square sign test. A proposed separation of the other group orders by $-2/5$ is false. On $\mathbb Z/5$ use $q(x)=2x^2/5$, with polar $4xy/5$. Its mean is $(1+2\mathrm e(2/5)+2\mathrm e(3/5))/5=-1/\sqrt5$. Here $\mathrm e(u)=\exp(2\pi i u)$. The squared modulus follows by orthogonality and the sign from $\cos(4\pi/5)<-1/2$. The estimate $-9/20$ in (H) covers this example. The diagnostic [check_binary.py](../checks/check_binary.py) checks the residue count and squared inequalities.

## PH-L03. Why the unrestricted loop labels change the inverse problem

For the unlooped formula in [Ordered clique differences](https://hexagonmath.org/pdf/2612.02213v1), §6.3, the allowed star labels in a nonzero spectral wave obey the additional vanishing condition in (17). In the binary problem with loops, a fresh group label a contributes $q(a)$ from its own loop and the cross terms satisfy
\[
       \sum_i q(a_i)+\sum_{i<j} B(a_i,a_j)
                          =q\left(\sum_i a_i\right).
\]
It is precisely this cancellation that allows (P7) with every label present. In particular one cannot impose unlooped support at the zero locus of q when applying a later argument to (P6).

Here is a finite diagnostic of the issue with a higher moment step. Write $H=\mathbb F_2^2$, $d=4$, $q(0)=0$, $q(a)=1/2$ elsewhere and $B$ its nondegenerate polar. Take $n$ sites and coefficient vector $c_a=d^{-n/2}$ on $H^n$. With $X$ a uniform symmetric binary matrix and $h\in H^n$ uniform define
\[
 Y(X,h)=\sum_{a\in H^n} c_a\,
  \mathrm e\left(\sum_iX_{ii}q(a_i)+\sum_{i<j}X_{ij}B(a_i,a_j)+
               \sum_i B(h_i,a_i)\right).
\]
The labels are iid uniform under the squared-coefficient law. The edit and letter identities are exactly (P6). The coefficient vector is fixed by every translation, so the normalized fourth-power Weyl statistic $d^{-n}\sum_{z\in H^{2n}}|\langle c,W_z c\rangle|^4$ equals one. In fact each zero modulation contributes one at all $d^n$ translations, and any nonzero modulation gives zero. Thus decay of this statistic, as required in the conditional analysis of Appendix G.5 of the unlooped preprint, cannot follow from uniform labels and the edit identities alone.

This example even has bounded moments at every fixed order. If $r=\dim\ker X$, the polar of the quadratic on $H^n$ has radical of size $d^r$ by nondegeneracy of $B$. The squared-sum calculation of §4 yields $|Y|^2=0$ or $d^r$, with the latter probability $d^{-r}$ over h for fixed X. For any fixed r-dimensional binary subspace of $\mathbb F_2^n$, the probability it lies in the kernel of X is $2^{-nr+r(r-1)/2}$ by choosing a basis starting with that subspace. Uniformity is preserved under congruence by invertible matrices. The number of such subspaces is at most $4\cdot2^{r(n-r)}$ by counting independent ordered bases and using $\prod_{j\ge1}(1-2^{-j})\ge1/4$ (separate the first term and bound the remaining product by one minus the sum of its deficits). Hence
\[
 \Pr(\dim\ker X\ge r)\le4\cdot2^{-r(r+1)/2}.
\]
Every fixed power is summable against this bound, uniformly in n. This tests a suggested implication in the finite wave calculation. It does not give a pair-free root family, or assert the extra consistency or extremal properties of the limiting waves.

## PH-L04. The Appendix C.5 distinction

In the finite randomization in the unlooped preprint, Appendix C.5 (PDF pages 36–37), let $d_i$ denote the column class modulo the diagonal subgroup and $t_i$ a surviving character. The bit at an edge gives modulus
\[
 \left|(1+\mathrm e(t_i(d_j)+t_j(d_i)))/2\right|.
\]
A violation of the first character equation on two types each occurring at least $cn$ times gives order $n^2$ such factors, using distinct copies if the types agree. But the second equation asserts triviality on an added subgroup of shifts at one slot. Its failure gives zero after averaging over that subgroup by the finite geometric sum. No quadratic count for this second event is needed. This is the distinction in the posted C.5 clarification.

Replacing all independent shift variables there by one common shift changes the assertion. Already at two slots, if both subgroups are the same nonzero cyclic group, a character and its inverse survive a common shift although the first character is individually nontrivial. A common loop bit at several slots cannot be used as independent Haar shifts. No such implication occurs in (G), (P1) or (P6).

## PH-L05. The common-label obstruction

In an attempted reduction to arbitrary additive edits, one would let a logical entry range over $\mathbb Z/e$ and use its integer coefficient in (P7). A binary pair only has signed differences $-1,0,1$. Substituting several disjoint physical blocks does not produce several copies of one label. Their labels in (G) are independent group sums. For example with $H=\mathbb Z/3$ and nonzero $B$, a single edge twice has phase $\mathrm e(2 B(z_1,z_2))$. Two independent disjoint edges have independent phases and expectation $1/9$, whereas the repeated-edge expectation is $1/3$ by summing either variable. This rules out the naive duplication route. The conditional reduction keeps the binary edits.

## PH-L06. Empirical-law error and exact factors

When selecting one kernel law on all chart pairs, $a=\mathbb E g^2$ multiplies every Gram coordinate. A constant-in-bits variable supported on an independent exterior event of probability $p$ has all its normalized loop-test products of expectation $p$. Assigning the closest reference without the scale would give 1. The corrected hierarchy puts the missing probability on the zero vector. The operation of forcing a fixed word W on a chart of $l$ bits has density $2^l\mathbf1_W$ under the original law. Its norm on $L^p$ is at most $2^{l/p}$ and it preserves expectations of permutation-invariant root variables by disjoint pinning. Only the flips preserve the whole law. The normalization and the distinction between these two operations are needed already in (P1).
