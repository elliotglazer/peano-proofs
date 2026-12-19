# B5 · Recognition from an alternating subgroup with centralizer of order twelve

**Status.** This is a proposed paper proof in the finite-table interpretation of $I\Sigma_1$. No machine verification or independent referee review is claimed. It proves one infinite family under the explicit local hypotheses below. It does not classify all standard subgroups with alternating simple quotient.

## The result

Let $G$ be a finite nonabelian simple group. Suppose $L\le G$ is isomorphic to $A_m$, $m\ge12$. Put $C=C_G(L)$, and assume

1. $C\cong A_4$,
2. $N_G(C)=N_G(L)$, and
3. $C\cap C^g$ has odd order whenever $g\notin N_G(C)$.

Then $G\cong A_{m+4}$. In particular a tag-1 certificate exists. The construction below gives the relabelling. The proof uses neither odd-order solvability nor an assumption about previously classified sections.

The hypotheses hold for the natural $A_m$ in $A_{m+4}$. Its centralizer is $A_4$ on the complement. The common normalizer is the even part of the product of the two symmetric groups. Different four-sets have at most three common letters. Distinct $m$-sets have at least $m-4$ common letters, so their alternating groups do not commute. Thus this instance also satisfies the full [standard-subgroup predicate](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Foundations/FullStandardCore.lean). For the theorem we need only the three assumptions displayed above.

The argument has three parts. It forces fusion of a centralizer involution into $L$, identifies a copy of $A_{m+4}$ with the full centralizer of one double transposition, and proves that such a copy exhausts the simple overgroup.

We write $x^g=g^{-1}xg$ and use right actions on cosets. A double transposition is the product of two disjoint transpositions, and a quadruple transposition is the product of four. When a subgroup has a specified permutation representation, these terms refer to that representation.

## 1. Elementary facts used in recognition

**Alternating groups.** Three-cycles generate $A_s$ because transpositions occur in pairs in an even word, and even a disjoint pair is a product of two three-cycles. For $s\ge5$, any nontrivial normal subgroup contains a three-cycle. Indeed choose a nonidentity element $g$ sending $a$ to $b\ne a$ and a three-set $\{a,b,c\}$ not preserved by $g$. If every such set were preserved, $g$ would just transpose $a,b$. The commutator with a cycle on this set is a nonidentity product of two three-cycles with distinct intersecting supports. Thus it is a three-cycle, a double transposition or a five-cycle. A double transposition $(a\,b)(c\,d)$ multiplied by its conjugate under $(a\,b)(d\,e)$ gives a three-cycle. For the five-cycle $(a\,b\,c\,d\,e)$ compare the cycle on $a,b,c$ with its image on $b,c,d$ by multiplying one by the inverse of the other. This gives a three-cycle. All three-cycles are conjugate by even permutations, using the two spare letters to correct parity. This proves simplicity and hence perfectness. The double transpositions also generate by normality. Two involutions of the same cycle shape are conjugate in $A_s$, since one constituent transposition centralizes the involution and can correct parity.

**Automorphisms.** For $s\ge7$, $\operatorname{Aut}(A_s)=S_s$ acting by relabelling. Among elements of order three, single cycles have largest centralizer. For $k$ disjoint three-cycles the order is $3^k k!(s-3k)!/2$, by permuting the cycles, rotating them and permuting unused letters. There is always an odd centralizing permutation, interchanging two cycles or two spare letters. For $k=2$ the comparison follows from $(s-3)(s-4)(s-5)>6$. For $k\ge3$ use $(3k-3)!>3^{k-1}k!$, starting at $k=3$ and multiplying three successive factors for the step.

Thus automorphisms act on cyclic subgroups supported on triples. Two distinct triples share a pair precisely when the subgroups do not commute and a product of generators does not have order five. Intersection in one point gives a five-cycle, and disjoint triples commute. In this graph of triples the largest cliques are exactly the $s-2$ triples through a common pair. Indeed starting with $abc,abd$, a third triple missing the common pair must be $acd$ or $bcd$, forcing the whole clique into those four letters. Two distinct pair cliques meet exactly when the pairs share a letter. In the resulting graph of pairs the largest cliques are the stars of individual letters, as any clique without a common letter is a triangle. These incidences recover the permutation of letters. After removing its effect, an automorphism fixes all triples. Conjugation on the triples then gives the same permutation for each $g$ and its image, forcing equality by faithfulness. For $A_4$, the four subgroups of order three furnish the same faithful letter action, so $\operatorname{Aut}(A_4)=S_4$. The centralizer in $S_s$ of $A_s$ is trivial for $s\ge4$, since the stabilizer of a letter fixes only that letter.

