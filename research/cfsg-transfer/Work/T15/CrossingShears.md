# T15.C. The shears of the common rectangle

Continue [Crossing §§1–7](Crossing.md). For $v\in\Delta\cap E$, the groups $K_v,R_v$ are transported by any element of $N_G(E)$ taking $v$ to another such member, by uniqueness of the component of the chosen type. Use coordinates $A=\operatorname{Hom}_k(k^l,k^s)$ with $2\le s\le l$ as in §5, transposing if the other rectangle occurs. This choice of coordinates does not require the duality to occur in $G$.

## 8. Two stabilizers give a displacement of rank one

At $d$ the group induced on $E$ contains the left and right special product $W_d$ acting on $A$, fixing $T$ pointwise. Use the block diagonal special groups of $M_d$ and lift their normalizing action by Sylow conjugacy in the preimage of $\bar E$ through $U_d$. At $a$ one gets the analogous $W_a$ fixing $T'$ pointwise. Each group preserves $A$ and acts trivially on $E/A$. The common fixed spaces of the two groups on $E$ are $T,T'$, respectively. They intersect trivially.

Let $D$ be the orbit of $d$ under $\langle W_d,W_a\rangle$. This orbit lies in $d+A$ and the sum of its vectors is zero by the common fixed-space assertion. Thus $|D|$ is even. Already $W_d$ is transitive on rank-one matrices, of which there are $(q^s-1)(q^l-1)/(q-1)$, an odd number. Every other orbit of nonzero matrices has even size. Indeed for rank $j\ge2$ the stabilizer of the image and kernel contains the left special group on the image, acting freely on the maps with that image and kernel, of even order. This proves that every $d+X_1$ with $X_1$ of rank one belongs to $D$.

Fix such $u=d+X_1$ and $g\in\langle W_d,W_a\rangle$ taking $d$ to $u$. The groups at $u$ are transported from those at $d$. In particular $R_u\cap E=T^g$ projects isomorphically onto $T$. The crossing $u,d$ is unmatched because $u\notin T$, and $u$ acts by a unipotent with parameter $X_1$ at $d$. By (17) and (19) the group $R_u\cap E$ has the form
$$
           \{v+\lambda_1(v)X_1:v\in T\}
$$
for an additive injection with $\lambda_1(d)=1$. Indeed its action is faithful since $R_u\cap R_d$ is odd.

## 9. Aligning the special products

We show that $W_u=W_d^g$ and $W_d$ have the same image on $A$. In the two-sided special group at $d$, the minimum nonzero binary rank of the difference of an involution from identity is $sf$. These differences have as images all the spaces of the form
$$
                 \{w\psi:w\in k^s\},\qquad k\psi\le (k^l)^*
                                                               \tag{23}
$$
for lines $k\psi$, and, only if $s=l$, also the analogous spaces $\{v\phi:\phi\in(k^l)^*\}$ for $kv\le k^s$. Indeed lift through the odd scalar kernel. For factor differences of ranks $i,j$ the tensor difference has rank $li+sj-2ij$ over $k$ by the two-block calculation of [Rectangle §4](Rectangle.md). If $i,j\ge1$ the rank is at least $s+l-2>s$, by monotonicity for $i\le s/2$, $j\le l/2$ and $l\ge3$. The minimum is realized just by a transvection in a single factor of dimension $l$.

Each of these minimum images is realized by such a transvection fixing $X_1$ and lying in the derived group of the stabilizer of $X_1$ in $W_d$. In the active tensor factor of dimension $l$ take a basis starting with the relevant vector of $X_1$. For the desired image line equal to that first line use $1+cE_{12}$. Otherwise take the line as the second basis vector and use $1+cE_{23}$. In both cases the parameter group consists of commutators with $\operatorname{diag}(1,b,b^{-1},1,\ldots)$ for any $b\ne0,1$, since $b^{-1}$ and $b^2$ are not one. The argument applies as written on the dual factor. Here $q\ge4$ matters.

This entire stabilizer fixes $u$ and preserves $A$. In the coordinates at $u$ it acts on $A$ through the semilinear projectivities normalizing the rectangle, allowing duality. Indeed lift each member into $H_u$ and use its induced automorphism of $M_u$. In the block description the actions are two-sided semilinear operations, allowing a transpose when the blocks have equal size. This follows by preserving the common image space, or its annihilator under duality. The quotient of this action group by two-sided **linear** actions is abelian, by the field and transpose projections. The linear group has odd index over the special product, by the two determinants. Thus each involution just produced by a commutator acts on $A$ in the special product at $u$. Its difference has rank $sf$, so its image is a member of (23) or the indicated second family in those coordinates. Equality of the total numbers of spaces proves equality of the families as sets at the two points.

