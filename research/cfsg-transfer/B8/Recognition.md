# Recognition at extraspecial width four

**Theorem.** Let $G$ be finite nonabelian simple of characteristic two type. Assume the $\mathrm{GF}(2)$ witness of [Width](Width.md), with $e(G)\ge4$ and $Q$ extraspecial of order $2^9$. Then $G$ has the tag-3 certificate of [v2 §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex), with index 15.

The group-theoretic input on $G$ from the preceding notes is exactly the local structure and generation proved through [Frames](Frames.md). Below, $S$ denotes the specified simple matrix group of [Co1Model](Co1Model.md). We construct a map from its presentation by matching local groups, then filling 44 short relations in an incidence graph. A separate order bound handles the last relation.

The fixed finite calculations are recorded in [frame_checks.mjs](frame_checks.mjs), including all words, incidences and tests for the fillings. Running it also runs [co1_checks.mjs](co1_checks.mjs). In this note a matrix $g$ acts on the left on columns, and on points by $y\mapsto gyg^{-1}$.

## 1. The local picture in the specified model

Use $a,\ldots,h$ for the eight matrices of Co1Model. Let $X$ be the orbit of the **vector** 10303381 of length 98280. Use the term point for the involutions $a^S$, numbering $|S|/89181388800$. Put
\[
 v_*=739298,\qquad u=efhgfedfahefdcbagfgbcdfe,\qquad x=uau^{-1}.
\]
A frame label is a vector in $Sv_*$. For a point $y$ define $W_y=(1+y)\mathbf F_2^{24}$. Say that $y$ and a label $v$ are incident if $v\in W_y$.

The orbit of $v_*$ has length $8292375$ by adding the images of each entry under the eight generators, starting at $v_*$ and appending each unseen vector. It is disjoint from $X$. The matrix $c$ centralizes $x$, and $x$ is incident to $v_*$. The other seven letters fix $v_*$. Write $L$ for their generated group.

Each $W_y$ contains 120 vectors of $X$ by Co1Model §4, leaving 135 nonzero vectors. For $y=a$, the three elements $t(r_1),t(r_2),t(r_3)$ of Co1Model §3 already have orbit of length 135 on $u^{-1}v_*$. This proves that those 135 vectors are exactly the incident frame labels and that $S$ acts transitively on flags. In particular the computational test for a label to be incident to $y$ uses just membership in $W_y$, nonzero value and exclusion from $X$.

Counting flags gives 759 points on $v_*$. The conjugation orbit $\mathcal O$ of $x$ under $L$ has length 759, so exhausts the points on $v_*$. All its members commute with $x$, hence with one another by transitivity. They span a group $J$ of order 2048 by successive doubling. The ranks of $1+y$ for nonidentity $y\in J$ are 8 on $\mathcal O$ and 12 elsewhere. Thus $J\cap a^S=\mathcal O$. The only frame label incident to all these 759 points is $v_*$, checked among the 135 labels incident to $x$.

It follows that frame labels correspond bijectively to the conjugates of $J$, and incidence is containment. Indeed a label gives the span of its incident points, and that span recovers its points by the rank check and then its label. Write
\[
          M=C_S(x),\qquad N=N_S(J)=S_{v_*},\qquad R=M\cap N .
\]
Then $|N|=2^{11}\cdot244823040$ and $|R|=|M|/135$.

### Centralizer and normalizer

Let $Q_x$ be the conjugate by $u$ of the order-512 group computed in Co1Model. Its quotient by $\langle x\rangle$ is a nonsingular binary quadratic space of plus type since it has 135 nonzero singular vectors. Here the 270 noncentral involutions from that calculation already supply 135 and the minus type has only 119. The kernel of the action of $M$ on this quotient is exactly $Q_x$ by the order and image bounds of Co1Model. The image is $\Omega_8^+(2)$ since it has index two in the full isometry group and the generating symmetries are conjugate, by [Tori §4](Tori.md). In particular $C_M(Q_x)=\langle x\rangle$.

