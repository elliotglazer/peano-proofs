# A point shear cannot have a second class vector in its plane

Assume the hypotheses of [Irreducible](Irreducible.md) and that \(M_x\) realizes the maximum elementary 3-rank \(e_3\) in a 2-local. Use [Maximal](Maximal.md) and [Pure](Pure.md). In particular \(X_v=X_v^\perp\), \(\eta:D_v\simeq E_v^*\) with \(E_v=X_v/\langle v\rangle\), and the alternating form \(\tau_v\) is nonzero at every class vector \(v\). The space \(Y_v\) of parameters of the rank-two shears in \(D_v\) is totally singular, of dimension \(r_v=\dim\operatorname{rad}\tau_v\). Write \(F_v=\operatorname{Fix}_V D_v\).

**Theorem.** All class vectors form a single \(\Gamma\)-orbit. For every nonidentity shear \(s(v,a)\in H_v\) its difference plane \(\langle v,a\rangle\) contains just one class vector, namely \(v\).

## 1. Fusion and the effect of a second point

If \(D_v\) fixes another class vector \(u\), then \(X_v,X_u\) are complementary by [Orbits §1](Orbits.md) and maximality of their dimensions. The action of \(D_v\) on \(X_u\) is dual to that by all additions with center \(v\) on \(X_v\). Every nonidentity member would then have rank two on subtracting the identity in \(V\), contrary to \(\tau_v\ne0\) by [Tensor (3)](Tensor.md).

Consequently every 2-subgroup \(P\) containing \(D_v\) fixes \(v\). Otherwise \(P_v\) is proper in \(P\), while \(P_v\) contains \(D_v\) and therefore fixes exactly one class vector. Its normalizer in \(P\) must fix that vector, contradicting the 2-group normalizer condition. Thus Sylow conjugacy gives the asserted single orbit, denoted \(\mathcal O\). Write \(r=r_v\) and \(n=w-1\).

Suppose \(s=s(v,a)\in H_v\) has a class vector \(a\ne v\) in its plane. We may replace a parameter by its sum with \(v\) without changing the shear. As \(D_v\) centralizes \(s\), it preserves this plane and permutes \(a,a+v\), necessarily interchanging them by some element. Thus all three points belong to \(\mathcal O\). Also \(D_a\) centralizes \(s\). Indeed \(s\) fixes \(a\), so normalizes \(D_a\), and on \(X_a\) it adds only multiples of \(a\), since \(X_a\) is perpendicular to \(a\). Such an action commutes with the full action of \(D_a\) on \(X_a\), which is faithful. Hence \(D_a\) also preserves the plane and interchanges \(v,v+a\) by some element. Together the two groups give all permutations of the three points, centralizing \(s\). It follows that \(s\in H_a\cap H_{a+v}\) as well.

Fix \(u\in\mathcal O\) opposite \(v\), meaning \((u,v)=1\), and choose the representative \(a\) perpendicular to \(u\). The nonzero functional \(\ell:D_v\to\mathbf F_2\) defined by \(ta=a+\ell(t)v\) satisfies
\[
                 \ell(t)=(a,a_t)=f_v(t+s)+f_v(t),                      \tag{1}
\]
where \(a_t\) is the parameter in [Tensor (2)](Tensor.md) with \(e=u\). Indeed \(\eta(s)\) is radical, \(a_s=a\), and \(f_v(s)=0\). We keep additive notation for the elementary group \(D_v\).

## 2. The other shears

Take any \(0\ne b\in Y_u\) represented in \(\langle v,u\rangle^\perp\). We claim
\[
                                  (a,b)=1 .                              \tag{2}
\]
If \(a=b\), the argument of §1 applied at \(u\) as well as \(v\) puts \(s(v,a),s(u,a)\) in \(H_a\). This gives two nonperpendicular members \(v,u\) of \(\widetilde Y_a\), impossible. If \((a,b)=0\) with \(a\ne b\), the commutator of \(s(v,a)\) and \(s(u,b)\) is the shear \(g\) on the plane \(\langle a,b\rangle\). This follows by multiplying the differences as in [Irreducible §4](Irreducible.md). It fixes \(v,u\) and preserves \(X_v\).

Here \(a\notin X_v\) by the injectivity in Tensor §2. Thus the plane \(\langle a,b\rangle\) meets \(X_v\) in exactly one line. A zero intersection would force the difference on \(X_v\) to vanish, putting the whole plane in \(X_v^\perp=X_v\). Write the nonzero vector on the line as \(c=b+\epsilon a\). As \(a,b\perp u\), \(c\) is not \(v\). On \(X_v\) the shear \(g\) adds \((a,-)c\), and on \(E_v\) this is a nontrivial transvection. On \(D_v\simeq E_v^*\) it induces
\[
                           t\longmapsto t+\eta(t)(c)s ,
\]
since the functional on \(E_v\) from \(a\) is \(\eta(s)\). By invariance of \(f_v\), (1) implies that \(\ell\) vanishes on the affine hyperplane \(\eta(t)(c)=1\). That hyperplane spans \(D_v\), a contradiction. This proves (2).

