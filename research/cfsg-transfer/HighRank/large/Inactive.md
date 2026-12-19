# An orbit of pairwise disjoint binary spaces

Assume [Exceptional §§1–2](Exceptional.md), with \(e_3(G)\le3\), and suppose now
\[
                        [U,A]=1,\qquad A=\Omega_1 Z(Q).
\]
Write \(k=\dim A\), \(d=\operatorname{ord}_p(2)\), and \(S\in{\rm Syl}_2(M)\). Since \(P_0\) acts freely, \(d\mid k\) and \(k\ge d\ge3\). Retain the proper-section catalogue assumption of [ActiveClosure](ActiveClosure.md) for the subsequent actor tests. This note produces a local test and a precise alternative when a maximum elementary subgroup crosses its core. In particular we do not assume that such a crossing always occurs.

## 1. The action on the centre

Distinct conjugates of \(A\) meet trivially. Indeed \(N_G(A)=M\) by maximality. For \(1\ne a\in A\) the centralizer \(C_G(a)\) lies in \(M\) since it contains \(U\). If \(a\) belongs to \(D=A^g\) as well, then \(C_G(a)\le M_D=M^g\). This puts \(U\le M_D\), contrary to local uniqueness unless \(M_D=M\). To see that equality then gives \(D=A\), use \(A=\Omega_1 Z(O_2(M))\). These same arguments show that \(S\) is Sylow in \(G\). Its centre lies in \(Z(Q)\), since \(C_M(Q)\le Q\), so its central involutions lie in \(A\). Any normalizer of \(S\) therefore belongs to \(M\). Use normalizer growth.

For a subgroup \(B\) acting linearly on a binary space \(V\), write \(d_V(B)=\operatorname{codim}_V C_V(B)\). If \(B\le M\) is elementary abelian at two and its image on \(A\) has rank \(v>0\), then
\[
                           v\le3,\qquad d_A(B)>v .                 \tag{1}
\]
The bound on \(v\) is Exceptional (2). In the action on \(A\) the image of \(P_0\) has order \(p\) and is normalized by all of \(M\), since \(Q\) acts trivially and the complement normalizes \(P_0\). The subgroup \(B_c\) centralizing this image has index at most two in \(B\). Its action rank is at most two, by using the kernel of the last factor \(\mathbf F_p^\times\) of Exceptional (1). If \(B_c\) acts nontrivially, its fixed space has codimension a positive multiple of \(d\) since it is \(P_0\)-invariant. This suffices if \(B_c=B\). Otherwise an inverting involution acts on that fixed space by exchanging opposite weights. The space is nonzero by 2-group action, and the inversion costs at least one more dimension. If \(B_c\) acts trivially, then \(v=1\) and the same inversion costs \(k/2\ge2\), using the even dimension forced by the exchange. This proves (1). In particular for \(k=3\) there is no nontrivial 2-action at all.

For any conjugate \(D\) we have
\[
                    D\cap M\ne1\quad\Longleftrightarrow\quad
                    D\le M\quad\Longleftrightarrow\quad [D,A]=1 .
                                                                    \tag{2}
\]
Suppose \(D\ne A\), and take \(1\ne b\in D\cap M\). Then \(C_A(b)\le M_D\) and has dimension at least \(k/2\). Reversing roles gives the same lower bound for \(D\cap M\). The groups \(D\cap M,\ A\cap M_D\) normalize each other, hence commute by trivial intersection. If any nonidentity member of \(D\cap M\) centralizes \(A\), then \(A\le M_D\). Otherwise \(D\cap M\) has faithful action on \(A\), contrary to (1) since its rank and the dimension it fixes are both at least \(k/2\). Thus \(A\le M_D\), and the reverse argument gives \(D\le M\). This proves (2). In particular, commuting of any nonidentity pair from two labels implies commuting of the whole labels. For distinct commuting \(D,A\) we still have
\[
                           p\nmid |M\cap M_D|                         \tag{3}
\]
by the last paragraph of Exceptional §4, which uses only its §§1–2 and the stated commutation.

## 2. An elementary orbit and its maximal intersection

