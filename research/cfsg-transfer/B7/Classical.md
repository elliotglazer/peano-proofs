# The characteristic-two matrix outputs of B7

**Claim.** Assume a nonabelian simple table $G$ with $e(G)=3$. For each of the projective matrix outcomes specified in [IModel](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/PGLModelDefs.lean) and [IIClassical](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/RankThreeEvenDefs.lean), an isomorphism onto that outcome gives the tag-2 certificate of [§3 of the arithmetic manuscript](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). The argument uses its §§11, 23–24 construction of the finite fixed matrix group. In particular the equations are formed over the integers before reduction. The identification below is finite and does not invoke a general identification theorem for groups of Lie type.

## 1. Indices and the last central quotient

Use $q=2^f$, $f\ge1$, and the tuple (row, rank, characteristic, exponent). The plus and minus quadratic forms are the [source coordinate forms](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/MatrixModelCore.lean). The subscript $m$ on $\mathrm{Sp}$ and the subscript $r$ on $\Omega$ in the table label half the vector dimension.

| Source group | Permitted parameters in B7 | Catalogue tuple |
|---|---|---|
| projective $\mathrm{SL}_d(q)$ | $d=4$, or $(d,q)=(6,2),(7,2)$ | $(0,d-1,2,f)$ |
| projective $\mathrm{SU}_d(q)$ | $d=5$, or $(d,q)=(6,2)$ | $(1,d-1,2,f)$ |
| projective $\mathrm{Sp}_{2m}(q)$ | $m=3$, or $(m,q)=(4,2)$ | $(2,m,2,f)$ |
| projective $O^+_{2r}(q)'$ | $(r,q)=(4,2)$ | $(4,r,2,f)$ |
| projective $O^-_{2r}(q)'$ | $r=4$ | $(5,r,2,f)$ |

The table folds the repetitions in IIClassical into the varying rows. Projective $\mathrm{SL}_4(2)$ is excluded from the catalogue at its nominal index. Its order is $(16-1)(16-2)(16-4)(16-8)=20160=2^6 3^2 5\cdot7$, by counting bases. No odd cube divides this order, so the $e(G)=3$ assumption rules it out. The symplectic entries in characteristic two use the **$B$ row**. The $C$ row in §23 requires odd characteristic.

Write $H$ for the catalogue fixed matrix group. It suffices to produce a surjection $H'\longrightarrow G$ with central kernel. Indeed the center of $H'$ then maps into $Z(G)=1$, so the kernel equals $Z(H')$. If instead we produce a surjection $H\longrightarrow G$ with central kernel, restriction to $H'$ suffices by perfection of $G$. In either case, enumerate the quotient representatives to get the map from $H'/Z(H')$ and invert its list to obtain the requested map *from* $G$. The rank and field bounds now follow from §24 applied to that output order.

## 2. Linear and unitary rows

All integral charts of the $A$ row have determinant one, so the determinant equation holds on the carrier. Conversely, over each relevant finite field the adjacent elementary transvections and their opposites generate $\mathrm{SL}_d$. Successive commutators give all off-diagonal elementary matrices. Two-row elimination uses row additions, the signed interchange
$$
 w(t)=x_{ij}(t)x_{ji}(-t^{-1})x_{ij}(t),
 \qquad x_{ij}(t)=1+tE_{ij},
$$
and the paired scaling $w(t)w(-1)$. These reduce a determinant-one matrix to the identity. Thus over the finite field in question all of $\mathrm{SL}_d$ lies on the carrier.

For the untwisted row take the $q$-fixed matrices, then the ordinary projective map. For the twisted row use $\mathbf F_{q^2}$ with conjugation $a\mapsto\bar a=a^q$. The graph factor of §23 yields precisely $\bar g^{\,t}Jg=J$ since $J$ is the antidiagonal identity in characteristic two. This form is equivalent to the identity. In an antidiagonal pair $e,h$ choose $u+\bar u=1$. Take $e+uh,e+\bar u h$. Both vectors have norm one and their inner product is zero. The middle vector, if present, is already normalized. One can find $u$ by taking a nonfixed element and dividing by its nonzero trace. After this basis change projectivization gives the stated $\mathrm{PSU}$ group. Both kernels consist of scalars, so §1 applies.

