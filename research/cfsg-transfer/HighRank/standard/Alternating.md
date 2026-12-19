# Recognition of a standard simple alternating component in centralizer rank at least two

## 1. Statement

**Theorem A.** Let $G$ be a finite nonabelian simple group and $L\cong A_m$ with $m\ge8$. Put $C=C_G(L)$. Suppose $r_2(C)\ge2$, $N_G(C)=N_G(L)$, $|C\cap C^g|$ odd for $g\notin N_G(C)$, and $[L,L^g]\ne1$ for all $g$. Then
$$
          G\cong A_{m+4},\qquad C\cong A_4.
$$
Under the isomorphism $L$ is the alternating group on the complement of a four-set. In particular it gives the precise alternating tag of the catalogue.

The assumptions are the standardness conditions and the rank test on the centralizer. The theorem imposes no structure on the odd core of any local subgroup and uses no classification hypothesis on smaller groups. The proof starts from [Theorem F](Four.md) and strengthens the recognition with $C\cong A_4$ assumed in [the earlier argument](../../B5/Alternating.md).

Keep the point notation $L_i,C_i,N_i$ of Theorem F. On the natural letters of $L_i$ its normalizer induces a subgroup of $S_m$ with kernel $C_i$. Indeed [the earlier argument, §1](../../B5/Alternating.md#1-elementary-facts-used-in-recognition) proves $\operatorname{Aut}(A_n)=S_n$ for $n\ge7$ by recovering letters from triples. The same section proves the alternating simplicity and generation facts we use. Since $|\operatorname{Out}(A_m)|=2$, the outer bound in F holds. As $Z(L)=1$, there are points $i\ne j$ and a four-group
$$
                         U\le C_i\cap N_j.
$$
We will work first on the letters of $L_j$. Write $A_B$ or $S_B$ for the indicated group on a subset $B$ of letters, fixing its complement pointwise. A double means a product of two disjoint transpositions.

We will also use the following observation for smaller degrees. An embedding $A_d\to S_e$, $d\ge5$, that sends three-cycles to three-cycles is induced by an injection of the letters. Take the cycles $(1\,2\,v)$ through a fixed pair. Their images have distinct supports, and two of these supports intersect in two letters since the product has order two. Such triples either all contain a common pair or all lie on four letters. Indeed starting with $abc,abd$, a triple missing the shared pair must be $acd$ or $bcd$ and forces every other triple onto the same four letters. The four-letter possibility is excluded by the order of $A_d$. On a common pair the orientations must agree since opposite orientations give product of order three. This identifies all the generators and proves the observation. It suffices to check the image of a single three-cycle by conjugacy. In degree four an isomorphism between alternating groups is also a relabelling by the action on the four Sylow three-subgroups, as in the earlier §1.

## 2. Only one support for doubles

Suppose more generally for this step that $i\ne j$ and a four-group $U\le C_i\cap N_j$ is given. Put
$$
                      D=C_i\cap L_j,\qquad M_0=N_i\cap L_j .
$$
Then $D\triangleleft M_0$, and $M_0<L_j$. For the latter, if $L_j\le N_i$ then its action on $L_i$ is faithful by noncommutation and simplicity, with image $A_m$ by perfectness. The group $U$ fixes some involution of $C_j$ by parity. This involution then belongs to $N_i$ and centralizes $L_j$, so acts trivially on $L_i$ and lies in $C_i\cap C_j$, impossible.

We use that alternating groups on two sets of size at least three with nonempty intersection generate the alternating group on their union. If two letters are common, take three-cycles through that pair. If just one is common, a cycle through it and two letters exclusive to the first set can be conjugated by the second group to use any third letter there, reducing to the common-pair argument.

For any involution $b\in D$, $C_{L_j}(b)\le M_0$. If $b$ is a double on a four-set $B$, this includes $A_{\overline B}$ and a transitive group on $B$, where the bar denotes complement in the letters of $L_j$. Two doubles in $D$ cannot have different supports $B,B'$. First suppose the complements meet. The groups $A_{\overline B}$ and $A_{\overline{B'}}$ generate the alternating group on the complement of $B\cap B'$. This group acts on all letters outside $B$ and on at least one in $B$. Its conjugates by $C_{L_j}(b)$ then generate all of $L_j$, since that group preserves the complement of $B$ and is transitive on $B$. This is impossible. If the complements are disjoint, then $m=8$ and $B,B'$ are disjoint. The product of the two doubles belongs to $D$, and its centralizer can permute all four transposition pairs. Interchanging one pair from each block is even and carries the original double to one supported on a partly overlapping four-set, already excluded.

