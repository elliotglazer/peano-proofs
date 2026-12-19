# Balance on alternating simple sections

This note concerns the local problem in [the canonical lift argument](../lifting/Universal.md). It gives the full intersection for almost simple alternating groups and a version allowing central 2-covers and incomplete centralizer images. The proof only uses finite permutation groups and elementary group calculations. It does not require a table of Schur multipliers.

Write $O(D)$ for the largest normal odd-order subgroup of $D$, $V^\#=V\setminus\{1\}$ and $x^a=a^{-1}xa$. Let $S=A_n$, $n\ge5$, and let $S\le X\le\operatorname{Aut}(S)$. For a four-group $V\le X$ put
$$
            \Delta_X(V)=\bigcap_{v\in V^\#} O(C_X(v)).
$$

## 1. The full intersection

**Theorem A.** One has $\Delta_X(V)=1$ except in the following case. There is a common set $D$ of three fixed letters. All the other $4k$ letters form $k\ge1$ regular four-orbits under $V$. In this case $n=4k+3$, $V\le A_n$ and $\Delta_X(V)=A_D$ has order three. The action on $A_D$ of $C_X(V)$ is trivial for $X=A_n$ and has order two for $X=S_n$. An element acts by inversion precisely when its restriction to $D$ is odd.

**The automorphism issue.** We include the small-degree argument because an arbitrary four in $\operatorname{Aut}(A_6)$ is allowed. The following proof of the letter action extends [the argument for $n\ge7$](../../B5/Alternating.md#1-elementary-facts-used-in-recognition). Conjugation by $S_n$ is faithful on $A_n$ since a permutation centralizing every three-cycle preserves all triples and hence fixes every letter. For an element of order three with $j$ disjoint cycles its centralizer in $A_n$ has order $3^j j!(n-3j)!/2$. Indeed one can rotate each cycle, permute the cycles and permute spare letters. An odd centralizing permutation is available by exchanging two cycles or, for $j=1$, two spare letters. For $n\ge7$ the case $j=1$ uniquely maximizes this expression. At $j=2$ use $(n-3)(n-4)(n-5)>6$. For $j\ge3$ use $(3j-3)!>3^{j-1}j!$, by induction from $j=3$. For $n=5$ only $j=1$ occurs. For $n=6$ there are two classes, each of size forty by this count. Thus the subgroup of automorphisms preserving single cycles has index at most two in every case, with equality possible only at six.

An automorphism preserving single cycles permutes their cyclic subgroups, equivalently the triples. Distinct triples meet in two letters precisely when the subgroups do not commute and a product of generators does not have order five. In fact disjoint triples commute, one common letter gives a five-cycle, and two common letters give noncommuting cycles moving at most four letters together. The maximal cliques for the relation of meeting in two letters are the triples through a pair and the triples in a four-set. Starting with $abc,abd$, any third triple missing the common pair must be $acd$ or $bcd$, forcing the clique into these four letters. The two sizes $n-2,4$ distinguish the types except at six. There the graph joining cliques with intersection size two is the incidence graph of pairs inside four-sets. It is connected since any two pairs lie in a common four-set. Thus the two types are preserved or exchanged globally. Complementation on triples at six exchanges them. After composing with this map if necessary, the permutation of triples permutes pairs and respects their adjacency by intersection. In the graph of pairs the largest cliques are the stars of individual letters, since a clique without a common letter is a triangle and $n-1>3$. This recovers a permutation of the letters, and hence of the triples.

After removing that permutation, the action on triples is identity or, at six, complementation. Either commutes with every letter permutation. Equivariance of conjugation therefore makes the actions of $g$ and its image on triples identical for every $g\in A_n$. This action is faithful, so the automorphism is identity. This proves $\operatorname{Aut}(S)=S_n$ except possibly at six, and in that case $[\operatorname{Aut}(S):S_6]\le2$. In particular $\operatorname{Out}(S)$ is always a 2-group.

**The odd core at a permutation involution.** For any involution $v\in S_n$ let $d$ be the number of its transpositions and $D_v$ its set of fixed letters. We have
$$
 O(C_{A_n}(v))=
 \begin{cases}
   A_{D_v} & |D_v|=3,\\
   1 & |D_v|\ne3.
 \end{cases}                                                     \tag{1}
$$
Indeed the even flips of the $d$ pairs form a normal 2-subgroup of $C_{A_n}(v)$. Every normal odd subgroup centralizes these flips by coprime normality. For $d\ge3$ the flips distinguish every pair from every other, so that subgroup preserves each pair. For $d=1,2$ the permutation group on the pairs has 2-power order, giving the same assertion. The subgroup acts trivially on each pair by oddness. Its action on the fixed letters is normal in the full symmetric group there, since any odd permutation can be corrected by one flip. An odd normal subgroup of a symmetric group is contained in the alternating group. In degree at least five it is trivial by simplicity, and in degree four the conjugates of a three-cycle generate the alternating group, so it is again trivial. In degrees at most three the only nontrivial possibility is $A_3$. This subgroup is indeed normal when there are three fixed letters.

For $v\in X\cap S_n$ the odd core of $C_X(v)$ lies in $A_n$ since $X/A_n$ is a 2-group. It is exactly the group in (1), by characteristicity of $O(C_{A_n}(v))$ in $C_{A_n}(v)$. When $n=6$, every four in $X$ meets $S_6$ nontrivially and that involution fixes an even number of letters. Formula (1) therefore suffices even for a four containing exceptional automorphisms.

For all other $n$, (1) applied three times shows that a common nonidentity odd element forces the three fixed sets to coincide and have size three. Conversely this condition gives the full $A_D$ in the intersection. The action outside $D$ is free, so all involutions are even. A permutation centralizing $V$ on the complement of $D$ permutes regular orbits and acts by translations after matching their origins. Both translations and exchanges of regular orbits are even. Its sign on the entire set is therefore its sign on $D$, and the action on the three-cycle is determined by that sign. This proves Theorem A.

## 2. What survives passage through a central cover

The next observation applies also to other simple groups. Suppose $L/Z(L)=S$ with $L$ perfect and $Z(L)$ a 2-group. An automorphism trivial on $S$ is identity because the central correction is a homomorphism on a perfect group. We use the induced action to identify automorphisms of $L$ with their images in $\operatorname{Aut}(S)$.

If $f$ is an involutory automorphism, put $D_f^*=\overline{C_L(f)}\le C_S(f)$, where a bar denotes projection. The homomorphism on the preimage of $C_S(f)$ taking $x$ to $x^{-1}x^f$ has image in $Z(L)$ and kernel $C_L(f)$. Thus $D_f^*$ is normal in $C_S(f)$ with abelian 2-group quotient, whether or not $f$ centralizes $Z(L)$. Also
$$
              \overline{O(C_L(f))}\le O(D_f^*)\le O(C_S(f)).
                                                                    \tag{2}
$$
Suppose $y$ is an odd-order automorphism commuting with $f$ and $[C_L(f),y]\le O(C_L(f))$. If $y$ acts on $S$ by an inner automorphism, it has image in $D_f^*$ by oddness. This image is central modulo $O(D_f^*)$ and has odd order, so is trivial modulo that subgroup. This uses the fact that an odd central subgroup in the quotient would have a normal odd preimage. Hence the image lies in $O(C_S(f))$.

For alternating $S$ the inner condition on $y$ is automatic. The conclusion of Theorem A therefore applies to any group of such odd automorphisms simultaneously satisfying the commutator condition for the three members of a faithfully acting four. In particular their images **all lie in one cyclic group of order at most three**. This remains true for the group generated by any number of these images.

For clarity, one frequent source of the commutator condition is an ambient group $J$ on which a given $f$ acts, with $L\trianglelefteq J$ or simply $y$ normalizing $L$. If $y\in O(C_J(f))$ then $[C_L(f),y]$ lies in the intersection of $C_L(f)$ with this normal odd subgroup, hence in $O(C_L(f))$. No surjectivity of $C_L(f)\to C_S(f)$ is asserted.

## 3. The local normality version and the obstruction on two components

Retain $L$, the alternating quotient, and a nonidentity $y$ as in §2, with a four acting faithfully on $L$. Identify the three images of that four with permutations. Let $u,g$ be distinct nonidentity members. Write $u_i,g_i$ for their restrictions to the $i$-th regular orbit, fixing all other letters. We prove two further assertions.

1. If a subgroup $T\le\operatorname{Aut}(S)$ containing the four is normalized by $D_u^*$ and $y\in O(C_S(v))$ for each involution $v\in T$, then $k=1$ and $S=A_7$.
2. If $[C_L(u),g]\le O(C_L(u))$, that case is impossible for **every** $k$.

Here and below in (1) the condition at $v$ denotes membership of the image of $y$. It suffices that $[C_L(v),y]\le O(C_L(v))$ for actions on $L$ inducing all those involutions, by §2. Also (1) applies if $T$ is obtained by projecting a group with odd kernel. Any involution of $T$ is the image of an involution, by considering the 2-part of a preimage of its order-two subgroup. It is enough to take $T$ to be the image of a subgroup centralizing just $u$.

**Proof.** Theorem A and §2 give the regular orbits and $y\in A_D^\#$. Fix one orbit and put $p=u_i,\ q=g_i$. Choose a transposition of one of the two $p$-pairs, multiplied by a transposition on $D$. Call this even permutation $h$. Then
$$
                 p^h=p,\qquad q^h=pq .
$$
Take arbitrary lifts $P,Q,R$ of $p,q,h$ in $L$. Their squares are central, as are $[P,Q]$ and $[P,R]$, whose squares are one. Put $W=Q^R Q^{-1}$. It is another lift of $p$, and $W^R=W^{-1}$ since $R^2$ is central. Because $Q^2=(WQ)^2$, expanding with the central commutator gives
$$
              W^2=[W,Q]=[P,Q],\qquad
              [P,R]=[W,R]=W^{-2}=[P,Q].
                                                                    \tag{3}
$$
Consequently $QR$ commutes with $P$. Any lift of the permutation $u p$ on the other letters commutes with all lifts of the alternating group on these seven letters. In fact the supports are disjoint downstairs, so commutation upstairs is a central-valued homomorphism factoring through the perfect seven-letter alternating group. Every lift of $u$ therefore commutes with $QR$. Since the automorphism inducing $u$ is conjugation by such a lift, $qh\in D_u^*$.

The commutator $[g,qh]$ is exactly $p$. Under (1) this is an involution of $T$, so it can fix just the same three letters as $u$, forcing $k=1$. Under (2) the commutator projects from an odd group and cannot be $p$. This proves both assertions, using only an actual centralizer of lifts.

In particular, (2) applies where the local reduction on two active components forces $[C_L(f),V]\le O(C_L(f))$ for all $f\in V^\#$. On a single active component (1) suffices, and there is still only **one** possible cyclic image of order three.

### A stronger consequence when the lifts commute

In the surviving $A_7$ case, if lifts of two different members of $V^\#$ commute then $Z(L)=1$. Indeed (3) gives a lift $W$ of $p$ with square one. If $Z(L)\ne1$, divide by a subgroup of index two in it. In this perfect quotient all lifts of every double transposition are involutions, since they are conjugate downstairs and two lifts differ by a central involution. A Sylow 2-subgroup of $A_7$ is dihedral of order eight. Explicitly take the symmetries of a square on four letters and correct sign by a transposition on two other letters. The subgroup has order eight, the 2-part of $7!/2$. Lift two reflecting generators whose product has order four. Both lifts square to one and their product has fourth power one, since its square lies above a double transposition. Hence they generate a dihedral subgroup of order eight, by the normal form for two involutions, and the full preimage is its direct product with the central kernel. Transfer to the projection onto that kernel is nontrivial on the central involution, since the Sylow subgroup has odd index and the central element fixes every coset. This contradicts perfectness. This last test only needs transfer defined by multiplying the kernel coordinates from the right coset decomposition, as in [Part I, Chapter 2](../../OddOrder/02-solvable.tex).

## 4. Tight embedding and extra involutions in a single almost simple group

Suppose $U\le X$ contains $V$, $y\ne1$ is odd, centralizes $U$ and belongs to $O(C_X(v))$ for every involution of $U$. It suffices that $C_U(u)\trianglelefteq C_X(u)$ at **one** $u\in V^\#$. This holds in particular if $U$ is tightly embedded, meaning that $|U\cap U^a|$ is odd whenever $a\notin N_X(U)$. In this application take $L=S$ and $T=C_U(u)$ in §3. We obtain $S=A_7$. Write $B$ for the remaining four letters. Then
$$
    y\in A_D^\#,\quad
    V=\{1,\text{ the three doubles on }B\},\quad
    V\le U\le A_B\times A_D .                                    \tag{4}
$$
Indeed $U$ preserves the two supports since it centralizes $y$, and lies in $S_B\times A_D$. Every involution of its projection on $B$ is a double by (1) and lifting over the odd kernel. A subgroup of $S_B$ containing $V$ and containing an odd permutation would have a transposition. To see this use $S_B/V=S_3$ on the three doubles, where each order-two coset outside the cyclic subgroup of order three contains a transposition of $B$. This gives (4).

Modulo $V$ the choices in (4) are the subgroups of $C_3\times C_3$. Equivalently $U$ is $V$, $V\times A_D$, $A_B$, $A_B\times A_D$, or the inverse image of the graph of either isomorphism $A_B/V\to A_D$. All meet the odd-element condition. In $A_7$ all are tightly embedded. In $S_7$ precisely the two nontrivial graphs fail tight embedding. Indeed any common involution forces the conjugator to preserve $B$. The resulting block stabilizer acts on both cyclic factors by the respective signs on $B,D$, which agree in $A_7$. In $S_7$ a transposition on $D$ centralizes $u$ and inverts only the second factor. Thus it sends each graph to the other with common four. The local condition at $u$ alone still holds since $C_U(u)=V$ there.

Suppose in addition that $x\in C_U(u)$ is a 2-element and $t,b\in X$ are involutions with
$$
 [x,t]=u,\qquad [u,t]=1,\qquad [b,U]=[b,t]=1,\qquad y^b=y^t=y^{-1}.
                                                                    \tag{5}
$$
Then $x\in V\setminus\langle u\rangle$. Both $t,b$ preserve $B,D$, and on $D$ they are the same transposition $C$ because they commute and invert $y$. On $B$ the involution $t$ induces the transposition of the two doubles other than $u$ and hence is itself a transposition there. Write $u=AB'$ as the two transpositions on $B$, with $t=AC$. Since the centralizer of the regular four in $S_B$ is the four, $b$ is odd and $X=S_7$. The $B$-part of $b$ is $1$ or $u$ by commutation with $t$. Centralization of $U$ by $b$ forbids an $A_D$ kernel. It also forbids either graph, since the $B$-part of $b$ acts trivially on $A_B/V$ and its $D$-part inverts $A_D$. Thus $U=V$ or $A_B$. In the latter case $b=C$ since $C_{S_B}(A_B)=1$.

These conditions have genuine local models. For example use $B=\{1,2,3,4\}$, $D=\{5,6,7\}$ and
$$
       U=V,\quad y=(5\,6\,7),\quad u=(1\,2)(3\,4),\quad
       x=(1\,3)(2\,4),\quad t=(1\,2)(5\,6).
$$
Either $b=(5\,6)$ or $b=u(5\,6)$ works in $S_7$. Hence the local assertions through (5) alone cannot exclude this case. Additional conditions coming from a common lift must be used for that purpose.

## 5. Bounds and dependencies

The proofs use the alternating simplicity and elementary generation argument of [the earlier note, §1](../../B5/Alternating.md#1-elementary-facts-used-in-recognition), the semidirect and transfer calculations of [Part I, Chapter 2](../../OddOrder/02-solvable.tex), and the table interpretation of [Part I, Chapter 1](../../OddOrder/01-arithmetic.tex). Part I references are at revision d569d99db39c943f120813d6bd173989c65785e9. The auxiliary permutation degree $n$ is bounded by $|S|$, the acting permutations by $n!$, and the tables, letter subsets, cliques and central quotients are finite lists of these or of subgroup masks in the input groups. Products of conjugations or signs can use partial products in those tables. The inequalities on factorials and the order counts are ordinary inductions on these records. The lifting arguments use only multiplication in $L$ and projections to the given alternating group. No search over all possible central extensions or ambient groups is needed.

This settles the alternating input. The arguments do not infer the normality required in §3 from a projection of an arbitrary subgroup with no local normality in the original group.