There must be distinct commuting \(A,D\). Otherwise (2) means that every 2-group meeting \(A\) nontrivially lies in \(M\), by Sylow containment. As in ActiveClosure §4, characteristic two now puts every 2-local meeting \(A\) nontrivially in \(M\). This gives strong embedding by applying that conclusion to a common involution centralizer. All involutions in \(G\) are then conjugate by [II, Chapter 1](../../Embedding/01-reduction.tex). But the involution represented in \(L\) by the determinant-one antidiagonal with entries \(1,-1\) centralizes \(P_0\). Putting that involution into \(A\) puts a conjugate of \(P_0\) in \(M\), centralizing a nonzero member of \(A\). Conjugating within \(M\) into \(P\) gives \(P_0\) itself by weak closure, impossible by freeness.

Take such a pair, and a Sylow 2-subgroup \(S_D\) of \(M_D\) containing \(A\). It cannot lie in \(M\), since its central involutions would then be in both \(D\) and \(A\). Put \(T=S_D\cap M\). Then \(H=N_{S_D}(T)\) escapes \(M\), and all \(A^h\) for \(h\in H\) lie in \(M\). By (2) they commute with \(A\), hence pairwise by conjugation. Thus there exists an escape \(H\) with \(\langle A^H\rangle\) elementary. We can take \(H\) to be the full normalizer of this nonidentity elementary subgroup, as in ActiveClosure §1.

Choose such an escape maximizing the 2-part of \(|H\cap M|\). Conjugate by \(M\) to put a Sylow 2-subgroup \(T\) of \(H\cap M\) inside \(S\). It contains \(\langle A^H\rangle\). Every largest elementary subgroup of \(T\) contains \(A\) and centralizes it. Otherwise replacing that subgroup \(B\) by \(A C_B(A)\) increases its order by (1), or by the mere addition of \(A\) when it is centralized. Consequently
\[
                          A\le\Omega_1 Z(J(T)).
\]
In particular if \(T<S\) then \(N_G(J(T))\le M\), since it has elementary orbit product and contains \(N_S(T)>T\). Also \(T\in{\rm Syl}_2(H)\). This is clear if \(T=S\). Otherwise \(N_H(T)\le N_G(J(T))\le M\) and normalizer growth would contradict the choice of \(T\) as Sylow in \(H\cap M\).

Take \(X\) minimal in \(H\) containing \(T\) and escaping \(M\). Put
\[
 \begin{gathered}
 M_0=X\cap M,\quad C=\operatorname{core}_X(M_0),\quad R=O_2(X),
 \quad Y=X/R,\quad D_0=C/R,\quad Y_*=X/C,\quad M_*=M_0/C,\\
 W=T/R,\quad F=\langle A^X\rangle,\quad Z=C_A(R),
 \qquad V=\langle Z^X\rangle .
 \end{gathered}
\]
Here \(F\le R\) since it is normal elementary. We have \(1\ne Z\le V\le\Omega_1 Z(R)\) by conjugation on \(A\) by \(R\le T\). The labels \(A^x\) are indexed by the cosets of \(M_0\), and likewise \(Z^x\) since \(M_0\) preserves \(Z\) and \(Z\ne1\) lies in just one label. The permutation action on either set has kernel \(C\). In particular \(C_X(V)\le C\). The subgroup \(M_0\) is the unique maximal proper subgroup of \(X\) containing \(T\). As in ActiveClosure §2, normalizer growth via the Frattini argument gives \(C\cap T=R\), so \(D_0\) is odd. Identify \(W\) with its image in \(Y_*\).

## 3. The diagonal-space estimate

Assume that a largest elementary \(B\le T\) crosses \(R\). This holds if \(T<S\), since otherwise \(J(T)=J(R)\) normalized by \(X\) would contradict the normalizer condition in §2. Put
\[
 B_0=B\cap R,\qquad J=BR/R,\qquad j=r_2(J),\qquad
                              i=\log_2 |B_0:C_{B_0}(F)|.
\]
Then
\[
                   d_V(J)\le j,\qquad
                   j\ \ge\ k+\lceil i/3\rceil.                   \tag{4}
\]
For the first inequality compare \(B\) with \(V C_B(V)\), using \(V\le Z(R)\) and \(B_0\le C_B(V)\). Comparing instead with \(F C_B(F)\) gives \(d_F(B)\le j+i\), since \(C_B(F)\le C\cap T=R\).

