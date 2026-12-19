# Width six and the local rank bound in the grid case

Use [Labels](Labels.md), with \(w=6\). Assume additionally \(e_3\ge4\), where \(M_x\) realizes this maximum elementary 3-rank in a 2-local. In particular \(3^4\mid |\Gamma|\), by passage through the 2-kernel. 

**Theorem.** Neither of the remaining configurations in Labels can occur. Thus at every width covered by Grid, a four-dimensional plus grid implies the full-rank hypothesis of [Full](Full.md) under this rank bound.

## 1. Counts common to both configurations

Write \(B=B_v,\ \dim B=4,\ D=D_v,\ |D|=32\), and use \(E_v=X_v/\langle v\rangle\). In both configurations the 3-part of \(|\Gamma_v|\) is at most three by Grid §7. Indeed \(\Gamma_v/D_v\) is either \(S_5\) or a subgroup of the stabilizer of a totally isotropic plane in \(\operatorname{Sp}_4(2)\). The latter stabilizer has order 48. It acts as \(\mathrm{GL}_2(2)\) on the plane and contragrediently on the complementary quotient, with kernel the eight symmetric binary two-by-two matrices acting by additions from a dual plane. These statements follow by extending a basis of the plane to dual hyperbolic pairs for the alternating form. Hence
\[
                            n=|\mathcal O|,\qquad 27\mid n.              \tag{1}
\]

As in [Six §4](Six.md), map \(v^\perp\to D\) by pairing on \(E_v\), with kernel \(X_v\), and write \(m(\alpha)\) for the number of class points above \(\alpha\). For \(\alpha\ne0\) the fiber contains 32 singular vectors by norm toggling in \(X_v\). If \(\alpha\) is exterior to \(B\), then
\[
            16\mid m(\alpha),\qquad
            32\mid m(\alpha)\text{ if } f_v(\alpha)=1 .                \tag{2}
\]
Indeed the contraction at \(\alpha\) has rank four on \(D\), so the orbit of a point under \(D\) has size at least 16. Its stabilizer is contained in \(\langle\alpha\rangle\). For later use, **every singular vector over any nonzero \(\alpha\) is fixed by \(\alpha\) precisely when \(f_v(\alpha)=0\)**. Write the vector as \(\lambda v+a_\alpha+b\), \(b\in E_v\), in Tensor (2). Its difference under \(\alpha\) is \((b,a_\alpha)v\) by alternation. This coefficient is \(q(a_\alpha)=f_v(\alpha)\) by singularity. This proves the second divisibility.

Set
\[
                   r=\sum_{p\in\mathcal O}(-1)^{(p,z)}
                          \qquad(z\in\mathcal O).
\]
The value is independent of \(z\) by transitivity. For each \(z\in X_v\cap\mathcal O-\{v\}\), \(z+v\) is also in the orbit. Averaging the two sums and using the sum for \(v\) gives
\[
          r=\sum_{\alpha\in D}m(\alpha)(-1)^{\alpha(z+\langle v\rangle)},
          \qquad n=2\sum_{\alpha\in D}m(\alpha)-r .                      \tag{3}
\]
We will use (3) at the column residue \(j\) and at each row residue in Labels (4).

## 2. The five matchings

