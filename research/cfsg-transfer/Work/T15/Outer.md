# T15.L+. Allowing outer elements in the involution centralizer

## 1. The input

Let $G$ be nonabelian simple, $t$ an involution, $H=C_G(t)$ and $X=H/O(H)$. Suppose
$$
 S\lhd X,\qquad S=\operatorname{PSL}_{2r}(q),\qquad
          q=2^f,\quad r\ge4,\qquad C_X(S)=\langle\bar t\rangle.       \tag{31}
$$
There is **no** odd-index assumption in (31). A supplied normal quasisimple component with this simple quotient and projected centralizer of 2-rank one suffices, by [Covers](Covers.md) and [Theorem R](Roots.md). We use an abelian 2-group as a transfer target, allowing orders larger than two.

**Theorem L+.** With $K_C(G)$ and $r\ge28$, (31) is impossible. No restriction on the graph and field commutator in $X$ is required.

This note gives the original-group argument. [Tensor](Tensor.md) gives the proper-section argument and addresses the two enlargements of the tensor factors. All numerical tests used there are those of [Sections §6](Sections.md).

## 2. Obtaining an inner displacement

The following step applies as well to $\operatorname{PSL}_n(q)$ for $n\ge7$. By [III.1](../../RankTwo/01-isolation.tex) take $u\ne t$ in $H\cap t^G$. If its action at $t$ is inner, then $\bar u$ belongs to $S\langle\bar t\rangle$. Otherwise write $\alpha$ for its outer involutory action on $S$. We claim there is $s\in S$ such that
$$
          \bar u^{-1}\bar u^s=x\ne1,\qquad
          x^2=1,\qquad x\in C_S(\alpha)^{(\infty)} .             \tag{32}
$$
Here the commutator belongs to $S$ by normality.

* For a field involution without duality use the fixed basis from [Roots §4](Roots.md) and $s=1+cE_{12}$ with $c+c^\sigma=1$. The displacement is a transvection in the perfect subfield special group.
* For a duality with nontrivial field change use a hyperbolic pair for the Hermitian form of [Linear §3](../../HighRank/balance/Linear.md). In an adapted basis, inverse adjoint carries the upper root $1+cE_{12}$ on this pair to $1+c^\sigma E_{12}$. Again use trace one. The transvection is in the perfect residual by [Internal §6](Internal.md).
* For a linear duality use the nonsingular symmetric form there. Its alternating case, and the perpendicular symplectic complement to the distinguished vector or to a plane through it in the nonalternating case, have at least three hyperbolic pairs. On two such pairs use $s=1+E_{12}$ in the positive coordinates. The adjoint inverse gives $1+E_{-2,-1}$ on the paired negatives. Their product is a nonidentity involution in a perfect special group on the positive coordinates with inverse transpose on the negatives.

These are all possibilities since the diagonal quotient has odd order. Let $K_t$ be the canonical lift of $S$ and lift $x$ to an involution $v$ of $C_{K_t}(u)^{(\infty)}$. The projection is onto the indicated perfect residual by odd fibers and the kernel is odd. Then $uv$ is conjugate to $u$ by (32) and Sylow conjugacy through the odd kernel at $t$. But $C_{K_t}(u)^{(\infty)}$ is perfect inside $H_u$ and the quotient of $X_u$ by its normal $S_u$ is soluble by (31) and the linear automorphism description. Thus $v$ projects into $S_u$. Transporting $u$ to $t$ gives a distinct commuting conjugate in the preimage of $\langle\bar t\rangle\times S$. This proves the needed inner displacement without an assumption that all commuting conjugates act by inner automorphisms.

## 3. A square rectangle with a moving stabilizer