**A small centralizer calculation.** Let $a$ be a nonidentity involution in $S_m$, with $k$ transpositions and $\ell=m-2k$ spare letters. Write $B_a=C_{A_m}(a)$. Then
$$
C_{S_m}(B_a)=\langle a\rangle\times Z(S_\ell)
$$
where $S_\ell$ acts on the spare letters. For $k\ge3$ the even flips of the $k$ pairs distinguish the pairs by which flips move each letter. An element centralizing these flips preserves every pair. Permutations of the pairs are even, so the flips chosen by a centralizing element have to be constant across pairs. The projection of $B_a$ on spare letters is $S_\ell$ since any odd permutation can be accompanied by one flip. For $k=1,2$ the spare alternating group is transitive with trivial centralizer there. The full pair centralizer on the moved letters occurs as projection, again by parity correction. For two pairs that centralizer contains both independent flips and the interchange of the pairs, giving precisely the claimed centralizer. The only exceptional extra factor occurs for $\ell=2$.

If $k$ is even and $B_a$ has a normal elementary abelian subgroup $V$ of order four containing $a$, then $k=2$. For $k\ge4$ the action on $V$ fixes $a$, hence has order at most two. The derived subgroup of $B_a$ centralizes $V$. It contains the alternating permutations of the pairs and every even flip, since commutators of a flip of two pairs with a permutation of pairs generate all such flips. As above $V$ must act by constant flips on the moved points and by even permutations on the spare ones. Its projection on the spare letters would have order two and be normal in $A_\ell$, impossible since the center of $A_\ell$ has no involution for any $\ell$.

**Dihedral calculation.** For involutions $x,y$, write $r=xy$. Conjugation by $x$ or $y$ inverts $r$, and conjugation by $r^a$ sends $x$ to $xr^{2a}$. If $|r|$ is odd the two involutions are conjugate in their generated subgroup. For $|r|=2e$ put $w=r^e$. Then $w$ is an involution commuting with both, and $xw,yw$ are conjugate respectively to $x,y$ for $e$ even and to $y,x$ for $e$ odd.

## 2. Forcing fusion

Let $N=N_G(L)=N_G(C)$ and let $V$ be the normal four-subgroup of $C$. Conjugation, using the inverse if required for the homomorphism convention, identifies $N$ with a subgroup of $S_m\times S_4$ via projections $\pi,\sigma$. Indeed the kernel of $\pi$ is $C$, and $C$ acts faithfully on itself by conjugation. The image contains $A_m\times A_4=L\times C$, and $[N:L\times C]\le2$ by the kernel of $\pi$.

Let $\mathcal D$ be the class of a nonidentity element of $V$. All three are conjugate in $C$. Every $y\in\mathcal D$ belongs to a unique conjugate $C_y$ of $C$, by assumption 3. Attach $L_y,V_y,N_y$ by the same conjugation, well-defined by assumption 2. Thus $C_G(y)\le N_y$, $N_G(V_y)=N_y$, and
$$
[C_G(y):L_y]=4\text{ or }8
$$
by the orbit of size three under $N_y$. In particular any subgroup of $C_G(y)$ generated by elements of order three lies in $L_y$.

Suppose for contradiction $\mathcal D\cap L=\varnothing$. Then $\mathcal D$ misses every $L_y$. Whenever $a\in\mathcal D$ centralizes $C$, the group $C$ lies in $L_a$ by the preceding index calculation. This is impossible since $C$ contains members of $\mathcal D$. Thus **no member of $\mathcal D$ centralizes $C$**, and the same holds for its conjugates.

### 2.1. The intersection with the normalizer

We first show that a member $y$ of $\mathcal D$ centralizing $V$ must belong to $V$. Assume otherwise. The action of $V$ on $V_y$ fixes $y$, so a nonidentity element of $V$ centralizes $V_y$. Hence $V_y\le N$. As $V$ and $V_y$ normalize each other with trivial intersection they commute. Both $\pi$ and $\sigma$ are injective on $V_y$, the first by trivial intersection and the second by the conclusion about centralizing $C$.

