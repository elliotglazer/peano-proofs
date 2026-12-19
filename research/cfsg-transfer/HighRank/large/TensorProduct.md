# Recognition of the tensor action at full difference rank

Assume [Full](Full.md), in particular \(W=(t-1)V\) is maximal singular of dimension \(w\), with a second quadratic form \(Q\) and polar pairing \(\beta\), and the points \(I=\{v:t\in D_v\}\) span \(W\). The hypotheses from [Shears](Shears.md) remain in force. This note requires \(w\ge8\).

**Theorem.** There are exactly three \(\Gamma\)-translates of \(W\). They are the three subspaces \(a\otimes W\), \(a\in\mathbf F_2^2-\{0\}\), in a tensor decomposition
\[
                           V=\mathbf F_2^2\otimes W .
\]
For a basis of the first factor, write a vector as a pair \((p,q)\) of vectors of \(W\). Its norm is \(\beta(p,q)\). The class vectors are precisely the tensors \(a\otimes p\) with \(a\ne0,\ p\ne0,\ Q(p)=0\). In these coordinates
\[
        \Gamma=\mathrm{GL}_2(2)\times\Omega(W,Q)
          \quad\text{or}\quad
        \Gamma=\mathrm{GL}_2(2)\times O(W,Q).                            \tag{1}
\]
This identifies both the group and its action. The proof is based on the position of the singular subspaces \(X_v\) and a rank bound for their intersections.

## 1. A distinguished plane and an intersection bound

At any class vector \(v\), let \(B_v\) be the intrinsic hyperplane of \(D_v\) from [Full §4](Full.md), transported by the transitive action on class vectors. The corresponding nonzero functional \(\ell\) on \(D_v\) is a nonzero vector of \(E_v=X_v/\langle v\rangle\). Denote the full inverse image of its line by \(L_v\), a plane in \(X_v\) containing \(v\). Equivalently \(L_v\) is the fixed space of \(B_v\) on \(X_v\). The family of these planes is equivariant. For \(v\in I\),
\[
                     L_v\cap W=\langle v\rangle ,
\]
since \(t\) has \(\ell(t)=1\) and its fixed space in \(V\) is \(W\).

Take class vectors \(v,p\) with \(p\in X_v-\langle v\rangle\). Then \(v\in X_p\) by mutuality. Put \(S=X_v\cap X_p\) and \(i=\dim S\). We prove
\[
                 p\notin L_v\quad\Longrightarrow\quad
                          i\ge (w+2)/2 .                                  \tag{2}
\]
Let \(A\le E_v^*=D_v\) consist of the functionals obtained by pairing with vectors of \(X_p\). These descend since \(v\in X_p\). The kernel in \(X_p\) is \(S\), since \(X_v=X_v^\perp\), so \(\dim A=w-i\). Equivalently \(A\) is the annihilator of \(S/\langle v\rangle\). Let \(C=(D_v)_p\) be the hyperplane of indices annihilating \(p\). Then
\[
                            \tau_v(A,A,C)=0 .                             \tag{3}
\]
In fact every element of \(C\) preserves \(X_p\), and all its differences there lie in \(X_v\) since \(X_p\le v^\perp\). Thus they are in \(S\), and pairing with \(X_p\) gives zero. This is precisely (3) by [Tensor §1](Tensor.md).

Under \(p\notin L_v\), the two hyperplanes \(C,B_v\) are distinct. We have \(\tau_v=\ell\wedge\omega\) with \(\omega|_{B_v}\) nonsingular alternating by Full §4. If \(A\le B_v\), take an element of \(C-B_v\) in (3). Then \(A\) is totally isotropic for \(\omega|_{B_v}\), so \(\dim A\le(w-2)/2\). Otherwise take an element of \(A-B_v\) and vary the other two arguments in \(A\cap B_v,C\cap B_v\). This yields
\[
                A\cap B_v\ \le\ (C\cap B_v)^{\perp_\omega}\ \text{ in }B_v .
\]
The latter has dimension one. Thus \(\dim A\le2\le(w-2)/2\), giving (2) in both cases.

## 2. Exterior points and uniqueness

