# Irreducibility for a nonclosed extraspecial witness

**Theorem.** Let \(G\) be a finite perfect group and \(x\) an involution. Suppose \(M_x=C_G(x)\) is maximal among normalizers of nontrivial 2-subgroups. Let \(Q_x=O_2(M_x)\) be extraspecial of order \(2^{1+2w}\), with \(w\ge5\) and \(C_{M_x}(Q_x)\le Q_x\). If \(\mathcal X=x^G\) meets \(Q_x\) outside \(\langle x\rangle\), then \(\Gamma=M_x/Q_x\) acts irreducibly on the binary quadratic space \(V=Q_x/\langle x\rangle\).

Thus the reducible case in the nonclosed B8 problem is excluded under its actual maximality hypothesis. We use [Commuting](Commuting.md), including its local setup, and [PlaneProducts](PlaneProducts.md). All other arguments below are elementary. In particular the proof does not use the odd prime ranks, the list of proper simple sections, or a prior identification of the ambient group.

Keep the notation of [Commuting §1](Commuting.md). Write \((\, ,\, )\) for the polar pairing of \(V\). A class vector is a nonzero \(v\in V\) represented by \(y\in Q_x\cap\mathcal X\). It is singular and both its lifts are in the class. The group \(D_v=\pi(C_{Q_y}(x))\) fixes \(v\), has rank \(2w-k\ge w-1\), and satisfies
\[
          [v^\perp,D_v]\le X,\qquad
          X=(Q_x\cap Q_y)/\langle x\rangle,\qquad k=1+\dim X .
\]
Here the bracket on a module denotes the span of all differences. The first containment follows from \([A,B]\le K\) in that setup. The action on \(X\) contains all additions with center \(v\), so any nonzero \(D_v\)-invariant subspace of \(X\) contains \(v\).

## 1. An invariant subspace cannot cross a class vector

Let \(W\) be any invariant subspace. We show that each class vector \(v\) belongs to \(W\cup W^\perp\). Suppose it belongs to neither. We have \(X\cap W=X\cap W^\perp=0\) by the last observation. Thus \(D_v\) fixes \(W_0=W\cap v^\perp\) pointwise. It acts faithfully on \(W\). Indeed if an element fixes \(W\), all its differences have image in \(W^\perp\), hence its differences on \(v^\perp\) lie in \(X\cap W^\perp=0\). The two spaces \(W,v^\perp\) span \(V\).

The subgroup of \(\mathrm{GL}(W)\) fixing \(W_0\) pointwise consists of the additions from \(W/W_0\) into \(W_0\). Consequently \(w-1\le 2w-k\le\dim W-1\). The same argument on \(W^\perp\) gives the opposite dimension bound. Thus
\[
      \dim W=\dim W^\perp=w,\qquad k=w+1,\qquad
      D_v|_W=\{I+b\ell:b\in\ker\ell\},\quad \ell=(v,-)|_W.              \tag{1}
\]
In particular \(W_0\) is totally isotropic for the polar pairing. Compare the pairings of a point \(a\) outside \(W_0\) in \(W\), and of every translate \(a+b\), with each point of \(W_0\).

Write \(R=W\cap W^\perp\). The polar form on \(W\) has rank at most two. If its rank is two, then \(R\) has dimension \(w-2\) and is contained in \(W_0\), as seen in a basis beginning with \(W_0\). Thus \(D_v\) fixes \(R\) pointwise. Its action on \(W/R\) has order at most two by (1), and so does its action on \(W^\perp/R\) by the same argument. The two kernels in \(D_v\) intersect nontrivially since \(w-1>2\). This intersection acts trivially on each factor of the invariant flag
\[
                 0\le R\le W\le R^\perp=W+W^\perp\le V .
\]
For the last factor use duality with \(R\). The full flag kernel in \(\Gamma\) is a normal 2-group, impossible. Therefore \(W=W^\perp\). If the norm restricted to \(W\) is nonzero, it is a linear functional with kernel \(W_0\), since (1) forces its vanishing there. Then \(D_v\) acts trivially on the factors of the invariant flag \(0\le W_0\le W\le V\), with \(V/W\) also refined by the dual flag. Again this contradicts \(O_2(\Gamma)=1\).

