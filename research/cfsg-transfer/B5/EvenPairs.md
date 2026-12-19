# B5 · Two factors with even centre

Assume the paired setup of [Paired](Paired.md) and now $|Z(J)|$ even. The aim is to exclude a pair of commuting conjugate universal components even with shared central involutions. We first prove existence of a crossing, exclude all interchanges induced by involutions in the factors, and exclude every crossing where all elements of the four intersections preserve the opposite factors individually. The remaining interchanges induced by elements of order at least four require separate analysis.

We retain the notation $i=\{A,B\}$, $j=\{K,L\}$ and $U_A=A\cap N_j^\circ$ from [Crossings](Crossings.md), with the other three $U$ groups defined in the same way. In this note an **individual crossing** means an involution of one factor preserving each factor of another block individually.

## 1. Involutions and central quotients

We will use that $S=J/Z(J)$ has an involution that lifts to an involution in **every** finite central extension of $S$. In the catalogue cases left after excluding dihedral Sylow subgroups this follows from [Noncentral §§1–4](Noncentral.md). Each of P, E, F and Q exhibits a specific involution with the asserted property, and the property is preserved by all isomorphisms. Here and below dihedral allows order four.

For completeness the dihedral possibility for $S$ is impossible with our even centre and rank hypothesis. In a perfect group with dihedral Sylow subgroup all involutions of a Sylow are conjugate. For any reflection, if no conjugate is the rotation involution, transfer the quotient by the rotations to the whole group. Every odd-length coset cycle at the reflection contributes the nontrivial value, every even cycle the trivial value, a contradiction since the index of the Sylow subgroup is odd. Thus every reflection is conjugate to the rotation involution, also in order four.

For the Sylow preimage in $J$, the central 2-part is cyclic in the derived group of the Sylow subgroup, inverted by a lift of a reflection by Noncentral §1. Thus this central 2-part has order two. If any involution of $S$ lifts to an involution, all do by conjugacy, and all their lifts in the Sylow subgroup have square one. Lifts of a generating rotation and reflection now satisfy the dihedral relations, since the rotation raised to half its order projects to the rotation involution, and the product of the generators projects to a reflection. Hence they span a complement to the central kernel, contrary to containment of that kernel in the derived subgroup. A noncentral involution in $J$ exists by Noncentral, giving the desired exclusion.

## 2. Crossing and interchange

Suppose an involution $w\in K$ interchanges $A,B$. By Paired §1 it is central in $K$. The diagonal
$$
                     D=\{aa^w:a\in A\}\le C_G(w)\le N_j
$$
normalizes $K,L$ individually. It acts as the full inner group on each of $K,L$. Indeed by the outer order bound and quasisimplicity the only other possibility on either factor is triviality. In that event each noncentral involution $a\in A$ centralizes the nonidentity involution $aa^w$ attached to $j$, giving $A\le N_j$ contrary to factor containment.

First, this interchange implies there is an individual crossing somewhere. Choose an involution of $A/Z(A)$ as in §1 and an involutory lift $x\in A$. The element $xx^w$ acts on $K$ by an inner automorphism whose image in $K/Z(K)$ corresponds to the chosen involution under an isomorphism, by fullness and the quotient orders. Thus its action on $K$ is represented by a noncentral involution $v\in K$. The involution $w^x=w(xx^w)$ centralizes $v$ and preserves both factors of $j$ individually. If $x\in N_j$, Paired §1 makes this an individual crossing. Otherwise $w^x\in K^x$ itself supplies an individual crossing to $j$.

Suppose no individual crossing anywhere. By the preceding argument every factor involution fixes just its own block. Take a central involution $z\in A$ and a noncentral involution $x\in K$. They cannot be conjugate since conjugation transports the unique attached block and its product, in which one is central and the other is not. Thus $zx$ has order $2d$. Its midpoint $v=(zx)^d$ commutes with both. The factor involutions $zv,xv$ fix $i,j$ respectively and therefore belong to these blocks. If $d$ is even, $zv$ is central in $D_i=AB$, so $v$ centralizes $D_i$, forcing $x\in N_i$. If $d$ is odd then $xv$ is central in $D_j=KL$, so $v=x(xv)$ centralizes $L$, forcing $z\in N_j$. Both are impossible. We have proved existence of an individual crossing.

Now fix any pair with such a crossing, say $a\in U_A$ an involution. Choose a central involution $z\in K$ fixed by $a$, by parity on the central involutions of $K$. By attachment $z\in N_i$. If it interchanges $A,B$, then $a\in A\cap B$ since $a^z=a$. Thus $a$ centralizes the diagonal $\{bb^z:b\in A\}$, which acts as the full inner group on $K$ by the preceding argument. Since $a$ normalizes $K$, it would centralize $K$, impossible by attachment. Therefore $z\in U_K$.