For $a\in V_y-\{1\}$ the group $C_L(a)$ normalizes $V_y$ and acts trivially on its $\sigma$ image, so it centralizes $V_y$. Thus
$$
\pi(V_y)\le C_{S_m}(C_{A_m}(\pi(a))).
$$
By §1 the only possibility is two spare letters and the right side of order four. Equality then puts a single transposition in $\pi(V_y)$. Applying the same argument to a lift of that transposition gives a centralizer of order two, a contradiction.

Now take $y\in N\cap\mathcal D$ not centralizing $V$. It induces a transposition on the three nonidentity elements of $V$ and fixes just one of them, say $t$. Then $V_y\cap N=\langle y\rangle$. Otherwise $V_y\le N$ and its action on $V$ has nontrivial kernel, giving a member of $\mathcal D$ centralizing $V$ and outside $V$. Also $\pi(y)$ is an odd involution, since an even image puts $y$ in $L\times C$, whose involutions centralize $V$.

Choose $h\in L$ so $y'=y^h$ has a different but commuting first projection. For a single transposition use a disjoint one, and for at least two transpositions change the pairing of four letters. The conjugator can be made even by multiplying by a commuting transposition. Since the second projections agree, $y'$ commutes with $y$. Thus $t,y'$ both normalize $V_y$ and fix $y$. Neither belongs to $V_y$ by the intersection calculation. By the first paragraph of this subsection applied to $V_y$, both act nontrivially there. Their product $ty'$ centralizes $V_y$. Yet $ty'$ is conjugate to $y'$ by a member of $V$, since $y'$ interchanges the two nonidentity elements of $V$ different from $t$. It follows $ty'\in V_y\cap N=\langle y\rangle$, impossible from the first projection. We have proved
$$
N\cap\mathcal D=V-\{1\}.
$$

### 2.2. Transfer and separated involutions

Two members of $\mathcal D$ attached to different fours have product of odd order. Otherwise the central involution $w$ from §1 has $xw,yw\in\mathcal D$, and $xw\in N_x$, $yw\in N_y$, forcing $1\ne w\in V_x\cap V_y$.

The normalizer $N$ controls fusion of its involutions. If $a,a^g\in N$ are involutions and $g\notin N$, take $x,y\in V-\{1\}$ fixed by $a,a^g$ respectively. Then $x^g,y$ are conjugate inside $C_G(a^g)$ by the odd-product assertion. Adjusting $g$ by that conjugator takes $x$ to $y$, hence belongs to $N$, without changing $a^g$.

A Sylow 2-subgroup $S$ of $N$ contains $V$, and $S\cap\mathcal D=V-\{1\}$ gives $N_G(S)\le N$. Hence $S$ is Sylow in $G$ by the normalizer condition in a 2-group. If $[N:L\times C]=2$, let $\epsilon$ denote this sign quotient. Its nontrivial coset contains an involution $a$, since multiplying by $L\times C$ gives a transposition in the first projection and either a transposition or identity in the second. Transfer $\epsilon$ to $G$. Explicitly use representatives $r$ of $N\backslash G$, write $rg=k_r r'$ with $k_r\in N$, and take the product of $\epsilon(k_r)$. The permutation of the representatives proves multiplicativity. At $a$ the two-cycles contribute 1, the fixed cosets all contribute $-1$ by fusion control, and their number is odd since $[G:N]$ is odd. This contradicts perfectness. Thus
$$
N=L\times C.
$$

Call an involution $b=l u$ mixed if $l\in L-\{1\}$ and $u\in V-\{1\}$. It lies in just one conjugate of $N$. Indeed, if it also lies in another $N_j$, it centralizes both $V$ and $V_j$ by the direct products. For any two different nonidentity $u,u'\in V$, both are conjugate inside $C_G(b)$ to a given nonidentity element of $V_j$ by odd products. Thus $bu=l$ and $bu'=luu'$ would be conjugate, contradicting fusion control in $N$. Here conjugates of $N$ are indexed by conjugates of $V$ since $N\cap\mathcal D$ recovers $V$.