The intersection $A=J\cap Q_x$ has order 32 and all 31 nonidentity elements are points. Thus $A/\langle x\rangle$ is a maximal singular four-space. As in [Geometry §3](Geometry.md), $C_M(A)$ has order $32\cdot64$. Its action modulo $Q_x$ is the pointwise stabilizer of this four-space, the 64 alternating shears. Every such isometry has a lift centralizing $A$ by adjusting its linear sign functional by a member of $Q_x$. The kernel in $Q_x$ is $A$. Thus $J=C_M(A)$, and $R=N_M(A)$.

The following counts use the 512 and 759 lists already constructed.

| $|C_{Q_x}(y)|$ for $y\in\mathcal O$ | $xy\in\mathcal O$ | Number |
|---|---|---|
| 512 | no | 1 |
| 256 | yes | 30 |
| 128 | yes | 280 |
| 32 | no | 448 |

The last two lines lie outside $Q_x$. They have shear ranks two and four respectively and zero sign on the fixed space. Indeed for shear rank $r$ the possible centralizer orders are $2^{9-r}$ and $2^{8-r}$, according to whether this sign vanishes. The ranks are even and at most four. Over rank two the eight conjugates by $Q_x$ form a coset of the full inverse image in $A$ of the moved plane. This follows since the commutator differences project onto that plane and the orbit has size eight. Over rank four the sixteen conjugates project in their differences bijectively onto $A/\langle x\rangle$. There is one of the indicated orbits per shear since the linear group in $R$ is transitive on the 35 and 28 respective shears, and the counts are $35\cdot8,28\cdot16$.

These are all the local inputs of [Golay](Golay.md). In particular $C_S(J)=J$ since it centralizes $A$ and $x$. Thus $N/J$ acts faithfully on $J$ and has order $244823040$. The proof of Golay applies to identify the module, the orbit of octads and the group. The proof of [Split](Split.md) applies as well. For its rank-two lift step, every singular plane is conjugate to one in $A/\langle x\rangle$, and the rank-two line of the table supplies the required involution centralizing the full preimage of the fixed space. For its rank-four step, every four-space in the same even-group orbit has elementary centralizer by conjugacy to $J$. Consequently the split normalizer and the point centralizer in the specified model have the hypotheses of [Amalgam §§1–2](Amalgam.md).

## 2. Compatibility needed for squares

Use hats for the groups in the unknown ambient $G$. Choose a frame $\widehat J$ through a point $\widehat x$ as in Frames. By the two split descriptions identify $N$ with $\widehat N$, carrying $J,x$ to $\widehat J,\widehat x$, using transitivity on the octads. The transfer argument of Amalgam §2 extends the map on $R$ to an isomorphism from $M$ to $\widehat M$. Denote these compatible maps by $\alpha_N,\alpha_M$.

Use the following finite group to keep track of both coordinates. Define
\[
 B=\langle M^\circ,N^\circ\rangle\le S\times G,\qquad
 M^\circ=\{(m,\alpha_M(m)):m\in M\},\quad
 N^\circ=\{(n,\alpha_N(n)):n\in N\}.
\]
The first projection is onto $S$ since $c\in M$ and $L\le N$. Write $R^\circ=M^\circ\cap N^\circ$.

Form the bipartite graph on the cosets $bM^\circ,bN^\circ$ with edges $bR^\circ$. Its projection to the analogous graph on $S/M,S/N$ gives a bijection on edges at each vertex. At a point this just says $M^\circ/R^\circ\to M/R$ is bijective on the corresponding coset sets, and similarly at a frame. Thus every path has a unique lift from a specified initial vertex. The graph downstairs is exactly the incidence graph of §1 by flag transitivity.

**Every square downstairs lifts to a closed path.** By translation it suffices to consider the square with vertices $x,J,y,J'$ at the base edge. The frame $J'$ is conjugate to $J$ by $M$, since both contain $x$. Under $\alpha_M$ the two frames become distinct frames through $\widehat x,\widehat y$ in $G$, where $\widehat y=\alpha_N(y)$ is a point. Hence their intersection $\widehat V$ is a sextet four-space by Frames §2. Write $V=J\cap J'$ for its inverse. We explain the transfer in this direction so it requires no separate classification of all sextets in $S$.