This proves that every one of the four $U$ groups contains a central involution of its factor, by repeating the argument with either factor of the opposite block. Moreover no involution of $K$ can interchange $A,B$. Otherwise take a central involution $u$ of $A$ in $U_A$. It centralizes the full diagonal in $AB$, contradicting its action on $K$ as just proved. This applies to all four directions.

We choose Sylow groups $P_A,P_B,P_K,P_L$ in the four $U$ groups by the simultaneous normalizer procedure of Crossings §1. Each contains a central involution of its own factor, since Sylow conjugacy inside $U$ preserves centrality. They commute across blocks by odd intersection, and commute inside blocks. These conclusions did not require the exclusion of interchanges of order greater than two.

## 3. A restriction on two commuting Sylow actions

In this section suppose **every** 2-element of each factor stabilizing the other block preserves both opposite factors individually. Then for a Sylow subgroup $S_K$ of $K$ containing $P_K$ and normalized by $P_A P_B$ the equality $C_{S_K}(p)=P_K$ holds for every $1\ne p\in P_A$ or $P_B$, by attachment of the involution power and the supposition. The same holds in all four directions. Thus [Paired](Paired.md) and the fixed-coset proof of [Crossings §2](Crossings.md) show the four $P$ groups are proper in the corresponding Sylow subgroups, abelian and isomorphic. The homomorphisms from the two opposite factors are used separately, so no independence between them is needed.

In fact consider just $S=S_K$, $P=P_K$, $Y=P_A$. The properties used from now on are
$$
    1<P<S,\qquad P\cong Y\ \text{abelian},\qquad
    Y\text{ normalizes }S,\qquad
    C_S(y)=P\quad(1\ne y\in Y).                           \tag{1}
$$
They also hold with the roles of the two factors interchanged. Each $P$ or $Y$ contains a central involution of its own factor. We prove that this situation is impossible.

### 3.1. When $P$ is not elementary

The proof of [Crossings §3](Crossings.md) up to $D=S$ uses only (1). Thus $S=P\langle w\rangle$, with $P$ abelian of index two, $w$ inverting $P$, and $w^2=z\in P$. The group $Y$ acts by all transformations $w\mapsto wp$, $p\in P$, fixing $P$ pointwise.

If $P$ is characteristic in $S$, every action induced by $N_K(S)$ fixes the involutions of $P$ as in Crossings §3. If $z\ne1$, these are all involutions of $S$ and are central in $S$, hence pairwise nonconjugate in $K$ by control of central fusion. [B3.4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/ZStar.md) then makes them central in $K$, contrary to Noncentral. If $z=1$, the $Y$-action is transitive on the involutions outside $P$ in $S$, so at most one involution of $P$ can fuse to them. Every other involution of $P$ is central in $K$ by the same argument. The group of involutions together with identity in $P$ has at least one nonidentity element central in $K$ by hypothesis. A proper subgroup of this elementary abelian group containing such an element omits at least two elements. Hence all these involutions lie in $Z(K)$. Transfer the map $S\to S/P$ to $K$ at an involution outside $P$. Every conjugate in $S$ of this noncentral involution lies outside $P$, giving a nontrivial value by the odd index. This contradicts perfectness.

If $P$ is not characteristic, the calculation of Crossings §3 gives $\Omega=Z(S)$ elementary abelian of index four, $S'=P^2=\langle z\rangle$ of order two, $w^2=z$, and $P/\Omega$ a line in $S/\Omega$. Every involution of $S$ lies in $\Omega$. Its rank is at least two by assumption. Choose $c\in\Omega-\langle z\rangle$. The action $w\mapsto wc$ fixing $P$ pointwise is induced by a member of $Y$ and acts trivially on $\Omega$ and $S/\Omega$. These actions adding maps $S/\Omega\to\Omega$ form a 2-group normalized by $\operatorname{Aut}(S)$. Hence its commutator with any action induced by $N_K(S)$ is inner, since $Y$ normalizes $N_K(S)$ and the inner group of $S$ is Sylow in the induced group. On $S/\langle z\rangle$ this says the two actions commute. The fixed subgroup there of $w\mapsto wc$ is exactly $P/\langle z\rangle$, so $N_K(S)$ preserves $P$. The same parameter argument of Crossings §3 now applies, requiring only invariance under $N_K(S)$. All involutions of $S$ are central in $K$ by B3.4, again impossible.

### 3.2. The elementary case when the first family is small

