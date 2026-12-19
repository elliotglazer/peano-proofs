# B5 · Restrictions on the commuting component blocks

**Result.** Take the universal component $J$ of [Components §§3–5](Components.md), of 2-rank $s\ge2$ and maximal simple quotient order, with the hypotheses of that reduction. If its equivalence class for equality or commutation has at least three members, **every two distinct members intersect in even order**. In particular, when $|Z(J)|$ is odd, either $J$ is standard or its class consists of exactly two conjugates. This is a paper proof with the same transfer inputs as in Components. It does not use the classification theorem, strong embedding or Goldschmidt's theorem.

The proof exploits the additional information that the component was chosen to maximize its simple quotient order. The [pinned block theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CL_LIT_Aschbacher_component_type_theorem_5.lean) has a different, more general input. The proof below does not purport to give that general theorem.

## 1. Setting and the required form of transfer

Use right conjugation $x^g=g^{-1}xg$. Call an equivalence class of conjugates a block. Write $i$ for a block, $A\in i$ for a factor in it, $D_i$ for the product of its factors and $N_i$ for its setwise stabilizer. Assume for contradiction that the block size $k$ is at least three and that there is a pair of distinct factors with odd intersection. By conjugacy there is such a pair in every block. There are at least two blocks, since otherwise $D_i$ would be a nontrivial normal subgroup of the simple group $G$ and could not be simple itself.

Call an involution **attached** to $i$ if it centralizes some $A\in i$. Such an involution is attached to just one block. Indeed all conjugates it centralizes are components of its centralizer by universality, so are equal or commute. Its centralizer lies in $N_i$. A factor involution means an involution in one factor. These attach to their own block by commutation with the other factors. We will distinguish attachment to $i$ from merely fixing $i$, which means belonging to $N_i$.

In the quotient of $D_i$ by its centre the factors give a direct product of the simple quotients $A/Z(A)$. The **support** of an element is the set of its nonidentity simple coordinates. An involution with proper support attaches to $i$ by centralizing a missing factor. In particular for distinct blocks $i,j$,
$$
         |KK'\cap A A'|\ \text{is odd}\qquad
          (K,K'\in j,\ A,A'\in i),
$$
allowing repeated factors. An involution there would have two attachments. Within one block we do not assume all intersections odd or any splitting of the full central product.

We need the following slightly more general version of [the centralizer transfer](Components.md). Put $H_t=C_G(t)$. If $t,u$ are distinct commuting involutions and $L$ is a component of $H_t\cap H_u$ with $|L/Z(L)|=|J/Z(J)|$, then inside $H_t$ it lies in the product of one or two components, projecting onto their simple quotients.

Indeed apply Components §3.1 with $a=u$, $H=H_t$ and the subgroup $L$ in place of the initial $J$. The only starting fact needed there is that $L$ is a component of $C_H(u)$. In particular, the argument centralizing $O_2(H/O(H))$ and the layer argument use only that starting fact and the maximal **first** coordinate for bounding the possible outer actions. Thus $L\le E(H)$ as in §3.2. The single-factor proof there uses only the first coordinate. For an interchanged pair, $L$ equals the image of the diagonal map from one factor. Each simple projection is full. Here we need no claim of injectivity, which is where the second coordinate was used in Components.

One way this applies is when $B,B^t$ are different components of $H_u$ interchanged by $t$, both conjugate to $J$. In that case
$$
                  L=\{bb^t:b\in B\}
$$
is a component of $H_t\cap H_u$. To check subnormality, $BB^t$ is normal in $E(H_u)$, hence subnormal in $H_u$. Intersect with $H_t$. The resulting fixed subgroup has derived subgroup $L$, since modulo the centre its fixed points are diagonal, covered by $bb^t$, and the image $L$ is perfect. This image has the required simple quotient.

## 2. A factor involution cannot swap factors in another block

Let $x\in A\in i$ be an involution lying in $N_j$ with $j\ne i$. Suppose it swaps two factors of $j$. We can choose a swapped pair $B,B^x$ and an involution $u$ fixed by $x$ and centralizing both members of the pair, as follows.

* If a factor of $j$ is fixed by $x$, take a fixed involution in it, by parity of the number of involutions.
* If none is fixed there are at least two swapped pairs since $k\ge3$. Take $u$ an involution in the diagonal of a different pair. Such a diagonal is the image of a quasisimple factor by a homomorphism with central kernel, hence has the even simple quotient order as a divisor.

