# The orbits cannot mix the two rank-two alternatives

Use [Irreducible](Irreducible.md), [Tensor](Tensor.md) and [NoPlane](NoPlane.md). We retain all their standing hypotheses. For a class vector \(v\) write
\[
         X_v=K/\langle x\rangle,\quad d_v=\dim X_v-1,\quad
         E_v=X_v/\langle v\rangle,\quad n=w-1,\quad c_v=n-d_v .
\]
Write \(\tau_v\) on \(E_v^*\) for the form of Tensor §1 and \(r_v\) for the dimension of its radical.

**Theorem.** If even one class vector \(v\) has no type \(A_2\) in \(D_v\), all class vectors form a single \(\Gamma\)-orbit, and all satisfy the conclusions of NoPlane. More generally this transitivity holds whenever some \(v\) has \(c_v=r_v=0\).

The main step is a restriction on a second class vector \(v\) fixed by \(D_u\). No assumption on the types in \(D_u\) is made.

## 1. A point fixed by a different point group

Suppose \(v\ne u\) and \(D_u\) fixes \(v\). We claim that
\[
\begin{gathered}
 (u,v)=0,\qquad u\notin X_v,\qquad v\notin X_u,\qquad X_v\cap X_u=0,\\
 \text{either}\quad u\in X_v^\perp,\quad d_v+1\le r_u,\\
 \text{or}\quad u\notin X_v^\perp,\quad c_v=c_u=0,\quad
                \tau_v((u,-)|_{E_v},-,-)=0 .                          \tag{1}
\end{gathered}
\]
The perpendicularity follows from the free action in Tensor §2. The only nonzero fixed vector of \(D_u\) on \(X_u\) is \(u\), whence \(v\notin X_u\) and \(u\notin X_v\) by mutuality. Since \(D_u\le\Gamma_v\), the intersection \(X_v\cap X_u\) is \(D_u\)-invariant. A nonzero such intersection would contain \(u\), proving the first line.

If \(u\in X_v^\perp\), then \(D_u\) fixes \(X_v\) pointwise since the differences are in \(X_v\cap X_u\). In general
\[
                           \dim\operatorname{Fix}_V D_u=r_u+1.           \tag{2}
\]
Indeed, use the coordinates of Tensor §2 at \(u\). No fixed vector pairs to one with \(u\). For \(p\) in the complementary space \(U\), fixing requires both \((p,a_t)=0\) and \(L_t p=0\) for all \(t\in D_u\). The first condition implies the second by (2) in Tensor, since all values of \(T\) are sums of three parameters. The span of the parameters maps onto \(U/E_u\) and intersects \(E_u\) in precisely the span of the values of \(T\). For the latter equality, a sum with image zero in \(U/E_u\) has parameter indices summing to zero by the isomorphism there. Recursively adding them expresses the sum of parameters as a sum of \(T\)-terms. This intersection has codimension \(r_u\) in \(E_u\) by its annihilator. Thus the span has codimension \(r_u\) in \(U\), proving (2). The disjoint sum \(X_v+\langle u\rangle\) in this fixed space now gives the first alternative in (1).

Suppose instead \(u\notin X_v^\perp\). The group \(D_u\) fixes \(X_v\cap u^\perp\) pointwise by the same intersection argument, and acts freely at a vector in \(X_v\) pairing to one with \(u\). Thus
\[
                  n\le n+c_u=\log_2|D_u|\le d_v=n-c_v\le n.
\]
Equality gives \(c_u=c_v=0\), and \(D_u\) acts on \(X_v\) by **all** additions
\[
                   I+b\alpha,\qquad \alpha=(u,-)|_{X_v},\quad
                   b\in\ker\alpha .
\]
Here \(\alpha\) is nonzero, vanishes on \(v\), and descends to \(E_v\). All additions of this form on \(E_v\) occur as well.

Identify \(D_v\) with \(E_v^*\) by its faithful transvection action. The action of \(\Gamma_v\) by conjugation becomes the dual action. Thus \(D_u\) preserves the function \(f_v\) of Tensor §3 on \(E_v^*\) while inducing all maps
\[
                     h\longmapsto h+h(b)\alpha\qquad(b\in\ker\alpha).
\]
For \(h\notin\{0,\alpha\}\) some such \(b\) has \(h(b)=1\). The function
\[
                          g(h)=f_v(h+\alpha)+f_v(h)
\]
therefore vanishes off \(\{0,\alpha\}\). Its degree is at most two since \(f_v\) has degree at most three. Choose a three-space in \(E_v^*\) missing \(\alpha\), possible as \(n\ge4\). The sum of \(g\) on this space vanishes, as every monomial of degree at most two in three binary variables has even sum. This gives \(g(0)=0\), hence \(g(\alpha)=0\) as well. Taking two further differences and using Tensor (5) puts \(\alpha\) in the radical of \(\tau_v\), proving (1).

## 2. The transitivity assertion

Let \(c_v=r_v=0\). Then neither alternative of (1) is possible at \(v\). In the first alternative \(d_v+1=w\) while \(r_u\le w-1\), and in the second alternative the radical is trivial. In particular the only point group \(D_u\) fixing \(v\) has \(u=v\).

Take a Sylow 2-subgroup \(P\) of \(\Gamma\) containing \(D_v\). It fixes a nonzero vector by parity, necessarily \(v\) by (2). For any class vector \(u\), some conjugate of \(D_u\) is contained in \(P\). Thus the corresponding conjugate of \(u\) equals \(v\). This proves transitivity. The hypothesis of the first sentence of the theorem implies \(c_v=r_v=0\) by NoPlane.

## 3. A restriction even in the presence of type \(A_2\)

If \(d_v\) is minimal among all class vectors and \(c_v>0\), then \(D_v\) fixes no other class vector. Indeed with \(u=v\) as the acting index in (1), the first alternative would require an index of strictly smaller \(d\), and the second requires \(c_v=0\). Hence \(\Gamma_v\) contains every 2-subgroup \(P\) containing \(D_v\), even if (2) gives more than one fixed vector. To prove this, \(N_P(D_v)\) fixes \(v\) by uniqueness among class vectors. If the subgroup \(P_v\) fixing \(v\) is proper in \(P\), its normalizer strictly contains it by the 2-group normalizer lemma. But \(P_v\) contains \(D_v\) and fixes only \(v\) among class vectors, so its normalizer fixes \(v\), a contradiction. Consequently there is at most one orbit with this minimal \(d_v<n\), by Sylow conjugacy. Other orbits, if present, must have \(r_u\ge d_v+1\) by (1), since their point groups have conjugates fixing a point of this minimal orbit.

## 4. Scope and tests

The source [excludes the rank-two alternative for every point](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Main.lean#L676-L690) before its final fixed-line argument. Here one such point suffices in the B8 setting. The proof uses no assumption that all class vectors already have the same core intersection dimension. In particular the argument descending to \(E_v^*\) in §1 occurs **after** proving \(c_v=0\) by counting. The three-space test is valid in the boundary case \(n=4\). A two-space would allow a quadratic monomial with odd sum. The only additional input to [Tensor](Tensor.md) and [NoPlane](NoPlane.md) is Sylow conjugacy and the elementary normalizer condition for a proper subgroup of a finite 2-group.

Versions read include [NoPlane](NoPlane.md) at SHA-256 **5C3A3F8873100BA143E02DD7E92D9CE7A9632F6BFD7D9739D26042FED1EB9803** and [Tensor](Tensor.md) at **D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272**. The theorem leaves two cases, a single orbit with zero radical and faithful transvection action, or type \(A_2\) at every class vector.
