# A cube identity bounds the rank of the shears

Assume the hypotheses of [Irreducible](Irreducible.md), with notation as in [Tensor](Tensor.md). For a class vector \(v\) let \(H_v\) be the subgroup consisting of the identity and all elements of \(D_v\) of difference rank two. Its parameter space is
\[
       Y_v=\{a+\langle v\rangle:s(v,a)\in H_v\}
                \ \le\ v^\perp/\langle v\rangle ,
\]
where \(s(v,a)\) is the shear of Tensor (4). It carries the norm from the quotient. For \(v,u\) with \((v,u)=1\) we always compare \(Y_v,Y_u\) via their unique representatives in \(\langle v,u\rangle^\perp\). Write \(\widetilde Y_v\) for the full inverse image of \(Y_v\) in \(v^\perp\), independent of this choice of \(u\).

**Theorem.** No \(Y_v\) contains an anisotropic plane. Consequently its norm is the product of two binary linear forms, allowing zero and equal factors. Every \(V\) in this nonclosed case is of plus type and
\[
       w-2\le d_v\le w-1,\qquad
       w\le k_v\le w+1,\qquad w-1\le\dim D_v\le w .                     \tag{1}
\]
Here \(k_v=\log_2|Q_x\cap Q_y|\) at a lift \(y\) and \(d_v=k_v-2\). When \(d_v=w-2\) the residual quadratic plane is hyperbolic, and the quadratic form on \(Y_v\) is a hyperbolic plane with totally singular radical.

## 1. Opposite points

Suppose \(Y_v\) contains an anisotropic plane, that is, a plane on which all three nonzero vectors have norm one. Let \(\mathcal O=\Gamma v\), so the same property holds throughout \(\mathcal O\). Call two points in this orbit opposite if their polar pairing is one. Each point has an opposite, since \(\mathcal O\) spans \(V\). We shall use two consequences of the three vectors in an anisotropic plane. Any linear functional vanishes on at least one of them, and the norm-one vectors span the entire parameter space. For the latter, add to a singular vector a norm-one vector perpendicular to it, obtaining another norm-one vector.

For opposite \(v,u\) there are only two possibilities:
\[
                              Y_v=Y_u\quad\text{or}\quad Y_v\perp Y_u .  \tag{2}
\]
For a common norm-one parameter \(a\), the product \(s(v,a)s(u,a)s(v,a)\) interchanges \(v,u\). On \(\langle v,u\rangle^\perp\) it acts by the symmetry \(\sigma_a:r\mapsto r+(r,a)a\), by direct substitution. This symmetry preserves \(Y_v\), hence equivariance gives the equality in (2).

Suppose there is no common norm-one vector. Take any norm-one \(b\in Y_u\), and choose norm-one \(a\in Y_v\) perpendicular to \(b\). The element
\[
                             h=(s(v,a)s(u,b))^3
\]
fixes \(v,u\) and acts on their common perpendicular by \(\sigma_a\sigma_b\). This is precisely the calculation in [Irreducible §5, (5)](Irreducible.md) up to the cube formula, which needs only the two shear identities, the two norms one and the zero pairing. It follows that \(\sigma_b\) preserves \(Y_v\), since \(h\) and \(\sigma_a\) do so on the common perpendicular. But \(b\notin Y_v\), so \(b\perp Y_v\). Taking the span over \(b\) proves (2).

There is an opposite pair with equality in (2). In fact if \(Y_v\perp Y_u\), take norm-one \(b\in Y_u\) and put
\[
                           z=s(u,b)v=v+u+b .
\]
Then \((v,z)=1\). The map \(s(u,b)\) fixes every representative of \(Y_v\) in \(\langle v,u\rangle^\perp\), and these representatives are orthogonal to \(z\) too. Thus \(Y_z=Y_v\) in \(\langle v,z\rangle^\perp\). In particular one can retain the same \(v\) when finding a partner with equality.

## 2. The span of the neighbors

For \(v\in\mathcal O\) set
\[
             P_v=\langle v,\ z\in\mathcal O:(z,v)=1\rangle .
\]
This subspace is nonsingular for the polar pairing. To prove it, first let \((v,u)=1\). For norm-one \(b\in Y_u\) in the common perpendicular, \(s(u,b)v=v+b+u\) is opposite \(v\). Hence \(Y_u\le P_v\) in these representatives. If \(p\) is opposite \(u\) and perpendicular to \(v\), choose norm-one \(b\in Y_u\) perpendicular to \(p\). Then \(s(u,b)p=p+b+u\) is opposite \(v\), so \(p\in P_v\). Thus \(P_u\le P_v\) and conversely.