Once $D$ contains a double on $B$, it preserves $B$, since conjugation by $D$ preserves the family of its doubles. Each $d\in D$ then normalizes $A_{\overline B}\le M_0$. Thus $[d,A_{\overline B}]\le D\cap A_{\overline B}$. This intersection is normal in $A_{\overline B}$, and if nontrivial it contains doubles by simplicity or by the normal subgroups of $A_4$. This is impossible by the different-support test. So $D$ centralizes $A_{\overline B}$, which gives
$$
                             D\le A_B.                         \tag{2}
$$

## 3. A regular four or a regular eight

The projection of $U$ on the letters is faithful by odd intersection. We use the same letters $a,b$ for its elements and their permutations. For $a\ne1$ in $U$ put $H_a=C_{L_j}(a)$. It lies in $M_0$, is normalized by $U$, and
$$
                         [b,H_a]\le D\qquad(b\in U).            \tag{3}
$$
Both containments use the actual involution $a\in C_i$. In particular the second one holds because $H_a$ normalizes $C_i$ and $b$ normalizes $L_j$.

In the action of $U$, all orbits have sizes $1,2,4$, with the four-orbits regular. Suppose there is a two-orbit with kernel $\langle a\rangle$, and let $F$ be the fixed letters of $a$. An independent $b$ moves the two letters of this orbit. If $|F|\ge5$, the nontrivial commutators with $A_F$ in (3) force $A_F\le D$ by normality in $A_F$ and simplicity. This contradicts §2. If $|F|=4$ they give a nontrivial normal subgroup of $A_F$, containing the normal four $V_F$. Here the action of $b$ on $F$ is nontrivial and the centralizer of $A_F$ in $S_F$ is trivial. In $A_4$ the three involutions are conjugate, and a normal subgroup containing a three-cycle contains all of $A_4$ by conjugation and taking inverses.

If every kernel of a two-orbit fixes at most three letters, at most one singleton and at most three pairs occur. Hence $m\ge8$ forces a regular orbit as well. The element $a$ flips at least three pairs. In a regular orbit $b$ interchanges two of these pairs. In $H_a$ use a flip of one of the interchanged pairs corrected by the transposition on the original two-orbit, which commutes with $b$. Its commutator with $b$ flips exactly two pairs. Conjugation by $H_a$ gives doubles of different supports in $D$, impossible, since the pairs can be arbitrarily permuted by even permutations. This finishes all cases with a two-orbit.

Suppose there are only singleton and regular orbits. Write $s$ for the number of regular orbits, which is positive. On the $2s$ pairs of any $a\in U^\#$ an independent $b$ induces a product of $s$ transpositions. If $s\ge3$, the normal subgroup $D\cap H_a$ has nontrivial projection on the group $S_{2s}$ of permutations of the pairs by (3), since the permutation of $b$ is noncentral there. Its projection contains $A_{2s}$, since any normal subgroup missing the simple alternating group would centralize it. A member inducing $(1\,2\,3)$ on pairs commuted with the flip of pairs $1,4$ gives a double, the flip of just two pairs. Its conjugates have different supports. This excludes $s\ge3$.

For $s\le2$ with at least two singleton letters, correct a single flip by a transposition on singleton letters. Its commutator with $b$ now gives a double. For $s=2$ the different-support contradiction follows. For $s=1$ the double is precisely the permutation $a$ on the one four-set. As $a$ ranges over $U^\#$ these are the three nonidentity elements of $V_B$ there.

### The exceptional action on eight letters

It remains possible that $s=2$ with zero or one singleton, so $m=8,9$. Label the two regular orbits as the cosets of a plane in the binary space on three coordinates, identifying the $U$-action with translations by that plane. Let $E$ be the full eight translations and let $W=E\rtimes\operatorname{GL}_3(2)$ be the affine group fixing the possible singleton. It lies in $L_j$. The translations are even and the elementary linear transvections are doubles. These transvections generate the linear group by row reduction, since coordinate swaps are products of row additions.

