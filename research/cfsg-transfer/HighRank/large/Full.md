# Shared involutions of full difference rank

Assume [Shared](Shared.md), and take its non-linear case \(P=W\) at \(m=w\), so \(W=(t-1)V\) is maximal totally singular. Write \(\beta\) for the second form on \(W\). By that table \(w\ge6\) is even and we must have the orthogonal case. Indeed \(t\in N\cap D_v\) for every \(v\in I\) rules out the symplectic image at \(m=w\). Thus the point set \(I\) is precisely the set of nonzero singular vectors of some form \(Q\) on \(W\) of polar form \(\beta\), and \(R\) induces \(\Omega(W,Q)\).

**Theorem.** One has
\[
 \begin{gathered}
        W\cap\mathcal O=I,\qquad
        C_\Gamma(t)\text{ has kernel }\langle t\rangle\text{ on }W,\qquad
        \Omega(W,Q)\le C_\Gamma(t)/\langle t\rangle\le O(W,Q).
 \end{gathered}                                                           \tag{1}
\]
At a point \(v\in I\), identify \(D_v/\langle t\rangle\) with \(J=v^{\perp_\beta}/\langle v\rangle\) by the parameters of its action on \(W\). Write \(Q_0\) for the induced form on \(J\). There is a canonical complement \(B_v\) to \(\langle t\rangle\) in \(D_v\) and a number \(c\in\mathbf F_2\) such that, with \(B_v=J\) and \(t=(1,0)\),
\[
                          f_v(\epsilon,a)=(\epsilon+c)Q_0(a).             \tag{2}
\]
Here the complementary hyperplane is intrinsic to the trilinear form on \(D_v\). The statement is local. Its conclusions alone do not determine \(c\) or the group \(\Gamma\).

## 1. The points of \(W\)

Every member of \(C_\Gamma(t)\) preserves \(\beta\) and \(I\), so preserves \(Q\). Suppose a class vector \(p\in W\) has \(Q(p)=1\). By [Shared (1)](Shared.md), for every \(v\in I\) perpendicular to \(p\) under \(\beta\) we have \(p\in X_v\), hence \(v\in X_p\) by mutuality. Such \(v\) together with \(p\) span \(p^{\perp_\beta}\), since in each nonzero coset modulo \(p\) exactly one representative is singular. On the other hand for any \(v\in I\) with \(\beta(p,v)=1\), mutuality forbids \(v\in X_p\). Such a \(v\) exists since \(I\) spans \(W\). Thus \(X_p\cap W=p^{\perp_\beta}\).

The point \(p\) is fixed by \(t\), so \(X_p\) is invariant. The image \((t-1)X_p\) is a line, necessarily \(\langle p\rangle\) by pairing under \(\beta\) with \(X_p\cap W\). Hence \(t\) acts on \(X_p\) by an addition with center \(p\), and normalizes \(D_p\). Faithfulness of the action of \(D_p\) on \(X_p\) gives \([t,D_p]=1\). But then \(D_p\) preserves \(Q\) on \(W\). Its actions on \(p^{\perp_\beta}\) include adding \(p\) to any prescribed vector outside \(\langle p\rangle\), which changes \(Q\). This contradiction proves \(W\cap\mathcal O=I\).

## 2. The kernel on \(W\)

Choose a complementary totally singular space of \(V\), and identify it with \(W\) by \(t-1\). Write elements of \(V\) in coordinates \((p,q)\in W\oplus W\), so that
\[
              q_V(p,q)=\beta(p,q),\qquad t(p,q)=(p+q,q).
\]
For \(v\in I\),
\[
                 X_v=\{(p,\epsilon v):\beta(p,v)=0\}.                    \tag{3}
\]
Indeed \(X_v\cap W=v^{\perp_\beta}\), hence \(X_v\) projects onto the line of \(v\). The norm condition fixes the other coordinate modulo \(v^{\perp_\beta}\).

Let \(k\in C_\Gamma(t)\) fix \(W\) pointwise. Its action is \((p,q)\mapsto(p+M q,q)\) by duality. Here \(M\) is self-adjoint with \(\beta(q,Mq)=0\), by norm preservation. Since \(k\) fixes every \(v\in I\), it normalizes \(D_v\) and acts trivially on the quotient \(D_v/\langle t\rangle\) by equality of the actions on \(W\). It acts by
\[
                  s\longmapsto s+\lambda(\bar s)t
\]
in additive notation, for a functional \(\lambda\) on \(J\). As \(f_v\) is invariant and \(f_v(s+t)+f_v(s)=Q_0(\bar s)\) by Shared (2), \(\lambda\) vanishes on the norm-one vectors of \(J\). These span \(J\). Indeed \(J\) has dimension \(w-2\ge4\) and contains an anisotropic plane, by the hyperbolic-pair argument of [Cube §5](Cube.md). A vector perpendicular to a norm-one member of that plane and singular is a sum of two norm-one vectors. Thus \(k\) centralizes every \(D_v\).

The centralizer in \(\mathrm{GL}(X_v)\) of the full group of transvections with center \(v\) fixes \(v\) and acts trivially modulo \(v\), as is seen by conjugating the functionals. Equation (3) now gives \(Mv\in\langle v\rangle\) for every nonzero \(Q\)-singular \(v\). All these scalars are equal. For two distinct perpendicular singular vectors compare with their sum, and for a dual pair use a common nonzero singular vector in the nonsingular complement of dimension at least four. Since the singular vectors span \(W\), \(M\) is zero or identity, proving (1).