For \(p\in\mathcal O-W\) put \(q=(t-1)p\in W^\#\). For every \(v\in I\),
\[
                       v\in X_p\quad\Longleftrightarrow\quad q=v .        \tag{4}
\]
Indeed the left side is equivalent to \(p\in X_v\), and [Full (3)](Full.md) gives the equivalence since \(p\) has norm zero in \(V\). Thus \(X_p\cap W\) has at most one nonzero \(Q\)-singular vector by [Full (1)](Full.md). Its dimension is at most three. A subspace containing no nonzero singular vector has dimension at most two, by testing three independent vectors and their sums. If it has a unique such vector \(z\), that vector is in the polar radical, since otherwise translating by \(z\) would make a second vector singular. The quotient by \(z\) then has no nonzero singular vector.

Whenever \(q=v\in I\), the intersection \(X_p\cap X_v\) therefore has dimension at most four since \(X_v\cap W\) is a hyperplane in \(X_v\). This is strictly smaller than \((w+2)/2\). Applying (2) at both points gives
\[
                      p\in L_v,\qquad v\in L_p,\qquad L_p=L_v .           \tag{5}
\]
In particular at any \(v\in I\) there are at most two class vectors of \(X_v\) outside \(W\).

Every point \(v\in I\) belongs to just one translate of \(W\). Suppose another translate \(W'=(t'-1)V\) contains \(v\). By Full (1), \(v\in I_{t'}\), so \(t'\in D_v\). If \(t'\ne t\), the two hyperplanes \(X_v\cap W\) and \(X_v\cap W'\) of \(X_v\) are distinct, since they are the kernels on \(X_v\) of distinct nonidentity additions with center \(v\). In the quotient by \(v\), the latter hyperplane carries a nonsingular quadratic form of dimension \(w-2\) induced by the second form on \(W'\). It has at least two distinct singular vectors outside the intersection with the first hyperplane. To see this, in any nonsingular binary space of dimension at least six the singular vectors span, so choose one outside the specified hyperplane. In its perpendicular intersected with the hyperplane take a nonzero singular vector. This intersection has dimension at least four and the original vector is exterior to it. Adding the two gives the second singular vector outside. The spanning assertion follows by taking a hyperbolic pair and correcting the norm of each vector of its complement by their sum.

Each exterior singular vector just found gives **two** points of \(X_v\cap W'\) outside \(W\), since \(v\) is singular perpendicular to that hyperplane for the second form of \(W'\). This contradicts the bound of two from (5). Thus \(t'=t\) and \(W'=W\). In particular every translate of \(W\) has its unique defining conjugate of \(t\), and every point of \(\mathcal O\) lies in exactly one such translate by transitivity.

## 3. Existence of an exterior point over a singular vector

By irreducibility choose a different translate \(W'\). Let \(Q'\) be its second form. At least \(2^{w-4}-1\) nonzero \(p\in W'\) satisfy
\[
                    Q'(p)=Q((t-1)p)=0 .                                 \tag{6}
\]
Indeed, the binary polynomial function \((1+Q')(1+Q\circ(t-1))\) has degree at most four and takes value one at zero. Any nonzero binary polynomial function of degree at most \(d\) on an \(a\)-space, \(0\le d\le a\), has at least \(2^{a-d}\) ones. Reduce squares of variables to first powers. For a nonconstant function choose a variable on which it depends. Its two restrictions have a nonzero sum of degree at most \(d-1\) on the remaining space, and every one of the sum gives at least one in the original. This proves the bound by induction, with the nonzero constant case immediate. Subtract one for the origin.

Every such \(p\) is a class vector exterior to \(W\), so \(v=(t-1)p\ne0\) and (5) applies. The three members \(v,p,p+v\) of \(L_v^\#\) are all class vectors. In fact \(t\) interchanges the last two. Equation (5) holds also at \(p+v\). By transitivity the planes \(L_z\) at all class vectors therefore partition \(\mathcal O\) into triples. Each triple meets three distinct translates because at any of its points the distinguished plane meets the unique translate through that point just in its line.

## 4. Exactly three translates

At \(W'\), partition its points \(I'\) according to the unordered pair of other translates met by their triples. If one of these translates is \(W\), the other must be \(t'W\), since \(t'\in D_p-B_p\) fixes \(p\) and interchanges the other two points of the triple at \(p\in I'\). Hence each \(W\ne W'\) occurs in exactly one part of this partition, and that part contains at least \(2^{w-4}-1\) points by (6). The partition is preserved by the stabilizer of \(W'\) in \(\Gamma\). This stabilizer induces at least \(\Omega(W',Q')\) by [Full (1)](Full.md).

The even orthogonal group acts primitively on \(I'\). For a fixed singular \(p\), the stabilizer is transitive on singular duals by the additions in [Shared §1](Shared.md). It is also transitive on the other nonzero singular vectors perpendicular to \(p\). Indeed the even subgroup on the complement of a hyperbolic pair through \(p\) is transitive on the nonzero singular vectors of that complement by Shared §2, and the additions toggle the coefficient of \(p\). Thus a part containing two distinct vectors contains all neighbors in one of the two relations at either point. Each relation connects all points. For two distinct perpendicular singular points take a common dual and correct its norm by one of them. For two singular duals take a common nonzero singular perpendicular in the complement of their span. By transitivity the same neighborhood condition holds at every point of every part, proving the assertion.

The partition therefore has a single part. Every translate other than \(W'\) belongs to its pair, giving precisely three translates \(W,W',W''\). Each triple meets each of them once.

## 5. The action

For every \(v\in I\) the point \(p\in W'\) of its triple satisfies \((t-1)p=v\), as \(t\) interchanges \(p,p+v\). The singular vectors span \(W\), so \(t-1\) induces an isomorphism \(W'\to W\). In particular \(W'\cap W=0\). Use this identification to write \(V=W\oplus W'\) as two copies of \(W\). Both summands are singular for the original norm, so this norm is \(\beta(p,q)\) by definition of \(\beta\). In these coordinates \(I'\) is the copy of \(I\) in the second summand, and \(W''\) is the diagonal, by taking spans in the triples. The class vectors are as stated.

The elements \(t,t'\) fix their respective summands pointwise and interchange the other two members of each triple they meet. Since the singular vectors span, they act as the two elementary additions on the first tensor factor, generating its full linear group. After multiplying any element of \(\Gamma\) by a member of this group we may assume it preserves the three translates individually. Its two actions on the summands must agree because it preserves the diagonal, and that common action preserves \(Q\) since it permutes \(I\). Conversely every element of \(C_\Gamma(t)\) acting on \(W\) can be adjusted by \(t\) to preserve the other two translates without changing its action on \(W\). By Full (1) this gives the entire diagonal \(\Omega(W,Q)\), so (1) follows by index two.

In particular \(c=0\) in Full (2). Indeed \(D_v\) contains \(t\), and its image on \(W\) is the elementary group of additions at \(v\) in the orthogonal action. Removing the first-factor component of any member by \(t\) gives a diagonal member of \(D_v\). These diagonal members have difference rank four for each nonzero parameter, hence form \(B_v\). For a diagonal involution with common component \(g\), the original norm of each difference is zero since \(\beta((g-1)p,(g-1)q)=\beta(p,(g-1)^2 q)=0\).

## 6. Checks and limits

The second quadratic forms belong to the individual translates. The polynomial in (6) uses the pullback of one form and does not identify the two forms beforehand. The count is needed for every pair of translates. Merely producing a single triple at one pair would leave open other pairs and other translates. Nor was disjointness as vector spaces used in the count. Uniqueness through a class vector suffices. The disjointness of the vector spaces follows in §5.

The bound (2) and the count in (6) remain valid at width six. But in §2 the intersection can have dimension four there, equal to the lower bound, and the proof as given requires \(w\ge8\). The argument starting in §3 works in dimension six too if (5) and uniqueness of the translate through each point are separately justified. The other two inputs in that argument, transitivity on the four-dimensional residue and existence of a singular point there, hold in both signs by Shared §2.

The input [Full](Full.md) has SHA-256 **B1A809D8E1B340C2DB03A0DB4E9D5E5313A4E14A75BF0FF29D6CE10AB648208E**. The [pinned source dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Early.lean#L120-L142) separates this full-rank case from smaller difference ranks. The conclusion here concerns the faithful local action only. It gives neither a choice of parity coset for \(\Gamma\) nor an ambient recognition without an additional argument.
