# Bounds at two involutions in the binary case

Use [MS-binary](MS-binary.md), with the five surviving images $P$. We prove that the occurrence of a critical plane pair forces $W_a/Z_{0,a}$ to have exactly one noncentral $M_a$-chief factor. We restrict this factor to two modules over the six-symbol group and the possible degree-three module over the four-element field. We will eliminate the latter separately.

## 1. The critical actions

At a vertex use $K=\Omega_1 Z(T)$ and $Z=C_X(M)$ with $X=\Omega_1 Z(Q)$. Then
$$
                             Z_0=U Z.                              \tag{61}
$$
For $y\in K$, its displacements under $M$ belong to $U=[Z_0,L]$ since $M=LT$. Modulo $C$ they form a cocycle into $V$ factoring through $S_6$. Indeed $Q$ centralizes $Z_0$ and the remaining kernel is odd and acts trivially on $V$. This cocycle vanishes on $P$. By MS-binary §1 a noninner cocycle would present an odd subset invariant up to complement under $P$. Each surviving $P$ contains $B_*=\langle(56),(12)(34)\rangle$. The two displayed generators each have a fixed letter, so each would preserve the subset itself. An invariant subset is a union of pairs. Therefore the cocycle is inner. Subtracting a suitable element of $U$ leaves displacements in $C$, hence trivial on $L$ by perfection. The adjustment is also fixed by $T$, by the fixed-lift rule in MS-binary. This proves (61), using $Z\le K$.

Use the distance facts of [MS-endpoint](MS-endpoint.md), in particular that the endpoint groups $Z_{0,a}$ and $Z_{0,b}$ at distance $d$ lie in the edge groups at both ends. In the same $T$-coordinate at one end, the kernel on $V$ is $Q$. Since $U$ affords this quotient action, a nontrivial action of the opposite $Z_0$ is detected by commutation with $U$. The central summand $Z$ of that opposite in (61) commutes with $U$, as both lie in the opposite stabilizer. Thus the two opposite actions in a critical pair are nontrivial and already supplied by $U_a,U_b$.

Put $R=[U_a,U_b]$. The two groups normalize each other, and $R\le U_a\cap U_b$. The opposite image at $a$ fixes its entire displacement space on $V_a$. Its common fixed space is the perpendicular of the displacement space, by the symplectic pairing. In particular the latter space is totally isotropic of dimension $r=1$ or $2$. By fixed lifting, $[U_a:C_{U_a}(U_b)]=2^r$, the order of the opposite image at $b$. The same description holds in reverse. Each elementary abelian group of binary symplectic transformations with displacement space of dimension $s$ has order at most $2^{s(s+1)/2}$ by symmetric shears on that space. For $s=1$ this also follows from the unique transvection. Thus one endpoint has displacement dimension one exactly when both do. In this case both images are transpositions. We call this a root pair.

In the other case the image is a four-group acting by shears on a plane. The three nonzero vectors of that plane are three disjoint pairs of symbols, since orthogonality of distinct pairs is disjointness. The pointwise stabilizer is the group of the three independent transpositions. In its coordinates $X_i$ of MS-binary §3 the possible planes of shears are as follows, up to relabelling.
 
| Type | Generators | Nonidentity permutations by number of swapped pairs |
| --- | --- | --- |
| Diagonal | $X_1,X_2$ | $1,1,2$ |
| Tangent | $X_1X_2,X_3$ | $1,2,3$ |
| Even | $X_1X_2,X_1X_3$ | $2,2,2$ |

Each nonidentity involution in the image has rank one on $V$ for a transposition, rank two otherwise. By fixed lifting these ranks hold on $U$ as well. Thus the pairing of the two order-four action quotients by commutators has one nonzero kernel argument for each rank-one element and none for a rank-two element. Counting vanishing pairs of nonidentity arguments proves that both ends have the same type.

Write $a_i$ for the weight-two vector on the $i$-th pair and $\xi_i$ for the sum of the coordinates on that pair. Thus $\sum \xi_i=0$. Each $X_i$ adds $\xi_i a_i$, and all triples of even sum occur. In $U=V$, $\sum a_i=0$. In the other module $U$ of MS-binary, the $a_i$ are independent and $\sum a_i$ generates $C$. Hence $R$ is the full preimage in $U_a$ of its displacement plane in both tangent and even cases. For a double transposition on pairs $i,j$ the coefficients $\xi_i,\xi_j$ are independent, and the total support in those two cases includes all three pairs. For the diagonal case $R=\langle a_1,a_2\rangle$ may miss $C_a$. This is the reason for using a double transposition in the fixed-index estimate below.

