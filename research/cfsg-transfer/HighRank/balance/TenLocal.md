# The order-240 subgroup at a singular vector

Use the hypotheses of [TenKernel](../standard/TenKernel.md) at index 9. This note proves a local enlargement from the explicit finite-image calculation at that index. It **does not** use the named table calculations of [Ten](Ten.md) or a known shape for an involution centralizer in a large sporadic group.

## 1. The finite input at index 9

Here $S$ is the image identified by a simple input with its full certificate at index 9 in [SmallImages](SmallImages.md). We use the conditional existence of an outer automorphism when referring to outer elements. The order, the two involution centralizer orders $7680,2880$, and the bound two on the outer group are already proved there. The following additional facts are recorded with their direct checks in §6.

**H1.** An involution of the first class has 152 square roots and one of the second has none. Every element of order three commuting with an involution has centralizer order strictly less than 720 in $S$.

Suppose $\tau$ is an outer involution fixing a subgroup $S_8$ pointwise. For a single three-cycle $h$ there, $C_S(h)$ contains the subgroup $C_3\times S_5$ of order 360 on the letters. It equals this subgroup by H1. In particular $C_S(A_8)=1$, since the centralizer of $A_8$ in $S_8$ is trivial.

If $C_S(\tau)=S_8$ exactly, the following two comparisons are useful.

* A transposition $b$ has centralizer of order 1440 on the letters, so its centralizer in $S$ has order 2880. Moreover $\tau b$ is conjugate to $\tau$ by an element of $C_S(b)$. Indeed $C_{S_8}(b)$ is of index two and fixed pointwise by $\tau$. For $g$ outside it in $C_S(b)$, $g^{-1}g^\tau$ belongs to its centre and is nonidentity, hence is $b$.
* A double $a$ is a square in $A_8$, by multiplying a four-cycle by a disjoint transposition. Thus $|C_S(a)|=7680$. Here $\tau a$ **cannot** be conjugate to $\tau$ in $\operatorname{Aut}(S)$. Choose a three-cycle $h$ off the double. Since the full $C_S(h)$ was computed above, $C_S(h)\cap C_S(\tau a)$ has order $3\cdot8=24$. But in $S_8$ an element of order three has centralizer order 360 or 36.

For the rest of §1, $a$ is any involution with centralizer $J=C_S(a)$ of order 7680. Let $J^*=C_{\operatorname{Aut}(S)}(a)$ and identify $S$ with the inner automorphisms.

**H2.** Suppose an outer automorphism exists. If $M\le J^*$ contains $\langle a\rangle$ and $M/\langle a\rangle$ is elementary abelian of order 64, then
$$
 \begin{gathered}
 D_0=M\cap J\triangleleft J,\qquad |D_0|=64,\qquad
           J/D_0\cong S_5,\qquad Z(D_0)=\langle v\rangle,\quad v^2=a,\\
 M=\{g\in J^*:[D_0,g]\le\langle a\rangle\}
       \triangleleft J^*,\qquad J^*/M\cong S_5.             \tag{1}
 \end{gathered}
$$
In particular the kernel of the action of $J^*$ on $M/\langle a\rangle$ equals $M$, and $D_0$ has 2-rank at most three.

Here are the small finite facts used for (1). In one Sylow subgroup of $J/\langle a\rangle$, the maximal elementary abelian subgroups have orders 16 four times and 32 twice. Write $D_0,D_1$ for the full preimages in $J$ of the two largest ones, with $D_0$ the unique one normal in $J$. Both have cyclic centre of order four. The five $J$-conjugates of $D_1$ afford the full $S_5$ action with kernel $D_0$. The numbers of elements of $J^*$ centralizing $D_i/\langle a\rangle$ pointwise are

| Subgroup | In $J$ | Outside $J$ |
| --- | ---: | ---: |
| $D_0$ | 64 | 64 |
| $D_1$ | 64 | 0 |

Since $[J^*:J]\le2$, it follows first that $M\cap J$ must be a conjugate of one of the two large groups, then that it must be $D_0$. This group is unique as a normal subgroup of that kind, so is invariant under $J^*$. The counts give the displayed equality and normality of $M$. Since $J^*=JM$, its quotient by $M$ has the asserted description. To see the rank bound, the commutator pairing on $D_0/Z(D_0)$ with values in $\langle a\rangle$ is alternating and nonsingular by the definition of the centre. The space has binary dimension four. An elementary subgroup projects to a totally isotropic space of dimension at most two and meets the cyclic centre in order at most two.

