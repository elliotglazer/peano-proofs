# A fusion bound and ambient recognition in the tensor case

Let \(E\) be a nonsingular quadratic space over \(\mathbf F_2\) of dimension at least ten, with norm \(q\) and polar pairing \((\, ,\, )\). Use
\[
                  \Omega(E)\ \le\ H\ \le\ O(E).
\]
For \(p\) nonzero singular and \(d\perp p\), use the orthogonal addition
\[
         n_p(d)z=z+(z,p)d+\big((z,d)+q(d)(z,p)\big)p .
\]
The parameter is additive modulo \(\langle p\rangle\) at a fixed \(p\); the formula verifies this directly. All these maps are in \(\Omega(E)\), since each nonidentity one has difference rank two. When \(d\) is singular and independent of \(p\), write \(s(p,d)=n_p(d)\), the shear on a singular plane. We call these particular elements the plane shears.

**Fusion bound.** If \(a\in H\) is an involution and \(R\triangleleft C_H(a)\) is a 2-group containing no plane shear, then
\[
                                  |R|\le16 .                              \tag{1}
\]

**Ambient theorem.** In [Polar](Polar.md), suppose in addition that \(G\) has characteristic two type, as in the B8 application. Then
\[
                               G\simeq\Omega(\widehat W)
\]
in the dimension \(w+4\) and sign of Polar (1). In particular the second alternative \(\mathrm{GL}_2(2)\times O(W,Q)\) in TensorProduct (1) cannot supply a distinct ambient group.

We first prove the fusion bound independently. It is useful that the 2-group in (1) need only be normal inside the **orthogonal** centralizer. An ambient normal 2-subgroup will be intersected with \(H\) before applying this bound.

## 1. The difference space

Put \(\kappa=a-1\), \(P=\kappa E\), \(P_0=\ker(q|_P)\), \(r=\dim P\), \(m=\dim P_0\). Then \(P\) is totally isotropic for the polar pairing, \(q|_P\) is linear, and \(\ker\kappa=P^\perp\). Indeed \(\kappa\) is self-adjoint and square-zero. The form
\[
                   b(\kappa u,\kappa v)=(\kappa u,v)
\]
is well defined, nonsingular and symmetric on \(P\), with \(b(c,c)=q(c)\). Every isometry commuting with \(a\) preserves \(P,b\), and an isometry preserving \(P,b\) commutes with \(a\), since the displayed pairing recovers \(\kappa\).