## 2. A projection between vertices at distance $d-2$

At every $M$-vertex $a$ put
$$
 W_a=\langle Z_{0,\delta}:\delta\text{ an }M\text{-vertex at distance at most two from }a\rangle
        \ \triangleleft\ M_a .
$$
As in [MS-cost](MS-cost.md) §3, $W_a\le Q_a$. For $c$ at distance $d-2$ from $a$, $W_a$ lies in the edge group at $c$ towards $a$. Its nontrivial generating images under $\pi_c$ come from the critical opposites of $c$ at distance two from $a$. They are exactly the images from $U_\delta$, by (61). We have
$$
                  \pi_c(W_a)\ \text{elementary abelian of order at most }8.          \tag{62}
$$
For $d>4$ the generators commute since vertices at distance at most four centralize one another's $Z_0$ there. For $d=4$, $Q_a$ stabilizes each $\delta$ and hence normalizes each generating group. Thus the images normalize each other. We give the binary check that this suffices.

A transposition normalizing a plane in the table centralizes it. Indeed it preserves the common fixed plane on $V$, hence the partition into three pairs. A transposition preserving such a partition lies among those three and centralizes all its shears. For root groups the assertion is immediate. In particular each transposition in a diagonal image centralizes every other generating group. The same holds for a tangent image in full. A normalizer of the tangent image must preserve its unique element of each of the three shapes, so centralizes the image. Finally two even planes which normalize each other belong to a common Sylow 2-subgroup. In $\langle X_1,X_2,X_3,w\rangle$ the even plane of the table is unique. In fact the only transpositions there are the three $X_i$. The even involutions outside $\langle X_1,X_2,X_3\rangle$ are $w,wX_1X_2$. Each swaps the other two pairs and has fixed symbols 5 and 6. An even plane containing either would also have to contain a product of $X_3$ with a transposition on the first four symbols, and this additional involution would specify the same partition as the first one. Both transpositions on the first four inside the Sylow group are $X_1,X_2$, incompatible with that partition. This proves uniqueness. The elementary order bound follows from the same Sylow since an elementary subgroup outside the order-eight transposition group meets it in order at most four.

## 3. The fixed-index estimate

Suppose $a,b$ are a critical plane pair, and let $c$ be the $M$-vertex two steps before $b$ on the path. Put $E_b=U_b$, $W=W_a$, $Y=W\cap Q_c$. The group $Y$ acts at $b$ in the edge group towards $a$. It centralizes $R$ because $W\le Q_a$. Hence it acts on $V_b$ by shears on the displacement plane and
$$
                 [Y,E_b]\le R C_b.
$$
This is contained in $R$ except possibly for a diagonal pair. In that case use the coordinates at $b$ in §1. The elements of $E_b$ acting by a transposition at $a$ are those giving a rank-one map of the opposite arguments. By the formula $\xi_1 a_1,\xi_2 a_2$ this means exactly one nonzero entry among $\xi_1,\xi_2$. Thus an element $t\in E_b$ acting as a double transposition has $\xi_1=\xi_2=1$, so $\xi_3=0$. Every shear on the plane at $b$ moves this element by a member of $R$.

In every plane case choose $t\in E_b$ with double transposition image. Such an element always exists. By (62),
$$
 \begin{split}
 [W/Z_{0,a}:C_{W/Z_{0,a}}(t)]&\le 8,\\
 [W/Z_{0,a}:C_{W/Z_{0,a}}(E_b)]&\le 8\cdot |R C_b:R|\ \le16 .            \tag{63}
 \end{split}
$$
For the second inequality, in the exceptional diagonal situation all the commutators of $y\in Y$ with $E_b$ modulo $R$ are given by the coefficient of $X_3$ in $\pi_b(y)$ times the single functional $\xi_3$. The kernel in $Y$ therefore has index at most two. Both estimates pass to any chief series with the products of the corresponding fixed indices on the factors bounded by the displayed right sides. At each step the fixed subgroup projects into the fixed subgroup in the quotient.

## 4. The odd kernel and a lower rank bound

Let $\widetilde S=M/Q$, $\widetilde A=LQ/Q$ and $\kappa=\ker(\widetilde S\to S_6)$. This last group is central in the perfect $\widetilde A$. Then
$$
           |\kappa|\in\{1,3\},\qquad\text{odd permutations act by inversion on }\kappa.       \tag{64}
