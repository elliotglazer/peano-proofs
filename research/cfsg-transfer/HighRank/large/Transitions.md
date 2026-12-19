# Root lifts and comparison of opposite charts

Assume [RootPairs](RootPairs.md) at width ten. Fix opposite roots \(x,d\). Write
\[
      S=C_G(x,d),\qquad n=xdx=dxd,\qquad Q=Q_x,\quad V=V_x .
\]
Then \(S\) acts on \(V\) as \(\Gamma=\Gamma_x\). For \(p\in\mathcal O=\mathcal O_x\) denote by \(y_p\) the lift given by RootPairs for this choice of \(d\). Set \(z_p=y_p^n\). Both are equivariant families for \(S\), since \(n\) centralizes \(S\). In particular
\[
       [y_p,z_p]=1,\qquad x^{z_p}=x y_p,\qquad d^{y_p}=d z_p.            \tag{1}
\]
They give all the indicated lifts in \(Q\) and its opposite \(Q_d\), with \(n\) interchanging the two. Indeed on the intermediate plane of RootPairs (1), \(x\) fixes its first generator and adds it to the second while \(d\) acts in reverse.

**Theorem.** If \(p,q\in\mathcal O\) are perpendicular then
\[
   s_{pq}=[y_p,z_q]\in S,\qquad
   \pi_x(s_{pq})\in D_q\quad\text{with parameter}\quad
                 (p,-)|_{X_q/\langle q\rangle}.                         \tag{2}
\]
If they pair to one then \(y_p,z_q\) are opposite roots. These rules determine the entire central lift on \(Q\) by the comparison of §3. Moreover \(G=\langle Q,Q_d\rangle\).

## 1. Mixed commutators

When \(p\perp q\), \(y_p,y_q\) commute and likewise \(z_p,z_q\). Thus (1) shows that \(x,d\) centralize \([y_p,z_q]\). Indeed \(x\) fixes the first entry and adds the commuting factor \(y_q\) to the second, and the argument for \(d\) is symmetric. Also \(z_q\in Q_{y_q}\), which \(y_p\) normalizes. Hence \(s_{pq}\in S\cap Q_{y_q}\), giving membership of the projection in \(D_q\).

The homomorphism
\[
           C_Q(y_q)\longrightarrow\Gamma,\qquad h\longmapsto
                                                 \pi_x(h^{z_q})
\]
is defined since \(h\) centralizes \(x y_q\). Its image belongs to \(D_q\), as \([h,z_q]\in Q_{y_q}\cap M_x\). Its kernel is \(Q\cap Q_{xy_q}=Q\cap Q_{y_q}\), by the interchange of \(y_q,xy_q\) in \(Q\), which normalizes their intersection with \(Q\) because that intersection contains the center of \(Q\). It therefore induces an isomorphism
\[
                     q^\perp/X_q\longrightarrow D_q.                  \tag{3}
\]
This map is equivariant for \(S_q\) since \(S_q\) fixes \(y_q,z_q\).

Pairing on the left with \(X_q/\langle q\rangle\) is also such an isomorphism in the addition coordinates of \(D_q\). The two maps agree. In fact every invertible linear map commuting with the linear groups of [Ten](Ten.md) fixes the rank-one matrices. For \(e_{11}\) the stabilizer has just its own line as fixed space. In the split case use the independent groups on the two column factors fixing the first unit vector, with no other nonzero fixed vector in either natural module. In the Hermitian case the matrices
\(\left(\begin{smallmatrix}1&c\\0&I\end{smallmatrix}\right)\)
for all rows \(c\) already suffice under congruence. Invariance of the top row off the diagonal forces the lower two-by-two block to vanish, and invariance of the first diagonal entry then forces the off-diagonal column to vanish by the field trace pairing. Transitivity and spanning by rank-one matrices give the claim. Evaluating (3) at \(y_p\) proves (2).

If \((p,q)=1\), use the chain
\[
                         y_p,\ x,\ y_q,\ z_q .
\]
It satisfies RootPairs (1) since \([y_p,y_q]=x\) and \([z_q,x]=y_q\). In particular \(|y_p z_q|=3\).

## 2. Generation

For the same dual pair, the element \(y_p z_q y_p\) sends \(x\) to \(y_q\). Indeed \(z_q\) sends \(x\) to \(x y_q\), and \(y_p\) then toggles \(y_q\) by \(x\). Conjugating also by members of \(Q\) supplies both lifts above every \(q\). The group \(\langle Q,Q_d\rangle\) therefore has in its orbit of \(x\) every neighbor of \(x\). At any vertex in that orbit conjugate the same statement, so the orbit contains the entire component. The graph is connected by [TenFusion](TenFusion.md). The subgroup contains \(x\) and hence every root, so it is \(G\) by simplicity.

## 3. A criterion for comparing the central bits

Suppose a second table has an extraspecial \(Q'\) with center \(\langle x'\rangle\) and identified quotient \(V\) with the same commutator pairing. Suppose there are equivariant sections \(p\mapsto y'_p\) above all \(p\in\mathcal O\), a normalizing subgroup \(S'\) meeting \(Q'\) trivially, and elements \(z'_p\). We need

