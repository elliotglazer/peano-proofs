# T15.N+. The two-dimensional algebra and the ambient Sylow group

Continue [Corner](Corner.md) with $k=\mathbf F_q$. We determine the commutation and square maps of $P_0$ and use them to prove that $M_0=N_G(K)$ contains a Sylow 2-subgroup of $G$. There is no assumption that the other sections of $G$ act by natural representations.

## 1. Equivariant sections in $X_i$

Write $X_1=V/K$, $X_2=V'/K$ and $W_i=C_{X_i}(t)$. By Corner §§2–3 there is an action of $R=\operatorname{SL}_r(k)\times\operatorname{SL}_r(k)$ on these elementary groups, commuting with $t$. The map $t-1$ identifies $X_i/W_i$ with $W_i$, the natural module of its factor; the other factor acts trivially on $X_i$ since it acts trivially on both sections and is perfect. We require additive $R$-equivariant lifts $x\mapsto\widehat x$ with $(t-1)\widehat x=x$. Here is a direct proof.

First every crossed homomorphism $d:\operatorname{SL}_l(k)\to k^l$ on the natural module, $l\ge4$, has the form $d(g)=(g-1)v$. The identity is $d(gh)=d(g)+g d(h)$. For $x=1+aE_{ij}$, commutation with $y=1+E_{hp}$ where $p\ne i$ and $h$ lies outside $i,j,p$ gives
$$
                       (y-1)d(x)=(x-1)d(y).
$$
The two sides are in distinct coordinate lines, so $d(x)_p=0$. Thus $d(x)=d_{ij}(a)e_i$. For distinct $i,j,h$ the relation
$$
 x_{ij}(a)x_{jh}(b)=x_{jh}(b)x_{ij}(a)x_{ih}(ab)
$$
gives $d_{ih}(ab)=a d_{jh}(b)$. Hence $d_{ih}(a)=a v_h$ for a fixed $v_h$ independent of $i$. Elementary generation proves the claim.

Let $e$ be a nonzero natural vector. Its stabilizer is an upper row group $D$ extended by $\operatorname{SL}_{r-1}(k)$ after making $e$ the first vector. For a lift of $e$ in $X_i$, its displacements by this stabilizer form a crossed homomorphism into $W_i$. On the complement $\operatorname{SL}_{r-1}(k)$ the component on $ke$ vanishes by perfectness. By the preceding calculation on the remaining natural space we can adjust the lift by $W_i$ to be fixed by this complement. Displacement on $D$ modulo $ke$ is now an equivariant additive map from the dual natural to the natural module of the complement. It is zero. Indeed the stabilizer of a nonzero covector fixes no nonzero natural vector, by the special group on its kernel and the shears into the kernel. The remaining displacement into $ke$ is an invariant additive map, also zero by transitivity on nonzero rows and addition of distinct rows. Thus the full stabilizer fixes a lift of $e$.

Transport this lift equivariantly to each nonzero vector and take zero to zero. For independent $x,y$ the defect $\widehat{x+y}+\widehat x+\widehat y$ lies in $W_i$, is fixed by the pointwise stabilizer and is symmetric in $x,y$. It is therefore $c(x+y)$ for some $c\in k$ independent of the ordered pair, by transitivity and the stabilizer's fixed space $\langle x,y\rangle_k$. For three independent $x,y,z$, comparing the two associations of their sum gives $c(x+z)=0$. This proves additivity on independent pairs. For a dependent pair with nonzero sum add a vector outside their common line and apply the independent-pair result twice to the sum of three vectors. The zero and equal cases are immediate. This proves the required sections.

## 2. The commutator determines a separable algebra