Put $C=C_S(V)\le M$, $U=N_N(V)$ and $T=C\cap N$. The two maps identify these groups with $\widehat C,\widehat U,\widehat T$ in $G$. The action of $C$ on the frames containing $V$ is transitive on the three such frames, since all these frames contain $x$ and are the $M$-conjugates of $J$ containing $V$. The assertion transfers through $\alpha_M$ from Frames §4. The group $U$ is transitive on the 15 points in $V$. In $G$ this follows from $\widehat D=\widehat C\widehat U$ and transitivity of $\widehat D=N_G(\widehat V)$ on the 15 points, and then transfers through $\alpha_N$. In particular the squares of interest are contained in the flags for $V$.

The conjugation check of Amalgam §3 gives an isomorphism on $CU$ agreeing with both maps on their intersections. Indeed its needed properties $[C:T]=3$ and $C_C(O_2(C))=V$ transfer directly from $\widehat C$. Thus the graph of this isomorphism is a subgroup of $B$, generated by $C^\circ,U^\circ$. It maps isomorphically to $CU$. On the points and frames in question $CU$ is flag transitive, because $C$ fixes every point in $V$ and moves the frames transitively, and $U$ moves the points transitively within $J$. Each such point $kxk^{-1}$ for $k\in CU$ has a well-defined lifted vertex $k^\circ M^\circ$, since an element of $CU$ fixing $x$ belongs to $M$ and has the prescribed graph lift there. The same holds for frames using $N$. This gives a copy upstairs of this complete bipartite graph through the base edge, proving the square assertion. The subgroup compatibility on $CU\cap N=U$ is immediate, and on $CU\cap M=C(U\cap M)$ it follows from agreement on $R$.

## 3. The explicit short fillings

Lift each of $a,b,d,e,f,g,h$ using $N^\circ$ and lift $c$ using $M^\circ$. A word on these letters gives a path in the incidence graph from $J$ to its image under the word. Use left prefix products, read in sequence. A letter from $N$ leaves the current frame unchanged. Each $c$ with preceding prefix $w$ crosses from $wJ$ to $wcJ$ by way of the point $wxw^{-1}$. These are flags since $c$ centralizes $x$. Exactly the same rule with the lifted prefixes gives its path upstairs starting at $N^\circ$. If the word evaluates to the identity in $S$ and the path lifts closed, the lifted word belongs to $N^\circ$ with first coordinate 1, hence is the identity.

For any closed path we can replace a portion $y,J_1,z$ by $y,J_2,z$ whenever both frames contain both points. This preserves closure of the lift by the square assertion. Immediate reversals can be inserted or deleted. These rules also allow cyclic changes of starting point for the purpose of proving closure for every lift, since path transport between fibers is bijective.

Record the successive crossing points cyclically, forgetting the intervening choices of frames. A triple of consecutive points lying in some common frame permits deletion of the middle point. Indeed use that frame on both sides of the middle point and cancel a reversal. The inverse insertion is equally valid. A polygon all of whose points lie in one frame contracts. These statements also cover repeated consecutive points since a reversal then suffices.

The replay processes each of the first 44 words of Co1Model §1. For the square, pair and additional words the counts combined are as follows.

* 34 have no crossing. In six more all crossing points coincide.
* The three crossings of $(cd)^3$ have common label 14727383. Those of $(ce)^3$ have common label 10442011.
* For $(bc)^5$ write $p_i$ for crossing $i$ starting at zero. Use $y=r a r^{-1}$ with $r$ the word below.

~~~text
aefhfeabcbgfhgfhefdcbagfgbcdfe
~~~

  The triples $p_i,p_{i+1},y$ have respective common labels
  $4747165,11615496,3391883,16561238,6134354$ with cyclic subscripts. Insert $y$ between every pair and cancel the reversals.