The linear group $B_0=\operatorname{GL}_3(2)$ of order $168$ is simple. Indeed it acts doubly transitively on its seven nonzero vectors, and the stabilizer of $v$ has the abelian normal subgroup of maps $x\mapsto x+\lambda(x)v$, $\lambda(v)=0$. Its group conjugates generate all of $B_0$ by the transvections. Any nonidentity normal subgroup is transitive, as its orbits are blocks in this faithful doubly transitive action. Thus the point stabilizer maps onto the quotient. The displayed abelian group has normal image there, so the whole quotient is abelian. Finally $B_0$ is perfect since each elementary transvection is a commutator using the third index.

We have $E\le D$. In fact for $a,b$ as in (3), the linear stabilizer of the vector $a$ lies in $H_a$ and sends $b$ to each vector outside $\langle a\rangle$. The differences of $b$ with these vectors generate the three-space, so (3) gives all its translations. Then every linear point stabilizer centralizes an involution of $D$, and the transvections in these stabilizers give $W\le M_0$. By simplicity of $B_0$ we have $W\cap D=E$. The alternative $W\le D$ would give doubles in $D$ while $E$ contradicts (2).

### Comparing the two actions

At this stage in every case $D$ contains a four. Thus $C_j\le N_i$ since $C_j$ centralizes that four. Interchange the two points and apply the same results using any four of $C_j$, so $C_j\cap L_i$ also contains a four, and $C_i\le N_j$. We may now rule out the affine case in either direction. If it occurred on the $L_j$ side, the projection of $W$ on the letters of $L_i$ would be simple of order $168$, with kernel $E$. It centralizes $C_j\cap L_i$, since $W\le L_j$. The opposite group $C_j\cap L_i$ contains either a normal four on four letters or a regular eight on eight. In the first case its four has centralizer $V_4\times S_{m-4}$ with $m-4\le5$. The simple image must project trivially on the first factor and cannot fit into $S_5$. In the second case the regular eight has centralizer just itself on the eight letters and there is at most one spare letter. This is also impossible.

Consequently for letter sets $A$ in $L_i$ and $B$ in $L_j$, each of size four,
$$
              V_B\le C_i\cap L_j\le A_B,\qquad
              V_A\le C_j\cap L_i\le A_A.                        \tag{4}
$$
No step assumes that the original $U$ itself belongs to $L_j$.

## 4. Both components and their common letters

Write $R_j=A_{\overline B}$ in $L_j$ and $R_i=A_{\overline A}$ in $L_i$. The group $R_j$ lies in $N_i$ since it centralizes $V_B$. Its projection on the letters of $L_i$ is faithful by (4). It centralizes $V_A\le C_j$, so is in $V_A\times S_{\overline A}$ by regularity of $V_A$ on $A$. As $R_j$ is generated by three-cycles, the projection lies in $A_{\overline A}$. Equality follows by orders. Thus $R_j\le R_i\times C_i$, with projection onto $R_i$, and likewise with $i,j$ reversed. Hence
$$
                    R_i'=[R_i,R_j]=R_j'.
$$
For $m\ge9$ these groups are perfect and $R_i=R_j$.

For $m=8$ their derived groups are their normal fours, now equal. Write $R_j$ as the graph of a homomorphism $\phi:R_i\to C_i$, trivial on the common four. Choose a permutation $s\in L_i$ made from a transposition on $A$ and one on $\overline A$. It normalizes $V_A$, hence $L_j$ by the attachment of every member of $V_A^\#$. It normalizes the common derived four, so on the letters of $L_j$ it preserves the support $\overline B$ of this four. Thus $s$ normalizes $R_j$ too. Since it centralizes $C_i$, one has $\phi(r^s)=\phi(r)$ for $r\in R_i$. But a transposition inverts $R_i/R_i'$ of order three, so $\phi$ is trivial. This proves $R_i=R_j$ in the last case also.

