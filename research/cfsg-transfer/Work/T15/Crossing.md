# T15.C. An even linear four at a projected crossing

## 1. Hypotheses and outcome

Use [T08 Theorem C and (C1)](../T08/04-Singleton.md). Thus $G$ is nonabelian simple, $H_i=C_G(i)$, $U_i=O(H_i)$ and $X_i=H_i/U_i$ at each involution $i$. Fix the indicated maximum quotient type and maximum cover type, here the **simple** group
$$
                 S=\operatorname{PSL}_n(q),\quad q=2^f,\quad n\ge5 .
$$
Use all occurrences $\Delta$. At $i\in\Delta$ the unique component $M_i$ of this type is normal, its canonical lift is $K_i$, $Q_i=C_{X_i}(M_i)$ has 2-rank at least two, and $R_i$ is its full preimage. Write $\Delta_i$ for the images of $\Delta\cap H_i$ in $X_i$. Impose the extra hypothesis
$$
                 \Delta_i\cap M_i=\varnothing\qquad(i\in\Delta).     \tag{14}
$$
In particular this assumption is **not** deduced from (C2), which is under a different hypothesis in T08. We use no condition on the odd kernels. Members of $\Delta$ which commute are called matched if one belongs to the other's $R$, and form a crossing otherwise.

**Theorem C.** A crossing with a four as in T08.C forces $q\ge4$. Moreover one obtains a crossing $d,a$ with both $Q_d,Q_a$ elementary of the same order $2^h$ with $2\le h\le f$. There is an elementary abelian subgroup
$$
               E=T\oplus A=T'\oplus A,\qquad d\in T,\quad a\in T',
               \qquad |T|=|T'|=2^h,
$$
with $A$ a maximum rectangle of order $q^{\lfloor n^2/4\rfloor}$ in the projected linear groups at **both** $d$ and $a$. Its actual elements belong to both $K_d$ and $K_a$. The groups $T,T'$ map isomorphically to $Q_d,Q_a$. Writing the field as $k$, in the coordinates at $d$ one has
$$
 T'=\{\,v+\lambda(v)X:v\in T\,\},\qquad
 \lambda:T\longrightarrow k\text{ additive injective},\quad
 \lambda(d)=1,\quad 0\ne X\in A,\quad a=d+X .                  \tag{15}
$$
The group $C_G(E)=E\times O(C_G(E))$. The action of $N_G(E)$ contains all shears
$$
             v+B\longmapsto v+B+\lambda(v)Z
               \quad (v\in T,\ B\in A),\qquad Z\in A.          \tag{16}
$$
These are its full shear kernel on $A$ and $E/A$, and $\Delta\cap E=E\setminus A$. In particular (14) excludes the singleton with the stated rank bound over the binary field. A crossing of two members of the same conjugacy class can be taken in (15) with $X$ of rank one.

The last claims use [CrossingShears](CrossingShears.md). This theorem concerns the projected configuration. It does not assume actual standard components in $G$.

## 2. A double centralizer of a unipotent

Identify $S$ with its inner automorphism group. For $x=1+N$ a nonidentity unipotent involution in $S$,
$$
        O(C_S(x))=1,\qquad
        C_{\operatorname{Aut}(S)}(C_S(x))=\{\,1+cN:c\in k\,\}.    \tag{17}
$$
Use the blocks $j,m,j$ of [Roots §6](Roots.md), with $j=\operatorname{rank}N$, $m=n-2j$. Write $U$ for the full three-block upper unipotent radical and $T_0$ for its top-right subgroup, using just $T_0$ if $m=0$. This radical lies normally in $C_S(x)$ by its invariant flag. Its centralizer in the semilinear projectivities consists exactly of $T_0$. Indeed commuting with the rank-one directions in $T_0$ gives preservation of the flag and testing their multiples gives trivial field change. The diagonal actions on the outer blocks are equal scalars by the matrix units. For $m>0$ commuting with the two adjacent families gives that same scalar on the middle and zero on the two adjacent off-diagonal blocks. All tests use exact commuting with the unipotents, by their unique eigenvalue one. A duality cannot centralize these matrices. For $m>0$ it exchanges the two adjacent families modulo $T_0$ in the flag, and for $m=0$, $j\ge2$ it exchanges the two families of rank-one spaces with common image or common kernel. These cases exhaust the automorphisms by [Linear §1](../../HighRank/balance/Linear.md).