In the graph on \(\mathcal O\) joining opposite points, each connected component therefore spans exactly this same \(P_v\) at every one of its vertices. Different components have perpendicular spans. Their sum is \(V\), so each span is nonsingular. The transitive action on \(\mathcal O\) permutes these component spans transitively.

## 3. Comparing three points

Fix opposite \(v,u\) with \(Y_v=Y_u=Y\) in \(J=\langle v,u\rangle^\perp\). Put
\[
            W=\langle v,u\rangle+Y,\qquad R=Y\cap Y^\perp .
\]
Here \(R\) is the polar radical of this particular parameter space. It need not agree with the radical of the trilinear form in Tensor. In particular we do not assume the norm vanishes on \(R\).

Take a point \(z\in\mathcal O-W\) opposite \(v\) with \(Y_z=Y_v\) in the common perpendicular of \(z,v\). Write \(\lambda(b)=(z,b)\) on \(Y\) and \(\epsilon=(z,u)\). Then
\[
        \widetilde Y_z=\langle z\rangle+
                 \{b+\lambda(b)v:b\in Y\}.
\]
For any \(a\in Y\) the point
\[
       z_a=s(v,a)z=z+a+\big(\lambda(a)+q(a)\big)v
\]
is again exterior to \(W\), opposite \(v\), with the same equality of parameter spaces for that pair. Its pairing functional on \(Y\) is
\(\lambda_a=\lambda+(a,-)|_Y\). Choose \(a\) so that
\[
                         \epsilon+\lambda(a)+q(a)=1 .                    \tag{3}
\]
This is possible since the left side has nonzero polar form, so is not constant. Thus \(z_a\) is opposite \(u\) too.