## 3. Common integral calculation for the spinor rows

Let $m$ be the row rank. On the free module with basis indexed by subsets of $\{1,\ldots,m\}$ put $L_i$ equal to signed exterior insertion at $i$ and $D_i=L_i^t$. Let $\Pi$ be multiplication by $(-1)^{|S|}$ on the basis vector $S$. The sign for insertion or deletion is $(-1)^{|\{j\in S:j<i\}|}$. Thus
$$
 L_i^2=D_i^2=0,\quad L_iD_j+D_jL_i=\delta_{ij},\qquad
 L_iL_j+L_jL_i=D_iD_j+D_jD_i=0.
$$
The operator $\Pi$ anticommutes with each $L_i,D_i$ and $\Pi^2=1$. Introduce
$$
 C(v)=\sum_i(x_i L_i+y_i D_i)+z\Pi,\qquad
 Q(v)=\sum_i x_i y_i+z^2,
$$
where the $z$ term occurs only in type $B$. Write $e_i,f_i,h$ for the coordinate vectors and $\beta$ for the polar form of $Q$. Direct multiplication gives $C(v)^2=Q(v)1$ and $C(v)C(w)+C(w)C(v)=\beta(v,w)1$.

Each integral chart normalizes the span of these operators under conjugation. Here are the calculations, with $g$ acting by $gC(v)g^{-1}$.

* For $a,b$ isotropic with $\beta(a,b)=0$, put $A=C(a), B=C(b)$. Conjugation by $1+tAB$ sends $C(v)$ to
  $$
  C(v)+t(\beta(b,v)A-\beta(a,v)B).
  $$
  Indeed $(AB)^2=0$ and $AB C(v) AB=0$. The operators $L_iD_{i+1}$ with their transposes give the adjacent charts. The extra $D$-type chart uses $L_{m-1}L_m$ and its transpose. The signs cancel at these adjacent positions.
* For the terminal $B$ chart use $A=L_m$ and $g=1+tA\Pi$. The result is
  $$
     C(v)+t(2z A-\beta(e_m,v)\Pi)-t^2\beta(e_m,v)A.
  $$
  The transpose is obtained by taking $A=D_m$ and replacing $t$ by $-t$. The coefficient of the allowed last insertion is one, as required by §23.
* For the diagonal torus the ratio of the weights after an insertion and before it depends only on the inserted position. Hence $L_i$ scales by that ratio and $D_i$ by its inverse. The grade operator stays fixed.

These identities pass to the **integral** equations used by the catalogue. In detail, the coefficients of a linear combination of the $L_i,D_i,\Pi$ can be read integrally from the entries linking the empty subset with the singletons and from its empty diagonal entry for $\Pi$. Matching all remaining entries is a finite list of linear equations. Apply the equations to $gC(v)g^{-1}$ and $g^{-1}C(v)g$ for basis vectors $v$. These are polynomial in the matrix and its reciprocal determinant, and impose a subgroup condition over any coefficient ring by composition. Equivalently their ideal is a Hopf ideal, by substituting a product and reversing the two conjugations for inversion. The charts annihilate this ideal, so the largest Hopf ideal of §11 includes it. This justifies the upper inclusion even if chart generation over the residue field by itself would miss points.

Over characteristic two the $B$ grade operator is the identity. The conjugation representation preserves $Q$ by squaring, and fixes $h$ in type $B$. Its kernel consists of scalars. Indeed the common kernel of all $D_i$ is the line spanned by the empty subset, as is seen by looking at each subset coefficient. Commutation with all $L_i$ then determines the action on every basis vector. In type $B$, a transformation that is trivial modulo $h$ preserves each $Q(v)$ and has the form $v\mapsto v+\lambda(v)h$, so $\lambda(v)^2=0$. Therefore the action on the symplectic quotient also has only scalar kernel.

