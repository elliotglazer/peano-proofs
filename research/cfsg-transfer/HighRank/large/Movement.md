# Movement inside the point group and the rank bound

Assume [Clifford](Clifford.md) in the orthogonal case except plus dimension four, or [Symplectic](Symplectic.md) in the symplectic case. Their shared involution \(t\) has \(m=\dim W<w\), \(W=(t-1)V\), \(I=\{v:t\in D_v\}\) spanning \(W\), and \(N\) extraspecial with center \(\langle t\rangle\). Use \(k=w-m\) in the orthogonal case and \(k=w-m-1\) in the symplectic case, so the two Clifford summands \(Z,U_0\) have dimension \(2k\) each. Put \(\mathcal T=t^\Gamma\).

**Theorem.** For each \(v\in I\), \(\mathcal T\cap D_v\) contains an element other than \(t\). If some such element is outside \(N\), the possible parameters are given by this table.

| Action on \(W\) | \(m\) | \(k\) | \(w\) |
|---|---:|---:|---:|
| orthogonal minus | 6 | 4 | 10 |
| orthogonal minus | 8 | 8 | 16 |
| orthogonal plus | 6 | 4 | 10 |
| orthogonal plus | 8 | 4 or 8 | 12 or 16 |
| orthogonal plus | 10 | 8 | 18 |
| orthogonal plus | 12 | 16 | 28 |
| symplectic | 6 | 4 | 11 |
| symplectic | 8 | 8 | 17 |

If all such elements lie in \(N\), the form on \(W\) must be orthogonal of plus type. There is an additional argument in [PureSpinors](PureSpinors.md) for this last case.

## 1. Isolation and odd groups

First, for any class vector \(v\), every \(D_v\)-invariant odd-order subgroup \(O\) of \(\Gamma\) is centralized by any \(a\in D_v\) of difference rank strictly below \(w\).

To see this, choose a \(D_v\)-invariant Sylow subgroup of \(O\) for each prime by its odd number of conjugates. These chosen subgroups generate \(O\) since their orders include all the prime parts. If \(a\) acts nontrivially on one such \(p\)-group \(P\), it acts nontrivially on \(P/\Phi(P)\) by the Frattini kernel test of [I, Chapter 2](../../OddOrder/02-solvable.tex). The elementary abelian group \(D_v\) has a simultaneous eigenvector there on which \(a\) has eigenvalue \(-1\), since \(p\) is odd. Take the kernel \(J\) of that eigencharacter. A representative \(g\) fixed by \(J\) exists by parity on the odd coset of \(\Phi(P)\). The element \(g^{-1}g^a\) has nonzero image, is fixed by \(J\), and is inverted by \(a\). It generates a nontrivial cyclic odd-order group \(B\) normalized by \(D_v=J\langle a\rangle\).

Now \(V=C_V(B)\oplus[V,B]\) by averaging, and the second summand is nonzero by faithfulness. Every nonzero summand invariant under \(D_v\) contains a nonzero fixed vector by parity. The full fixed space of \(D_v\) is a line by Shears, so \(C_V(B)=0\). Over a splitting field, \(a\) interchanges each pair of inverse nontrivial weights of \(B\), distinct since the order is odd. On that pair its difference has rank half the total dimension, even for weights of higher multiplicity, by the graph description of the fixed space of an interchange. Thus \(a\) would have difference rank \(w\), impossible. This proves the assertion.

