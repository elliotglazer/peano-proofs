# The local arguments and fixed comparisons in §§25–27

The reference text is [the transfer manuscript](../../Papers/transfer.tex#L9046-L10215), SHA-256 `7e176b48beebe6cbca84a774ee6488a245a26e79d61478510b665f3a622eb435`. The local manuscript is [*Solvable local actions in quasithin groups*](../../Empty/empty.tex#L90-L146), SHA-256 `87fbbfb81745e9dbfb1fdd2e83b534181d204b3f80e96c7c92cb6f45188bfd3a`. In references to the [ordinary finite arguments](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin) use B, E, R and V for Background, EmptyFaithful, Recognition and Vol2. Line numbers refer to the Lean source at that revision. These references specify mathematical deductions. No inference from elaboration, a software verdict or a theorem attributed to an unpublished paper is needed here.

The claim checked is the implication at [the retained application](../T17.md#L1-L10). In particular the elementary two-rank is at least three, every full two-local has characteristic two and the proper simple sections have their indexed answers. For §27 take the six fixed tables in the proposition to be the three sporadic tables at positions $6,7,1$ and the three Lie tables at $(12,0,2,1),(16,0,2,1),(1,2,3,1)$. A simultaneous negative test against these six tables can be used throughout [the local argument](../T19/Local.md#L8-L10). It is used by rejecting the successful identifications in §§2–3 there. The later deductions require the resulting field and small-index restrictions. This specialization proves the stated six isomorphism alternatives and supplies the indexed answer. It leaves aside the extra changes of presentation in the source's stand-alone native restatement, including the degree-1755 labelling, the eight-dimensional triality seed and the conversion of the unitary group to $G_2(2)'$.

## 1. Inputs to the two reductions

**Unique maximal local.** Use [U §§2–5](../../../HighRank/quasithin/Unique.md), [the details of confinement](../../../HighRank/quasithin/Local-review.md#L29-L73) and [the second maximum](Confinement.md#L5-L14). The new Sylow candidate has the original order and exceeds the bound for the two-parts of intersections with outside conjugates. The full normalizer of its distinguished subgroup can therefore be used even when this subgroup is not normal in the escaping group. The two possible socle factors are factors of an actual proper numerator. The proof in [§25](../T17.md#L50-L59) transports the Sylow group, the square of any interchange and the labels of the proper-section answers to these factors. The abelian-Sylow shortcut at the opening of [Socle §4](../../../B6/Socle.md) can be omitted. Apply the catalogue test also in this case. The comparison of two odd tori and the projective-line calculation are needed only after the linear group is known. In the paired production equality gives the product of the projected elementary groups. In the quotient calculation with right conjugation the inverse of the displacement gives the homomorphism, since the displacement itself satisfies $f(gh)=f(h)f(g)^h$.

**Several maximal locals.** The input [Local, Theorem 1](../../Empty/empty.tex#L106-L130) is a working proof, with the particular applications recorded in [A1–A10 and B1–B5](../../Empty/REVIEW.md#L7-L34) and [the transfer of §§2–17](../T18.md#L55-L149). The test for failure of a faithful local is made inside $\langle T,L\rangle$. It gives (S) on every $X\ge T$ with $O_2(X)>1$ by [the action-kernel argument](../T18.md#L24-L44). It would not suffice to test just the maximal members. For those members $N$, $V_N$ is nontrivial and normal, so $N=N_G(V_N)$ by maximality. Thus the two ways of writing $C_N(V_N)$ and $C_G(V_N)$ in the comparison of maximal members agree. The conclusion is exactly $\mathcal M=\{C,M\}$ with $C=C_G(Z)$. It is this equality which permits the minimal escape into $C$.

Two uses of the simple-section list in the proof of Local have different inputs.

* In §8 use the moving irreducible $X$ of the preimage. For $Q=O_2(H)$ the action kernel modulo $Q$ lies in the odd core of the parabolic action. Otherwise it supplements the Sylow subgroup by uniqueness of the maximal subgroup over $T$, and the simple binary module would be trivial. Thus the Sylow image is faithful. The small-cost test (41) and the two-stable-overgroup test (42) apply together. Equality at a surviving linear action uses [the two production arguments](../T18.md#L104-L106).
* In §10 the available hypotheses give (42) and the rank tests. The small-cost premise of (41) is absent. The second argument uses instead the displacement of the square of an odd product on a moving factor of $Q/\Phi(Q)$, including the lift of that product [before passing to the representation](../T18.md#L108-L120). In particular, for two first Janko factors an element with order divisible by $19$ costs at least $18$ binary dimensions against a bound of $12$. For the symplectic four-space the orbit of a single tensor slot costs $6f$ and any larger support costs at least $8f$ against $4f$. These uses retain the odd kernel where needed. The $M_{11}$ and $J_1$ small-cost exclusions of §8 cannot be substituted at this step.

In both uses the section numerator lies in $N_G(Q)<G$. Lifting through a two-kernel gives the odd elementary rank bound two. Arbitrary sections have only the general bound three. The central-torsion induction and the strict descent in the quadratic replacement are [given separately](Confinement.md#L16-L18). In §§16–17 of Local one splits only the action. The preimage $K_*$ fixing a moving factor has odd quotient modulo $K_*\cap Q$, so its elementary image comes entirely from $K_*\cap Q$. This is the [corrected kernel statement](../../Empty/REVIEW.md#L47-L53). Taking the entire preimage inside $Q$ would be unjustified.

**The order-sixteen exit and the two auxiliary calls.** Use [Split](../../T18/Split.md), [Kernel](../../T18/Kernel.md), [Flags](../../T18/Flags.md), [Geometry](../../T18/Geometry.md) and [Transfer](../../T18/Transfer.md) as in [the proof of F](../T18.md#L157-L177), to get $V\le O_2(H)$ for a minimal $T\le H\le C$ escaping $M$. In the alternating-form argument allow the radical until the two-core of the action has been eliminated. The graph construction uses the two dual stabilizer tests. The last transfer uses the odd index in the **full** centralizer. Then [Pairs](../../T18/Pairs.md) gives the elementary span, and [Moving](../../T18/Moving.md) uses the first moving-factor inequality above on its sections. At the action on $\Omega_1Z(O_2(H))$ use failure of the witness test on the whole normal elementary group, as [explained here](../T18.md#L180-L201). This proves $H\le T C_G(U)$, where $U=\langle u_1,u_2\rangle$. It does not imply that all of $C$ normalizes $U$. The two nonzero orbit lengths on $V$ are six and nine. The first orbit gives the two planes by closure of their triples under nonzero sums. Thus for either order of these planes [15.3.44–45](../T19/Sixteen.md) gives $C_G(u_1)\le M$ at E/T1531Stage1 30–63. Now $T C_G(U)\le M$, a contradiction. The remaining normalizer fields, the generation argument and the subsequent candidate descriptions after M are unnecessary.

For 14.1.11 the passive choice is $B$ itself. In the active case the characteristic subgroup of $B$ normal in the chosen coordinate group is produced by the [translate argument and split exclusion](../T18.md#L217-L231). One rotation together with $T$ realizes the full action. For 14.1.13 use [the marked quotient proof](../T18.md#L233) and [the prerequisites to pushing up](../T19/Shared.md), preserving the intersection of the centralizer with the group acting. The [wreath exclusion](Restricted.md) here uses only its §§2–3. For the use of C.1.18 the bounded choice in [Confinement §3](Confinement.md#L20-L29) suffices. In the linear-three alternative the [corrected C.1.34](../T19/MS.md#L47-L59) supplies a nonzero fixed part of order $q^2$ in the relevant case. Additional centrality in the ambient group is not a consequence. These deductions are arguments with subgroups and linear actions on the input. None requires a numerical prediction from a sample of groups.

## 2. Calculations used by Local and U

Use the [Lie calculations](../../../HighRank/quasithin/Lie-review.md#L37-L87), [sporadic calculations](../../../HighRank/quasithin/Sporadic-review.md#L5-L85) and [separate fourth Janko calculation](../../../HighRank/quasithin/J4-review.md#L17-L74). In their commands omit the historical directory prefix before B6 or HighRank and work from the [transfer directory](../../../). The recorded replays used Node.js 24.22.3. The first two lists use `node --max-old-space-size=512` with one module per invocation. The corresponding outputs and inputs are as follows.

* [Lie output](../../../HighRank/quasithin/checks/lie-results.txt) covers oddlinear, production, exceptional, special, octagon and [half](../../../HighRank/quasithin/checks/half.mjs). The five overgroup pairs are tested on literal permutations. The universal identities concern the coefficients. For two independent root shifts the weight of an entry fixes both exponents, so evaluation at one checks that coefficient. The counts $120,528,48,2208$ are $r(r-2)$ at $r=12,24,8,48$. In the odd Ree comparison a $3$ by $3$ grid suffices for bidegree at most $(2,2)$. The graph-basis calculation reconstructs at the isolating pivots and compares all coefficients up to $\max(4,2e_i)$, giving $80+280+1664=2024$ comparisons. The failed transpose assertion in dimension 26 was removed. The required Laurent identity uses the inverse word. The signed-entry, exponent, projection and weight changes were rejected. For descent from an equation carrier use [Specialization](../../../HighRank/quasithin/Specialization.md) and the finite chart argument of [T18 §5](../T18.md#L110-L120), including the degree-eleven extension. Small numerical examples alone would give no such descent.
* [Sporadic output](../../../HighRank/quasithin/checks/sporadic-results.txt) covers sporadic-rank, mathieu, smallactors, binary, held and [subgroups](../../../HighRank/quasithin/checks/subgroups.mjs). The [index partition](../T18.md#L122-L135) accounts for all 26 positions. A tuple satisfying the literal words respects each step of each supplied signed transition. Evaluation thus gives the homomorphism, injective for a nontrivial image of the supplied simple group. This needs neither a second presentation-order proof nor an identification assumed from a dataset name. For (42) the two subgroups normalized by the computed Sylow group are distinguished by characteristicity or their actual orders. Full equality after a shortened key and stabilizer descent on the complete point list justify the generation tests. Invalid relator, point image, base and membership inputs failed.
* [J4 output](../../../HighRank/quasithin/j4/results.txt) is obtained with `node HighRank/quasithin/j4/verify.mjs`. The paired stabilizer actions and full matrix comparisons give the transitions in [J4-1 to J4-5](../../../HighRank/quasithin/J4.md). The positive integer balance makes the count on each coset constant by propagation of a maximum to predecessors. Hence the true index **divides** $173067389$ and is odd. The row-sum-preserving change violates balance. Other checks reject a missing transition and a false translation with the same key.

These are earlier replays. For this comparison I checked the installed copies against the [SHA-256 manifest](../../../HighRank/SOURCES.tsv). All 75 selected rows match the column `copy_sha256`. To repeat, select paths with the regular expression below and hash the file at each path from the transfer directory. It includes the auxiliary data and some illustrative tests. A matching copy verifies provenance only. In particular [the sample tests](../../../B6/Tests.md) supply no universal inference.

~~~text
^(B6/|HighRank/quasithin/(checks/|j4/)|B5/(tuple.mjs|eights.json)|B7/(sporadic.mjs|data/(ThImages.txt|sporadic.json))|Shared/catalogue_data/words.json)
~~~

## 3. Fixed binary cohomology bounds

Here is a direct verification of the fixed numerical inputs in [I.1.6](../T19/I16.md#L5-L30), including the call at [§27](../../Papers/transfer.tex#L9946-L9963). The variable families use §2 of that note. Pull back by the epimorphism from the specified model $D$ onto the action. Write $U=[W,D]$ and $Z=C_W(D)$. When $Z=0$ the displacements of representatives embed $W/U$ in $H^1(D,U)$. When $U=W$, extending a linear functional on any fixed $F\le W$ and taking its displacement embeds $F^*$ in $H^1(D,(W/F)^*)$. Indeed a fixed extension vanishes on $[W,D]$. In the cover test apply this last assertion to $U$ with $[U,D]=U$ and $F=U\cap Z$. Thus only **upper** bounds on cocycles modulo coboundaries are wanted. The following arguments use $f(gh)=f(g)+gf(h)$.

1. For the sum-zero permutation modules on five or seven letters the bound is zero. On the whole permutation module the base coordinate at $i$ of the restriction to the point stabilizer is a homomorphism to the binary field. It vanishes by generation by three-cycles. Setting $v_{gi}=f(g)_{gi}$ is then well defined, and $f(h)=v+hv$. Project off constants. On six or eight letters take the sum-zero quotient by constants. Its restriction to the point stabilizer is the previous odd module by choosing the representative zero in the last position. Normalize $f$ to vanish there. The extra generator $(12)(n-1,n)$ normalizes the alternating subgroup on the first $n-2$ letters, so its value is fixed by that subgroup. Invariants lift because the subgroup has no homomorphism to order two. The first $n-2$ coordinates are equal, and the last two are equal by the sum condition. This leaves one parameter modulo constants. All these hearts are self-dual by the dot product.
2. For $A_7$ a nonfaithful representation is trivial by simplicity, giving zero cohomology by perfection. In a faithful four-dimensional representation a three-cycle has no fixed vector. Otherwise its centralizer would embed in $\mathrm{GL}_2(2)\times C_3$ of order 18 while containing $A_4\times C_3$. For the affine action defined by $f$ the three-cycle has a unique fixed point, also fixed by its cyclic subgroup's normalizer. The normalizer has odd index $35$, so summing the translates of the point gives an affine fixed point. This proves the zero bound for either module. In the triple cover of $A_6$ the specified central scalar of order three has the same unique-fixed-point property, immediately giving the zero bound.
3. Write $x_{ij}=1+E_{ij}$ in $\mathrm{SL}_n(2)$ and $f_{ij}=f(x_{ij})$. On the natural module $f_{ij}$ has $j$-coordinate zero. Commuting with $x_{k\ell}$ on two outside indices forces its $\ell$-coordinate zero. At $n=3$ the remaining third coordinate is a single common parameter by conjugation by permutation matrices. Indeed the change on conjugating a cocycle back is a coboundary, whose value is in $\langle e_i\rangle$. On the kernel of this parameter, or for $n=4,5$, write $f_{ij}=a_{ij}e_i$. The relation
   \[
             x_{ik}x_{kj}=x_{kj}x_{ik}x_{ij}
   \]
   gives $a_{ij}=a_{kj}$, so these values give a coboundary. The elementary matrices generate by elimination. Inverse transpose gives the dual statement.
4. For the exterior square at $n=4,5$, invariance under $x_{ij}$ excludes all terms containing $j$ without $i$. At $n=5$, to kill the coefficient of $e_\ell\wedge e_m$ disjoint from $i,j$, commute with $x_{k\ell}$ for the fifth index $k$ and compare $e_k\wedge e_m$. At $n=4$ the one disjoint coefficient is a common parameter by permutation conjugacy, since every coboundary value contains $i$. On its kernel or at $n=5$, write $f_{ij}=e_i\wedge v_{ij}$ with $v_{ij,i}=0$. The preceding three-index relation gives
   \[
    e_i\wedge(v_{kj}+v_{ik,j}e_k)
       =e_i\wedge(v_{ij}+v_{ij,j}e_k).
   \]
   Comparing a fourth coordinate shows that $v_{ij,\ell}=b_{j\ell}$ is independent of $i$ for $\ell\ne i,j$. The $k$-coordinate gives $b_{kj}=b_{jk}+v_{ij,j}$. Commuting $x_{ij}$ with $x_{k\ell}$ and comparing $e_i\wedge e_k$ gives $b_{j\ell}=b_{\ell j}$. Hence $v_{ij,j}=0$ and the values are the coboundary of $\sum_{j<\ell} b_{j\ell} e_j\wedge e_\ell$. This proves bounds one and zero respectively, also for the dual by inverse transpose.
5. For the derived Cayley group over two the following small array calculation makes the bound one reproducible by hand. Use the [Zorn coordinates](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Background/JonesParshallG2.lean#L54-L206) $(r,u,v,s)$ and the maps
   \[
      X(d)(r,u,v,s)=(r+d\cdot v,\ u+(r+s+d\cdot v)d,\ v+d\times u,\ s+d\cdot v),
   \]
   $Y(d)$ given by exchanging $u,v$ in this formula and the corresponding outputs, and $T_{ij}$ acting by $x_{ij},x_{ji}$ on $u,v$. In characteristic two the multiplication and norm identities follow by substitution as at lines 133–206 of the source. The stabilizer of the first diagonal idempotent preserves the two off-diagonal spaces by left and right multiplication, acts on them by mutually dual matrices by the dot product, and is generated by the $T_{ij}$. The nontrivial trace-one idempotents have $s=1+r$ and $u\cdot v=0$. The images of the first diagonal idempotent and its complement by $Y(v)X(u)$ exhaust them. The two diagonal idempotents are interchanged by $X(e_1)Y(e_1)X(e_1)$. Conjugating by the stabilizer thus proves generation by
   \[
   g_0,\ldots,g_7=X(e_1),Y(e_2),T_{12},T_{13},T_{21},T_{23},T_{31},T_{32}.
   \]
   Read digits as products in written order acting on columns. Put $a=615165,\ b=753735$ in this alphabet. These are commutators. On the alphabet $(g_0,a,b)$ the words for $g_0,\ldots,g_7$ are respectively
   ~~~text
   0  101021012  210110122  101101
   210121121012  0211211021212  12102112101  0101221012101
   ~~~
   On the alphabet $(a,b)$ one has
   \[
    g_0ag_0=1001101011001010,\quad g_0bg_0=b,\quad a^3=b^3=1,\quad
    01010011010=10010110101.
   \]
   Thus $a,b$ generate the derived group. To check all products, encode a row by hexadecimal bits with the first entry least significant. Replace a row in multiplication by the exclusive-or of the selected right rows. The resulting eight rows and the middle six on the trace-zero quotient by scalars are
   ~~~text
   a   7b af 76 a5 bd 5a cd fa       A   17 3b 12 1e 2d 26
   b   01 0e 08 0c 10 60 30 80       B   07 04 06 08 30 18
   ~~~
   The quotient is self-dual by the polar norm. For a word $iw$ use the six by twelve matrix $\Phi(iw)=P_i+M_i\Phi(w)$ with $\Phi(\varnothing)=0$, $P_i$ the projection on block $i$ of $(f(a),f(b))$, $M_0=A,M_1=B$. The two cube relations followed by the difference of the displayed equal words give the rows
   ~~~text
   5 0 0 c 0 9        c0 0 0 200 200 0        39e 357 c 9 352 0
   ~~~
   The nonzero reduced rows are $9,192,\mathrm c,\mathrm{c0},200$ in hexadecimal. The stacked rows of $A-I,B-I$ are
   ~~~text
   16 39 16 16 3d 6    6 6 2 0 20 38
   ~~~
   and reduce to the six unit rows. Thus the bound is $12-5-6=1$. Only necessary relations of the generated group enter. This is a short check of the actual words of B/JonesParshallG2TwoCertificate8952Inputs and B/JonesParshallG2TwoH1, independent of the order of that group.

## 4. The two vertices of indices five and three

Write $H,L$ for the first and second vertices and $T$ for the edge. The inputs are [T19, Local §3](../T19/Local.md#L44-L57), in particular $H\le C=C_G(z)$, $L=YT$, $V\le O_2(H)$ and $O_2(\langle H,L\rangle)=1$. The hypothesis on the amalgam is precisely [Hyp53](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/GoldschmidtFan86Hyp.lean#L13-L30). Use the track, arc and radius-five arguments [there](../T19/Local.md#L48-L56) and [the finite tree operations](../T20/Trees.md). The fixed bound is for the vertex groups. For the ordinary result after that bound the proofs are R/GoldschmidtFan86AsmI3 16–96, AsmT 21–47, Sec9Tail and PresTree 47–80 with the common prefix GoldschmidtFan86. They obtain quotient order twenty, edge order $2^n$ for $n=11,12$ and the displayed vertex relations with links. The two further comparisons needed at this point admit the following direct proofs.

### 4.1. Uniqueness without the presentation order certificates

Use exactly [Sec9Pres1](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/GoldschmidtFan86Sec9Pres1.lean#L11-L37), [Sec9Pres2](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/GoldschmidtFan86Sec9Pres2.lean#L12-L73) and [Sec9Amalgam](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/GoldschmidtFan86Sec9Amalgam.lean#L16-L65). Put $\delta=n-11$. Work in the abstract groups on the generators subject to those relations alone.

* At the first vertex take $z_a$, then the five $z_j$, then the five $y_j$, then $c$ if present. The successive order factors are at most $2,16,16,2^\delta$ by the involution, commutator and two product relations. Each preceding subgroup is normalized by the next generators. For $c$ this uses $c^2=z_a$ and the specified commutators. The resulting subgroup is normal under $x,w$ by the permutation and centrality relations. The quotient has at most $5\cdot4$ elements from $x^5=w^4=1,\ x^w=x^2$.
* At the second vertex take first the three $z_{a,i}$, then $u_b$, then the three $y_{m,i}$, then the three $z_{m,i}$. The bounds are $4,2,4,8$. The three $y_{m,i}$ commute by their squares and product, and commute with $u_b$ by rotation of the given relation by $x_b$. The last commutators lie in the preceding groups. This subgroup is stable under $x_b,t,w_1$, using the product to eliminate $y_{m,2}$ in the $w_1$ calculation. Hence it is stable under $w_2=w_1^{x_b}$, and under $c_b$ when present. In the quotient the images of $w_1,w_2,c_b$ when present generate a normal elementary group of order at most $4\cdot2^\delta$ by the squares and relations 9.13. The remaining $x_b,t$ give order at most six.

The upper bounds are $5\cdot2^n$ and $3\cdot2^n$. The generating assignments to the actual vertices attain them by the edge indices. Comparing the two assignments for each vertex gives isomorphisms preserving all generators. The linked pairs generate the diagonal image of the edge because their second components generate its second image and that inclusion is injective. Thus the same two isomorphisms give the required edge isomorphism with **both** squares commuting. This replaces Certificates 4220–4223 in PresIso11 73–109 and PresIso12 75–125. It proves uniqueness even without separately translating any relations into signed lists.

### 4.2. Two concrete amalgams

The next calculation uses only matrices of size 26 over two. Its reproducible form is Appendix A. Take $s,r,S,R,u_i,z$ as in [the Tits construction](../../Tits/tits.tex#L155-L232). Put $T_*=\langle u_0,\ldots,u_7\rangle$, $H_*=\langle T_*,R\rangle$, $L_*=\langle T_*,S\rangle$. Give $u_i$ parity $i\bmod 2$ and $S,R$ parity zero. Write a subscript $0$ for the parity kernels. The following checks apply to these vertex groups independently of an identification of any completion.

The ordered words $\prod u_i^{e_i}$, with $0\le e_i<2$ or $4$ at even or odd positions respectively, give $4096$ distinct matrices. Close this list under right multiplication by the eight generators checking parity at every product. Use the left coset representatives given by powers of $s r R r s$ and $sS$, of orders five and three. For every generator and representative check the unique next representative and the residual element of $T_*$. The parity of the residual equals the assigned generator parity. As the representatives themselves have even words, this proves well-defined parity on each vertex, with identical restriction to the edge. The resulting permutation groups are affine on five and three points. Their kernels in the edge have orders $1024,2048$ and in the even edge $512,1024$, respectively. Thus the images are the full affine groups in both pairs. They have trivial two-core since any normal two-subgroup centralizes translations. No element of odd prime order centralizes the respective kernel, since a generator of a Sylow subgroup of that order moves a member even of the smaller kernel. This proves characteristic two. The intersection is the edge by the relatively prime indices. A common normal subgroup lies also in the conjugate of the edge by $(SR)^4$, whose intersection with it is trivial by comparison of the ordered words.

The affine groups here are the required models. In [E/S1422Sz 99–132, 150–160](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/EmptyFaithful/S1422Sz.lean#L99-L160) the four unipotents are the powers of the matrix $a$ with binary rows encoded as decimal $11,14,12,8$. The torus is trivial. For the reversal $w$ with rows $8,4,2,1$, $b=wa^2$ has order five and $aba^{-1}=b^3$ by multiplication of these four rows. Hence the group is $5:4$. The three-point model is the faithful permutation action on the three nonzero binary vectors in dimension two. We have verified Hyp53 in each case. Uniqueness now identifies the actual pair with the even or the full pair according to edge order. This comparison avoids the additional existence statements about maximal parabolics in the two standard completions.

### 4.3. The full centralizer at both sizes

Use $P=O_2(H_*)$, $P_0=O_2(H_0)$ and $Z=\langle z\rangle$. Both edges have center $Z$ and $H_*$ centralizes $Z$. Appendix A checks
\[
 E=C_P(P/Z)=C_{P_0}(P_0/Z),\quad |E|=32,\qquad F=C_P(E),\quad |F|=64,\quad F\cap P_0=E .
\]
Here the first centralizers mean the preimages of the centers modulo $Z$. The set of elements squaring to one in $F$ is exactly the elementary group $E$. Commutation pairs $P/F$ perfectly with $E/Z$ into $Z$, by the definitions and equal orders. The same holds at the even vertex with $P_0,E$ replacing $P,F$. The five-element fixes just $Z$ in $P_0$. Hence it acts fixed-point-freely on $P_0/E\simeq P/F$, since any stable coset of size 32 has a fixed point. This four-space is irreducible for it by the order of two modulo five.

Let $P_H$ denote the radical actually selected and $Q=O_2(C)$ for $C=C_G(z)$. Then $Z\le Q\le P_H$, since $Q\le T$ and $H$ normalizes $Q$. The kernel in $C$ on $Q/Z$ is contained in $Q$ by characteristic two. Indeed any odd-order element of the kernel centralizes $Q$ by its displacements in $Z$, so this normal kernel is a two-group. Thus $E\le Q$. If $Q\le F$, $E$ is the set of elements of $Q$ squaring to one. Otherwise $Q$ projects onto $P/F$. In $P/E$ the two normal factors $P_0/E$ and $F/E$ form a direct product. A proper supplement of $F/E$ stable under the five-element is $P_0/E$ since there is no nonzero invariant functional on the first factor. Hence $Q=P_0$ or $P$, and $E=C_Q(Q/Z)$. In all cases $C$ normalizes $E$.

An odd-order element of $C$ fixing $E/Z$ acts trivially on $E$, on $C_Q(E)/E$ of order at most two, and on $Q/C_Q(E)$ by pairing with $E$. It centralizes $Q$, so is trivial. The kernel on $E/Z$ therefore lies in $Q$ and contains $P_H$. Hence $Q=P_H$. In either case exactly five nonzero cosets of $C_Q(E)$ in $Q$ admit an involutory lift. In the full case all involutions of $T_*$ are even. This invariant set spans the four-space by irreducibility. Consequently $C/Q$ acts faithfully on five letters. The odd index $[C:H]$ divides six and cannot be three, since a subgroup of order sixty in $S_5$ is $A_5$ and cannot contain $5:4$. This proves $C=H$.

### 4.4. Transfer and recognition

In the full edge the element at position 16 has order four, odd parity and square $z$ at position 32. The numbering starts at zero and the first digit varies fastest. Of the 143 involutions, 116 are fused in the two vertices to position 64, centralized by $sS$ of order three. None is conjugate in $G$ to $z$ because $3\nmid |H|$. Among the other 27, only $32,256,288$ occur as squares of even elements. Each of these three is fused to $z$ by $L$ alone.

Suppose the element at 16 had a $G$-conjugate in the even edge. Its square would be one of these three, hence conjugate to $z$ by $L$. After this conjugation the element itself still has even parity in $L$, and belongs to $C_L(z)=L\cap H=T$. Its square now equals $z$, so the composite transporter centralizes $z$ and lies in $H$. This contradicts parity in $H$. In transfer from $G$ to $T/T_0$, all fixed cosets therefore contribute the nonidentity element, and they are odd in number. The cycles of length two contribute trivially since every involution in $T$ is even, and cycles of length four contribute trivially. This contradicts simplicity. In particular the computation never assumes that a conjugating path for the square also keeps a chosen square root inside the edge at each step.

At the even vertex $|P_H|=512$, $Z(P_H)=Z$ by the computed fixed group and the pairing, and $C_{P_H}(P_H/Z)=E<P_H$, so the class exceeds two. The quotient is $5:4$ and the five-element fixes exactly $Z$ in the radical. These are the hypotheses of David Parrott, [*A characterization of the Tits' simple group*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9EB07794EABCD1A9436737F54E73FCFE/S0008414X00037809a.pdf/div-class-title-a-characterization-of-the-tits-simple-group-div.pdf#page=1), Canadian Journal of Mathematics **24** (1972), 672–685, unnumbered theorem on p. 672, [DOI](https://doi.org/10.4153/CJM-1972-063-0). The published journal text was inspected. No correction affecting this statement was located. Simplicity excludes $G=C_G(z)O(G)$.

For the comparison table use [the proof on the indexed representation](../../Tits/tits.tex#L274-L346) with [its code](../../Tits/tits.mjs), [replay and controls](../../Tits/README.md#L13-L26), [output](../../Tits/tits.txt) and [second calculation](../../Tits-review/centralizer.py). The 1755 conjugates and the 7020 return comparisons there prove the parity assertion for the whole group. Orders $3,5,13,12$ exclude the odd-core alternative on the derived group before assuming simplicity. Parrott applied a second time identifies the indexed table itself. The bound $(10240^2)!$ at this full centralizer permits the arithmetic transfer. The unexpanded fixed proof is the finite-disjunction argument at that bound. The smaller computation in Appendix A concerns the amalgams only.

## 5. Two vertices of index three

Here are direct deductions on the retained domain. They remove the model-specific vertex and fusion computations in E/S1422Inputs 49–80. Use the [finite coset calculation](../T20.md#L247), the [orientation exclusions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/F112RGold.lean#L305-L322) and the shape data in R/F112RGold 247–300. Put $P=O_2(H)$, $K=O_2(L)$. We have $H/P=L/K=S_3$ up to isomorphism, $V=\langle z,v\rangle\le P$, $K=C_T(V)$, $L$ induces the full linear group on $V$, $H\le C=C_G(z)$ and $M$ is the unique maximal local containing $L$. A nontrivial two-group in the edge cannot be normal in both vertices. If $C=H$ then $M=L$ by E/S1422Recog 87–97, since $H\cap M=T$ and $C_M(V)\le H$.

**Edge of order 32.** The given $K$ is $C_4^2$. Its involutions with the identity form $V$. An element $t\in T-K$ acts by a nontrivial involution on $V$, hence also on $K/2K$ by the doubling isomorphism. For a vector moved there take a lift $x$. Then $x,x^t$ form a basis and are interchanged by $t$ since $t^2\in K$. In particular the elementary rank of $T$ is at most two. Indeed any elementary group outside $K$ has intersection with $K$ in the fixed line in $V$. This contradicts the retained rank bound. For the wreath identification, $t^2$ is diagonal and multiplying $t$ by a power of $x$ cancels it. Thus the unitary implication in the table is vacuous on this domain. The wider conclusion of R/U33Main need not be invoked here.

**A useful centralizer comparison.** Let $Q=O_2(C)$, so $Z\le Q\le P$. Suppose $U\le Q$ is $C$-invariant, $U\simeq Q_8*Q_8$, $[Q:U]\le2$, and some elementary eight $D\le U$ containing $V$ is normalized by $L$. Then $N_G(D)\le M$. Odd-order elements of $N_C(D)$ preserve the flag $Z<V<D$ and act trivially on it, hence on $D$. Commutation pairs $D/Z$ perfectly with $U/D$, so they act trivially on $U/D$ and also on $Q/U$. Characteristic two gives $N_C(D)=T$. The eights in $U$ number at most six. Each contains $Z=Z(U)$ and is the graph modulo $Z$ of an isomorphism of the two quaternion quotient planes, since all nonzero axis vectors lift to elements of order four. Hence $3[C:H]=[C:T]\le6$, so $C=H$ by odd index. This is the comparison of [Vertex](../T19/Vertex.md#L28-L32).

### 5.1. Edge of order 64

Here $P$ is extraspecial of order 32. In the special-group case this follows from B/F1Lemma10 112–118 since the center has order two. We have $P'=Z$ and therefore $Q=P$ by the kernel argument of §4.3. Write $R=P\cap K=C_P(v)$. This has order 16 and $R'=Z$ by the nondegenerate alternating form on $P/Z$. Its three $L$-conjugates $R_i$ have distinct commutator lines, the three lines of $V$. There are exactly three since $T$ normalizes $R$. All are maximal in $K$ and contain $V$. The three binary characters of $K$ with these kernels are dependent. Otherwise an element of $P-K$ would interchange the other two characters on $R$, where they are distinct, although conjugation by it acts trivially modulo $Z$. Thus they have the same pairwise intersection $D$ of order eight.

Take $a\in D-V$. Its square belongs to all three commutator lines and is trivial. Hence $D$ is elementary, so the quadratic form of squares on $P/Z$ is plus. Equivalently $P=Q_8*Q_8$, since in a hyperbolic four-space the six nonsingular vectors form two orthogonal anisotropic planes. For example in the matrix model with quadratic form determinant, the six invertible matrices split into the two cosets of the order-three subgroup, each completed by zero. The comparison above gives $C=H$.

The quotient $K/V$ is elementary. Indeed it is generated by $aV$ and two lifts from distinct $R_i/D$ whose product belongs to the third $R_i$, and all these squares and commutators belong to $V$. The action of $L/K$ on it has fixed line $D/V$ and natural quotient permuting the three lines. Use the moving complement for the normal three-group. Commuting with $a$ identifies that complement with $V$, since each $R_i'$ is the corresponding line. Choose its lifts $b,c$ with $[a,b]=z$, $[a,c]=v$. Then $R=\langle V,a,b\rangle$. The commutator of $b,c$ is fixed by $L$ since it comes from the exterior square of that complement, so $[b,c]=1$. The square map there is equivariant and linear, giving $b^2=z^\epsilon,\ c^2=v^\epsilon$ for $\epsilon=0$ or $1$.

In $P/Z$ use basis $v,b,a,t$ with $t$ from $P-K$. Multiplication by $a,b$ adjusts $t$ to commute with $b,a$ and multiplication by $v$ adjusts its square to one. The paired coordinates are $v,t$ and $b,a$. Conjugation by $c$ fixes $v,b$ and takes $a$ to $a+v$ and $t$ to $t+b+\epsilon v$. Indeed $t$ induces the transposition fixing $z$ on $V$, so $[t,c]V=bV$ by the moving complement, and preservation of squares determines the last coefficient. The $H/P$-action on $P/Z$ is faithful. An odd element acting trivially there would centralize $P$, and every nontrivial normal subgroup of $S_3$ contains a three-element.

If $\epsilon=0$, identify $v,b,a,t$ with the four matrix units in row order. The transposition is left multiplication by a shear. The isometries permute the two rulings of the singular grid, with the subgroup preserving each the two independent linear groups. Indeed singular vectors are the nine pairs of nonzero column and row vectors, and a singular line of the grid holds one entry fixed. A three-element preserves the rulings and is inverted by the shear, so acts by left multiplication alone. Then $D/Z=\langle v,a\rangle$ is $H$-invariant, contradicting faithfulness of the amalgam.

For $\epsilon=1$ the fixed plane of $c$ has just one nonzero singular vector $v$. Its two nonsingular vectors belong to different anisotropic planes, so $c$ preserves each plane and induces a reflection on each. A three-element preserves both planes. If it rotates both, a Sylow three in $H$ fixes only $Z$ in $P$, and the quaternion preimages are normal in $H$. Together with $z^L\ni v$, these are precisely the [Mathieu hypotheses](../T19/Models.md#L20-L24).

To see why rotation of just one plane fails, let $P_0/Z$ consist of that plane and the fixed axis of $c$ on the second. Then $P_0$ is $H$-normal. Every noncentral involution of $P_0$ is $H$-conjugate to $v$ by rotation on the first coordinate and conjugacy of the two lifts by $P$. The index-two group $T_0=P_0\langle c\rangle$ has no involutions outside $P_0$. Indeed $c^2=v$ and the displacement of $c$ on $P_0/Z$ lies in the first plane, whereas $v$ has two nonzero coordinates.

Choose an involution $x\in P-P_0$ by taking the sum of nonzero vectors on both planes with second coordinate off the fixed axis. If $x^g=z$, put $B=C_P(x)$. Then $(B^g)'=\langle z^g\rangle$ lies in $P$ since $B^g$ is a two-group in $H$. We cannot have $z^g=z$, and $B^g\le P$ would force precisely that equality. A transposition induced by $B^g$ fixes $z^g Z$ since $z$ is central in $B$. Every such transposition fixes only the indicated axis on the second plane, so $z^g\in P_0$. Follow $g$ by a member of $H$ taking $z^g$ to $v$, and then by a member of $L$ interchanging $v,z$. The composite fixes $z$ and takes $x$ to $v$, contrary to $H$-invariance of $P_0$. Thus $x$ cannot fuse into $T_0$, and transfer to $T/T_0$ contradicts simplicity.

For the separate exclusion labelled $G_2(2)$ the model vertex lies in $\operatorname{Aut}(\mathrm{PSU}_3(3))$ by E/S1421F112 57–58 and B/F1Amalgam 240–245. Its edge contains a Sylow subgroup of that automorphism group and is itself a two-group. The inner subgroup has Sylow order 32 and contains an element of order eight. Indeed in dimensions three, two, one the numbers of unit vectors over $\mathbf F_9$ are $252,24,4$ by counting the norm fibers of sizes $1,4,4$. Orthonormal basis counting and the determinant give special order $252\cdot24\cdot4/4=6048$. Its center is trivial by the diagonal torus and a cyclic permutation of the basis. In hyperbolic coordinates an element of order eight is $\operatorname{diag}(\alpha,\alpha^{-3},\alpha^2)$ for a generator $\alpha$ of the multiplicative group. Consequently the intersection of the model edge with the inner group has order 32 and differs from the image of $P$, which has exponent four. Intersecting that image with the inner group therefore gives a normal index-two subgroup of $P$ invariant under $H$. This is impossible in the remaining case of rotation on both planes. This distinction uses the marked pair, independently of any computed table of order 64.

### 5.2. Edge of order 128

Use only the epimorphism of E/S1421F112 33–35. It gives $U\trianglelefteq H$ of type $Q_8*Q_8$, $H/U\simeq S_3\times C_2$, $[P:U]=2$ and $Z(P)=Z$. In particular $C_P(U)=Z$, since a larger centralizer would generate $P$ with $U$ and be central. An action on $U$ trivial on $U/Z$ is inner, by the nondegenerate commutator pairing. Thus $P/U$ acts faithfully on $W=U/Z$. An odd element centralizing $U$ would centralize $P$ by the index two. It follows that $H/U$ acts faithfully on $W$. Also $V\le U$, since $[V,U]\le Z$.

Let $R=U\cap K=C_U(v)$ of order 16. As before $R'=Z$, and $R$ has three $L$-translates with distinct commutator lines. As $U$ acts nontrivially on $V$, $K/R\simeq T/U$. In the two quaternion planes of $W$ the element of order three in the action of $H/U$ rotates both or just one.

If it rotates just one, the Sylow four acts by the two independent reflections. Indeed the central involution of $H/U$ must reflect the second plane, and a transposition must reflect the first. The line $vZ$ is the sum of their two fixed axes. The action on $R/V$ is nontrivial, with fixed line the image of either axis. To see this take the perpendicular of $vZ$ modulo $vZ$. A vector with both coordinates off the axes is taken by the first reflection to its sum with the first axis. This fixed line has square $z$. Hence $R/V$ and a different translate meet trivially, since both are normal in $K/V$ and the latter has squares in another line of $V$. They would then be commuting direct factors of the group of order 16, contrary to the nontrivial action.

Thus the element of order three rotates both. The central involution of $H/U$ swaps the planes, since a centralizing element preserving them lies in $C_3\times C_3$. Identify the planes by that swap. Choose a transposition preserving the planes, which reflects them simultaneously. Write $i,j,k$ for the quaternion units on each plane, with $i$ on the fixed axis. The involution $v$ can be chosen as $(i,i)$ in the central product. Choose lifts $b,c$ of the swap and simultaneous reflection inducing exactly the swap and the automorphism interchanging $j,k$ and inverting $i$ on each factor, respectively. This is possible by the inner-kernel observation. Both lifts centralize $v$, so belong to $K$. Their squares and commutator lie in $Z$ and may be written as $z^\eta,z^\mu,z^\lambda$.

Put $a=(j,j)$ and $u=(i,1)$. Modulo $V$ the four elements $a,u,b,c$ give a basis of $K/V$, since $R/V$ has basis $a,u$ and each commutator lies in $V$. Write $A,D,B,F$ for the four binary coefficients. Squaring the corresponding product gives, in coordinates $z,v$,
\[
 \big(D+\eta B+\mu F+AD+DF+DB+\lambda BF,\quad AF+DB\big).
\]
For example $[u,b]=zv$ and $[a,c]=v$. The three nonzero values must occur equally often by the action of $L$. Here is the full calculation, with labels $A+2D+4B+8F$ for the inputs. In the last column each triple lists the nonzero vectors on a plane of zeros.

| $\eta+2\mu+4\lambda$ | Counts for $0,z,v,zv$ | Planes when the counts allow |
| --- | --- | --- |
| 0 | $9,1,3,3$ | |
| 1, 2, 3 | $5,5,3,3$ | |
| 4 | $7,3,3,3$ | $1,4,5$ |
| 5 | $7,3,3,3$ | $3,12,15$ |
| 6 | $7,3,3,3$ | $1,4,5$ and $3,12,15$ |
| 7 | $3,7,3,3$ | |

For the three surviving rows the nonzero zero-sets are respectively $\{1,3,4,5,8,10\}$, $\{1,3,8,10,12,15\}$ and $\{1,3,4,5,12,15\}$ by substituting the four values of $(A,D)$ for each $(B,F)$. This also checks the plane column by sums.

Write $D_b=\langle V,a\rangle$. It is $Z_2(P)$ since the swap fixes precisely the diagonal in $W$. In rows 4 and 6 the inverse image of the plane $1,4,5$ is $C_P(D_b)$, normal in $H$. It is therefore $T$-invariant and, being one of at most two planes, preserved by the three-elements of $L$. This contradicts faithfulness.

In row 5 every element of $P-U$ has order greater than two. Indeed $(r,s)b$ squares to $(rs,sr)z$. For this to be one both entries would be central and then equal, so their pair would represent one, an impossibility. We have $D_b\le Q$ by the kernel argument of §4.3. Either $U\le Q$ or $Q\cap U=D_b$ by irreducibility of $U/D_b$ under the three-element. In the latter case $|Q|\le16$ and $D_b$ is characteristic in $Q$ as the set of elements squaring to one. The kernel in $C$ on $D_b/Z$ contains $Q$ and has no nonidentity odd element by the series $Z,D_b,Q$. This would give $|C|\le16\cdot6<|H|$. Hence $U\le Q$ and $U$ is characteristic in $Q$, generated by its involutions.

The unique singular plane lifts to $J=\langle V,au,bc\rangle$. The three remaining nonzero singular vectors $1,8,10$ span a three-space whose intersection with this plane is the line $3$. Thus $D=\langle V,au\rangle$ is $L$-invariant and the centralizer comparison gives $C=H$ and $M=L$. Conjugation by $(j,1)$ on $K/V$ fixes $a,u$ and adds them respectively to $b,c$. An elementary subgroup outside $K$ meets $K$ in a group projecting to a singular subspace of $\langle aV,uV\rangle$ of dimension at most one, and meets $V$ in at most $Z$. Its order is at most eight. Hence $J$ is the unique elementary subgroup of order sixteen in $T$ and equals $J(T)$.

Now $T_0=U\langle c\rangle$ has index two in $T$ and $T_0\cap K$ is the preimage of the invariant three-space above. Every involution of $T_0$ fuses into $J\cap T_0$. In $U$ the diagonal simultaneous $S_3$ has two orbits of noncentral singular vectors, according as the coordinates are equal or different, represented by $v,au$. Inner conjugation interchanges the two lifts. In $Uc$, an involution $(r,s)c$ requires both $r\alpha(r)$ and $s\alpha(s)$ central for the indicated reflection $\alpha$, forcing $r,s\in\{\pm1,\pm i\}$. Thus these involutions belong to $K$ and project to $8,10$. The three-element of $L$ permutes $1,8,10$ transitively, since fixing $1$ would make $D_b$ normal in both vertices. So they fuse into $aV\subset U$.

Since $L\le N_G(J)\le M=L$, no element of $J-T_0$ fuses into $J\cap T_0$ under this normalizer. Fusion within $J$ is controlled by its normalizer. Indeed for $j,j^g\in J$, choose one Sylow subgroup of $C_G(j^g)$ through $J$, and one through $J^g$. After aligning them both groups are elementary of order sixteen in one two-group and must coincide by uniqueness in every Sylow subgroup of $G$. Hence any member of $J-T_0$ violates transfer to $T/T_0$. This proves the last exclusion using only the stated local shapes and the retained uniqueness over $L$.

## 6. The remaining identifications

**Mathieu.** In §5.1 the marked normal quaternion group is normal in the whole centralizer. The argument goes through [R/M12AscFinal 46–84](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/M12AscFinal.lean#L46-L84) and [R/M12AscMain 14–44](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/M12AscMain.lean#L14-L44). The Klein-core argument gives orders $12,60$, the order formula gives $12096,95040$, and the exclusion of the former precedes the use of $27\mid |G|$ in constructing the order-720 subgroup. The sharp degree-ten action, its quaternion two-point stabilizer and the additional involutions are simultaneous marks on that subgroup. The resulting degree-twelve action gives the native table. This uses the ordinary proofs linked by those two arguments, including the proof of the exercise through the Klein-core calculation. No additional appeal to an exercise as an external theorem is necessary.

Here is a direct final comparison for that sharp action, avoiding a separate numerical pinning of its point stabilizer. Label three points $0,1,2$ and their pointwise stabilizer $B$. It acts sharply doubly transitively on the remaining nine points with point stabilizer $Q_8$ by the mark in R/M12AscPin 245–255. The eight derangements on these nine points are exactly the nonidentity elements of a Sylow three-group. Indeed the nine point stabilizers account for $9\cdot7$ nonidentity elements, and every nonidentity element of a three-group is fixed-point-free. Hence this Sylow group is normal and regular, and elementary since the point stabilizer is transitive on its nonidentity elements. Label its translations by $(x,y)\in\mathbf F_3^2$, the corresponding points by $3+x+3y$. In suitable coordinates the quaternion group has generators
\[
 i=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 j=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
\]
Indeed the central involution acts as $-1$. Use a vector and its $i$-image as basis. The four matrices anticommuting with $i$ and squaring to $-1$ have rows $(a,b),(b,-a)$ for $a,b=\pm1$ and belong to this quaternion group. There are just six matrices squaring to $-1$ by the six possible images of the first basis vector off its line. Thus this quaternion subgroup is normal in $\mathrm{GL}_2(3)$.

The set stabilizer of the three points acts faithfully on the nine, normalizing the translations. It is the full affine group by its order $432$. Its quotient by $B$ acts on $0,1,2$ as the permutation of $\langle i\rangle,\langle j\rangle,\langle ij\rangle$ after ordering the three labels. The shear and diagonal reflection below induce a three-cycle and transposition on those axes, and all automorphisms of $S_3$ are inner. With hexadecimal digits in image order starting at point zero, the translation by $(1,0)$ and the matrices $\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right),i,\operatorname{diag}(-1,1)$ thus give the four permutations
~~~text
012453786ab9   120345786b9a   01236958b47a   0213546879ba
~~~
Take as fifth permutation the unique element interchanging $2,3$ and fixing $0,1,4$. Its square is trivial by sharpness. It normalizes the quaternion pointwise stabilizer of $0,1,2,3$, regular on the other eight. Identifying point 4 with the identity gives an automorphism of the quaternion group on those eight. This automorphism is odd, since $G$ is simple and the full permutation is even. It therefore interchanges two axes, taking the fixed axis generator to its negative. On the interchanged axes choose the common sign of the interchange. These are the six possibilities.

Number the five permutations $0,\ldots,4$ and multiply in written order on columns. The second column gives a nonidentity word fixing five points in every excluded case. The last column permits a direct check by substitution.

~~~text
fifth          word   value
0132459876ba    34    0231549786ab
0132459ab678   0224   014235768a9b
01324576ab89     -
013245b9a786   0224   0142358769ba
0132458b6a97   143    13205467a98b
013245ab9867   0224   014235687ba9
~~~

In the surviving case the words $4320124$ and $20143014$ give respectively $317085624a9b$ and $6231905b487a$. These are the [two native generators](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/NativeSporadic.lean#L33-L35) conjugated by the permutation $01234ab65789$, with the latter on the left. Thus the sharp group contains a conjugate of the native group. Both have order $95040$ by sharpness and [the position-one comparison](../T29.md#L46-L56), proving equality. Only the displayed small products are required for this extra comparison.

**The four-element-field centralizer.** The quotient $S_5$ case has order $3840$ and is separate from the $A_5$ case of order $1920$ [treated here](../T19/Vertex.md#L34). In the latter case $Q_8*D_8$ is extraspecial of order 32, with the common center the subgroup of the marked involution. Count classes in the whole group.

The following argument excludes the $3840$ case directly, replacing the automorphism-table computation in E/S1421QA17AutData 36–98. We need only $C=C_G(z)$ of characteristic two with $P=O_2(C)\simeq Q_8*D_8$ and $C/P=S_5$, $V$ the marked four, and the full action of $M$ on $V$. We have $Z(P)=Z=\langle z\rangle$. The action of $C/P$ on $P/Z$ is faithful, since the kernel on $P/Z$ lies in $P$ by the odd-order displacement argument. As $[V,P]\le Z$ this also puts $V$ inside $P$.

Take the five singular vectors in $P/Z$. With quaternion units $i,j,k$ and two generating reflections $A,B$ of $D_8$ they are represented by $A,B,iAB,jAB,kAB$. Their lifts $x_1,\ldots,x_5$ are involutions, each pair having commutator $z$. Any four are independent modulo $Z$ by their commutator matrix, and we can arrange their ordered product to be one by changing a sign. Thus $C/P$ acts on the five vectors as all permutations. Label them so that $T/P$ is generated by $(12),(34),(13)(24)$ and $V=\langle z,v\rangle$ with $v=x_5=x_1x_2x_3x_4$. Indeed the vector of $V/Z$ is fixed by $T$.

Above each permutation $\sigma$ choose a lift acting by $x_i\mapsto z^{\operatorname{par}(\sigma)}x_{\sigma i}$. This is possible because the product relation requires that the sum of sign changes equal the parity, and inner automorphisms of $P$ realize precisely the even sign changes by nondegeneracy. Such lifts form a subgroup mapping onto $S_5$ with central kernel $Z$. Thus each transposition lift squares to the same $z^\epsilon$, and each double transposition lift to the same $z^\lambda$.

The three nonidentity elements of $V$ have equal numbers of square roots in $K=C_T(V)$. Indeed $K$ is Sylow in $C_M(V)$, so $N_M(K)$ realizes the whole action on $V$. Write members of $T$ as a monomial in the first four $x_i$, in increasing order, times a chosen lift and a central sign. Membership in $K$ means that the size of the subset used has the parity of the permutation. Only a permutation squaring to one can give a square in $V$.

* Above the identity the six pairs of letters and both signs give twelve roots of $z$.
* For either of the two transpositions an odd subset giving a central square must be invariant and has one fixed letter with or without the exchanged pair. The monomial times the lift squares to $z^{1+\epsilon}$ in each case, since a reversal of the exchanged pair contributes one extra sign. This gives sixteen further roots of $z$ if $\epsilon=0$. The subset difference with its translate cannot be the full four-set.
* For each of the three double transpositions the four invariant subsets are unions of exchanged pairs. For such a subset the sign of the monomial square cancels the reorderings of these pairs, giving $z^\lambda$. This contributes twenty-four further roots of $z$ if $\lambda=1$. The four subsets choosing one letter from each pair have difference with their translates the full four-set and give roots of $v$ or $zv$. Counting signs and all three permutations gives twenty-four such roots, split equally since $T$ interchanges $v,zv$.

Consequently $\epsilon=1$ and $\lambda=0$. Choose lifts $p,s$ for $(12),(13)(24)$ and put $q=p^s$. Then $p^2=q^2=z,\ s^2=1$ and $p,q$ commute since $(pq)^2=1$.

Take $j=vp$, $w=vq$. They are commuting involutions. The first centralizes $x_3,x_4$ and interchanges $x_1,x_2$, so $C_P(j)=\langle x_3,x_4\rangle$ of order eight. Indeed the fixed monomials can involve neither or both of the first pair modulo $Z$, and using both reverses their order. The second interchanges $x_3,x_4$, giving $\langle x_3,w\rangle$ dihedral of order sixteen since $(x_3w)^2=x_3x_4$ has order four. Hence
\[
           B=C_T(j)=\langle x_3,w\rangle\times\langle j\rangle
\]
has order 32 and is Sylow in $C_C(j)$, as the centralizer of the transposition in $S_5$ has two-part four. The only nonidentity involutory square in $B$ is $z$. Thus $N_G(B)\le C$, and normalizer growth in a larger two-group in $C_G(j)$ is impossible. So $B$ is Sylow in $C_G(j)$.

Let $T_0$ be the even preimage in $T$. Its involutions in $P$ are all fused to $z$ via the five singular vectors and $V$. The remaining ones project to double transpositions. By conjugating in $C$ assume this image is $(12)(34)$. They then have the form $x p q$ with $xZ$ fixed by $(12)(34)$. On the four coordinate vectors the fixed space equals the image of the displacement, so conjugating by $P$ leaves $pq$ or $zpq$. Both centralize $\langle z,v,p,q,s\rangle$ of order 32. This group has exponent four since modulo the central elementary group $\langle z,pq\rangle$ it is elementary. It cannot embed in $B$, which contains elements of order eight. Therefore $j$ has no conjugate in $T_0$, and transfer contradicts simplicity. The embedding of the larger marked vertex in $\operatorname{Aut}(J_2)$ imposes no additional condition needed by this proof.

For one class use the published uniqueness assertion in M. Aschbacher, [*The existence of $J_3$ and its embeddings in $E_6$*](https://www.math.uni-bielefeld.de/~baumeist/sommerschule/fulltextasch.pdf#page=1), Geometriae Dedicata **35** (1990), 143–154, first paragraph after the abstract on p. 143. I inspected the journal text. The assertion used is at most one isomorphism type with one involution class and a centralizer having a normal extraspecial group of order 32 with quotient $A_5$. No correction to that assertion was located. The target has those properties by [the presentation proof](../../../HighRank/transfer/JankoThree.md) and [the additional class test](../../Generation/J3.md#L13-L35). The [replay](../../Generation/oneclass.py) checks that all 35 involutions of the Sylow subgroup of order 128 belong to the indicated orbit, with equality decided by the faithful ordered-pair test. See [the output](../../Generation/oneclass.txt). This use avoids a stronger hypothesis in an earlier characterization. Existence in an exceptional ambient group plays no role.

For two classes use [the closure argument](Confinement.md#L31-L37) and the following direct verification of its marked presentation comparison. In [LinePres 40–53](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Timmesfeld/Moufang/LinePres.lean#L40-L53) take $d,c,x_0,\ldots,x_4$ in order with the product of the five $x_i$ equal to one. The subgroup on the first four letters is a quotient of the corresponding four-letter presentation without a final product relation. Appendix B verifies an upper bound of 1080 for the latter and an upper bound of 560 for the subgroup index in the former.

In detail, use the packed edge blocks only as suggestions. For a block of 2048 entries each entry has width $2b+4$, with source in the low $b$ bits, twice the letter in the next four and target in the remaining $b$. Take $(N,b)=(1080,11),(560,10)$. Define the representatives along the first $N-1$ edges, whose child at step $j$ is $j+1$ with already defined parent. The base is the identity in the first check and the subgroup as a right coset in the second. These edges and their inverses are true by construction since the letters are involutions. The four subgroup loops are also true. For a relator with just one uncertified occurrence, the known prefix and the reversed known suffix prove that occurrence if the proposed transition closes the path. Thus no unproved equality enters the derivation. Repeating until all edges are known proves closure under multiplication by every letter, even if two representatives coincide. Only one scan after initialization was needed in each case.

The seven matrices satisfy all 34 relators, and the words in both directions identify their generated group with the two native matrices. Its order $604800$ and simplicity follow from [the exact presentation at position 6](../../T29/Catalogue.md#L29), [the order and simplicity calculation](../../T29/SimpleSmall.md), [the recorded output](../../T29/results.txt#L196) and [the native comparison at the same position](../T29.md#L46-L60), [output](../T29/results.txt#L7). This supplies the lower bound independently of the seven-letter presentation. Since $1080\cdot560=604800$, the seven-letter map is the required **marked** isomorphism.

As in [the fixed-presentation rule](../../../HighRank/transfer/Fixed.md), keep representatives and their signed transition derivations for this particular presentation. Representatives of length at most $604799$ suffice. Transition derivations exist by equality in the presentation and can be obtained by enumerating finite derivations to first success at these fixed endpoints. They have not been expanded here. In the input table use the seven elements of [R/J2RecGlobal 106–121](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Recognition/J2RecGlobal.lean#L106-L121). Evaluation gives a surjection to their closure. Since $dc\ne1$, simplicity gives an isomorphism. Thus the two nontrivial commuting-with-$d$ words of orders three and five, and the five prescribed conjugators in R/J2RecWords 12–38, are available **before** equality of the closure with $G$. Only after the argument of lines 184–236 can one invert this map on the whole input. This is the distinction needed by the two applications of the endgame.

### 6.1. Triality on the retained domain

The mark is $C_G(z)\le M_1$ with the two extra conditions on $z$ in the residual of $M_1$, as in [M4](../T19/Models.md#L30-L36). The alternatives in [V/GoldschmidtF431D4FinalTop 16–41](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Vol2/GoldschmidtF431D4FinalTop.lean#L16-L41) use local fusion and an identification of the small completion. There are numerical checks underneath both, including [the point action at 62–81](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/Vol2/GoldschmidtF431D4F48D4.lean#L62-L81). Here is a direct replacement. It uses $\mathcal T(G)$ even on the centralizer of a noncentral involution, as allowed by [the specialization in §25](../../Papers/transfer.tex#L9058-L9067).

**Model.** Use the triality table $D_0$ at $q=2$ of [RankTwo §§1–5](../../../B6/RankTwo.md#L7-L120), including its checked root identities and factored Bruhat cells. Denote the six root groups by $A,B,C,D,E,L$, the short and long simple reflections by $s,r$ respectively. For singleton parameters other than zero use the letter also for the element. Write $z=L$, $t=D(1)$ and
\[
 U=ABCDEL,\qquad P=BCDEL,\qquad Q=ACDEL,\qquad V=EL .
\]
Write $\mathcal B=U{:}7$, $H=\langle\mathcal B,s\rangle$, $N=\langle\mathcal B,r\rangle$. Then
\[
 H=P{:}J,\quad J=\langle A,s\rangle=\mathrm{SL}_2(8),\qquad
 N=Q{:}(\mathrm{SL}_2(2)\times 7).
\]
These are the rank-one matrix subgroups at the two simple roots, with the extra torus of order seven acting trivially on the long simple group. The root products give normality of the respective radicals and the two cells in each case give the indicated orders. The involution centralizer $C_{D_0}(z)$ is $H$, since the stabilizer of the highest root in the dihedral group is $\langle s\rangle$ and $\mathcal B$ centralizes $z$. Similarly $N=N_{D_0}(V)$ since $r$ interchanges $E,L$ and the Weyl stabilizer of these two roots is $\langle r\rangle$. These are exactly the two maximal locals over $\mathcal B=N_{D_0}(U)$. Indeed a subgroup over $\mathcal B$ containing $w$ contains every simple reflection in a reduced word for $w$. Multiplying $\mathcal B w\mathcal B$ by its inverse supplies the negative simple root at its initial descent by conjugating the corresponding positive root, and one then removes this reflection. This proves the assertion by the cell decomposition.

The points are the conjugates of $z$ and the lines the conjugates of $V$, incident by containment. The group $N$ permutes the three nonzero elements of $V$ as $S_3$ and the flags have stabilizer $\mathcal B$. At the base point the nine lines are permuted by $J$ in its projective action, since $H\cap N=\mathcal B$. The coset graph has girth twelve and diameter six. Indeed a nonreturning sequence of successive flag changes alternates the two simple reflections. Up to six changes the double coset of the endpoint is their reduced product by Bruhat multiplication. The two words of length six meeting in the longest element give a twelve-cycle, and a shorter cycle would give two distinct alternating words of equal length below six for the same element. Every two flags are joined by at most six changes, and from a prescribed vertex a first or last change can be absorbed when choosing its incident flag. Equivalently the double cosets of the vertex stabilizers have shortest words of length at most five, giving distance at most six. From a point the successive nonzero point distances $2,4,6$ have sizes $18,288,512$, by the indices $9,3$ and
\[
 |D_0|=|\mathcal B|(1+8+2+2\cdot16+16\cdot10+2\cdot16^2+
                       16^2\cdot10+16^3)=211341312,\qquad [D_0:H]=819 .
\]
For each initial vertex all nonreturning paths of any fixed length $1\le k\le6$ are equivalent under its stabilizer. With the first edge fixed, $\mathcal B$ has as many possible last edges in the corresponding standard orbit as there are such paths. The index of $\mathcal B\cap w\mathcal B w^{-1}$ for the $k-1$ changes is exactly the product of the successive numbers $2$ or $8$ of choices by the factored cells.

**The radical and the automorphisms.** The commutators $[B,E]$ and $[C,D]$ give $P$ extraspecial of order $512$ with centre $\langle z\rangle$. The two other points on a line through $z$ coincide modulo $z$, giving a vector $x_i\in P/\langle z\rangle$ for each of the nine lines. Distinct $x_i,x_j$ pair to one by $[B,E]=z$ and double transitivity of $J$. The resulting Gram matrix has rank eight. Thus these vectors have the single relation $\sum x_i=0$ and give the binary permutation module modulo constants. Take $x_\infty$ represented by $E$ and $x_0$ by $B$. A subset of at most four labels represents a unique vector. Its quadratic value is the parity of the number of pairs in it. Nonzero singular vectors therefore correspond to singletons or four-subsets. The four-subsets form one orbit, since the six transforms of the cross ratio are distinct on $\mathbf F_8-\mathbf F_2$ (no root of $X^2+X+1$), and $J$ is sharply triply transitive. The two lifts of each vector are conjugate under $P$. The element $t$ belongs to the four-subset orbit. A singleton other than $x_\infty$ is represented by an $A$-conjugate of $B$, which has nonzero $B$ coordinate. The action of $A$ on the eight finite labels is regular, so the only nonzero $A$-fixed vector is $x_\infty$.

For use with the possible extension, $C_{D_0}(U)=\langle z\rangle$ by the normalizer and the root identities. Also $C_{D_0}(Q)=V$. Indeed $Z(Q)=V$ by the pairings with $D,A,C$, so the centralizer is in $N$ and fixes $V$ pointwise. Its image in the factor $\mathrm{SL}_2(2)$ is trivial and no nontrivial torus member can centralize $Q$ modulo its derived group, by the action on $A$. Any automorphism of $D_0$ can first be made to fix $z$ by Sylow conjugacy and $Z(U)=\langle z\rangle$. It preserves $H,P$ and the nine vectors. To see the latter intrinsically, the only conjugates of $z$ in $P$ besides $z$ are its point neighbors. Representatives at distances four and six are $B$ reflected by $r$, and $L$ taken to the negative highest root, respectively, both outside $P$ by the cells. Here and below the representatives at distances two and four are obtained with $r,rsr$. On the nine vectors the automorphism normalizes $J$. After fixing $\infty,0,1$ it preserves translations and scalings of the affine line, hence acts by a field automorphism. The three field actions are realized by squaring the root parameters and its powers. After these adjustments the restriction to $P$ acts trivially modulo $z$, so is inner by the nonsingular pairing. Adjust to fix $P$ pointwise. Then $H$ is fixed pointwise since $C_H(P)=\langle z\rangle$ and $H$ is perfect. For perfection, $J$ is perfect by the rank-one elementary matrices and $[P,J]$ projects onto the full module by the differences of the nine vectors, with $P'$ already in $H'$. Since $r$ normalizes $Q\le H$, its image differs from $r$ by an element of $V$ fixed by $r$, either $1$ or $Ez$. The latter adjustment is conjugation by $z$. This gives precisely the inner and degree-three choices for the group $Y$ between $D_0$ and $\operatorname{Aut}(D_0)$, with vertices $H_*,N_*$ obtained from $H,N$ by adjoining the same field group when present. The field choices are distinct modulo inners because no nonidentity field map fixing the three labels is projective. The central involution mark forces the first vertex to be $H_*$ and the marked involution to be $z$. Indeed the odd-index residual contains all two-elements, the involution is inner, and centralizing $U$ forces $z$. The involution $r$ in $N$ moves $z$.

**Fusion and centralizers.** Identify the two vertices of the input with $H_*,N_*$ by the marked amalgam. Hence $C_G(z)=H_*$ and $U$ is Sylow in $G$ since its normalizer centralizes $z$. There are only two possible classes of involutions, represented by $z,t$. Inside $P$ this follows from the singular vectors and $r$. Outside $P$ in $U$, the image in $J$ can be taken to $A(1)$, say $a$. The involution $pa$ requires $p$ modulo $z$ fixed by $a$. The fixed and moving subspaces agree by the four transpositions on the basis of eight finite labels. Conjugation by $P$ thus reduces to $a,za$. Conjugating first by $r$ and then by $s$ takes these to $t,Bt$. The latter has four-subset type since a conjugate of $B$ by a nonidentity member of $A$ has a nonzero $C$ coordinate. All these fusions are in the vertices.

For nonfusion, suppose $t$ conjugate to $z$ and let $P_t$ be the corresponding conjugate of $P$, normal in $C_G(t)$. Then $z\in P_t$ since two elements of $C_P(t)$ have commutator $z$ by the pairing, and a Sylow subgroup of $C_G(t)$ is abelian modulo $P_t$. Put $R=C_{P_t}(z)$. It has order $256$, while $P\cap P_t$ is elementary abelian of order at most $32$ since all squares and commutators lie in both disjoint central lines. Thus $RP$ in $C_G(z)$ has order at least $4096$ and is Sylow. It fixes the vector of $t$ in $P/\langle z\rangle$, impossible since the fixed vector of any Sylow has singleton type.

In $Y$ associate to every point $u$ the corresponding conjugate $P_u$ of $P$. The points with $t\in P_u$ are exactly $V^\#$. To see this, $P\cap P_u$ at distance four is a conjugate under $H$ of $E$ and at distance six is trivial. This follows by applying $rsr$ and the longest element to the five roots of $P$ and taking the common roots by the factored cells. At $u=E$ the common product is $DEL$, by $r$. The answer for $Ez$ is the same by conjugation by $B$. These two neighbors therefore account for fourteen four-subset vectors, the two choices modulo $z$ for each nonzero $D$ parameter. The nine lines account for $9\cdot14=126$ incidences with the $126$ four-subsets. Transitivity gives each exactly once. Consequently
\[
 C_Y(t)=C_{N_*}(t)=X,\qquad V\triangleleft X,\qquad X\text{ transitive on }V^\#
\]
since $B,r$ centralize $t$. This computation also yields $C_{H_*}(t)\le X$ in the input.

To transfer it, let $g\in K=C_G(t)$ take $z$ to $u\in X$. By nonfusion and the vertex fusions this $u$ is a model point. Within $N_*$ take $u,t$ simultaneously into $U$, and then carry $u$ to $z$ in the model. This latter transport can be made in the vertices with the pair always in $U$ at the intermediate steps. Indeed factor a transporter as two Borel factors around a reduced Weyl word, allowing a field factor at the ends. A positive product remaining positive after the word involves only the roots remaining positive by the factored cells. Each such root stays positive at every intermediate step since the inversion sets for successive steps of a reduced word increase. Hence the same transports hold in $G$. The final image of $t$ lies in $P$ because the composite with $g$ fixes $z$ and $P\triangleleft H_*$. In the model this says $t\in P_u$. Thus $u\in V^\#$, so $g\in X$ by transitivity and $C_{H_*}(t)\le X$.

It follows that $z$ fixes just the base coset on $K/X$. The index is odd, so $O_2(K)\le X$. If $K>X$, the kernel of this action meets $V$ trivially by transitivity on $V^\#$, and therefore $[O_2(K),V]=1$ since both groups are normal in $X$. But $K=N_G(\langle t\rangle)$ has characteristic two, forcing $V\le O_2(K)$, a contradiction. Thus $C_G(t)=X$. This is where the full hypothesis avoids the unrestricted four-group fixed-point theorem.

**Order and completion.** In $G$, in $G_0=\langle H_*,N_*\rangle$ and in $Y$ the same two centralizers have now been identified with identical class labels. Count ordered pairs of involutions of types $z,t$. Their product has even order, since otherwise they are conjugate, and its middle power $w$ centralizes them. For $w=z,t$ let $k_w$ be the count inside its marked centralizer with this middle power. In each group of order $m$,
\[
 \frac{m^2}{|H_*|\,|X|}=\frac{m}{|H_*|}k_z+\frac{m}{|X|}k_t .
\]
Hence $G_0=G$ and $|G|=|Y|$.

Consider the connected coset graph of the two vertices in $G$ with edges the cosets of their intersection. Nonreturning paths from either marked vertex correspond to model paths by the successive coset choices at each vertex. The correspondence is equivariant for the initial stabilizer. Indeed multiplying a path word by an element of this stabilizer successively changes the current coset representative and carries a member of the edge group to the next step by the two common inclusions. Thus path transitivity through length six holds here too. A shortest cycle of length $2d\le10$ would give two distinct geodesics of length $d$ to the same endpoint from a point. By transitivity this would hold for every such path. Its stabilizer acts transitively on all remaining edges at the endpoint, since $d+1\le6$, so every neighbor of the endpoint is at distance $d-1$ from the start. Thus all points lie within distance four of the start. There are at most $1+18+288$ of these, whereas the index is $819$. This proves girth at least twelve.

From the marked line all paths to points of lengths $1,3,5$ have distinct endpoints and account for $3+48+768=819$. Identify the two sets of points by these paths. The action of $N_*$ is now the model action, and that of $H_*$ agrees on the ball of radius four about $z$, by prefixing or cancelling the edge from the line to $z$. The action of $G$ is faithful by simplicity. The remaining $512$ points in the model are the regular $P$-orbit of $o=L^-$, the opposite root element, since $P$ meets the opposite parabolic trivially. The model $J$ fixes $o$. In the transported action the subgroup $A$ of $J$ still fixes $o$, as it belongs to the edge group. The $J$-orbit of $o$ therefore has odd size. In coordinates $p\cdot o$ for $p\in P$ (left conjugation), $J$ acts affinely modulo $z$ with the standard linear part because it normalizes the regular $P$. The sum of the coordinates modulo $z$ over this odd orbit is fixed. The two lifts are fixed individually by perfection of $J$. A fixed lift is thus $b\cdot o$ with $b$ equal to $1,z,E$ or $Ez$ by the fixed space of $A$. Consequently the transported action of $J$ is the standard one conjugated on the opposite orbit by right translation by $b$. Since the translation by $z$ commutes with $J$, the only possible change replaces $s$ by $s'=\sigma s\sigma$, where $\sigma$ is right translation by $E$ on the opposite orbit and the identity elsewhere.

This change produces a five-cycle of $s'r$. In order along the alternating path its five points are
\[
 Ez\ \xleftrightarrow{s'}\ Bz\
 \xleftrightarrow{r}\ B^-E\
 \xleftrightarrow{s'}\ E^-B\
 \xleftrightarrow{r}\ L^-B^- .
\]
Here the superscript minus denotes the negative root element. The first point is fixed by $r$, and the first four points have distance at most four from $z$ since $r$ sends $z$ to a neighbor and $s$ fixes $z$. The last point is $E\cdot o$ by the long-root commutator, so $\sigma$ takes it to $o$, fixed by $s$. This gives the asserted five-cycle, impossible since $5\nmid 3|D_0|$. The two vertex actions therefore agree with the model everywhere. The model action is faithful. Indeed the normal closure of $z$ contains the long groups $B,E,L$ and the commutators $[A,B]$, supplying all $C$ parameters modulo $DEL$. Commuting these with $A$ gives all of $D$ modulo $EL$ by the nonzero bilinear expression in [RankTwo §5](../../../B6/RankTwo.md#L106-L120) and torus transitivity on nonzero parameters. This supplies both short groups $C,D$ and then all generators by Weyl conjugacy. Thus an automorphism fixing all points fixes $D_0$ elementwise. The generated actions identify $G$ with $Y$. The extension of index three is impossible by simplicity of $G$. This proves the triality identification for [the indexed comparison](../T30.md), using the fixed bound coming from $C_G(z)\le M_1$ as in M4.

The other variable-order deductions of §27 remain those of [Shared](../T19/Shared.md), [Local](../T19/Local.md), [MS](../T19/MS.md), [I16](../T19/I16.md) and [Sixteen](../T19/Sixteen.md). The comparisons above supply the additional arguments at the indicated consumers. They do not assert a general version with only weak even characteristic, a classification of all completions, or the native restatement for unspecified labels.

## Appendix A. Verification of the two local matrix pairs

Run the JavaScript block on standard input to `node - TRANSFER_DIRECTORY`, where the argument contains [B6/half-data.json](../../../B6/half-data.json). This and Appendix B were run with Node.js 24.24.0 and require no packages. The program checks the input digest. All row operations use 26 bits, with exact nonnegative integers, and keys list every row. The orbit test uses only steps with both endpoints in the edge. Deleting the second vertex generator from the return orbit and changing the marked square root are rejected. The upper words have length bounded by the displayed eight factors with exponents at most three. Closures add distinct members of the finite lists, and no computation of the ambient group order is made here.

With LF endings and one final LF the SHA-256 digests for the program and output respectively are

~~~text
93ceee0283f9a22b51003cb92d632a36fc98d4c2b70777e157388d4eaea06612
a83e46a1af71e824a23c37ad9e0b6373db65dee81c7fdd0e5438f9b467b3ae37
~~~

~~~js
const assert=require('node:assert/strict')
const {readFileSync}=require('node:fs')
const s0=readFileSync(process.argv[2]+'/B6/half-data.json','utf8').replaceAll('\r','')
assert.equal(require('node:crypto').createHash('sha256').update(s0).digest('hex'),
  '2d32474f65c8df3663b4d2866001be7f04206c1e12e3e800ac0561ae272c964b')
const {roots}=JSON.parse(s0).F4
const I=Array.from({length:26},(_,j)=>1<<j),key=x=>x.join(',')
function mul(...f){
  return f.reduce((A,B)=>A.map(r=>{
    let v=0
    for(let a=r;a;a&=a-1)v^=B[31-Math.clz32(a&-a)]
    return v
  }))
}
const same=(x,y)=>x.every((v,i)=>v===y[i])
const comm=(x,y)=>same(mul(x,y),mul(y,x))
function letter(i,d) {
  const t=roots.find(([e,j])=>e===d&&i===j),A=I.map(()=>0)
  for(const b of t.slice(2))for(const [h,k,c] of b)A[h]^=(c&1)<<k
  assert(same(mul(A,A),I));return A
}
const x=[0,1,2,3].map(i=>letter(i,1)),w=x.map((g,i)=>mul(g,letter(i,-1),g))
const s=mul(x[0],x[3]),r=mul(x[1],x[2],w[2],x[1],w[2])
const S=mul(w[0],w[3]),R=mul(w[1],w[2],w[1],w[2])
const u=[]
let h=I,k=I
for(let i=0;i<8;i++){
  u.push(mul(h,i%2?r:s,k))
  const d=i%2?R:S
  h=mul(h,d); k=mul(d,k)
}
const z=mul(u[3],u[3])
const T=[I],bit=[0]
u.forEach((m,i)=>{
  const n=T.length
  for(let j=0;j<n*(i%2?3:1);j++){
    T.push(mul(T[j],m));bit.push(bit[j]^(i%2))
  }
})
const ids=new Map(T.map((m,i)=>[key(m),i]))
const idx=m=>ids.get(key(m))
assert.equal(ids.size,4096)
const range=n=>Array.from({length:n},(_,i)=>i)
const el=range(4096), inv=el.filter(i=>i&&same(mul(T[i],T[i]),I))
const c3=mul(s,S)
const pow4=x=>mul(x,x,x)
const square=i=>idx(mul(T[i],T[i]))
const c5=mul(s,r,R,r,s)
function order(x,n){
  let y=x
  for(let i=1;i<n;i++){assert(!same(y,I));y=mul(y,x)}
  assert(same(y,I))
}
order(c5,5);order(c3,3);order(R,2);order(S,2)
u.forEach((a,i)=>order(a,i%2?4:2))
assert.equal(idx(z),32)
for(const i of el)for(let j=0;j<8;j++)
  assert.equal(bit[idx(mul(T[i],u[j]))],bit[i]^(j%2))
assert.deepEqual(el.filter(i=>idx(mul(h,T[i],k))!==undefined),[0])
assert.deepEqual(el.filter(i=>u.every(m=>comm(m,T[i]))),[0,32])
function coset(g,d) {
  const reps=[I]
  for(let j=1;j<d;j++)reps.push(mul(g,reps[j-1]))
  function act(y,b) {
    return reps.map(t=>{
      const col=mul(y,t),dest=[]
      for(let i=0;i<d;i++){
        const v=idx(mul(reps[(d-i)%d],col))
        if(v!==undefined){assert.equal(bit[v],b);dest.push(i)}
      }
      assert.equal(dest.length,1);return dest[0]
    })
  }
  const q=d===5?R:S
  const actions=[...u,q].map((m,j)=>act(m,j%2))
  assert(u.every(m=>idx(m)!==undefined))
  assert.equal(bit[idx(r)],1)
  assert.equal(bit[idx(s)],0)
  const tr=act(g,0)
  assert.deepEqual(tr,range(d).map(i=>(i+1)%d))
  assert.deepEqual(act(I,0),range(d))
  assert(actions.every(v=>v.every((a,i)=>a===(v[0]+(d+v[1]-v[0])*i)%d)))
  let full=el.filter(i=>reps.every((t,j)=>idx(mul(reps[(d-j)%d],T[i],t))!==undefined))
  assert.equal(full.length,4096/(d-1))
  let even=full.filter(i=>!bit[i])
  assert.equal(even.length,full.length/2)
  assert(even.some(i=>!comm(T[i],g)))
  return [full,even]
}
const [P,P0]=coset(c5,5),[K,K0]=coset(c3,3)
console.log('kernels',P.length,P0.length,K.length,K0.length)
function generators(A){
  const G=[],X=[0],seen=new Set(X)
  for(const t of A)if(!seen.has(t)){
    G.push(T[t])
    for(const i of X)for(const a of G){
      const j=idx(mul(T[i],a))
      if(!seen.has(j)){seen.add(j);X.push(j)}
    }
  }
  assert.equal(X.length,A.length);return G
}
const even=el.filter(i=>!bit[i])
const generatorsEven=generators(even)
assert.deepEqual(even.filter(i=>generatorsEven.every(m=>comm(m,T[i]))),[0,32])
function center(A) {
  const pg=generators(A)
  return A.filter(i=>pg.every(m=>{
    const y=mul(m,T[i]),w=mul(T[i],m)
    return same(y,w)||same(y,mul(z,w))
  }))
}
assert([...u,R].every(a=>comm(z,a)))
const E=center(P)
assert.equal(E.length,32)
assert.deepEqual(center(P0),E)
assert(E.every(i=>!square(i)&&E.every(j=>comm(T[i],T[j]))))
const F=P.filter(i=>E.every(j=>comm(T[i],T[j])))
assert.equal(F.length,64)
assert.deepEqual(F.filter(i=>!square(i)),E)
assert.deepEqual(F.filter(i=>!bit[i]),E)
assert.deepEqual(P0.filter(i=>comm(T[i],c5)),[0,32])
const invol=A=>A.filter(i=>!square(i))
const lift=new Set(invol(P0).map(i=>Math.min(...E.map(j=>idx(mul(T[i],T[j]))))))
assert.equal(lift.size,6)
console.log('E F nonzero-lifts',E.length,F.length,lift.size-1)
function orbit(root,letters) {
  const seen=new Set([root])
  for(const i of seen)for(const a of letters){
    const j=idx(mul(a,T[i],pow4(a)))
    if(j!==undefined)seen.add(j)
  }
  return seen
}
const gens=[...u,R,S],large=orbit(64,gens),small=orbit(32,gens)
assert(comm(T[64],c3))
assert.equal(large.size,116)
assert.equal(small.size,27)
assert(inv.length===143&&inv.every(i=>!bit[i]&&large.has(i)!==small.has(i)))
const sq=new Set(even.map(square).filter(i=>small.has(i))),back=orbit(32,[...u,S])
assert(sq.size===3&&[...sq].every(i=>back.has(i)))
assert(bit[16]&&square(16)===32)
console.log('fusion',large.size,small.size,'even squares',[...sq].sort((a,b)=>a-b).join(' '))
assert.throws(()=>assert.deepEqual(orbit(32,u),back),assert.AssertionError)
assert.throws(()=>assert.equal(square(17),32),assert.AssertionError)
~~~

~~~text
kernels 1024 512 2048 1024
E F nonzero-lifts 32 64 5
fusion 116 27 even squares 32 256 288
~~~

## Appendix B. Verification of the marked seven-letter comparison

Run the block on standard input to `node - SOURCE_REPOSITORY` with a local Git repository containing the pinned objects. Git version 2.50.1.windows.1 was used. The program calls only Git reads at the immutable revision with lazy fetching disabled. Under CFSG the inputs are

| File | Git blob |
| --- | --- |
| Timmesfeld/Moufang/A6Data.lean | eea82a9bc5ae120250def0e3881b66c211969b3b |
| Timmesfeld/Moufang/J2Data.lean | be991be41334f62101a662d7788644d3278daf9c |
| Timmesfeld/Moufang/J2Mat.lean | d2b8d3a236bfd06b080d22f6e4f6ca08bfe555e8 |
| Blueprint/Data/J2G1-f5r14B0.m1 | e5ab7d627f00dcc709a4e8d7d572f7aa72eb1170 |
| Blueprint/Data/J2G1-f5r14B0.m2 | 90203fa352f81e8cb66209ac5f0899a5c5c6f289 |

The relator specification and the final short words were compared with Timmesfeld/Moufang/LinePres.lean, blob `63eba11916e0d87a845d89c5e158d71aa2b1f5d8`, and Quasithin/Recognition/J2RecWords.lean, blob `de2374d563619ecf7e6c157bea4430359bb6617c`. The block integers use arbitrary precision. A matrix entry before reduction is at most $14\cdot4^2$. Both corrupted edge tables and a changed matrix entry are rejected. These are direct finite checks with the usual implementation risk of the interpreter, file reads and integer operations. No imported program is run.

With LF endings and one final LF the SHA-256 digests for the program and output respectively are

~~~text
8b0d48a9acb097d74d46524c9def901a9aef274ef4210ba148e03999435e058f
6c93cf6356fe0c931432f5df9e4b06be0a4de3b9af9002d3eca0a5c0c34c90f6
~~~

~~~js
const assert=require('node:assert/strict'),{execFileSync}=require('node:child_process')
const revision='a41915e0ff87cecea74bdae2913db9b498a39c90'
function read(file) {
  return execFileSync('git',['--no-lazy-fetch','-C',process.argv[2],'show',
    revision+':CFSG/'+file],{encoding:'utf8'}).replaceAll('\r','')
}
const M=name=>read('Timmesfeld/Moufang/'+name+'.lean')
function lines(n){
  const L=['00','11','01'.repeat(5)]
  for(let i=2;i<n;i++){
    L.push(''+i+i,('0'+i).repeat(2),('1'+i).repeat(3),('10'+i).repeat(5))
    for(let j=2;j<i;j++) L.push((''+j+i).repeat(2)+'0')
  }
  if(n===7)L.push('23456')
  return L
}
function edges(n,N,b) {
  const src=M(n===4?'A6Data':'J2Data')
  const chunks=[...src.matchAll(/def edgeBlk\d+ .*? := (0x\w+)/g)].map(m=>BigInt(m[1]))
  const T=Array.from({length:N},()=>Array(n).fill(-1)),E=[]
  for(let j=0;j<n*N;j++){
    const u=Number((chunks[j>>11]>>BigInt((2*b+4)*(j%2048)))&((1n<<BigInt(2*b+4))-1n))
    const x=u%(1<<b), z=(u>>b)&15,y=u>>(b+4)
    assert(x<N && y<N && !(z%2) && z/2<n && T[x][z/2]<0)
    T[x][z/2]=y
    E.push([x,z/2,y])
  }
  return [T,E]
}
function verify(n,N,b,bad=false){
  const [T,E]=edges(n,N,b), proved=Array.from({length:N},()=>Array(n).fill(false))
  if(bad)T[0][n-1]=0
  let total=0
  function mark(x,i,y) {
    assert(T[x][i]===y && T[y][i]===x)
    for(const t of [x,y])if(!proved[t][i]){total++;proved[t][i]=true}
  }
  E.slice(0,N-1).forEach(([x,i,y],j)=>{assert(y===j+1 && x<y);mark(x,i,y)})
  if(n===7)for(let i=0;i<4;i++)mark(0,i,0)
  const counts=[total]
  const L=lines(n)
  while(total<N*n) {
    for(let x=0;x<N;x++)for(const w of L) {
      let a=x,missing=null
      for(const i of w) {
        if(!proved[a][i]){
          if(missing){missing=null;break}
          missing=[a,i,T[a][i]]
        }
        a=T[a][i]
      }
      if(missing){assert(a===x);mark(...missing)}
    }
    assert(total>counts.at(-1));counts.push(total)
  }
  console.log(n,counts.join(' '))
}
for(const args of [[4,1080,11],[7,560,10]]) {
  verify(...args)
  assert.throws(()=>verify(...args,true),assert.AssertionError)
}
const J=M('J2Mat'), gens=[...J.matchAll(/def mat(?:D|C|X\d) [^=]+= *\n *(\[\[[\[\]\s,\d]+\]\])/g)].map(m=>JSON.parse(m[1]))
const I=Array.from({length:14},(_,i)=>Array.from({length:14},(_,j)=>+(i===j)))
const mul=(A,B)=>A.map(r=>r.map((_,i)=>r.reduce((s,v,k)=>s+v*B[k][i],0)%5))
const prod=(w,G=gens)=>[...w].reduce((p,i)=>mul(p,G[i]),I)
function relations(G) {
  assert(G.length===7)
  for(const A of G)assert(A.length===14&&A.every(r=>r.length===14&&r.every(x=>x>=0&&x<5)))
  for(const w of lines(7))assert.deepEqual(prod(w,G),I)
}
relations(gens)
assert.notDeepEqual(prod('01'),I)
const wrong=structuredClone(gens);wrong[0][0][0]^=1
assert.throws(()=>relations(wrong),assert.AssertionError)
function native(i){
  const x=read('Blueprint/Data/J2G1-f5r14B0.m'+i).split('\n').slice(1).map(s=>s.trim()).filter(Boolean)
  assert(x.length===14&&x.every(s=>/^[0-4]{14}$/.test(s)))
  return x.map(s=>Array.from(s,Number))
}
const A=native(1),B=native(2)
assert.deepEqual(prod('0101261010516315'),A)
assert.deepEqual(prod('013513610152'),B)
assert.deepEqual(mul(A,A),I);assert.deepEqual(mul(mul(B,B),B),I)
function signed(w){
  const pieces=[...w.matchAll(/\((\d), (true|false)\)/g)]
  assert(pieces.length&&pieces.every(m=>+m[1]<3&&(m[2]==='true'||m[1]==='1')))
  return pieces.map(m=>m[2]==='true'?+m[1]:3)
}
const G=[A,B,gens[0],mul(B,B)]
const dword=J.split('def wordD ')[1].split('@')[0]
assert.deepEqual(prod(signed(dword),G),gens[0])
for(let i=1;i<=6;i++){
  const w=J.split('def genWord ')[1].split('| '+i+' =>')[1].split('|')[0]
  assert.deepEqual(prod(signed(w),G),gens[i])
}
for(const [p,w] of [[3,'1012310210314'],[5,'1231421361']]){
  assert.notDeepEqual(prod(w),I)
  assert.deepEqual(prod(w.repeat(p)),I)
  assert.deepEqual(prod('0'+w),prod(w+'0'))
}
for(let i=2;i<=6;i++){
  const g='10'+i+'101'
  assert.deepEqual(prod(g+'0'),prod(i+g))
  assert.deepEqual(prod(g+i),prod('0'+i+g))
}
console.log('J2',lines(7).length,'relations, both maps, two orders, five conjugators, controls passed')
~~~

~~~text
4 2158 4320
7 1122 3920
J2 34 relations, both maps, two orders, five conjugators, controls passed
~~~

## SHA-256 supplement and direct replay

The executable files reproduce the two displayed programs in Appendices A and B. From the [transfer directory](../../../) run the following commands with Node.js. Replace `SOURCE_REPOSITORY` by the path to a local Git repository, bare or ordinary, containing the source objects at `a41915e0ff87cecea74bdae2913db9b498a39c90`.

~~~text
node Work/Transfer/T18/edition/vertices.cjs .
node Work/Transfer/T18/edition/j2.cjs "SOURCE_REPOSITORY"
~~~

The first argument in each invocation is the program file. The sole program argument locates the input. The first program reads [half-data.json](../../../B6/half-data.json). The second uses `git --no-lazy-fetch -C SOURCE_REPOSITORY show REVISION:CFSG/FILE` at the literal revision above. No installation of packages, checkout of the revision or execution of imported source code is required. Each run must exit successfully and print the complete text preserved in the corresponding output file. The programs read no expected-output files.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| [vertices.cjs](edition/vertices.cjs) | 5157 | `93ceee0283f9a22b51003cb92d632a36fc98d4c2b70777e157388d4eaea06612` |
| [vertices.txt](edition/vertices.txt) | 91 | `a83e46a1af71e824a23c37ad9e0b6373db65dee81c7fdd0e5438f9b467b3ae37` |
| [j2.cjs](edition/j2.cjs) | 4087 | `8b0d48a9acb097d74d46524c9def901a9aef274ef4210ba148e03999435e058f` |
| [j2.txt](edition/j2.txt) | 98 | `6c93cf6356fe0c931432f5df9e4b06be0a4de3b9af9002d3eca0a5c0c34c90f6` |

These are digests of the file bytes, with LF endings on both programs and outputs. In the direct recheck, both programs passed `node --check`. The program files and the two reference outputs matched the respective fenced blocks after normalizing the manuscript to LF. I then ran the two files with Node.js 24.24.0 and Git 2.50.1.windows.1. The raw standard output of each run matched its reference file byte for byte, including the final LF. Both runs included the adverse tests specified in the appendices.

The following digests cover the input bytes before text conversion. Except for the first row, take paths relative to `CFSG/` in the pinned revision and hash the actual blob contents. The last two rows are the mathematical specifications inspected separately. The second program reads the five preceding Git rows.

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| B6/half-data.json | 3916 | `2d32474f65c8df3663b4d2866001be7f04206c1e12e3e800ac0561ae272c964b` |
| Timmesfeld/Moufang/A6Data.lean | 153256 | `e4dda54994916475cd1bfe9945a73c17e84f6d19bb59d43d3582861ecfa1ada1` |
| Timmesfeld/Moufang/J2Data.lean | 143040 | `3b93f78ded67dd2a44839995bb55474dddb5cc91ccd0a345d54eb56d87425365` |
| Timmesfeld/Moufang/J2Mat.lean | 7039 | `cffd3a07f356fa870acd7d71164a8d34f92c997777cf694269b6041b02ad9d05` |
| Blueprint/Data/J2G1-f5r14B0.m1 | 231 | `8e86537cff6ec079f8bff37d83bfd4af453463e087c9b17a4e2153fae2711cda` |
| Blueprint/Data/J2G1-f5r14B0.m2 | 231 | `a0c726b4f9fe88da669e4bfa768c0b6a892d9f258974877d9d3aa293587d1ade` |
| Timmesfeld/Moufang/LinePres.lean | 10399 | `22d0fafd65cc2771671cfd4527cdc795976db4bf14d177cf75e36cf972f13cd5` |
| Quasithin/Recognition/J2RecWords.lean | 3734 | `87e0ab40ca9cf03bba7186e791746f15ccec745fb7f45c5c79ab085299b89550` |

For Appendix A the closure tests check the eight generator products on all $4096$ words. The two return calculations use only the stated vertex generators. The inverse in a conjugation is computed by cubing because each of these generators has order two or four. The proof of the full centralizer and transfer still uses §§4.3–4.4. For Appendix B I compared the generated relators with LinePres 46–53 and the final words with J2RecWords 12–38. The initial tree edges and subgroup loops account for $2(1080-1)=2158$ and $2(560-1)+4=1122$ directed transitions. The final totals are $4\cdot1080$ and $7\cdot560$. The reverse matrix comparison begins with $d=(abab^{-1})^6$ in the native pair $a,b$ alone. The six later words of lengths $11,16,16,10,12,12$ may therefore use $d$ without circularity. The order and simplicity of the native pair remain the separate inputs identified in §6.