In fact $C_i\cap L_j=A_B$. Indeed $A_B$ normalizes $V_B$, so belongs to $N_i$ by the attachments of its three involutions. It centralizes the common $R_i$ and $V_A$. Its image on the letters of $L_i$ is therefore in $V_A$, since the centralizer of $R_i$ on $\overline A$ is trivial. The group $A_B$ is generated by three-cycles, so this image is trivial. This proves the assertion, and symmetrically $C_j\cap L_i=A_A$.

The identification $R_i=R_j$ is induced by a relabelling on the common $m-4$ letters. This follows from §1 except for a potential issue in degree six. There any double $s$ of the common group is a double on both sides since all involutions of $A_6$ have this shape. It has an attachment $k$, since it is conjugate inside $L_i$ to a double on $A$, and similarly inside $L_j$ to one on $B$. Transport the already established equality $C_j\cap L_i=A_A$ by that $L_i$-conjugation. Thus $C_k\cap L_i$ is the full alternating group on the support of $s$, and likewise for $C_k\cap L_j$. Since both of those alternating groups are in the common group, they coincide. A three-cycle there is therefore a three-cycle on both sides. Apply the observation of §1 to obtain the relabelling. This avoids assuming that all automorphisms of $A_6$ are induced by permutations.

Label the common complement $D_0$ with these matching actions, taking $A,B,D_0$ disjoint. We have
$$
                 L_i=A_{A\cup D_0},\qquad L_j=A_{B\cup D_0}
                 \quad\text{with matching }A_{D_0}.
$$
In particular any permutation in $L_i$ preserving $A$ normalizes $L_j$, fixes $B$ pointwise in the induced action, and acts on $D_0$ as its actual permutation there. Indeed it normalizes $V_A$, centralizes $A_B$ and induces the known action on $A_{D_0}$, whose centralizer on its letters is trivial.

## 5. Constructing a larger alternating group

For a double $s$ in $L_i$, let $L_s$ be the component to which $s$ is attached. This is well-defined because $s$ is conjugate by $L_i$ to a member of $V_A^\#\le C_j$. In particular $L_s$ is an $L_i$-conjugate of $L_j$. Conjugating §4 by this same element gives a labelling of $L_s$ by $B$ and the complement of $\operatorname{supp}(s)$ among the letters of $L_i$, with the same actions on the common complement and on $A_B$.

Fix $1,2\in D_0$ distinct. Take $p_v=(1\,2\,v)$ from either copy containing these letters. The relations $p_v^3=1$ and $(p_vp_w)^2=1$ for $v\ne w$ hold within each copy. Consider $v\in A$, $w\in B$. Choose two different letters $a,a'\in A-\{v\}$ and two different letters $d,d'\in D_0-\{1,2\}$. Put
$$
  s=(a\,a')(d\,d'),\quad A'=A-\{a,a'\},\quad T=D_0-\{d,d'\}.
$$
Thus $|T|=m-6\ge2$. By the preceding labelling, $L_s$ contains $P=A_{A'\cup T}$ with its indicated action. Also $s$ acts on $L_j$ as $(d\,d')$. Thus $Q=A_{B\cup T}$ in $L_j$ centralizes $s$ and is contained in $N_G(L_s)$. It contains $A_B\le L_s$ and is simple since $|B\cup T|\ge6$, so it lies in $L_s$. Its embedding there is natural by §1 since the cycles of $A_B$ are natural. In that embedding the four letters of $B$ have their prescribed labels, by the trivial centralizer of $A_B$ on them.

For distinct $r,r'\in T$, the element $(a\,a')(r\,r')$ of $L_i$ commutes with $s$ and so normalizes $L_s$. It acts there as the transposition $(r\,r')$ since it centralizes $A_B$ and acts as this transposition on the letters of $P$. By §4 it acts on $Q$ as precisely the transposition of its letters $r,r'$. The embedding of $Q$ therefore takes every two-subset of $T$ onto that same pair in the labels of $P$. For $|T|\ge3$ the individual labels agree. This gives $(p_vp_w)^2=1$ inside $L_s$.

### Orientation when $m=8$

