# Common fusion for the semidihedral and wreathed cases of B3

This note concerns the two remaining non-dihedral Sylow shapes in [B3 §5](../../B3/B3.md) after the unitary group of order 64 has been treated. It uses [the isolated-involution theorem](../../B3/ZStar.md). No hypothesis on odd-order groups, the catalogue on proper sections, or a smaller simple recognition theorem is needed here. A subsequent use of dihedral recognition will be on a specified section of a proper subgroup.

We work from the presentations defining the [source shapes](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/StatedDefs.lean). For comparison see [wreathed fusion in Axiom](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/Wreathed/Fusion.lean) and the [recognition interface](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/RankTwoShapes/IsomorphismTypes.lean).

Let $G$ be nonabelian simple and $S\in\mathrm{Syl}_2(G)$. Write $m=2^a\ge4$ and $x^g=g^{-1}xg$. The two cases have these presentations, where the orders and indicated semidirect products are part of the data.

* In case SD, $S=\langle x\rangle\rtimes\langle y\rangle$ with $|x|=2m$, $|y|=2$ and $x^y=x^{m-1}$. Put $z=x^m$ and $Z=\langle z\rangle$.
* In case W, $S=B\rtimes\langle t\rangle$ with $B=\langle a_1\rangle\times\langle a_2\rangle\cong C_m^2$, $|t|=2$ and $a_1^t=a_2$. Put $d=a_1 a_2$, $Z=\langle d\rangle$, $z=d^{m/2}$, $u=a_1^{m/2}$.