$$
For an odd prime $\ell$ dividing $|\kappa|$, let $R_\ell$ be Sylow in $\widetilde A$ at $\ell$. Transfer to $R_\ell/R_\ell'$ takes each central $\ell$-element to its index power. Since $\widetilde A$ is perfect, the $\ell$-part of $\kappa$ is therefore contained in $R_\ell'$. This excludes every $\ell$ except three since the other odd Sylows of $A_6$ are cyclic. At three, $R_3$ modulo its central kernel has basis the two disjoint cycles $(123),(456)$ after relabelling. Thus the commutator subgroup is generated by the bracket of two lifts, central of order at most three. The lift of $(12)$ normalizes the preimage of this elementary subgroup and so preserves its unique Sylow 3-subgroup. It inverts the first basis vector and fixes the second, hence inverts the bracket. This proves (64).

Every noncentral chief factor of $W/Z_{0,a}$ is a binary irreducible module $B$ for $\widetilde S$ on which $\widetilde A$ acts nontrivially. Indeed a minimal normal section inside a 2-group is elementary by taking central involutions, and $Q$ acts trivially by the fixed-vector count. The remaining quotient of $\widetilde S$ by $\widetilde A$ has order two. The action kernel intersects $\widetilde A$ inside $\kappa$ by simplicity and perfection.

We claim that an involution over a double transposition has difference rank at least two on every such $B$. If $\kappa$ acts nontrivially, its fixed space is zero by irreducibility and normality, so its generator gives multiplication by a primitive cube root in $\mathbf F_4$. In this structure $\widetilde A$ acts linearly and a lift of any odd permutation acts by a semilinear transformation with the field involution. The double transposition lift has positive even binary difference rank as claimed. If $\kappa$ acts trivially, use the direct product of the two groups of order three above and a conjugate $(12)(45)$ of the given involution. Over $\mathbf F_4$ the two commuting groups are diagonalizable and the involution interchanges each nontrivial weight with its inverse. The nontrivial weights in the module must span the dual of the product by faithfulness. Thus at least two pairs occur, contributing difference rank at least two.

By (63), there is at most one noncentral factor. Put
$$
                 N=[W,Q_a]Z_{0,a},\qquad A=W/N .
$$
This is an elementary abelian group as $W$ is generated by involutions and $W'\le[W,Q_a]$. There must be a noncentral factor already in $A$. Indeed for the incidence $(a,T)$ let $J$ be generated by the automorphic copies in $T$ of $Z_{0,a}$. Thus $J$ is characteristic in $T$ and generates $W$ under $M_a$. If $[W,L_a]\le N$, then $W=J[W,Q_a]$ since $M_a=T L_a$ and $T$ normalizes $J$. Nilpotence of $Q_a/J$ gives $W=J$, contradicting PUHyp. If every factor of $A$ were central, perfection of $L_a$ would imply the forbidden inclusion, by descending the series. This proves existence and uniqueness.

In particular $[[W,Q_a],L_a]\le Z_{0,a}$ by the same descent. At every incidence,
$$
                            N\le J .                                 \tag{65}
$$
In fact $[W,Q_a]$ is generated by conjugates of $[J,Q_a]$ under $L_a$ by the commutator identities and $M_a=T L_a$. These all lie in $[J,Q_a]Z_{0,a}\le J$. As in MS-cost §5, $J$ is contained in $Q_\delta$ at every $\delta$ through that incidence since the generating vertices have distance at most two from $\delta$. Thus $[W,Q_a]\le Z(W)$ and $W'\le X_a$. Indeed $W'$ is generated by central commutators of involutions, hence elementary, and $Q_a$ fixes it since $Q_a$ changes each member of $W$ only by a central element of $W$. For a vertex $c$ at distance $d-2$ from $a$, choose the incidence towards $c$. The same distance argument shows $J\le Q_c$. Consequently (62) gives a binary linear map
$$
            f:A\longrightarrow \pi_c(W)
$$
vanishing on the image of $J$.

## 5. Identification when the odd kernel acts trivially

Suppose $\kappa$ acts trivially on the unique noncentral factor $B$. Then $B$ is the natural four-space over $\mathbf F_2$ for the displayed $S_6$, or for the action of this group on the six factorizations of the complete graph on six symbols into five perfect matchings. We give the details for this assertion without using a list of representations.

