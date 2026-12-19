# Every core intersection has maximal dimension

Use the hypotheses of [Irreducible](Irreducible.md), and \(D_v,X_v,E_v,\eta,Y_v,H_v\) as in [Tensor](Tensor.md) and [Cube](Cube.md).

**Theorem.** At every class vector \(v\),
\[
             X_v=X_v^\perp,\qquad
             |Q_x\cap Q_y|=2^{w+1},\qquad
             \eta:D_v\longrightarrow E_v^* \text{ is an isomorphism}.
\]
The parameter space \(Y_v\) is totally singular. In particular the rank-two involutions in \(D_v\), if present, are all of type \(A_2\). We do not assume this last assertion in proving the dimension.

## 1. A norm-one shear controls its fixed points

For a class vector \(v\), suppose \(s(v,a)\in H_v\) with \(q(a)=1\). For **every** class vector \(u\) fixed by this shear,
\[
                                  u\in X_v .                              \tag{1}
\]
Indeed the shear preserves \(X_u\). Its difference plane \(\langle v,a\rangle\) has only one nonzero singular vector \(v\). If \(v\notin X_u\), it must fix \(X_u\) pointwise. Then both \(v,a\) belong to \(X_u^\perp\). By [Cube](Cube.md), \(X_u^\perp/X_u\) is zero or a hyperbolic plane. It cannot contain the images of a nonzero singular vector and a perpendicular norm-one vector. This proves \(v\in X_u\), equivalent to (1) by [NoPlane (3)](NoPlane.md).

Suppose some such \(a\) exists, and let \(\mathcal O=\Gamma v\). The sum of two distinct perpendicular members of \(\mathcal O\) belongs to \(\mathcal O\). Indeed at \(v\) the point group acts on \(X_v\) by all additions with center \(v\). On any perpendicular point outside \(X_v\) the shear \(s(v,a)\) adds \(v\) by (1). Use equivariance throughout the orbit.

## 2. The parameter of norm one is unique

Let \(R\) be the polar radical of \(Y_v\). We claim that \(R\) contains no nonzero singular vector. Otherwise choose such a parameter \(b\), represented perpendicular to an opposite \(e\in\mathcal O\). Then \(e+b=s(v,b)e\) belongs to \(\mathcal O\), is distinct from \(e\), and is perpendicular to \(e\). By §1, \(b\in\mathcal O\). But \(s(v,a)\) fixes \(b\) by radicality. Thus \(b\in X_v\) by (1). The parameter map from \(H_v\) to \(U/E_v\) is injective by [Tensor §2](Tensor.md), and the parameter of this nonidentity shear would map to zero. This is a contradiction.

By Cube, the norm on \(Y_v\) is a product of two linear forms. In the nonzero linear case \(R=Y_v\), so the preceding result forces dimension one. In the case of two independent forms the radical is their common kernel and is totally singular, so the dimension is two. Both have a unique norm-one parameter. Write \(s_v\) for this unique type \(C_2\) shear at \(v\). In particular \(\Gamma_v\) centralizes it.

## 3. The contradiction

For completeness we adapt the one-shear argument of [NoPlane §3](NoPlane.md) to allow the additional singular shears and the possible residual plane. Since sums of distinct perpendicular points are in the orbit,
\[
                      M=(\mathcal O\cap X_v)\cup\{0\}
\]
is a subspace. Its dimension is at most two. Indeed for \(e\) opposite \(v\), each \(0\ne b\in M\cap e^\perp\) lies outside \(X_e\), since otherwise \(X_b\) would contain both \(v,e\). Hence \(s_e b=b+e\) by (1), which is impossible on every nonzero member of a space of dimension at least two.

Choose \(u\in\mathcal O\cap v^\perp\) outside \(X_v\) by NoPlane §1, which does not use any type assumption. For every \(t\in D_v\), \(tu+u\in X_v\) is singular. Thus \(tu,u\) are perpendicular and their sum lies in \(M\). The span of these differences modulo \(v\) has dimension at most one. By Tensor §1 that dimension is the rank of the alternating bilinear form \(\tau_v((u,-)|_{E_v},-,-)\), since \(\eta\) is onto. The rank must be zero. In particular
\[
                       |D_v:(D_v)_u|\le 2 .
\]
The stabilizer centralizes \(s_u=s(u,b)\) by uniqueness, and \(s_u v=v+u\) by (1) and mutuality. Thus \((v,b)=1\). The stabilizer preserves \(\langle u,b\rangle\) and fixes \(u\), so takes \(b\) to \(b\) or \(b+u\). By the free action of \(D_v\) on vectors pairing to one with \(v\), the stabilizer has order at most two. This gives \(|D_v|\le4\), contradicting the lower bound \(2^{w-1}\).

We conclude \(q|_{Y_v}=0\). The residual space \(E_v^\perp/E_v\) of Tensor §3 is nonsingular and isometric to a subspace of \(Y_v\), so it is zero. Thus \(c_v=0\) and the theorem follows.

## 4. Scope and checks

The argument allows different \(c_u,c_v\) before the conclusion. In (1) the restriction on \(X_u^\perp/X_u\) is essential. With a larger quotient, a singular vector can have a perpendicular norm-one partner. The sum argument of §2 uses opposite \(e\) to choose the representative of \(b\), then uses two **perpendicular** orbit members \(e,e+b\) for addition. The proof does not assert closure under all sums. The final stabilizer centralizes the norm-one shear even if it permutes the singular ones. Treating that stabilizer as centralizing every shear would need additional justification.

The main new input was [Cube](Cube.md), SHA-256 **AE6E6DAF357F8DE5EDA3787FE5CE79637B531F614B6CCEAA3903683824601B87**. The comparisons with [the fixed-point case](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S3cShult.lean#L102-L122) and [the exceptional branch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S12InspUse.lean#L24-L44) show the difference of scope. Here the maximal dimension and absence of \(C_2\) in the point group precede elimination of type \(A_2\). The latter elimination and the subsequent group identification are open in this note.
