# Pair counts and the rank-zero step

The order formulas of [T08 §1.1](../T08/ModelInputs.md) use
Timmesfeld/Orders/Classical 19–57 and ClassicalInvolution/Orders/Classical
13–40 at a41915e0ff87cecea74bdae2913db9b498a39c90. The dimension inductions
can be made on full isometry groups, leaving the subgroup indices and
scalar kernels for the final admissible dimension.

Fix the field of order $q$ and initial dimension $D$. In dimension $d\le D$
there are at most $q^{d^2}$ coefficient arrays for either a bilinear form
or an upper triangular quadratic polynomial. Use the same bound for
endomorphisms, and test isometry and invertibility on the $q^d$ vectors.
For the symplectic induction over arbitrary spaces in
LocalAnalysis/ComponentInitial/SymplecticFlagOrder 264–365, quantify at
each dimension over the alternating nondegenerate arrays. Given $e\ne0$
in dimension $2m>0$, the equation $B(f,e)=1$ has $q^{2m-1}$ solutions.
Such ordered pairs form one orbit by extension of symplectic bases.
Their stabilizer acts as the full symplectic group on the orthogonal
complement, whose array in a numbered basis is on the preceding row.
Thus $S_0=1$ and
$$
S_m=(q^{2m}-1)q^{2m-1}S_{m-1}.
$$
This uses neither division by two nor any assertion about scalars at
rank zero.

For a quadratic space $W$ of dimension $d$ with nondegenerate polar form,
let $Z(W)$ count singular vectors including zero and $I(W)$ count isometries.
For $V=H\perp W$, with $H(x,y)=xy$, one has
$$
Z(V)=qZ(W)+(q-1)q^d,\qquad I(V)=(Z(V)-1)q^d I(W).
$$
Indeed at $x=0$ the coordinate $y$ is free, and at $x\ne0$ it is forced.
After moving the first nonzero singular vector to $(1,0,0)$, its singular
partners of polar value one are exactly $(-Q(w),1,w)$. The ordered
pair stabilizer restricts isomorphically to $O(W)$. See
ClassicalInvolution/Orders/OrthogonalCount 55–174, 508–658 and
Timmesfeld/Orders/ClassicalOrthogonal 106–201.

The starting pairs $(Z,I)$ are $(1,1)$ in dimension zero for plus,
$(1,2)$ for the unary square in odd characteristic, and $(1,2(q+1))$
for the irreducible binary norm for minus. For the last count, the
norm-one multiplications have order $q+1$. An isometry fixing one
preserves trace by polarization and preserves norm, so on a quadratic
generator it has just the identity and Frobenius choices. This works
also at $q=2$. At dimension two the plus step gives $(2q-1,2(q-1))$.
No odd-dimensional orthogonal row at characteristic two occurs here.

In odd characteristic the projective symplectic scalar count uses
$m\ge1$ (ClassicalInvolution/Orders/Symplectic 16–74). Orthogonal indices
are applied at ranks at least three in odd dimension and four in even
dimension (ClassicalInvolution/Orders/Orthogonal 99–101, 162–165, 233–235
and Timmesfeld/Orders/ClassicalOmega 126–195). Hence none of these
index calculations is an induction hypothesis on the unary or binary
starting group.
