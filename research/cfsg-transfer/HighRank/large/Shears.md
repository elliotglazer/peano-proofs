# Exclusion of all rank-two members of the point groups

**Theorem.** Let \(G\) be finite perfect and \(x\) an involution. Suppose the following conditions hold.

* \(M_x=C_G(x)\) is maximal among normalizers of nontrivial 2-subgroups and realizes the maximum elementary 3-rank in such normalizers.
* \(Q_x=O_2(M_x)\) is extraspecial of order \(2^{1+2w}\), with \(w\ge5\) and \(C_{M_x}(Q_x)\le Q_x\).
* The conjugacy class \(x^G\) meets \(Q_x\) outside \(\langle x\rangle\).

Then for every \(y\in x^G\cap Q_x-\{x\}\) the image
\[
                D_v=\pi_x(C_{Q_y}(x)),\qquad v=y\langle x\rangle
\]
has no rank-two element after subtraction of the identity in the action on \(V=Q_x/\langle x\rangle\). In particular the alternating trilinear form on \(D_v\) has zero radical.

We prove this using [Triples](Triples.md) and its indicated dependencies. Thus the class vectors form a single orbit \(\mathcal O\) spanning \(V\) under \(\Gamma=M_x/Q_x\). Every \(X_v\) is totally singular with \(X_v=X_v^\perp\) and \(D_v\) acts on it by all transvections with center \(v\) and the identity. Write \(E_v=X_v/\langle v\rangle\), \(n=w-1\), and identify \(D_v\) with \(E_v^*\) by the action. The rank-two elements together with the identity form a group \(H_v\) of shears with totally singular parameter space \(Y_v\) of dimension \(r=\dim\operatorname{rad}\tau_v\), constant on \(\mathcal O\). Each such nonidentity shear has just one class vector in its difference plane. Assume \(r>0\).

## 1. Opposite points force \(r=1\)

Take \(v,u\in\mathcal O\) with \((v,u)=1\), and nonzero parameters \(a\in Y_v,b\in Y_u\), represented in \(\langle v,u\rangle^\perp\).

First, \((a,b)=0\). Otherwise the product \(s(v,a)s(u,b)s(v,a)\) interchanges \(v,b\) and \(u,a\), by the shear formula of [Tensor §3](Tensor.md). It would put \(a,b\) in \(\mathcal O\), contrary to Triples.

Next \(a,b\notin X_v\). For \(a\) this follows from the parameter isomorphism of Tensor §2. If \(b\in X_v\), then \(s(u,b)v=v+b\) is a class vector in \(X_v\) distinct from \(v\). The group \(D_v\) adds \(v\) to that vector by some element, giving \(b\in\mathcal O\), again impossible.

We have
\[
                                  a+b\in X_v .                            \tag{1}
\]
If \(a\ne b\), the commutator of the two shears is the shear \(g\) on \(\langle a,b\rangle\), as in Triples §2. It fixes \(v\), hence preserves \(X_v\). Thus that plane meets \(X_v\) nontrivially. Indeed otherwise \(g\) would fix \(X_v\) pointwise and put its plane in \(X_v^\perp=X_v\). Since neither \(a\) nor \(b\) belongs to \(X_v\), (1) follows. It holds as well for \(a=b\).

Fixing \(b\) and varying nonzero \(a\) now proves \(r=1\). Two different choices would have their nonzero sum in \(X_v\), impossible for a nonzero parameter in \(Y_v\) in these representatives. Write \(s_v\) for the unique nonidentity member of \(H_v\), and \(P_v=\langle v,a\rangle\) for its difference plane.

## 2. The point group fixes its plane pointwise

There exists an opposite pair as in §1 with \(a\ne b\). Suppose instead that the normalized parameters agree for every opposite pair. Fix \(v,u,a\) as above. For every \(z\) opposite \(v\),
\[
                            P_z=\langle z,a+(z,a)v\rangle .
\]
If \((z,a)=1\), then \(z\notin\langle v,u,a\rangle\). Replacing \(z\) by \(s_vz=z+a+v\) if necessary makes it opposite \(u\) too, without changing its pairing with \(a\) or bringing it into that three-space. Now \(P_z\) contains both \(a+v\) and \(a+u\), independent vectors in the three-space. This is impossible.