In either case $u$ is attached to $j$, so $u\ne x$. Both $B,B^x$ are components of $H_u$. Thus §1 supplies the diagonal $L$ in $H_x$ supported on at most two components there. Every involution of $L$ attaches to $j$ since $L\le BB^x$ and $k\ge3$. On the other hand $H_x$ contains the $k-1$ factors of $i$ other than $A$ as components. The support of $L$ in the layer of $H_x$ must include all of these, since otherwise it centralizes one of them. This is impossible for $k>3$. For $k=3$ it places $L$ inside the product of just these two factors, so $L$ centralizes $A$ instead. This too is impossible. Hence $x$ normalizes each factor of $j$.

## 3. Commutation between factor involutions would force commuting Sylow groups

Suppose $x\in A\in i$ and $y\in K\in j$ are commuting involutions, with $i\ne j$. Then $x\in N_j$ and $y\in N_i$, and §2 applies. We first produce elementary abelian subgroups
$$
           E_i=\prod_{B\in i} E_B,\qquad
           E_j=\prod_{L\in j} E_L
$$
centralizing each other, with every individual rank positive. In each factor of $j$ take a nonidentity involution fixed by $x$. Each lies in $N_i$ and normalizes every factor there by §2. Together they form a 2-group, so in every factor of $i$ there is an involution fixed by them all, by parity. These choices give the required first pair.

Choose such a tuple maximizing the sum of the individual ranks, writing $e_B=r_2(E_B)$, $e_L=r_2(E_L)$. We sum the ranks of the subgroups separately even if they overlap. Each individual nonidentity element in a coordinate normalizes every factor of the opposite block, by centralizing an opposite factor involution and applying §2. Thus $E_i$ normalizes every $K\in j$. Choose a Sylow 2-subgroup $P$ of $K$ normalized by $E_i$ and containing $E_K$. This can be done by taking a Sylow subgroup in the semidirect product of $K$ by $E_i$ containing $E_K E_i$ in that product, then intersecting it with $K$.

Put $F=C_P(E_i)$. For every nonidentity $v\in E_i$ of proper support we have
$$
                           C_P(v)=F .
$$
Indeed $u\in C_P(v)$ lies in $N_i$ by attachment of $v$. For $a\in E_B$ with $B\in i$ the commutator $[a,u]$ lies both in $P$ (since $a$ normalizes $P$) and in $BB^u$. The intersection is odd by §1, proving commutation. This holds even if $u$ moves $B$.

If $F<P$, choose different $B,B'\in i$ having odd intersection. The subgroup $Y=E_B E_{B'}$ has rank at least $2\min_{B\in i} e_B$ and all its elements have proper support. The set of cosets $wF$ in $P$ has even cardinality, and $Y$ acts on it fixing $F$. Hence there is another fixed coset $wF$. The map
$$
                       Y\longrightarrow F,\qquad a\longmapsto w^{-1}w^a
$$
is a homomorphism since $F$ is fixed pointwise and $Y$ is abelian. Its kernel is trivial by the fixed-subgroup equality just proved. The maximal choice of ranks yields $e_K\ge r_2(F)$, since a larger elementary abelian group in $F$ could replace $E_K$. We have shown
$$
 F<P\quad\Longrightarrow\quad e_K\ge 2\min_{B\in i}e_B .
$$
If $F=P$ then $e_K=s$ by the same maximality.

Choose a coordinate of least rank on either side, interchanging the two blocks if necessary. If its rank is below $s$, the displayed inequality contradicts positivity. Thus every rank is $s$. Applying the inequality again shows $F=P$ for **every** eligible Sylow choice in every coordinate on both sides.

For each $B\in i$ take such a Sylow $P_B$. The product $P_i$ centralizes $E_j$. Hence it stabilizes $j$ by centralizing an involution attached to $j$. Take a Sylow 2-subgroup $R$ of $D_j$ containing $E_j$ and normalized by $P_i$, by the same semidirect product argument. Each $P_K=R\cap K$ is Sylow in $K$ by normality of $K$ in $D_j$. Since $E_i$ normalizes each $K$, this $P_K$ is an eligible choice, so it centralizes $E_i$ and stabilizes $i$. Now for $b\in P_B$, $a\in P_K$,
$$
             [b,a]\in R\cap BB^a\cap KK^b .