Let $P,Y$ now be elementary abelian of rank $e$. The case $e=1$ gives dihedral Sylow subgroup by [Crossings §7](Crossings.md). This cannot happen in $K$, since its central 2-part is nontrivial and lies in the derived subgroup of that Sylow by transfer. For a dihedral Sylow of order greater than four this central 2-part would be its centre of order two, giving dihedral or cyclic Sylow in $K/Z(K)$, excluded by §1 and the rank-one exclusion. For order four the derived subgroup is trivial.

Assume $e\ge2$. Define
$$
              D=\{w\in C_S(P): [w,Y]\le P\}.
$$
As in Crossings §4 it has elementary quotient $D/P$ of rank $1\le r\le e$. Indeed each $w\in D-P$ gives an isomorphism $f_w:y\mapsto[w,y]$ from $Y$ onto $P$, and for each fixed $y\ne1$ the map $wP\mapsto f_w(y)$ is injective. Positivity follows by taking a nontrivial involution coset in $N_S(P)/P$ fixed by $Y$ and using the inversion argument of Crossings §2.

Suppose $r<e$. The proof of Crossings §5 gives $S=D$ using (1) and the single actor $Y$. By Crossings §6.1, fusion in $K$ on $S$ is controlled by $N_K(P)$. We sharpen the odd-order calculation of §6.2 there to avoid an assumption $2r\le e$.

For an odd-order $n\in N_K(S)$ let $\sigma,\tau$ denote its actions on $W=S/P$ and $P$. Modulo $R=O(C_K(S))$ the element $n$ acts on $S\rtimes Y$ trivially on its quotient by $S$, by the commutator argument of Crossings §6.2. On $W\oplus Y$ each $y\in Y$ has a fixed lift by summing the odd number of translates around $n$. Write this lift as $v_y+y$ with $v_y\in(\sigma-1)W$, after subtracting the fixed component of $v_y$. This is unique by the direct decomposition into the fixed and difference spaces for an odd-order operator, so the assignment is linear. Choose a nonzero $y_0$ in its kernel by $r<e$. As in Crossings §6.2, $f_{v_y}(y_0)$ is fixed by $n$ and belongs to $(\tau-1)P$ by the intertwining of $w\mapsto f_w(y_0)$ on $W$. Hence all $v_y=0$.

Thus every $w\mapsto f_w(y)$ intertwines the actions. If $\sigma\ne1$, choose a nonzero $w\in(\sigma-1)W$. The values $f_w(y)$ range over $P$ and lie in $(\tau-1)P$, impossible since $P$ contains a nontrivial central involution of $K$. Therefore $\sigma=1$, which also gives $\tau=1$ by surjectivity. Such $n$ acts trivially on $S$ since the remaining group of additions is a 2-group. It follows that $N_K(S)$ and hence $N_K(P)$ centralize $P$, the latter by Sylow adjustment in $C_K(P)$. Formula (4) of Crossings §6.2 then shows that the normalizer of any subgroup between $P$ and $S$ induces only 2-automorphisms on it. The enlargement and transfer arguments of Crossings §§6.1, 6.3 give a normal odd complement in $K$, a contradiction.

### 3.3. The elementary case when $r=e$

The only remaining possibility is $r=e$ in both directions. For any nonidentity $a\in Y$, $v\in P$, the involution $av$ is conjugate to $a$ by a member of $D$ since $wP\mapsto f_w(a)$ is onto. It is conjugate to $v$ by the same reasoning in the other factor. Thus all nonidentity elements of $P$ and $Y$ are conjugate in $G$. Since one is central in its own factor, every such element is central in its own factor. Indeed the uniquely attached block is transported by conjugacy, and centrality in its product is preserved. In particular
$$
                             P\le Z(K).
$$

If $S=D$, then $S/P$ is elementary and the action of $Y$ on it trivial. Hence $K/Z(K)$ has abelian Sylow and each $1\ne y\in Y$ acts there by an inner automorphism represented by a member of that Sylow subgroup, by Paired §3. Lift the representing element to $s\in S$. Its action on $K$ equals that of $y$ by perfectness. Then $s^y=s$ and $s\in P$ by (1), impossible as $P$ is central in $K$ while $y$ does not centralize $K$.

If $S>D$, take $wD$ of order two in $N_S(D)/D$ fixed by $Y$. As in Crossings §5, the map
$$
                       \phi:Y\to D/P,\qquad y\mapsto[w,y]P
