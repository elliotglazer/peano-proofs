# Opposite roots and transition formulas at width sixteen

Assume the width-sixteen hypotheses and conclusions of [HalfSpin](HalfSpin.md). We use [SpinFusion](SpinFusion.md) for connectivity. Continue the notation of [RootPairs](RootPairs.md) and [Transitions](Transitions.md), with \(w=16\), \(H=\mathrm{GL}_6(2)\) and \(\Gamma=\Omega^+_{12}(2)\) in the half-spin action.

**Theorem.** The conclusions (1)–(2) of RootPairs and (1)–(6) of Transitions hold at this width with the indicated local data. In particular opposite roots \(x,d\) exist, \(|xd|=3\), \(S=C_G(x,d)\) maps isomorphically to \(\Gamma_x\), and \(G=\langle Q_x,Q_d\rangle\). For the matched sections \(p\mapsto y_p,z_p\) and \(p\perp q\) we have \([y_p,z_q]\in S\) with image in \(D_q\) given by the evaluation \((p,-)|_{X_q/\langle q\rangle}\).

## 1. The ordered quadruple and primitivity

Use \(x\sim y\sim z\sim d,\ [x,z]=y,\ [d,y]=z\) as in RootPairs. For fixed \(y,z\), put
\[
 T=\langle y,z\rangle,\quad K=Q_y\cap Q_z,\quad
 R=C_{Q_y}(z) C_{Q_z}(y),\quad J=C_G(x,y,z,d),\quad P=J\cap R.
\]
The argument of RootPairs §1 applies as follows. The quotient \(C_G(y,z)/R=H\) is centerless because the only invertible matrix commuting with every elementary addition is the identity. It acts on \(K/T\) and its dual as the two second exterior powers, with no fixed nonzero vectors by elementary additions on three distinct indices. These are exactly the sections \(K/T\) and the two direct summands of \(R/K\). The \(2^{16}\) choices each of \(x,d\) are transitive together under \(R\) by regularity on opposites from HalfSpin and the independent toggles by \(z,y\). Hence \(J/P=H,\ P=C_K(x,d)\to K/T\) is bijective of rank fifteen. As in RootPairs §1 the cube of \(xd\) acts trivially on \(T\), and maps to the center of \(H\) because \(x,d\) act trivially on \(C_G(y,z)/R\). It belongs to \(R\), is centralized by \(J\), hence is in \(T\) by the fixed-space tests. It is trivial since \(xd\) acts on \(T\) as a three-cycle.

The injection in RootPairs §2 uses only freeness of a point group on dual vectors, complementarity of the two tangent spaces in [Opposites](Opposites.md), and the fact that neither \(y\) nor \(yx\) centralizes \(d\). These hold without change. In particular \(J\) maps isomorphically to the stabilizer of the vector of \(y\) in \(\Gamma_x\), by its order \(2^{15}|H|\). The group \(S=C_G(x,d)\) injects as well, since a nontrivial intersection with \(Q_x\) would give one of the two lifts of that vector by the unique fixed line of its point group.

The \(\Gamma_x\)-action on the pure spinors is primitive. Indeed the orbits at one annihilator \(A\) are indexed by intersection dimension \(i=0,2,4,6\) by HalfSpin §5. In any of the first three orbits take the representative with the first \(i\) insertions and the last \(6-i\) deletions in the annihilator. Applying the shear on the last two insertion coordinates preserves \(i\) and gives a second member whose annihilator meets the first in dimension four. Thus a nontrivial invariant equivalence relation identifies some pair meeting in dimension four, then every such pair by transitivity. The corresponding graph is connected by interchanging two coordinate pairs at a time and transporting by the stabilizer of \(A\). This proves primitivity.

## 2. The extra root in \(P\)

In \(V_y\) let \(v,u\) be the vectors of \(z,x\) respectively. The group \(P\) projects bijectively to \(X_v\cap u^\perp\). Choose \(a\in P\) above a rank-two residue. Then \(a\) is a root and \(y,z\in Q_a\), as in RootPairs §3. We check the two natural shears in \(\Gamma_a\).