In the weight calculation of §4 the nonprincipal weights of the two cycles fall into two orbits of size four under inversion of either coordinate and coordinate interchange. The orbits have respectively one and two nonzero coordinates. Each weight space in one orbit has equal dimension. By the first bound of (63), the inversion of both coordinates has difference rank at most three. Thus only one orbit occurs and each weight in it has multiplicity one.

For clarity the second six-point action can be constructed as follows. Fix a matching $(12),(34),(56)$. Any additional matching disjoint from it joins the three blocks in a triangle, with one cross edge between each two blocks. Index the eight choices by the three bits indicating which symbol in each block goes to the next block in cyclic order. Two of them conflict exactly when they agree on two successive bits, so distinct compatible choices have distance at least two in the cube. A set of four pairwise compatible choices is an entire parity class. To see this, translate one member to zero. Including the opposite would exclude all other candidates, so the other three have weight two. Thus the original matching occurs in exactly two factorizations and the total number is $15\cdot 2/5=6$. A 3-cycle fixes no matching, and hence no factorization since it would have to fix at least one of five matchings. The action is therefore faithful by simplicity of $A_6$ and the triviality of its centralizer in $S_6$. It gives an automorphism interchanging single and double 3-cycles. It sends transpositions to triple transpositions. Indeed a transposition preserving a factorization preserves its matching containing the transposed pair, but interchanges the two completions by the bit description. Double transpositions are preserved as a class by their parity.

For the first orbit of weights each 3-cycle has binary difference rank two. For the second, permutations that are products of two disjoint 3-cycles have rank two, since two of the four weights vanish on such an element. In this latter case use the second six-point action, so again all 3-cycles have difference rank two.

For any triple of symbols, its 3-cycle has a two-dimensional displacement space centralized by every transposition disjoint from it. Indeed the complementary symmetric group commutes with the 3-cycle, and its involutions act trivially on this two-space since a fixed-point-free operator of order three there has centralizer of order three. Now for disjoint transpositions $r,s$ we have
$$
                           (r-1)(s-1)B=0 .
$$
Relabel to $r=(12), s=(34)$. The four cycles $(i56)$ for $i=1,2,3,4$ generate $A_6$. Their displacement spaces span $[B,A_6]=B$ by expansion of products. Each cycle misses the support of at least one of the two transpositions, proving the formula.

Thus $B_{ij}=((ij)-1)B$ is fixed pointwise by the stabilizer of the unordered pair $\{i,j\}$. Choose a nonzero vector there and transport it to $b_{ij}\in B_{ij}$ for every pair. The sum $b_{12}+b_{13}+b_{23}$ belongs to both $B_{12}$ and $B_{23}$ by transposing the labels. Their pair stabilizers together generate the symmetric group, so the intersection is zero. Hence all triangle relations hold. Sending $e_i+e_j$ to $b_{ij}$ now defines an equivariant surjection from the even permutation module, using the basis $e_1+e_i$, $2\le i\le6$. Its constant line is killed and the quotient is irreducible since its nonzero vectors are a single orbit. This proves the identification.

## 6. A fixed subgroup test at each incidence

For one incidence $(a,T)$ let $\mathcal D$ be the set of opposite images of all critical pairs beginning at $a$ through that incidence. Put $Y_a=C_{U_a}(\mathcal D)$, reading this in the given $P$-action. Let $J_Y$ be its characteristic closure in $T$ and $W_Y$ the $M_a$-normal closure of $J_Y$. Then at distance $d-2$ from $c$ we have
$$
                              W_Y\le Q_c .                         \tag{66}
$$
More precisely this holds for every $c$ at distance $d-2$ from $a$. The generators of $W_Y$ are the corresponding fixed subgroups at vertices $\delta$ at distance at most two from $a$, with incidence towards $a$ when $\delta\ne a$. If a generator comes from a critical opposite of $c$, the path from $\delta$ to $c$ uses that incidence. Its subgroup projects trivially at $c$ by definition and the faithful $T/Q$ action. Other generators project trivially by distance or noncriticality.

The image of $W_Y$ in $A$ therefore has no noncentral chief factor. In fact choose a plane pair $a,b$ and $c$ as in §3. The selected double transposition lift centralizes that image by the proof of (63), so all its conjugates do. They generate a subgroup containing $L_a$ by simplicity, central-kernel perfection and the fact that a perfect group has no nontrivial 2-group image.

Suppose in addition that at least one critical plane is tangent or even. Then
$$
                              Y_a=C_{U_a}(T).                       \tag{67}