* For $(cef)^7$ take $y_0=r a r^{-1}$ with the following word, and $y_i=(cef)^i y_0(cef)^{-i}$.

~~~text
bfhefedcfhgfahefhbcbagfgbcdfe
~~~

  Use the following labels for the indicated triples.

| $i$ | $p_i,p_{i+1},y_i$ | $p_{i+1},y_i,y_{i+1}$ |
|---|---|---|
| 0 | 15796722 | 6075143 |
| 1 | 5075573 | 2670044 |
| 2 | 12750346 | 4567901 |
| 3 | 12984826 | 4976406 |
| 4 | 9922046 | 6806502 |
| 5 | 13507714 | 10378257 |
| 6 | 12767049 | 960017 |

Insert $y_i$ on each side $p_i,p_{i+1}$. Then delete every $p_{i+1}$ by the second column of triples. The remaining seven points have common label 13120038. This proves closure. The script also checks that using this last label for all seven original crossing points would fail.

Every displayed incidence is checked by binary row reduction as in §1. This proves the 44 relations upstairs.

## 4. Generation by the lifted letters

Let $B_0$ be the subgroup generated by the eight lifted letters. The following five words all lift into $M^\circ$. In fact the last four are in $L$ and fix $x$, hence lie in $R$. Number them from zero including the first word.

~~~text
c
efhadahfeb
baehfdghgfheab
efhaefdgfbfgdfeahfe
befghafdefdhaeahbgfeaedfhgfeb
~~~

The product with indices 04220341122420011044, raised to power 12, is $x$ in the model. Therefore $B_0$ contains $x^\circ$. Conjugating by $L^\circ$ gives all 759 points of $\mathcal O$ with their prescribed lifts in $N^\circ$, which agree with the lifts in $M^\circ$ because $J\le R$.

For an order check adjoin to the five words just the five elements $r a r^{-1}$ for the following $r$. Each is tested for membership in the list $\mathcal O$, so their lifts are already in $B_0$. The conjugating words here only specify the elements of the matrix list.

~~~text
bcbagfgbcdfe
abcbagfgbcdfe
gabcbagfgbcdfe
ahgcbagfgbcdfe
dfhgbcbagfgbcdfe
~~~

At vectors $10303381,3050853,6054145$ the successive orbit lengths are $34560,15360,168$. Use the same orbit method as in Co1Model §3 with at most 20 stabilizer generators. In the present left action, if $r_v$ takes the chosen vector to $v$, use $r_{gv}^{-1}g r_v$. The check verifies stabilization of the entire earlier list at each step. The product is $89181388800=|M|$, proving $M^\circ\le B_0$. This supplies $R^\circ$ and hence $N^\circ$ because $L$ is transitive on the 759 points of $J$. Therefore $B_0=B$. By Frames §1 the projection to $G$ is onto.

## 5. The last relation and the certificate

Omit the relator $(adefcefgh)^{39}$. All the order bounds of Co1Model §2 through the first seven letters are unchanged. In the final coset enumeration, omitting this one word gives 197927 rows created and 196560 surviving. Thus any group generated subject to the other 44 identities has order at most
\[
                 2\cdot 4157776806543360000=2|S|.
\]
This bound applies directly to $B$. The first projection is onto $S$, so its kernel has order at most two. This kernel is central in $B$, and therefore has trivial image in the centerless group $G$ by surjectivity of the second projection. The second projection factors through an epimorphism $S\to G$. By simplicity of $S$ from Co1Model §3 it is an isomorphism.

This proves the full relation and both directions of the specified presentation for $G$. The word reductions of Co1Model §5 transport to $G$, proving existence of the tag-3 certificate with index 15. [Certificate](Certificate.md) details the signed moves, the two projections and what a literal record would still require. The argument uses finite products, cosets, graphs and explicit finite lists. In particular the lift is formed in the finite direct product $S\times G$, requiring no infinite universal group. It is a proposed paper proof for the $I\Sigma_1$ framework of v2. The script checks the finite tables in this note, and no MM0 checking of the group-theoretic proof is claimed.