An odd normal subgroup of $C_S(x)$ centralizes $U$, proving the first assertion. For the second, inside $T_0$ commute with the common $\operatorname{SL}_j(k)$ diagonal on the two outer blocks. This forces scalar matrices, also immediate at $j=1$. Conversely exact centralization of $x$ centralizes all $1+cN$, proving (17).

If $z$ is a projective semilinear involution with nonidentity field change and no duality, then
$$
      O(C_S(z))=1,\qquad C_{\operatorname{Aut}(S)}(C_S(z))=\langle z\rangle .
                                                                    \tag{18}
$$
Use the fixed basis from [Roots §4](Roots.md) to make $z$ entrywise field conjugation over the subfield $k_0$ of index two in field degree. The fixed group contains $\operatorname{PSL}_n(k_0)$ normally since any fixed projectivity is defined projectively over the subfield. Centralization of its elementary directions excludes duality by the common-image and common-kernel test, and forces the matrix part scalar by matrix units and the field action trivial on $k_0$ by multiples. The subfield group has trivial odd core by [Linear (1)](../../HighRank/balance/Linear.md), giving both assertions.

## 3. Why generation fails in a specific way

For any crossing $i,j$, $R_i\cap K_j$ is normal in $H_i\cap H_j$ and is odd by (14). Indeed a common involution would be matched with $i$, so belongs to $\Delta$ by T08.C, and would project to $M_j$. Write $\alpha$ for the action of $i$ on $M_j$. The group $C_{K_j}(i)$ projects onto $C_{M_j}(\alpha)$, since $i$ fixes some member of each odd fiber. The image of $R_i\cap K_j$ in $M_j$ is thus contained in $O(C_{M_j}(\alpha))$. Commuting $C_{R_i}(j)$ with $C_{K_j}(i)$ gives elements of $R_i\cap K_j$ by normality. Consequently, if the indicated odd core is trivial, $C_{R_i}(j)$ acts on $M_j$ by elements of
$$
                    C_{\operatorname{Aut}(M_j)}(C_{M_j}(\alpha)).
                                                                    \tag{19}
$$
The kernel is $R_i\cap R_j$, odd by T08.C.

Now take the large crossing from T08.C, retaining letters $a,b$ there and a four $F$ through $a$ in $C_{R_a}(b)$. All its nonidentity members are matched with one another and cross $b$. Their actions on $M_b$ give a faithful four. If no member acts by an inner automorphism, this four embeds in the product of the cyclic field group and the order-two duality group. Indeed the kernel of those projections modulo the inner group is a diagonal group of odd order. One member must have nonidentity field change and no duality. At that member all of $F$ must act in (19), contradicting (18). Thus some member acts by an inner involution. By (17) and (19) at that member **all** act by a single scalar pencil
$$
                   1+cN\quad(c\in B),
             \qquad B\le(k,+),\quad |B|=4,\quad N^2=0,\quad N\ne0.     \tag{20}
$$
This proves $q\ge4$.

Every nonidentity member of (20) has exactly the same fixed group in $S$, because centralizing any one of its matrices projectively is equivalent to commuting with $N$. This is a proper subgroup since $S$ is centerless. Conversely any such pencil of size four, possible for every $q\ge4$, actually fails the fixed-subgroup generation test. These examples in $\operatorname{Aut}(S)$ are not asserted to occur as ambient crossings.

## 4. Passing to two full projected centralizers

In $X_b$ write each member of the four as the product of its inner action (20) and a member of $Q_b$. This is a homomorphism into $M_b\times Q_b$ by uniqueness of the two components. The projection to $Q_b$ is injective by (14). Lift this product of two elementary groups through the odd kernel to an elementary group containing $F$ by Sylow conjugacy in the preimage. Call the lift of the second projection $D$, a four. Write
$$
                             a=d x,\qquad d\in D,\quad x\in K_b ,
$$
for the member $a$ of $F$ through which we started. Every 2-element in the preimage of $M_b$ belongs to $K_b$ since its index there is odd. This explains the membership of $x$. All of $F,D$ commute, and all members of $D^\#$ are matched with $b$, hence with one another. Each member of $F^\#$ crosses each member of $D^\#$. Indeed a match would put that member of $D$ in $R_b\cap R_i$ for $i\in F^\#$, contrary to oddness. By (C1), $x\in K_d$, since it centralizes $b,d$ and lies in $K_b$.

