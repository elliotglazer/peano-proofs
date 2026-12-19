# T15.U. The Hermitian radical in even unitary dimension

## 1. The model

Let $q=2^f$, $k=\mathbf F_q$, $l=\mathbf F_{q^2}$ with $\bar a=a^q$, $r\ge5$. Write $*$ for conjugate transpose. On a split Hermitian space of dimension $2r$ over $l$ use the Gram matrix with identities on both off-diagonal blocks and zeros elsewhere. Put $S=\operatorname{PSU}_{2r}(q)$ and let
$$
         A=\{X\in M_r(l):X=X^*\},\qquad d=fr^2 .
$$
Identify $A$ with the image of the upper unipotent radical on two blocks with parameter $X$. It has binary rank $d$. The two hyperbolic halves are denoted by $W,W'$. Here $W$ is the image of the whole radical in the sense of the span of the images of the differences. Its stabilizer acts on $A$ by $X\mapsto gXg^*$ and possible field changes, with $g\in\operatorname{GL}_r(l)$ as appropriate to the determinant. In particular $R=\operatorname{SL}_r(l)$ acts by the diagonal blocks $g,(g^*)^{-1}$. Use [Unitary §§1–3](../../HighRank/balance/Unitary.md) for this model and its automorphisms, including the field conjugation realizing the dual operation. The action on $A$ is faithful modulo the odd scalar kernel for the linear diagonal blocks.