$$
To prove this, choose a tangent or even opposite $b$ through the chosen incidence, possible by transitivity of incidences. Now $[W_Y,U_b]\le R\le U_a$ by (66) and §3, since $R$ is the full preimage of its plane. Thus $[W_Y,L_a]\le U_a$ by the same normal generation. For $y\in J_Y$ lying in a transported copy of $Y_a$, the displacement group $[y,Q_a]$ is $L_a$-invariant since $[y,L_a]\le U_a\le Z(Q_a)$. It lies in the corresponding copy of $U$ and has strictly smaller order than $U$. Indeed $Q_a$ fixes the adjacent $M$-vertex $\delta$ of that copy, and preserves a nonzero linear functional on the natural quotient by the binary orbit count on the dual. Its intersection with $U_a$ is thus contained in $C_a$, by irreducibility and $[U_a,L_a]=U_a$. In particular $[y,Q_a]$ centralizes $L_a$ by perfection, as its displacements lie in $C_a$.

Here is a detail for the cocycle argument when $U_b$ has even image. Put $L^*=\langle U_b^{M_a}\rangle\ge L_a$. We have $[y,L^*]\le U_a$ and $[y,Q_a]\cap U_a\le C_a$. Thus the displacement cocycle modulo $C_a$ on $L^*$ factors through its image in $S_6$. Indeed displacements by $L^*\cap Q_a$ are killed, and the remaining kernel modulo that group is odd and acts trivially on $V_a$. The image contains $A_6$. The cocycle vanishes on the opposite plane since $y$ commutes with $U_b$. This last assertion uses the path from the originating vertex of $y$ to $b$, which has length at most $d$ and in a critical case starts in the incidence used to define that fixed subgroup. For both possible plane types a noninner cocycle is impossible. Each contains two generators with fixed letters whose joint orbits on the six symbols are three pairs. An odd subset cannot be invariant even up to complement. The cocycle proof of MS-binary §1 therefore gives
$$
                             J_Y\le U_a C_{Q_a}(L_a)
$$
after adjusting by a member of $U_a$ and using perfection to remove the remaining displacements in $C_a$.

Now $I=C_T(J_Y)$ is characteristic in $T$. If $\ell i\in L_a I\cap Q_a$ with $\ell\in L_a$, $i\in I$, its displacement on each $u z\in J_Y$ with $u\in U_a$ and $z\in C_{Q_a}(L_a)$ is the displacement of $u$ under $\ell$ using left conjugation. Since $\ell i\in Q_a$, this also belongs to $C_{Q_a}(L_a)$ by normality of the centralizer there. Thus $\ell$ fixes $u$ modulo $C_a$, hence fixes $u$ by the lifting rule. We have proved $L_a I\cap Q_a\le I$. Minimality now gives $I=T$, proving (67).

In particular, if even planes occur and tangent planes do not, then $P=E$ in the notation of MS-binary §3. Indeed the only surviving $P$ containing an even plane are $E$ and the full Sylow. In the latter every root, diagonal plane and even plane lies in $E$ by the enumeration in §2. Their common fixed space contains the plane of the three pairs. The Sylow fixes only a line, contrary to (67).

## 7. Audit of the bounds

Source target S52 inside [S5Stmt](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S5Stmt.lean), blob 22d24ce025c79ee2e9ccd3b720e8f1ec143e02b2. We checked the one-noncentral-factor condition for plane actions and obtained (65) and the two commutator bounds following it under the same condition. This is only a partial comparison with S52. We use the distance data of [MS-endpoint](MS-endpoint.md) and the five-case list in [MS-binary](MS-binary.md), SHA-256 E6B154EB6F3A2325FFD63F5A3FD6798079139DA312D6BE9026553EE6B4D9C968. The nonbinary [MS-cost](MS-cost.md) is a parallel proof, not an extra hypothesis.

The normal-generation arguments use $M=TL$ throughout. At $q=2$, $LQ$ can be proper. Also the whole opposite may have fixed index sixteen in (63). The rank estimate uses the **particular double transposition** whose missing coefficient $\xi_3$ vanishes. Finally a weight calculation over the four-element field was made only after separating the nontrivial odd-kernel case. The odd kernel itself has not been ruled out as a group. All searches beyond the underlying group tables, characteristic closures, and chief series are over the fixed groups of degree at most six or over binary and quaternary vectors of length bounded by the binary logarithm of a section order.