Thus every opposite of \(v\) is perpendicular to \(a\) and has \(a\) in its plane. Repeating this conclusion along edges of the graph of opposite points, with the common parameter \(a\) on each edge reached, puts the entire component of \(v\) in \(a^\perp\). Its span contains \(a\) since \(u,u+a=s_vu\) are both opposite \(v\). But different components have perpendicular spans, and \(\mathcal O\) spans the nonsingular \(V\). This contradicts \(a\ne0\).

Take now a pair with \(a\ne b\). The shear \(g\) of §1 acts on \(X_v\) by adding \((a,-)(a+b)\), with \(a+b\in X_v-\langle v\rangle\). Thus its conjugation on \(D_v\), written additively, is
\[
                          t\longmapsto t+\eta(t)(a+b)s_v .
\]
In the notation of [Tensor (2), (5)](Tensor.md) at \(e=u\), the functional
\[
                   \ell(t)=(a,a_t)=f_v(t+s_v)+f_v(t)
\]
is linear, giving \(ta=a+\ell(t)v\). The action of \(g\) preserves \(f_v\), so \(\ell\) vanishes on \(\eta(t)(a+b)=1\), a spanning set. Therefore \(D_v\) fixes \(P_v\) pointwise. By transitivity the same holds at all points.

## 3. No two planes pair in rank two

For opposite points this follows from \((a,b)=0\) in §1. Suppose \((v,u)=0\) and the planes \(P_v=\langle v,a\rangle,P_u=\langle u,b\rangle\) pair in rank two. Then
\[
                               (v,b)=(u,a)=1 .
\]
An element \(t\in D_v\) fixing \(u\) preserves \(P_u\), by uniqueness of \(s_u\). It takes \(b\) to \(b\) or \(b+u\). Since it fixes \(a\) by §2, and these two vectors have different pairings with \(a\), it fixes \(b\). The action of \(D_v\) on \(b\) is free by Tensor §2 as \((v,b)=1\). We have proved that the orbit of \(u\) under \(D_v\) has size \(2^n\).

On the other hand, modulo \(\langle v\rangle\) the differences \(tu+u\) lie in the image of \(T(\alpha,-)\), with \(\alpha=(u,-)|_{E_v}\), by Tensor §1. The rank of this map is at most \(n-2\). If \(\alpha\) belongs to the radical of \(\tau_v\) the map is zero. Otherwise the alternating bilinear form \(\tau_v(\alpha,-,-)\) has in its radical both \(\alpha\) and the independent radical line of \(\tau_v\). This proves the bound. There are at most two lifts per image vector, giving orbit size at most \(2^{n-1}\), a contradiction.

Now the family \(\{P_v:v\in\mathcal O\}\) is stable under \(\Gamma\), contains only totally singular planes, and their pairings have rank at most one. Their shears are in \(\Gamma\). By [PlaneProducts](PlaneProducts.md) they generate a nontrivial normal 2-subgroup of \(\Gamma\), impossible since \(Q_x=O_2(M_x)\). This proves the theorem.

## 4. Source interface and objections

The image \(D_v\) here agrees with the source local image, as checked in [Tensor §4](Tensor.md). The pinned [type \(A_2\) step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S12InspUse.lean#L24-L44) and [larger-width dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Main.lean#L676-L695) handle this step without the B8 maximal local and 3-rank hypotheses. The theorem here is for the actual B8 input. Together with [Irreducible](Irreducible.md) and [NoPlane](NoPlane.md) it supplies the no-\(A_2\) assertion at every point, the irreducibility, the width bound \(w\ge6\), and the fixed-line and transvection conclusions at that stage. It does not prove the subsequent quotient identification or the ambient recognition.

The proof needs the exclusion of **a second** class vector in a shear plane. In §1 orthogonality of the two parameters does not imply they are distinct, so the coincident case is separately handled in §2. In §3 uniqueness of \(s_u\) gives only setwise invariance of its plane. The fixed vector \(a\) and the pairing \((u,a)=1\) are what exclude \(tb=b+u\). Finally the contraction rank bound uses a radical line independent of \(\alpha\) only in the case \(\alpha\) is not itself radical.

The versions read were [Triples](Triples.md) at SHA-256 **BD73981C26CB2D02AD8263C365590F846A3C9A8CF3059F0954602535C5EE52EA**, [Tensor](Tensor.md) at **D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272**, and [PlaneProducts](PlaneProducts.md) at **2D6545C247FB1E61BD92E2E0C1BA1B73937935B4CB6184B59E857A125BC06A1A**. The graph steps concern subsets of a finite module and admit the explicit path bound in PlaneProducts. No root-group classification is used.
