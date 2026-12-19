# Two point groups share an involution

Use the hypotheses and conclusions of [Shears](Shears.md) and [NoPlane](NoPlane.md). Write \(\mathcal O\) for the orbit of class vectors in \(V\), \(n=w-1\ge5\), \(E_v=X_v/\langle v\rangle\), and identify \(D_v\) with \(E_v^*\) by the transvection action on \(X_v\). Its invariant cubic function \(f_v\) has alternating third polarization \(\tau_v\) with zero radical. The group \(D_v\) has fixed line \(\langle v\rangle\) and \(N_\Gamma(D_v)=\Gamma_v\).

**Theorem.** For every \(v\in\mathcal O\) there is \(u\in\mathcal O-\{v\}\) for which \(D_v\cap D_u\ne1\). Every nonidentity member of such an intersection has totally singular difference space, of even dimension at least four.

The ingredients are the cubic and the positions of the points. This avoids classifying elementary abelian subgroups with pairwise trivial intersections of their conjugates.

## 1. Difference norms and a dihedral argument

For \(t\in D_v\) we have on all of \(V\)
\[
                       q((t-I)p)=(p,v)f_v(t).                            \tag{1}
\]
The difference from \(v^\perp\) lies in \(X_v\), and the value for vectors pairing to one with \(v\) follows from [Tensor §3](Tensor.md), since the norm is linear on the difference space. Thus \(f_v(t)=1\) singles out \(v\) intrinsically from \(t\), and in particular cannot occur in a nontrivial intersection with \(D_u\), \(u\ne v\). This proves the singularity assertion. The rank assertion follows from Tensor (3), alternation and the zero radical.

Suppose for contradiction that \(D_v\cap D_u=1\) for all distinct points, as would hold by transitivity if the assertion failed at one. Then
\[
                     C_\Gamma(t)\le\Gamma_v\qquad(1\ne t\in D_v),          \tag{2}
\]
because a centralizer element carries \(D_v\) onto another point group containing \(t\).

The function \(f_v\) takes both values on nonzero arguments. It cannot vanish identically by its polarization. If it were one off zero, its sum on \(D_v\) would be odd, impossible since each monomial of degree at most three in \(n\) binary variables has even sum.

We claim that **every** \(t\in D_v\) with \(f_v(t)=1\) fixes a point of \(\mathcal O\) other than \(v\). Suppose it fixes only \(v\). Take an opposite point \(e\) and a nonidentity \(s\in D_e\) with \(f_e(s)=0\). These two involutions are not conjugate by (1). Thus \(ts\) has even order \(2m\), since an odd-order product makes the two involutions conjugate. Put \(h=(ts)^m\), a central involution of their dihedral group. By (2), \(h\) fixes both \(v,e\). In particular \(h\ne t\) since \(D_v\) acts freely on \(e\).

In the dihedral group \(th=t(ts)^m\) is conjugate to \(s\) for \(m\) odd, to \(t\) for \(m\) even, by conjugating \(t\) and \(s=t(ts)\) by powers of \(ts\). But
\[
                         q((th-I)e)=q((t-I)e)=1 ,
\]
excluding conjugacy to \(s\). Consequently \(th\) belongs to some \(D_p\) by conjugacy to \(t\). Since \(t\) centralizes \(th\), (2) implies \(tp=p\). Hence \(p=v\) and \(h\in D_v\), contradicting that a nonidentity element of \(D_v\) cannot fix \(e\). This proves the claim.

If an element \(t\in D_v\) with \(f_v(t)=1\) fixes \(u\in\mathcal O\), then \(u\in X_v\). Indeed \(t\) preserves \(X_u\), so all its differences on \(X_u\) are singular. Equation (1) gives \(v\in X_u^\perp=X_u\), equivalent to the assertion by mutuality. In particular \(\mathcal O\cap X_v\) has at least two members.

## 2. Exactly one line through a point

Take \(u\in \mathcal O\cap X_v-\{v\}\). We have \(v\in X_u\), and \(v+u\in\mathcal O\) by the action of \(D_v\) on \(X_v\). Consider the two hyperplanes
\[
                    A=(D_v)_u,\qquad B=(D_u)_v .
\]
They are normal in \(\Gamma_{v,u}\), the stabilizer fixing both points, and commute by the assumed trivial intersections. An element \(t\in D_v-A\) carries \(u\) to \(u+v\). Its stabilizer in \(B\) under conjugation is trivial. In fact a member of \(B\) centralizing \(t\) lies both in \(D_u\) and in \(D_{u+v}\). On the other hand \(B\) acts by conjugation on \(D_v\) preserving \(A\). Its orbit on \(t\) therefore fills \(D_v-A\), since both have size \(2^{n-1}\). It follows that
\[
           f_v\text{ is constant on }\{\xi\in E_v^*:\xi(u)=1\}.            \tag{3}
\]

