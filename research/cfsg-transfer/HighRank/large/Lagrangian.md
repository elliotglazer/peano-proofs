# The difference space of a shared class representative

Keep the all-linear assumption of [Lift](Lift.md). Suppose \(x,\sigma\in\mathcal X\) commute, \(\sigma\notin Q_x\), and
\[
                           E=Q_x\cap Q_\sigma
\]
contains at least two distinct class members \(y,z\). Such a pair exists by Lift, since \(y,z\) in its theorem lie in \(Q_\sigma\) by mutuality. Use bars for vectors in \(V_x\), and set
\[
 \begin{gathered}
   t=\pi_x(\sigma)\in\Gamma,\quad W=(t-1)V_x,\quad F=W^\perp,\qquad
   I=\{v:t\in D_v\},\quad P=\langle I\rangle .
 \end{gathered}
\]
The projections of \(y,z\) are distinct since \(x\notin Q_\sigma\) by mutuality. Also \(\sigma\in Q_y\cap Q_z\) by mutuality, so \(t\) is shared. Thus \(W\) is totally singular for the original form, with its nonsingular alternating form \(\beta\) of Shared §1, and \(I=P^\#\) with \(P\) totally isotropic for \(\beta\).

**Theorem.** Every nonidentity member of \(E\) belongs to the class. Its image in \(V_x\) satisfies
\[
                  \bar E=P=P^{\perp_\beta}\quad\text{in }W .             \tag{1}
\]
In particular, if \(a=\dim E\), then \(\operatorname{rank}(t-1)=2a\). The same statements hold with \(x,\sigma\) interchanged. For \(y\in E^\#\), \(v=\bar y\),
\[
      K_v:=\ker(D_v\to\mathrm{GL}(P))
           =\pi_x(C_{Q_y\cap Q_\sigma}(x)),\qquad \dim K_v=w-a .          \tag{2}
\]
The point group action of \(D_v\) on \(P\) consists of all additions at \(v\). Its generators can be lifted to \(C_G(x,\sigma)\) with the same action on \(E\).

## 1. Two elementary observations

The group \(E\) is elementary abelian since all squares and commutators belong to \(\langle x\rangle\cap\langle\sigma\rangle=1\). It injects into both core modules. A class member \(y\in E\) has
\[
                          \bar y\in P,\qquad E\le Q_y .                  \tag{3}
\]
Indeed \(\sigma\in Q_y\) gives the first assertion. In the module \(V_y\), the vectors of \(x,\sigma\) are distinct class points and are not incident, since \(\sigma\notin Q_x\). The image of \(E\le C_G(y)\) belongs to both of their point groups. By the all-linear assumption a nontrivial intersection implies incidence. This proves the second assertion.

We will use the following conjugation test. Let \(a,b\) be commuting class involutions with \(b\notin Q_a\), and \(c\in Q_a\cap Q_b\) a nonidentity member outside \(\mathcal X\). Then one of the following holds:

* \(abc\in\mathcal X\) and \(c\in Q_{abc}\).
* \(ab\in\mathcal X\) and \(ac\in Q_{ab}\).

To see this, write \(\delta\) for the difference of \(b\) on \(V_a\) and use vectors in this module just for this argument. If \(\bar c=\delta\bar q\) for \(q\in Q_a\), then
\[
                (\bar q,\bar c)=q_{V_a}(\delta\bar q)=0
\]
by the norm difference of an isometry and the involution \(c\). Thus \(q\) centralizes \(c\) and conjugates \(b\) to \(bc\) or \(bca\). The first value is impossible, since the noncentral element \(c\) of \(Q_b\) is conjugate to \(bc\) inside \(Q_b\). The second gives the first outcome. Otherwise there is \(q\in Q_a\) with \(\bar q\in\ker\delta=(\operatorname{im}\delta)^\perp\) and \((\bar q,\bar c)=1\). Then \(q\) conjugates \(c\) to \(ac\) and \(b\) to either \(b\) or \(ab\). Fixing \(b\) would put \(ac\in Q_b\), hence \(a\in Q_b\), impossible by mutuality. This gives the second outcome.

## 2. Excluding an element outside the class

Assume \(1\ne c\in E-\mathcal X\), and let \(v=\bar y\) for the chosen class member \(y\in E\). Take \(q\in Q_x\) so that
\[
                    (\bar q,\bar c)=0,\qquad(\bar q,v)=1 .
\]
This is possible because the two vectors are independent. Put \(w_0=(t-1)\bar q\), so \(\beta(w_0,v)=1\). Since \(\bar c\in X_v\) by (3), there is \(q'\in Q_x\) commuting with \(c\) and satisfying \((t-1)\bar q'=w_0+v\). Indeed add to \(\bar q\) a vector of \(X_v\) moved by \(v\) under \(t\). Neither \(w_0\) nor \(w_0+v\) belongs to \(P\), by isotropy. Neither equals \(\bar c\), since \(\bar c\in X_v\) while \(W\cap X_v=v^{\perp_\beta}\) by Shared (1).

For \(q\) or \(q'\), write its conjugate of \(\sigma\) as \(\sigma r\). Then \(r\in Q_x\) lies over the indicated difference vector, and \(r\) is an involution since \(W\) is totally singular. It commutes with \(\sigma\), and \(c\in Q_\sigma\cap Q_{\sigma r}\) since the conjugating element centralizes \(c\). The pair \(\sigma r,\sigma\) is nonincident in the sense \(\sigma\notin Q_{\sigma r}\). Otherwise \(\sigma r\in Q_\sigma\) by mutuality, giving \(r\in E\), and \(r\) is conjugate to \(\sigma r\) within \(Q_\sigma\). This would put \(\bar r\in P\) by (3).

Apply the test of §1 with \(a=\sigma r,\ b=\sigma\). Its second outcome would give \(r\in\mathcal X\) and \(\sigma r c\in Q_r\), so \(\sigma c\in Q_r\cap M_x\) and \(t\in D_{\bar r}\), again impossible. Thus \(rc\) is in the class and \(c\in Q_{rc}\). This conclusion holds for **both** lifts of either vector \(\bar r\) in \(Q_x\). Indeed a member of \(Q_x\) centralizing \(c\) can interchange \(r,rx\), since \(\bar r,\bar c\) are independent. In particular, choosing a single lift \(r\) of \(w_0\) gives
\[
              rc,\ ryc\in\mathcal X,\qquad c\in Q_{rc}\cap Q_{ryc}.      \tag{4}
\]

Finally take \(a=y,\ b=rc\) in the test. The elements commute since \(w_0,v\in W\) are perpendicular for the original pairing. Also \(c\in Q_y\cap Q_{rc}\), and \(rc\notin Q_y\) since \(c\in Q_y\) and \(\bar r\notin X_v\). Its first outcome gives \(yr\in\mathcal X\), contrary to \(c\notin\mathcal X\) because \(c\) and \(yr=c(ryc)\) are conjugate in \(Q_{ryc}\) by (4). Its second gives \(yc\in Q_{ryc}\), hence \(y\in Q_{ryc}\) by (4), so \(ryc\in Q_y\) by mutuality, again impossible. This proves the class assertion.

## 3. The dimension equality

Write \(J=\bar E\), of dimension \(a\). By (3), \(J\le P\), and \(J\le X_v\) for any \(v=\bar y\in J^\#\). Let \(C=C_{Q_y\cap Q_\sigma}(x)\). The group \(Q_y\cap Q_\sigma\) is elementary of rank \(w+1\). Its centralizer of \(x\in Q_y\) has index at most two. By (3) its kernel in the projection to \(\Gamma\) is precisely \(E\). Thus \(\pi_x(C)\le D_v\) has rank at least \(w-a\). It fixes \(J\) pointwise, since the elementary intersection contains \(E\). The point additions in \(D_v\) fixing \(J\) have rank exactly \(w-a\), so we have equality.

All lifts of all vectors of \(W\) in \(Q_x\) centralize \(\sigma\). Indeed one lift is the difference of a conjugate of \(\sigma\) by a core member and \(\sigma\) itself, which is an involution or the identity by singularity of \(W\), hence commutes with \(\sigma\). The other lift differs by \(x\). Therefore for all \(g\in\pi_x(C)\),
\[
                                 (g-1)W\le J,                            \tag{5}
\]
since the corresponding commutators belong to both \(Q_x\) and \(Q_\sigma\).

Choose \(e\in W\) dual to \(v\) for \(\beta\). The actions on \(v^{\perp_\beta}\subset X_v\) of the elements of \(\pi_x(C)\) are all additions at \(v\) whose coefficients vanish on \(J\), by extension of functionals from the subspace. For \(b\in J^{\perp_\beta}\) choose one such action with coefficient \(\beta(b,-)\). As \(g\) centralizes \(t\), it preserves \(\beta\). Pairing \(ge\) with the images of \(v^{\perp_\beta}\) gives \((g-1)e\equiv b\pmod{\langle v\rangle}\). By (5) this proves \(J^{\perp_\beta}\le J\). Since \(J\le P\) and \(P\) is totally isotropic, (1) follows. The preceding order comparison proves (2) and its counterpart at \(\sigma\).

For the final assertion, a lift of \(g\in D_v\) in \(C_{Q_y}(x)\) commutes with \(\sigma\) up to \(y\), since \(\sigma\in Q_y\). The action of \(t\) on \(X_v\) moves some vector by \(v\), so some \(q\in Q_x\cap Q_y\) has commutator with \(\sigma\) equal to \(y\), by commutation in \(Q_y\). Thus the lift can be corrected by \(q\) without changing \(g\). The corrected lift normalizes both cores, hence \(E\), and realizes the required action since \(E\) injects into \(V_x\).

## 4. Checks and scope

In the conjugation test the two outcomes must be distinguished. In the second outcome no assertion is made that \(c\) itself belongs to \(Q_{ab}\). In §2 the two choices of central bit in (4) are justified by a conjugation centralizing \(c\), independently of whether \(\sigma\) is conjugate to \(\sigma x\) in \(Q_x\). The equality in §3 follows from the **whole** point-action annihilator of \(J\), rather than an a priori bound on its image inside the generated kernel.

The source comparison was with the [auxiliary conjugations](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S11Gen.lean), [core equality](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S11Three.lean), [point intersections](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S11Five.lean) and [equality of spaces](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S11Seven.lean). Starting from a common class lift at two points, (3) allows us to exclude a nonclass member before proving the dimension equality. No general assertion about central extensions is needed. The inputs are [Lift](Lift.md), SHA-256 **834FE00E82209B792C4664D2EF86C51452CE163EAABFC1D57E8B6A602CCDB6B0**, and [Shared](Shared.md), **CCC716C8B3C2BDEDD37A114A0BFF827866002E4D23887F385ACECE072417711E**. This leaves the restriction on \(a,w\) and the structural conclusions of the all-linear branch open.