Here $T=\{1,2\}$. Suppose the two labels were interchanged in the embedding of $Q$. Write $x=1$. Then in $L_s$ the group $A_{A'\cup\{x\}}$ centralizes $A_{B\cup\{x\}}$ of $L_j$, since the two copies use different letters of $T$. Conjugate by $A_A$, which centralizes $L_j$ and moves $A'$ through all pairs of $A$. This proves
$$
                       [A_{A\cup\{x\}},A_{B\cup\{x\}}]=1.       \tag{5}
$$
Put $Y=A\cup\{x\}$ in the eight letters of $L_i$, and $R_Y=A_{B\cup\{x\}}$ in $L_j$. In fact the whole setwise stabilizer of $Y$ in $L_i$ centralizes $R_Y$. It is generated by $A_Y$, $A_{Y^c}$, and a product of a transposition in $A$ and one in $Y^c$. The first group centralizes by (5), the other two by the identified action in §4.

By $L_i$-conjugation there are such groups $R_Y$ for every five-subset $Y$, all containing $A_B$ since $L_i$ centralizes it. They are distinct. For different $Y,Z$, the groups $A_Y$ and $A_Z$ generate $A_{Y\cup Z}$, which with $A_{Y^c}$ generates all of $L_i$ by the intersecting-set argument. If $R_Y=R_Z$ this places $R_Y$ in $C_i$. But it lies in an $L_i$-conjugate of $L_j$ whose intersection with $C_i$ is only $A_B$.

Take a double $t$ on the eight letters of $L_i$. It preserves twelve five-subsets. Four contain both pairs and one fixed letter, and eight contain one pair and three fixed letters. Each corresponding $R_Y$ centralizes $t$, hence lies in $N_G(L_t)$. Each contains $A_B\le L_t$ and is simple, so all twelve lie in $L_t$. But a subgroup $A_5$ containing this $A_B$ acts naturally on the letters of $L_t$ by §1. There are only four possible fifth letters. The contradiction establishes agreement of orientation also at $m=8$.

For the order bound on these relations use the coset computation in [the earlier argument, §3](../../B5/Alternating.md#3-constructing-the-alternating-subgroup). Explicitly, when adjoining the last generator $a$ to the subgroup $U_0$ of the preceding generators, the cosets $U_0,U_0a,U_0a^{-1},U_0a^{-1}p_v$ with the old $p_v$ are closed under all generators using $ap_v=p_v^{-1}a^{-1}$ and the cubic relations. At degree $b$ this gives at most $b$ cosets, hence order at most $b!/2$ from degree three. Take the subgroup of $G\times A_{m+4}$ generated by the pairs of the constructed cycles and the corresponding actual permutations. It projects onto $A_{m+4}$ since the cycles generate, and the bound shows that this projection is an isomorphism. The projection to $G$ is nontrivial and therefore faithful. Thus
$$
                      H=\langle L_i,L_j\rangle\cong A_{m+4}.
$$

Every $L_s$ for $s$ a double in $L_i$ belongs to $H$ by the conjugacy description above. Conversely one of them is $L_j$. The family of all such components is permuted by $N_i$, since the induced automorphisms preserve doubles and conjugation transports attachments. Therefore $N_i\le N_G(H)$. This argument avoids having to show that an arbitrarily chosen subgroup $A_4$ is characteristic in $C_i$.

## 6. Exhaustion and arithmetic

Put $M=N_G(H)$. The kernel $C_G(H)=C_i\cap C_j$ is odd. For any double $x$ of $A_B\le C_i$, $C_G(x)\le N_i\le M$. These are precisely the hypotheses of [the overgroup theorem](Overgroup.md). It gives $G=H$, so the centralizer of $L_i$ is exactly $A_B$.

For a table of size $n$, the permutations on the given $m$ letters can be enumerated with $m\le n$. All commutator and support lists above are computed by bounded loops on the table or on subsets of the letters. For the paired group in §5 use a table of size at most $n(n+4)!$ and generate its indicated subgroups by at most that many strict enlargements. The last projection onto $G$ is now bijective. Reading its inverse followed by the permutation coordinate gives the multiplication-preserving list on the canonical alternating table of degree $m+4$. The equality $|G|=(m+4)!/2$ gives $m+4\le n$. Order the permutations and encode the finite list as in [the original alternating output argument](../../B5/Alternating.md#5-arithmetic-and-output), with the identity first. This constructs the required tag-1 witness. The proof uses a bounded list of finite products, subgroup and permutation searches as in [I.1](../../OddOrder/01-arithmetic.tex), without any presentation or classification induction.
