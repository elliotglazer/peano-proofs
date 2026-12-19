# The two actions on the controlled center

Use [SquareCrossing](SquareCrossing.md) including the ordinary and order-five cases. Write \(Q=O_2(H), V=\Omega_1 Z(Q), A=\Omega_1 Z(U)\), \(Z=\Omega_1 Z(T)\), \(N=C_P(A)\), \(P_0=P/N\), and use \(\Sigma\) and \(\sigma\) of [VisibleSquare](VisibleSquare.md). Recall
\[
    s\in\Sigma^2,\quad \langle s\rangle=\Omega_1(\Sigma^2),\qquad
   1<[P,s]\le N,\qquad r_3(N)\ge2.
\]
Thus every nontrivial subgroup of \(A\) has normalizer in \(H\). Also \(A=C_V(U)\) and \(Z=C_A(T)\), since \(Q\le U\), \(C_H(Q)\le Q\) and \(C_G(U)\le U\).

**Theorem.** Either \(P\) centralizes \(A\), or \(A\) has order four and \(P\) is transitive on its three nonzero vectors. In the latter case the image of \(P\rtimes\Sigma\) is \(S_3\) and \(|Z|=2\).

The point is to obtain a sign on the top of \(P_0\) even if there are higher-dimensional irreducible \(\Sigma\)-constituents on the top of \(P\).

## 1. Producing a linear sign

Suppose \(P_0\ne1\). In the ordinary case \(P=[P,\Sigma]\), since a trivial constituent in \(P/\Phi(P)\) would give a forbidden quotient of order three by [Three, §1](Three.md). In the order-five case write \(P=J C\) with \(J\) extraspecial and \(C\) central cyclic as in [Abelian, §2](Abelian.md). Then \(J\le[P,s]\) since \(s\) acts negatively on \(J/Z(J)\), and the involutions of \(\Sigma\) other than \(s\) invert \(C\). Thus again \(P=[P,\Sigma]\), and \(P_0\) is cyclic in this case. Every sign quotient of \(P_0/\Phi(P_0)\) then yields an \(S_3\)-quotient of \(H\). Indeed the sign is nontrivial, the group of order five centralizes \(P/J\), and \(H/K\) splits over the normal Sylow three by Schur–Zassenhaus. One may choose the complement to contain \(\Sigma\) by Sylow conjugacy. In the ordinary case the same conclusion is immediate from the given split quotient.

If \(P_0\) is cyclic there is already such a sign. Suppose \(P_0\) noncyclic, so we are in the ordinary case. Put
\[
 I=C_\Sigma(P_0),\qquad U_*=\sigma^{-1}(I)\cap T,\quad
             A_*=C_A(I)=\Omega_1 Z(U_*),\qquad S_*=\Sigma/I .
\]
The equality for \(A_*\) uses \(C_G(U)\le U\). The group \(P\) preserves \(A_*\), and \(P_0\) acts faithfully on it. Indeed the moving part in \(A\) of any member of \(P_0\) centralizing \(A_*\) would be \(I\)-invariant and have a nonzero fixed vector, impossible by coprime decomposition. Also \(C_P(I)\) normalizes \(U_*\) and surjects onto \(P_0\) by coprime action. Thus \(N_H(U_*)\) has elementary 3-rank at least two, since a 3-group mapping onto a noncyclic group is noncyclic.

We claim that some elementary \(B\le S_*\) of positive rank satisfies
\[
                           d_{A_*}(B)\le r_2(B).                      \tag{1}
\]
Suppose strict inequality in the opposite direction throughout. Apply [CentralStrict, §§1–3](CentralStrict.md) through (6) there with \(U_*,A_*,S_*\) as here. For clarity we justify the inputs to that comparison.

* We have \(C_G(Z)\le H\), \(Z=C_{A_*}(T)\), and by strictness all largest elementary groups in \(T\) lie in \(U_*\). Their join has normalizer in \(H\) by \(C_P(I)\). The offender over \(T\) therefore gives the natural quotient \(\mathrm{SL}_2(2^n)\) with \(n\) odd, \(M=N_X(T)\), \(T=LR=U_*R\) for \(L\) a largest elementary group crossing \(R=O_2(X)\).
* The label maps \(T_i\to S_*\) and kernels \(U_{*i}\) are transported consistently since the projection is the restriction of an abelian quotient of \(H\). The comparisons giving \(A_*\le R\), the elementary span of all its translates and (3)–(5) there involve ranks of elementary **images** only. In particular no complement to \(I\) or elementary structure on \(S_*\) is required.
* The proof of (6) there uses the other-label translations and their transitivity. For three labels the preceding codimension-one test already suffices here since all subgroups of \(A_*\) are controlled and \(\dim A_*\ge2\). With more labels (6) implies \([A_{*i},R]\) is centralized by the group of translations lifted in \(L_j\) at any different label \(j\).

But \(R\) maps onto \(S_*\), which acts nontrivially on \(A_*\) as it acts faithfully on the nontrivial \(P_0=[P_0,\Sigma]\). Thus \(L_j\le H_i\), impossible since its translations move label \(i\). This proves (1).

Use the weight calculation in [LocalPlane, §2](LocalPlane.md) on \(P_0\rtimes B\). A \(B\)-invariant self-centralizing abelian normal subgroup of \(P_0\) has order-three layer on which \(B\) acts faithfully. The orbit costs on the occurring individual weights are at least \(2^h-1\) for orbits of size \(2^h\), and the sum of the ranks \(h\) is at least \(r_2(B)\) by faithfulness. Equality in (1) forces independent exchanges of pairs with multiplicity one and no additional displacement. Thus some member of \(B\) acts as a transvection on \(A_*\), moving the image of \(P_0\). The three-transvection calculation of VisibleSquare §1 gives a plane in \(A_*\) transitive off zero under \(P\). The plane is invariant under \(T\) since \(S_*\) is abelian and normalizes \(P_0\) on \(A_*\). Conjugation on the cyclic image of \(P\) on this plane gives the required linear sign \(\alpha\) of \(\Sigma\) on a quotient of \(P_0/\Phi(P_0)\).