Finally choose an involution $a\in L$, and any $y\in\mathcal D$. Their product has even order $2e$ since they are not conjugate. For $w=(ay)^e$ with $e$ even, $yw\in\mathcal D\cap N_y$, so $w\in V_y-\{1\}$. Hence $a\in N_y$, and $a$ commutes with $y$. With $e$ odd, $yw$ is conjugate to $a$ and belongs to $N_y$, so it belongs to $L_y$ by fusion control (first move $a$ into $L_y$ by conjugating the whole copy of $L$). Then $w=y(yw)$ is mixed in $N_y$. Also $aw\in\mathcal D$ and $w$ centralizes $aw$, so $w\in N_{aw}$. Uniqueness of the mixed involution's normalizer gives $N_y=N_{aw}$ and $a\in N_y$. Again $a$ commutes with $y$. Thus $a$ centralizes the nontrivial normal closure of $\mathcal D$, impossible in a nonabelian simple group.

This proves $\mathcal D\cap L\ne\varnothing$. For $x$ in this intersection, $C\le L_x$ since $C$ is generated by three-cycles. Thus $C_x$ centralizes $C$, in particular a nonidentity member of $V$, and therefore $C_x\le L$ by the same index argument. Now $V_x\le L$ is a normal four in $C_L(x)$ containing $x$. Section 1 shows that **$x$ is a double transposition in $L$**.

## 3. Constructing the alternating subgroup

We use a permutation observation. Suppose a faithful $A_d\times A_4$ acts on $d+4$ letters, $d\ge8$, with commuting factors. Each nontrivial orbit of $A_d$ has size at least $d$ by simplicity and the bound $(d-1)!<d!/2$ on smaller permutation groups. Thus there is a unique such orbit $X$. The $A_4$ action preserves it and each nonidentity permutation induced by $A_4$ on $X$ fixes no point there by transitivity of $A_d$. If this action were nontrivial, its image would have order 3 or 12 (the only proper nonidentity normal subgroup of $A_4$ is its four, by conjugating the three involutions and the three-cycles). Hence the orbits on $X$ would have size at least three. The action of $A_d$ on this set of orbits would be trivial by their number, forcing just one orbit. But the centralizer of a transitive group has size at most the degree, too small for $A_d$. So $A_4$ acts faithfully on the remaining letters, requiring four. Thus $|X|=d$, and on the two disjoint sets the factors are the full alternating groups by parity and size. Section 1 also identifies the maps from their abstract letter labels, up to unique relabelling.

Apply §2 with $x$ a double transposition on the four-set $B$ of the letters of $L$. Write $D$ for the other $d=m-4$ letters and $A$ for a fresh four-set labelling $C$. We write $A_U$ for the even permutations on a letter set $U$. The group $A_D$ centralizes $x$ and lies in $L_x$ by generation by three-cycles. Consequently $C_x$ lies in $L$ and centralizes $A_D$, hence $C_x=A_B$. The subgroup $A_D\times C\le L_x$ gives the disjoint supports from the observation. We may label
$$
L=A_{B\cup D},\qquad L_x=A_{A\cup D}
$$
with matching labels on the common $A_D$, and with $C=A_A$ in the second group. The intersection is precisely $A_D$. Indeed it centralizes $C_x=A_B$ inside $L$.

Fix different letters $1,2$ of $D$. For every $i\in A\cup B\cup D-\{1,2\}$ take the cycle $p_i=(1\,2\,i)$ in whichever of the two copies contains these letters. For $i\in D$ the choices agree. We show
$$
p_i^3=1,\qquad (p_i p_j)^2=1\quad (i\ne j).
$$
Only $i\in A,j\in B$ requires proof. Choose a four-set $K\subset D$ avoiding $1,2$. A double transposition $s$ on $K$ belongs to $\mathcal D$ by conjugacy inside $L$. Its group $L_s$ contains both
$$
P=A_{A\cup(D-K)}\le L_x,\qquad Q=A_{B\cup(D-K)}\le L,
$$
since each is generated by three-cycles centralizing $s$. Here $s$ has identical labels in both copies. In $L_s$, the groups $P$ and $Q$ act on the complements of the disjoint supports of $A_B$ and $A_A$, respectively, by the observation applied to $P\times A_B$ and $Q\times A_A$. Indeed each four-set group lies in the other factor's large alternating copy. The overlap of the two large supports has size $m-8\ge4$ and contains the entire common $A_{D-K}$ on those letters. The two induced identifications of $D-K$ with this overlap agree, since their difference centralizes $A_{D-K}$ and the centralizer in the symmetric group is trivial. Thus inside $L_s$ the two cycles have the same ordered first two letters and distinct third letters. This gives the required relation.