* the equality \((x')^{z'_p}=x'y'_p\),
* for \(p\perp q\), the membership \([y'_p,z'_q]\in S'\) with action on \(V\) as in (2), and
* commutation of \(y'_p,z'_q\) whenever \(p\in X_q\).

In the last condition membership and the action alone would allow a central kernel in \(S'\). We require actual commutation in the second table in this case.

Then there is a unique isomorphism
\[
             Q\longrightarrow Q',\qquad x\longmapsto x',\qquad
                                   y_p\longmapsto y'_p\quad(p\in\mathcal O).
                                                                         \tag{4}
\]
It is equivariant for every pair of actions on the sections inducing the same permutations of \(\mathcal O\).

First suppose \(p_1,\ldots,p_j\) are all perpendicular to a fixed \(t\in\mathcal O\), with \(\sum p_i=0\). The central bit in \(\prod_i y_{p_i}=x^\epsilon\) is determined by
\[
          \epsilon t=\sum_{i=1}^j
               \left(\prod_{h<i}\pi_x(s_{p_h t})\right)p_i.             \tag{5}
\]
Indeed conjugate by \(z_t\). The left product becomes \(\prod_i(y_{p_i}s_{p_i t})\) and the central value becomes \(x^\epsilon y_t^\epsilon\). Move all the \(S\)-terms to the right, acting by left matrix multiplication on successive vectors. Their product is trivial since \(S\cap Q=1\), giving (5) in \(V\). The same proof applies in the second table, with the identical right side. Since \(t\ne0\) the bits agree.

We also have the actual lift rule
\[
                 y_p y_q=y_{p+q}\qquad(p,q,p+q\in\mathcal O).           \tag{6}
\]
Indeed the three-spaces of \(p,q\) meet in dimension two. Otherwise, in the exterior cube, the kernel of multiplication by \(p+q\) on the natural space is just their intersection. A nonzero common product \(b p=b q\) would determine a four-space containing both, impossible if they meet in at most a line. The kernel would therefore have dimension below three, contrary to decomposability. The three-space of \(p+q\) contains the common plane, so \(p,q\in X_{p+q}\) in the chart of [TenLayer §2](TenLayer.md). This last inclusion is seen by taking that three-space as the first coordinate block. Every product with at least two letters there belongs to its tangent space \(X_{p+q}\), after extending scalars if necessary. More explicitly the binary \(X_{p+q}\) spans precisely that ten-space on extension, and membership of a binary vector descends by rank. Both \(y_p,y_q\) commute with \(z_{p+q}\) by (2). Of the two lifts of their sum just \(y_{p+q}\) commutes with it by (1). This gives (6) in both tables.

Choose \(t,u\in\mathcal O\) pairing to one. The common perpendicular \(\langle t,u\rangle^\perp\) has a basis consisting of class vectors from
\[
                  X_t\cap u^\perp,\qquad X_u\cap t^\perp .
\]
Indeed these summands are complementary and the rank-one vectors in the matrix coordinates of each span it. Appending \(t,u\) gives a basis of \(V\). Equation (5) compares multiplication of the basis lifts within either hyperplane \(t^\perp,u^\perp\). In particular it compares their squares, and commutators of any two are given by the original pairing. In an extraspecial group a basis of the central quotient and the center generator give unique normal forms with all exponents zero or one in a fixed order. The squares and commutators therefore give an isomorphism of the two groups on these generators. Applying (5) to a class vector and its basis expansion shows that it takes the required lift to the required lift for every class vector in the two hyperplanes. All factors in such an expansion belong to the same hyperplane as the vector.

It remains to include a class vector \(p\) pairing to one with both \(t,u\). At \(p\), the group \(D_p\) takes \(t\) to \(u\) by a nonzero parameter \(b\) by TenOrbit. The functional \((t+u,-)\) on \(X_p/\langle p\rangle\) is \(b\) by [Tensor (2)](Tensor.md). Choose a rank-one residue on which it is one, using spanning, and take its class lift \(r\in X_p\) perpendicular to \(t\) by adding \(p\) if necessary. Then \(p+r\) is a class vector by the addition action on \(X_p\), and is perpendicular to \(u\). Thus (6) compares the lift of \(p\) as well. This proves (4) and its equivariance, since the specified elements generate.

## 4. Checks and intended use

For any class vector \(q\), the vectors of \(\mathcal O\cap q^\perp\) span \(q^\perp\) by the basis proof in §3. Thus \(C_Q(y_q)\) is generated by \(x\) and the \(y_p\) with \(p\perp q\). Consequently the action of \(z_q\) by conjugation on this subgroup is entirely determined in \(Q\rtimes S\) by (1)–(2). The subgroup of \(S\) fixing \(q\) centralizes \(z_q\). These are sufficient transition formulas for the Weyl comparison in the next step. No assumption on a universal embedding of the unitary incidence geometry has been used. Equation (5) determines the lift over each of two hyperplanes before (6) compares the rest.

Principal inputs and SHA-256 values are [RootPairs](RootPairs.md), **6DA127E81A68758E3DC657C73F47D3BFA85B1B3B2B5A4547EB39478552CE1F1C**, and [TenFusion](TenFusion.md), **CF788418F197810BFAFCBE908978B4962962171BDA519E6D3FE8B44E8B37CF63**.
