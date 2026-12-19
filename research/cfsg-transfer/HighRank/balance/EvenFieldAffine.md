# An affine group with an even field stabilizer

**Theorem EC.** Let $V$ be the additive group of $F=\mathbf F_{2^n}$, $n\ge2$. Suppose $A$ is a transitive subgroup of its binary affine group with stabilizer
$$
                  A_0=F^\times\rtimes\Gamma,
               \qquad \Gamma\le\operatorname{Gal}(F/\mathbf F_2),
                 \quad f=|\Gamma|\ \text{even}.
$$
Then $A$ contains the translations of $V$.

This complements [EA](EvenAffine.md) and removes the odd field index restriction in the affine step. The proof uses [Part III, Chapter 1](../../RankTwo/01-isolation.tex) in dimension six. It uses no classification of multiply transitive groups or affine planes.

## 1. A smaller affine group

Use induction on $n$. Write $n=2m$, $r=2^m$, $q=r^2$. The assertion is immediate for $n=2$, since $|A|=24$ and the linear group has order six. Indeed a single nonidentity translation gives them all by scalar conjugation. Assume $n\ge4$ and there are no such translations, so projection to linear parts is faithful.

The involution $h:x\mapsto x^r$ of $\Gamma$ has fixed set $W=\mathbf F_r$. Each ordered pair of distinct points is fixed pointwise by exactly one involution, since the action is doubly transitive and the pointwise stabilizer at $0,1$ is cyclic of even order. These involutions are precisely the conjugates of $h$. In fact any involution fixing a point can be taken into $A_0$, and each Sylow two-group there has a unique involution since it embeds in $\Gamma$.

Put $D=C_A(h)$. It is doubly transitive on $W$ by uniqueness for pairs. Its point stabilizer at zero is $W^\times\rtimes\Gamma$, and the kernel on $W$ is $\langle h\rangle$, since fixing $0,1$ removes the multipliers. Moreover $D$ is the setwise stabilizer of $W$. The induced group on $W$ is affine for its binary vector space and its point stabilizer has the required form with field order $f/2$.

By induction or EA the induced group contains the translations of $W$, except possibly when $m=3$, $f/2=3$, and $D/\langle h\rangle$ identifies with the whole linear group $\operatorname{GL}_3(2)$ by taking linear parts on $W$.

## 2. The exceptional induced group

The $A$-translates of $W$ are blocks of size eight on 64 points, with exactly one through each pair. This follows from the correspondence of these translates with conjugates of $h$ and the unique involution for each pair. There are exactly seven blocks disjoint from $W$. Indeed each point belongs to $63/7=9$ blocks, the total number is $64\cdot9/8=72$, and $1+8\cdot8=65$ meet $W$.

If $k\ne h$ is a conjugate commuting with $h$, it belongs to $D$. Its fixed block is disjoint from $W$. Otherwise both involutions would belong to a point stabilizer and generate a four-group there, impossible because the Sylow two-groups there are cyclic. The $D$-orbit of $k$ thus has at most seven members. But its image in $\operatorname{GL}_3(2)$ is a nonidentity involution, with 21 conjugates. These are the operators $1+v\lambda$ with $v\ne0$ and a nonzero linear functional $\lambda$ vanishing at $v$. The rank of the square-zero difference is one and all such incident pairs are equivalent by a change of basis. This contradiction proves isolation of $h$.

Now $A$ has trivial odd core. The orbits of a normal subgroup form an invariant partition, and double transitivity forces it to be transitive or to fix all points. No odd-order group is transitive on these 64 points. Isolation therefore makes $h$ central by Part III, Chapter 1, impossible for a nonidentity permutation fixing a point in this transitive group.

## 3. Lifting the smaller translations

Suppose the induced group contains the translations of $W$, and let $J$ be their preimage in $D$. The binary map
$$
                    \tau(x)=x+x^r
$$
has image and kernel $W$. Every member of $J$ has the form
$$
              x\longmapsto x+A(\tau(x))+v,\qquad
              v\in W,\quad A\in\operatorname{End}_{\mathbf F_2}(W).
$$
Indeed its linear part is the identity on $W$ and commutes with $h$, hence with $\tau$, so its difference from the identity has image in $W$ and kills $W$. Such maps compose by addition of the pairs $(v,A)$. Thus $J$ is elementary abelian with kernel $\langle h\rangle$ on $W$. The subgroup of scalars $W^\times$ normalizes $J$. Split off this kernel equivariantly under $W^\times$ by averaging a linear projection over its odd order.

The resulting complement gives a bilinear map $(v,w)\mapsto A_v(w)$ of $W$ satisfying
$$
              A_{cv}(cw)=cA_v(w)\qquad(c\in W^\times).
$$
Consequently $A_v(w)=a\sqrt{vw}$ for some $a\in W$. Indeed the monomials $v^{2^i}w^{2^j}$ for $0\le i,j<m$ span all such binary bilinear maps with coefficients in $W$. They are independent by the polynomial root bound in each variable and give the full dimension $m^2$ over $W$. A surviving monomial has $2^i+2^j\equiv1\bmod(r-1)$, which forces $i=j=m-1$.

If $a=0$ there are nonidentity translations on $V$, contrary to assumption. Otherwise for each $v\ne0$ the corresponding involution has fixed set
$$
                     \tau(x)=v/a^2 .
$$
This is a coset of $W$, and as $v$ varies these are all the other cosets. By §1 each is a translate of $W$ under $A$. An affine map taking $W$ to a coset of itself stabilizes its direction, that is, its linear part preserves $W$. Hence the stabilizer of the direction contains $D$ with index at least $r$. Since $|D|=r(r-1)f$ and $|A|=q(q-1)f$, the orbit of the direction has at most $r+1$ elements. The scalar group $F^\times$ already gives all $r+1$ lines over $W$ in the two-dimensional $W$-space $F$. Thus the linear parts of $A$ preserve the collection of these lines.

A binary linear map permuting those lines is semilinear over $W$. Compose with an invertible $W$-linear map to preserve both axes and the diagonal, then rescale so the first coordinate fixes one. The result acts by the same additive bijection on both coordinates, and preservation of all slopes forces that bijection to preserve products. It is therefore a field automorphism. This places the faithful linear projection of $A$ in $\Gamma L_2(r)$.

To compare two-parts one must allow for the full field factor $m$, which can be larger at two than $f/2$. Nevertheless
$$
             |\Gamma L_2(r)|_2=r\,m_2
              \le r\,m < r^2\le |A|_2,
$$
since $m<2^m$. This contradiction proves EC.

The induction only descends the field degree. All spaces above use binary matrices and coefficient arrays of dimensions bounded in terms of $n$, and the block count in §2 uses the actual finite permutations. The proof requires no coordinatization theorem for a design.