The point group at \(y\) in \(\Gamma_a\) has parameter space dual to \((Q_y\cap Q_a)/\langle y,a\rangle\). Its member \(\bar x=\pi_a(x)\) has parameter given by commutation with \(x\) in \(Q_y\), nonzero since \(z\in Q_y\cap Q_a\) and \([x,z]=y\). This is the fiber parameter at the point of \(a\) in \(V_y\), so is rank two by HalfSpin §2. This rank is intrinsic in both charts. The class residues in the common space are identical by the independent lift toggles, and their evaluation counts distinguish all three ranks on the dual by HalfSpin §3. Thus \(\bar x\) is a natural plane shear by HalfSpin §4, and likewise \(\bar d\).

Write \(E,F\) for the two natural shear planes in the hyperbolic twelve-space at \(a\). They pair nonsingularly because the product has order three on the vectors of \(y,z\). Indeed write the two natural differences as \(B,C\). If the cross pairing has rank zero or one then \(BCB=CBC=0\), since on the two coefficient positions the intervening matrix is a two-by-two cross matrix times the alternating swap matrix times the transpose, which vanishes at determinant zero. With \(B^2=C^2=0\) the product is then unipotent, impossible for order three. Thus \(E,F\) constitute two dual hyperbolic pairs.

On the spin space choose these as first two insertion and deletion positions. The two shears act as \(1+c(e_1)c(e_2)\) and \(1+c(f_1)c(f_2)\). Their product of order three has fixed space
\[
                 U=\bigwedge^1 E\otimes S_0
\]
where \(S_0\) is the appropriate eight-dimensional parity space of the four residual positions. Indeed the empty and full products of the first two positions form the moving natural two-space, and the individual letters are fixed. An adapted basis may exchange total parity, which does not affect either assertion. Thus \(U\) has dimension sixteen and is fixed pointwise by both factors. It is nonsingular for the original polar pairing by odd averaging.

## 3. Lifts of the residual action

Put \(g=xd\). In \(D=C_{Q_a}(g)\) over \(U\), conjugation by \(x\) is measured by the linear functional of RootPairs (4), invariant under \(J_a=C_J(a)\). The subspace
\[
                       U_0=(P\cap Q_a)/\langle a\rangle\le U
\]
is totally singular. We calculate it in the chart at \(y\). Take \(v\) to be the volume, \(u\) the empty product and the vector \(a'\) of \(a\) equal to \(e_3e_4e_5e_6\) by the rank-two transitivity of \(H\). Its annihilator is obtained from the insertion six-space by exchanging the first two insertion positions with the two deletions. The two point groups \(D_v,D_{a'}\) are the groups of natural shears supported on their respective annihilators. Their intersection consists of the alternating matrices on the four common positions. Indeed for such an elementary shear its difference image has to lie in both annihilators, which forces the asserted support by the alternating matrix formula. Conversely each shear on that common subspace is in both groups.