The parameter spaces of \(z_a,u\) cannot be perpendicular in their common representatives. For \(b,b'\in Y\), take the corresponding representatives
\[
         b+\lambda_a(b)(v+z_a),\qquad b'+\lambda_a(b')u .
\]
The first is obtained by adding the needed multiple of \(z_a\) to make the pairing with \(u\) zero, and the second is made perpendicular to \(z_a\). Their pairing is
\[
                       (b,b')+\lambda_a(b)\lambda_a(b').
\]
It cannot vanish identically. Taking \(b'=b\) would force \(\lambda_a=0\), leaving the nonzero polar form on \(Y\). By (2) the two parameter spaces therefore agree. In particular
\[
    \widetilde Y_{z_a}=\langle z_a\rangle+
                         \{b+\lambda_a(b)u:b\in Y\}.
\]
Comparing this with the formula using \(v\), and intersecting both expressions with \(W\), gives
\[
                \{b+\lambda_a(b)u:b\in Y\}
                    =\{b+\lambda_a(b)v:b\in Y\}.
\]
We have used \(z_a\notin W\). Projection onto \(Y\) in \(W\) now forces \(\lambda_a=0\). This holds for **every** solution of (3).

There are two consequences for such a \(z\). First \(z\perp R\), since \(\lambda\) differs from zero by a pairing with \(a\in Y\). Second every singular vector of \(Y\) lies in \(R\). Indeed if \(q(b)=0\), then \(a+b\) is another solution of (3), since the change of its left side is \(\lambda_a(b)+q(b)=0\). Subtracting the two zero functionals gives \((b,-)|_Y=0\).

## 4. Elimination of the radical and of exterior points

We first prove \(R=0\). Every point of \(W\) is perpendicular to \(R\). An exterior opposite \(z\) with equality in (2) is perpendicular to \(R\) by §3. If \(Y_v\perp Y_z\) in their common representatives, choose any norm-one \(b\in Y_z\) in those representatives. Then \(b\perp Y\) because it is perpendicular to \(v\) and to each \(a+(a,z)v\) for \(a\in Y\). The point \(z'=v+z+b\) is opposite \(v\) with equality by §1, so it is perpendicular to \(R\) whether it is in \(W\) or outside. Consequently so is \(z\). We have proved \(R\perp P_v\). But \(Y\le P_v\) by §2, so nonsingularity there gives \(R=0\).

The space \(Y\) must contain a nonzero singular vector. Otherwise \(D_v\) has no type \(A_2\) and [NoPlane](NoPlane.md) gives \(H_v=1\), contrary to our anisotropic plane. Thus §3 now rules out **every** exterior opposite with equality.

In the perpendicular alternative at \(z\) all the points \(v+z+b\) just considered must therefore belong to \(W\). Take for \(b\) the three nonzero members of an anisotropic plane in \(Y_z\). Adding two of the points shows that the third parameter lies in \(W\), hence all three do. All are perpendicular to \(v\) and to \(Y\). But \(W\cap v^\perp\cap Y^\perp=\langle v\rangle\) since \(R=0\), a contradiction. This rules out the perpendicular alternative as well. We conclude \(P_v=W\).

## 5. Final counting and the remaining forms

Let \(h=\dim Y\). There are precisely \(2^h\) singular vectors in \(W\) pairing to one with \(v\), namely \(u+b+q(b)v\), \(b\in Y\). The orbit of \(u\) under \(D_v\) lies there and has size \(|D_v|\) by the free action in Tensor §2. Hence
\[
                     |D_v|\le2^h=|H_v|\le|D_v| .
\]
Thus \(h=n+c_v\ge w-1\) and \(\dim P_v=h+2>w\). Section 2 gives only one graph component, since the nonsingular perpendicular component spans all have that same dimension and \(V\) has dimension \(2w\). Therefore \(P_v=V\), so \(h=2w-2\), \(d_v=0\), contrary to [Natural](Natural.md). This proves that no \(Y_v\) contains an anisotropic plane.

To spell out the form restriction, if two norm-one vectors pair to one their sum has norm one too. Thus absence of an anisotropic plane means that the norm-one vectors are pairwise perpendicular. If the polar form has rank at least four, split off two nonsingular planes. An anisotropic plane already suffices. Otherwise in two hyperbolic planes with bases \(e_i,f_i\), the two vectors \(e_1+f_1\) and \(e_1+e_2+f_2\) have norm one and pair to one. For polar rank two the nonsingular plane must be hyperbolic. Its perpendicular radical must be totally singular, since adding a norm-one radical vector to each of the two singular basis vectors would give an anisotropic plane. This gives the product of two independent linear forms. In polar rank zero the norm is a linear functional, the product of that functional with itself over the binary field.

By [Tensor §3](Tensor.md) the space \(Y_v\) contains the nonsingular residual space \(E_v^\perp/E_v\) of dimension \(2c_v\) in \(U\). Thus \(c_v=0\) or \(1\), and in the latter case the residual plane is hyperbolic. Splitting off hyperbolic pairs through \(X_v\) gives plus type in both cases, proving (1).

## 6. Checks and scope

The input to §1 is the cube identity alone. The stronger claim in the nonsingular summand proof that a stabilizer **centralizes** the shear subgroup is unavailable here. Setwise preservation is enough for (2). The comparison in §3 must use representatives perpendicular to both new points. Omitting the \(z_a\) term in the first representative would change the calculation. An exterior point is needed for the intersection with \(W\). The radical argument precedes the use of a nonradical singular parameter, avoiding an unjustified assumption in the case of an anisotropic plane plus a totally singular radical. The graph argument does not assume that an irreducible group is primitive. It excludes several components by the dimension estimate only at the last step.

The local inputs include [Irreducible](Irreducible.md) at SHA-256 **E7EB37B83861141C4EBBE617BF22E9065A0EB8561D21776F74E672F147B5A4A8**, [Tensor](Tensor.md) at **D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272**, [NoPlane](NoPlane.md) at **5C3A3F8873100BA143E02DD7E92D9CE7A9632F6BFD7D9739D26042FED1EB9803**, and [Natural](Natural.md) at **7DEAB251B6FC97913450334FF5922B367E125FFA267621BA3095971C35B997DF**. In the pinned [case split](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Main.lean#L678-L695) the reduction of type \(A_2\) contains an involution-component classification input. The argument here uses only the indicated prior lemmas and finite linear algebra. It bounds the shears in that case, without claiming to eliminate the possible hyperbolic or degenerate forms.