## 4. Surjectivity onto the symplectic group

Over $\mathbf F_q$ the adjacent charts act on the quotient by elementary operations on the $e_i$ and the contragredient operations on the $f_i$. They generate a copy of $\mathrm{SL}_m(q)$ there. The terminal charts induce the symplectic transvections
$$
 T_a(s)v=v+s\beta(a,v)a,\qquad a=e_m,f_m,\quad s=t^2.
$$
The squaring map is onto. Conjugating by the linear subgroup gives transvections in every nonzero direction of the $e$-space and every nonzero direction of the $f$-space. For directions $a,b$ with nonzero pairing, conjugation gives the direction $a+b$ by using $s=\beta(a,b)^{-1}$. If $a$ and $b$ are nonzero vectors in the two respective spaces with zero pairing, choose $a'$ in the first space having nonzero pairing with $b$. First obtain $a'+b$, then add $a+a'$ by the same rule. Thus all transvections occur.

For completeness they generate the full symplectic group. Nonzero vectors $u,v$ with $\beta(u,v)\ne0$ are related by the transvection in direction $u+v$ of parameter $\beta(u,v)^{-1}$. For distinct nonzero vectors with zero pairing, use an intermediate vector pairing nontrivially with both. Such a vector exists by solving the two linear conditions for independent vectors, and by solving one condition for proportional vectors. After matching the first hyperbolic basis vector $e$, match two choices $u,v$ of its partner. Their difference is perpendicular to $e$, and if their pairing vanishes use the intermediate partner $u+e$. The required transvections all fix $e$. Continue in the perpendicular complement of the matched pair. Scalars preserving the alternating form have square one, hence are trivial here. This proves the desired projective symplectic surjection from $H$.

## 5. The two even-dimensional orthogonal groups

For type $D$ there is no $z$ coordinate. In the untwisted case conjugation gives a map $H\to O^+_{2m}(q)$. In the twisted case the graph matrix over characteristic two toggles the last bit. It exchanges $L_m,D_m$ and fixes the other generators under conjugation. Thus the graph-twisted Frobenius on the vector coordinates is $q$-power followed by interchange of $x_m,y_m$. Its fixed space $V$ has the first $m-1$ pairs over $\mathbf F_q$ and the last pair $(a,a^q)$ for $a\in\mathbf F_{q^2}$. This is the minus form. For a supplied irreducible $T^2+bT+c$, choose its root $\alpha$ in $\mathbf F_{q^2}$. Then
$$
 (s+t\alpha)(s+t\alpha^q)=s^2+bst+ct^2.
$$
The two vectors given by $a=1,\alpha$ span the last pair over the extension, since $\alpha^q\ne\alpha$. Hence the fixed space spans the whole vector space after extending scalars, and the action on it retains the scalar-kernel conclusion. The compatibility with Frobenius follows on each coefficient of $C(v)$, so conjugation by $H$ preserves this fixed space.

For $Q(v)=1$ write $s_v(w)=w+\beta(v,w)v$. Conjugation by $C(v)$ induces $s_v$ by the Clifford relation. We prove that **every product $C(v)C(w)$ for unit vectors of the fixed space belongs to $H$**.

