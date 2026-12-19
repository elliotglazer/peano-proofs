# Opposite roots and both parabolics at width twenty-eight

Use [Freudenthal](Freudenthal.md) and [CubicFusion](CubicFusion.md). We retain the notation of [RootPairs](RootPairs.md) and [Transitions](Transitions.md), with \(w=28\), \(\Gamma\) the binary 56-dimensional \(E_7\) matrix group and \(H\) the binary 27-dimensional \(E_6\) matrix group.

**Theorem.** The conclusions (1)–(2) of RootPairs and (1)–(6) of Transitions hold at this width. In particular there are opposite roots \(x,d\), their product has order three, and
\[
    S=C_G(x,d)\simeq\Gamma_x,\qquad M_x=Q_x\rtimes S,\qquad
                           G=\langle Q_x,Q_d\rangle .
\]
The matching of the two lifts and the mixed commutators are specified below.

## 1. The ordered chain

Take adjacent roots \(y,z\) and choose \(x\sim y,\ z\sim d\) with
\[
                         [x,z]=y,\qquad [d,y]=z.
\]
In the chart at \(y\) this means that the vectors of \(x,z\) are opposite. At \(z\) use the analogous pair \(d,y\). Put
\[
 \begin{gathered}
  T=\langle y,z\rangle,\qquad K=Q_y\cap Q_z,\quad
  R=C_{Q_y}(z) C_{Q_z}(y),\qquad C=C_G(y,z),\\
  J=C_G(x,y,z,d),\qquad P=J\cap R .
 \end{gathered}
\]
By the two-core calculation of RootPairs §1 we have \(C/R=H\). On \(K/T\) it acts by the dual 27-space, and on \(R/K\) by two copies of the 27-space, given by the extraspecial pairings. None of these has nonzero fixed vectors by the three nontrivial orbits of [CubicOrbit §1](CubicOrbit.md). Also the commuting ring of \(H\) on either 27-space consists only of scalars. In the coordinates of [Cayley (2)](Cayley.md), a vector fixed by the stabilizer of the first coordinate must have vanishing ten-space component by the block orthogonal group, and then vanishing spin component by the full spinor pairing in the additions. Thus the only fixed vectors are in the first line. All weight vectors are conjugate and span. The transposed matrix group has the same image, giving the assertion for the other space as well. In particular \(Z(H)=1\).

There are \(2^{28}\) choices for each end, independently, by CubicOrbit and the two lifts. The two factors of \(R\) act on the opposite vectors at the other ends by the regular point groups and on those at their own ends trivially. Then \(z,y\) toggle the two lifts independently. Thus the chains form a single orbit and the stabilizer of the ends in \(R\) is \(P=C_K(x,d)\) by this regularity. We have \(J/P=H\), and \(P\to K/T\) is an isomorphism, since \(|R|=2^{83}\) by the orders of the two factors \(2^{56}\) and the intersection \(2^{29}\), and \(P\cap T=1\).