$$
The intersection is trivial by §1, since $R$ is a 2-group. Thus $P_i$ centralizes each $P_K$ pointwise. It normalizes $K$ as well. Moving $K$ to another factor would put all of $P_K$ in the intersection and hence in $Z(K)$, contrary to even order of $K/Z(K)$.

## 4. An orbit count on Sylow subgroups

Here is an elementary generation lemma. Let $K$ be finite, with Sylow 2-subgroup $P$ of rank at least two. Let a direct product $Y=P_1\times P_2$ of two copies of $P$ act on $K$ centralizing $P$ pointwise. The action need not be faithful. Then
$$
                       K=\langle C_K(y):1\ne y\in Y\rangle .
$$

The right side contains $P$. For an odd prime $r\mid |K|$ consider the set $\Omega$ of Sylow $r$-subgroups of $K$. The actions of $P$ by conjugation and $Y$ by automorphisms commute. Put $m=|\Omega|_2$, the 2-part of $|\Omega|$. Each $P$-orbit on $\Omega$ has size at least $m$, since for $R\in\Omega$ the stabilizer has order at most $|N_K(R)|_2$. Orbit sizes are powers of two, so the number of orbits of size $m$ is odd, by dividing the orbit sum by $m$. Therefore $Y$ preserves one such orbit as a set.

The centralizer of the transitive $P$-action on this orbit has size at most $m$, since the image of a single point determines a commuting permutation. The action of $Y$ there has image order at most $m\le|P|$. Its kernel contains a four. Indeed if both restrictions to the direct factors have nontrivial kernels, take an involution in each. If one is injective, its image is the whole image by size, and projection from the kernel onto the other factor is bijective. The other factor has rank at least two.

Fix an $R$ in this orbit. The four $V$ in the kernel normalizes $R$, and
$$
                 R=\langle C_R(v):v\in V-\{1\}\rangle.
$$
To see this, first take the abelian centre $Z$ of $R$. For $a\in Z$, the product over $v\ne1$ in $V$ of $aa^v$ equals $a^2\prod_{v\in V}a^v$. The three individual products are fixed by their respective involutions, and the last product is fixed by $V$. This gives every square, hence all of $Z$ by odd order. Induct on $R/Z$ when $R\ne1$. A coset fixed by an involution of $V$ has a fixed representative by odd cardinality, so the conclusion lifts. This proves the equality. We have found a full Sylow subgroup for each prime in the generated subgroup, which must therefore be $K$.

