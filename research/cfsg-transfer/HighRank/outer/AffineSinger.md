# Affine groups with a full scalar group in the stabilizer

Write $F=\mathbf F_q$, $q=2^n$, $n\ge2$. Use all affine maps of the **binary** space $F$, with no assumption that arbitrary linear parts are semilinear over the larger field.

**Proposition.** Let $L$ be transitive, and suppose
$$
          L_0=F^\times\rtimes\Gamma,\qquad
          \Gamma\le\operatorname{Gal}(F/\mathbf F_2).
$$
Then $L$ contains all translations, with the sole possible exception $n=3$, $|\Gamma|=3$ and $L\simeq\mathrm{GL}_3(2)$ under the linear-part map.

This extends [EvenAffine, Theorem EA](../balance/EvenAffine.md) to stabilizers with even field part. In particular there is **no** exception when $n$ is even.

## 1. Elements fixing a pair

The action is doubly transitive. A point-pair stabilizer here means the pointwise stabilizer. It is cyclic of order $e=|\Gamma|$. For any prime $\ell\mid e$, take its subgroup $D$ of order $\ell$. By pair transitivity the fixed set $W$ of $D$ is an affine binary subspace of size $s=2^{n/\ell}$. At the pair $0,1$ it is the subfield of this size. Since each pair in $W$ determines the same subgroup, $N_L(D)$ acts doubly transitively on $W$.

If $s>2$, then
$$
                             N_L(D)=C_L(D).                    \tag{1}
$$
Indeed at a fixed point all elements of the normalizer centralize $D$, by the cyclic field projection in the point stabilizer, injective on $D$. The conjugate point stabilizers generate the normalizer. Their generated group is normal and moves points of $W$ since $s>2$, hence is transitive by primitivity and contains a full stabilizer. This proves (1).

## 2. The kernel on the smaller space

Argue by induction on $n$. For odd $e$ use Theorem EA. If there is any nontrivial translation, then conjugation by the scalar group gives all of them. We may therefore assume that $e$ is even and the linear-part map on $L$ is injective. For $n=2$ this is already impossible by order. Write $n=2k$, $s=2^k>2$, and take $g$ the involution of $\Gamma$. Put $W=\mathbf F_s$, $C=C_L(g)$. The linear map
$$
                        J(v)=v^s+v
$$
has kernel and image both $W$. The action of $C$ on $W$ is doubly transitive with stabilizer at zero given on $W$ by the scalars of $W$ and a field group of order $e/2$. This follows from the formula for $L_0$. Its pointwise kernel on $W$ is precisely $\langle g\rangle$.

For $h\in C$ denote the linear part by $M_h$. It preserves $W$ and commutes with $J$. Put
$$
               K=\ker(C\longrightarrow\mathrm{GL}(W)),
                    \qquad h\longmapsto M_h|_W .
$$
Since $J$ identifies $F/W$ with $W$, every member of $K$ has
$$
          M_h=1+D_h J,\qquad D_h\in\operatorname{End}_{\mathbf F_2}(W).
$$
Thus $h\mapsto D_h$ embeds $K$ additively. Also $K$ acts on $W$ by translations, with kernel $\langle g\rangle$ and image invariant under all scalars of $W$. Its order is either $2$ or $2s$.

If $K=\langle g\rangle$, then $C/\langle g\rangle$ acts on $W$ with injective linear part. Induction forces $k=3$ and $C/\langle g\rangle\simeq\mathrm{GL}_3(2)$. A subgroup of order three there fixes two points of the eight-point action. Indeed its affine action has a fixed point by averaging and it is conjugate to the subgroup of order three in the pair stabilizer, since the group has order 168. Such a subgroup admits inversion in $\mathrm{GL}_3(2)$ by taking a reflection on its rotating plane and identity on its fixed line. The preimage in $C$ has a unique subgroup of order three because the kernel is central of order two. This subgroup fixes the same two points in $W$ and admits inversion in $C$. Applied in $L$ at $\ell=3$, (1) excludes this since $2^{6/3}=4$.

## 3. Translations of the smaller space

Suppose $|K|=2s$. Split the map to the translations of $W$ equivariantly for the scalar group $W^\times$ by averaging a binary linear section. For $x\in W$ the chosen lift acts on $F$ by
$$
                     v\longmapsto v+D_x J(v)+x .
$$
The map $(x,w)\mapsto D_x(w)$ is binary bilinear and satisfies
$$
                    D_{\lambda x}(\lambda w)=\lambda D_x(w)
                       \quad(\lambda\in W^\times).
$$
Write it as a sum of the monomials $x^{2^i} w^{2^j}$ with coefficients in $W$, $0\le i,j<k$. These monomials are independent by the root bound in each variable and give all bilinear maps by counting dimensions. Each occurring pair satisfies
$$
                         2^i+2^j\equiv1\pmod{s-1}.
$$
The sum is between $2$ and $s$, so $i=j=k-1$. Hence $D_x(w)=b(xw)^{s/2}$ with $b\ne0$ by injectivity of the linear part.

For $x\ne0$ the lift is an involution fixing exactly the coset $J(v)=x/b^2$ of $W$. Together with $g$ this produces all $s$ affine cosets of $W$ as fixed sets of involutions. Conjugating by $F^\times$ gives the affine lines for all $s+1$ one-dimensional directions over $W$ in $F$. Each pair of different points belongs to exactly one such line and is fixed by a unique involution. It follows that the whole group $L$ permutes these lines.

In particular the binary linear part $M$ of each chosen lift permutes the directions over $W$ and fixes $W$ pointwise. In the basis $1,u$ with $u\notin W$, write $M(\alpha u)=\beta M(u)$ for $\alpha\in W$. Applying direction preservation to $\alpha(1+u)$ gives $\beta=\alpha$ by the two coordinates. Thus $M$ is $W$-linear. But $D_xJ$ is not $W$-linear for $x\ne0$, since $J$ is onto $W$, $J$ is $W$-linear, and $w\mapsto w^{s/2}$ acts nontrivially on $W$. This contradiction proves the proposition.

All linear and affine groups used here are subgroups of the permutations of $q$ letters. Pair stabilizers, conjugates and fixed sets can be tabulated within that bound. The auxiliary endomorphism spaces have dimension at most $n^2$ over the binary field. The induction descends to $k<n$ on finite tables, retaining all field images, and only uses [I.3](../../OddOrder/03-characters.tex) for elementary finite fields and averaging.
