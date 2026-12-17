# Restoring a seam, choosing a sign and reflecting independence

## TR-15. Which comparisons have a strict cofiber

**Checked.** S 10–126, `g9/geometry.tex` 128–147 and 378–405, `g12/handles.tex` 45–110, P 28–60. The strict cofiber bounds in `cl:handle` are inputs to this test. The word “strict” controls an induction functor in the derived sense, by relative lower bound one of the cofiber over the source algebra on each side.

Let $A=3,\ H=\{0,1,2\}$. In this section $H$ consists of neighboring pants seams, distinct from the earlier use for the free-pair bars. The incidence table is as follows.

| Part | Slots | Role |
|---|---|---|
| $a$ | $03,13,23$ | Between $A$ and $H$ |
| $b$ | $06,05,14,17,24,25$ | Between $H$ and the lower four seams |
| Internal to $B$ | $46,57$ | The graph on $4,5,6,7$ |

All slots, including $a$ now exposed on $H$, occur on $Y'$ after deleting seam $A$. On $C_a,C_b$ take the axes of $H$. The absolute axis intersections at $a$ are $1,2,2$, all nonzero. The latter two need no unimodular basis made out of the two incident axes.

For a map $U\to U'$ of pieces preserving the specified incoming collar operations, denote the induced map after sewing by $V\to V'$. The underlying right $U$-module of $V$ is the incident bar with regular right $U$ at the last entry. Taking the tensor with $U'$ replaces this entry by $U'$, including its attaching face, by contracting the regular bar. Left multiplication by $V$ is retained, since the comparison on the incident actions is the one used on each disjoint placement before multiplication. Thus as left $V$-modules one has $V\otimes_U U'\simeq V'$ with the given unit comparison. It follows for a right $V$-test $X$ that
$$
 X\otimes_V\operatorname{cofib}(V\to V')
 \simeq X\otimes_U\operatorname{cofib}(U\to U').
$$
For the opposite test use the opposite placement order. Restricting a test preserves its underlying bound. This proves preservation of strictness for these **compatible** changes. Common fractions can then be taken on both objects by TR-02. The argument requires the derived bar and compatibility of the collar operations.

Here are the actual changes, all with the indicated common fractions.

* $F_0=B\otimes_{C_b}S_H\to R'=B\otimes_{E_b}R_H$ uses $E_b\otimes_{C_b}S_H\to R_H$ after placing the regular extension next to $B$. This is the proper-subset case at each of three pants with two cuffs.
* $F_1=S_A\otimes_{J_a}F_0\to F_2=R_A\otimes_{C_a}F_0$ uses $C_a\otimes_{J_a}S_A\to E_a\otimes_{C_a^A}S_A\to R_A$ over $C_a$. The first map is the transverse-axis comparison. The second requires the full-cuff estimate and an invertible first jet on at least one of these cuffs. They are all inverted at this stage.
* $F_2\to R=R_A\otimes_{E_a}R'$ uses $E_{a\cup b}\otimes_{C_{a\cup b}}S_H\to R_H$ one pant at a time. The adjacent $R_A,B$ admit the full collar operations. This is again the full-cuff case with first jet available on each pant.

Thus $F_0\to R'$ and $F_1\to R$ are strict, and **no** such conclusion for $R'\to R$ has been assumed. The two resulting actions of $F_0$ on the final object agree. On a word of $B,S_H$ they both use the same comparison along every $b$ collar and insert the vacuum of $A$ at length zero on the three $a$ collars. There is no suspended letter at a newly inserted unit. This gives the comparison on the maps before the extra fractions, hence also after common extension.

## TR-16. Why one sign gives a strict change from the omitted seam

**Checked.** S 128–220, `01-cloud-regular.tex` 327–370. I tested both the sign ambiguity of a pant chart and the claim of centrality needed for projection.

For each seam put $b_i$ equal to the product of its geometrically boundary-oriented sheets. Its displacement is zero by the oriented boundary relation. In the unlifted product calculation the matrices at pants cuffs can be based so that $M_1M_2M_3=1$. Hence $\prod\operatorname{tr}(M_i)=\prod\operatorname{tr}(M_i^{-1})$. Filling the third cuff in a cable gives the scalar two for either sheet there, because in longitude coordinates the transverse meridian contracts. Thus $b_i^2$ is the product of the **free** readings, also on a cable, and reversing every orientation on a seam preserves $b_i$. This is a calculation on pieces with boundary, where the lifted Hom is detected by forgetting. Centrality on each piece's vacuum cohomology follows from placement.

The pant $S_i\to R_i$ is strict. Testing on the regular $S_i$-module gives the unique preimage of its $b_i$ in $H^0_\delta$, still denoted $b_i$. The classical chart adjoins $z^2=xyw$ to a domain of fractions of a polynomial ring. The three zeroth entries are independent **before** matching, irrespective of equalities in the pin test. Write $b_i=f+gz$. Squaring gives $2fg=0$, $f^2+g^2xyw=xyw$. The odd valuation at $x$ in the fraction field rules out $g=0$, even if $x$ itself has already been inverted. Therefore $f=0$, $g=\pm1$. The two signs cannot be distinguished using the three squared cuff traces. The geometric preimage, with its unspecified chart sign, is a basis element with $1$ and is carried under all subsequent comparisons. No identification of the geometric class with a particular signed chart coordinate is made.

In $F_1,R$ write $B_{\rm s}=\prod_i b_i,\ T_{\rm s}=\prod_l t_l,\ u=B_{\rm s}T_{\rm s}^{-1},\ p=(1+u)/2$. All relations hold in cohomology. Balance gives the same reading at both incident ends of each slot, so $u^2=1$. Each $b_i$ and $t_l$ has locally nilpotent commutator on the sewn cohomology by the fixed-side top-length argument. Since the chosen elements commute and have $h=0$, all the corresponding $L,R$ operators commute. The identities
$$
 \operatorname{ad}(vw)=L_v\operatorname{ad}(w)+R_w\operatorname{ad}(v),
 \qquad
 \operatorname{ad}(v^{-1})=-L_{v^{-1}}R_{v^{-1}}\operatorname{ad}(v)
$$
then give local nilpotence for $\operatorname{ad}(u)$. On a mixed eigenspace for the commuting involutions $L_u,R_u$ their difference is $2$ or $-2$. Since the field has characteristic zero this forces both mixed spaces to vanish. Consequently $u,p$ are central in cohomology. Localization at each of $p,1-p$ gives the respective sign summand on modules, and the direct sum of the two localization maps is a quasi-isomorphism on restriction, by TR-02. No chain-level central idempotent has to be chosen.

To see the positive comparison explicitly, extend the three $A$ jet rings by the necessary ordinary fractions and first jets already represented on $F_0$. Over *that* base $S_A$ is free with basis $1,b_A$. The two basis maps are compatible with the scalar extension to $F_0$, exhibiting $H(F_1)$ as two copies of $H(F_0)$. Any remaining common joint fractions preserve these two maps. All factors in $u$ apart from $b_A$ are units of $H(F_0)$, so $1,u$ give another basis. The action of $u$ swaps the coefficients, since $u^2=1$. The map $x\mapsto xp$ identifies $H(F_0)$ with the invariant diagonal with inverse twice the constant coefficient. This proves the equivalence $F_0\to F_1^+$. Since $F_1\to R$ is strict and carries the actual $p$ to $p$, TR-02 with common denominators gives strictness of $F_1^+\to R^+$, on both sides. Composition proves strictness of $F_0\to R^+$.


## TR-17. The empty filling, the angle loop and the order of actions

**Objection and resolution.** S 222–367, with the earlier fixed-edge test in [CV-R](../covers/gluing-and-assembly.md). I raised the order-of-actions issue independently. It coincides with ARL4-B1 and the later author's entry P4-W15. The A3 argument puts the same strip maps first and compares two subsequent paths of lifts. From $B_{\rm s}=L_m T_{\rm s}$ and $L_m k_O=k_O$ alone it would not follow by formal composition that $B_{\rm s}k_O=T_{\rm s}k_O$. For example an involution can fix one basis vector but negate a second, and an operator interchanging those vectors need not commute with the involution.

This does not obstruct the needed sign at the final fractions. I checked the two explicit resolutions at `g20/sew.tex` 285–313 and 387–395, SHA-256 `48e9940408d9fa1602ab9164539c82c4fd2f5d887eaf9f5d366be2e425ec28e2`. The intermediate `g19` argument differs only in names for the products.

* With the loop left at the end, $B_{\rm s}=L_m T_{\rm s}$ on the vacuum. The zero-width category is full on this argument, so this equality survives restriction and extension. Multiplying on the right by $T_{\rm s}^{-1}$ gives $u=L_m$ outright. This proof avoids any need to commute a loop past the inserted operators before localization.
* One may instead move the loop to the input. Spatially constant addition $mt$ preserves meridional degrees and all incidences. On a closed face there is no fixed exterior boundary value. Add the angle to all exteriors and their incident input spheres simultaneously. This commutes with substitution and restriction on the entire placement word, and the disk evaluations ignore the internal lift choices. At integer end times the added angle is zero modulo one. The resulting prism gives the naturality square of the strip maps. It therefore gives $B_{\rm s}=T_{\rm s}L_m$ for the incoming loop, which suffices even before inversion.

Here is the check that the compared morphisms and the loop action are the required ones.

On each of the eleven slot strips use a sheet on each bank, with opposite orientations determined by the seams. The paired insertion may use this order by the two rim placements. Use the same outgoing angle function in both descriptions, constant modulo one near strip ends and changing by one turn of the prescribed sign across each support. This comparison is made locally on strips and seams with boundary. The path returning the boundary sum to zero on a seam exists because that sum is null in $H_2$ and is unique up to homotopy relative to the boundary by $H^0(M,\partial M)=0$. The same holds for an opposite pair on a slot strip. These maps give $B_{\rm s}$ and $T_{\rm s}$ after assembly, differing by a loop on connected $Y$. That loop is determined by one integer $m$ by `cl:angletest`. Forgetting the lift on the closed face would have lost this integer. No such forgetting is used.

To treat a gluing with fixed edge $p$, use the empty band $a_m$ with angle $m\rho(r)$, $\rho=\max(0,\min(1,3r-1))$. At a right-family vacuum $x$ the comparison $c_X:x a_m\to x$ takes angle $mt$ on the old part and $m\max(\rho(r),t)$ on the collar in the outward coordinate. At the inner edge they agree. At its outer edge the angle is always the integer $m$, hence the original marking. At $t=0$ this is exactly the appended band and at $t=1$ the trivial lift. The reflected band has reversed depth, giving $-m\rho(r)$ modulo integers. Inserting the reverse pair and taking the mate of the comparison for $-m$ gives $c_X^{-1}$, since the relative endpoints agree and on components with boundary the relative paths have no residual winding. Closed components use the prescribed inverse loop. On a glued pair, using the reversed $-m$ path on the reflected component and $c_U$ on its partner yields variation $m$ on each component, which detects the full spatially constant loop.

In the cap kernel notation, a vacuum $v:w\to P(u)$ thus changes to $P(c_U)(v a_m)c_W^{-1}$. For $v':d\to Q(w)$ the change is $Q(c_W)(v'a_m)c_D^{-1}$. Composing the changed arrows in the paste cancels $Q(c_W^{-1})Q(c_W)$ inside the fixed-edge balance and gives
$$
 QP(c_U)\big((Q(v)v')a_m\big)c_D^{-1}.
$$
This is the transformation of the pasted vacuum. Product vacua are fixed by conjugation, the cylinder and cap comparisons preserve those vacua, and this argument applies to each paste of product pieces in $O$. The endpoint count is zero on these vacuum bands. No sign is acquired in the composition of the displayed degree-zero arrows. This proves $L_m k_O=k_O$. Together with either order calculation above it proves $u k_O=k_O$.

## TR-18. Sign of the two polygon words

**Checked.** S 369–418, `g20/sew.tex` 397–446, `g9/geometry.tex` 270–365 and 378–410. The argument here uses the geometric vacuum products at bidegree $(0,0)$, independent of the unresolved choice of chart name $z$ or $-z$ for a single pant in TR-16.

The first and second placements in a product bar are on the target and reflected source of the *same identity*. Forget lifts on the punctured-torus three-piece, whose boundary is nonempty. In the ordinary matrix model choose two coherent determinant-one lifts $A,B$ of the two generators. On the first cut pant one can use $A,BA^{-1}B^{-1}$ for the first two loops and the inverse product for the third. Their traces are $\operatorname{tr}A,\operatorname{tr}A,d$ with $d=\operatorname{tr}[A,B]$. On the second pant they are $\operatorname{tr}B,\operatorname{tr}B,d$. A change of orientation or conjugation of the commutator does not alter this last trace in determinant one. Simultaneous change of the signs of coherent lifts has no effect on the product on either pant. Reversing the boundary sheets on a seam also has no effect. Thus the two placements compose on the identity to give $u_0v_0d^2$, where the first two entries are the squared self-circle traces. These are the three corresponding match squares. By `cl:deck` the equality holds on the specified lifted Hom and persists after scalar extension. This argument takes the product **before** invoking comparison with individual jet readings, so does not assume that a square root has been identified with a chosen chart sign.

In the cable, the two placements are identified with the same $b$ on opposite ends of the identity. The simultaneous orientation reversal is harmless by `cl:volume`, so their product is again the product of the free match squares. Multiplying all four bars gives the eleven match readings with multiplicity. The slot multiplicities on polygons $0,1,2,3$ are $4,2,3,2$, equal to the match multiplicities there. Under the scalar matching of TR-14 this is exactly the product of the eleven slot readings. Multiplying the polygon side first by any power of its zeroth square leaves the same equality. Hence the two distinguished classes in $H^0_\delta N_{\rm f}$ belong to the retained plus summand. The localization map into that summand is the identity on these classes under the splitting of TR-16.

## TR-19. Survival after the omitted seam is restored

**Checked.** S 420–479, `g14/page.tex` 9–143, TR-02, TR-14 through TR-18. I use `pg:bound` as an input and check its exact application.

For a nonnegative right $F_0$-module $T$, strictness of $F_0\to R'$ implies
$$
 T\longrightarrow T\otimes_{F_0} R'
$$
preserves $H^0_\delta$ isomorphically and the target remains nonnegative. The page estimate is formulated with ordinary fractions and no first-jet units. All denominators additionally required in $R$ at the first-jet stage already exist as classes in $R'$, including those at the exposed $a$-slots. Thus on restriction $K$ is the common extension of the ordinary restricted $K_O(e)$ by TR-02. The ordinary vacuum map is the one given by inserting the missing seam vacuum on $Y'$. The empty-object argument is in the full smaller category, so its induced module value is the localized value of that same restriction by the representable comparison. Restrict the test $T\otimes_{F_0}R'$ to the ordinary algebra and apply the two asserted relative bounds of `pg:bound`. The resulting tensor is nonnegative and the map by the empty filling injects on $H^0_\delta$, since the tested cofiber is nonnegative. This order is important. Inverting first jets before the proof's $h$-truncation argument could destroy its upper bound.

By associativity these bounds hold for $T\otimes_{F_0}K$, and by splitting the nonnegativity passes to $K^+$ under every such test. The map $F_0\to K$ given by $k_O$ lands in $K^+$ in the derived module sense, since its projection to the minus summand is zero on the free generator by TR-17. Therefore $H^0_\delta T\to H^0_\delta(T\otimes_{F_0}K^+)$ is injective. This step only uses the free-module map on the vacuum, with no claim that every element of $K$ lies in $K^+$.

Now take $T=N^+$ on restriction. It is nonnegative by TR-14 and splitting. Let $D=\operatorname{cofib}(F_0\to R^+)$, of relative bound one by TR-16. On the normalized relative bar the layers
$$
 \left(N^+\otimes_{F_0}D^{\otimes_{F_0}s}
                 \otimes_{F_0}K^+\right)[s]
$$
have bound $0+s+0-s=0$ by the just established relative bound over $F_0$. Length zero thus injects in lowest cohomology. The two comparisons from TR-15 agree on the $F_0$-action. It follows that the composite just proved injective is precisely $n\mapsto n\otimes k_O$ at length zero in $N^+\otimes_{R^+}K^+$. Relative bound zero for $K^+$ over $F_0$ was sufficient throughout. One does not need a claim that induction from $R'$ to $R$ is faithful or strict.


## TR-20. Which way the two classes travel

**Checked.** S 481–566 and `g20/sew.tex` 509–594, with `03-cloud-cap.tex` 48–92 and its product and reassociation formulas, the updated `05-cloud-cap.tex`, and the local checks [CV-Q, CV-T](../covers/gluing-and-assembly.md) and [CV-X, CV-Y](../covers/later-rows.md).

The two polygon choices are made on the original cap of polygon $0$ at an empty boundary. They are its identity and the opposite pair of tori with the same lift. Both are represented at the empty index in length zero on each paste. Use $e$ with zero lift everywhere else. Define $C_X$ to be the resulting closed coend and $C_\circ$ the value of the punctured presentation at the empty trivially lifted three-sphere. My map check gives the following directions on cohomology, suppressing the $H$'s on the arrow labels.

| Source | Target | Map and direction actually needed |
|---|---|---|
| $C_\circ$ | $C_X$ | Paste the ball at its vacuum, linear map |
| $C_X$ | $G'_Z\otimes_{\mathcal Y}K_O$ | Forward extension of the three product Hom coefficients |
| $G'_Z\otimes_{\mathcal Y}K_O$ | Restricted zero-width coend | Inverse on cohomology of the equivalence proved by width removal |
| Restricted zero-width coend | $N\otimes_R K$ | Ordinary compatible fractions, then the two split projections of TR-09 |
| $N\otimes_R K$ | $N^+\otimes_{R^+}K^+$ | Common first-jet fractions, then projection at $p$ |
| $\mathcal A_{\rm f}$ | $H^0_\delta N_{\rm f}$ | Scalar injection of TR-14 |
| Span of $1,t_{0,0}$ in this image | $H^0_\delta N^+$ | Projection is faithful on that span by TR-18 |
| $H^0_\delta N^+$ | $H^0_\delta(N^+\otimes_{R^+}K^+)$ | Injection by the empty filling of TR-19 |

The first five rows transmit the actual two words. The final three rows independently distinguish their images in the same target. At the retraction to standard cut lifts choose the identity on the original trivially lifted vacuum. The graph projections preserve that argument and its paired polygon placement. The two words thus give the same vectors as the two scalar tests tensored with $k_O$, which belongs to the plus summand by TR-17. All representatives have $(h,q)=(0,0)$. Coarse-degree independence implies independence in that bidegree since the coarse grading uses the direct sum over the second grading.

For the first row choose $D^3$ in the interior of $W_B$ and $J$ in the interior of the product interval on the $O$ side. The old paste patches lie on the exterior and are disjoint from $D^3\times J$. Cut that product interval into three pieces and use $(W_B\setminus\operatorname{Int}D^3)\times J$ for the middle. A path through the omitted interior can be rerouted on its connected boundary after subdivision. The new boundary is the entire three-sphere of the omitted ball. Closing it by the vacuum is a map from the punctured evaluation to the closed one. At the two separate surfaces $\partial D^3$ at the ends of $J$, reassociate the three adjacent product pieces before contracting. These are closed surfaces and disjoint from the other edge components. Pasting the ball to the middle product along $\partial D^3\times J$ recovers its unpunctured product vacuum, and the remaining interval products contract as collars. This is away from the polygon, so the image of each punctured word is exactly the prescribed closed word. The comparison of marked boundary patches in `g16/assembly.tex` 19–114 is compatible with these identifications. It carries any subsequent patch by the actual whole-boundary comparison. No unilateral twisting of a product end is needed.

If a relation held between the punctured words, applying these linear maps would give the same relation between the two scalar images in the final target. The latter are independent. In particular **neither closure by the ball nor passage to fractions is assumed injective**. The only reverse arrow in the first five rows has already been proved an equivalence. No estimate on the size of the complementary summands or on the total closed evaluation is used in this implication.

## TR-21. Variable-length operations in these comparisons

**Checked.** S 568–578, C 932–943, `g7/numbers.tex` 6–95, `g8/relative.tex` 236–249, `06-cloud-calc.tex` 150–216, 420–464 and 1265–1366, and the changes in `08-cloud-calc.tex`. This is an application check of the stated arithmetic framework.

* Coefficients of a Laurent product at a particular order use only finitely many indices determined from the given pole bounds. The field and prime tests in TR-03 use fixed countable presentations. One takes one hypothetical surviving class and obtains one common field for its contributing string. No family of primes indexed by the width list is chosen in the induction. Wider lists and their quotients use the same number predicate on chains, boundaries and the subset of generators already present. The Vieta iteration decreases the sum of the doubled degrees. The later clarification in `g18/pins.tex` 161–167 specifies that a required polynomial coordinate is determined by the corresponding linear coefficient of the equation, precisely the hypothesis used in TR-03.
* Ordered root extensions and orbit projectors in TR-05 to TR-08 are computed on finite systems and finite legs. Their comparison maps use ordinary cohomology classes with finite representatives. Existence of a primitive for a given boundary, and each finite list of these witnesses, is a number condition in the fixed presentations. The corrections in the angular displacement group use integer coordinates and finite powers. The integer $m$ in offset separation is chosen after the degree of a putative nonzero class and a bound for the unshifted placements. No uniform upper bound over all inputs or simultaneous lifts of arbitrary root splittings are needed.
* In TR-10 to TR-12 keep all subsidiary lengths in one list, with the supplementary filtrations indexed by the sum of these lengths for a fixed main length. This is one word presentation, including the unit insertions and the separate retractions. For TR-14 and TR-19 fix the test module first. For each $i\le s$, the initial tensor with $i$ copies of the given cofiber is described by the same word table indexed by $i$. The assertion that this tensor has no cohomology below $i$ is a number formula. The single relative-bound assertion applies to that specific prefix shifted to degree zero. Induction concerns the number formula with the test fixed. It does not quantify over a fresh table of modules at each $i$.
* The additional word-to-module detail in `08-cloud-calc.tex` 1195–1354 uses the full tensor coalgebra before the normalization with end actions. I checked the sign of its shifted module calculation. For $h(n)=N$ and shifted prefix of degree $I$, the two contributions with $dn$ have exponents $N+1$ and $N$, hence cancel. The $bw$ and $d[w]$ terms have positive sign and a double prefix action has exponent $I-1$ modulo two, giving precisely the negative of the signed splitting term. The remaining terms are cut comparisons or actions on suffixes. These additions are compatible with the direct-sum bars and the unit-cube calculation used here. No normalization modulo units of a coalgebra with only the internal differential was used.
* In TR-17 a winding by a possibly large integer $m$ still uses a finite PL subdivision of the indicated angle formulas modulo one. The variable comparison on placements is simultaneous addition on a specified word, including all its internal spheres. The final two words, the small puncture, the ball-closing map and the original empty lifts are fixed before any alleged finite trace of moves. Nothing in the injection test asks for a new class selected from an infinite-dimensional cohomology space by a later move sequence.

I found no need in these applications for induction on a formula quantifying over arbitrary sets or for choosing an infinite tower of incompatible enhancements. This assessment assumes the manuscript's preceding geometric and arithmetic constructions on the stated tables. It does not independently prove those constructions in full.


## TR-22. Later assemblies, the deck comparison on lifted retracts, and the consumer

**Version check.** A4 and A5 use the TR-01 clarification. A5 also incorporates the TR-13 and TR-17 revisions, the coefficient clarification of `g18/pins.tex` and the revised `g21/front.tex`. I verified the assembly digest, each row's source digest and equality of each designated range with its source up to final whitespace for A3, A4 and A5. This gives a check of the versions used at each cited location. The later calculation in `04-cloud-graphs.tex` 198–219 keeps the framed point braid of a loop of input disks, so no conclusion about its contraction as a disk map is needed in the torus-jet application. The added simultaneous frame choice of `g15/handles.tex` is compatible with the simultaneous cuff calculation in TR-15.

**Scope question.** `06-cloud-cap.tex` 389–495 replaces the previous colimit argument for `cl:deck` by the directed-word comparison. It explicitly concludes on the images of generators in the perfect closure. I checked its application in TR-05 and in the use of `cl:removefib` on red corrections, which include specified lifted retracts. This clarification is also recorded as CLN50 by the author.

In the directed construction, the component labels on each geometric term form a torsor for $H^1(M,\partial M)$. An equivariant map of torsors for this same group is bijective. A label on the source of a block word thus determines the labels along the word including transport cones. In a cone, either summand determines the transported label on the other, so the cone differential and the step removing a contraction letter preserve the outgoing label. The composition of words adds the displacements after translating the second word. This verifies the asserted natural direct sum on generators at the level needed here. The iteration rule in `10-cloud-calc.tex` 1355–1538 uses initial-vertex string resolutions with repetitions. Prepending an initial object supplied by the comma arrow compares to its singleton and to the original string by face deletion. On the varying parameter diagrams the transported vertical prefix is likewise retained in the deletion, so this comparison preserves the torsor bijections.

For **specified lifted** perfect objects $x,y$ there is a natural map
$$
 \bigoplus_{\lambda}
     \operatorname{Hom}_{\rm lifted}(x,y+\lambda)
 \longrightarrow
     \operatorname{Hom}_{\rm unlifted}(\operatorname{For}x,\operatorname{For}y)
$$
by forgetting the lift and identifying the underlying translated target. It is an equivalence on generators by the directed-word proof. Fix one generator in the first variable. Both sides are exact in the second variable and direct sums over the deck group commute with finite sums, shifts, cones and retracts. Thus the equivalence holds for every specified lifted perfect second input. Repeat in the first variable using contravariant exactness. In particular a projector already preserving the lifts can be split and the comparison restricted to that summand. The red-network objects used here are built with the prescribed lift and disk projectors. The charge projectors preserve the lift by the sweep displacement computation. No arbitrary unlifted projector is assumed to lift. All these comparisons take place before closing a three-face or on subpieces of nonempty boundary. On $Y$ itself TR-17 still uses the actual loop argument. This settles the scope question without an additional hypothesis.

**Consumer.** The two lines at `g21/front.tex` 183–219 agree with TR-20. The lower arrows are injections of vector spaces. In particular no ring structure on the full coefficient $N^+$ needs to be established there. The whole polynomial span $k[\tau]$ is covered because the evaluation test in TR-13 treats every finite polynomial, the insertion statement in TR-14 covers its powers and TR-18 uses the identical sign test with arbitrary zeroth polygon powers. For the target, only $1,\tau$ are needed. The input to `g16/assembly.tex` 366–425 is a connected oriented punctured presentation with three-sphere boundary failing the dimension-one test. The puncture of TR-20 has precisely that boundary, a finite product-and-paste presentation, and two independent $(0,0)$ classes at the specified empty trivial lift. Capping by a ball restores the given manifold. This verifies the input to the triangulation comparison. It does not by itself establish the other independent geometric certificates of `main:formula`.