Equation (2) implies \(r=1\). By transitivity, each class vector has exactly one shear, and its plane has all three points in the orbit. Section 1 implies that these planes partition \(\mathcal O\) into triples. Two distinct planes have pairing rank zero or two. Indeed if there is any nonzero pairing, choose an opposite pair \(v,u\) across the two planes and complete their bases with \(a,b\) as above. Then (2) gives rank two.

## 3. A vector fixed at two points

Let \(P=\langle v,a\rangle\) be one of the triples. Then
\[
                    X_v\cap X_a=\langle i\rangle
\]
for some nonzero \(i\). Indeed \(a\notin X_v\), \(v\notin X_a\) by mutuality. The index-two subgroup \((D_v)_a\) fixes the intersection pointwise since any difference there would be \(v\). Its fixed space on \(X_v\) has dimension two and contains \(v\), so the intersection has dimension at most one. If it were zero, \(X_v,X_a\) would be complementary invariant spaces for \((D_v)_a\), with dual actions. Every nonidentity member of that subgroup would be in \(H_v\). Its rank \(n-1\) exceeds one, impossible.

Thus \(\ell(t)=\eta(t)(i)\) for all \(t\in D_v\). The two nonzero functionals have the same kernel since an element fixing \(a\) fixes \(i\). Reversing the roles gives the same assertion at \(a\). Consequently the vector
\[
                                 c=i+v+a
\]
is fixed by \(D_v\) and \(D_a\). It is nonzero since \(a\notin X_v\), and is perpendicular to \(P\). By [Orbits (2)](Orbits.md), \(F_v,F_a\) have dimension two. They are distinct since \(D_v\) does not fix \(a\). Hence \(F_v\cap F_a=\langle c\rangle\), so any element of \(\Gamma\) fixing \(v,a\) fixes \(c\).

## 4. The cubic calculation

Let \(Q\) be another triple plane. If \(P\perp Q\), the shear on \(Q\) fixes \(v,a\), hence \(c\). Thus \(c\perp Q\). Suppose the pairing has rank two. Choose the basis \(u,b\) of \(Q\) dual to \(v,a\), respectively. In particular \((v,u)=(a,b)=1\) and \((a,u)=(v,b)=0\). We shall prove \(c\perp b\).

For \(t\in D_v\) write
\[
                    f(t)=f_v(t)=(tu,u),\qquad g(t)=(tu,b).
\]
The matrix of the pairing between \(Q\) and \(tQ\) on the corresponding bases is
\[
                            \begin{pmatrix} f(t)&g(t)\\g(t)&0\end{pmatrix}.
\]
It is symmetric since \(t\) is an involution or the identity. The last entry vanishes because \(b\perp v\) and \(tb+b\in X_v\) is singular. The matrix cannot have rank one, also when \(Q=tQ\). Therefore \(g(t)=0\) implies \(f(t)=0\). Since \(su=u+a\), \(ta=a+\ell(t)v\), we have \(g(t+s)=g(t)+1\). With (1) this gives the exact identity
\[
                                 f(t)=\ell(t)g(t).                        \tag{3}
\]

Identify \(D_v=E_v^*\) by \(\eta\). Write \(\beta=(b,-)|_{E_v}\). In the coordinates of Tensor, \(g(t)=(a_t,b)\) has degree at most two and its alternating polar form is
\[
                            \omega(h,t)=\tau_v(\beta,h,t).
\]
This is immediate from Tensor (2). The cubic polarization of (3), using Tensor (5), gives
\[
       \tau_v(h,t,j)=\ell(h)\omega(t,j)+\ell(t)\omega(j,h)+\ell(j)\omega(h,t).
\]
Indeed expanding the seven terms leaves just the terms with the linear argument in one position and the two different arguments of the polar form in the other positions. Since \(\tau_v\ne0\), \(\omega\ne0\). Put \(h=\beta\). Alternation gives \(\omega=\ell(\beta)\omega\), hence \((b,i)=\ell(\beta)=1\). This proves \((b,c)=1+0+1=0\). Interchanging \(v,a\) and \(u,b\) simultaneously proves \((u,c)=0\) with the same \(i,c\).

We have \(c\perp Q\) for every triple plane, including \(P\). Their class vectors span \(V\) by irreducibility. Thus \(c=0\), contrary to §3. This proves the theorem.

## 5. Scope and checks

This uses the actual maximal local 3-rank hypothesis through [Pure](Pure.md), at SHA-256 **352294D863BDC9C4B89A395F7C97F8B2253E77946943260D851202E6FDF7DE14**. The source [type \(A_2\) dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S12InspUse.lean#L24-L44) uses the classification of components of a root-involution group. Here the argument uses the group-derived cubic from [Tensor](Tensor.md), SHA-256 **D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272**.

There is no assumption that \(X_v\) consists of class vectors, or that every singular vector is a class vector. In §2 the alternative of a common parameter is checked before using the plane commutator. The matrix in §4 is allowed to be zero. Its rank-one exclusion was proved using every nonzero member of each triple, justified only after §1. The result leaves open point shears whose planes have just one class vector.
