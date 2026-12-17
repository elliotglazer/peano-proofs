# Effective verticals, deletion and prime directions

Edited mathematical working note, 17 December 2026. This records the argument and failed strengthenings underlying [orbit.tex](../orbit.tex), [reduce.tex](../reduce.tex), [diagonal.tex](../diagonal.tex) and the two finite relation tests. In what follows identical letters in a finite slice and an infinite orbit may denote different objects. In particular the coefficient support direction and the support in translation variables need not coincide.

## LO-P1. From a pure point to a finite defect

A test uses an arbitrary finite abelian group \(H_0\), symmetric perfect pairing \(B_0\) into \(\mathbb R/\mathbb Z\) and any finite auxiliary surjection. The visible shifts form the direct sum \(V_0=H_0^{(O)}\). Dependence only on the image of the auxiliary variable is a literal equality of the tested words. Thus choosing the first lift of each shift gives a true action on the recorded orbit values. No homomorphic right inverse is needed. The coefficient mass \(R_n\) and the zero coefficient are translation averages of \(|Z|^2,Z\). Their variances vanish by appending any finite exterior and testing invariance on fresh positions. Taking the centered scalar first leaves the nonzero coefficients unchanged. For any nonconstant pure scalar a nonzero limiting mean would force a bounded support size with high probability, since on a pure support all masses equal that of the zero coefficient. All other point masses tend uniformly to zero by coarse dispersion, contradicting positive limiting centered variance. Thus the scalar itself has zero mean. This argument uses control and extremality, not uniformity of conditional label masses.

Almost surely, on nested finite intervals containing a nonzero orbit value, the supports are affine with compatible directions. Translation-averaged fourth moment equals \(R_n^2 D_n\) for the support index \(D_n\). The index increases by restriction of the longer support to the shorter one. A bounded fourth moment and convergence in probability \(R_n\to\kappa>0\) give tightness of the indices, and monotonicity then gives an almost surely finite limiting index. These are indices of finite translation subgroups. The resulting orbit support direction \(S^0\) has that same index in \(V_0\), by testing membership of each finite tuple together in a long list.

For any finite slice, if the coefficient phase has polar \(b_0\) on a direction \(A^0\), and the coded edge matrix is \(C\), the radical is for \(b_0+[C\,\cdot,\cdot]_0\). The translated wave has a compensation at \(v\) precisely when
\[
 b_0(s,z)+[Cs,z]_0=[v,z]_0,\qquad z\in A^0.
\]
In that case its modulation is \(-s\), from shifting the Fourier index by \(s\) inside the positive exponential and evaluating at the original translate. The observable relation has stabilizers \((v,-s)\). Replacing \(C\) by \(C+G\) therefore sends \((v,y)\) to \((v-Gy,y)\). Character extension accounts for every vertical of the full relation, including when the support has nontrivial annihilator. On the direct sum, finite consistent modulation constraints are solved by a tree of finite prefixes. Each partial derivative is a character up to a constant on the support. Multiplying and commuting two derivatives gives additivity and isotropy. This gives the full relation, with domain \(S^0\), vertical \((S^0)^\circ\) and no chosen phase at infinity.

## LO-P2. Why projection must keep witnesses

Earlier ideas split into an elementary abelian case and a separate exponent-square case using an extra affine extraction. The uniform replacement, also developed in the arity reduction, is to take *any* prime \(p\) dividing \(e=\exp H_0\), put \(\tau=e/p\), \(H=\tau H_0\), and pass to
\[
 B(\tau x,\tau y)=\tau B_0(x,y),\qquad
 {\cal R}=(\tau\oplus\tau){\cal R}^0.
\]
The form is nondegenerate since testing against every \(\tau y\) annihilates \(\tau x\) under \(B_0\) only when \(\tau x=0\). A section on \(S=\tau S^0\) is symmetric on the domain. Choose a basis of this domain in order, extend the domain by a finite complement and fill the other blocks by transpose and a symmetric free block. No vertical outside \(U=\{y:(0,y)\in{\cal R}\}\) is used. We only have \(U\subseteq S^\circ\), with \(|U|\le p^{\operatorname{codim} S}\le [V_0:S^0]\). The definition by actual pairs commutes with the edge shear. Completing to a maximal isotropic relation at this point would break the kernel argument.

