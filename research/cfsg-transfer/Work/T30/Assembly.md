# Assembly on the original table

The conclusions here are implications and equivalences in $I\Sigma_1$. We prove the arithmetic induction with the original proper-section hypothesis, a stronger choice of minimal counterexample, and an exact way of restricting the local questions still further. The [case ledger](Cases.md) records the open group-theoretic inputs. The starting point is [IV, Chapter 22](../../FinalRank/22-catalogue.tex#L363-L486) and the [fixed indexed test](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L623).

## 1. Objects and quantifiers

For a group table $G$ on $[n]=\{0,\dots,n-1\}$ with identity $0$ let $C(G)$ mean that the prescribed verifier accepts a supplied answer $(f,i,w)$, with its computation trace. The group law test is part of acceptance. All searches used as tests have explicit given ranges. In particular the verifier checks a supplied list of word derivations. It never searches for a successful derivation with no bound. Abbreviations for particular primitive recursive functions and tests are justified throughout by [I, Lemma 1.2 and Theorem 1.4](../../OddOrder/01-arithmetic.tex#L86-L269).

The four tags use exactly these data.

* Tag zero uses the index $n$ prime and a multiplication-preserving list to addition modulo $n$. The inverse of a powers list supplies one.
* Tag one uses an index $5\le i\le n$ and even permutations on $i$ letters, multiplied by composition with the right factor acting first.
* Tag two uses one of the 17 indexed rows with its [prescribed rank and omissions](../../../../releases/cfsg-v2.0.0/cfsg.tex#L4145-L4154), prime $p$, exponent $f>0$ and parameter $q=p^f$. The test bounds varying rank by $\max(4,2n)$ and $q$ by $\max(3,n)$. It constructs the table $H'/Z(H')$ for the specified finite fixed group $H$. In graph twists the index still uses the smaller field parameter. Row 10 requires $q\ge3$. Rows 13–15 have odd exponent at least three at characteristics $2,3,2$ respectively. Row 16 has characteristic two and exponent one. For tags zero through two the final map is a list from the input to the indicated table, tested for equal orders, bijection and equality on every product.
* Tag three uses one of the 26 literal presentations with zero-based index, in the order and orientation of [the specification](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L555). For a generator $j$ the positive and negative letters are $2j,2j+1$. The data consist of images of the generators in $G$ satisfying the relators, representatives $u_h$ evaluating to the input elements $h$ with $u_1$ the empty word, and derivations

$$
 u_h a\equiv u_{h\bar a}
$$

for every $h$ and every signed letter $a$, in lexicographic order of the pair. Here $\bar a$ is its assigned value. A single move in any context inserts or deletes an inverse pair, a relator or its inverse. A one-word list is allowed. The order of the two sides of this displayed transition is part of the test.

We use $X^g=g^{-1}Xg$ for conjugation. In group formulas $1$ denotes the identity. Write $O(X)$ for the largest normal odd-order subgroup. For a group table $G$ let

$$
K_C(G)\ \equiv\
 \forall V\triangleleft U<G\quad
   (U/V\text{ nonabelian simple}\ \Longrightarrow\ C(U/V)).
$$

The upper subgroup must be proper, and the quotient test uses its own identity-first labelling. Let $D(G)$ consist of the following five requirements.

1. $G$ is nonabelian simple.
2. Its elementary abelian $2$-rank is at least three.
3. Its graph on involutions with edges joining distinct commuting involutions is connected.
4. It has no strongly embedded subgroup at two.
5. $K_C(G)$ holds.

Let $M(G)$ say that for some involution $t$ the group $X_t=C_G(t)/O(C_G(t))$ has a subnormal perfect subgroup with nontrivial simple central quotient. Let $T(G)$ say that $C_H(O_2(H))\le O_2(H)$ for each $H=N_G(P)$ with $1\ne P$ a $2$-subgroup. Write $e_p(G)$ for the maximum elementary abelian $p$-rank in these **full** normalizers, with zero inserted, and $e(G)$ for the maximum of zero and the $e_p(G)$ for odd primes $p$. There is no positive term at $p>n$.

For $i=5,6,7,8$, respectively, set

$$
B_i(G)=M(G),\quad
 T(G)\land e(G)\le2,\quad
 T(G)\land e(G)=3,\quad
 T(G)\land e(G)\ge4.
$$

All group conditions here apart from catalogue existence are tests. Subgroups have $n$-bit masks, strict subnormal chains have at most $n$ steps, and graph connectivity uses at most $n$ rounds of adjoining neighbors. Ranks can be tested by enumerating elementary abelian masks and comparing their sizes with powers. For instance a largest normal odd subgroup exists by the product formula for two normal subgroups and the finite list of masks. The same argument works for $O_2$. Every $C_G(t)$ is proper by simplicity and trivial center. Every $N_G(P)$ in $T(G)$ is proper since a nonabelian simple group is not a $2$-group. No such justification is implicit for an arbitrary join of several local groups.

## 2. Transport of the actual evidence

**A1.** For an isomorphism $\theta:G\to Y$ and accepting data for $Y$, there is a primitive recursive transformation to accepting data for $G$ at the same index.

*Proof.* Locate $\theta^{-1}$ by finite search. The first three tags use the map $w\theta$, with the domain entries ordered by the original labels of $G$. For tag three, if $b_j$ are the generator images in $Y$, use $a_j=\theta^{-1}(b_j)$. For every signed word $v$, induction on its length gives $\theta(\bar v^{\,G})=\bar v^{\,Y}$ since $\theta$ preserves multiplication and inverses. The relators vanish by injectivity. The representative at $h$ is $u_{\theta(h)}$. The derivation in slot $(h,c)$ is the unchanged list in slot $(\theta(h),c)$, since

$$
 \theta(h)\bar c^{\,Y}=\theta(h\bar c^{\,G}).
$$

In particular the empty representative remains at the identity. Encode all lists anew and obtain an accepting trace of the test on the new input. This construction transports any given sizes of words and paths. Its running bound may depend on their codes. $\square$

**A2.** The hypothesis $K_C(G)$ gives simultaneous answers for all nonabelian simple sections of every proper subgroup of $G$, including iterated sections and sections of proper-subgroup quotients. An isomorphism type in a finite such list can use a single index throughout.

*Proof.* For $Y=U/V$ write $\pi:U\to Y$ for the projection. For $D_0\triangleleft B\le Y$ put $W=\pi^{-1}(B)$, $Z=\pi^{-1}(D_0)$. Then $Z\triangleleft W\le U$ and

$$
 W/Z\longrightarrow B/D_0,\qquad wZ\longmapsto\pi(w)D_0
$$

is well defined and multiplicative by normality. It is onto by the definition of $W$ and its kernel is trivial by the definition of $Z$. If $U<G$, no further restriction on $B$ is needed. If $B<Y$, we have $W<U$ even when $U=G$, and

$$
 |W/Z|=|B/D_0|\le |B|\le |Y|/2.
$$

Iterating the preimage operation along a supplied chain keeps an explicit isomorphism, transporting intervening masks back before the next step. In particular a component $M\le X_t$ uses the preimages of $M$ and $Z(M)$ in $C_G(t)$ to obtain a catalogue answer for $M/Z(M)$ even before any lifting of $M$.

For simultaneous positive witnesses on a tested list of $s$ questions, induct on the length of a correctly filled prefix. The invariant is existential, with the prefix, its witnesses and the trace of its validity check as data. The next position is either inactive or has a witness by hypothesis. Append by I, Lemma 1.2. Repeated isomorphism types can be detected by testing at most $n^n$ maps between two tables of size at most $n$. Use the first occurrence for the index and a chosen isomorphism to that occurrence in A1. For quotient tables $Y_i$ all identified with one representative by $\theta_i$, the maps $\theta_j^{-1}\theta_i$ compose consistently. If an application prescribes other embeddings or overlaps, these maps have no automatic agreement with them. A homomorphism on a proper section supplies no map on $G$ by this argument. $\square$

## 3. Section induction and the original input

**A3.** Over $I\Sigma_1$ the exhaustiveness sentence of the project is equivalent to the conjunction of the four assertions

$$
 \forall G\quad D(G)\land B_i(G)\ \Longrightarrow\ C(G).
 \tag{1}
$$

*Proof.* The [arithmetic input test](../../../../releases/cfsg-v2.0.0/cfsg.tex#L360-L445) requires $n>1,c>0$ and reads the product at slots $nx+y$ of $(b,c)$, with the rank array at $n^2+na+h$. If it passes, the group laws with identity zero hold. For $a\ne1$ the rank at $1$ is zero. Each $h\ne1$ has a predecessor $x$ of strictly smaller rank and satisfies $h=xd$, $gd=ag$ for some $g,d$. In any normal subgroup containing $a$, a missing element of least rank is impossible since $d=g^{-1}ag$ belongs to that subgroup. This proves simplicity. Conversely, in a simple group start at $1$ and adjoin right products by the conjugates of $a$. The reachable elements form a normal subgroup, since inverses of elements are nonnegative powers in a finite group. All elements are reached by simplicity. Shortest paths have at most $n-1$ steps by erasing repeated vertices, and first reaching times give the desired ranks. Run this procedure for each $a\ne1$, use any valid dummy row at $1$, and encode the two arrays. Thus the coded assertion implies $C(G)$ for every simple table, hence (1).

For the converse first consider a simple table for which $K_C$ is available. In the abelian case every nonidentity element generates a normal subgroup, hence generates the group. Composite order is impossible by taking powers, so use tag zero. For $2$-rank at most two use [IV, Theorem 22.4](../../FinalRank/22-catalogue.tex#L363-L405), with no classification hypothesis. Otherwise the graph has vertices. Strong embedding or failure of connectivity gives the answer by [II, Theorem 12.5](../../Embedding/12-recognition.tex), since a nonempty disconnected graph fails preconnectedness. In all other cases $D(G)$ holds. [II, Theorem 13.15](../../Embedding/13-cores.tex) gives exactly one of $M(G),T(G)$ in this simple group of rank at least three. Its coverage hypothesis follows there from perfection. The local condition uses the full normalizers in §1. Comparing $e(G)$ with three gives precisely one case of (1). This proves the one-group implication.

Fix now an arbitrary simple input table $G_0$ of order $n$. For each label use a ternary digit for outside $U$, in $U\setminus V$, or in $V$. Among the $3^n$ words keep as active the pairs $V\triangleleft U\le G_0$ with $U/V$ simple, retaining a dummy entry at every other position. Use least coset representatives, identity first. For a variable $j$, the invariant is

> There exists one list of length $3^n$ with accepting answers and traces at every active position of order at most $2^j$, and dummy entries elsewhere.

Existence of such a list is $\Sigma_1$ by the tested matrix and its trace. At $j=0$ there are no nontrivial simple groups of order at most one. In passing from $j$ to $j+1$, fix a witnessing list. For every newly active table $Y=U/V$, all its required $K_C$ positions have preimages as in A2 with order at most $|Y|/2\le2^j$. Reading the list and applying A1 supplies exactly the required answers. The one-group implication gives the new witness. Prefix induction as in A2, retaining the old list as a parameter, collects the new list. Both inductions are existential, with no induction on a statement universally quantifying over all simple tables. Since $2^n\ge n$, the final position $G_0/1$ answers the question by A1.

On a passing triple $(n,b,c)$ this uses the original product array. Recoding the output and its trace leaves both input arrays, including the unused row, unchanged. The verifier uses the first $n^2$ cells and the newly encoded data. Thus the sentence with the original input variables follows, without any uniqueness requirement on successful rank arrays. $\square$

## 4. Stronger induction when groups outside the section list are needed

The next variant permits a comparison with unbounded orders in a lower rank. The device of one table per presentation is from [the indexed specification](../../../../releases/cfsg-v2.0.0/cfsg.tex#L625-L692). We give the justification to distinguish maximization in arithmetic from a terminating search procedure.

**A4.** There exists a finite list $J$ with one slot per literal presentation, either blank or containing a finite group table and a successful certificate for that presentation, such that $C(G)$ is equivalent for *all* tables $G$ to a tested predicate $C_J(G)$. For any such exact $J$, a successful test supplies a witness by a primitive recursive operation with parameter $J$.

*Proof.* At each presentation ask the existential question whether a table with a certificate exists. Count the questions having such a witness of code at most $t$. The possible counts are bounded by 26 and attainment is existential, so choose a maximal attainable count by [I, Lemma 1.5](../../OddOrder/01-arithmetic.tex#L270-L317). At any attaining $t$, every positive answer is present. A missing witness would raise the count at the maximum of $t$ and its code. Retain one positive table and certificate per answered index. The definition of $J$ makes no assertion about the finiteness of any one presented group.

For two tables $X,Y$ certified at the same presentation, define $F:X\to Y$ by evaluating the representative for $x$ in $Y$, and $F':Y\to X$ in the same manner. The derivation in the transition slot of $X$ preserves evaluation in $Y$, so

$$
 F(1)=1,\qquad F(x\bar a^{\,X})=F(x)\bar a^{\,Y}.
$$

Induction on prefixes gives this for a word in place of $a$. Substituting the representative for another element proves multiplicativity. Substituting a representative from $Y$ at $x=1$ gives $FF'=1_Y$, and interchanging the tables gives $F'F=1_X$. Thus a supplied certificate at the stored index yields an isomorphism, and conversely A1 transports the stored certificate along any isomorphism.

For tags zero through two enumerate the specified bounded indices and all maps to the resulting tables of the same size. For tag three enumerate all maps to the stored tables of the same size. The union is a single tested predicate, exact for the chosen $J$. If a test succeeds, retain its index and label map or transport a stored word witness. For an arbitrary list of valid entries with blanks the implication from a successful test to $C(G)$ remains true. The converse requires coverage. In particular choosing blanks in order to make a premise weaker does not implement this maximum. $\square$

**A5.** Fix a finite tuple $\rho$ of primitive recursive numerical invariants of group tables, compared lexicographically. Suppose that for every nonabelian simple $G$ and every nonabelian simple $U/V$ with $V\triangleleft U<G$ one has $\rho(U/V)<\rho(G)$. Set

$$
 J_\rho(G)\ \equiv\
 \forall Y\quad
 (Y\text{ nonabelian simple},\ \rho(Y)<\rho(G))\ \Longrightarrow\ C(Y).
$$

One may add $J_\rho(G)$ to the antecedent of each of the four implications (1) and retain the equivalence with exhaustiveness.

*Proof.* The forward implication follows by restriction. Suppose there is a failure on some simple table. Choose the exact list $J$ of A4 once, independently of every subsequent rank comparison. Relative to $J$, being a failing simple table is a test. The assertion that some such table realizes a specified first coordinate is existential. Minimize this coordinate by I, Lemma 1.5, then the next subject to equality of the preceding ones, continuing for the fixed number of coordinates. This produces a failing simple table $G$ of least $\rho$, since each attainment includes an actual table. It is nonabelian by the elementary abelian case of A3. By minimality $J_\rho(G)$ holds and includes $K_C(G)$. Now the one-group proof of A3 uses the four strengthened hypotheses at that very $G$, a contradiction. $\square$

Examples are $\rho(G)=|G|$ and

$$
\rho(G)=\bigl(s_2(G),|G|\bigr),\qquad
s_2(G)=\max\{r_2(U/V):V\triangleleft U\le G\}.
$$

Indeed the preimage map in A2 proves monotonicity of the **sectional** rank under taking sections. One may put several fixed such invariants before the order, or use the exponent of a fixed prime in $|G|$ by the subgroup order formula. With the displayed pair the antecedent includes *all* simple groups of smaller sectional rank even if their orders are larger. It need not cover all groups of smaller order. One must use a common ordering for the minimality argument. It would be invalid to borrow incompatible advantages of separate minimizations at the same $G$. Ordinary elementary rank lacks the required monotonicity in general, since $Q_8$ has elementary $2$-rank one and $Q_8/Z(Q_8)$ has rank two. No replacement of $s_2$ by ordinary rank is made here. A5 gives an alternative target when proving the overall sentence. It does not entitle one to infer $J_\rho$ from $K_C$ on an arbitrary given table.

## 5. Reduction to the unresolved cases

**A6.** In each implication one may remove any specified alternatives on which the conclusion already follows. One may also add consequences of the antecedent, with their actual quantifiers. In particular for B6–B8 take the labels in [P1](Pivots.md#1-a-normalizer-with-a-strongly-embedded-quotient-stabilizer) to be $\Omega_1 Z(S)$. The following restrictions are available simultaneously.

* No nonidentity subgroup of the center of a Sylow $2$-subgroup is weakly closed there. In particular $S$ is nonabelian and has a noncentral involution. Also $e(G)\ge1$, so $e=0$ can be removed from B6.
* [The sectional rank bound](Frattini.md) gives $|\Phi(S)|\ge4$ and $e_p(G)\operatorname{ord}_p(2)\le s_2(G)\le v_2(|G|)-2$ for every odd $p$. [AI](AbelianIndex.md) excludes abelian subgroups of index two in $S$.
* There are Sylows $S,T$ meeting in a nontrivial $P$ as in P1. The full normalizer $N_G(P)$ has $2$-core $P$. Its quotient by $P$ has a strongly embedded stabilizer of one of the central subspaces, with the precise rank-one or three-model alternative P3. The numerical conclusions P4–P6 hold at the same $P$.
* If the quotient has $2$-rank at least two and the normalizer contains a Sylow $2$-subgroup of $G$, the faithful witness in P7 is obtained with that Sylow. In B6 the empty faithful case therefore has either the rank-one alternative or a normalizer of smaller $2$-part.

For B5, [V, Definition 1.1 and Theorem 1.2](../../Double/01-transfer.tex#L27-L72) remove the case of an **actual** normal perfect $L\triangleleft C_G(t)$ with $Z(L)=\langle t\rangle$, $L/Z(L)\simeq A_m$, $m\ge8$, satisfying one of $r_2(C_G(L))=1$ and oddness of $C_G(L)\cap C_G(L)^g$ for every $g\notin C_G(t)$. The outputs are tag three at positions 10 and 22 as appropriate. Any use of a quotient component to enlarge this exit requires an additional proof. The [case ledger](Cases.md) keeps this and other extensions distinct.

*Proof.* In each instance use the one-group proof at the relevant alternative. P1–P7 are independent of $K_C$, and the hypotheses of Part V are stated in full here. The restriction for the empty case follows by contraposition at the same $P$ and $R$, using conjugation of the witness when the Sylow subgroups differ. Each added restriction is valid for arbitrary groups in its indicated domain. Hence the section induction of A3 and the separate stronger induction of A5 both apply. $\square$

The assertions still needed are the resulting restrictions of (1), or sufficient subcases in the ledger. In particular a proper section of known type, a bounded order without a recognition proof and compatible model names without compatible maps are insufficient to invoke A1 on the ambient table.