Here is a finite order bound for these relations. For $b$ letters the generators $p_3,\ldots,p_b$ denote cycles or the corresponding elements of any group satisfying them. Let $a=p_b$ and $U$ be generated by the earlier ones. The following list of at most $b$ right cosets is closed under right multiplication by the generators:
$$
U,\quad Ua,\quad Ua^{-1},\quad Ua^{-1}p_i\quad(3\le i<b).
$$
For an old generator $v$, $av=v^{-1}a^{-1}$. For the last kind of coset the multiplications by $v$, by $a$, and by a different old generator $u$ give, respectively,
$$
Ua^{-1}v^2=Ua,\qquad Ua^{-1}va=Ua^{-1}v,\qquad
Ua^{-1}vu=Ua^{-1}v.
$$
The second uses $a^{-1}va=av^{-1}=v^{-1}a^{-1}v$ and the third uses $vu=u^{-1}v^{-1}$. This proves closure, since $a^3=1$. Inverses are squares. Starting at three letters yields the bound $b!/2$. The actual cycles generate $A_b$ by induction since they are transitive and the earlier ones generate the alternating group on $b-1$ letters.

Take now the subgroup of $G\times A_{m+4}$ generated by the pairs of the constructed elements and the actual cycles. Its second projection is onto and the order bound makes that projection an isomorphism. Its first projection has nontrivial image and hence is injective by simplicity. Write the resulting copy in $G$ as $H\cong A_{m+4}$. It contains both $L$ and $L_x$, with the prescribed letters. The centralizer in $H$ of $x$ has order $4m!$ by the permutation count. The centralizer in $G$ has order at most $8|L|=4m!$ by §2. Therefore $C_G(x)=C_H(x)$.

## 4. An overgroup lemma

Let $H=A_b\le G$, $b\ge16$, and suppose the centralizer in $G$ of one double transposition in $H$ is contained in $H$. We prove $G=H$. In this section $\mathcal X$ denotes the entire $G$-class of that element. No simplicity assumption on the overgroup will be needed.

### 4.1. Controlling the class in the subgroup

Put $k=\lfloor b/4\rfloor\ge4$. Take $E\le H$ to be the product of $k$ independent normal fours on disjoint four-sets. View $E$ as the sum of $k$ two-dimensional binary spaces. Weight counts nonzero coordinates. The vectors of weight one are precisely the doubles in $E$.

Put $K=N_G(E)$, $K_0=N_H(E)$. The latter acts by permutations of the four-sets and invertible binary transformations within the blocks, since the four-sets are the nonsingleton orbits. It contains permutations of the blocks and independent rotations of their three nonzero coordinates. In particular it is transitive on vectors of any fixed weight. Within this action any order-three transformation of rank two after subtracting the identity is a rotation in just one block. Indeed a nontrivial permutation of order three on the blocks has a three-cycle, which alone gives rank at least four, and an internal rotation contributes rank two. A transformation of rank one after subtracting the identity must act nontrivially in just one block, since even swapping two blocks gives rank at least two.

If $g\in G$ carries one double of $H$ to another double of $H$, then $g\in H$, by adjusting with $H$-conjugacy and using the centralizer hypothesis. Suppose $g\in K-K_0$. The image of any vector $v$ of weight one must have full weight. Otherwise a rotation in a zero block fixes $v^g$, and the rotation conjugated back fixes $v$. This conjugate lies in $K_0$ by the centralizer hypothesis. As an operator on $E$ its difference from the identity has rank two, so its image under that difference is a coordinate plane. Conjugation by $g$ takes this plane onto the plane of the original rotation. It therefore takes a double to a double, impossible.