**Four-element example.** Take \(H_0=\mathbb Z/4\), pairing \(xy/4\), \(\tau=2\), two positions and coded matrix zero. In *translation* variables take the pure function
\[
 f(x,y)=1_{\{y\in 2\mathbb Z/4\}}\exp(2\pi i(x^2+2xy)/8).
\]
The phase is well defined modulo one. The derivative for a support shift \((u,v)\in \mathbb Z/4\oplus2\mathbb Z/4\) has linear part \(((u+v)x+uy)/4\). Thus the full relation consists exactly of
\[
 ((u,v),(u+v,u+2a)),\qquad v=0,2,\quad a=0,1 .
\]
On the support the radical equations \(u+v=0\) and \(u\) even allow \((2,2)\) as well as \((0,0)\). Thus the radical is \(\langle(2,2)\rangle\), and the Fourier support direction in the original group is \(\{(r,s):r+s\equiv0\bmod 2\}\). Its \(\tau\)-image is therefore \(\langle e_1+e_2\rangle\) on identifying \(2\) with \(1\in\mathbb F_2\). The projected relation is \(\langle(e_1,e_1+e_2)\rangle\). Its vertical is zero, while the horizontal annihilator is \(\langle e_2\rangle\). With retained position one and \(J=e_1\), the Fourier direction maps onto the first coordinate, and there is no nonzero member supported just on position one. Thus both hypotheses of the injection test hold. Adding the missing vertical introduces \((e_1,e_1)\), a claimed section with zero output on the complement and no full lift. This is the small failure found by [projection.py](../checks/projection.py) and now included at Lemma `cp:ann`.

## LO-P3. Two orders of freezing

Let \(K=H_0[\tau]\) and
\[
 L=\{x\in K^{(O)}:(x,y)\in{\cal R}^0\text{ for some }y,\ \tau y=0\}.
\]
First restrict the full domain to \(K^{(O)}\) at cost at most \(D=[V_0:S^0]\). For such \(x\), \(\tau y\) belongs to \((S^0)^\circ\) and is well defined modulo \(\tau(S^0)^\circ\). Its kernel costs at most another factor \(D\). This proves finite index for \(L\) without selecting a section equivariantly. The finite annihilator of any such exchangeable subgroup almost surely contains no nonzero finitely supported character. For instance, on the permutation-invariant event that its size is bounded, the expected count on \(m\) disjoint replicas of a prescribed nonzero pattern is \(m\) times its one-pattern probability, bounded independently of \(m\). Exhaust the bounds and patterns. Consequently both \(S^0\) and \(L\) project onto every finite list of their own alphabet. This remains true for each fixed edited orbit by absolute continuity. For deletion of \(I\), any full horizontal with \(\tau x_I=0\) can now be corrected by an element of \(L\) matching \(x_I\), using its witness with \(\tau y=0\). The projected output is unchanged.

For a sufficiently long *initial* list, when \(\tau x\) is supported there, the tail of \(x\) belongs to \(K^{(O)}\). Each coset modulo \(L\) has a representative supported in one common initial list. Subtract the difference between the tail and its representative with a witness as above. The corrected horizontal is supported in the prescribed list. This separate argument is needed when the omitted set is infinite. It supplies exact lifts of all pairs used by `cp:ann`, simultaneously once the list is long enough.

**Failed weaker criterion.** On \(H_0=\mathbb Z/4\oplus\mathbb Z/2\) with the two coordinate pairings and \(\tau=2\), take two positions, \(S^0=K\oplus H_0\), and phase \(q(a,b;c,d)=(a/2)d/2\) for \(a=0,2\). Both the domain and its intersection with \(K^2\) project onto the full allowed alphabet at position two. At \(x=(0,0;0,1)\) the polar in position one is \(a/4\), so the projected vertical there contains \(2\) in the first component even though \(\tau x=0\). Freezing position two first leaves zero polar on \(K\). Its annihilator projects to zero. The two compressions have sizes two and one respectively. The missing hypothesis is the ability to choose a witness killed by \(\tau\), exactly the condition imposed in \(L\).

## LO-P4. Recovering effective directions

For fixed \(t\) take \(t\) disjoint groups of \(r\) sites and thin each independently to give columns \(J\). A nonzero \(x\in H\subset H_0\) has order \(p\). The pairing identity \(B(x,\tau z)=B_0(x,z)\) controls the rank of the projected Fourier support \(A=\tau A^0\) in this direction by its largest coarse mass on the original alphabet. An \(m\)-pivot binary thinning has point probabilities at most \(2^{-m}\), even in odd characteristic. A finite union bound gives \(J^{\mathsf T}A=H^t\) by taking \(r\) large. For each fixed \(r,t\), excluding the sampled positions \(D\) costs at most \(rt\dim H\) in rank. Independent coded edges from one nonzero coordinate of any proposed \(s\in A\) supported on \(D\) to its complement then rule out vanishing of \(b(s,z)+[Cs,z]\) on all \(z_D=0\), except \(s=0\), with probability tending to one as the full length grows. The at most \(|H|^{rt}\) candidates are fixed in number before this limit. Independence holds in the original law. Transfer failure estimates to the joint algebra atom by division by its fixed positive mass.

If \(Jx\in S\) and the section output vanishes off \(D\), the negative output is a genuine projected solution in \(A\) by LO-P3. Sparsity kills that solution and surjectivity kills \(x\). On inputs \(x_i=a_i\alpha\) the rank to the complementary rows is therefore at least \(t-r_w\), with \(r_w\) the horizontal codimension. If every word component of the joint rank space at this word killed \(\alpha\ne0\), only the tight-rank error could contribute. Choose those rank bounds first, then \(t\), then \(r\), then the full length. This yields the asserted trivial kernel without using a multiplication unit in that algebra.
