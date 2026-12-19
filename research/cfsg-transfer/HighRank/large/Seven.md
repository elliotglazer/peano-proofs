# Seven commuting transvections in a binary orthogonal extension

**Lemma.** Let \(V\) be a nonsingular binary quadratic space of dimension \(2t\), with a totally singular subspace \(W\) of dimension \(t\). Suppose a subgroup \(\Theta\le O(V)\) preserves \(W\) and acts faithfully on it. Suppose further that \(W\) carries a nonsingular alternating form \(\beta\), \(t\ge6\), and that for every \(0\ne v\in W\) the induced group on \(W\) contains
\[
                 T_v u=u+\beta(v,u)v .
\]
Then the unique lift of \(T_v\) in \(\Theta\) acts trivially on \(v^\perp/\langle v\rangle\) and has moved dimension two on \(V\). Here \(v^\perp\) refers to the polar form of \(V\), distinct from the form \(\beta\) on \(W\).

The proof only tests a relation on seven transvections. The dimension-six boundary works even though a totally \(\beta\)-isotropic three-space has no additional perpendicular directions outside itself.

## 1. Bivectors for the extension

Choose a complementary totally singular space and identify it with \(W^*\) by the polar pairing. To make such a choice, start with any dual vectors to a basis of \(W\). Add suitable basis vectors of \(W\) successively to remove all pairings between distinct dual vectors, then add the matching basis vector wherever the norm is one. Thus
\[
                  V=W\oplus W^*,\qquad q(a,\ell)=\ell(a).
\]
For \(g\) in the induced group on \(W\) its unique lift has the form
\[
  (a,\ell)\longmapsto
       (ga+F(g)g^{-T}\ell,\ g^{-T}\ell),
           \qquad F(g)\in\Lambda^2 W .
\]
Indeed the lower block is forced by the polar pairing. Preservation of \(q\) then requires \(\ell(F(g)\ell)=0\) identically. In a basis this is exactly symmetry with diagonal zero. We write \(a\wedge b\) for the map \(\ell\mapsto\ell(a)b+\ell(b)a\). These maps for pairs of distinct basis vectors give a basis of the indicated matrix space.

Composition gives
\[
                 F(gh)=F(g)+g\cdot F(h),
\]
where \(g\cdot A=gAg^T\), equivalently the exterior-square action. Put \(\ell_v=\beta(v,-)\), \(\Omega\ell_v=v\) and \(F_v=F(T_v)\). The map \(\Omega:W^*\to W\) is alternating and is invariant under every \(T_v\). Expansion on elementary bivectors gives
\[
                   (1+T_u)\cdot A=u\wedge A\ell_u.                    \tag{1}
\]

## 2. The only possible obstruction

The square relation at \(v\) gives \(F_v\ell_v\in\langle v\rangle\). For independent \(u,v\) with \(\beta(u,v)=0\), commutation gives
\[
             u\wedge F_v\ell_u=v\wedge F_u\ell_v.
\]
The intersection of \(u\wedge W\) and \(v\wedge W\) is the line of \(u\wedge v\), by extending \(u,v\) to a basis. Thus \(F_v\ell_u\) belongs to \(\langle u,v\rangle\). It follows that the map \(u\mapsto F_v\ell_u\) induces a scalar on \(\ker\ell_v/\langle v\rangle\), since it carries every vector into its line and two independent vectors can be compared with their sum. Write this scalar as \(\epsilon_v\in\mathbf F_2\). For every functional vanishing on \(v\) the map \(F_v+\epsilon_v\Omega\) has image in \(\langle v\rangle\). In a basis beginning with \(v\) this means
\[
                  F_v=\epsilon_v\Omega+v\wedge a_v.                      \tag{2}
\]
The scalars are all equal. For a product \(g\) of the transvections, the cocycle identity gives
\[
        F_{gv}=g\cdot F_v+(1+T_{gv})\cdot F(g),
\]
whose second term belongs to \(gv\wedge W\) by (1). Such products are transitive on the nonzero vectors. If \(\beta(u,v)=1\) the transvection at \(u+v\) takes \(u\) to \(v\). For distinct perpendicular vectors use an intermediate vector pairing to one with each, available by nonsingularity.

## 3. The relation of length seven

Suppose the common scalar in (2) is one. Choose a totally \(\beta\)-isotropic three-space \(E\) by splitting off three hyperbolic pairs and taking one vector from each. For \(u,v\in E^\#\), the commutation identity and (2) imply
\[
                       \beta(u,a_v)=\beta(v,a_u).                        \tag{3}
\]
Indeed for distinct vectors the two sides are the coefficients of the same nonzero \(u\wedge v\). Equality for identical vectors is automatic. These pairings do not depend on the choice of \(a_v\) modulo \(v\).

The seven \(T_v\), \(v\in E^\#\), commute and have product one. Their differences have pairwise zero products, and on any vector \(b\) their sum of differences equals \(\sum_{v\in E^\#}\beta(v,b)v=0\). A nonzero linear functional on \(E\) takes value one on a coset of a plane, whose four vectors sum to zero.

Apply the cocycle identity to the product in any order. A preceding product fixes \(\Omega\) and changes \(v\wedge a_v\) by a member of \(\Lambda^2 E\), since it fixes \(E\) pointwise and acts trivially modulo \(E\). The number of factors is odd, so
\[
                  0\equiv\Omega+\sum_{v\in E^\#}v\wedge a_v
                                       \pmod{\Lambda^2 E}.
\]
Evaluate at \(\ell_r\) for \(0\ne r\in E\). This functional annihilates \(E\), giving by (3)
\[
          0=r+\sum_{v\in E^\#}\beta(r,a_v)v
           =r+\sum_{v\in E^\#}\beta(v,a_r)v=r ,
\]
a contradiction. Thus \(F_v=v\wedge a_v\).

If \((a,\ell)\in v^\perp\), then \(\ell(v)=0\). The lower component of the lift is unchanged and its upper difference is a multiple of \(v\), as required. The image of the difference on all of \(V\) has dimension at most two, since \(v^\perp\) is a hyperplane. It has dimension at least two by the nonzero rank-one actions on \(W\) and \(V/W\). This proves the lemma.

## Range and checks

The use of three dimensions of \(E\) is essential to this proof. On a binary plane, a nonzero functional is one on two vectors with nonzero sum, and the asserted seven-term relation has no analogous three-term proof. The argument needs a genuine subgroup mapping injectively onto the indicated group on \(W\). Individual unrelated lifts would not give the cocycle law. The only coefficient field used is the two-element field. The proof involves subspaces and matrices within the input quadratic space and a product of seven group elements.