First work over the split finite field used to enumerate matrices, allowing the quadratic extension in the twisted case. Let $J$ be the group generated by the node charts and their opposites over this field. Its vector action is transitive on $Q=1$. Indeed $x\cdot y=1$ implies $x\ne0$, and the linear subgroup from the adjacent nodes brings $x$ to $e_1$ in the first coordinate space. Now $y_1=1$. Conjugating the opposite fork by coordinate permutations gives all operations adding a multiple of $x_i$ to $y_j$ and the same multiple of $x_j$ to $y_i$ for $i\ne j$. They clear the other $y$ coordinates. Permutations are available since the characteristic is two. Fix $u=e_m+f_m$. Conjugation by $C(u)$ normalizes $J$ since toggling the last bit exchanges the adjacent terminal and fork operations, and their opposites, while leaving the other operations unchanged. This can also be read from the exchange of $L_m,D_m$. Therefore $C(v)=aC(u)a^{-1}$ and $C(w)=bC(u)b^{-1}$ with $a,b\in J$, and $C(u)^2=1$ gives $C(v)C(w)\in J$. All charts are points of the carrier. For $v,w$ in the fixed space the product is Frobenius fixed as well, so belongs to $H$.

Here the full orthogonal group $O$ is generated by the $s_v$. The following proof works in dimension at least six over even finite fields, more than enough for the eight-dimensional case. Unit vectors with nonzero pairing are related by $s_{(v+w)/d}$ with $d^2=Q(v+w)=\beta(v,w)$. For distinct orthogonal unit vectors $v,w$, choose $a$ pairing to 1 with both. They are independent since the only scalar of square 1 is 1. On $L=\langle v,w\rangle^\perp$ the polar form has rank at least two. Choose $b\in L$ with $Q(b)\ne0$, which exists by polarization. To achieve $Q(a)=1$ without changing the two prescribed pairings, one may first replace $a$ by $a+\ell$ with $\ell\in L$ so that $\beta(a,b)=0$. For this choose $b$ in a nondegenerate plane of $L$ with $Q(b)\ne0$, then solve for $\ell$ in that plane. Now add an appropriate multiple of $b$, using bijectivity of squaring. The resulting unit vector serves as an intermediate point.

The stabilizer of a unit vector $e$ acts on the symplectic space $e^\perp/\langle e\rangle$. Every transvection of parameter $t\ne0$ and direction represented by $a\in e^\perp$ lifts to $s_v$ with $v=\sqrt t\,a+ce$, choosing $c^2=1+tQ(a)$. The kernel fixes $e^\perp$ pointwise, since a vector there can only shift by a multiple of $e$ and must preserve its norm. It sends a vector pairing to 1 with $e$ to itself plus $ce$, where $c^2+c=0$. Thus the kernel is generated by $s_e$. Apply the transvection proof of §4 and the transitivity on unit vectors. This establishes generation of $O$.

Let $K$ be the image of $H$ on the fixed space. It contains all pairs of symmetries, hence $O'\le K\le O$ by the index-at-most-two argument. Orthogonal scalars have square one, so the supplied projective $O'$ is $O'$ itself. Since this group is isomorphic to the simple nonabelian input, it is perfect. Consequently $K'=O'$. The map $H'\to O'$ has scalar kernel by §3 and therefore gives the required output by §1. This argument never identifies the fixed carrier with the full orthogonal group.

## 6. Implementation and limits

All operations are within finite fields of sizes $q$ and $q^2$. Field isomorphisms between two table choices are obtained by choosing a root of the defining irreducible polynomial and evaluating each polynomial representative there. The quadratic forms, signs, Frobenius and graph factors above specify the changes of coordinates. For the final certificate the simple approach is to enumerate matrices in the fixed carrier, compute its derived group and center, and invert the resulting bijection, checking all products. Over a field of size $u$ there are at most $u^{d^2}$ matrices of size $d$. Generation needs at most that many strict enlargements. Elimination of a basis takes at most $d$ stages, with each stage a finite search through matrices and vectors. The largest exterior degree in B7 is four and the largest spinor matrix size is 16. All these constructions and their finite correctness inductions have primitive recursive bounds, with the integral carrier algorithm taken from the manuscript. This is a paper translation in $I\Sigma_1$, with no MM0 check.

The two nonclassical sporadic outcomes and $F_4(2)$ are handled separately in [B7.md](B7.md). This proof assumes the matrix isomorphism from the corresponding recognition statement. Proving that a local configuration yields that isomorphism is a different obligation.