Fix \(b\in B-B_0\). It moves at least one label as a subgroup. Write \(\mathcal D\) for all labels moved by \(b\), and \(E\le B_0\) for the common pointwise kernel on them. Write \(i_1=\log_2|E:C_{B_0}(F)|\) and \(i_2=\log_2|B_0:E|\). Every element of \(B_0\) preserves each label, though it may move its vectors. Passing from \(E\) successively to its kernels on labels where the action is nontrivial loses at most three group ranks each time and gains at least one more dimension than that loss in the fixed space, by (1). The gain on a label is a lower bound on the gain on the whole space by inclusion of the label. Thus
\[
                            d_F(E)\ge i_1+\lceil i_1/3\rceil .
\]
Inside \(C_F(E)\), adjoining \(b\) costs at least \(k\) fixed dimensions because any \(D\in\mathcal D\) and \(D^b\) meet trivially. Next the space \(C_F(\langle E,b\rangle)\) contains the diagonals
\[
                         \{v+v^b:v\in D\},\qquad D\in\mathcal D .
\]
They are \(B_0\)-invariant copies of the respective \(D\), since \(B\) is abelian and \(B_0\) preserves each \(D\). The joint kernel on these diagonals in \(B_0\) is \(E\). Thus imposing \(B_0\) now costs at least \(i_2+\lceil i_2/3\rceil\) more fixed dimensions, by the same iteration. Summing and comparing with \(j+i\) proves (4). No independence of three or more labels or of the diagonal subspaces is asserted.

## 4. A normal 2-subgroup at the point stabilizer

Put \(W_0=(T\cap Q)R/R\), a normal subgroup of \(M_0/R\), since \(M_0\cap Q\) is a normal 2-group there before passage to the quotient and is contained in \(T\). It commutes with \(D_0\) by coprime orders and normality. In the crossing case \(J\cap W_0\) has rank at least \(j-2\), since \(B\) centralizes \(A\) and its image in \(M/Q\) consequently centralizes the faithful action of \(P_0\). Its projection on the last factor of Exceptional (1) is trivial. As \(j\ge k\ge3\), this gives \(W_0\ne1\).

If there is no crossing, then \(T=S\) and again \(W_0\ne1\). Otherwise \(Q\le R\), forcing \(V\le\Omega_1 Z(R)\le\Omega_1 Z(Q)=A\) by \(C_M(Q)\le Q\), contrary to the distinct labels. In either case the normal closure of \(W_0\) in \(Y\) centralizes \(D_0\) and its image in \(Y_*\) contains every minimal normal subgroup if there is only one. More precisely each minimal normal \(N\) in \(Y_*\) satisfies \(Y_*=NW\) by the unique-maximal condition and core-freeness. If \(N\) is abelian then it is elementary of odd order and \(M_*=W\), with \(W\) acting faithfully and irreducibly, by the same argument as [Actors §2](Actors.md). If it is nonabelian the direct-product, uniqueness and faithfulness argument there applies with \(W\) in place of \(W_*\). Thus \(N\) is unique in either case. The inverse image of \(N\) **within this normal closure** is therefore a central extension of \(N\) by its intersection with \(D_0\). This yields the central preimage needed for the odd-rank tests without assuming \(W\triangleleft M_*\).

The remaining alternative if no crossing occurs has
\[
                T=S,\qquad J(S)=J(R),\qquad J(S)\not\le Q .           \tag{5}
\]
Indeed \(J(S)\le Q\) would give \(J(S)=J(Q)\triangleleft M\) and \(N_G(J(S))=M\), impossible since \(X\) normalizes \(J(R)\). This is a separate case. It is not ruled out by (4).

The intersections, ranks and operator kernels here are tested on finite lists from the group. Choosing \(H\) uses only subgroup tests and the elementary orbit condition. The comparison in (4) takes at most \(\log_2 |B|\) strict steps and computes fixed spaces by binary elimination. No induction over a family of section certificates occurs.