Use $A$, $E=\langle t\rangle\oplus A$ and $d=fr^2$ of [Rectangle §§2–3](Rectangle.md), lifting via the odd kernel. Every elementary subgroup of $X$ has rank at most $d+1$. At equality it contains $\bar t$ and maps onto a rectangle in $S$ in the action on $S$, by [Crossing §5](Crossing.md). The latter proof also works over $q=2$ in this range. There is then just the outer duality projection at two, and the difference between $r^2$ and the symplectic bound there is at least three at $r\ge4$. In particular every elementary group of order $2^{d+1}$ in $H$ is conjugate to $E$ inside $H$, by the unique square shape and odd lifting. The centralizer of $E$ is $E\times I$ with $I\le O(H)$ odd by the double-sided matrix-unit test in [Crossing §7](Crossing.md).

The inner displacement in §2 can be conjugated into $E$ by [Rectangle §2](Rectangle.md). Moreover $E\cap t^G$ is a single orbit of $\mathcal N=\operatorname{Aut}_G(E)$, by the equality just established at every conjugate of $t$. Its stabilizer at $t$ acts faithfully on $A$ as a subgroup $W$ of the two-sided semilinear group with possible transpose, containing the special product $W_*$. It preserves $A$ by the normality of $S$. As in [Rectangle §3](Rectangle.md), the sum of the orbit is zero and the odd rank-one orbit forces $t+X_1\in t^G$ for every rank-one $X_1$. The parity argument only needs the special product as in [CrossingShears §8](CrossingShears.md).

At $u=t+X_1$ transport the hyperplane $A$ by an element taking $t$ to $u$ in $\mathcal N$, obtaining $A_u$. To see $A=A_u$, realize all minimum images (5) by transvections in the special product fixing $X_1$ and belonging to the derived group of that stabilizer, as in [CrossingShears §9](CrossingShears.md). Over $q=2$ the same commutator assertion follows using a fourth coordinate. Start a basis of the active factor with the relevant vector of $X_1$, then realize the desired image line by $E_{12}$ or $E_{23}$ as there. Use the commutator of the two roots with the fourth index as intermediate. Both fix the first basis vector. At $u$ these transvections thus act on $A_u$ in the special product, by the field and transpose projections and the odd linear determinant quotient. Their differences on $E$ have image in $A_u$, and those images span $A$. Hence the two hyperplanes coincide. The equal rank and count arguments of [Rectangle §4](Rectangle.md) now identify the two tensor families, align the two special products and give all shears.

As there, a second hyperplane under $\mathcal N$ would give an involution in $W$ with difference of binary rank one. This is impossible also with outer operations. A semilinear involution with nonidentity field change has fixed dimension at most $d/2$ by the independence argument of Crossing §5. A linear operation with transpose is $B\mapsto gB^{\mathsf T}h$ with $gh^{\mathsf T}=cI$ and $g^{\mathsf T}h=c^{-1}I$ by squaring, hence $c=1$ in characteristic two. After replacing $B$ by $gB_0$ the action is transpose, of difference rank $fr(r-1)/2$. A two-sided linear involution lifts to the special groups by odd determinant index and odd scalar kernel, so [Rectangle §4](Rectangle.md) applies. We have proved
$$
           \mathcal N=A\rtimes W,\qquad E\cap t^G=t+A.          \tag{33}
$$

## 4. The elementary lift and its proper normalizer

Take the Sylow lift $Q$ of the preimage of the shears, containing $E$, as in [Rectangle §5](Rectangle.md). The construction there of the special-invariant complement in $Q/A$ works with $W_*$ and gives a unique such complement. It is invariant under $W$ since $W_*$ is normal there, even if the individual factors are exchanged. The same bilinear and square calculations give $Q=V\rtimes\langle t\rangle$ with $V$ abelian and $C_V(t)=A=[V,t]$, $|V|=2^{2d}$. The action of $W_*$ on $V$ is an actual action. Indeed choose representatives in $H$ projecting to $S$, and adjust to normalize $Q$ by $I$. The kernel on $E$ for these lifts lies in $A\times I$ and centralizes $Q$ whenever it normalizes $Q$. Thus the modulo-four determinant obstruction of [Normalizer §6](Normalizer.md) applies using $W_*$ alone, with no need for a sign in order to construct the action. Consequently $V$ is elementary.