Apply the lemma to $K\in j$ from §3 with $P=P_K$ and $Y=P_B P_{B'}$ for two different factors of $i$ with odd intersection. This is a direct product. Every nonidentity $y\in Y$ has a power of order two centralizing a spare factor of $i$. Hence $C_K(y)\le N_i$. The lemma forces $K\le N_i$.

**Factor containment is impossible.** We give this argument separately, as it works for every block size at least two without hypotheses on centre intersections. It also gives the transporter condition in the [pinned factor containment step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentInitial/BlockFactorContainmentAll.lean).

Suppose $K\in j$, $j\ne i$, and $K\le N_i$. Let $p$ be a 2-element noncentral in $K$. If its action on $i$ has a nonempty proper orbit, the product of the factors in that orbit has even order and is normalized by $p$, so contains a fixed involution $a$. This involution is attached to $i$ and lies in $N_j$, since it centralizes the involution power of $p$ in $K$. It must normalize $K$ since otherwise $p\in K\cap K^a$ is central in $K$. It cannot centralize $K$ by uniqueness of attachment. Consequently
$$
              [K,a]\le K\cap D_i
$$
is not contained in $Z(K)$ by the central correction argument. The intersection is normal in $K$, so $K\le D_i$ by quasisimplicity. But now $K$ normalizes every $B\in i$. Choose $a$ again, this time fixed by $p$ in a single $B$. The same argument with $B$ in place of $D_i$ gives $K\le B$, hence equality by order, a contradiction.

Thus every noncentral 2-element of $K$ is transitive on $i$. In a Sylow subgroup $P$ of $K$ the quotient by $P\cap Z(K)$ has order at least four, by the rank input on $K/Z(K)$. Pick $p$ lifting an involution there and pick $q$ with image outside the group generated by that involution. For a chosen member of $i$, some power $p^m$ acts on it as $q$ does by transitivity. Then $qp^{-m}$ has a fixed point but is noncentral, impossible.

This proves that **factor involutions of different blocks never commute**.

## 5. Uniqueness of fixed blocks

Every factor involution fixes just its own block. Otherwise §2 would give a fixed factor in another block, containing a commuting involution by parity.

We strengthen this to every attached involution. Let $t$ centralize $A\in i$ and belong to $N_j$ for $j\ne i$. It cannot fix a factor in $j$, since a fixed involution there would lie in $C_G(t)\le N_i$. Hence it interchanges all factors of $j$ in pairs, with at least two pairs. For each pair $B,B^t$ take the diagonal $L_B$ as in §1, using for $u$ a diagonal involution from a different pair. Every $L_B$ consists of products on two factors of $j$, so its involutions attach to $j$. Inside $H_t$, $A$ is a component. Thus the support of every $L_B$ in the layer of $H_t$ must include $A$, or the diagonal involutions would also centralize $A$. By §1 each $L_B$ therefore projects onto the simple quotient of $A$. Two different pairs give commuting diagonals, which would make that full simple quotient abelian. This contradiction proves the strengthening.

In particular if two attached involutions lie in $N_i$ and are conjugate, every conjugator between them belongs to $N_i$, by transport of the unique fixed block. Within $D_i$ such a conjugation preserves support size.

## 6. Products in different blocks

For involutions $a,b$ with $|ab|=2d$ write $w=(ab)^d$. Then $w$ centralizes both, and $aw,bw$ are conjugate to $a,b$ respectively if $d$ is even and to $b,a$ if $d$ is odd. This is the [dihedral calculation](Alternating.md) by taking powers of $ab$ as conjugators.

If $a,b$ are factor involutions in different blocks $i,j$, their product always has odd order. Otherwise $w\in N_i\cap N_j$ and $aw$ is a factor involution in $N_i$, necessarily from block $i$ by §5. Thus $w=a(aw)$ lies in at most two factors of $i$, attaches to $i$ and fixes $j$, impossible.

It follows that every two factor involutions in the whole group are conjugate. For those in the same block use a factor involution in another block as intermediary. Within a given block their conjugations must preserve support, by §5. If the centre of $J$ is even, all factor involutions must therefore be central in their own factor and in the block product. We treat this case first.

**When the centre is even.** Let $a$ be any involution attached to $i$, and $b$ a factor involution from $j\ne i$. If $|ab|$ were even, then $w$ would fix both blocks and the attached involutions $aw,bw$ would fix $i,j$ respectively. For even $d$, $bw$ is a factor involution of $j$, making $w=b(bw)$ central in $D_j$, impossible by §5. For odd $d$, $aw$ is a factor involution of $i$, so $w=a(aw)$ centralizes any factor of $i$ centralized by $a$, also impossible. Thus $a$ and $b$ are conjugate. Every attached involution is therefore a central involution in its block product and belongs to one of its factors.

In particular all nonidentity involutions in $Z(D_i)$ must occur within factors. Each factor has exactly $2^s-1$ involutions, since its involutions are all central. The two factors of odd intersection provide at least $2^{2s}-1$ central involutions in total. If $k=3$ this exceeds $3(2^s-1)$ since $s\ge2$.

For $k\ge4$ we use the following elementary fact. A perfect group $X$ of even order has a noncentral element of order two or four. Here is a proof.

Suppose all such elements central. An odd-order automorphism $\alpha$ of a 2-group that fixes all elements of order two or four is the identity. Otherwise take a smallest invariant subgroup $R$ on which it acts nontrivially. It centralizes $B=R^2[R,R]$, a proper subgroup by existence of an index-two subgroup in $R$. For $x\in R$ the element $u=x^{-1}x^\alpha$ centralizes $B$ since $\alpha$ fixes $B$ and its conjugates pointwise. If $C_R(B)<R$, minimality makes $\alpha$ fix $u$, and iteration around its odd order gives $u=1$. Thus $B\le Z(R)$. Now $R$ has class at most two, with commutators of order dividing two since squares are central. Also $(x^\alpha)^2=x^2$ since $\alpha$ fixes $B$. Therefore $u^2$ is a commutator of order dividing two. The hypothesis makes $\alpha$ fix $u$ and the same iteration proves the claim.

In $X$ it follows that the induced automorphism group on every 2-subgroup $Q$ from $N_X(Q)$ is a 2-group, by Cauchy's theorem. Let $P$ be Sylow in $X$. All conjugations between subgroups of $P$ are then induced by $P$. To prove this by descending size of domain, choose $R\le P$ conjugate to the domain with $|N_P(R)|$ maximal. Then $N_P(R)$ is Sylow in $N_X(R)$, by conjugating a Sylow subgroup containing $N_P(R)$ into $P$ and using maximality. It therefore induces every automorphism on $R$ induced by $N_X(R)$. This proves the initial case of domain $P$. For a proper domain and its image, take transporters taking each to $R$, adjusting on the right by $N_X(R)$ to take their respective $P$-normalizers into $N_P(R)$. Each adjusted conjugation extends to a strictly larger subgroup of $P$, so is induced there by $P$ by induction. Between these two adjusted identifications the given map is an automorphism of $R$ induced by $N_X(R)$, proving the claim.

Take a nontrivial homomorphism $P\to C_2$ and transfer it to $X$ using right cosets. At $x\in P$ a cycle of length $m$ contributes the value at a conjugate of $x^m$ lying in $P$. Fusion control gives the value at $x^m$ itself. Multiplying over the cycles gives the value at $x$ since the index is odd. This contradicts perfectness and proves the fact.

Thus each factor has a noncentral element of order four, since all involutions of the factors are central in the case at hand. Choose such $p,q$ in different factors $A,B$ with odd intersection. Then $u=p^2$ and $v=q^2$ are distinct central involutions in $D_i$. Their product $uv$ is attached to $i$ and conjugate to $u$, hence equals $r^2$ for an element $r$ in a factor $C\in i$. The factor $C$ differs from $A,B$ by the odd intersection. Thus $pqr$ has square one, and is noncentral since its simple projection at $A$ is nontrivial. Its support has size at most three, so it is attached to $i$. This contradicts the conclusion that every such involution is central in $D_i$.

**When the centre is odd.** Now choose $a$ a product of two involutions in different factors of $i$, and $b$ a factor involution in $j$. Both are attached since $k\ge3$. They cannot be conjugate, since transporting the fixed blocks would preserve their different support sizes. Their product must have even order, since involutions with odd-order product are conjugate. The same $w$ belongs to $N_i\cap N_j$. Both $aw,bw$ are attached, since each is conjugate to $a$ or $b$. Their unique fixed blocks must be $i,j$ respectively. Thus $aw\in D_i$, $bw\in D_j$, and $w\in D_i\cap D_j$.

By §5 the involution $w$ must have full support on both sides, as a missing factor would give attachment. Since the centres are now odd, the product of Sylow subgroups of the factors is an internal direct product and is Sylow in the block product. Thus $w$ is a product of one involution per factor of $i$. In one factor $A$ let the entry be $u$ and choose a different involution $v\in A$ commuting with $u$. This is possible in a Sylow subgroup of $A$ containing $u$, by taking a central involution if $u$ is not central there, and otherwise using rank at least two. Both $u,v$ commute with $w$. Choose a factor involution from the corresponding product for $w$ in $j$. It also commutes with $w$, and its products with $u,v$ have odd order by the preceding paragraph. Thus $u,v$ are conjugate in $C_G(w)$. It follows that $wu,wv$ are conjugate.

But $wu$ has support $k-1$ in $i$, and $wv$ has support $k$ since $uv\ne1$ and the centre is odd. The former is attached, so the latter is attached as well. Both lie in $N_i$, hence every conjugator between them lies in $N_i$ by §5. This contradicts the support sizes and proves the result.

## 7. Scope and bounds

The arguments add only finite subgroup, permutation, coset and product operations to the bounds of [Components §6](Components.md). For example the Sylow orbit count ranges over at most $2^{|K|}$ masks. A direct or semidirect product can be encoded as bounded tuples of elements of the input group. A normalized Sylow choice can be tested on all masks. The induction on the odd prime-power group is on a subgroup section of the supplied table, using the test for generation by the three centralizers. No minimization over counterexamples to classification is used.

The proof uses $k\ge3$ to leave spare factors and to lift diagonals from swapped pairs. It uses one pair of factors of odd intersection to force rank growth, obtain a direct product for the orbit count and control the even-centre case. It leaves open blocks of size two and blocks where all such intersections have even order.