The commutator of $P_0$ is a binary bilinear map on $P_0/K=X_1\oplus X_2$ with values in $K$ since $[V,V']\le K\le Z(P_0)$. On $W_1\times W_2$ it is $x\otimes y\in B=W_1\otimes_k W_2$. A binary bilinear $R$-equivariant map $W_1\times W_2\to B$ is always a scalar multiple of this map. For nonzero inputs their stabilizers force a multiple of their tensor by independent transvections in the two factors, and transitivity makes the scalar constant.

Put $D(x,y)=[\widehat x,y]$. Then $(t-1)D(x,y)=x\otimes y$. The map $D$ is balanced over $k$. Indeed
$$
                D(ax,y)+D(x,ay)=\lambda(a)x\otimes y
$$
by projecting with $t-1$ and using the preceding observation in $B$. Applying this identity twice gives $\lambda(ab)=a\lambda(b)+b\lambda(a)$, so $\lambda$ vanishes on every square and hence on $k$. Thus $D$ defines an additive map from $B$ to $K$ by the balanced relations in the tensor product, a section of $t-1$. Denote this section by $b\mapsto zb$, so $K=B\oplus zB$ as binary spaces, with $t$ taking $zb$ to $zb+b$.

The value $[x,\widehat y]$ differs from $z(x\otimes y)$ by a fixed scalar multiple of $x\otimes y$. Adding the corresponding multiple of $y$ to the chosen lift $\widehat y$ makes these expressions equal. Now
$$
 (t-1)[\widehat x,\widehat y]
       =[\widehat x,y]+[x,\widehat y]+[x,y]=x\otimes y .
$$
Hence $[\widehat x,\widehat y]=(z+c)(x\otimes y)$ for some constant $c\in k$, by the same equivariance in $B$. It follows that with
$$
             D_0=k[z]/(z^2+z+c)
$$
the spaces $X_i$ can be written as $D_0^r$, sending $\widehat x$ to $zx$, and $K$ as the $r$ by $r$ matrices over $D_0$. In these identifications
$$
       [v,w]=v\otimes_{D_0} w,\qquad
       \operatorname{sq}(v+w)=v\otimes_{D_0} w
       \quad(v\in X_1,\ w\in X_2),                              \tag{43}
$$
where $\operatorname{sq}$ takes any lift to $P_0$ and squares it. The second equality uses that $V,V'$ are elementary, and changing the lift by $K$ does not change the square. The action of $t$ is coefficient conjugation $z\mapsto z+1$ in all three spaces. The polynomial has no repeated root. Thus $D_0$ is the field of order $q^2$ or the product $k\times k$, with conjugation interchanging the two copies in the latter case. This description concerns (43) and requires no assertion of splitting of $P_0$ over its center.

## 3. Consequences for elementary groups and automorphisms

Every elementary subgroup of $P_0$ can be enlarged by $K$. Above $K$ it corresponds to an additive space on which $\operatorname{sq}$ is zero. In the field case (43) forces that space into $X_1$ or $X_2$. A subspace in a union of two subspaces is contained in one by taking sums. In the product case apply this assertion separately in each of the two field coordinates. It follows that **all elementary subgroups maximal by inclusion** in $P_0$ have rank $2m$, all contain $K$, their intersection is $K$, and they generate $P_0$. In the field case they are $V,V'$. In the product case there are four choices, independently choosing one of the two directions in each coordinate.

By (40) the entire action of $Y_0=M_0/C_0$ on $K$ is induced by normalizers of $P_0$. In the field case an automorphism preserving $K$ preserves the set of decomposable nonzero tensors by (43), and in fact preserves or exchanges the two families of spaces (5) of [Rectangle §4](Rectangle.md). Indeed they are the images $[v,X_2]$, $[w,X_1]$ for nonzero vectors and the two directions are preserved or exchanged. Hence the action lies in the two-sided semilinear group with possible transpose over the field of order $q^2$, by the additive coordinate proof there.

In the product case intersections in $P_0/K$ of two distinct maximal choices give exactly zero or a single direction in a single coordinate. There are four such individual directions. Commutation on them is nonzero precisely on the two pairs in the same coordinate, and the span of their commutator values is the corresponding matrix summand of $K$. These two summands may therefore be interchanged. Within each the preceding family argument applies. Thus in this case the action lies in a product of the two-sided semilinear groups with possible transpose over $k$, extended by interchange of the two matrix summands. No synchronization of their field changes is assumed.

## 4. A strict fixed-space bound without quadraticity

Let $L$ be a field of size $2^e$ and let $Z=L^r\otimes_L L^r$, $r\ge28$. For every nontrivial elementary 2-group $F$ of two-sided semilinear operators with common field change and possible transpose on $Z$ we claim
$$
                   \operatorname{rank}F<
                   \operatorname{codim}_{\mathbf F_2} C_Z(F).
                                                               \tag{44}
$$
First take only linear two-sided operators without transpose. Lift the group through the odd scalar kernel to an elementary group of pairs. Put $a$ equal to the codimension over $L$ of the common fixed space of its first projection. Put $b$ equal to the analogous codimension in the second factor for the **kernel of the first projection**. An elementary linear group fixing a space of codimension $a$ pointwise has rank at most
$$
                       e\big(ra-a(a+1)/2\big).
$$
Indeed extend a basis of the fixed space to a unitriangular basis by successive fixed vectors in the quotients. Counting the possible remaining upper entries proves the bound. Apply it to the first projection and then to its kernel with $b$ in place of $a$.

A fixed tensor lies in the tensor product of the first space with the $(r-b)$-dimensional fixed space of the kernel on the second side. On this latter space the first projection acts by induced operators. Filter it by an invariant full flag with trivial action on successive lines, using fixed vectors. The fixed dimension in the tensor product is at most $(r-b)(r-a)$ by the induced filtration. Consequently the difference of binary codimension and group rank is at least
$$
                  e\big((a-b)^2+a+b\big)/2,
$$
which is positive for a nontrivial group.

With outer operations use this argument first on the kernel $F_1$ of field change and transpose. The rank increases by at most two. If $e(a+b)>4$, the preceding gap suffices. Otherwise the kernel rank is at most $4(r-1)$. A field involution, even combined with transpose, forces fixed codimension at least $er^2/2$ by fixed-vector independence. An involution with transpose but no field change has fixed codimension $er(r-1)/2$ by [Outer §3](Outer.md). Either exceeds $4(r-1)+2$. This proves (44). We also have the unconditional rank bound
$$
                 \operatorname{rank} F\le 2e\lfloor r^2/4\rfloor+2
$$
by counting commuting upper differences in each linear projection as in [Rectangle §2](Rectangle.md).

The same strict inequality (44) holds for the product of two such actions on $Z\oplus Z$ with interchange allowed. Without interchange add the projection bounds, using zero for a trivial projection. With interchange the kernel of that permutation projects injectively on either factor since it commutes with an intertwining swap. Its rank is thus at most $2e\lfloor r^2/4\rfloor+2$. Adding one still gives less than $er^2$, the fixed codimension of the swap involution. By §3 we conclude (44) for every nontrivial elementary subgroup of $Y_0$ acting on $K$.

## 5. Sylow conclusion

Take $T\in\operatorname{Syl}_2(M_0)$ containing $P$ from [Unequal](Unequal.md). Thus $T\cap C_0=P_0$ by (40). Let $D\le T$ be elementary of rank at least $2m$. Its image $F$ in $Y_0$ has, say, rank $h$. The rank of $D\cap P_0$ is at most $2u+\dim C_K(F)$ since its projection to $P_0/K$ is totally singular by (43) and has rank at most $2u$. Therefore
$$
                 2d+2u\le h+2u+\dim C_K(F).
$$
By (44) this requires $F=1$. It follows from §3 that $K$ is the intersection of all elementary groups of rank at least $2m$ in $T$, hence characteristic in $T$. If $T$ were properly contained in a 2-group of $G$, normalizer growth would give a larger 2-group inside $M_0$, impossible. Thus
$$
                       T\in\operatorname{Syl}_2(G).           \tag{45}
$$

All module calculations here use elementary abelian sections of the original finite groups, direct sums of their bounded coordinate lists and the algebra of pairs over the original field. Fixed bases and equivariant sections can be chosen by the finite linear equations or the stabilizer procedure in §1. The only degree enlargement in the tensor calculations is by two. Rank counting in §4 uses finite upper matrix lists and successive dimensions at most $2fr^2$. In §5 the intersection is over subgroup masks of one finite table. These operations are bounded as in [Normalizer §11](Normalizer.md) and [Sections §7](Sections.md).