It follows that the $K$-orbit of any weight-one vector consists exactly of weight-one and full-weight vectors, by transitivity under $K_0$. In the linear map given by $g$, each input plane projects invertibly to every output plane. Among full-weight inputs the number giving zero in the first output plane is
$$
a_k=(3^k+3(-1)^k)/4.
$$
Indeed these are sums of $k$ independently chosen nonzero vectors in the plane with sum zero, so $a_1=0$ and $a_{i+1}=3^i-a_i$. For $k\ge4$ one has $a_k>3(k-1)$ by direct comparison at four and the exponential formula. All those inputs would have to land on the $3(k-1)$ weight-one vectors with first coordinate zero. This contradicts injectivity and proves $K=K_0$.

We strengthen this to
$$
E^g\le H\quad\Longrightarrow\quad g\in H.
$$
Write $F=E^g$ and consider its elementary abelian action on the $b$ letters. An orbit of size $2^d$ contributes at most $d$ to the rank, since the induced faithful transitive abelian action on that orbit is regular. In a regular elementary abelian orbit of size at least four, every translation is even. If any two-letter orbits occur, subtract one from the sum of the contributions by parity. Compared to half the number of moved letters, each eight-letter orbit loses one rank, and any larger orbit loses at least four. The rank $2k$ and $b\le4k+3$ therefore exclude all larger orbits and allow at most one eight-letter orbit. With an eight there can be no two-letter orbits. The contribution $3+2t$ from the eight and $t$ four-sets is odd and at most $2k$ (the rank bound before rounding is $b/2-1$), so this is impossible as well.

With just four-sets and fixed points, $F$ is a full product of $k$ fours and is conjugate to $E$ in $H$ by relabelling, correcting parity on a four-set. Then use $K=K_0$. Otherwise there are $r$ two-letter orbits and $t$ four-sets. We must have $r+2t=2k+1$ and $F$ is the full product of the fours with the even flips of the pairs, by equality of dimensions. If $t>0$, an internal rotation on a four-set normalizes $F$. Conjugating back gives a rank-two order-three transformation from $K_0$ as above. Its moved plane is carried to a plane of doubles by $g$, forcing $g\in H$. If $t=0$, all $r=2k+1$ pairs can be permuted in $H$, acting faithfully on the even-flip space, since this action distinguishes every two-subset. Adjacent interchanges have rank one after subtracting the identity. Conjugating back to $K_0$ puts each within a single block, with adjacent generators in the same block since they do not commute. This embeds $S_r$ into the six-element group $\operatorname{GL}(2,2)$, a contradiction.

Every involution of $H$ lies in some $H$-conjugate of $E$, by pairing its constituent transpositions into doubles. Thus if $x$ is a double of $H$ and $x^g\in H$, take $E^h$ containing $x^g$ with $h\in H$. Then $E^{hg^{-1}}\le C_G(x)\le H$, proving $g\in H$.

### 4.2. An odd product argument on cosets

Act on the right cosets of $H$ by right multiplication. Write $H_i$ for a point stabilizer with its transported natural letters. The previous paragraph shows that every $x\in\mathcal X$ fixes a **unique** point, and $\mathcal X\cap H_i$ consists precisely of its doubles. In particular $C_G(x)$ fixes that point.

Suppose $x,y\in\mathcal X$ have different fixed points $i,j$ and $|xy|=2e$. The central involution $z=(xy)^e$ fixes both points. By §1, $xz$ and $yz$ are also in $\mathcal X$. In $H_i$ we have $z=x(xz)$ a product of commuting distinct doubles. Such a product is a double or a quadruple transposition, as is seen by separating the orbits of the two commuting involutions. Since $z$ fixes two points it cannot be a double. Hence it is a quadruple in $H_i$ and, by the same reasoning, in $H_j$. Its two constituent doubles in either factorization have disjoint supports.

Consider the set $\Lambda$ of points fixed by $z$ where it has this quadruple shape, preserved by $C_G(z)$. It contains $i,j$. In $H_i$ let $P$ be the abelian group of even flips of the four pairs of $z$ and let $B$ be the alternating group on the $b-8$ letters outside its support. These commute and centralize $z$. We claim that each double $p$ of $B$ sends every point of $\Lambda$ into its own $P$-orbit.

At $i$ this is immediate. At any other point $j'\in\Lambda$ take a double $q$ of $H_{j'}$ formed from two pairs of $z$. Both $q$ and $qz$ belong to $\mathcal X$. If $pq$ had odd order, conjugating $p$ to $q$ inside $C_G(z)$ would put $pz$ in $\mathcal X$, whereas in $H_i$ it has six transpositions. Hence $|pq|=2d$. Its central involution $w$ is a quadruple in both stabilizers by the preceding paragraph. It commutes with $z$, and differs from $z$ since $pw$ is a double and $pz$ is not.