## 3. Elements above singular parameters

Fix \(v\in I\) and \(u\in I\) with \(\beta(v,u)=1\), and represent \(J\) inside \(W\) by their common perpendicular. We show
\[
                          Q_0(\bar s)=0\ \Longrightarrow\ f_v(s)=0 .     \tag{4}
\]
For \(\bar s=0\) we have \(s=1\) or \(t\), and both give zero. Otherwise write \(b=\bar s\). On \(W\) the element induces the shear \(g\) on \(\langle v,b\rangle\) for the pairing \(\beta\). This same shear belongs to the point images at \(b\) and \(v+b\) since both are singular for \(Q\). All three groups contain both lifts in \(C_\Gamma(t)\) by (1). Thus \(s\in D_v\cap D_b\), proving (4) by [Overlap (1)](Overlap.md). In particular this argument uses the kernel in (1), not a choice of compatible sections of a central extension.

## 4. Recovering the cubic

Choose temporarily any linear section \(J\to D_v\), and put \(h(a)=f_v(0,a)\) in that splitting. We have
\[
             f_v(\epsilon,a)=\epsilon Q_0(a)+h(a),\qquad
             \tau_v=\epsilon^*\wedge\beta_0+\rho ,
\]
where \(\epsilon^*\) is the first coordinate functional, \(\beta_0\) is the polar form on \(J\), and \(\rho\) is the alternating third polarization of \(h\) on \(J\). The first equation follows from Shared (2), and the second by expanding the first. The stabilizer in \(R\) of \(v\) induces at least \(\Omega(J,Q_0)\) on \(J\) since the action on \(W\) contains the block fixing \(v,u\) and acting by that group on the complement. Equivariance of the parameter identification follows by conjugating the formulas of Shared §1. Consequently for every \(g\in\Omega(J,Q_0)\) the change in \(\rho\) under \(g\) is of the form \(\mu\wedge\beta_0\). The only freedom in the lifting action on \(D_v\) is addition of a linear functional to the first coordinate.

We prove that \(\rho\) vanishes on every triple spanning a totally \(\beta_0\)-isotropic space. On a \(Q_0\)-singular space this follows from (4) by polarization. Otherwise take a basis \(a,b,c\) of the three-space with \(Q_0(a)=1\); the dependent case is automatic. Replace \(c\) by \(c+a\) if needed to have \(Q_0(c)=1\). Choose \(p\) perpendicular to \(a,b\) with \(\beta_0(p,c)=1\). The product of the symmetries at \(a,c\) fixes \(a,b\) and sends \(p\) to \(p+c\). The correction \(\mu\wedge\beta_0\) vanishes at \((a,b,p)\). Hence \(\rho(a,b,p)=\rho(a,b,p+c)\), giving the desired vanishing.

It follows that \(\rho=\lambda\wedge\beta_0\) for a functional \(\lambda\) on \(J\). In a symplectic basis \(e_i,f_i\) the only possible nonzero coefficients have a full pair \(e_i,f_i\) and a third basis vector \(b\) from another pair. Their value is independent of the full pair used. For two available choices \(i,k\) evaluate on \(e_i+e_k,f_i+f_k,b\), a totally isotropic triple. When only one choice is available the assertion is automatic. Assigning that common value to \(\lambda(b)\) proves the formula.

We therefore have
\[
                   \tau_v=\ell\wedge\beta_0,\qquad
                   \ell=\epsilon^*+\lambda,\qquad \ell(t)=1 .
\]
This functional is intrinsic. Contraction at a nonzero vector in its kernel has rank two, and at a vector outside that kernel has rank \(w-2\), by restriction to the kernel and the presence of the vector itself in the contraction radical. Since \(w-2\ge4\), the two cases are distinct. Thus \(B_v=\ker\ell\) is invariant under the whole point stabilizer. Use it now as the splitting. The restriction of \(f_v\) to \(B_v\simeq J\) is invariant under \(\Omega(J,Q_0)\). It vanishes on singular vectors by (4) and is constant on norm-one vectors by transitivity, including both four-dimensional signs as checked in [Shared §§2–3](Shared.md). This gives (2).

## 5. Tests and scope

The argument works at \(w=6\) as well as at larger even widths. In dimension four there is no totally isotropic independent triple in \(J\), and the coefficient argument in §4 uses exactly one possible full pair for each other basis vector. The dimension comparison \(2<w-2\) remains strict. Step (4) uses *both* lifts in each point group and follows only after the kernel computation. In (1) the orthogonal group acts on \(W\) with the additional form \(Q\); the original norm vanishes identically there.

The inputs are [Shared](Shared.md), SHA-256 **CCC716C8B3C2BDEDD37A114A0BFF827866002E4D23887F385ACECE072417711E**, and [Overlap](Overlap.md), **46F43A0DE298A9844AEF4EC30E3F9A7C6BD88D430AB2A63205B56C94E3F6A23D**. The [source full-rank dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Early.lean#L120-L142) distinguishes width six and larger widths. Here only the local conclusion (1) and the point invariant (2) have been proved. The sign \(c\), the full quotient action and the ambient group require further steps.