There cannot be a second independent class direction in \(X_v/\langle v\rangle\). Otherwise (3) holds for two independent coordinate functionals \(\ell_1,\ell_2\), with the same constant \(c\) since the two affine hyperplanes intersect. In a basis using those two coordinates, \(f_v+c\) is supported on \(\ell_1=\ell_2=0\). Therefore
\[
                    f_v+c=(1+\ell_1)(1+\ell_2)g
\]
with \(g\) of degree at most one in the remaining coordinates. Indeed the squarefree polynomial of a binary function is unique by successively evaluating each variable at zero and one. The displayed product with the restriction to the common kernel is that polynomial, and a monomial of \(g\) of degree at least two would give degree at least four. The third polarization of \(f_v\) then involves at most three independent linear functionals, so has nonzero radical since \(n\ge5\). This contradiction proves
\[
                          \mathcal O\cap X_v=\{v,u,v+u\}.                 \tag{4}
\]
Consequently the constant in (3) is zero. If the constant were one, an element outside \(A\) would interchange \(u,v+u\) and by (1), (4) have no other fixed point than \(v\), contrary to §1.

## 3. An impossible stabilizer

Write \(\ell(\xi)=\xi(u)\) on \(E_v^*=D_v\). Since \(f_v\) vanishes where \(\ell=1\), the same squarefree argument gives
\[
                          f_v=(1+\ell)g
\]
with \(g\) of degree at most two on \(A=\ker\ell\), extended constantly along a chosen complementary line. Its polar form \(\omega\) on \(A\) is alternating, and the third polarization of \(f_v\) is
\[
    \tau_v(\alpha,\beta,\gamma)
      =\ell(\alpha)\omega(\beta,\gamma)
        +\ell(\beta)\omega(\gamma,\alpha)+\ell(\gamma)\omega(\alpha,\beta),
\]
extending \(\omega\) by zero on the same complementary line. The form \(\omega\) is nonsingular on \(A\), since an element of its radical in \(A\) would be in the radical of \(\tau_v\). In particular for every \(\alpha\) with \(\ell(\alpha)=1\) the contraction \(\tau_v(\alpha,-,-)\) has radical exactly \(\langle\alpha\rangle\). Its restriction to \(A\) is nonsingular and it vanishes on \(\alpha\).

Choose \(p\in\mathcal O\) with \((p,v)=0,(p,u)=1\). This is possible because \(\mathcal O\) spans \(V\), and \(D_v,D_u\) induce on \(\langle v,u\rangle\) the two transvections generating the full binary linear group. They transport any nonzero restriction of a pairing functional to the desired one. Put \(\alpha=(p,-)|_{E_v}\), so \(\ell(\alpha)=1\).

We claim \(|(D_v)_p|=2\). Indeed modulo \(v\) the differences on \(p\) are \(T(\alpha,\eta(t))\), by Tensor (1), so their vanishing requires \(\eta(t)=0\) or \(\alpha\). For \(t\) of index \(\alpha\) choose coordinates with an opposite \(e\) as in Tensor (2). Write \(p=c_0 v+a_t+b\) with \(b\in E_v\) represented in \(\langle v,e\rangle^\perp\), possible since \(a_t,p\) give the same functional on \(E_v\) and \(E_v\) is maximal singular there. Then
\[
                       0=q(p)=q(a_t)+(a_t,b)=0+(a_t,b)
\]
by \(f_v(t)=0\). The coefficient \((p,a_t)\) in Tensor (2) thus vanishes as well. This proves the claim.

But by (2) a nontrivial such stabilizer has rank at least \(\lceil n/2\rceil\). Indeed if \(1\ne t\in (D_v)_p\), then \(t\) acts by conjugation on the elementary \(D_p\). Its fixed subgroup has rank at least \(\lceil n/2\rceil\) by the square-zero difference. Take any nonidentity \(b\) there. By (2) it fixes \(v\), so acts on \(D_v\). Its fixed subgroup likewise has rank at least \(\lceil n/2\rceil\), and by (2) again this subgroup fixes \(p\). This contradicts \(|(D_v)_p|=2\), proving the theorem.

## 4. Scope and checks

This supplies the existence asserted by [the pinned claim 14.3](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Early.lean#L57-L79). The subgroup generated by the conjugates of \(D_v\) containing the common involution strictly contains \(D_v\), since the two point groups have equal order and distinct fixed lines. The [source case analysis](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S4TwoMain.lean#L33-L148) uses a list for the trivial-intersection alternative. The proof here uses no such list and no transitivity of a normalizer on nonidentity members.

In §1 the element \(h\) is central in the dihedral group only. The use of (2) at \(s\), whose differences are totally singular, is essential to make \(h\) fix \(e\). The two conjugacy classes of reflections in that dihedral group alone give the dichotomy for \(th\). In §3 the contraction detects fixing \(p\) only modulo \(v\). The norm equation supplies the missing coefficient. The final size bound uses (2) twice to get a fixed subgroup back in the required point group.

The version of [Shears](Shears.md) used was SHA-256 **F2C348772D9EB7CE636F10A115E97D30BF13B76530C6E1477A55645558ED11A1**. The only additional operations are on finite dihedral groups, binary linear spaces and binary functions of degree at most three. The theorem does not specify which rank or orbit of common involutions must occur.