We are left with a totally singular \(W\) of dimension \(w\). We give a short direct exclusion. The action of \(\Gamma\) on \(W\) is faithful by the flag argument. The nonzero functionals on \(W\) obtained from class vectors outside \(W\) span \(W^*\). Otherwise take \(0\ne b\in W\) annihilated by their invariant span \(J\), and one such functional \(\ell\). Then \(I+b\ell\) in (1) acts trivially on \(J\) and \(W^*/J\) in the dual action, again giving a nonidentity member of a normal 2-group. Taking a basis of the occurring functionals now gives all elementary additions, hence \(\Gamma|_W=\mathrm{GL}(W)\). In particular every nonzero functional occurs.

For a fixed \(\ell\), the class vector over it is unique. Indeed any two such vectors \(v,v'\) give the same \(D_v=D_{v'}\) by faithfulness and (1). The corresponding two spaces \(X,X'\) of dimension \(w\) are both complementary to \(W\). Identify \(X\) with \(W^*\) by the pairing, and write \(X'\) as the graph of \(F:W^*\to W\) over \(X\). Each element of \(D_v\) preserves both complements. Its two actions in the decomposition \(W\oplus X\) are dual, so for \(b\in\ker\ell\), \(\mu\in W^*\),
\[
                         b\ell(F\mu)=\mu(b)F\ell .
\]
Choose \(\mu\) independent of \(\ell\) and two distinct \(b\) with \(\mu(b)=1\) in \(\ker\ell\). This gives \(F\ell=0\), hence \(v=v'\).

Write \(v_\mu\) for the unique class vector over \(\mu\ne0\). Fixing \(\ell\) now fixes \(v_\ell\) and preserves its \(X\). For any distinct nonzero \(\mu,\ell\), the simultaneous stabilizer of both forms fixes \(v_\mu\) and the vector over \(\mu\) in \(X\). Their difference lies in \(W\), where this stabilizer has no nonzero fixed vector. Indeed it contains the full linear action on the common kernel and all additions from its two-dimensional quotient to that kernel. Thus \(X\) consists of zero and all these class vectors outside \(W\), including \(v_\ell\). It is invariant under \(\Gamma\). The full inverse image \(K\) of \(X\) is therefore normalized by \(M_x\), and is also normalized by \(Q_y\), since \(y\in K\le Q_y\). The latter group moves \(x\), contradicting maximality. This proves the assertion for all invariant subspaces.

## 2. Fixed vectors and transfer

There is no invariant line. Otherwise write \(c\in Q_x\) for a lift of its nonzero vector \(u\). The action on the two lifts gives a homomorphism \(\phi:M_x\to\mathbf F_2\), with \(\phi(b)=(u,b\langle x\rangle)\) for \(b\in Q_x\). By §1 all class vectors are perpendicular to \(u\).

Choose a singular \(f\) with \((f,u)=1\). If \(u\) is singular one can correct the norm of any dual vector by adding \(u\). In general if the whole affine hyperplane of dual vectors had norm one, the norm on \(u^\perp\) would be a linear functional by translation, impossible since its polar rank is \(2w-2\). An involution \(a\in Q_x\) over \(f\) has \(\phi(a)=1\); neither \(a\) nor \(xa\) belongs to \(\mathcal X\).

Transfer \(\phi\) to \(G\). At \(a\) its value is
\[
                     \sum_{y\in\mathcal X\cap C_G(a)}\phi_y(a),
\]
where \(\phi_y\) is transported to \(M_y\). To see this, use the coset construction in the proof of [I, Theorem 2.18](../../OddOrder/02-solvable.tex#L878-L931). In the permutation of the cosets by \(a\), a two-cycle contributes the value at a conjugate of \(a^2=1\), and each fixed coset contributes the corresponding term above. There is no fusion-control assumption in the construction. The sum is constant on orbits of \(C_{Q_x}(a)\) in the sense that its summands agree throughout each orbit. Modulo two only fixed points contribute.

The derived group of \(C_{Q_x}(a)\) is \(\langle x\rangle\), because \(f^\perp\) has positive polar rank. Hence any such fixed point belongs to \(M_x\) and fixes \(f^\perp\) pointwise on \(V\). An isometry fixing this hyperplane pointwise is the identity. Its only possible change on a dual vector to \(f\) is addition of \(f\), which changes the norm. Thus the fixed point belongs to \(Q_x\), and then to \(\langle x,a\rangle\) by the commutator pairing. The only class member there is \(x\). The transfer therefore takes value one at \(a\), contradicting perfection.

## 3. The shear groups attached to class vectors

Let \(U\) be an invariant subspace of positive dimension. Use the transported subspace \(U_y\) at any class member \(y\), and denote its full inverse image in \(Q_y\) by \(\widetilde U_y\). This is independent of the transporter by invariance. We shall use the class vectors in
\[
                \mathcal D=\{v:\ v\text{ a class vector},\
                                      v\in U^\perp,\ v\notin U\}.
\]
Suppose \(v\in\mathcal D\), represented by \(y\). An element in \(\langle Q_x,Q_y\rangle\) interchanges \(x,y\) by [Commuting §2](Commuting.md), so the condition also holds in reverse. We have
\[
    \widetilde U_x\le A,\qquad \widetilde U_y\le B,\qquad
    \widetilde U_x\cap K=\langle x\rangle,\qquad
    \widetilde U_y\cap K=\langle y\rangle .
\]
Indeed \(X\cap U=0\) since \(v\notin U\). Thus \(D_v\) fixes \(U\) pointwise, since \(U\le v^\perp\), and the reverse assertion holds too. Consider
\[
                      H_v=\pi(\widetilde U_y)\le D_v.
\]
It has order \(2^{\dim U}\), depends only on \(v\), and is equivariant under \(\Gamma\). Every \(b\in\widetilde U_y\) satisfies
\[
                           [A,b]\le\langle y\rangle                      \tag{2}
\]
by normality in \(M_y\) and \([A,B]\le K\). Its action on \(V\) fixes \(v\) and is trivial on \(v^\perp/\langle v\rangle\). Therefore it has the form
\[
   s(v,a)r=r+(r,v)a+\big((r,a)+q(a)(r,v)\big)v,\qquad a\in v^\perp .     \tag{3}
\]
The parameter is unique modulo \(v\). These transformations multiply by adding parameters. For the formula choose a singular partner \(u\) of \(v\) and select \(a\perp u\). The change at \(u\) has to be \(a+q(a)v\) to preserve the norm, and the action on \(v^\perp\) is now determined by pairing with that image. This is the kernel formula of [Width §2](../../B8/Width.md).

The subspace \(Y_v\) of parameters in \(v^\perp/\langle v\rangle\) is isometric to \(U_y\), hence to \(U\). To check the quadratic assertion, let \(s\in Q_x\) have vector \(u\) with \((u,v)=1\), and let \(b\in\widetilde U_y\) induce (3). The element \(d=[s,b]\) has vector \(a+((u,a)+q(a))v\). It belongs to \(A\) and satisfies \(d^2=x^{q(a)}\). Its vector is fixed by (3), so \([d,b]\in\langle x\rangle\). By (2) it also belongs to \(\langle y\rangle\), hence is trivial. Now
\[
            [s,b^2]=d d^b=x^{q(a)},\qquad [s,y]=x .
\]
Since \(b^2\in\langle y\rangle\), this proves norm preservation. The parameter identification is linear by the product rule and injective by the displayed intersection with \(K\).

We need a stronger stabilizer assertion than setwise invariance:
\[
       g\in\Gamma_v,\quad g|_U=I\qquad\Longrightarrow\qquad
                                  [g,H_v]=1.                             \tag{4}
\]
Choose a lift \(m\in C_G(x,y)\). Put \(J=\langle Q_x,Q_y\rangle\). The product \(AB\) is normal in \(J\). In fact \(Q_x\) normalizes \(A\), and \([Q_x,B]\le A\) since \(B\le M_x\) centralizes \(L=\langle x,y\rangle\), which \(Q_x\) normalizes. Reverse the roles for \(Q_y\). Also \(m\) normalizes \(A,B\) and acts trivially on \(J/AB\), since it normalizes \(Q_x,Q_y\) and the factors \(Q_x/A,Q_y/B\) have order two. Choose \(j\in J\) interchanging \(x,y\). Then \(m^j\) differs from \(m\) by an element of \(AB\). The group \(AB\) acts trivially on \(U\), since \(A\le Q_x\) and \(D_v\) fixes \(U\). Therefore \(m^j\) acts trivially on \(U\), which says that \(m\) acts trivially on \(U_y\). Conjugation on \(\widetilde U_y\) thus changes its elements at most by \(y\), trivial in \(\Gamma\). This proves (4). In particular every product of the \(H_v\) which fixes one of the indexing vectors \(u\in\mathcal D\) centralizes \(H_u\).

## 4. No invariant totally singular subspace

Suppose \(U\) is totally singular. Its dimension is at least two by §2. By [Commuting](Commuting.md) at least one class vector lies outside \(U\). Section 1 puts every such class vector in \(\mathcal D\). For \(v\in\mathcal D\) all nonidentity elements of \(H_v\) are the plane shears of [PlaneProducts](PlaneProducts.md) on the planes
\[
                    \langle v,a\rangle,\qquad
                    0\ne a+\langle v\rangle\in Y_v .
\]
Here \(a\) can be any representative in \(v^\perp\). These planes are totally singular, form a \(\Gamma\)-invariant family, and the planes at one \(v\) pair to zero with one another.

We prove that any two planes in this family pair in rank at most one. Suppose first that distinct indexing vectors \(v,u\) are perpendicular. A rank-two pairing of \(\langle v,a\rangle,\langle u,b\rangle\) would require \((u,a)=(v,b)=1\). Choose a nonzero parameter of \(Y_v\) represented by \(a'\) with \((u,a')=0\), possible by dimension. Then \(s(v,a')\) fixes \(u\), so centralizes \(s(u,b)\) by (4). It therefore preserves the image plane of the difference \(s(u,b)-I\). The change at \(b\) is \(a'+(a',b)v\). This vector is perpendicular to \(v\), so its membership in \(\langle u,b\rangle\) forces it into \(\langle u\rangle\). Since \(a'\notin\langle v\rangle\), the vector \(u\) lies in \(\langle v,a'\rangle\). But \(a\perp v,a'\) by total singularity, contradicting \((u,a)=1\).

Next take \((v,u)=1\). Identify both parameter spaces with subspaces of \(J_0=\langle v,u\rangle^\perp\), by taking the unique representatives there. We show \(Y_v\perp Y_u\) in \(J_0\). Otherwise choose \(a\in Y_v\) and \(c\in Y_u\) pairing to one, and choose \(0\ne b\in Y_u\) perpendicular to \(a\). In particular \(a\ne b\), since \(Y_u\) is totally singular. The commutator of \(s(v,a)\) and \(s(u,b)\) is the shear on \(\langle a,b\rangle\). Indeed their differences have square zero, the two ordered products of differences are \(r\mapsto(r,b)a\) and \(r\mapsto(r,a)b\), and all triple products vanish. The commutator fixes \(u\), so must centralize \(s(u,c)\) by (4). But it takes \(c\) to \(c+b\) and hence takes \(s(u,c)\) to \(s(u,c+b)\ne s(u,c)\). This proves the orthogonality. It implies the desired rank bound because \(v,u\) give the only nonzero pairing between the two chosen bases.

By [PlaneProducts](PlaneProducts.md) the shears generate a nontrivial normal 2-subgroup of \(\Gamma\), impossible. This excludes every invariant totally singular subspace of positive dimension.

## 5. Two nonsingular summands

Suppose there is a nonzero proper invariant subspace. Its radical for the polar pairing is invariant and the quadratic form there is linear. A nonzero radical either gives a fixed line or contains a nonzero invariant totally singular subspace, both already excluded. Thus \(V\) splits as the perpendicular sum of two nonzero invariant nonsingular spaces.

By [Commuting](Commuting.md) choose class vectors \(v,u\) with \((v,u)=1\). By §1 each belongs to one of the two summands, and the pairing puts them in the same one. Let \(U\) be the other summand. Thus \(v,u\in\mathcal D\) for this choice of invariant subspace. Identify \(Y_v,Y_u\) with subspaces of \(J_0=\langle v,u\rangle^\perp\) as in §4. They are nonsingular and isometric to \(U\).

**The cube test.** Take \(a\in Y_v,\ b\in Y_u\) with \(q(a)=q(b)=1\) and \((a,b)=0\). Then \(a=b\). To see this, set \(h=s(v,a)s(u,b)\), with the right factor applied first. Both factors fix \(a,b\), and
\[
             hv=u+a+b,\qquad hu=u+a+v .
\]
In particular \(h^3\) fixes \(v,u\), and
\[
                (I+h+h^2)v=a,\qquad (I+h+h^2)u=b .
\]
For \(r\in J_0\) the first difference is
\[
             hr+r=(r,a)v+(r,b)(u+a+v).
\]
Applying \(I+h+h^2\) gives
\[
                     h^3r=r+(r,a)a+(r,b)b .                              \tag{5}
\]
By (4), \(h^3\) centralizes \(H_v\). Since it also fixes \(u\), it fixes \(Y_v\) pointwise in our chosen representatives. Indeed conjugation transports \(s(v,c)\) to \(s(v,h^3c)\), and equality of the parameters modulo \(v\) implies equality in \(J_0\). Take \(r\in Y_v\) with \((r,a)=1\). Equation (5) forces \(a=b\).

If \(\dim U\ge4\), fix a norm-one \(a\in Y_v\). The subspace \(F=Y_u\cap a^\perp\) contains at least two vectors of norm one. If it is all of \(Y_u\), it contains a nonsingular plane \(P\) and an orthogonal complement of dimension at least two. Choose norm-one vectors in each. If it is a hyperplane, its polar radical is a line and its polar rank is at least two. Thus its norm is nonzero somewhere. For a singular radical line the norm-one vectors occur in pairs by translation along that line. For a nonsingular radical line exactly one vector of each coset has norm one, giving at least four. Either way, two different choices of \(b\) contradict the cube test.

It remains that \(\dim U=2\). A hyperbolic plane has a unique norm-one vector fixed by every isometry, excluded by §2. On the other plane all nonzero vectors have norm one. For each \(0\ne a\in Y_v\) there is \(0\ne b\in Y_u\) perpendicular to \(a\), so \(a=b\) by the test. Thus \(Y_v=Y_u=Y\). For \(a\in Y^\#\) put
\[
                     k_a=s(v,a)s(u,a)s(v,a).
\]
Formula (3) shows that \(k_a\) interchanges \(v,u\), acting on \(J_0\) by \(r\mapsto r+(r,a)a\). For different \(a,b\in Y^\#\), \(k_a k_b\) fixes \(v,u\) and acts trivially on \(U\). It must therefore fix \(Y\) pointwise by (4). But the two indicated symmetries on \(Y\) are distinct involutions, since their differences from the identity have different images. This is a contradiction, finishing the proof.

## 6. Scope, source checks and dependence

The pinned [reducibility target](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/DW37Statement.lean#L15-L22) asks for a projective linear identification with a reducible action and a second class involution in the core. The [dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Main.lean#L676-L703) uses it to infer irreducibility after excluding such a conclusion. Here maximality of the 2-local is part of the B8 witness, so the theorem suffices directly. It makes no identification claim in the absence of this hypothesis. The [reduction to types of subspace](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/DWRed.lean), [fixed-vector transfer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/DWSm77Transfer.lean#L139-L221) and [nonsingular summand conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/DWSm77Main.lean) were checked against these steps. The stabilizer calculation, plane argument and cube test here give a direct route without the classification of a transvection group.

Local files read for the proof include [I.2](../../OddOrder/02-solvable.tex) at SHA-256 **53E98209CF47B509081805A3C7BA1E65A77C2DDECE77DB70148BBF7785EE3C79**, [Commuting](Commuting.md) at **7106F743FDD317405F3F3A379D24625885A628DFC0A168DDA0B083F63F71AB8B**, [Seven](Seven.md) at **5A332B4F05DB8F92856CB4F3111BA097A6633A5AEAB35F718A0C4E94A4B04E78** and [PlaneProducts](PlaneProducts.md) at **2D6545C247FB1E61BD92E2E0C1BA1B73937935B4CB6184B59E857A125BC06A1A**. The setup uses only the first two sections of [Mutual](../../B8/Mutual.md). In particular its additional minus-type hypothesis for a different assertion at width five is absent here.

The tests are finite. For the transfer, the two other potential fixed cosets are removed using §1 before forming the sum. For (4), the stabilizer must fix \(U\) pointwise. Mere invariance is insufficient. In the cube test, \(a,b\) have norm **one**, whereas the commutator calculation of §4 uses norm **zero**. In both computations the lift has order two on the quadratic space, even when its group representative has order four. Formula (5) gives the identity when \(a=b\), which explains why the two-dimensional anisotropic case needs its final separate test. All matrices have size at most \(2w\), the homomorphisms are actions of finite sections, and the auxiliary graph bound is given in [PlaneProducts](PlaneProducts.md).

The remaining nonclosed recognition problem concerns the irreducible actions. In particular no conclusion about the rank of the trilinear commutator form or the isomorphism type of the ambient simple group follows from irreducibility alone.