$$
is linear. If its kernel is nontrivial the calculation there puts $w$ in $D$ since $P$ is central. Thus $\phi$ is an isomorphism. Put $d=[w,y]$. Then $d^y=d^{-1}$, so $d^2=[d,y]$ since $d^2\in P$ has square one. For every $y\ne1$ this is nonidentity by (1). Thus all members of $D-P$ have order four since varying $y$ covers all its cosets of $P$.

In fact $D$ is abelian. Conjugation by $w$ fixes $P$ pointwise and induces some $\sigma$ on $D/P$. For $x\in D$ the commutator $[x,y]\in P$ is fixed by $w$. Since $y^w$ differs from $y$ by an element of $D$, we have
$$
                  f_{xP}(y)-f_{\sigma(xP)}(y)\in [x^w,D]
$$
in additive notation on $P$. The right side has rank at most $e-1$ for $x\notin P$ since the commutator map on $D/P$ kills the nonzero vector $x^wP$. If $\sigma$ moves $xP$, the left side ranges over $P$. Hence $\sigma=1$. The equality $[x^w,y^w]=[x^w,y]$ now gives $[x^w,[w,y]]=1$ for all $y$. Surjectivity of $\phi$ proves abelianness.

The square map $q:D/P\to P$ is therefore an isomorphism. Write $W=D/P$ additively and set
$$
                  L(u,y)=q^{-1}(f_u(y)),\qquad u\in W,\quad y\in Y .
$$
This is bilinear, with no zero divisors. For the map $\phi$ above we have
$$
           L(\phi(y),y)=\phi(y),\qquad
           L(\phi(y),v)=L(\phi(v),y).
$$
The second identity follows by expanding the first on $y+v$. In particular the linear functions $R_v:u\mapsto L(u,v)$ never include the identity when $e\ge2$. Indeed $L(\phi(y),v)=\phi(y)$ for nonzero $y$ forces $v=y$.

Write $\theta_w:W\to W$ for the map $xP\mapsto q^{-1}([x,w])$. This is defined since $w$ acts trivially on $W$ and fixes $P$. The commutator of $w^2$ with $y$ equals $d^w d$ for $d=[w,y]$. If $w^2P=\phi(v)$, applying $q^{-1}$ gives
$$
       \theta_w(\phi(y))+\phi(y)=L(\phi(v),y)=L(\phi(y),v).
$$
Thus $\theta_w=1_W+R_v$, which is nonzero. In particular no such $w$ centralizes $D$. Consequently $C_S(D)=D$, since otherwise we could have selected $wD$ in $C_S(D)/D$ by parity.

Now $N_S(D)/D$ embeds in the group of automorphisms of $D$ fixing $P$ pointwise. All these automorphisms also act trivially on $W$ by the square map, so the group is an elementary abelian group of additions. The automorphisms induced by $Y$ on $D$ are in the same group. Hence $Y$ acts trivially on $N_S(D)/D$. Every nonidentity coset in that quotient therefore has order two and is fixed by $Y$. The preceding calculation applies to every such coset. The image of the quotient under $wD\mapsto\theta_w$ is a linear subspace, all of whose nonzero members belong to the coset $1_W+\{R_v:v\in Y\}$ of a subspace missing $1_W$. Two distinct nonzero members would have a nonzero sum outside this coset. Thus $N=N_S(D)$ has $[N:D]=2$.

If $w^2P\ne P$, then $D/P$ consists exactly of the elements of $N/P$ killed by two, since $w$ acts trivially on $W$ and every outside member has the same square modulo $P$. Thus $N_S(N)$ preserves $D$ since it preserves $P$. If $w^2P=P$, then $\theta_w=1_W$ and $w$ inverts $D$ by the square formula. The group $D$ is the unique abelian subgroup of its index two in $N$. Another one would meet $D$ in an index-two subgroup fixed by an outside element, whereas the fixed subgroup is $P$ of index $2^e\ge4$. Thus in either case normalizer growth gives $S=N$.

Finally all involutions inside $D$ lie in $P\le Z(K)$. A noncentral involution in $S$ exists by Noncentral and Sylow conjugacy. It must lie outside $D$, as must every conjugate of it that is in $S$. Transfer from $S$ to $S/D$ at this involution contradicts perfectness as in §3.1. This proves the claimed impossibility under (1) in both directions.

## 4. Consequence and resources

In any paired configuration of even centre there is at least one individual crossing. In every individual crossing some 2-element in one of the four factors must interchange the opposite pair by §§2–3. Such an element has order at least four by §2. The argument allows arbitrary central intersections and uses only bounded subgroups, actions and additive maps on sections of the four chosen Sylow groups. All parity choices and linear equations can be searched on those sections and verified by positive finite traces. There is no assertion of a compiled MM0 proof.