The matrices $aa^*$ with $0\ne a\in l^r$ are all the rank-one Hermitian matrices, by surjectivity of the norm. They span $A$ additively. Indeed the diagonal entries are obtained by norms, and off-diagonal entries by expanding $(a+b)(a+b)^*$ on different coordinate lines. They form one orbit under $R$. The action of $R$ on $A$ is irreducible over the binary field. For a nonzero member $X$ in an invariant additive subgroup choose a basis in which it is diagonal by Hermitian elimination. This can be done by a general linear change since it normalizes $R$, and we can pass back after the argument. For a nonzero diagonal entry in position $j$, the difference by $1+cE_{ij}$ has the conjugate off-diagonal pair in positions $i,j$ and a multiple of the $i$th diagonal with coefficient $\operatorname{N}(c)X_{jj}$. Add the three differences for $c,c',c+c'$ with $\operatorname{Tr}_{l/k}(c\bar c')\ne0$. The result is nonzero rank one, proving irreducibility.

## 2. Elementary groups and a strict fixed-space bound

Every elementary 2-subgroup $F\ne1$ of the semilinear action $X\mapsto g X^\sigma g^*$ on $A$ satisfies
$$
                    \operatorname{rank}F<
                 \operatorname{codim}_{\mathbf F_2} C_A(F).      \tag{50}
$$
In the linear case lift through the odd scalar kernel to an elementary 2-subgroup of $\operatorname{GL}_r(l)$ and put it in upper unitriangular form. The proof works by induction on dimension, with the trivial inequality of equality for the identity group. Take a first invariant line and split off its coordinate. Write $F_1$ for the action on the quotient and let $D$ be the row subgroup in the kernel, so its elements act by $1+\left(\begin{smallmatrix}0&w\\0&0\end{smallmatrix}\right)$. A fixed Hermitian matrix has blocks
$$
              X=\begin{pmatrix}b&y\\ y^*&Z\end{pmatrix}
$$
with $Z$ fixed by $F_1$ and annihilated on the left by all $w\in D$. For fixed matrices with $Z=0$, their rows $y$ are orthogonal to $D$ under the nondegenerate binary pairing
$$
        (w,y)\longmapsto
        \operatorname{Tr}_{k/\mathbf F_2}\operatorname{Tr}_{l/k}(wy^*),
$$
by the top diagonal equation. Thus the sum of the kernel rank and the dimension of those rows is at most $2f(r-1)$. The scalar $b$ contributes at most $f$. Adding the dimension of the possible $Z$ and the rank of $F_1$ gives at most $fr^2$, strictly less if $F_1\ne1$ by induction. If $F_1=1$ and $D\ne0$ the annihilation condition on $Z$ gives strict inequality, testing the identity. This proves (50) for linear action, including the induction start in dimension one.

For field action an involution with nontrivial field change induces conjugation on $l$. After a linear change its action on $A$ is $X\mapsto\bar X$. Indeed its semilinear matrix part satisfies $g\bar g=cI$ with $c$ of norm one, and that scalar belongs to $k$ by interchanging the factors, hence $c=1$. A fixed basis is given by [Roots §4](Roots.md). The fixed space is the symmetric matrices over $k$ of binary dimension $fr(r+1)/2$. Members of $F$ in the linear kernel commute with conjugation. Their projective matrices are defined over $k$ by normalizing one nonzero entry, and the additional action by scalars on $A$ is of odd order after that normalization. More precisely their projection to $\operatorname{PGL}_r(k)$ has odd kernel. Thus by [Rectangle §2](Rectangle.md) that kernel of field change has rank at most $f\lfloor r^2/4\rfloor$. Adding one gives less than $fr(r-1)/2$ for $r\ge5$, as required.

A Sylow 2-group of $S$ is the product of $A$ with an upper unitriangular group in $R$. This follows by the order count in [Sections §3](Sections.md) with degree $2r$, or by [Unitary §1](../../HighRank/balance/Unitary.md). Consequently an elementary 2-subgroup of $S$ has rank at most $d$, with equality precisely for a conjugate of $A$, by (50) for the action of its projection on $A$. Every involution in $S$ belongs to such a conjugate. Its image under the unipotent difference is totally isotropic and can be extended to a maximal totally isotropic space inside the kernel by hyperbolic splitting. The special group is transitive on these spaces. A determinant discrepancy can be corrected on one hyperbolic pair in the stabilizer since $c/\bar c$ ranges over the norm-one group.

The same rank bound and equality case hold in $\operatorname{Aut}(S)$ when $r\ge6$. Indeed an elementary group not in $S$ contains a semilinear involution with field change the conjugation of $l$, and has index two over its intersection with $S$ by the odd diagonal quotient. Its fixed basis gives a nonsingular symmetric bilinear form over $k$ as in [Roots §4](Roots.md). The unipotent representatives centralizing the involution have entries in this basis over $k$, by their eigenvalue one and field conjugation. They preserve the symmetric bilinear form. If nonalternating, its distinguished vector $c$ satisfies $b(c,v)=\sqrt{b(v,v)}$ and is singular in even dimension. Indeed a nonsingular $c$ would give an odd-dimensional nondegenerate alternating perpendicular. The form $b+\ell\otimes\ell$ for $\ell(v)=b(c,v)$ is then nondegenerate alternating and preserved. In either case the bound from the symplectic Sylow group in [Crossing §5](Crossing.md) gives rank at most
$$
         1+f\big(r(r+1)/2+\lfloor r^2/4\rfloor\big)<d .
$$

## 3. No invariant pairing and no bilinear multiplication

Every $R$-equivariant binary bilinear map $A\times A\to A$ or $A\times A\to\mathbf F_2$ vanishes. Evaluate on $aa^*,bb^*$ with $a,b$ independent. In the scalar case the value is constant by transitivity. In the matrix case the common stabilizer forces the output to be supported in $\langle a,b\rangle_l$, by testing transvections from complementary coordinates. Norm-one scalings on $a$ with a determinant correction on the complement kill the off-diagonal coefficient in the basis $a,b$. Thus the output is $\alpha aa^*+\beta bb^*$ with $\alpha,\beta\in k$ independent of the ordered pair. The scalar value and the coefficient $\alpha$ vanish by the following odd relation on second arguments, all independent of $a$. Choose $b,c$ independent modulo $la$ and use
$$
                     \sum_{\lambda\in l}(b+\lambda c)(b+\lambda c)^*
                       =\left(\sum_{\lambda\in l}\lambda\bar\lambda\right)cc^* .
$$
For $q=2$ the coefficient on the right is one, so this gives an odd relation. For $q>2$ use instead three nonzero scalar multiples of $bb^*$ summing to zero, all of rank one. The first argument in the same calculation kills $\beta$. Dependent pairs follow because rank-one matrices from vectors outside any one line span $A$ additively. To see this also at $q>2$, expand the displayed formula with just $\lambda=0,a_0,b_0,a_0+b_0$ where $\operatorname{Tr}_{l/k}(a_0\bar b_0)=1$, taking $c$ on the excluded line. The result is $cc^*$. This proves the two assertions.

Every binary additive endomorphism commuting with $R$ is a scalar in $k$. Its value at $aa^*$ is a multiple of that matrix by the stabilizer, and the same multiple works throughout the rank-one orbit. The binary dual of $A$ can be identified with $A$ under
$$
      (X,Y)\longmapsto \operatorname{Tr}_{k/\mathbf F_2}\operatorname{tr}(XY).
$$
Here the inner matrix trace is in $k$, and nondegeneracy follows on diagonal entries by the field trace and on off-diagonal pairs by the quadratic-extension trace. The dual action is the same Hermitian action precomposed with $g\mapsto(g^*)^{-1}$ on $R$.

## 4. Splitting binary extensions by a trivial line

Every crossed homomorphism $d_1:R\to A$ is a coboundary. We give the details since the binary field is included. Write $x_{ij}(a)=1+aE_{ij}$ for $i\ne j$ and $B_{ij}(a)=d_1(x_{ij}(a))$. For commuting roots $x=x_{ij}(a), y=x_{hp}(b)$ with $h\ne i,j$ and $p\ne i,h$ we have
$$
                     (y-1)B_{ij}(a)=(x-1)B_{hp}(b)
$$
in the Hermitian action. The right side is supported on row and column $i$. Hence the submatrix of $B_{ij}(a)$ obtained by deleting $i$ is fixed by every such $y$. It is zero. For each coordinate $p\ne i$ the available $h$ outside $i,j,p$ force the entries in row $p$ outside $h,i$ to vanish by comparing row $h$. Varying $h$ gives all entries since $r\ge5$.

Write $s_{ij,p}(a)=B_{ij}(a)_{i p}$ for $p\ne i$. In the same equation, comparison at $(i,h)$ gives
$$
                   \bar b\,s_{ij,p}(a)=a\,\overline{s_{hp,j}(b)}. \tag{51}
$$
For fixed $j,p$ this gives $s_{ij,p}(a)=a Z_{jp}$ independently of any $i\notin\{j,p\}$ by choosing a common $h$ outside two choices of $i$ and $j,p$. The case $j=p$ is included. Equation (51) gives $Z_{jp}=\overline{Z_{pj}}$, so $Z\in A$. Subtract the coboundary $gZg^*-Z$. Each remaining $B_{ij}(a)$ is now supported just on its $i$th diagonal entry. For distinct $i,j,h$ compare the crossed homomorphism on the two sides of
$$
            x_{ij}(1)x_{jh}(b)=x_{jh}(b)x_{ij}(1)x_{ih}(b).
$$
Only the left side contributes to position $(i,j)$, through the diagonal coefficient of $B_{jh}(b)$. Hence all coefficients vanish. This proves the assertion by elementary generation.

By the dual identification the same fact holds for the binary dual. It follows that in any binary extension of $A$ by a fixed binary line there is an $R$-invariant complement to that line, unique by irreducibility. Indeed choose a functional on the extension restricting to one on the fixed generator. Its displacements define a crossed homomorphism into the dual of $A$, so correcting it gives an invariant functional. More generally one may use a fixed elementary kernel by applying this to each coordinate functional.

## 5. Projected covers

Every perfect group $B$ with $B/Z(B)\simeq S$ and $Z(B)$ a 2-group has trivial center. If not, quotient its center down to order two, retaining a perfect central extension of $S$. On the preimage of $A$, commutation is an invariant binary pairing with values in the central kernel. It is zero by §3. Squaring is then an invariant functional, zero by irreducibility. Thus this preimage is elementary. The action on it by the preimage of the block special group factors through $R$. By §4 there is an invariant complement $A'$ to the central kernel there.

For the lifts of $R$ pull back the central extension to $\operatorname{SL}_r(l)$. The terminal derived group of this pullback maps onto $\operatorname{SL}_r(l)$ since the latter is perfect. It is a perfect central cover of $\operatorname{PSL}_r(l)$, since the preimage of the scalar center acts by central displacements, trivial by perfectness. By [T28 C1–C4](../T28/LinearCover.md) it has order at most $|\operatorname{SL}_r(l)|$ and so maps isomorphically. In particular the upper unitriangular group of $R$ lifts with the same order. It normalizes $A'$ and meets it trivially by projection. Together these give a subgroup mapping isomorphically to the Sylow group of §2. Thus the central kernel splits on a Sylow 2-subgroup of the extension. Project there onto the kernel and transfer to the extension. The value on the central involution is nonzero by odd index, contradicting perfection.

In $X_t=C_G(t)/O(C_G(t))$ the center of a component is a 2-group. Its characteristic odd part is subnormal of odd order and hence contained in the odd core by induction on a subnormal chain. Thus all such projected components with this simple quotient are simple. This argument is specific to projected covers and does not discard the odd center in an arbitrary quasisimple group by assumption.

## 6. Uniformity

The input model is tag 2, row one, rank $2r-1$ and parameter $q$, with the coefficient field of size $q^2$. The displayed radicals give the bound $q^{r^2}\le |S|$, and the special group on $r$ positions has order at most $(q^2)^{r^2}$. The induced actions, crossed homomorphisms and the pullback in §5 use tables of subgroups, pairs of elements and linear arrays on binary spaces of dimension bounded by $2fr^2+2$ in the central-order-two test. All maps can be enumerated by lists on the corresponding tables, and the coefficient tests are matrix products and field traces. Normalizers, hyperbolic bases, lifts and transfer are bounded as in [Normalizer §11](Normalizer.md) with [Part I](../../OddOrder/01-arithmetic.tex).