Here all fifteen nonzero elements of \(B\) are grid directions. Thus \(m(0)=33\), from \(v\), the two lifts of \(j\), and two lifts of each of the fifteen row residues. The action on \(B^\#\) is transitive. At each direction, the intrinsic form on the two-dimensional residue is hyperbolic by Shared §3. Thus the two endpoints in Labels (1) have plus refinements, since a hyperbolic pair splits off at the given singular direction.

The six minus refinements and the ten plus refinements are each transitive under this \(S_5\). Here are details to justify using constant fiber counts. In the model of Shared §3 by even subsets \(X\) of six letters modulo complementation, the refinements are
\[
                    Q_J(X)=|X|/2+|X\cap J|\pmod2
\]
for odd subsets \(J\) modulo complementation. The formula is well-defined with the required polar form. The sixteen functions are distinct by the tests on pairs. A singleton gives five nonzero singular vectors, namely pairs containing the given letter. A triple gives nine, the pairs crossing its partition into triples. Transitivity on the six letters follows from transitivity on pairs, since a nontrivial partition into point orbits would distinguish some pairs from others. For each partition into triples, a perfect matching contains one or three crossing edges. The sum over the five matchings is nine, so exactly two have three. Conversely the union of any two matchings is a six-cycle and determines its unique bipartition. Thus the ten partitions correspond equivariantly to the pairs of matchings, a transitive set.

Choose a reference endpoint \(s_0\). It has \(f_v(s_0)=0\), and \(Q_{s_0}\) is plus. Since \(Q_{s_0+b}=Q_{s_0}+\omega(b,-)\), translating the argument by \(b\) shows the sign is preserved exactly when \(Q_{s_0}(b)=0\), or equivalently \(f_v(s_0+b)=0\). Put
\[
  m(\alpha)=
  \begin{cases}
       a=16i,& Q_\alpha\text{ plus},\quad i\in\{0,1,2\},\\
       b=32j_0,& Q_\alpha\text{ minus},\quad j_0\in\{0,1\},\\
       k,& \alpha\in B^\# .
  \end{cases}
\]
The first two lines concern exterior elements and use (2). At the row with direction \(t\), the evaluation of an exterior \(\alpha\) on its residue is \(Q_\alpha(t)\), by Labels (3)–(4). A pair \(t\) crosses six of the ten triple partitions and contains two of the six singleton labels, giving sign sums \(2,-2\) respectively. The sign sum over \(B^\#\) is \(-1\). Comparing this row with the column in (3) yields
\[
 \begin{aligned}
          r&=33+2a-2b-k=33-10a-6b+15k,\\
          k&=(3a+b)/4,\qquad
          n=33+660i+696j_0 .
 \end{aligned}
\]
The six values of \(n\) are \(33,693,1353,729,1389,2049\). By (1) only 729 remains, with \(r=-39\).

To exclude it, use the symmetric integer matrix \(A\) indexed by **all** nonzero singular vectors of \(V\), with entries \((-1)^{(p,q)}\). Let \(J\) denote the all-ones matrix. Then
\[
                   A^2=2048\,1+32A-J .
\]
Indeed in the dot-product model of the plus twelve-space, the sum of \((-1)^{q_V(x)}\) over all vectors is 64 by summing on one factor first. Translating by \(p+q\) gives the same sum with a linear twist and factor \((-1)^{q_V(p+q)}=(-1)^{(p,q)}\). Express the singular indicator as \((1+(-1)^{q_V(x)})/2\), and subtract the contribution of zero to obtain the identity. Therefore
\[
                    96(A+32\,1)=(A+32\,1)^2+J .
\]
Applying this to the indicator vector of \(\mathcal O\) gives \(96n(r+32)\ge0\) by sums of integer squares, contradicting \(r=-39\).

## 3. Three disjoint pairs of labels

Suppose instead that \(\Delta=T^\#\) for a totally isotropic plane \(T\) and that the three pairs \(\Pi_t\) are disjoint. First we prove
\[
                  m(0)=9,\qquad m(t)=12\quad(t\in T^\#).                \tag{4}
\]

If \(u\in X_v\cap\mathcal O-L_v\) has residue projecting to \(b\in B-T\) in Labels (3), then
\[
                               D_u\cap B_v=1.
\]
In fact any nonidentity element of this intersection is shared of difference rank four. If its action in Shared is linear, its point span contains \(L_v\) by Grid §6 and has dimension at most two. This excludes \(u\). Otherwise it is a grid. Indeed Clifford §3 excludes both exceptional fifteen-point cases, and Movement excludes minus and symplectic actions in dimension four, using its first assertion, §2 and the rank bounds of §§5–6. For a grid \(u\) has to be on the row through \(v\), since \(u\in X_v\) and is off the column. But its projection would be in \(T^\#\) by Labels (4).

Now \(v\in X_u\) by mutuality, so \((D_u)_v\) has order 16. Its image in \(\Gamma_v/D_v\) has order at least eight by the trivial intersection just proved and the index two of \(B_v\) in \(D_v\). This image fixes \(b\) since it fixes \(u\) and the action on \(E_v/\langle j\rangle\) is the action on \(B\) by (3) of Labels and invariance of \(\omega\). But in the stabilizer of \(T\) in \(\operatorname{Sp}_4(2)\) the stabilizer of \(b\notin T\) has order four. Indeed the former is transitive on the twelve vectors outside \(T\). Its linear part is transitive on nonzero images modulo \(T\) and the symmetric matrices evaluated on any such image fill \(T\). This contradiction excludes every such \(u\). The column has three class points and there are exactly two further class points for each of three directions by Labels §2, giving \(m(0)=9\).

For \(t\in T^\#\), use its grid \(W=W_t,\ I=I_t,\ F=W^\perp\). Among the points of \(W\), precisely the four points dual to \(v\) for \(\beta_t\) lie over \(t\). Indeed on \(X_v\) one has \(d_t X_v=\langle v\rangle\), \(d_t=t-1\), and hence a point \(q\in W\) induces the functional \(\beta_t(q,v)t\). Also \(W\cap\mathcal O=I\).

Consider \(p\in\mathcal O\cap(F-W)\). The subspace \(J=W\cap X_p\) is coisotropic for \(\beta_t\) and contains a nonzero \(Q\)-singular vector \(q\), as in Grid §4. Thus \(p\in X_q\) by mutuality. For each \(q\in I\), exactly four class vectors of \(X_q\) lie outside \(W\), since the row and column account for five of its nine points. All four belong to \(F\). In fact each lies on the row of another grid at \(q\), with direction \(t'\) perpendicular to \(t\) in \(B_q\), so the functional \(t\) annihilates this row by Labels (3)–(4). This gives fixation by \(t\).

Such a \(p\) belongs to just one \(X_q\) for \(q\in I\). For another point on the same column this follows from \(X_q\cap X_{q'}=L_q\) in Grid §6. For a point on a different row, the images \(Y_q,Y_{q'}\) in \(F/W\) are complementary by Grid (5), so they cannot both contain \(p+W\ne0\). For another point on the same row, an endpoint \(s\in\Pi_t\) at \(q\) belongs to both point groups and would fix their intersection, since it acts by additions with different centers. But at \(q\) the value of \(s\) on the residue of \(p\) is \(Q_s(t')=1\) by the disjoint-pairs condition of Labels §4, so it moves \(p\). This also shows explicitly where the absence of a common endpoint is used.

By (2) and the singular-vector calculation that follows it, every class vector over \(t\) must belong to \(F\). For \(p\) outside \(W\) as above, its functional on \(X_v\) is zero or \(t\) exactly when \(p\perp X_v\cap F\). This is equivalent to \(p+W\in Y_v\), since \(Y_v\) is its own perpendicular. By Grid (5) this holds exactly when \(q\) is on the row of \(v\), as \(p+W\) is nonzero in \(Y_q\). When \(q=v\) the functional is zero. At the other two row points it is nonzero by uniqueness of \(q\). This supplies eight more points over \(t\), proving (4).

## 4. The final count

Let
\[
                12a=\sum_{\alpha\in B-T}m(\alpha).
\]
For exterior labels group the counts by the linear restrictions \(Q_\alpha|_T\). Let \(x_0\) be the sum for the zero restriction and \(x_1\) the sum for each of the three nonzero restrictions, equal by the full action on \(T\) in Labels §4. Each sum is over four labels because the restrictions differ by linear functionals \(\omega(b,-)|_T\) as \(b\) varies in \(B\), with kernel \(T\). We claim
\[
                  x_0=64i,\quad 0\le i\le2,\qquad
                  x_1=32k,\quad 0\le k\le4                              \tag{5}
\]
with integral \(i,k\).

Take a basis \(t,t'\) of \(T\). In Labels (2) at \(t\), use parameter \(t'\). As \(Q_s(t')=1\) at its endpoint, the resulting addition is
\[
                 g b=b+\omega(b,t)t'+
                         \big(\omega(b,t')+\omega(b,t)\big)t.
\]
It fixes \(T\) pointwise. On refinements \(Q_\alpha\) restricting to zero on \(T\) its substitution changes \(Q_\alpha(b)\) by \(\omega(b,t)\), since the difference vector is in \(T\) and pairs with \(b\) to give this value. Varying \(t\) gives all four labels in the zero-restriction row from any one of them, so their counts agree. This gives the first assertion of (5) by (2). On the row with restriction \(\chi(t)=0,\ \chi(t')=1\), use the same formula with \(t,t'\) interchanged. The added vector now has \(\chi\)-value \(\omega(b,t)+\omega(b,t')\), and pairs with \(b\) to give \(\omega(b,t')\). Thus the change of the refinement is again \(\omega(b,t)\), pairing up the four labels without fixed labels. This proves the second assertion of (5) by (2).

Apply (3) at the column and compare with its average over the three row residues. On \(T\) the row signs are all positive. On \(B-T\) they have average \(-1/3\) by nonsingularity modulo \(T=T^{\perp_\omega}\). For an exterior label \(\alpha\) the signs are \((-1)^{Q_\alpha(t)}\) at directions \(t\in T^\#\), giving average one or \(-1/3\) according to its restriction. We get
\[
 \begin{aligned}
   r&=45+12a-x_0-3x_1=45-4a+x_0-x_1,\\
   8a&=x_0+x_1,\qquad
   n=45+12a+3x_0+9x_1=45+288i+336k .
 \end{aligned}
\]
By (1), \(6+6i+4k\equiv0\pmod9\). At \(i=0,1,2\) respectively this gives \(k\equiv3,6,0\pmod9\). Thus \(n=1053=81\cdot13\) or \(n=621=27\cdot23\). Neither divides the order of the plus orthogonal group in dimension twelve. Its odd factors from hyperbolic-basis counting in Six §4 are \(63,3,15,63,255,1023\), divisible by neither 13 nor 23. Since \(n\) is an orbit size in this group action of \(\Gamma\), this is impossible.

## 5. Scope and source comparison

The only extra rank input, (1), uses the group order divisible by \(3^4\) and the small point-stabilizer images. The exclusions cannot be read as a classification of such configurations when the 3-rank is smaller. The matrix identity in §2 uses the full set of nonzero singular vectors, with the orbit introduced only as an indicator. The number twelve in (4) counts the four dual points and eight exterior points separately. The action on the twelve vectors outside \(T\) in §3 is used as an upper bound on a stabilizer in the whole parabolic. No transitivity of the actual image on that set is presumed, which is why the last comparison is an average.

The [pinned four-dimensional plus branch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Five.lean#L73-L89) invokes separate inputs in widths six and at least seven. Here the grid in all applicable widths gives a shared involution of full rank whose point span is its difference space. [Full](Full.md), [TensorProduct](TensorProduct.md), [Six](Six.md) and [Rotation](Rotation.md) give the corresponding local conclusions. Ambient identification needs its own proof. The relevant inputs are [Labels](Labels.md), SHA-256 **D6E70A293321090C3165C6FE5AC3D2755C2CF2175F87CC391663C0DC8A1818C0**, [Grid](Grid.md), **2ABEB6DA1499BB453D8AB705DFBBF4897F1EA88DB8AAE6B9BE5CB557F7798261**, and [Six](Six.md), **D46CBDB5A8B4160083410F40B65D4DCC8A5EAEDAB864D0B0B8F41EECFF80F97D**.