In $H_{j'}$ the two doubles $qz,qw$ are disjoint from $q$ and commute with each other. Their product $zw$ fixes $i$ and $j'$, hence cannot be a double. They therefore have disjoint supports, and $qzw$ has six transpositions. Now
$$
(pqz)^d=w z^d.
$$
This is a nonidentity involution and is the unique involution in the cyclic product subgroup. If $d$ were even this would be $w$. The dihedral calculation on $p,qz$ would make $qzw$ a double, impossible. Thus it is $wz$, and $pwz$ is a double in $H_i$. The two commuting doubles $pw,pwz$ have product $z$, so they are disjoint and $pw$ is made of two of the four pairs of $z$. Consequently $pw\in P$. Since $w$ fixes $j'$, the action of $p$ on $j'$ agrees with that of $pw$. This proves the claim.

The doubles generate $B$, so $B$ acts on each $P$-orbit while commuting with its transitive abelian action. The induced action of $P$ there is regular, and its centralizer consists of translations (each is determined by one image). Thus $B$ has abelian image and by perfectness fixes each point of $\Lambda$. This contradicts the unique fixed point of any double of $B$.

It follows that **doubles with different fixed points always have odd-order product**. Suppose some involution $z$ fixes two points $i,j$, choosing it and $i$ with the number $2r$ of its transpositions at $i$ as small as possible. We have $r\ge2$. Take a double $x$ consisting of two of its transpositions and a double $x'$ on the same four letters with the other pairing. Both commute with $z$. Take any double at $j$ commuting with $z$, for instance two of its transpositions there. By the odd-product assertion both $x,x'$ are conjugate to that double within $C_G(z)$. Hence $zx$ is conjugate to $zx'$, which has the same cycle shape as $z$ at $i$ and is conjugate to it there. Thus $zx$ fixes at least two points, contradicting the smaller number $2r-2$ of its transpositions at $i$.

Finally if there were two points, take any involution of $H_i$ and a double at $j\ne i$. Their product must have odd order, since otherwise its central involution preserves the unique fixed point of each factor. Thus every involution at $i$ is conjugate to a double, contrary to the presence of a quadruple there. This proves $G=H$ and finishes the recognition theorem.

## 5. Arithmetic and output

The theorem concerns one supplied finite table of order $n$. An isomorphism of $L$ to $A_m$ gives $m\le |L|\le n$. The normalizer, conjugation, transfer signs and the actions on letters and cosets are operations on bounded lists. Enumerate subgroup masks in $2^n$, permutations by lists in $n^n$, and group products by at most the size of the generated ambient table in passes. The largest auxiliary table in §3 may simply use $n(n+4)!$ positions. Conjugating each relabelling and matching the letters can also be performed by enumerating the bounded lists. All minimum choices in the proof are among these finite lists. Orbit and linear counts in §4 range over the $b$ letters, $k$ blocks and $4^k$ vectors, with $b=m+4\le n+4$.

For the coset argument on generators in §3, use the successive subgroups of the *same* product table generated by the first $j-2$ pairs, for $3\le j\le b$. The invariant is their order bound $j!/2$. This avoids quantifying over arbitrary presentations. Simplicity of alternating groups, the clique reconstruction of letters, the comparison of factorials, and the count for the full-support vectors use induction only over bounded lists or ordinary integer inequalities with primitive recursive computations. The transfer in §2 uses at most $n$ cosets. To test absence, record a zero Boolean result of the corresponding bounded loop and its trace. Thus the finite operations fit the existential trace convention of the [arithmetic section](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/02-arithmetic.tex) without induction over arbitrary classification failures.

For tag 1 enumerate $A_b$ with identity first using inversion parity and the specified composition order. Read each $g\in G$ against the unique pair $(g,p)$ in the subgroup of §3, now known to project bijectively to both sides. The resulting list $g\mapsto p$ is the required bijection preserving multiplication. The order equality gives $5\le b\le n$. Recode the list with the remainder lemma to obtain the exact [tag-1 output](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/03-target.tex).