In both cases $Z=Z(S)$ has unique involution $z$. We prove that all involutions of $G$ are conjugate. Put
$$
H=C_G(z),\qquad O=O_{2'}(H),\qquad \widehat H=H/O .
$$
Identifying $S$ with its injective image, we prove
$$
Z(\widehat H)=Z,\qquad J=\widehat H/Z\text{ has trivial odd core and Sylow subgroup }D_{2m},
\tag{L1}
$$
where $D_b$ denotes the dihedral group of order $b$, including the four-group at $b=4$. We determine both involution classes of $J$.

## 1. Which normalizers can contribute?

For any finite group $X$ with Sylow subgroup $S$ at two, a map between two subgroups of $S$ given by conjugation in $X$ can be obtained by composing restrictions of conjugations in $S$ and automorphisms induced by $N_X(P)$ at subgroups $P\le S$ satisfying
$$
 C_S(P)\le P,\qquad
 N_S(P)\in\mathrm{Syl}_2(N_X(P)),\qquad
 |\mathrm{Aut}_X(P)|\text{ has a nontrivial odd factor}.
\tag{1}
$$
Here $\mathrm{Aut}_X(P)=N_X(P)/C_X(P)$. We include a finite proof.

Induct downwards by subgroup size, processing a whole $X$-conjugacy class at once. Choose $P$ in the class with $N_S(P)$ Sylow in $N_X(P)$, by taking a Sylow of the normalizer, which contains the normal 2-subgroup, and moving it into $S$. Any transporter $g$ from a member $A\le S$ to $P$ can be adjusted on the right by $v\in N_X(P)$ so that $N_S(A)^{gv}\le N_S(P)$ by Sylow conjugacy. For $A<S$ this extends the adjusted map to a strictly larger domain. Thus by induction only automorphisms of $P$ remain to be handled. At the base $A=S$ we have just such automorphisms. Composing with an inverse transporter gives the general map between members inside $S$.

If $\mathrm{Aut}_X(P)$ is a 2-group then all these automorphisms are induced by $N_S(P)$ by the Sylow property. Otherwise suppose $C_S(P)\not\le P$. It is Sylow in $C_X(P)$ by normality in $N_X(P)$ of this centralizer. After adjustment by $C_X(P)$ every normalizer element normalizes $C_S(P)$ as well and acts unchanged on $P$. This extends its action to the larger subgroup $P C_S(P)$, again covered by induction. The only remaining normalizers are (1).

We also record that any two $X$-conjugate members of $Z$ are equal in our two cases. A transporter between them can be adjusted by the centralizer of its target to normalize $S$, since $S$ and its conjugate are Sylows in that centralizer. The action of $N_X(S)$ on $Z$ has odd order and $\mathrm{Aut}(Z)$ is a 2-group.

## 2. Case SD

Every subgroup in (1) is conjugate in $S$ to one of
$$
E=\langle z,y\rangle\cong C_2^2,\qquad V=\langle x^{m/2},x y\rangle\cong Q_8 .
\tag{2}
$$
Indeed $S$ itself has 2-group automorphism group. Its cyclic subgroup of order $2m$ is characteristic since all elements outside have order two or four. Restriction to it has 2-group image, and automorphisms in the kernel send $y$ to $x^i y$ with even $i$, giving an embedding of the kernel in the cyclic subgroup of rotations. Cyclic subgroups also have 2-group automorphism groups. Every proper noncyclic candidate is of the form
$$
\langle x^{2^j},x^i y\rangle,\qquad j\ge1 .
$$
The second generator inverts the first, and its square is $z^i$. If the rotations have order at least eight then they are characteristic by the same order argument and the automorphism group is a 2-group. For rotations of order four, the dihedral possibility still has characteristic rotation group and 2-group automorphism group. The quaternion possibility has $i$ odd. For rotations of order two the noncyclic option has $i$ even and gives a four-group. Conjugation by $x$ changes $i$ by $m-2$ modulo $2m$, whose gcd with $2m$ is two. This proves (2).

The automorphisms of $E$ induced by $S$ have order two, interchanging $y,zy$ by conjugation with $x^{m/2}$. The automorphisms of $V$ induced by $S$ have order eight. In fact $N_S(V)=\langle x^{m/4},xy\rangle$ has order sixteen and $C_S(V)=Z$. The normalizer formula follows because a rotation $x^k$ normalizes $V$ exactly when $(m-2)k$ is a multiple of $m/2$. On the three cyclic subgroups of order four the image contains a transposition and the kernel is the four inner automorphisms. The full automorphism group of $Q_8$ induces every permutation of these three cyclic subgroups by arbitrary choices of generators from two different ones, and has order 24.

Both normalizers in (2) must induce their full automorphism groups in $G$. If the first had no odd part in its action then every fusion step would fix $z$ whenever it is in the domain, since automorphisms of $V$ fix its unique involution. This contradicts [ZStar](../../B3/ZStar.md) for the nonabelian simple group. Hence $\mathrm{Aut}_G(E)=S_3$. If the second had no odd part then it contributes no additional steps by §1. The homomorphism $S\to C_2$ sending $x$ to the nonidentity element and $y$ to one vanishes on $E$ and its conjugates. It would therefore be constant under all fusion between elements of $S$. Transfer to this quotient would restrict to the odd index power of that homomorphism on $S$, by the cycle calculation of [B2 transfer §3](../transfer.md). This contradicts simplicity. Thus $\mathrm{Aut}_G(V)$ has order 24. In particular the two involution classes inside $S$, represented by $z,y$, are fused in $G$.

## 3. Case W

Here the subgroups of (1) are conjugate in $S$ to one of
$$
B,\qquad V=\langle Z,u,t\rangle .
\tag{3}
$$
An abelian candidate inside $B$ must contain $B$ by the centralizer condition. The centralizer in $S$ of any $b t$, $b\in B$, is $\langle Z,b t\rangle$. Indeed only diagonal base elements commute with $b t$, and the product of any two commuting outside elements lies in the base. This centralizer is abelian of order $2m$. Thus an abelian candidate outside the base equals such a centralizer. If $(b t)^2$ generates $Z$ it is cyclic. Otherwise multiply $b t$ by a diagonal element to get an involution, so the centralizer is $C_m\times C_2$. Its automorphism group is a 2-group. On the quotient by squares the line coming from elements of order dividing two is characteristic. The kernel of the action has 2-power order, as can be seen by choosing for the order-$m$ generator any lift of its image modulo squares and for the second generator either itself or itself times $z$. All these choices in the kernel generate by successive squaring, so they count the kernel exactly.

The centralizer in $S$ of a nonabelian subgroup $P$ is $Z$. Indeed any centralizing element outside $B$ would put $P$ into its abelian centralizer, while a member of $B$ commuting with an outside element belongs to $Z$. Thus (1) forces $Z\le P$ and $Z(P)=Z$. The quotient $S/Z$ is dihedral of order $2m$, generated by $a_1 Z,t Z$. The kernel of the action of $\mathrm{Aut}(P)$ on $P/Z$ and $Z$ embeds into $\mathrm{Hom}(P/Z,Z)$ by the central differences. Accordingly an odd automorphism requires that $P/Z$ be a four-group, since larger dihedral groups and cyclic groups have 2-group automorphism groups.

The four-group contains the central rotation $u Z$ and a reflection $a_1^i t Z$. For odd $i$ the lifts of both reflection cosets all have order $2m$ by squaring, whereas all lifts of $u Z$ have order at most $m$. Therefore the rotation is preserved by every induced automorphism, excluding an odd factor. For even $i$ conjugation by a suitable power of $a_1$ gives precisely the subgroup $V$ of (3).

The action of $N_G(B)$ embeds modulo its centralizer into the invertible matrices over $\mathbf Z/m$ on the two cyclic factors. Reduction modulo two has 2-group kernel by counting the matrices congruent to the identity. The Sylow 2-subgroup of the induced action has order two since $S\le N_G(B)$ and $C_S(B)=B$. Its swap already acts nontrivially modulo two, so the kernel is trivial. The image is either the swap group or $S_3$.

The subgroup $V$ has $V/Z$ a four-group. Every $G$-induced automorphism of $V$ fixes $Z$ pointwise by §1, so the kernel on $V/Z$ has order at most four by the central differences, and already contains the four inner automorphisms. The induced permutation of the three nonidentity elements of $V/Z$ contains a transposition by conjugation with $a_1^{m/4}$. In particular the action is either the one induced by $S$ or the full order-24 group of automorphisms fixing $Z$ pointwise.

As in §2, absence of odd automorphisms at the base $B$ would make $z$ isolated under fusion, contrary to [ZStar](../../B3/ZStar.md). Absence at $V$ would make the nonzero homomorphism $S\to S/B$ invariant under all fusion, contrary to transfer. Thus both actions are full. The first fuses the three involutions $z,u,uz$ in $B$ since the action on elements killed by two is the reduction modulo two. The second fuses $u$ to $t$ since all the nonzero cosets of $V/Z$ are permuted transitively and the two involutions in $tZ$ are interchanged by $u$. Every outside involution is $a_1^i a_2^{-i} t$, conjugate to $t$ in $S$. This proves the single involution class.

## 4. Center and quotient of the involution centralizer

Apply the argument of §1 again with $X=H=C_G(z)$. In case W the induced action on $B$ inside $H$ fixes $z$, so is just the swap group. The only remaining possible odd automorphisms are at $V$, and these fix $Z$ pointwise. In case SD this last assertion holds directly since $Z=\langle z\rangle$. Thus every element of $Z$ is isolated under $H$-conjugation into $S$.

This property persists in $\widehat H=H/O$. In fact an element of $Z$ carried into $S O$ can be moved into $S$ by further conjugation by a member of $O$, by Sylow conjugacy in $SO$ and $SO=OS$. We explain why the whole cyclic group $Z$ becomes central in $\widehat H$. Its involution is already central. After dividing by any already central subgroup $Z_0\le Z$, the quotient still has trivial odd core. Indeed the preimage of a normal odd-order subgroup has central Sylow subgroup $Z_0$ at two. Transfer to it maps onto it by the odd-index power calculation, giving a characteristic odd-order normal complement, which must be trivial since $\widehat H$ has trivial odd core. The isolation property persists after this central quotient since $Z_0\le S$. Thus the next involution of $Z/Z_0$ is central by [ZStar](../../B3/ZStar.md). Iteration proves centrality of $Z$. The center has no odd part and lies in $Z(S)$, hence is exactly $Z$.

This proves (L1). In $J$, write $D=S/Z=\langle R,T\rangle$ with $R$ of order $m$ and $T$ a reflection chosen as follows.

| Case | $R$ | $T$ | Four-group $V/Z$ |
|---|---|---|---|
| SD | $xZ$ | $xyZ$ | $\langle R^{m/2},T\rangle$ |
| W | $a_1 Z$ | $tZ$ | $\langle R^{m/2},T\rangle$ |

The normalizer actions at $V$ of §§2–3 lie in $H$ and induce $S_3$ on $V/Z$ in $J$. Thus the three involutions of $V/Z$ and all even-power reflections $R^{2i}T$ are conjugate in $J$. All other involutions of $D$ are conjugate to $RT$ in $D$. The two classes are distinct even in $J$. In SD, all lifts of the first kind to $\widehat H$ have order four while lifts of $RT$ have order two. In W, the first kind have lifts of order at most $m$, and all lifts of $RT$ have order $2m$. This uses only multiplication in $S$, as $Z$ is the entire kernel. This determines both involution classes in $J$.

## 5. Arithmetic

The transport induction in §1 works over subgroup masks of a single Sylow, with all normalizer and centralizer choices made in the input table. The test on automorphisms uses permutations of at most $|G|$ labels. The two cyclic-coordinate calculations use arithmetic modulo at most $|G|$, and the passage to $\widehat H$ uses odd normal subgroups of a fixed proper subgroup. The isolated-involution lemma is used on quotients taken by preimage inside that same subgroup. Equation (L1) and the fusion conclusions therefore have bounded calculations in the sense of v2, allowing the usual existential induction on traces.