For each \(c\in P_0^\#\) we have an element of \(C_H(a)\) inducing on \(P\)
\[
                          u_c(d)=d+b(c,d)c .                             \tag{2}
\]
Choose \(z\in E\) pairing on \(P\) as \(b(c,-)\). Then \(z\perp c\), and \(n_c(z)\) induces (2), which preserves \(b\) since \(b(c,c)=0\). This proves the assertion without a surjectivity assumption on a full stabilizer.

The bound for \(r=1\) follows directly. Then \(a\) is the symmetry at the norm-one generator \(c\) of \(P\), by the formula for \(b\). The centralizer acts on the symplectic space \(c^\perp/\langle c\rangle\) containing all symplectic transvections in its image. For each nonzero coset the unique norm-one lift \(d\) gives the desired transvection by the product of the symmetries at \(c,d\), in \(\Omega(E)\). This action is irreducible, since differences of the transvections at a nonzero fixed starting vector span the space. A normal 2-subgroup acts trivially there by its invariant nonzero fixed space. Thus it fixes \(c^\perp\) pointwise since adding \(c\) changes the norm there. The pointwise stabilizer of this hyperplane has order at most two, since a dual vector can only change by \(c\).

If \(r=2\) and \(m=2\), the element \(a\) is a plane shear, since a nonsingular alternating form on a binary plane is unique. For the general bound (1), we include this case below.

## 2. The kernel on the perpendicular

Assume \(m\ge2\). We claim \(R\) fixes \(P_0\) pointwise. If \(m\ge3\), let \(g\in R\) act nontrivially there. A general 2-element on a three-space need not have a two-dimensional fixed space, so first take a power whose restriction still moves a vector and has order two. Its fixed space then has dimension at least \(\lceil m/2\rceil\). With \(p\) moved by that power, denoted again by \(g\), choose a fixed \(c\in P_0\) independent of \(p+gp\). Since \(a\) fixes \(P_0\) pointwise, \(s(c,p)\in C_H(a)\). The commutator product
\[
                    g s(c,p)g^{-1}s(c,p)=s(c,p+gp)
\]
is a plane shear in \(R\), impossible. If \(m=2\), the restriction of \(b\) to \(P_0\) is nonsingular alternating. This is immediate if \(r=2\), and if \(r=3\) the restriction has radical of dimension at most one by codimension, hence zero by even rank. The maps (2) induce the full \(S_3\) on the two-space, with trivial 2-core. This proves the claim in both cases.

In fact every \(g\in R\) fixes \(P^\perp\) pointwise. Take \(z\in P^\perp\), put \(d=gz+z\), and for any nonzero \(p\in P_0\) use \(n_p(z)\in C_H(a)\). Its conjugate by \(g\) times itself is \(n_p(d)\), so all these maps lie in \(R\). If \(d\ne0\) is singular, take \(p\) independent of \(d\), a contradiction. If \(q(d)=1\), take independent \(p,p'\in P_0\). Then
\[
                   n_p(d)n_{p'}(d)n_{p+p'}(d)=s(p,p')\in R .             \tag{3}
\]
This follows by adding the differences, since their images are in the totally polar-isotropic span of \(p,p',d\), which they annihilate. This too is impossible.

Consequently \(R\) is elementary abelian, acting by additions supported on \(P\). More explicitly each \(g\) has
\[
                     g-1=A\kappa,\qquad A\in\operatorname{End}(P) .
\]
It has this form since the differences lie in \((P^\perp)^\perp=P\) by isometry, and the kernel contains \(P^\perp\). The parameters add under multiplication. They satisfy
\[
          b(Ax,y)=b(x,Ay),\qquad b(Ax,x)=q(Ax) \quad(x,y\in P) .          \tag{4}
\]
The first follows from preservation of the polar pairing and the second from preservation of the norm. For \(r=2\) there are at most three independent entries of a symmetric two-by-two matrix, giving (1). For \(r=3\) the norm on \(P\) is nonzero since \(b\) is nonsingular in odd dimension. Take \(k\) with \(b(k,-)=q|_P\). In a basis ending in \(k\), the symmetric matrix \(M\) of \(b(A-,-)\) satisfies \(M_{11}=M_{13}, M_{22}=M_{23}\). This gives dimension at most four and proves (1) for this case.

## 3. The large difference spaces

Suppose \(m\ge3\). Conjugating \(g\in R\) by the lift of \(u_c\) in (2) gives the parameter \(u_c A u_c^{-1}\). Adding the old parameter gives the transformation
\[
            d\longmapsto b(Ac,d)c+b(c,d)Ac+q(Ac)b(c,d)c
\]
on \(P\), by (4). Composing this with \(\kappa\) gives the difference of \(n_c(Ac)\) in \(E\). Thus
\[
                               n_c(Ac)\in R\qquad(c\in P_0^\#).         \tag{5}
\]

Let \(\theta(c)=q(Ac)\), linear on \(P_0\). For all \(c\in\ker\theta\) we have \(Ac\in\langle c\rangle\), by (5) and the absence of plane shears. By comparing independent vectors and their sum, \(A\) restricts to a scalar \(\lambda\) on \(\ker\theta\). If \(\theta\ne0\), then \(\dim\ker\theta\ge2\), and \(Ac=\lambda c+d\) for one fixed norm-one \(d\) on the affine hyperplane \(\theta(c)=1\). Thus (5) gives \(n_c(d)\in R\) for every such \(c\). Take independent \(h,k\in\ker\theta\) and one \(c\) with \(\theta(c)=1\). Multiplying the four additions with centers
\[
                             c,\ c+h,\ c+k,\ c+h+k
\]
gives \(s(h,k)\). Indeed all images lie in \(P\) and all differences kill \(P\); the terms linear in the center cancel and the quadratic terms give the two cross terms of \(h,k\). This contradiction gives \(\theta=0\).

We have shown that \(A\) restricts to a scalar on all of \(P_0\). A \(b\)-self-adjoint map vanishing on \(P_0\) has image in \(P_0^{\perp_b}\), so the space of such maps has dimension at most one. There are therefore at most two independent parameters in \(R\), stronger than (1).

## 4. The remaining rank-two case

The arguments so far leave \(r=2,\ m=1\). We first identify the involution and then prove (1) by passing to a residual space.

Take a basis \(p,d\) of \(P\) with \(q(p)=0,q(d)=1\). In coordinates given by the two pairing functionals on \(E\), the difference \(\kappa\) has an invertible symmetric matrix
\[
             \begin{pmatrix}i&j\\j&k\end{pmatrix}.
\]
The norm equation forces \(i=j\), so invertibility forces \(i=j=1,\ k=0\). In particular \(a=n_p(d)\). For the ambient use, this is already an element of a point group from Polar §6, with norm one there. It cannot be in \(\mathcal X\).

For the general bound, \(P_0=\langle p\rangle\) is fixed by all of \(C_H(a)\). For every \(z\in P^\perp\) and \(g\in R\), the argument in §2 still gives \(n_p(gz+z)\in R\). Hence the image of \(g-1\) on \(P^\perp\) modulo \(\langle p\rangle\) has no nonzero singular vector for the induced norm. To control possible anisotropic images, pass to the nonsingular residual space \(p^\perp/\langle p\rangle\). Its induced centralizer action fixes the norm-one vector \(\bar d\), and contains the product of the symmetries at \(\bar d\) and any perpendicular norm-one vector. Indeed use the corresponding products on a nonsingular complement of a hyperbolic pair through \(p\), which preserve \(p\) and \(\bar d\), hence commute with \(n_p(d)\). The rank-one argument of §1 shows that \(R\) acts there either trivially or by the symmetry at \(\bar d\).

The kernel of the action on this residual space in the stabilizer of \(p\) consists of the maps \(n_p(z)\) with \(z\in p^\perp/\langle p\rangle\). To verify this, take the image of a singular dual to \(p\); it differs from the original by \(z+q(z)p\) in a hyperbolic splitting. Pairing with it determines the additions on the complement. The parameters in \(R\) form a subspace containing no nonzero singular vector, hence of dimension at most two. Thus \(|R|\le8\), completing (1).

## 5. No extra fusion in the component stabilizer

Apply Polar and let \(H\) now denote one component stabilizer in \(G\), acting faithfully on \(E=\widehat W\) as there. The plane shears are exactly the roots incident to that component. Indeed the roots on the lines act by the shears, and all singular planes occur. For such a shear \(y\) we have \(C_G(y)\le H\) by preservation of its line and of the component.

Suppose \(a\in\mathcal X\cap H\) is not a plane shear. Then
\[
                            R=Q_a\cap H
\]
is normal in \(C_H(a)\) and contains no plane shear. Otherwise \(y\in R\) a plane shear gives \(a\in Q_y\) by [Mutual §2](../../B8/Mutual.md). All roots of \(Q_y\) are incident to the same component by the tensor description and Polar §2. This would make \(a\) a plane shear.

There is at least one plane shear \(y\) commuting with \(a\). Its fixed space on \(E\) has dimension at least \((w+4)/2\ge5\), so contains a totally singular plane. Indeed choose a nonzero singular vector in that fixed space, then in its perpendicular in the fixed space modulo its line choose another nonzero singular vector. Both choices are possible since any binary quadratic space of dimension at least three has a nonzero singular vector, by testing three independent vectors and their sums. The plane shear is centralized by \(a\).

But
\[
                       C_{Q_a}(y)\le C_G(y)\cap Q_a\le R .
\]
On \(Q_a/\langle a\rangle\) of dimension \(2w\), the involution \(y\) fixes at least a \(w\)-space. On the lifts of this space the sign of conjugation by \(y\) is a single linear functional, since all differences lie in the center \(\langle a\rangle\). Its kernel has index at most two, giving \(|C_{Q_a}(y)|\ge2^w>16\). This contradicts (1). We have proved
\[
           \mathcal X\cap H=\{\text{plane shears of the component}\}.   \tag{6}
\]

## 6. From local to ambient

Every \(M_y=C_G(y)\) at a root contains a Sylow 2-subgroup of \(G\). Indeed for a Sylow 2-subgroup \(S\) of \(M_y\) we have \(Z(S)=\langle y\rangle\), since its center centralizes \(Q_y\) and \(C_{M_y}(Q_y)\le Q_y\). Thus \(N_G(S)\le M_y\), proving the assertion by the normalizer condition in a 2-group. In particular each component has an odd number of lines, by transitivity on the lines of the component and \([H:M_y]\) odd.

If \(H\) is proper it is strongly embedded. To see this suppose \(g\notin H\) and let \(S\ne1\) be a Sylow 2-subgroup of \(H\cap H^g\). It fixes a line in each component by parity. Denote the two roots of these lines by \(y,z\). Both centralize \(S\), hence normalize \(D=O_2(N_G(S))\). A Sylow 2-subgroup of \(G\) containing \(D\langle y\rangle\) has a central root \(b\) by the preceding paragraph. This \(b\) commutes with \(y\), hence is in \(H\) and is a line of its component by (6). Thus \(D\le C_G(b)\le H\). Using \(z\) gives \(D\le H^g\), forcing \(D=S\). Characteristic two type now gives \(C_G(S)\le S\) because \(C_G(S)\le N_G(S)\). But this puts \(y,z\) in both stabilizers, impossible by (6) and disjointness of the components.

Strong embedding is impossible here. Take any involution \(u\in H\) and one \(v\in H^g\), \(g\notin H\). Their centralizers lie in the respective subgroups by strong embedding. An even-order product would give a common centralizing involution by taking its middle power, contrary to the odd intersection. An odd-order product makes \(u,v\) conjugate in their dihedral group. This forces all involutions of \(H\) into \(\mathcal X\), contrary to any norm-one element in a point group of Polar (4). Hence \(H=G\). The index-two parity quotient of \(O(E)\) is abelian, so perfection gives \(G=\Omega(E)\) in its faithful action.

## 7. Checks and interface

The fusion argument does not assume that an abstract root conjugacy class in a subgroup is closed under ambient fusion. The subgroup \(Q_a\cap H\), with normality only in \(C_H(a)\), is the witness ruling out the undesired intersection. In (3) and the four-center product of §3 the norm-one assumption supplies the quadratic terms of the orthogonal additions. Without them the asserted resulting shear would be trivial. The argument for \(m=2\) uses the actual image of the centralizer on \(P_0\), since powers of unipotent elements on a plane do not supply two independent fixed vectors. The final normalizer step uses characteristic two type only at a nontrivial intersection of Sylow 2-subgroups of two stabilizers.

The input [Polar](Polar.md) has SHA-256 **5CEDE17B5AFF9C00C21F7914286B542A3B481302408F816B0875F90D88527354**. The [source target](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L81-L92) is an ambient orthogonal group of the corresponding sign. This proof starts from the actual tensor action, as supplied in TensorProduct and the first case of Six. Its natural projective image is isomorphic to the group obtained here, since the only nonzero binary scalar is one. The proof supplies no abstract reconstruction of the tensor action merely from the order or an abstract quotient.
