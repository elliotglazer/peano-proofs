# Sources for the sporadic comparisons

The claim in [the paper](section.tex), Proposition **s29:models**, concerns the particular signed groups $P_i$ and the particular models $N_i$. One needs finite models and isomorphisms with these presentations. The group orders, or two occurrences of the same name in two lists, cannot substitute for the isomorphisms. This note first treats the only large published presentation identifications used directly and a point in the printed proof. The last sections trace the other comparisons and the fixed data.

## 1. The article and the exact diagrams

A. A. Ivanov, [*Y-groups via Transitive Extension*](https://doi.org/10.1006/jabr.1999.7882), J. Algebra **218** (1999), 412–435, [journal text](https://old.math.nsc.ru/conference/g2/g2s2/exptext/A.%20A.%20Ivanov-%281999%29-Y-groups%20via%20transitive%20extension.pdf), pp. 412–414, 419, 427–431. The subscripts refer to arm lengths, excluding the centre. Use $x$ for the centre and $b_i,c_i,d_i,\ldots$ along arm $i$. The full tree group $Y_{pqr}$ has involutions, products of cube one on edges, commuting nonneighbors and $(x b_1 c_1 x b_2 c_2 x b_3 c_3)^{10}=1$. Cyclic changes of the three blocks preserve this relation. So does reversing their order, by inversion, a cyclic shift and conjugation by $c_1c_2c_3$. Put

$$
 f_{ijk}=(x b_i c_i d_i b_j c_j b_k)^9.
$$

For arm $i$ of length three use the $E_7$ calculation and Lemma 3.2 on p. 419, with the indicated permutations of the arms. These give $f_{ijk}^2=1$ and centrality, and allow $j,k$ to be interchanged.

* At 24 take centre $e$, arms $dcba,fgh,ijk$. The spider base is $edcefgeij$. The last two bases $edcfghi,edcfijk$ commute across the arms to $efghdci,eijkdcf$. Thus the two ninth powers are precisely $f_{213}, f_{312}$. On p. 429, before §3.9, Ivanov proves that the resulting quotient of $Y_{433}$ is $B$.
* At 25 take centre $a$, arms $bcde,fghi,jkl$. The spider base is $abcafgajk$ and $ajklbcf$ gives $f_{312}$ literally. The global map of §3.9 on p. 431 identifies $Y_{443}/\langle f_{312}\rangle$ with $M$. The quotient of $Y_{433}$ by $f_{213}$ alone on p. 430 describes a vertex stabilizer $2\cdot B$ in the Monster calculation. Applying that local statement as the full comparison at 24 would leave a central factor of order two. The bimonster on p. 431 belongs to §3.10 and plays no role in either comparison.

The signed counts are $11+\binom{11}2+1+2=69$ and $12+\binom{12}2+1+1=80$. The word checks and the exact correspondence are [S1](../../T29/Sources.md), [O2](../../T11/Orders.md) and [the second comparison, §§2–3](../T30/Review.md). The displayed quotient maps are stronger than a reading of Table I as a list of orders.

## 2. The graph in the final step of §3.9

On p. 429 Ivanov defines the Monster graph $\Lambda$ on class $2A$, with adjacency when the product is in $2A$. A triangle $x,y,u$ is **short** if $xy=u$, and **long** otherwise. Involutions with involutory product commute, so the order of the three vertices in this definition is immaterial. On p. 430 the auxiliary graph $\Xi$ uses products in $3A$. The covering constructed on p. 431 is over $\Lambda$, and the preceding argument there proves contractibility of long triangles for this covering. The last appeal to long triangles on that page names $\Xi$. The triangles just considered have their edges in $\Lambda$ and none in $\Xi$. What is needed is that the long triangles normally generate the fundamental group of $\Lambda$.

There is also a bibliographical correction. The journal lists M. Aschbacher and Y. Segev, [*Extending morphisms of groups and graphs*](https://annals.math.princeton.edu/1992/135-2/p03), Ann. of Math. (2) **135** (1992), **297–323**, DOI 10.2307/2946591. The pagination 589–607 in [ASeg92] on p. 434 of Ivanov is incorrect. Triangulability of $\Lambda$, meaning normal generation by *all* triangles, is supplied by the **corrected proof in §3**. The printed Aschbacher–Segev argument contains separate defects. The reduction to long triangles below supplies the needed implication without relying on the attribution there to [Iv94].

### A filling by seven long triangles

**Local inputs.** In the Monster take the extraspecial subgroup $Q$ of a $2B$ centralizer with centre $\langle z\rangle$ of order two. There is a homomorphism onto $L/2L$ with kernel $\langle z\rangle$, where $L$ is the Leech lattice of minimum squared length four. Both elements over any class represented by a vector of squared length four are $2A$ involutions.

**Published source for both lifts.** Use R. L. Griess, Jr., [*The Friendly Giant*](https://doi.org/10.1007/BF01389186), Invent. Math. **69** (1982), 1–102, in the journal pagination. In [§2, p. 6](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46608/222_2005_Article_BF01389186.pdf?sequence=1#page=6), his set $\Lambda_2$ has squared length four and includes every vector with two coordinates $\pm4$ and all others zero, in the scalar product used below. In [§4, pp. 28–32](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46608/222_2005_Article_BF01389186.pdf?sequence=1#page=29) the map $q$ gives representatives for $\Lambda/2\Lambda \simeq Q/Q'$ in the extraspecial group. Only the induced map is asserted to be additive. By [Proposition 13.4(i), p. 88](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46608/222_2005_Article_BF01389186.pdf?sequence=1#page=88), for $\lambda\in\Lambda_2$ the centralizer of $q(\lambda)$ is the double cover of the Baby Monster. In Ivanov's notation on p. 429 this is class $2A$. Indeed $\lambda$ is nonzero modulo $2\Lambda$ by the minimum. Thus $q(\lambda)$ is a nonidentity central element of this covering group. Its centre has order two. In $Q$ this element is noncentral, so some commutator with it is $z$, the unique nonidentity element of $Q'$. Its other lift is therefore conjugate to it. This proves the assertion for both lifts. There is no need to choose $q$ so as to preserve multiplication. The argument uses the indicated part of (i) only, and no assertion on other multipliers.

The earlier working references below give another description of the local data. Neither preprint is needed as a theorem for this argument.

For these inputs and the coordinate convention see M. Seysen, [*A fast implementation of the Monster group*](https://arxiv.org/pdf/2203.04223), version 3, §§2.1, 4.1, equation (4.0.1) and Lemma 8.1, pp. 2, 7–8, 14. See also G. Höhn and M. Seysen, [*The Order of the Monster Finite Simple Group*](https://arxiv.org/pdf/2508.01037), pp. 6, 9–10, Definitions 2.6 and 2.8, and p. 17, Lemma 3.3, for the short lifts and the class convention. Only the fixed local structure is used. No result of an order computation by those authors is needed.

**Proof.** Write the scalar product as one eighth the coordinate dot product. Use the following five lattice vectors with all remaining coordinates zero.

$$
\begin{array}{c|rrrr}
 U&0&4&-4&0\\
 X&-4&4&0&0\\
 R&0&4&0&-4\\
 S&0&0&-4&-4\\
 Y&4&0&-4&0
\end{array}
$$

The coordinates are all zero modulo four, with sum divisible by eight, so the zero Golay codeword suffices for membership. All five vectors have squared length four and $U=X+Y$. Choose arbitrary lifts $x,r,s,y$ of the last four classes in $Q$, and set $u=xy$, $u'=zu$. The two lifts $u,u'$ are vertices over the class of $U$.

For each consecutive pair $V,W$ in the list $X,R,S,Y$ we have

$$
 (U,V)=(U,W)=(V,W)=2.
$$

The three pairwise differences have squared length four. Modulo $2L$ each difference agrees with the corresponding sum, so each pair of the three lifts is adjacent for either choice of lift of $U$. Both triangles are long. Otherwise $U-V-W$ would belong to $2L$, whereas it has squared length eight and the nonzero minimum in $2L$ is sixteen. This verifies six long faces. The triangle $x,y,u'$ is also long since $xy=u\ne u'$. Thus the edge path $x,u,y$ can be changed by long faces to $x,r,s,y$, then to $x,u',y$, then to $x,y$. This fills the short triangle $x,y,u$.

Every short triangle is an image of this one, since $\Lambda$ is edge-transitive by Ivanov Lemma 3.8(i), and the short third vertex on an edge is uniquely its product. Hence a covering of $\Lambda$ closing the long triangles closes *every* triangle. By triangulability a connected such covering has degree one. This is the last covering implication required on p. 431. Passing from degree one to trivial group kernel uses the already injective map on the vertex stabilizer there.

### Connectedness and long faces in the covering

After changing edges, the component of the base vertex is invariant under its stabilizer $H=\overline Y_{443}[e_1]$. The orbit of that vertex under $K=\overline Y_{443}[e_2]$ lies in that component. Indeed on p. 431 its induced graph is the connected graph $\Omega$ of Fig. 11 or that graph with the antipodal matching. Consequently $K$ also preserves the component. The two subgroups together contain every diagram letter, and the action on vertices is transitive. This proves connectedness. At 24 the analogous step on p. 429 uses deletion of $e_1$ and of $d_2$, with the connected graph $\Delta(\mathrm{Fi}_{23})$ on the latter orbit.

There is a way to see long faces upstairs even without a labelling convention for the copy of $\Omega$. Take arbitrary lifts of $4(e_2-e_i)$ for $i=1,3,4,5,6$ with the same coordinate normalization. They give a clique of size five, all triples long by the norm-eight test. In the link of one vertex the remaining four form a clique in $\Omega$, since no pair is antipodal. Thus either possibility for the orbit graph upstairs contains a four-clique. Two triangles in it through one edge have distinct projections by local injectivity. At most one is short. Hence some long triangle lifts closed. Equivariance and the long-triangle orbit on p. 429 give a closed lift of every long triangle. All lifts then close. Indeed the group kernel is transitive on each fiber. For a transporter between vertices above the same point, its image belongs to the point stabilizer downstairs. Correct the transporter by an element fixing the starting vertex and having the inverse image in that stabilizer, using the surjectivity on stabilizers. The corrected transporter is in the kernel.

## 3. Triangulability of the Monster graph

The all-triangles input in §2 also needs attention. Axiom Math, [*Selected Departures from Published Arguments in the Classification of Finite Simple Groups*, Case 9](https://cfsg.axiommath.ai/CFSG_errata.pdf#page=14), p. 14, reports two problems in Aschbacher–Segev (8.13)(2), (8.15) Case 2 on pp. 321–322. A $3C$ pair need not provide the asserted $2A$ involution in its common centralizer. The $4B$ argument also asks for commutation from commutation in a central quotient. We give the corrected argument from the pinned proof, treating it as mathematical proof text. The companion notice only locates the issue.

### 3.1. The group and the assumptions

Use the Monster of the Griess construction with its class $2A$. See also the [independent source check](../T28/Monster.md) on the path through the two-point data. The graph statement is about this fixed finite group. The route independent of the $Y_{443}$ identification is as follows.

* Use [MonsterUniquenessFinal, 19–32][muniq] with the Baby recognition result [36–45][sls], and within that proof [MonsterUniqueness, 16–27][mslice]. The latter transports the graph of the generated matrix group to that of the algebra automorphism group by equality. The recognition hypothesis takes an actual involution $d_0$ in the binary Baby model with $\operatorname{rank}(d_0-1)=1860$. It identifies a finite simple group with that model given an involution whose centralizer is isomorphic to the specified one. No hypothesis concerns a Monster presentation.
* [ASegFactsLiterature, 25–53][alit], [ASegFactsMain, 74–91][amain], [ASegFactsCapstone, 35–49][acap] specialize the Griess–Meierfrankenfeld–Segev calculations, the Baby group calculations and the fixed Leech module. The graph argument is isolated in [ASegBase, 130–167][abase] and [ASegSkeleton][askel]. In the version below we can dispense with the separate hypothesis labelled 8.13(1).
* For the particular $3C$ stabilizer, [TwoPoint/Th, 15–27][thtwo] first exhibits a subgroup with the specified Thompson model using the finite order upper bound from [T2–T5](../../T11/Thompson.md). [OddTypeOrders, 77–159][oddtype] uses the pair representative and the order, then transports by conjugation to an arbitrary pair. The order and the identification are both required. The Thompson calculation in [§5 of the comparison](../T29.md) and [the second verification](../T30/Review.md) already uses both defining binary generators independently of the Monster argument.

Here are the fixed local facts used in the proof. Write $x\sim y$ for adjacency, $C_t$ for the vertices commuting with an involution $t$ (of either class), and $D_z=Q_z\cap 2A$ for the short lifts at an involution $z$ of class $2B$. Use the two-point data of Ivanov, Lemma 3.8, with the following precise sources for the additional incidence assertions.

1. For vertices at distance two the common-neighbor graph is connected. In the $2B,4A$ cases this uses the short lifts in the Leech subgroup for the involution in the cyclic product group. The $3A$ case uses the $\mathrm{Fi}_{23}$ action, and for $4B,6A$ there is a unique neighbor in common. See [ASegFactsLocal, 127–166][alocal], [ASegFactsGmat, 157–307][agmat] and [ASegFactsThreeA, 127–179][a3a].
2. Two distinct vertices with no common commuting vertex have product of class $3C$. Indeed a vertex in common or an adjacent pair is excluded. Products of types $2B,4A,3A,4B,6A$ give a common neighbor, and in type $5A$ the common centralizer contains a $2A$ involution. See [ASegS4, 128–171][as4].
3. If $a$ is a vertex, an edge in $C_a$ has an endpoint in the closed neighborhood of $a$ or a common neighbor adjacent to $a$. For $z\in 2B$, the graph on $D_z$ has diameter at most two and an edge of $C_z$ with neither end in $D_z$ has a common neighbor there. See [ASegFactsA12, 147–234][a12], [ASegFactsNine, 19–117][anine], [ASegFactsGmat, 157–173][agmat].
4. If $x,y$ are at distance two and $v\sim y$, some involution centralizes $x,y,v$. If $b$ commutes with $x$ and $b$ lies in the closed neighborhood of $v$, then $d(x,v)\le2$. For the latter assertion take even-order products $xv$ from the incidence table. At odd order, $x,v$ are conjugate under $\langle xv\rangle$ fixing $b$, so adjacency of $b,v$ implies adjacency of $b,x$. See [ASegFactsBase, 123–221][afbase].
5. Noncommuting $x,y\in C_t$ at distance two have a common neighbor in $C_t$. For $3A$ use an odd orbit of length $31671$ of the pair stabilizer on common neighbors. For $4A$ its perfect pair stabilizer has an orbit of length $550$, where a fixed-point-free involution would have odd sign. For $4B$ the square $(xy)^2$ is itself a common neighbor, fixed by $t$ since $t$ centralizes each of $x,y$. The $6A$ case uses $(xy)^3$. The product identities and conjugacy tests are [ASegFactsLocal, 26–97, 189–234][alocal] and the stabilizer checks are [ASegFactsFusion, 61–109][afus]. In particular the $4B$ deduction uses exact equations.

### 3.2. Null cycles inside involution centralizers

Homotopy here permits triangle replacements and spur removal or insertion. A quadrangle contracts by joining the two middle choices along the connected common-neighbor graph of the opposite pair, unless a repetition or a chord already suffices. In particular paths of combined length at most four with the same endpoints are homotopic.

Every cycle supported on $C_a$, for $a\in 2A$, contracts in $\Lambda$. Replace each edge by a path of length two through the closed neighborhood of $a$, permitting repeated vertices to stand for zero steps, by fact 3. The successive inserted points can now be joined through $a$ instead of the old vertex by the quadrangle argument.

Next a pentagon $x,p,y,v,q,x$ with $x,y,v\in D_z$ contracts. The commutators in $Q_z$ are central of exponent two, so $x$ commutes with at least one of $y,v,yv$. If it commutes with both $y,v$, the pentagon lies in $C_x$. If it commutes just with $y$, the path $x,p,y$ lies in $C_y$ and $x,q,v$ can be replaced by a path in $C_y$ by fact 5. The case of $v$ is symmetric. In the remaining case both length-two paths can be moved inside $C_{yv}$ by fact 5. This works since $yv$ is a vertex adjacent to $y,v$. All replacements are justified by quadrangles. Thus every cycle on $D_z$ contracts by joining each vertex to a base vertex of $D_z$ by paths of length at most two there, leaving cycles of length at most five. For any cycle on $C_z$, insert points of $D_z$ on the edges by fact 3 and replace each path through an old vertex by one in $D_z$ of length at most two. Hence every cycle on $C_t$ contracts for either class of involution.

For an arbitrary pentagon, color its diagonals according to commutation of their ends. The graph of diagonals is an odd cycle, so some vertex $x$ has the same color on both diagonals. Write those ends as $y,v$ as above. If both commute with $x$, the whole pentagon lies in $C_x$. Otherwise choose an involution $t$ centralizing $x,y,v$ by fact 4 and replace both paths by paths in $C_t$ by fact 5. Thus every cycle of length at most five contracts. Compare [ASegInvolutions, 17–195][ainv].

### 3.3. The exceptional pair and the Thompson generation test

Suppose $x,y$ have no common commuting vertex. Their common centralizer $H$ is the Thompson group by fact 2 and the comparison in §3.1. We need that $H$ has one involution class and that $C_H(t_1),C_H(t_2)$ generate $H$ for distinct involutions $t_1,t_2$. The second assertion in this generality is [OddTypeOrdersGmat, 18–20][oddtg] from [Maximal, 57–204][thmax]. Here is also a reduction to the project's earlier [L1–L7](../../T11/Local23.md), which prove the assertion for commuting pairs. In particular no maximal-subgroup list is used.

Write $t=t_1$ and $C=C_H(t)$. By L2–L6 all involutions are conjugate and $C$ has a normal extraspecial group $E$ of order $512$, plus type, with centre $\langle t\rangle$, quotient $C/E\simeq A_9$ and $C_C(E)=\langle t\rangle$. Let $F$ be generated by the two centralizers. If a distinct conjugate of $t$ in $F$ commutes with $t$, L7 applies. Otherwise $t$ is isolated in $F$.

Now $t^F\cap C_F(t)=\{t\}$. By [III, Theorem 1.16](../../../../../releases/rank-two-v1.0.0/rank-two.tex#L1010-L1018) applied in $F$, the image of $t$ is central modulo $O(F)$ and $F=O(F)C_F(t)$. Since $C\le F\le H$, the centralizer $C_F(t)$ is exactly $C$. This is the isolated-involution implication of G. Glauberman, [*Central elements in core-free groups*](https://doi.org/10.1016/0021-8693%2866%2990030-5), J. Algebra **4** (1966), 403–420. We use the proof in III. As $O(C)=1$ by the structure above, $C_{O(F)}(t)=1$. Thus $t$ inverts $O(F)$ by the bijection $g\mapsto g^{-1}g^t$ there, making it abelian. If nontrivial, the subgroup of elements killed by some odd prime $p$ gives a nonzero $E$-module over $\mathbb F_p$ on which $t$ is $-1$. In an extraspecial plus group of order $2^9$, choose four commuting involutions $e_i$ with paired involutions $f_j$ such that $[e_i,f_j]=t^{\delta_{ij}}$. Simultaneous eigenspaces of the $e_i$ have all sixteen sign patterns whenever any one is nonzero, by the $f_j$. This contradicts $v_p(|H|)\le10$. Consequently $F=C$. The two centralizers now coincide by equality of orders, impossible since $Z(C)=\langle t\rangle$. Compare [OddCase, 117–271][thodd]. This use of the $Z^*$-theorem is an ordinary fixed-model argument.

For any $x,a,b,y$ of length three, $a,y$ are noncommuting at distance two. Fact 4 with $y,a,x$ gives an involution in $K=C_H(a)$. There are at least two such involutions. Indeed the orbit on neighbors of $x$ gives

$$
 |K|\ \ge\ \frac{90745943887872000}{27143910000}>3343141.
$$

If $K$ had a unique involution $t$, then $K\le C_H(t)$. The subspace $(K\cap E)/\langle t\rangle$ would be anisotropic for the squaring form of $E$, so of dimension at most two. To see this, three independent vectors would all have value one and each pair would have polar product one, giving value zero on their sum. This would force $|K|\le 8\cdot181440$, impossible. This is a short version of the second-involution test of [ASegThreeC, 44–85][a3c].

For each of two distinct involutions $t_1,t_2$ in $K$, fact 5 allows $b$ to be changed so that the path lies in $C_{t_i}$. These changes preserve its homotopy class. Consequently each $C_H(t_i)$ fixes that class, since it fixes the endpoints and all cycles on $C_{t_i}$ contract. By generation, $H$ fixes the class. Every other length-three path can likewise be moved into $C_s$ for an involution $s\in H$. Conjugate $t_1$ to $s$ in $H$ to put representatives of both classes in $C_s$, where they agree. This proves uniqueness of the homotopy class, as in [ASegConjWalk, 193–244][aconj] and [ASegThreeC, 93–139][a3c]. It replaces the faulty common-neighbor assertion.

### 3.4. Four steps reduce to three

Take a path $x,a,b,u,v$. If two nonconsecutive vertices agree or are adjacent we can shorten immediately by §3.2. Suppose first that some vertex $c$ commutes with $x,u$. By fact 4 every vertex of the path is within distance two of $c$. Draw paths of at most that length to $c$ from each. The faces so formed have length at most five, so we obtain the path from $x$ via $c$ to $v$. If still of length four, write the last two steps as $c,d,v$. By fact 4, $x,d$ are at distance at most two, so we can shorten the first three steps by §3.2.

If no such $c$ exists, use §3.3 for $x,u$. When $d(x,v)=2$ take the path of length two to $v$ and append $v,u$. This is homotopic to the given first three steps and the last edge then cancels. When $d(x,v)>2$ and some vertex $c$ commutes with $x,v$, take $w$ adjacent to $v$ and at distance at most one from $c$, using fact 4. Then $d(x,w)\le2$ by the same fact. Thus there is a path of length three to $v$. Append $v,u$ and use the preceding paragraph with endpoints of the first three steps $x,v$. The shortened path to $u$ must have length three since no commuting vertex is common to $x,u$. Apply §3.3 again and cancel the last edge.

Finally suppose neither $x,u$ nor $x,v$ has a common commuting vertex. Both products have order three by fact 2. Write $m=uv$ and $c=(xm)^2$. In the quotient of the Coxeter group of type $A_3$ on $u,x,v$ the braid and commutation relations give

$$
 c=(xux)m(xux),\qquad xc=mxm,\qquad cm=xmx .
$$

Thus $x,c,m$ is a path and $m$ is adjacent to $u,v$. Replace the given path to $u$ by $x,c,m,u$ using §3.3, then remove the triangle $m,u,v$. This keeps the $S_4$ configuration in the proof. The corresponding deductions are [ASegS4, 18–109, 208–223][as4] and [ASegShorten, 71–182][ashort]. Every four-step subpath can therefore be shortened up to homotopy. Induction on length contracts every closed walk, proving triangulability.

This establishes the corrected *ordinary* input for the fixed presentation theorem. The graph can be taken on the fixed algebra model before the identification with $Y_{443}'$. In the arithmetic argument only finite witnesses to that identification and the resulting transition derivations are required. No principle about all graphs presented by arbitrary words or about truth of proof assistant output is used.


## 4. What the last two presentations require

### 4.1. Literature used through the fixed theorem

The source checked directly for the two published identifications is [Ivanov 1999, §§3.7–3.9](https://doi.org/10.1006/jabr.1999.7882). For clarity, the following are dependencies and attributions in the article. The arguments in §§2–3 above address the specific problem on p. 431. They do not repeat all the earlier enumerations, incidence or stabilizer calculations.

* At p. 427 Ivanov explicitly relies on S. A. Linton's double coset enumeration for $Y_{333}$, referring to the Cambridge thesis (1989) and L. H. Soicher, *More on the group $Y_{555}$ and the projective plane of order 3*, J. Algebra **136** (1991), 168–174. The graph discussion preceding that reference does not establish the index. We take the published fixed result here. The earlier calculation of $Y_{332}$ in this project does not imply that next index.
* At pp. 427–429 the local description in $2\cdot B$ uses the *ATLAS* and the suborbit diagram of Fig. 11. For triangulability of $\Omega$, p. 429 cites A. A. Ivanov, *A geometric characterization of Fischer's Baby Monster*, J. Algebraic Combin. **1** (1992), 43–65 and *Presenting the Baby Monster*, J. Algebra **163** (1994), 88–108, with the antipodal quotient from Y. Segev, *On the uniqueness of Fischer's Baby Monster*, Proc. London Math. Soc. (3) **62** (1991), 509–536. This use concerns the Baby graph and is distinct from the short triangle calculation of §2.
* For the $2A$ pairs, pp. 429–430 credit Norton and refer to R. L. Griess, U. Meierfrankenfeld and Y. Segev, *A uniqueness proof for the Monster*, Ann. of Math. **130** (1989), 567–602. The relevant inputs are the suborbit and stabilizer statements of Lemma 3.8. The use of the proof at the pin in §3 includes its own local calculations.
* The historical account on p. 414 credits the earlier $Y_{443}$ identification to the combined work of Norton (1990, 1992) and Ivanov (1991, 1992a), and $Y_{433}$ to Ivanov (1992b). See the references on pp. 434–435. These attributions do not provide additional independent verifications here.

### 4.2. Orders and the exact map at 25

Combine [D1–D5](../../T11/Diagrams.md), [O2](../../T11/Orders.md) and [the second check, §§2–4](../T30/Review.md). The attained product of upper bounds for $Y_{432}=C_2\times F$ forces equality for the image of the smaller diagram and for its presentation, so

$$
 |Y_{332}|=2\cdot4089470473293004800/31671=258247006617600.
$$

Successive multiplication by $2370830336$, $27143910000$, $97239461142009186000$ (Table I, p. 414) gives the orders of $Y_{333},Y_{433},Y_{443}$. The last two orders divided by four and two respectively are

$$
\begin{aligned}
 |P_{24}|&=4154781481226426191177580544000000,\\
 |P_{25}|&=808017424794512875886459904961710757005754368000000000 .
\end{aligned}
$$

The native model at 25 is [the commutator subgroup of $Y=Y_{443}$][by443]. Write $z=f_{312}$. The map $Y\to P_{25}\times C_2$ sending $x_i$ to $(d_i,1)$ uses the quotient generators and additive parity. It takes $z$ to $(1,1)$ since its length is $63$. The inverse on $(d_i,0)$ is $x_i z$, with $(1,1)$ sent to $z$. Centrality and $z^2=1$ preserve every even relation. The odd one becomes $z z^{63}=1$. The connected diagram identifies adjacent letters in the abelianization, so $Y'$ is the kernel of parity. This proves the exact restriction in [Y443Split, 329–392, 434–504, 543–566][spl]. Finiteness comes from the fixed quotient identification. The splitting itself uses only the displayed identities.

There is a separate map to a rational matrix group in [Y443/Tri/Final, 19–195][tri]. With its listed covering hypotheses the argument there first bounds the kernel by two. Injectivity in lines 83–96 also takes the exclusion of a perfect double cover of the matrix group. Citing the bound alone would leave a possible kernel. The comparison here does not use that shortcut or require that separate map to identify $N_{25}$.

### 4.3. Simplicity and the exact model at 24

[BPresentation, 93–187][b433] checks the two extra central words and gives a surjection from the specified $B_{433}$ to $P_{24}$. This is sufficient to transmit an upper bound. The equality used in the paper is the one on Ivanov p. 429. For the specific simplicity inference, [the second check, §4](../T30/Review.md) uses a centralizer in $2\cdot B$ from pp. 427–428 and verifies simplicity of the fixed $\,{}^2E_6(2)$ quotient by the cell calculation. In every nontrivial quotient the $F$ of D5 embeds by normal generation. The intersection test with that centralizer bounds the order of a proper normal subgroup by divisibility into $54287820000$. A $17$-element in $F$ then centralizes it, and the center calculation finishes the argument.

For the actual binary model use [the direct check, §§6–7](../T29.md). The eleven images lie in the group generated by the two matrices of degree $4370$. The $207$ instructions, $69$ relators, two recovered elements $X,Y$ and simultaneous change of basis take [501 matrix products](results.txt). In the notation there the conjugator is $C=U^{-1}V$, so $AC=CX$ and $BC=CY$. This proves generation by the two inclusions and finiteness. The nontrivial image of the simple presented group is therefore the full native group. The numerical test replaces the use of the certificate for the large matrix strips in the source proof.

## 5. Earlier project proofs for the other positions

For each of 0–23 the following are proofs on the literal lists. See [Table L](../../T29/Catalogue.md) for the separate input and output assertions, and [the numerical comparison, §§4–5](../T29.md) for the additional map to the two defining generators in the pinned model. For 0–22 this map uses simplicity of the presented group, a nonidentity value and recovery of the two seeds by words, up to simultaneous conjugacy at 8. The input assertion about an already certified simple group by itself would not suffice.

| Positions | Proofs used for the literal presentation | Point requiring care |
|---|---|---|
| 0–6, 9, 10 | [Small orders](../../../HighRank/transfer/SmallOrders.md), [presentation bounds](../../../HighRank/transfer/Presentations.md), [small images](../../../HighRank/balance/SmallImages.md), [P1–P2](../../T29/SimpleSmall.md) | Match the upper bounds to the images, then use the involution class tests for simplicity. At 5 there are also [explicit signed transition circuits](../../T04/J1.md). |
| 7 | [Janko three, §§1–3](../../../HighRank/transfer/JankoThree.md) | The centralizer and core calculation gives simplicity on the eight signed words. |
| 8 | [J1–J6](../../T29/JankoFour.md), [earlier binary calculation](../../../HighRank/quasithin/J4.md), [review §6](../T30/Review.md) | The 20-row upper bound uses the affine subgroup. The seven weights give the reverse index by averaging. The new native comparison checks a common conjugator in degree $112$. |
| 11, 12 | [H1–H3](../../T29/Held.md), [C1–C2](../../T29/Central.md), [V1–V3](../../T29/Rudvalis.md) | At 11 eliminate the central kernel by tests on lifts. At 12 use four conjugates in the upper bound. |
| 13, 14 | [U1–U2](../../T29/Suzuki.md), [N1–N3](../../T29/ONan.md) | The coset calculations provide both the coverage bounds and the actions used for the opposite inequality. |
| 15–17 | [Degree 24, §§1–3](../../../B8/Co1Model.md), [signed transitions](../../T27/Conway.md), [K2–K7](../../T29/Conway.md), [C1–C2](../../T29/Central.md) | The lift test at 16 uses ranks of relations on Sylow generators to exclude a central kernel. The calculation at 17 uses its own coset bound. |
| 18–20 | [F1–F5](../../T29/Fischer.md), [N1–N4](../../T10/Nine.md), [D1–D5](../../T11/Diagrams.md), [E1–E7](../../T10/EvenPresentation.md) | At 18 the two odd powers force both central errors to vanish. At 19 the degree $31671$ action and the upper bound agree. At 20 the spider is deduced by the ternary translation argument. Adding it at the outset would change the problem. |
| 21, 22 | [H1–H4](../../T29/HaradaNorton.md), [Chapter 21](../../../Double/21-ly-words.tex) | The 33 rows at 21 cover the centralizer cosets. At 22 use the six-generator presentation, including the centralizer test. |
| 23 | [T1–T8](../../T11/Thompson.md), [L1–L7](../../T11/Local23.md), [review §5](../T30/Review.md) | The eight images recover the native seeds. Show the full lower divisor using those two seeds alone. The index calculation gives equality before any appeal to simplicity. |

**External suggestions for finite checks.** The [McL entry](https://brauer.maths.qmul.ac.uk/Atlas/v3/pres/McLG1-P1) and [Co₂ background](../../T29/Sources.md#s2-mathematical-dependencies) concern choices for calculations. At 12 the [Ru data](https://github.com/lhsoicher/tcenum/blob/fb9dd89130fca8ad7dc4a92537c96ce7b30b62f1/presentations/Ru) of L. Soicher, referring to J. D. Bradley, R. T. Curtis and M. A. Malik, [*Symmetric generation of the Rudvalis group*](https://doi.org/10.1112/jlms/jdq039), suggested the subgroup on $a,c$ (V4). At 18 the [ATLAS module of dimension 27 over the field of order four](https://brauer.maths.qmul.ac.uk/Atlas/v3/matrep/3F22G1-f4r27aB0) suggested a representation. N2 gives a separate construction on the nine letters. At 23 the [ATLAS trial words](https://brauer.maths.qmul.ac.uk/Atlas/spor/Th/) suggest subgroups only. The tests use the actual matrices, relations, orbit lengths and recovered elements. A database label, a generation assertion or a maximal-subgroup list is unnecessary for those inferences.

## 6. Sources as data and as proof text

**Signed data.** The [source audit, S1](../../T29/Sources.md) and [object list](../../T29/tau-objects.txt) trace [the compiled file](../../../Shared/catalogue_data/words.json) to [Tau Ceti](https://github.com/TauCetiProject/TauCeti/tree/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory). The ordered index, selector, inverses, signs, diagonal pair convention and both initial parities at 20 matter. In total there are 26 positions, 124 generators, 707 relators and 8422 signed letters. The SHA-256 of the entire compiled file is

~~~text
49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198
~~~

S1 checks compilation with the same expression reader as the extractor. It supplies provenance and byte comparison. The independent diagram checks in [review.py](../T30/review.py) concern the particular multisets discussed there.

**Native data.** The [definitions][native] select the model by constructor. The [manifest](objects.tsv) pins the 74 numerical source files used by [the replay](native.mjs), including the [binary comparison](baby.mjs). See [the results](results.txt) and [§7](../T29.md) for conventions, negative tests and scope. The numerical comparison uses these inputs as literal constants.

**Mathematical proof text.** The target in [the pinned comparison, 35–63][bridge] is an isomorphism for each constructor. The paths in §3 to the corrected graph argument and in §4 to the particular quotient maps identify the mathematical deductions used from that proof. The generation, central kernel and coset arguments above supply alternative proofs of other fixed assertions. No appeal to general soundness of a formal system is required. Once these ordinary finite identifications are known, [the fixed-instance argument](../../../HighRank/transfer/Fixed.md) supplies existence of all the finite signed derivations. The scripts do not print those full lists for every group.

**Limits of this check.** The enumeration cited in Ivanov §3.7 and the earlier proof of triangulability of the Baby graph in §3.8 remain published inputs. The citations behind them in §4.1 are given as such. The 1992 Aschbacher–Segev pagination was checked against the journal record. The two proof defects are taken from the linked Case 9 notice, and §3 supplies a proof independent of the defective steps. No further missing implication was found in the comparisons under these fixed inputs.

[muniq]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/GMS/MonsterUniquenessFinal.lean#L19-L32
[sls]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CL_LIT_Stroth_Leon_Sims_Baby_Monster_recognition.lean#L36-L45
[mslice]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/GMS/MonsterUniqueness.lean#L16-L27
[thtwo]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Existence/TwoPoint/Th.lean#L15-L27
[oddtg]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/OddTypeOrdersGmat.lean#L18-L20
[thmax]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Th/Max3/Maximal.lean#L57-L204
[thodd]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Th/Max3/OddCase.lean#L117-L271
[oddtype]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/OddTypeOrders.lean#L77-L159
[alit]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegFactsLiterature.lean
[amain]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegFactsMain.lean
[acap]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegFactsCapstone.lean
[abase]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegBase.lean
[askel]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegSkeleton.lean
[alocal]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegFactsLocal.lean
[agmat]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegFactsGmat.lean
[a3a]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegFactsThreeA.lean
[as4]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegS4.lean
[a12]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegFactsA12.lean
[anine]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegFactsNine.lean
[afbase]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegFactsBase.lean
[afus]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegFactsFusion.lean
[ainv]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegInvolutions.lean
[a3c]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegThreeC.lean
[aconj]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegConjWalk.lean
[ashort]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Monster/Tri/ASegShorten.lean
[by443]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/NativeSporadic.lean#L132-L150
[spl]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Bridge/Y443Split.lean#L329-L566
[tri]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/YGroups/Y443/Tri/Final.lean#L19-L195
[b433]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Sporadic/Bridge/BPresentation.lean#L93-L187
[native]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/NativeSporadic.lean#L12-L187
[bridge]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Shared/Sporadic/Bridge/BBound.lean#L35-L63