Apply this at \(a=t\) and \(O=O_{2'}(\Gamma)\). By [III, the isolated-involution theorem](../../RankTwo/01-isolation.tex#L795-L803), if \(t\) has no other commuting conjugate then \(\Gamma=O C_\Gamma(t)\). The assertion just proved would make \(t\) central, contrary to \(O_2(\Gamma)=1\). Hence
\[
                        C_\Gamma(t)\cap\mathcal T\ne\{t\}.               \tag{1}
\]

## 2. A conjugate in the extraspecial kernel

In the orthogonal case put \(\Lambda=W,\ U_0=F/W\) with \(F=W^\perp\), and \(Q'=Q\). In the symplectic case put \(\Lambda=(W')^*,\ U_0=W'^\perp/W'\) with the larger \(W'\) and \(Q'\) of Symplectic §§3–4. For \(s\in N-\langle t\rangle\) let \(z=s\langle t\rangle\in Z^\#\). The displacement map \(E_s:\Lambda\to U_0\) is \(x\mapsto P_x z\). Write \(A(z)=\ker E_s\). The Clifford identity \(P_x^*P_x=Q'(x)1\) makes \(A(z)\) totally singular. Moreover
\[
                 \operatorname{rank}(s-1)\ \ge\
                                      2(\dim\Lambda-\dim A(z)).          \tag{2}
\]
Indeed the image modulo the enlarged fixed space \(W'\), or \(W\) in the orthogonal case, has rank \(\operatorname{rank}E_s\). The differences from its perpendicular into that fixed space have rank \(\operatorname{rank}E_s^*\), by the adjoint formulas in the two notes. They contribute independently.

If \(s\in\mathcal T\) has rank \(m\), (2) forces the orthogonal plus case and makes \(A(z)\) maximal singular of dimension \(m/2\). In fact in the odd-dimensional case the projection modulo the polar radical is injective on a singular space, with isotropic image of dimension at most \(m/2\), while \(\dim\Lambda=m+1\). In the minus case the largest dimension is \(m/2-1\). We will use in the plus case that for \(v\in I\),
\[
              s\in K_v=D_v\cap N\quad\Longleftrightarrow\quad
                              v\in A(z),                                \tag{3}
\]
by Clifford §5.

## 3. If the point group contains only one conjugate

Suppose \(\mathcal T\cap D_v=\{t\}\) for some \(v\in I\). This holds for every \(v\in I\) by Shared, and the transported assertion holds at each conjugate \(s\) on its set \(I_s\). Distinct \(I_s\) are disjoint. Every class vector belongs to one of them by transitivity on the class vectors. Its point stabilizer therefore centralizes the corresponding conjugate.

In both cases
\[
                               W\cap\mathcal O=I .                       \tag{4}
\]
For the symplectic case this is immediate since \(I=W^\#\). For the orthogonal case, if \(p\in W\cap\mathcal O\) is nonsingular for \(Q\), the argument of Full §1 gives \(W\cap X_p=p^{\perp_\beta}\). Indeed mutuality tests the singular points, and in each coset of \(p\) in its perpendicular exactly one representative is singular. A singular dual excludes the rest of \(W\). We have
\[
                        (t-1)X_p=(W\cap X_p)^{\perp_\beta}               \tag{5}
\]
inside \(W\), since for \(x\in W\) pairing with \((t-1)X_p\) is the original pairing with \(X_p=X_p^\perp\). In the supposed case the right side is \(\langle p\rangle\). Thus \(t\) acts on \(X_p\) by an addition at \(p\), so centralizes \(D_p\) by faithfulness on \(X_p\). But then \(D_p\) preserves \(Q\) on \(W\), while some of its additions on \(p^{\perp_\beta}\) add \(p\) and change the norm. This proves (4). In fact (4) did not need uniqueness.

In the symplectic case no class vector lies in \(W'-W\). Otherwise for such a \(p\), membership \(v\in X_p\) for \(v\ne0\) in \(W\) is equivalent by mutuality to \(\hat v(p)=0\) by Symplectic §3. But \(v\mapsto\hat v(p)\) has nonsingular polar form \(\beta\) by Symplectic (5), since \(\eta(p)=1\). Its zeros span \(W\) but are not all of \(W\), impossible for \(W\cap X_p\). The spanning assertion uses \(m\ge4\), splitting off a hyperbolic pair and adjusting each norm in the complement by its sum.

Consider a class vector \(p\in F-W\), and put \(S=W\cap X_p\). By (5), \(S^{\perp_\beta}\le S\) since \(t\) preserves \(X_p\). Thus \(\dim S\ge m/2\). The set \(I\cap S\) is nonempty. In the orthogonal case a maximal totally isotropic subspace of the polar pairing inside \(S\) has dimension \(m/2\); the norm is linear there and has nonzero kernel. To see existence, extend the radical \(S^{\perp_\beta}\) by a Lagrangian of the symplectic quotient.

Pick \(v\in I\cap S\). Then \(p\in X_v\) and the image \(z\) of \(p\) in \(U_0\) is defined and nonzero. In the symplectic case \(p\in W'^\perp\) by \(p\in X_v\cap F\) as in Symplectic §3, and the preceding paragraph excludes \(p\in W'\). For every \(v\in I\cap S\) the vector \(z\) lies in \(Y_v\) or \(Y'_v\) respectively. These are the kernels of \(P_v^*\) or \(P_{\hat v}^*\) on \(U_0\), by the Clifford relations and the rank computation in Clifford §4. Thus the indicated vectors \(v\), or \(\hat v\), annihilate the same nonzero \(z\) under the Clifford action. They are pairwise perpendicular by the anticommutator formula.

In the symplectic case this gives \(\dim S=m/2\). In the orthogonal case it gives \(\dim S\le m/2+1\). Indeed if \(Q\) is nonzero on the radical of \(S\), a dual pair in the quotient can be independently corrected to a singular dual pair in \(S\). Hence in that case the quotient is zero. Otherwise the quotient has an induced quadratic form with no singular dual pair, so has dimension at most two, giving the bound.

On the other hand \((D_p)_v\) has index two in \(D_p\) since \(v\in X_p-\langle p\rangle\). By uniqueness it centralizes \(t\), as it fixes \(v\in I\). The conjugation of \(t\) on \(D_p\) is dual to its action on \(X_p/\langle p\rangle\). Thus by (5) and \(p\notin W\),
\[
                               m-\dim S\le1 .                           \tag{6}
\]
This is impossible in the symplectic case, and also in the orthogonal case for \(m\ge6\).

## 4. The minus four-space

Suppose \(m=4\) of minus type and \(p\in F-W\) is a class point as in §3. Write \(s\) for the conjugate in \(D_p\). By uniqueness \(t\) commutes with \(s\), so acts on the spaces and point groups for \(s\). Use subscripts \(s\) here to denote its construction in Clifford. Since \(p\in I_s\), the action of \(t\) on \(D_p/K_p(s)\) is its action on the anisotropic plane \(J=p^{\perp_{\beta_s}}/\langle p\rangle\) inside the four-space \(W_s\).

If \(t\) induces a nonidentity on \(J\), it swaps two norm-one vectors with pairing one, represented by \(a,b\in p^{\perp_{\beta_s}}\). The rank bound (6) on \(D_p\) then makes it fix \(K_p(s)\) pointwise. In the Clifford space \(Z_s\), it thus fixes the nonzero space \(K_p(s)/\langle s\rangle=\ker P_p\) pointwise. On that space the operator \(A_aA_b\) is defined and preserved as an endomorphism since both \(a,b\) are perpendicular to \(p\). Terms involving the addition of \(p\) to either representative vanish there. But conjugation by \(t\) would send this operator to \(A_bA_a=A_aA_b+1\), impossible on a pointwise fixed space.

Hence \(t\) induces the identity on \(J\). If it acts nontrivially on \(W_s\), it is a nonidentity orthogonal addition at \(p\) there, by the point stabilizer formula in Shared §1. Its differences then include \(p\), contradicting \(p\notin W\). Thus \(t\) fixes \(W_s\) pointwise.

Now every \(p'\in I_s\) is a class point fixed by \(t\) and exterior to \(W\) by (4) and disjointness. The rank bound (6) holds at each. For each corresponding \(K_{p'}(s)/\langle s\rangle\), the operator \(A_aA_b\) constructed with that point commutes with \(t\). It satisfies \(X^2+X+1=0\) since \(Q(a)=Q(b)=\beta_s(a,b)=1\), using the conjugate form. There is no invariant line for this operator. The difference of \(t\) on this space has rank at most one by (6), so is zero. Two such spaces for dual points span \(Z_s\). Thus \(t\) acts trivially on \(Z_s\) and also on the residual space \(U_{0,s}\) by transport through the invertible \(A_c\) at any norm-one \(c\in W_s\). By Clifford (8), \(t\in N_s\), impossible by §2 for minus sign. This exhausts the last fixed-point case.

In conclusion under uniqueness the class points fixed by \(t\) are exactly \(I\), and the same holds for all its conjugates. Yet (1) gives a different commuting conjugate \(s\). It preserves \(I\), of odd cardinality. In the symplectic case this is \(2^m-1\); in either orthogonal sign the number of zeros including zero is even, for example by summing the binary polynomial \(1+Q\) of degree two in \(m\ge4\) variables. Therefore \(s\) fixes a point of \(I\), putting it in \(I_s\), contrary to disjointness. This proves the first assertion of the theorem.

## 5. The exterior conjugate gives an upper bound

Suppose \(s\in\mathcal T\cap(D_v-N)\). Write \(r=m/2\). We first sharpen the divisibility in Clifford (1) in minus type to
\[
                                  2^r\mid 2k .                            \tag{7}
\]
Split off \(r-1\) hyperbolic pairs \(e_i,f_i\), leaving an anisotropic plane with basis \(a,b\). The commuting idempotents \(A_{e_i}A_{f_i}\) split \(Z\) into \(2^{r-1}\) simultaneous eigenspaces of equal dimension. Indeed \(A_a A_{e_i+f_i}\) is invertible, preserves \(Z\) and toggles the corresponding eigenvalue alone by the Clifford relations. On each eigenspace \(A_aA_b\) satisfies the irreducible quadratic \(X^2+X+1=0\), giving even dimension. This proves (7).

On \(W\) the action of \(s\) has difference rank two for a nonzero point parameter in \(v^{\perp_\beta}/\langle v\rangle\). The only other possibility is the transvection of rank one in the symplectic case. On \(U_0\) the differences are given by \(A_{\hat v}A_b\), by Clifford (9) and Symplectic §5, writing \(\hat v=v\) in even dimension. Here \(b\) is the orthogonal parameter perpendicular to \(\hat v\) in \(\Lambda\). The rank is \(k\) when \(Q'(b)=1\), in particular for the symplectic transvection with \(b=\eta\). This uses invertibility of \(A_b\) and the rank \(k\) of a singular operator from either summand. Otherwise \(\hat v,b\) span a totally singular plane and the rank is \(k/2\). To see this extend to two hyperbolic pairs and use the two commuting idempotents as in the preceding paragraph. There is a norm-one vector perpendicular to both pairs to use in the toggles, from the nonsingular complement when \(m\ge6\) and from \(\eta\) in odd dimension. Minus dimension four has no such singular plane. The product of the two singular generators is injective on the one joint eigenspace with both eigenvalues zero, with inverse on its image given by the reversed product of the two partners. It kills the other three spaces.

On the full \(V\), the rank of the difference is at least the sum of the ranks on the invariant sections given by the fixed space \(W\) or \(W'\), its perpendicular modulo it, and the dual section. This follows by lifting independent image vectors in successive quotients. In the symplectic case the rank on \(W'\) is at least the rank on \(W\). Thus
\[
 \begin{array}{ll}
                   m\ge4+k/2 &\text{for rank two on }W,\\
                   m\ge2+k   &\text{for rank one on }W .
 \end{array}                                                            \tag{8}
\]

## 6. Numerical check

In the orthogonal rows \(m\le2k\) by Clifford, \(2^{r-1}\mid2k\), and in minus type (7) applies. The upper bound is \(k\le 2m-8\). At \(m=4\) it is impossible. At \(m=6\) the range is \(3\le k\le4\) and divisibility by two leaves four. At \(m=8\) the range is \(4\le k\le8\) with four dividing \(k\), or eight in minus type. At \(m=10,12\) the bounds are \(k\le12,16\), respectively, leaving \(8,16\) in plus type and nothing in minus type. At \(m=14\) the lower bound \(2^{r-2}=32\) exceeds the upper bound 20 and doubles for each further increase of two while the upper bound grows by four.

In the symplectic case \(2^r\mid2k\) by Symplectic. For \(m\ge6\) both bounds in (8) imply \(k\le2m-8\), leaving just \(k=4,8\) at \(m=6,8\) respectively. For \(m=4\) the only possibility is \(k=2\), impossible since \(R/N=\operatorname{Sp}_4(2)\) acts faithfully on the plus four-space \(U_0\). Indeed any element of \(R\) acting trivially there acts trivially on \(Z\) by commutation with \(A_\eta\), then fixes all \(A_x\) by transport. The map \(x\mapsto A_x\) is injective by the anticommutator and invertibility at \(\eta\), proving faithfulness. The orders 720 and 72 for the symplectic and plus orthogonal groups follow from Shared §§2–3. This proves the table.

## 7. Checks and relation to the source

In §1 the odd subgroup need only be normalized by the specific point group. The fixed-line argument works on the whole cyclic subgroup produced there because that subgroup is invariant, not merely its image modulo the Frattini group. In §3 the rank of the action on \(X_p/\langle p\rangle\) uses \(p\notin W\). In §4 it is essential to distinguish the four-dimensional minus space from its anisotropic two-dimensional residue. In §5 the bound is a lower bound on a rank using a filtration, without assuming semisimplicity of a binary involution.

The numerical tests match the [orthogonal parameter list](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S8List.lean#L35-L87) and the [symplectic parameter list](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S9ThreeMain.lean#L57-L80) in the pinned source. The argument so far still requires a separate treatment of the internal plus-type case. Inputs are [Clifford](Clifford.md), SHA-256 **DD554594AAECAC03798982A117AE5343AD077E5287055F8080BD1DB89CF17B8E**, and [Symplectic](Symplectic.md), **7AC70AF39A9656E75FDF39459056102E15002D612F420B733D83AC9642C796DD**.