At the crossing $d,a$ both sides now have a four. Repeat §3 with $F$ acting at $d$ and $D$ at $a$. The actions of $a$ and $d$ there are inner, given in each case by $x=da$ since $a,d$ are central in their own centralizers. In particular $x$ projects into $M_d$ and the action at $a$ is a nonidentity inner involution. We have not yet assumed $x\in K_a$.

The group $C_{R_d}(a)$ maps onto $Q_d$ since $a=d x$ centralizes $Q_d$ modulo the odd kernel, and each fixed odd fiber has a fixed member. Its action on $M_a$ has odd kernel and is contained in the pencil (17) by (19). The image in $Q_d$ of this odd kernel is normal and odd, hence trivial since $O(Q_d)\le O(X_d)=1$. Thus $Q_d$ is a quotient of an elementary abelian group of order at most $q$. For the reverse direction we first verify $x\in K_a$ in §6. This avoids treating an element inducing an inner action as itself belonging to the component.

## 5. Maximum elementary groups admit no outer action

Put $s=\lfloor n/2\rfloor$, $l=n-s$ and $m=fsl$. An elementary abelian group of order $2^m$ in $\operatorname{Aut}(S)$ lies in $S$, and is an upper rectangular group on blocks $s,l$ or $l,s$ up to determinant-one conjugation. Every involution of $S$ belongs to such a group. No elementary subgroup of $\operatorname{Aut}(S)$ is larger.

Inside $S$ the proof of [Rectangle §2](Rectangle.md) applies verbatim with $n$ positions and maximum $sl$. At equality the disjoint sets of first and second indices have sizes $s,l$ in some order, and all the first indices precede the second ones. Each size is at least two so the row and column comparisons there apply. For $1+N$ extend its image to an $s$-space in its kernel and use that rectangle.

For the outer assertion, let $P$ be elementary of rank at least $m$. Then $P_0=P\cap S$ has rank at least $m-2$ by the field and duality projections. Suppose $\alpha\in P$ is outer. It centralizes $P_0$. An involution outside $S$ has either nontrivial field change or a duality part, since the diagonal quotient is odd.

With nontrivial field change use the unique involutory unipotent representatives of $P_0$. They form a group by Sylow lifting. In a triangular basis subtract identity and span over $k$. This commuting span has dimension at most $sl$ by the weight argument of Rectangle §2. The individual differences are fixed by an additive semilinear operator with that field change, using conjugation by a semilinear map, or the same with transpose in the duality case because these matrices are self-inverse. A list of fixed vectors independent over the fixed field is independent over $k$, by normalizing a shortest dependence and subtracting the conjugate dependence. Thus $\operatorname{rank}P_0\le m/2<m-2$.

A pure duality gives a nonsingular symmetric bilinear form $b$ by squaring the action and rescaling as in [Linear §3](../../HighRank/balance/Linear.md). The unipotent representatives in $P_0$ preserve $b$ exactly, since the multiplier has square one. If $b$ is nonalternating, write $\ell(v)=\sqrt{b(v,v)}=b(c,v)$. Then $c$ is fixed. If $c$ is nonsingular, restrict faithfully to the symplectic space $c^\perp$. If $c$ is singular, $b+\ell\otimes\ell$ is alternating nondegenerate and preserved. Nondegeneracy follows since a radical vector would be a multiple of $c$ and $\ell(c)=0$. Thus in every case use a symplectic space of dimension $2s$.

In that space take a symplectic Sylow group as in [Symplectic §1](../../HighRank/balance/Symplectic.md). Its projection to the first $s$ coordinates gives rank at most $f\lfloor s^2/4\rfloor$ for $P_0$ by the same weight argument. Its kernel has rank at most $fs(s+1)/2$ from the symmetric upper blocks. If the first projection is nontrivial, subtract at least $f$ from this latter bound, since invariance under a nonscalar unitriangular matrix cuts out a proper $k$-subspace of symmetric matrices by testing $vv^{\mathsf T}$. For even $n$ we have $s\ge3$, and
$$
             s^2-s(s+1)/2-\lfloor s^2/4\rfloor+1\ge2 .
$$
For odd $n$ the analogous difference with $s(s+1)$ in place of $s^2$ is at least two already at $s=2$. With trivial first projection the gap is at least two in both cases. Since $f\ge2$, all the bounds give rank strictly less than $m-2$. This proves §5.

## 6. A common rectangle in the original group