The two transpositions on \(T\) induced by \(x,d\) normalize \(C\). Conjugation by \(x\) changes a member of \(C\) by an element of \(Q_y\cap C\) and likewise \(d\) changes it by an element of \(Q_z\cap C\). Thus \(x,d\) normalize \(R\) and induce the identity on \(C/R\). Their product cubed belongs to \(C\) and has central image in \(H\), hence belongs to \(R\). As \(J\) centralizes this cube the fixed-space tests on \(R/K,K/T\) put it in \(T\). The product \(xd\) cycles \(T^\#\), so the cube is one.

Write \(p\) for the vector of \(y\) at \(x\). RootPairs §2 now gives
\[
             S\cap Q_x=1,\qquad \pi_x(J)=(\Gamma_x)_p .
\]
For clarity, a member of \(Q_x\cap J\) acts in the point group at \(x\) in the chart at \(y\) and fixes the opposite \(z\). By freeness it belongs to \(Q_y\), hence to \(P\). The common core of \(x,y,z\) is \(\langle y\rangle\) by the complementary tangent spaces at \(y\), and \(y\) does not commute with \(d\). Thus \(J\) injects, and its order gives the stated point stabilizer. A nontrivial \(S\cap Q_x\) would then contain a lift of \(p\), by the unique fixed line of \(D_p\) and \(x\notin S\). Neither lift commutes with \(d\), since \(y\) does not and \(yxd\) has order three by the action on \(T\). By Freudenthal §2 we need only move \(p\) by a member of \(S\) to obtain all of \(\Gamma_x\).

## 2. The third centralizer

In \(V_y\) let \(v,u\) be the opposite vectors of \(z,x\), respectively. The vectors of \(P\) give exactly \(E=X_v\cap u^\perp\), by \(P\to K/T\) and commutation with \(x\). Choose \(a\in P\) above a rank-one vector \(a'\) of \(E\). It is a root by CubicOrbit and \(y,z\) belong to \(Q_a\) by mutuality.

In \(\Gamma_a\) the image \(\bar x\) is a marked point group member. Indeed \(x\in C_{Q_y}(a)\), and the corresponding parameter is its commutator functional on \((Q_y\cap Q_a)/\langle y,a\rangle\) in \(Q_y\). At \(y\) this is the perpendicular fiber parameter of \(u\) at \(a'\). It is nonzero since \(z\in Q_y\cap Q_a\) and \([x,z]=y\), so has rank one by CubicOrbit. The same dual rank is obtained at \(a\), since the common quotient has exactly the same class residues in both charts. For an occurring residue all four lifts are roots by the two lift toggles. Evaluating on the common set distinguishes the three dual ranks by CubicOrbit (2). At \(z,a\) the identical argument with \(d\) uses \(y\in Q_z\cap Q_a\) and \([d,y]=z\). Thus \(\bar x,\bar d\) are both root involutions of the binary \(E_7\) group by Freudenthal §3.

They have product of order three on the plane of \(y,z\) in \(V_a\), since the images there are the two distinct elementary additions. These two matrix involutions can be taken simultaneously to the letters \(X_\theta,X_{-\theta}\) of [E7Closure (1)](E7Closure.md). Conjugate the first to \(X_\theta\), and write the second as a conjugate of that same letter. In the triangular cell of the conjugating element the positive factors centralize \(X_\theta\), by the root sum test. Consequently after a further conjugation centralizing the first letter the second has the form \(X_\alpha\) for a root \(\alpha\). If \(\alpha\ne-\theta\), the two letters are equal, commute, or have central involutory commutator by E7Closure §1. In each case their product has order dividing four. This proves the simultaneous assertion.

Use now the list of 56 weights in CubicFusion §2, before the change to the seven axes. The 32 positions \(\lambda_J\) for odd \(J\) are fixed by both letters. The remaining positions come in twelve pairs \(\pm\epsilon_i+\theta/2,\ \pm\epsilon_i-\theta/2\) with the same first sign in each pair. On each pair the two letters act by the two elementary additions. Thus for \(g=xd\),
\[
            U=C_{V_a}(\bar g)
\]
has dimension 32, is fixed pointwise by both factors, and is nonsingular for the polar form by averaging over the three-cycle.

## 3. Removing the sign on the fixed space

As in RootPairs (4), \(D_0=C_{Q_a}(g)\) maps onto \(U\) because an element of order three cannot exchange two lifts. The sign of the action of \(x\) on \(D_0\) is a linear functional on \(U\) invariant under \(J_a=C_J(a)\). Consider its restriction to
\[
                     U_0=(P\cap Q_a)/\langle a\rangle\le U .
\]
This is totally singular by elementary abelianness of \(P\).

To determine this subspace, use the coordinates of Freudenthal §3 in \(V_y\) with \(v\) at \(\omega\) and \(a'\) at the dual coordinate \(e_t\) of the distinguished weight \(t=P_1^+\), by rank-one transitivity. Under \(P\to K/T\), the subgroup \(P\cap Q_a\) corresponds to \((X_v\cap X_{a'})/\langle v\rangle\), because both \(y,z\) belong to \(Q_a\). That space has basis \(e_t\) and the sixteen spin positions. Indeed the other dual coordinates have weight \(-m_b\) with pairing
\[
                 (-m_b,-m_t)=(b,t)+1/6
\]
equal to \(1/2\) exactly at the sixteen spin positions, by the weight test of Freudenthal §3. Factoring by \(e_t\) gives \(U_0\) of dimension sixteen.

The full stabilizer of \(e_t\) in \(H\) is induced by \(J_a\), since \(P\to K/T\) is equivariant and bijective. On the sixteen positions it includes the block spin actions for the ten-dimensional hyperbolic space of Cayley §§1–3, using the common matrix image on the dual. This half-spin space and its dual have no nonzero fixed vector. Pair insertions require a surviving monomial to miss at most one position, and pair deletions require it to contain at most one, impossible on five indices. The opposite parity has the same test and is the dual by complementary monomials. Hence \(U_0=U_0^\perp\) inside \(U\), and \(U/U_0\simeq U_0^*\) also has no nonzero invariant functional. This proves that \(x\), and then \(d\), centralize \(D_0\) elementwise.

## 4. Moving the point

The subgroup of the degree-zero roots of E7Closure (1) centralizes the two letters \(X_\theta,X_{-\theta}\). On the moving 24-space of \(\bar g\) it has two invariant twelve-spaces, indexed by the sign of \(\theta/2\). Neither has a nonzero fixed vector, since for each position some root \(\pm\epsilon_i\pm\epsilon_j\) shifts it and each shifted target has unique source for that letter. This subgroup is generated by odd-order elements. Indeed it is perfect since each coordinate root is a sum of two such roots with pairing \(-1\), using a third index, so each letter is a commutator. The quotient by the normal subgroup generated by all odd-order elements is a 2-group by Cauchy's theorem and taking powers, hence trivial.

The vector of \(y\) in \(V_a\) lies in the moving space since its three translates under \(g\) sum to zero. Thus some odd-order member of that subgroup moves it. Lift the member to \(b\in M_a\) centralizing \(g\), of odd order, by Sylow conjugacy in \(Q_a\langle g\rangle\) and killing the 2-part of the lift by a power congruent to one modulo its projected order. The Sylow adjustment restores \(g\) itself because the two generators of its group have different images.

The element \(x^{-1}x^b\) belongs to \(D_0\) since it projects trivially and \(x,x^b\) both invert \(g\). They both centralize \(D_0\), so this element is in \(Z(D_0)=\langle a\rangle\) by nonsingularity on \(U\). As \(b\) has odd order and fixes \(a\), it fixes \(x\), hence also \(d\). Thus \(b\in S\). It moves \(y\), and \(y^b\in Q_a\) excludes \(yx\) since \(\bar x\ne1\). Hence it moves \(p\), proving \(S\simeq\Gamma_x\).

The regular action of \(Q_x\) on the opposite roots at \(x\) and the unique matched sections \(y_p,z_p=y_p^n\) for \(n=xdx=dxd\) now follow from the transitivity on chains and the isomorphism on \(J\), as in RootPairs §6. These sections are equivariant for \(S\) and satisfy \(x^{z_p}=xy_p,\ d^{y_p}=dz_p,\ [y_p,z_p]=1\).

## 5. The comparison formulas

For \(p,q\) pure and perpendicular,
\[
       [y_p,z_q]\in S,\qquad
       \pi_x([y_p,z_q])\in D_q\quad\hbox{of parameter}\quad
                          (p,-)|_{X_q/\langle q\rangle}.
\]
Indeed the homomorphism of Transitions §1 from \(C_{Q_x}(y_q)\) by conjugation by \(z_q\) followed by \(\pi_x\) has kernel \(Q_x\cap Q_{y_q}\) and induces an equivariant isomorphism \(q^\perp/X_q\to D_q\). The commuting-ring calculation of §1 makes this exactly evaluation. For polar pairing one the chain \(y_p,x,y_q,z_q\) shows \(y_p,z_q\) are opposite. The interchange word \(y_p z_q y_p\) takes \(x\) to \(y_q\), so \(\langle Q_x,Q_d\rangle\) reaches all neighbors and hence every root by CubicFusion. Simplicity gives generation.

For the comparison in Transitions §3, a pure sum of two pure vectors implies that each lies in the tangent space at the sum, by CubicOrbit §4. This proves the lift identity (6) there by commutation with the opposite lift at their sum. The two hyperplanes and their common perpendicular have the required bases of pure vectors by the weight coordinates in Freudenthal and transitivity on opposite pairs. For a pure vector outside both hyperplanes the splitting argument of Transitions uses regularity on opposites and a rank-one residue of nonzero evaluation, available since the weight positions span. The central-bit formula (5) and isomorphism criterion (4) of that note therefore apply without change. In particular conjugation by \(z_q\) on \(C_{Q_x S}(y_q)\) can be compared using just the displayed commutators, the end roots and the point stabilizer in \(S\).

Principal SHA-256 inputs are [CubicFusion](CubicFusion.md), **DA8D9E03DBF8E56439D7B9778E6C51BD57BA5E15221A4251FD8961E1C1ABDA2C**, [RootPairs](RootPairs.md), **6DA127E81A68758E3DC657C73F47D3BFA85B1B3B2B5A4547EB39478552CE1F1C**, and [Transitions](Transitions.md), **6541BC0C6C1EFEC2442F247E5E457AE8EA366642D74FCDE3F597659966A641A9**. The proof of the sign step uses an actual sixteen-dimensional subspace of the thirty-two-dimensional fixed space and its stabilizer. The dimension of the fixed space alone does not establish the required elementwise centralization.