An additive bijection preserving the two families together in the square case normalizes the special product by [Rectangle §4](Rectangle.md). With just (23) in the nonsquare case the same conclusion holds. Here are the details. In tensor notation the images of the spaces on a basis of the second factor must again use a basis, since they sum to all of $A$. Adjust that basis so the coordinate spaces are fixed. On them the first factor is transformed by additive bijections $\phi_i$. The spaces corresponding to $e_i+e_j$ show that $\phi_i,\phi_j$ are constant scalar multiples of one another by comparing their values on the same vector. After diagonal adjustment write $\phi$ for the common map. The spaces for $e_i+c e_j$ give $\phi(cw)=\sigma(c)\phi(w)$ with a fixed scalar for all $w$. Additivity and multiplication give a field automorphism $\sigma$. This is exactly a two-sided semilinear action. Applying the result to $g|_A$ proves the desired equality of the images on $A$.

## 10. The shear group

Choose in $W_d,W_u$ members inducing the same special operation on $A$ moving $X_1$. They fix respectively $T,T^g$ pointwise. Multiplying one by the inverse of the other gives a nonzero shear
$$
               v+B\longmapsto v+B+\lambda_1(v)Z
$$
for some $0\ne Z\in A$. Conjugation under $W_d$ and addition of the resulting shears give every $Z\in A$. In fact an additive subgroup invariant under the special product and containing a nonzero matrix contains a nonzero rank-one matrix by subtracting a suitable transvection translate. All rank-one matrices are conjugate and span $A$.

The shear with $Z=X$ takes $d$ to the original $a$ and must take $T$ to $T'$ by transport of $R_d$. Comparing with (15) gives $\lambda_1=\lambda$. This proves (16), and proves the rank-one version of (15) with two conjugate points. Every vector off $A$ is in $\Delta$ by applying these shears to $T^\#$, and $A$ contains no such vector by (14). Consequently $\mathcal N=\operatorname{Aut}_G(E)$ preserves $A$. A shear in $\mathcal N$ fixing $d$ preserves $T$ by transport and is thus the identity. All possible images of $d$ under shears have already been realized, proving that (16) is the full kernel on $A$ and $E/A$. This completes Theorem C.

## 11. The complement to the shears

The following further description will be useful. Every element of $\mathcal N$ is a shear times an element preserving $T$. Indeed adjust its image of $d$ into $T^\#$. At $e\in T^\#$ one has $E\cap R_e=E\cap R_d$ and $A\le K_e$ by (C1), using $E\le H_d\cap H_e$. Hence the adjusted element preserves $T$. Moreover the common identification of $M_d$ and $M_e$ by (C1) agrees on $A$, so the action on $A$ is again a two-sided semilinear operation $\beta$, with possible transpose. Write $\sigma$ for its field change. If the operation on $T$ is $\gamma$ then
$$
        \lambda(\gamma v)=c\,\lambda(v)^\sigma,\qquad
                c=\lambda(\gamma d)\in k^\times.                \tag{24}
$$
Indeed conjugate a shear (16) with $Z\ne0$ and compare it first at $d$ and then at arbitrary $v$. Thus the complement acts faithfully on $A$ up to an odd cyclic kernel. The two-sided special product fixing $T$ pointwise is normal in the complement. Its quotient has a normal subgroup of odd order and abelian quotient, by the two determinants, the scalar $c$, the field and transpose projections.

## 12. Bounds

Every group preceding $E$ is obtained by a mask on the original table of size $N$, followed by a coset list or an action by conjugation. The references to [T08.C](../T08/04-Singleton.md) retain its exact choices and uniformity conditions. Images of $\Delta$ and their intersections can be tested on at most $N$ elements and the subgroups at each point are found by the bounded mask searches of Part I. The rectangular spaces have cardinality at most $N$. Their field and binary dimensions, the field size and the natural dimension are at most $N$ by the rectangle itself. Transpose, semilinear, flag and fixed-basis calculations use coordinate lists of length at most $(4N+4)^4$ over fields of size at most $N^2$. Weight order, rank, Sylow and orbit counts involve bounded lists, with orbit closure inside $E$ in at most $N$ rounds and automorphisms of $E$ tested among at most $N^N$ maps. These arguments and those of [Rectangle §§2,4](Rectangle.md) are bounded inductions as in [I.1](../../OddOrder/01-arithmetic.tex). No outside subgroup classification or lifting of a quasisimple group through an odd kernel enters the argument.