Take a maximum rectangle through the image of $x$ in $M_d$. Lift it to an elementary group $A\le K_d$ containing $x$. Since $a=d x$, the group $A$ centralizes $a$. It acts faithfully on $M_a$ since $R_a\cap K_d$ is odd by §3. By §5 its action lies in $M_a$. To ensure actual membership, consider $A$ in $X_a$ as a subgroup of $M_a\times Q_a$. We must still exclude a nonzero second projection.

Choose a Sylow lift $E$ of the product of the rectangle and $Q_d$ in $H_d$ containing $A$. Then $E=A\oplus T$ with $T=E\cap R_d$, and $d\in T$ by centrality. We have $a=d x\in E$ and $E\le H_a$. The action of $T$ at $a$ is in the single pencil from (17) and (19), injectively since $R_d\cap R_a$ is odd. In particular $E$ maps to $M_a\times Q_a$ in $X_a$. The $Q_a$ projection is injective on $T$ by (14), since every nonidentity member of $T$ is matched with $d$. Write $T_1$ for that projection. The whole $Q_a$ projection of $E$ centralizes the image of $d$. We claim
$$
                  |C_{Q_a}(\bar d)|_2\le |Q_d|=|T_1| .          \tag{21}
$$
Indeed $C_{R_a}(d)$ maps onto $C_{Q_a}(\bar d)$ by odd fibers. It acts at $d$ inside a pencil by (19). A Sylow 2-subgroup thus maps in $X_d$ into $M_d\times Q_d$ and injects on projection to $Q_d$, by (14) now used at $d$. This proves (21). In particular the full second projection of $E$ at $a$ is $T_1$.

Write $A_a$ for the image of the action of $A$ on $M_a$. By §5 this is a full rectangle. Our $A$ projects to a graph over $A_a$ with a homomorphism $\phi:A_a\to T_1$. Let $j$ be the rank of the difference of the action of $d$ on $M_a$. The element $x=d a$ has the same action, so $A_a$ contains an element of this rank. Every $c\in T_1^\#$ is the second coordinate of a member of $T^\#$, hence
$$
             z c\in\Delta_a\quad\text{for every }z\in M_a
                    \text{ of involution rank }j.             \tag{22}
$$
Indeed the initial member acts by a nonzero member of the pencil and all rank-$j$ involutions are conjugate in $M_a$. In a Jordan basis one can correct a determinant by scaling both coordinates of one two-block, since every field unit is a square. The action of $M_a$ fixes $c$. Each involution over this image is in $\Delta$ by Sylow conjugacy through $U_a$.

Consequently $\phi$ vanishes on every rank-$j$ member of $A_a$. Otherwise (22) puts a nonidentity member of $A$ in $\Delta$, contradicting (14) at $d$. These rank-$j$ matrices generate the additive rectangle. For any nonzero scalar multiple of a matrix unit take $j$ disjoint positions including that unit and subtract two rank-$j$ matrices there differing only in its coefficient. The two nonzero coefficients with prescribed difference exist since $q>2$. Thus $\phi=0$, proving $A\le K_a$.

In particular $x\in K_a$. Now $\bar d$ centralizes $Q_a$, so $C_{R_a}(d)$ surjects onto $Q_a$. As in §4 its kernel on the opposite action is odd, hence has trivial image in $Q_a$. Thus $Q_a$ is elementary and (21) and $T_1\le Q_a$ give $Q_a=T_1$. The image of $E$ is all of $A_a\times Q_a$. Set $T'=R_a\cap E$. This proves the two decompositions. Projection of $T'$ to $A$ at $d$ is an injection since $R_a\cap R_d$ is odd. Its image is in the pencil (17), yielding (15) in additive notation with $X$ the matrix parameter of $x$. Projection to $T$ is also an isomorphism since $A\cap T'=1$.

## 7. Centralizer

The centralizer in $\operatorname{Aut}(S)$ of a full rectangle is the rectangle. In semilinear projectivities use its common image, test multiples for the field change and use matrix units for equal scalar diagonal blocks. A duality exchanges the common-image and common-kernel types of rank-one spaces and cannot centralize both, as both block sizes are at least two. Hence $C_G(E)\le H_d$ maps in $X_d$ onto precisely the rectangle times $Q_d$, already the image of $E$. Its kernel there is odd and centralizes $E$, proving $C_G(E)=E\times O(C_G(E))$.

[CrossingShears](CrossingShears.md) completes the proof.