## 2. Hypotheses and conclusion of the enlargement

Use the following notation in the ambient group $G$.

1. Let $p_1,p_2,p_3$ be disjoint pair flips on six of the ten letters, with the lifts and splitting in [TenOuter](../standard/TenOuter.md). Let $Q$ be the regular four on the four spare letters. Write
$$
 E=\langle t,p_1,p_2,p_3,Q\rangle,\quad
 z=t p_3,\qquad a=p_1p_2,\qquad u=za,\qquad W=\langle u,z\rangle.
$$
Thus $a$ belongs to the actual $A=A_8$ on the eight letters off $p_3$. The actual $A$ and $Q$ are important here.
2. Take $K=C_G(z)$, $I=O(K)$, $Y=K/I$. Assume [TK](../standard/TenKernel.md#1-result-and-remaining-inputs) after relabelling $p_3$ as its spare pair flip. In particular $Y$ contains a perfect normal $D$ with $D/Z(D)=S$ as in §1, and the action map $\pi:Y\to\operatorname{Aut}(S)$ has kernel $F=C_Y(D)$ of order at most four and image containing $S$. We have $C_F(t)=\langle z\rangle$ and $t$ induces $\tau$ with $C_S(\tau)=S_8$ on the specified letters. The action of $A$ gives its actual $A_8$. We also use the interchange $t\leftrightarrow tz$ centralizing $A$ in TO.
3. Suppose the mixed elementary group $E$ has supplied an actual extraspecial subgroup $R$ of order $2^9$ with centre $\langle u\rangle$, containing $z,Q$ and normalized by $t$ and $C_A(a)$. For the last sentence of Theorem H assume additionally that $t$ has displacement rank four on $R/\langle u\rangle$. In this application $C_A(a)$ normalizes $E$ since its actions are in the dihedral group preserving the two moved pairs and in the symmetric group on the four spare letters. We use $R$ itself, after any required lifting. The existence of this subgroup is a separate hypothesis.

Let $\mathcal V=R/\langle u\rangle$, with alternating form given by commutators and quadratic form given by squares in the group of order two. Write $s$ for the image of $z$ in $\mathcal V$. It is nonzero and singular.

**Theorem H.** Under these hypotheses $N_G(R)$ induces on $\mathcal V$ a group whose stabilizer of $s$ contains a subgroup of order 240. It contains the actions of $t$ and $C_A(a)$. Its quotient acting on $s^\perp/\langle s\rangle$ is $S_5$, and the kernel of order two has a nonidentity element $f$ with
$$
        f(x)= x+(x,\tilde v)s\quad(x\in s^\perp),
            \qquad q(\tilde v)=1,\qquad
        [\mathcal V,f]=\langle s,\tilde v\rangle .             \tag{2}
$$
Here $\tilde v$ represents the image of $v$ of (1) under the identification below. The subgroup of order 240 is a direct product $C_2\times S_5$. The image of $t$ in the $S_5$ quotient is a transposition.

## 3. The two kernels and the two extraspecial groups

First $F$ has order four. Indeed the interchange centralizing $A$ maps into $C_{\operatorname{Aut}(S)}(A)=\langle\tau\rangle$ by H1 and the outer bound. Multiplying by $t$ if necessary gives an element of $F$ sending $t$ to $tz$. Hence $F$ exceeds $C_F(t)$ and the assertion follows. In particular $F$ is abelian, and inner elements of $Y/F$ act trivially on $F$ since they have representatives in $D$. Outer elements have the action of $t$ on $F$, with
$$
                    [F,t]=C_F(t)=\langle z\rangle .           \tag{3}
$$
The commutator equality follows also by taking the image and kernel of the displacement map on the abelian group of order four.

Set $C=C_G(W)$. Its image in $Y$ is $C_Y(u)$ by lifting a centralizing element over the odd kernel $I$. Explicitly two involutions in the same coset of $I$ are conjugate by $I$, by Sylow conjugacy in the preimage of their common subgroup of order two. Thus the kernel of this map is $C_I(u)$. Write
$$
                        B=C_R(z).
$$
It has order 256 and centre $W$. Indeed in the symplectic space $\mathcal V$ it corresponds to the perpendicular hyperplane of $s$, with radical $\langle s\rangle$. Also $B'=\langle u\rangle$. Since $B$ is a 2-group the map into $Y$ is injective on $B$. We retain the same notation for it and its image.

Now $\pi(u)=a$ and $\pi(z)=1$, using the eight-letter notation also in $S$. Therefore
$$
                   B\cap F=\langle z\rangle .
$$
In fact commutators of $B\cap F$ with $B$ lie in $\langle u\rangle\cap F=1$, so this intersection lies in $W$. The group $M=\pi(B)$ is extraspecial of order 128 with centre $\langle a\rangle$, and
$$
             B/W=s^\perp/\langle s\rangle
                        \ \cong\ M/\langle a\rangle .           \tag{4}
$$
The first statement follows by taking $B/\langle z\rangle$ and using the same commutator pairing. Consequently H2 applies. In particular $M$ is normal in $J^*$ and its pointwise centralizer modulo $\langle a\rangle$ in $J^*$ is $M$ itself.

It follows that $C_I(u)=O(C)$. Indeed $F\le C_Y(u)$ by $u=za$ with $a\in D$. The image $\pi(C_Y(u))$ lies in $J^*$ and contains $M$. Any odd normal subgroup of this image centralizes $M$, thus is contained in $M$ by (1), and is trivial. The kernel $F$ is a 2-group, which proves the assertion. Set $O=O(C)$ and identify
$$
                         \bar C=C/O=C_Y(u).
$$
This identification will let us take conjugates by members of $N_G(W)$ even when they exchange $z$ and $zu$. Such members normalize $O$ since they normalize $C$. We never assume they normalize $I$.

## 4. Why the full pointwise centralizer preserves the lift modulo odd order

We first bound the index in $\bar C$ of $N=N_{\bar C}(B)$. The group $BF=\pi^{-1}(M)$ is normal in $\bar C$. For each $\bar C$-conjugate $B_1$ of $B$, compare the two lifts in $B,B_1$ of a member $m\in M$. Their difference in $F/\langle z\rangle$ is well-defined and a homomorphism on $M$, since this kernel is central in $BF/\langle z\rangle$ by (3). It vanishes on $D_0=M\cap J$. Indeed fix $m$ inner and $n\in M$ outer. The commutators of their lifts in both groups lie in $\langle u\rangle$ and have identical projections, so are equal. Changing the lift of $m$ by a member of $F-\langle z\rangle$ changes this commutator by $z$ according to (3). Changing the lift of $n$ has no effect because $m$ is inner and $F$ is abelian. This proves vanishing. Hence there are at most two choices of $B_1$ and
$$
                       [\bar C:N]\le2.                         \tag{5}
$$
Also $F\le N$ by (3).

Let $L_0=\pi^{-1}(J)$ in $Y$. It is the preimage of $J$ in $DF$, so every element of $L_0$ centralizes $F$. The displacement on $u$ by $L_0$ lies in $F$, hence is a homomorphism. In particular $\bar C$ contains $L_0'$ and its projection contains $J'$. By (5) the image of $N$ on (4) contains the derived group of $A_5$, which is $A_5$.

It also contains an odd permutation. Indeed $C_A(a)$ has order 96 and acts on $Q$ as the full $S_3$, with parity corrected on the four moved letters. Its action on $Q$ is detected in (4), since $Q\cap W=1$. Its image in $S_5$ therefore has an $S_3$ quotient. The kernel of the map from $C_A(a)$ into that $S_5$ is its intersection with $D_0$ and has order at least eight, from $a$ and $Q$. This kernel is a normal 2-subgroup and thus lies in the product of the regular fours on the two supports. To see this, the projection onto the four spare letters is normal in $S_4$ and lies in its regular four. The action on the moved letters is then even and lies in the even part of the dihedral centralizer there, again a regular four. Hence the kernel is elementary, of order at most eight by the rank bound in H2. The action in question has order exactly twelve. A subgroup of $A_5$ of order twelve is a point stabilizer, since it is intransitive and the orbit partition $3+2$ would give order at most six. Such an $A_4$ has no $S_3$ quotient. This proves the claim.

As a result the image of $N$ on (4) is $S_5$. Its kernel is $BF$, since $N$ contains $B,F$ and the kernel in $J^*$ is $M$. The same upper bound holds for $\bar C$ in the conjugation action on $M/\langle a\rangle$. We conclude that $N=\bar C$ and
$$
               |\bar C|=120\cdot512=61440.                    \tag{6}
$$
This proves normality of $B$ in the quotient. In particular it does not require that an arbitrary lift of every element of $C_Y(u)$ normalize the original subgroup $B$.

## 5. Recovering the whole extraspecial subgroup

In $N_G(W)/O$ keep the name $R$ for its isomorphic image, since $R$ normalizes $W$ by its central commutator law. Choose $d\in R-B$. It interchanges $z,zu$ and normalizes $B$. For any $c\in\bar C$ we have
$$
                  d^{-1}d^c\in\bar C
$$
because the action on $W$ cancels. Both $d$ and $d^c$ centralize $B/\langle u\rangle$, the latter by §4 and centralization of $u$ by $c$. But the kernel on $B/\langle u\rangle$ in $\bar C$ is exactly $B$. Indeed it is contained in $BF$ by passage to (4), and every element of $F-\langle z\rangle$ changes a lift of an outer member of $M$ by $z$, nontrivial modulo $u$, by (3). This proves $d^c\in dB$, hence $\bar C$ normalizes $R$.

Every element of $\bar C$ can be realized in $C$ by an element normalizing the actual $R$. Two candidates for $R$ upstairs are conjugate by $O$ in $RO$ by Sylow conjugacy. The image on $R$ of a lift normalizing $R$ is well-defined because $N_O(R)$ centralizes $R$. Thus the action on $\mathcal V$ has kernel exactly $B$ by the calculation on $B/\langle u\rangle$ and the extraspecial law. The resulting group $\bar C/B$ has order 240 by (6). This realization keeps the actions of $t$ and $C_A(a)$ since they already normalize $R$.

The central kernel of $\bar C/B$ on (4) is $BF/B$ of order two. Its nonidentity element $f$ displaces precisely the vectors of $s^\perp$ mapping to outer elements of $M$ by $s$, according to (3). The separating hyperplane in $M/\langle a\rangle$ is $D_0/\langle a\rangle$. Its radical is $\langle v\rangle/\langle a\rangle$, and $v^2=a$ makes the radical vector nonsingular for the quadratic form in (4). This proves the first formula of (2). For $x$ with $(x,s)=1$, preservation of the form gives
$$
                   f(x)+x=\tilde v\bmod\langle s\rangle
$$
by pairing against every member of $s^\perp$. This proves the remaining equality in (2).

We finish under the additional rank-four hypothesis in §2. Then $t$ acts nontrivially on (4), since an operation trivial there and fixing $s$ has rank of displacement at most two. Its image centralizes the order-twelve action of $C_A(a)$. A double in $S_5$ has centralizer of order eight, so this image is a transposition. The order-twelve group must be its whole centralizer $C_2\times S_3$. Take an involution of $C_A(a)$ interchanging a pair on the spare letters with parity corrected by a flip of one moved pair. Its action on $Q$ is a transposition. Its image in $S_5$ is therefore a transposition on the other three points, possibly multiplied by the transposition from $t$. The element and its product with $t$ are both involutions, so a double in $S_5$ has an involutory lift.

For clarity, this splits the lift over $A_5$. Every double has both lifts involutions by conjugacy and centrality of the kernel of order two. Thus the inverse image of a Sylow four is elementary of order eight. Transfer onto this abelian Sylow subgroup is nontrivial on the central kernel by the odd index. The derived group consequently maps isomorphically onto $A_5$. This copy is characteristic in that preimage and is normalized by $t$. Adjoining $t$ splits the whole $S_5$ and the claimed direct product follows.

## 6. Replay of H1 and H2

The [checker](hs_local.py) uses the exact image on two binary matrices of degree 20 and the adjacent [small-image routines](small_images.py). Digests, word conventions and multiplication are as in [SmallImages §6](SmallImages.md#6-replay-and-ledger). Run from the directory containing the output folders.

~~~text
python -B -X utf8 HighRank/balance/hs_local.py B5/eights.json Shared/catalogue_data/words.json
~~~

The [short output](hs_local.txt) records both involution classes, the joint data for the outer bound, the graph counts and the tests on $D_0,D_1$. The SHA-256 digests are

| file | SHA-256 |
| --- | --- |
| hs_local.py | dd2496306f046ef10c7eab3988a20f17ada0a52faca2f1b8e970d6ea86048b09 |
| hs_local.txt | b804fdb10fce0b3d55256e74228d62b0f967f540ceb2b9701796341d055b9745 |

Here is the full mathematical interpretation of the tests.

1. All square roots of a given involution centralize it. Count them in the explicit centralizer. To treat the three-elements run through one representative per class there, at both involutions. Every element of order three centralizing some involution is covered up to conjugacy in $S$. For each representative, more than $|S|/720$ conjugates are found by the generators, proving the strict centralizer bound. This test needs no claim that an unfinished orbit gives an upper bound for its own length.
2. The generating triple $x,y,z_0$ of [SmallImages §3](SmallImages.md#3-an-automorphism-estimate-from-a-triple) has trivial joint inner stabilizer on $x,y$. There are exactly two surviving choices for an automorphism fixing both to send $z_0$ to. If an outer automorphism exists, adjust it by an inner one to fix this pair. Its value on $z_0$ is then forced to be the other survivor. This is a conditional forcing argument. A word-order test alone need not synthesize an automorphism.
3. To read the forced automorphism $\alpha$ on the whole $x$-class, form the two conjugation lists in the same order starting at $x$, once under the triple and once under its forced images. If $\alpha$ exists it maps the first ordered list to the second by induction on insertion, since it respects conjugation and equality. The checker verifies the resulting permutation and the images of all three generators. Next the map $g\mapsto(gxg^{-1},gyg^{-1})$ on $S$ is injective by the trivial inner stabilizer of the pair. Thus for the chosen $a$ of the first involution class (the other class from $x$) the two transported entries determine $\alpha(a)$ uniquely. Adjust by a conjugation carrying that value back to $a$. Applying the two-entry test again now determines the action of the adjusted automorphism on each member of $J$. The checker verifies bijectivity and all generator edges of $J$ for this action. Since the outer bound is two, $J^*$ consists of $J$ and this single coset under the hypothesis of H2.
4. A Sylow subgroup of $J$ is built from $a$ by adjoining elements normalizing the current group and squaring into it. Each step doubles its size. The known order 7680 gives the stopping size 512. In its quotient by $\langle a\rangle$ the vertices are precisely the 71 involutions. There is an edge for commuting, tested on representatives modulo $\langle a\rangle$. The maximal cliques, with the identity adjoined, are exactly the maximal elementary abelian subgroups. Their full preimages are checked by closure as well.
5. The enumeration maintains the chosen clique $R_0$ and disjoint sets $P_0,X_0$ of unused and previously processed common neighbors. A maximal clique extending $R_0$ with no processed vertex must contain an unused vertex outside the open neighborhood of any pivot in $P_0\cup X_0$, or else the pivot can be added. Branch on these vertices successively, intersecting the two sets with that vertex's neighbors and moving each processed vertex from $P_0$ to $X_0$. This lists every maximal clique once, terminating when both sets are empty. Each descent removes at least one vertex from the unused set. The finite recursion is bounded by the full tree on 71 choices to depth 71.
6. For the two size-64 preimages, test normality under generators of $J$, orbit the other subgroup, compute the permutations on its five images and close these inside the 120 permutations. Check directly that the normal candidate is in the kernel, giving equality by order. Compute both centres by testing on generators. Finally test the condition $[g,D_i]\le\langle a\rangle$ on a generating list for each candidate, running through $g\in J$ and then the adjusted outer coset. In the second case the test on $b\in D_i$ for $g=j\alpha$ in left-action notation compares $j\alpha(b)$ with $bj$ and $abj$. Here $\alpha$ denotes the adjusted map. This gives precisely the two counts in §1.

The four negative controls reject declaring the normal candidate twice or the nonnormal candidate twice, assigning the latter the wrong outer kernel size, and replacing a relation by the first generator. The calculations use no database of subgroup shapes and no assumption about a double cover of the index-9 image. In the application the normal and central kernels are handled directly in §§3–5.