Put $M=N_G(V)<G$, $C=C_G(V)$, $Y=M/C$, $\tau=tC$. By the arguments of [Normalizer §7](Normalizer.md) up to but excluding the sign, $C=V\times O(C)$, the centralizer $C_Y(\tau)$ is the image of $M\cap H$, and there is an exact sequence
$$
        1\longrightarrow\langle\tau\rangle
          \longrightarrow C_Y(\tau)\longrightarrow W
          \longrightarrow1 .                                  \tag{34}
$$
In particular $W_*$ has a lifted isomorphic copy in $C_Y(\tau)$ by the preceding paragraph. It is normal there as the derived group of its preimage, and the two perfect special images are preserved or interchanged. On $A$ and $V/A$ their actions are the same tensor representation, via $\tau-1$. The sequence (34) is not assumed split.

The fusion calculation [Normalizer §8](Normalizer.md) uses only the elementary bound and equality case proved in §3, (33) and the unique elementary group of order $2^{2d}$ in $Q$. It gives $M\cap t^G=t^M$. The ambient Sylow argument of [Normalizer §§9–10](Normalizer.md) requires only the kernel and modules in (34) and the quadratic action bound for the enlarged $W$. Here is the bound. If a nontrivial quadratic elementary subgroup $F\le W$ has no field or transpose part it is contained in $W_*$ and (10) there applies. Otherwise its intersection with $W_*$ has rank at most $f\lfloor r^2/4\rfloor$, by the one-factor or common scalar estimates of §9 there. The quotient has rank at most two and at most one when $f=1$. A field element or a transpose as in §3 gives fixed codimension at least $fr(r-1)/2$. For $r\ge4$,
$$
        f\lfloor r^2/4\rfloor+\min(f,2)<fr(r-1)/2 ,
$$
starting with $4f+\min(f,2)<6f$. Thus the strict bound holds. In applying the argument with $F_0$ of Normalizer §10 the projection from (34) is injective on $F_0$ whenever it misses $\tau$, and induces the same operation on both spaces. Hence any Sylow subgroup of $M$ containing $Q$ is Sylow in $G$.

There can be no homomorphism of $Y$ to an abelian 2-group nonzero at $\tau$. Inflate one to $M$ and transfer to $G$. Every fixed coset has the same nonzero involutory contribution by fusion control, the number of fixed cosets is odd, and two-cycles contribute zero. This contradicts perfectness.

## 5. Noncommuting conjugates inside one Sylow group

We claim $\tau O(Y)$ is **not central** in $Y/O(Y)$. Suppose otherwise, and take a Sylow 2-subgroup $P$ of $M$ containing $Q$. By §4 this is Sylow in $G$ and $t^G\cap P\subseteq t^M$. Thus for $b\in t^G\cap P$ its image and that of $t$ coincide in $Y/O(Y)$. The kernel in $P$ of this projection is $P\cap C=V$, since $O(Y)$ is odd. Consequently $b\in tV$, and squaring gives $b\in tA$ by $C_V(t)=A$. In particular all the members of $t^G$ in $P$ commute with one another.

On the other hand choose the two noncommuting involutions $1+E_{12},1+E_{23}$ in one upper unitriangular group of $S$. Lift the group together with $\bar t$ to a 2-group in $H$ through the odd kernel, containing $t$ by centrality. Write $x,y$ for the two lifted involutions. Then $tx,ty$ are conjugate to $t$ by (33). Indeed each projected transvection belongs to a rectangle of shape $r,r$, and lifting that rectangle with $\bar t$ can be done containing the corresponding involution by Sylow conjugacy. Yet $tx,ty$ do not commute. Conjugating this 2-group into $P$ contradicts the preceding paragraph and proves the claim.

In particular this obstruction does not require a homomorphism detecting $\bar t$ on $X$ itself, which would have needed attention to the graph and field commutator. The proper-section argument in [Tensor](Tensor.md) now finishes the proof.