By the annihilator identity in [Lift §1 (1)](Lift.md), the corresponding intersection in \(X_v/\langle v\rangle\) consists of the alternating forms with the last four-by-four block zero. The proof of that identity up to the equality of annihilators uses incidence alone. Since \(y,z\in Q_a\), the isomorphism \(P\to K/T\) identifies \(P\cap Q_a\) with this nine-space. Factoring by the coordinate pair \(12\) of \(a'\) leaves eight dimensions on which \(\mathrm{GL}_2(2)\times\mathrm{GL}_4(2)\) acts by the tensor product of the two natural or dual modules. These actions are supplied by \(J_a\), because \(J\to H\) is onto and the section \(P\to K/T\) is equivariant and bijective. The first factor alone has no nonzero fixed vectors on this space or its dual. Thus \(U_0\) is its own perpendicular and \(U/U_0\simeq U_0^*\), with no invariant linear functional on \(U\). This proves that \(x\), and then \(d\), centralize \(D\).

Inside the natural group at \(a\), the even orthogonal group on the residual eight-space centralizes \(\bar x,\bar d\). Some odd-order element of this group moves the vector of \(y\). In fact the moving space of \(\bar g\) is the tensor product of the moving natural two-space on the first two positions with the opposite residual spin parity. The vector of \(y\) is nonzero there since its three translates sum to zero. Neither residual parity has a fixed nonzero vector under the residual group. Indeed pair insertion operators force every surviving term to omit at most one of the four indices, while pair deletion operators force it to contain at most one. The residual group is generated by odd-order elements since it is perfect by [SpinModels §4](SpinModels.md), and the quotient by the subgroup generated by odd-order elements is a 2-group by Cauchy's theorem.

The lifting argument of RootPairs §5 now applies verbatim. In detail, lift this odd-order element to \(C_{M_a}(g)\) by Sylow conjugacy in \(Q_a\langle g\rangle\), then kill the 2-part by a power preserving the chosen image. For that lift \(b\), \(x^{-1}x^b\) lies in \(D\) since \(x,x^b\) invert \(g\) and have the same projection. It belongs to \(Z(D)=\langle a\rangle\) since both centralize \(D\). Odd order and \(a^b=a\) give \(x^b=x\), hence \(d^b=d\). Further \(y^b\ne y\), while \(y^b\in Q_a\) excludes \(yx\). We have produced a member of \(S\) moving the vector of \(y\) at \(x\). Primitivity in §1 proves \(S\simeq\Gamma_x\). The regular opposite action of \(Q_x\) and the unique matched lifts at a fixed opposite pair follow as in RootPairs §6 by transitivity of the quadruples and the isomorphism on \(J\).

## 4. Transition and comparison

Use \(n=xdx\), and write \(y_p,z_p=y_p^n\) for the matched roots. The proof of [Transitions §§1–2](Transitions.md) applies, with two checks. The comparison between the homomorphism \(q^\perp/X_q\to D_q\) obtained by conjugating by \(z_q\) and the evaluation map requires that an invertible endomorphism of \(\bigwedge^2 A\) commuting with \(\mathrm{GL}(A)\) be the identity. The stabilizer of \(e_1e_2\) fixes just its line. Indeed the two block groups on the first two and last four positions remove the fixed spaces in the mixed block and the second exterior power of the last block, by elementary additions. The decomposable pairs span and are one orbit. This proves the required commuting-ring statement. The generation argument uses the connectivity now proved in SpinFusion. We obtain
\[
 \begin{gathered}
      x^{z_p}=x y_p,\quad d^{y_p}=d z_p,\qquad G=\langle Q_x,Q_d\rangle,\\
      p\perp q\quad\Longrightarrow\quad
      [y_p,z_q]\in S,\qquad
      \pi_x([y_p,z_q])=(p,-)|_{X_q/\langle q\rangle}\in D_q .
 \end{gathered}
\]
Dual \(p,q\) give an opposite pair \(y_p,z_q\) by the chain through \(x,y_q\), with product of order three.

For the comparison in Transitions §3 the two hyperplanes are spanned with the required common basis by HalfSpin §§1–3. The only further geometric point is the lift rule at \(p,q,p+q\in\mathcal O\). In this case \(p,q\) belong to \(X_{p+q}\). Take \(p\) to volume and \(q\) to the coordinate monomial of intersection dimension \(i=0,2,4\). If \(i=0,2\), the equation \(c(a+f)(p+q)=0\) with \(a\) in the insertion space and \(f\) in the deletion space forces \(f=0\) from the degree-five part and then \(a\) in the \(i\)-space of the product \(q\). This gives an annihilator of dimension \(i<6\), excluding a pure vector. Therefore \(i=4\), \(q\in X_p\), and by the addition rule \(p+q\in X_p\cap X_q\). Mutuality now gives the assertion. Consequently in both compared groups the matched lifts of \(p,q\) commute with the opposite lift of \(p+q\), so their product is precisely the matched lift of that sum. This supplies (6) of Transitions. Its central-bit formula (5) and the two-hyperplane proof of (4) then hold with no change. The step splitting a point outside both hyperplanes uses a rank-two residue of nonzero evaluation, available since the alternating pairs span.

## 5. Inputs and limits

The full centralizer lifting uses a sixteen-dimensional fixed space, not the eight dimensions of the width-ten case. The common subgroup in §3 is a nine-space before factoring by its marked root. Omitting that factor would give the wrong dual dimension for the lift obstruction. In §4 both spin parities have the same dimension, but the proof of the line rule takes the chosen volume and empty product in the same parity as in HalfSpin.

The main new inputs are [HalfSpin](HalfSpin.md), SHA-256 **AE6A09E5C95D6B519225AC2021B9F63E2F0FB0482DB8A5E28C471908AB7CC62A**, and [SpinFusion](SpinFusion.md), **75B1C9000748A05C8AD8A13490C5EF145F09F5EEFF2A40CF2DEED9BEF8459BBB**. The conclusion gives the comparison mechanism. The root matrices themselves must still be identified for the width-sixteen tag.
