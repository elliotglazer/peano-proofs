# 308. Finite Smith–Toda complexes in arithmetic

## Result and relation to the draft

I use the attaching-map certificate of [the December 11 candidate, version 5, §1.1](Smith-Toda-ACA0-candidate.md) (V below). I checked the copy at commit 0bb3bc4a9f against the specified SHA-256, `cba7dbd3d3419096e13be19cb8c59000681ad8e597e4ba4ab8fba66b93ede392`. The topological source is [*Finite Smith–Toda Complexes at Varying Primes*](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Finite-Smith-Toda-Complexes-at-Varying-Primes-September-23-2026/build) (ST). The present note proposes an informal proof in $\mathsf{ACA}_0$ and hence, for the arithmetic conclusion, PA. It revises the argument of V. I include the details of the comparisons on which the proof depends. The argument remains subject to mathematical review. There is no proof assistant run for the uniform theorem.

For $p$ odd prime put $d_j=2(p^j-1)$ and $m_j=p^j-1$. Write $V(n,p,c)$ for the following finite test. The letter $c$ includes all the computational witnesses described in §1.

1. Start with $Y_0=S$, $Y_1=S/p$, and attach, for $1\le j\le n$,
   $$
    Y_{j+1}=\operatorname{cofib}(\mu_j:\Sigma^{d_j}Y_j\to Y_j).
   $$
   Use integral finite stable representatives and the actual cones. Write $u_j:S\to Y_j$ for the bottom inclusions.
2. Give integral $a_j:S^{d_j}\to MU$ on finite complex Thom carriers, with normal Newton number $N_{m_j}(a_j)$ divisible by $p$ but not $p^2$.
3. Give integers $A_j,B_j,C_j$ prime to $p$ and integral finite stable nullhomotopies of
   $$
    C_j\big(B_j(\eta_{MU}\wedge 1)\mu_j\Sigma^{d_j}u_j
                  - A_j(a_j\wedge u_j)\big)
       \colon S^{d_j}\longrightarrow MU\wedge Y_j .
   \tag{1}
   $$

The conclusion, including its quantifier order, is
$$
 \forall n\ \exists P\ \forall p>P\
 \big(p\text{ odd prime}\ \Rightarrow\ \exists c\ V(n,p,c)\big).
\tag{2}
$$
In particular $\forall n\ \exists (p,c)\ V(n,p,c)$ with $p$ odd prime. The proof gives no useful numerical prime cutoff. In the ordinary topological interpretation, apply the multiplicative $p$-typical projection to $BP$. The Newton number condition says that $a_j$ has unit indecomposable coefficient at degree $d_j$. In that degree the projection takes the corresponding generator to a unit times $v_j$ modulo the lower generators, as also follows from the coefficient of the $p$-series in §5. Every positive decomposable there vanishes modulo $(p,v_1,\ldots,v_{j-1})$. By (1) and module linearity the next map on $BP$-homology multiplies by this unit times $v_j$. Regularity and the cofiber sequence give the next cyclic quotient. The bottom unit gives the quotient coaction since it gives the quotient map and is a comodule map. This is the usual interpretation of a certificate in ST. No infinite comodule is an input to (2).

The proof has three main parts. First we construct a countable calculation with **programs** of maps at varying primes. Exactness in that calculation requires relative lifting for programs, particularly at the free contractible group space. Second we form a rational multiplicative operation which retains its original value on represented classes. The increasing prime makes a connectivity calculation for symmetric groups give a vanishing statement about this operation. Third we use a finite diagram to divide the operation by exactly one Euler class where needed. Its effect on complex cobordism is detected on a finite lens space.

Several choices differ from V. The degree-zero scalar algebra can be kept in chain complexes. This avoids a change of scalars in the middle of the power comparison. Free algebra generators are lifted one at a time, including the enlargement for cobordism. The two lifts can be done consecutively with an explicit larger cube. All comparisons of powers before inversion use classes at an actual positive free level.

### How the power reaches the detector

The following checks locate where information could be lost. In particular an equality in the localization of (14) cannot on its own give (38).

| Passage | Information carried forward |
| --- | --- |
| (12)–(14) | A whole permuted positive pair acts by evaluation before inversion. The diagonal of its parameter sphere instead inserts the Euler class. Keep the empty-corner representative $\mathcal P$ for each actual point class. |
| (16a)–(20) | On the varying sphere the norm is tested by one ordinary map (16b). The specified null on $J_4$ restricts to the one on $J_2$. This retains the reduction from two Euler factors to one together with the ordinary coefficient action. |
| (23)–(29) | Closed generators in the enlarged algebra use zero attaching maps, with specified representatives. In (24) keep the path as well as the two endpoint classes when passing to a cone. Vanishing in (29) is for each fixed index on a tail depending on that index. |
| (30)–(38) | The finite cube lift gives (36) in a target before inversion. The injection in (33) brings its image down to the two-step target, giving (38) after evaluation. |
| (39)–(44) | The opposite Thom corrections in (41) cancel on the same positive representative. One join kills the collected error in (43). The injection in (44) cancels the remaining Euler factor only after reduction to the first layer. |

The resulting identity on one bottom sphere determines the map on the entire cyclic cobordism module at that prime. This is the point where the uniform conclusion stops depending on a homology test degree.

## 1. Numerical convention and the final verifier

Codes of finite pointed simplicial sets, finite triangulations with indicated subcomplexes, maps on subdivisions, mapping cylinders, cones, suspensions, pinch maps, and simplicial homotopies have finite consistency checks. A stable map is a map after some common suspension, and stable equality is a homotopy after further suspension. Include the suspension counts and subdivision and homotopy data. Use even suspension shifts if convenient, suspending once more in odd parity. Multiple cones in the definition are made in succession with the specified comparison maps on the old diagrams. All identities needed by (1) are finite stable identities.

Here is one precise convention allowing Thom carriers. Use ordered finite ambient complex coordinate sets, Hermitian projection matrices of the specified rank, the disk and sphere of the image, and the disk modulo sphere. Use the semialgebraic compact models and polyhedral comparisons in §5. A comparison to a finite polyhedron includes both maps and both homotopies. Graph codes have coefficients in the real algebraic numbers. The tests for being single-valued, continuous, pointed, and for all the required endpoint and restriction identities are first-order formulas in an ordered field. Include finite elimination traces. For a composite of a graph map with polyhedral comparisons, include a simplicial approximation with its carrier or a homotopy to it. Use the same convention for pairs. No decision about an unspecified homotopy is part of acceptance.

Use integral normalized cochains. On the Thom pair verify a degree-$2r$ relative cocycle $U$ by evaluation **equal to $+1$** on one positively oriented complex fiber of the rank-$r$ bundle. Include the Thom projection on the disk. On the full flag bundle of the tautological bundle check the pullback of a cocycle $s_m$ from the Grassmannian by a coboundary to $\sum_i c_1(L_i)^m$. Each line is classified by its finite projective map, with a fixed signed value of absolute value one required on a projective line. All comparison maps used for these evaluations are included, with their commutations up to homotopy. Evaluate $U\smile s_m$ on the input sphere after the Thom representative with the corresponding suspensions. More explicitly the cup product is on the disk relative to its sphere, using pullback of $s_m$ to the disk. Its class on the quotient is transported along the pair comparison. Verify integer divisibility of the resulting value. The Thom and flag calculations below prove uniqueness. These rules also allow arbitrary high finite carriers by recording the stabilization maps and their coordinate isometries.

One can parse the certificate as a list of operations on earlier objects where every row carries its finite comparison data. Reject invalid indices or dimensions, missing paths, nonmatching cones or units, and failed finite checks. Use full traces for searches, in particular for ordered-field elimination. The elementary step relation on the finite strings is primitive recursive, and the verifier only runs through supplied strings and finite tables. This specifies a primitive-recursive test even if an implementation of one of the underlying searches has no prior primitive-recursive time bound. Existence of all these traces is part of the proof.

## 2. Calculus before taking germs

The following local details specify the weak theory needed for the topology. The comparison with ordinary symmetric spectra can be based on [Mandell–May–Schwede–Shipley, especially Propositions 8.8 and 14.4](https://homepages.math.uic.edu/~bshipley/MMSS.pdf). Here the suspension coordinate is $K=S^1\wedge S^1$, all stabilizations have even degree, and local degree tests can be included. I give the verification with the arithmetic and program conventions since an existence assertion about all maps from a countable object would be insufficient.

### 2.1 Presentations and lifting

A diagram at one prime is given by ordinary algorithms with input $p$, an object index and a finite simplex label. Valid labels may include a computation producing the simplex. Two such labels for the same simplex are identified by **decidable** equality on valid labels. Faces, degeneracies, actions, structure maps and all required typing and equality rules are uniform on finite tuples. One can enumerate a carrier using computation traces and use the first occurrence of a simplex up to the given occurrence for its canonical label. Products of finitely many carriers, subobjects given by decidable equations, finite cotensors, and sums with disjoint tags have this convention. A map program is total on valid labels, respects equality, and satisfies the listed naturality equations. Parameters from a finite simplicial set are allowed. When calling subprograms, require totality only on the stated domains. One fixed first-order formula on computation histories describes all these requirements, with the diagram recipe and list of operations supplied as numbers. In particular it does not quantify over programs for truth of successively more complicated sentences.

A symmetric $K$-spectrum is a sequence indexed by finite sets, equivariant for bijections, with an associative unital map adjoining a complementary set of $K$ factors. Free objects $F_AU$ have one copy of $K^{L-iA}\wedge U$ at level $L$ for every injection $i:A\hookrightarrow L$. The following formulas follow by extending along suspension slots:
$$
 F_AU\wedge F_BW=F_{A\sqcup B}(U\wedge W),\qquad
 (X\wedge F_AU)(L)=\bigvee_{i:A\hookrightarrow L} X(L-iA)\wedge U .
\tag{3}
$$
In the second, move every spare suspension coordinate to $X$. The inverse uses the displayed complement as the $X$ coordinate. The same normal form works for a semi-free cell with a finite group of internal symmetries of $A$ acting also on its label, by choosing one representative per orbit of injections. The action on the injections is free, whether or not it is free on the labels.

Use as projective cells free-level simplicial boundaries, and for level fibrancy use free-level horns. Add the local tests consisting of the inclusions into mapping cylinders of
$$
 F_{A\sqcup1}K\longrightarrow F_A S^0
$$
and degree maps prime to $p$ on free-level spheres. For degree maps take finite subdivisions and include the subdivision comparisons, so both ends are finite cell objects. For ordinary integral stable equivalence omit the degree tests. Include pushout-products of the cylinder inclusions with the simplicial boundaries. Call this latter whole set, with the horns, the filling tests. The positive variants take $A\ne\varnothing$ at the free levels. A local spectrum has Kan levels, structure adjoints which are weak equivalences and, when required, prime-to-$p$ degree equivalences. Indeed mapping the cylinder inclusions into Kan levels gives fibrations of mapping spaces, and the boundary tests make them trivial fibrations. Conversely the displayed conditions imply these lifts. Degree tests on suspended spheres see all homotopy groups by the structure adjoints, including components by going up suspension levels. The same statements apply at the positive levels for a positive local spectrum.

The projective approximation $QX\to X$ attaches cells to factor $0\to X$ by the boundary tests, and the local replacement $X\to R X$ attaches the filling tests to factor the terminal map. In both cases iterate over the integers. Each square uses just finite tuples by free adjunction and factors at a finite stage. Attach all such squares using their canonical tuples as tags. A label in a pushout along a boundary is an old simplex or a new simplex off the old boundary. A face reaching the boundary evaluates the attaching map. Cylinders and finite products of cells are handled by their finite lists of new nondegenerate simplices on free generators. No equality of two infinite maps is used to label a cell. The constructions are functorial, with the map on a new cell induced by the image square. If simplicial parameters are needed, the enriched version attaches the target of a test tensored with the simplicial set of squares along the source tensored with that set. Its filtration by parameter simplices gives the same relative cells using pushout-products. Equivalently for homotopies one can keep cylinders and use both endpoint maps.

The following **program lifting rule** will be used throughout. Across a free cellular domain, a relative lift against a levelwise trivial fibration can be computed by extending a cell at a time and searching the target enumeration for the first filler of the finite boundary problem. Across a cellular composite of filling tests the same applies to extension into a local target. Relative parameters use the test times a simplicial boundary, and the horn version uses the elementary decomposition of the prism by ordered shuffles. The rule also applies to maps between fibrant objects which are level equivalences by first taking the mapping-path fibration. Concretely, for $f:B\to C$ use $B\times_{C,\mathrm{ev}_0} C^{\Delta^1}\to C$ by the other endpoint. It is a trivial fibration when $f$ is a weak equivalence between Kan objects. The lift records its comparison path, and preassigned compatible boundaries are kept.

To implement the extension on a single input, expand the finitely many boundary dependencies recursively, using the same deterministic choices on repeated cells. In the successive-cell towers ranks are stage numbers followed by the position in a finite attachment. Products with a free group resolution use its simplex dimension and the old ranks, refining a product cell by its finite prism decomposition. Nested constructions concatenate finitely many such coordinates, using a new outer stage for an attachment to the preceding construction. In a relative computation into the fixed target, the target's face and equality algorithms are already total. They are not new extension problems of the same rank. The children in this dependency tree are the requests on the finitely many source faces needed for the specified square. Choices of target fillers do not add branches. Fix the recipe of the construction and the requested label before expanding, padding the finitely many kinds of rank tuples to the same length. The tree is finitely branching. An infinite tree would have a path by taking at each step the first child with arbitrarily long descendants, an arithmetic test. Along a path of descending fixed-length tuples the first coordinate eventually stabilizes at its minimum. Induction on the number of stabilized coordinates gives a contradiction, uniformly in the tuple length. Equivalently close a finite request under dependencies before processing it in order. The program uses only finite search. The infinite-path argument proves its termination, without supplying it an oracle.

### 2.1a Finite proofs of the level tests

Here is one proof of the level facts used in this calculus. A horn completion $JX$ adjoins all horn fillers in successive rounds. Use as weak equivalence the isomorphism test for the homotopy groups of $JX$, including components and all choices of base vertex. In this subsection $J$ denotes horn completion. Section 6 reuses the letter for a representation sphere. For Kan objects one can use based maps of $\Delta^n/\partial\Delta^n$ and simplicial homotopies relative to its basepoint. Keep the unbased tests for components. All homotopies may be finite strings of prisms.

The prism rule has a finite proof. For the inclusion
$$
 (\Lambda^n_k\times\Delta^m)\cup
 (\Delta^n\times\partial\Delta^m)\longrightarrow \Delta^n\times\Delta^m
$$
a new nondegenerate simplex is an increasing chain of pairs hitting all second coordinates and all first coordinates except possibly $k$. For $k>0$ let $b$ be the largest second coordinate at first coordinate $k-1$. Pair the chains by inserting or deleting $(k,b)$. This is comparable to all the other pairs, and $(k-1,b)$ preserves the second-coordinate requirement upon deletion. For the upper member of a pair, every other face either is old, has smaller $b$, or still contains the distinguished pair and has smaller dimension. Thus process by increasing $b$ and then increasing dimension, adjoining horns. For $k=0$ reverse the two coordinate orders in the chain description, still treating the smaller dimensions first for a fixed distinguished value. This also proves the prism rule with just one end given. Finite inclusions are composites of boundary cells, so restriction to a subcomplex in a Kan mapping space is a fibration. Mapping an extension of horns into a Kan target gives every relative boundary lift.

For a Kan fibration $p:E\to B$ between Kan objects which is an isomorphism on these tests, here is an explicit boundary-lifting argument. Surjectivity on components and lifting edges gives a lift at each vertex. For a boundary over a simplex contract that simplex to its initial vertex and lift the boundary track. After solving over the vertex use the prism rule to restore the original track. In the Kan fiber contract the restriction of the boundary to $\Lambda^n_0$ to a vertex $a$ and extend that deformation over the boundary. This horn is a cone with vertex zero. It now suffices to fill a boundary with all faces constant at $a$ except the zeroth face $\gamma$. For $n=1$ that face is a vertex. Injectivity on $\pi_{n-1}$, with the component interpretation at $n=1$, shows that $\gamma$ is null in $E$. Deforming this one face to the constant map and using the prism rule gives an $n$-simplex $\sigma$ in $E$ with the required faces. Its projection is a based $n$-sphere. By surjectivity on $\pi_n$ take an $n$-simplex $\tau$ with constant boundary at $a$ representing a lift of that sphere class. Lift the comparison path relative to the boundary to arrange $p\tau=p\sigma$ literally. Now fill the horn over $s_1p\sigma$ with faces $d_1=\sigma,d_2=\tau$ and all faces of indices $\ge3$ constant. The missing zeroth face is the required filler in the fiber. Restore the boundary homotopies as above.

Thus a weak equivalence of Kan objects has the relative mapping-path lifts used in §2.1. A map with all boundary lifts over **any** target has a section and a homotopy from the composite to the identity by the same boundary lifts on the cylinder. In particular it is a weak equivalence. For the latter assertion one may extend the two maps across horn completions and extend the homotopy relative to its ends using the horn times boundary rule. This also proves homotopy invariance for maps of non-Kan inputs. Horn extensions give equivalences by the same argument, since restriction into a Kan object admits all boundary lifts. In detail, two extensions into a Kan object agreeing on the old part are homotopic relative to it. Applying this first to the completed sources and then to the completed targets gives inverse homotopies on the completions.

Equivalently a map is a weak equivalence if it induces equivalences of maps into Kan objects. Extend over both horn completions and use the mapping-path inverse there. For the converse testing on the two completions supplies the two inverse equations. In particular gluing along a monomorphism preserves objectwise equivalences of pushout diagrams, since the mapping test becomes a pullback of Kan spaces with one restriction a fibration. For this last pullback fact use the exact homotopy sequence of a Kan fibration. On a based simplex the connecting class is obtained by lifting with constant faces on the zeroth horn and taking the missing face. Independence follows by lifting the comparison prism with those faces prescribed. The three exactness tests follow by lifting a null in the base, filling a fiber class null in the total space and projecting the filling, or deforming a null missing face to the constant face in the fiber. At components two points of a fiber are joined in the total space exactly when transport by a base loop joins their fiber components, by path and homotopy lifting. These tests give equivalence on corresponding fibers from equivalences on totals and bases, and then equivalence on the pullbacks by the same sequences over the new bases. This argument also gives invariance under smashing with a simplicial label, using a Kan cotensor for the mapping test.

The arguments for level tests only require finite relative problems. With arbitrary countable labels one can restrict to the two actual horn completions in the inverse test. If a plain monomorphism is used without a given enumeration of its complement, that complement for the ordinary argument is an arithmetic set, formed simultaneously for the given numerical presentations. More explicitly for a gluing diagram take the two completed pushouts as targets and use maps given by programs in one auxiliary oracle for the labels and the relative cells in this diagram. The horn, prism and inverse constructions above are searches in this same oracle on each finite request. A simplex of a mapping test is then a numerical index, with its validity and equality on the domain expressed by arithmetic predicates. The fiber arguments use prescribed compatible inputs, so no decision procedure for equality of total programs enters the searches. This proves the ordinary weak equivalence of the pushouts. Actual primewise program lifts use the explicitly tagged cells, where the relative data are already available without an oracle. An arbitrary enumerable subobject need not have an effectively decidable complement.

### 2.2 Stable equivalences, comparison maps and finite supports

For definiteness use the arithmetic test for stable equivalence that $R Q f$ induces isomorphisms of homotopy groups at each level. These groups are represented by finite simplicial maps and paths. Here and below one can first take a functorial level Kan model. We record why the usual tests and exactness work for this definition.

For cellular sources, mapping into a local target sends an attachment of filling tests to a trivial fibration of mapping spaces, by the relative lifting rule. A level equivalence between cellular sources induces an equivalence of maps to level Kan targets. We give the argument to specify when the base of a fibration is Kan. A Kan fibration which is a weak equivalence has the boundary lifts even over an arbitrary base, as in [Kerodon, Proposition 3.3.7.6](https://kerodon.net/tag/00ZM), but the two factorizations below only need this assertion between Kan objects.

For a level equivalence between cellular sources, first give **both** sources level Kan replacements by free horn attachments. The attachment maps induce equivalences of mapping spaces into a level Kan target by the relative prism lifting rule. The replacements are still cellular, and the induced map between them is now a level equivalence of level Kan objects. The mapping-path fibration of §2.1 therefore admits the boundary lifts. Lift the identity of the target to obtain an inverse up to homotopy. Its composite on the source is homotopic to the identity by comparing the two lifts over the original map, using the relative cylinder. This gives the assertion on maps out, including finite parameters. The same argument compares maps out of the two projective approximations when the original inputs are level equivalent.

A projective approximation is a level trivial fibration. It follows that testing maps out of the cellular approximations into local objects is equivalent to the stated arithmetic test. For the forward implication extend over the local replacements, then use the two local replacements themselves as test targets to obtain inverse homotopies. In the other direction use level comparison of the local replacements. The argument works also for weak equivalence of mapping spaces by including finite parameters, or mapping into local cotensors.

To treat noncellular inputs one must justify derived invariance independently of the chosen enriched stage. The simplicial set of maps from a finite cellular source into an arbitrary input need not preserve level equivalences of inputs. For an attachment to $X$ pull the attaching maps back across $QX\to X$ by the free domain lifts. In an enriched attachment take the relative cells of the parameter filtration. Make the same pushouts upstairs.

In the comparison of a succession of attachments with cellular sources upstairs, keep the cellular object obtained so far. After a pushout the comparison from the new cellular object to the new target is a level equivalence by gluing. Factor this comparison by **free boundary attachments** followed by a map with the level boundary lifting property. The second map is a level trivial fibration by construction, and the first map is therefore a level equivalence by two-out-of-three. Both objects of the first map are cellular, so it is a stable equivalence by the preceding mapping test. Use the second map for lifting the next attaching data. Upstairs we have interspersed cellular filling steps with cellular level equivalences which are monomorphisms. The map to their union is a stable equivalence. Indeed $Q,R$ and level horn replacement on increasing unions are computed on finite requests, since all the tests have finite sets of free generators and relations. Each sphere or path in a resulting homotopy group occurs at a finite stage. The final comparison to the target is a level equivalence by the same finite-support argument. This proves stable invariance under relative filling extensions with arbitrary initial object. In particular a functorial local replacement preserves stable equivalences by naturality and two-out-of-three. The argument makes no assertion of levelwise invariance of an individual stage of the local replacement on arbitrary inputs.

For a map between local targets, a stable equivalence is a level equivalence. Indeed test the cellular approximations of the sphere shifts, using $F_A S^i$ at all levels and all $i\ge0$. For positive local targets the same conclusion holds in positive levels. To see the positive comparison directly, the shift
$$
 (T_1 Z)(A)=\operatorname{Map}_*(K,Z(A\sqcup1))
$$
is ordinary local for positive local $Z$, and $Z\to T_1 Z$ is a positive level equivalence. A positive level equivalence is stable. For the last assertion the naive stable groups of the cofinal tail suffice, as verified just below. The mapping-path rule at positive levels now supplies actual representatives and relative paths into $Z$ from positive projective sources. In particular the auxiliary $T_1$ need not be multiplicative.

For clarity about the one-way use of naive stable groups, take the telescope of the iterates $T_1^r$ of the shift on level Kan objects, with transitions $T_1^r(\lambda^*)$, where $\lambda^*$ is precomposition by $F_1K\to S$. Its level $A$ has the groups of the sequential stabilization of the original levels $A\sqcup [r]$, shifted by $2|A|$, by free adjunction. Use the appended-slot order for the transitions. For any local $E$ the map into its telescope is a level equivalence. Consequently testing $X\to Y$ against $E$ is a retract of testing the map of these telescopes against the telescope of $E$. In one direction apply the telescope functor to representatives of level-derived maps, in the other precompose by the natural inclusion and invert the level equivalence on the target. These operations respect homotopies by functoriality and invariance under level equivalences. Thus a naive stable group isomorphism is a stable equivalence. This is the argument of the cited Proposition 8.8. It asserts no converse for general symmetric spectra.

For a suspension spectrum, the ordinary Eilenberg–Mac Lane models below, and the complex Thom spectrum, slot permutations act trivially on the relevant groups by even permutations of real dimensions or paths of complex unitaries. For these objects the adjoints of the telescope are level equivalences since on groups they are the cofinal shifts up to those permutations. Thus ordinary stable maps from spheres are computed by finite suspensions in these cases. One can equivalently use the telescope of roofs
$$
 F_r(E_r)\ \longleftarrow\ F_{r+1}(K\wedge E_r)\
                  \longrightarrow F_{r+1}(E_{r+1}).
\tag{3a}
$$
The left leg is a stabilization equivalence, so a finite initial homotopy colimit has the stable groups of its last term.

For the three indicated inputs let $T^\infty E$ denote the telescope of the shift adjoints on level Kan models. At level $A$ its $\pi_j$ is the direct limit of $\pi_{j+2r} E_{A\sqcup[r]}$. A structure adjoint on the telescope compares two ways of appending a slot, differing by moving the new slot through the appended slots and permuting the even sphere coordinates. The specified permutations act trivially on these homotopy groups. Thus the comparison is the cofinal tail isomorphism. The natural map $E\to T^\infty E$ induces the identity on the naive stable groups in these coordinates. By the one-way implication just proved it is a stable equivalence, and level Kan replacement of $T^\infty E$ is an ordinary local model before prime localization. This first computes the stable groups by the naive ones. To verify (3a) as well, any stable sphere map in the term $F_r E_r$ is represented by a map into $K^u\wedge E_r$ at some larger level $r+u$, by the suspension-spectrum calculation and the free shift. Under the next $u$ roofs this is precisely its composite to $E_{r+u}$, up to the slot identification. If it dies in the naive limit, that representative dies after finitely many more roofs. Every naive representative occurs in the corresponding term. This proves the assertion about the homotopy colimit by the stable group test and finite supports.

For $p$-localization, telescope multiplications by all positive integers prime to $p$, taking each cofinally often. On every finite source the groups become the ordinary fractions. The telescope is local after ordinary stable replacement by the degree test, and its map is a local equivalence by mapping the cylinders into a local target (successively lift along the equivalences of mapping spaces). In particular a local null of an integral finite-source map can be cleared by one prime-to-$p$ integer.

The tensor and exactness checks are useful for the rest of the proof. Tensoring a free local test with a free cell just shifts its free index and tensors by the label. Pushout-product with a boundary is one of the included tests or a finite composite, by the prism decomposition. Therefore smashing a filling extension with a projective cell object is a stable equivalence. For a stable equivalence of projective cellular objects compare their local replacements, which are still cellular, and now use a level equivalence between the latter. Smashing a level equivalence with a flat cell object preserves level equivalence by (3), also for semi-free supports, cell gluing and finite support at unions. Here flat cell objects are made from the free and semi-free monomorphism cells in (3) and their retracts. This proves stable monoidality for projective inputs. For a flat factor and arbitrary map replace the two ends by level projective approximations, using the level assertion just proved. Then also replace the flat factor by a projective approximation, now using projectivity of the ends for the level comparison. This proves the flat assertion without assuming a model theorem for commutative algebras.

Since $F_1 S^0\wedge K\to S$ is invertible, suspension is invertible. Stable cofibers are mapping cones on cellular representatives. On arrows the cofiber rotation $(X\to Y)\mapsto(Y\to C_f)$ is left adjoint in derived mapping spaces to the corresponding fiber rotation. Both mapping descriptions specify the square and its nullhomotopy, as seen by writing out the cylinder and path pullback. Three cofiber rotations give suspension of the original arrow up to sign by cone pasting. Thus rotation is an equivalence, with fiber rotation its inverse. This proves stable fiber–cofiber exactness and the long exact sequences, including for mapping spectra. Smashing with a flat object is exact by its action on the cone.

These arguments on test maps may be carried out with ordinary coded maps and paths first. Every use on *program* mapping spaces is justified as follows. Use cellular sources, local targets and actual replacement maps. Lifts and comparisons involving an extension of filling tests or a level trivial fibration are given by §2.1. For comparisons of cellular sources inducing a stable equivalence, pass to cellular local replacements. A level equivalence between cellular Kan objects has a program homotopy inverse by the mapping-path rule, applied also relative to both ends for the inverse homotopies. For local targets a level equivalence is handled by that same rule. Thus the maps of spaces of programs are weak equivalences with all finite relative parameters. For a cofiber use a strict cylinder square, and for fiber use a path pullback. A map to the pullback is exactly two programs with a comparison path program. This proves the required exactness on the program groups. In particular there is no inference that every map of countable spaces is computable.

All the replacements used to test a group commute with increasing unions on finite requests. Indeed a finite tuple in the output has a finite dependency tree, and the tests have finite free domains. This also proves that stable groups commute with the cellular telescopes used here. A stable map or comparison on a finite source uses a finite part, even when the target replacement is unbounded. A finite spectrum built by attaching stable cells is representable after a common suspension by attaching ordinary finite cones. For a sphere source and finite suspension target this follows from the preceding telescope calculation. For finite source cells, use the two cofiber exact sequences, in the finite suspension calculus and the above stable calculus, and induction on the source. The finite suspension calculus is exact by suspension and the elementary cone sequence for maps out of the attachment. This proves the comparison including homotopies. A finite list of maps and homotopies can be moved to one stage by taking successive maxima.

### 2.3 Positive algebras, modules and indexing diagrams

The color systems needed are products of the following. A slot index uses finite sets and injections under disjoint union. A weight is a vector of integers with only identity morphisms. A descending filtration has an arrow $s\to r$ for $s\ge r$, with addition as product. Use all integer orders for the representable steps, extending the inputs constantly at orders $\le0$ where appropriate. A free diagram at a color means the representable tensored with the free cell. Day convolution against a free diagram has the same complement formula as (3) in the slot indices, and takes the residual **difference** in weight and filtration. Indeed move the representable coordinate to its generator, then the other coordinate to the complement using the residual arrow. This also proves the universal property on maps. In particular a map of degree $\gamma$ out of a free generator is specified at just its generating color, even for an infinite diagram.

For a positive free commutative algebra attachment over $R$, each new label is an unordered family of disjoint ordered nonempty spectral supports with their new labels, the corresponding disjoint diagram slots, and an $R$ coefficient on the complement at the residual weight and order. A boundary face evaluates any old label by its attaching map into the residual coefficient. Repeating reduces the number of new labels and has a unique outcome by commutativity. These formulas give the pushout by the universal property, with decidable equality by finite support matching. A finite composite of positive free cells is formed by the same rule, with its internal stages. For modules use one free atom and a coefficient. The module filtration is cellular over the coefficient algebra. Module replacements against the free tests are obtained by the same adjunction.

For a relative positive finite free-cell inclusion $i:U\to W$, filter the algebra pushout by the number $l$ of $W$ entries. The relative quotient at $l\ge1$ is
$$
 R\wedge (W/U)^{\wedge l}/\Sigma_l .
\tag{4}
$$
Indeed the union of faces where an input belongs to $U$ maps to the preceding part, compatibly on intersections by multiplication. The relative attaching inclusions are monomorphisms with the described support filtration.

In a fixed spectral slot $L$, a nonbase relative term with $l$ positive new factors has $l$ disjoint nonempty subsets of $L$, so $l\le |L|$. The unit or old coefficient may have empty support and is excluded from this count. In an ordered term, a block permutation fixing the term must fix each of these subsets, hence is the identity. After dividing out the permutation, filter by the relative free cells and use the remaining finite stabilizer of the total support, acting on the cell label. This is the semi-free normal form of (3). On injections of the total support the stabilizer acts freely by precomposition. Choosing one injection per orbit expresses smash with an arbitrary level map as the ordinary level comparison on the complementary coefficient and label, followed by the cellular gluing. The same normal forms work with extra diagram slots and the residual order. In the acyclicity calculation use the entire quotient $W/U$, since individual relative cells need not be null. The comparison with homotopy orbits uses the free action on the ordered labels before the quotient. Thus it has no factor requiring $l!$ to be a unit.

If $i$ is a filling test, $W/U$ is stable zero. Its powers and homotopy orbits are stable zero by monoidality, the bar filtration and finite support. Hence the whole attachment induces a stable equivalence at every diagram color by (4). Starting with the unit, free boundary resolution gives a flat algebra with a positive level trivial fibration to any specified ring input. Free filling extensions then make the result positive local without changing the stable types. This works under a fixed flat base by the same calculation. For modules, the acyclic comparison is just smash of the quotient with the flat coefficient. If relative modules change coefficient along a weak equivalence, use free cell resolutions and the two-sided bar for tensor. On a free shifted cell the comparison is the original equivalence at the residual color, and cell induction proves it for the needed module extensions. These constructions never require a decision procedure for arbitrary tensor coequalizers.

For a flat coefficient $A$ use cells $A\wedge F_B U$ for $A$-modules and their diagram versions. Lifts on such a cell are lifts on $F_B U$ against the underlying target, by adjunction. For a free-cell tower require positivity of the new free spectral supports in the positive version. The same holds for a cell of a free group resolution after untwisting its orbit. If $X\to Y$ is a stable equivalence between such positive cellular modules, make the two positive local module replacements by the free filling cells. These attach by underlying stable equivalences by flatness, and the resulting comparison is an equivalence on positive levels. Its positive mapping-path factorization admits the module program lifts just described. Extension over the free filling cells into a positive local module now gives the equivalence on program mapping spaces, with all finite relative parameters. This argument also works for the free group resolutions. It applies even if an underlying *algebra* has only semi-free cells. No lift on an arbitrary orbit of a semi-free cell is required.

There is a version for scalar localization, also used in the chromatic Smith argument (#314). Let $M$ be a flat positive algebra and add the tests for inversion of specified homogeneous scalars, i.e. mapping cylinders for their multiplication maps between shifted free modules and the relative simplicial boundary tests. The same calculation of **relative** free cells works over $M$. In a product of $j$ newly adjoined factors over $M$, move the $M$ coefficients into the residual coefficient by the balanced relation. Each new factor has its own nonempty spectral support, so counting the factors gives (4) with $\wedge_M$ in place of smash and the arity action free away from the basepoint on each quotient before dividing. Tensoring with the module telescope of the scalar denominators commutes with the successive cofibers and the orbit bar by the free-cell calculation. The localized quotient of a scalar test is zero since its scalar acts invertibly there. Hence each localized positive-arity term vanishes. This proves the required invariance after scalar localization without a prior assumption of a commutative algebra model for that localization.

For actual equivariant diagrams use naive finite group actions, with the underlying tests. In forming free cell attachments to replace such a diagram give generating cells a free group tag. For commutative ring diagrams the resulting underlying attachments use the entire orbit of cells, and the positive proof above still applies. For a cellular domain $W$ with action, $EG_+\wedge W$ has a free equivariant cellular presentation whenever the underlying $W$ has free spectral cells, as in all our mapping tests. On each free $EG$ cell untwist the action by its first group coordinate; use the product filtration, with the $EG$ boundary processed first. The same argument works with extra subgroup actions on the source by restriction and the free resolution. It is sufficient that the underlying presentation is cellular, since a free orbit times it is obtained by ordinary induction. This explains explicitly why the mapping-path rule is available for the free resolution even though it has infinitely many cells. We do not use decidable equality of total programs out of $EG$ at an individual prime.

## 3. Connectivity, homology and fixed stems

Use $R=\mathbb Z,\mathbb Z_{(p)}$ or $\mathbb Q$ as appropriate. A spectrum is $b$-connective if stable groups vanish below $b$. For ordinary chains at slot $A$ take reduced normalized chains shifted by $-2|A|$. On injections insert the fundamental chain of $K$ by shuffle followed by the structure maps. Reordering the even orientations has sign one, so this is a literal diagram. Form its simplicial replacement (strings of composable arrows with initial coefficient), with direct-sum totalization. For $F_AU$ the map from the representable tensored with $\widetilde C_*(U)[-2|A|]$ is an objectwise quasi-isomorphism by the complement sphere orientations. The bar of the representable contracts at the identity by an extra degeneracy, giving the expected chains of each free cell.

The construction preserves level equivalences by finite bar-length filtration and union. To compute from the **homology** of a diagram unbounded below first use good lower truncations (cycles at the bottom), then take the union as the lower bound decreases. This works with direct sums on the diagonals. Chains are exact on cellular cofibrations by levelwise relative chains and the calculation on free cells takes filling tests to quasi-isomorphisms for the corresponding $R$. This proves stable invariance via §2. The map from stable homotopy is given by the oriented sphere chain. Its compatibility on a cone with the connecting map is the boundary of that chain. The external product is shuffle with block addition. Its Künneth comparison follows on free cells and then on cellular inputs by exactness and unions, using free chain modules or field coefficients.

The sphere has no negative groups and degree gives $\pi_0 S=\mathbb Z$ by simplicial approximation and collapsing outside a ball in a target top simplex about a regular point with signed inverse balls. For a $b$-connective spectrum construct a comparison using cells in degrees $\ge b$. Into a local model enumerate all represented spheres in those degrees and successively kill all kernel representatives with actual nullhomotopies into the target. Use local replacements and extend along their filling cells between steps. The resulting map is an isomorphism on stable groups by finite supports. This is also a program construction for effective inputs. The representatives and nulls are enumerated, and §2 supplies the extensions. In degree $b$ the bottom cells give the degree generators and the next cells impose the same relations in homotopy and ordinary homology. Higher cells have no effect there. This proves the first stable Hurewicz isomorphism and by number induction the inference from homology vanishing to connectivity on bounded-below spectra. It also shows that smash adds connectivity bounds.

For the prime bound and finite generation model $K(R,s)$ by the reduced free simplicial $R$-module $A_s=\widetilde R[(S^1)^{\wedge s}]$. Its Moore homology is $R$ in degree $s$ alone. Its additive bar is $A_{s+1}$ on the diagonal by the slots of the simplicial circle. Even levels give $HR$ with the sphere unit. These Eilenberg–Mac Lane spectra have the telescope comparison of §2 since permutations on the even orientation lines have degree one. The **ordinary** chains $C_s=N R[A_s]$ have strictly graded commutative shuffle Pontryagin product.

For $R=\mathbb Z_{(p)}$, $p$ odd, fix $D\ge0$ with $2+D<2p$. For $\mathbb Q$ take any $D$. Through degree $s+D$, homology of $C_s$, $s\ge1$, is exterior on the suspension class in degree $s$ for odd $s$, polynomial for even $s$. At $s=1$ use the line resolution of $\mathbb Z$ by its group ring with differential $t-1$ and telescope localization multiplications. Induct using the reduced bar. Map the proposed algebra to $C_s$ by the fundamental cycle. Odd square vanishes strictly since two is a unit. Set $N=s+D$. In length one the comparison is an isomorphism in homology through $N+1$. In length $k\ge2$ the tensor comparison cone has no homology through $N+k-1$ before shifting, since each other augmentation ideal starts in degree at least one. This follows by replacing one factor at a time and filtering by the remaining free degrees. After shifting the comparison is an isomorphism through at least $N+2$. Thus by the length sequences the bar comparison is an isomorphism through $N+1$, including injectivity at that endpoint. The bar of a polynomial generator gives an exterior generator by the two-term augmentation resolution. The bar of an exterior generator gives divided powers, and $x^k=k!\gamma_k$ by shuffle. Here $k\le1+D/(s+1)<p$ in the prime-local case. The multiplication comparison with the diagonal bar is the shuffle identity obtained by interleaving horizontal and vertical shuffles with their permutation signs. This proves the induction with the actual suspension generator.

For $2r>D$, in the shifted levels $2r$ only the unit remains in degrees $0,\ldots,D$. By (3a) the cofiber of $S_{(p)}\to H\mathbb Z_{(p)}$ is connective and has zero ordinary local homology through $D$. By first Hurewicz it has zero homotopy there. Take $D=d+1$ in the cofiber sequence to conclude
$$
 \pi_d S_{(p)}=0\quad(0<d<2p-3).
\tag{5}
$$
Over $\mathbb Q$ the same proof gives the rational equivalence of the sphere and $H\mathbb Q$. The rational homotopy-to-chain comparison is therefore an isomorphism in all integer degrees on every sphere shift. The calculation on free cells, exactness and union of the stages of a projective approximation prove it for every countable spectrum used below, even if unbounded below. This last comparison will be applied **after** taking germs.

For finite generation work integrally. The additive bar induction starting with $B\mathbb Z$ gives finitely generated ordinary homology in each degree of $A_s$. Indeed in a finite range a free nonnegative chain complex with this property has a finite free comparison through the desired degree. Hit generators by cycles and kill generators of the kernel by witnessed fillings in successive degrees through one degree higher. For a subgroup of $\mathbb Z^r$ presented by a fixed membership predicate, at coordinate $i$ impose zeros in all preceding coordinates in that **same** predicate. If some positive $i$th coordinate occurs take the least and one vector attaining it. Integer division and subtraction express every element in the resulting list of at most $r$ vectors. The index of the coordinate changes, while the predicate has fixed complexity. This works for the kernel subgroups of the finite approximants too. The finite approximants justify the same assertion on tensor layers, and only finitely many bar lengths occur.

In the same integral bar induction $\widetilde H_i(A_s;\mathbb Z)=0$ for $i<s$. Start at $s=1$. In passage from $s$ to $s+1$ the length-$k$ quotient for $k\ge1$ is compared by shuffle with the $k$-fold tensor of the reduced chains shifted up by $k$. Its homology vanishes below $ks+k$ by the integral tensor sequence on free nonnegative chains. Thus the least possible positive degree at the next level is $s+1$, completing the induction. The quotients of lengths at least two have zero homology below $2s+2$. The inclusion of length one therefore induces the homology suspension isomorphism in target degrees at most $2s$, by the length exact sequences and finite support. This proves degreewise finite generation of stable ordinary homology of $H\mathbb Z$. The fiber of $S\to H\mathbb Z$ is 1-connective with that same finiteness property. Induct on $d>0$ for the sphere groups. Kill groups of this fiber below $d$ by finite wedges of spheres in positive dimensions, from the bottom up. The lower groups at intermediate steps are finitely generated by the long exact sequences and induction on smaller sphere stems. At the end the degree-$d$ group is finitely generated by first Hurewicz. Work backwards through the finite sequence using the lower sphere stems for the kernel in degree $d$. This proves the assertion and extends to finite spectra. The induction asserts existence of a finite list and a spanning property on finite representatives. It does not select a sequence of lists by unbounded set recursion.

## 4. The rational calculation with programs

### 4.1 Two kinds of presentations

A prime-indexed object or simplex is represented by a **single numerical program** together with a cutoff, satisfying its defining requirements on all odd primes past the cutoff. Only numerical constants may be built into this program. Equality of simplices is equality on a tail of primes, on every input of the specified domain. We use the word germ for this equivalence. All conditions have fixed arithmetic complexity.

A carrier label includes a finite producing trace, and a request carries the slot, grade, operation number and finite input labels. On the original numerical programs there are primitive-recursive checks of traces for the universal interpreter. Include witnesses for the validity of the input labels. Totality of an operation on those labels says that for every legal numerical request there exists an output trace of the required kind. For an equation between two finite expressions evaluate both entire expression trees in the traces, including their equality comparison. A finite presentation may thus have arbitrary length, by quantifying universally over a row index and a request, then existentially over the finite traces. A tail equality adds an existential lower bound followed by the universal prime test. Locality is the same pattern on finite lifting squares. For the stable test on $RQf$ use the two statements that a represented target sphere has a preimage with a path, and that a represented null image with its path has a source null. The labels in these tests are again numerical labels with finite producing traces. The fixed table $S_*$ may be the disjoint union of the truth sets of these finitely many formulas with numerical inputs, formed once by arithmetic comprehension.

For the initial germ carriers, canonicalize a label by testing equivalent valid labels up to its own index with this table. To test degeneracy in a simplicial degree, try the finitely many proper degeneracy surjections, use a face section to recover each candidate preimage, then test the composite on the given label. The same procedure works on the diagonal bar. The same procedure applies when we form the bars and the initial normalized chain groups. Their label equalities are decidable in $S_*$. In particular the fixed predicate table is never used to decide a truth predicate for an induction in which it occurs.

For any of the finite free sources $W_p$ used for a weight, take at stabilization index $M$ the simplicial set of germs of maps
$$
 W_p\wedge F_M S^0\longrightarrow X_p
\tag{6}
$$
with finite simplicial parameters and positive local target. In the equivariant case insert $EG_+$ and take equivariant programs. In a module adjunction use the underlying target. The simplicial sets are countable relative to $S_*$. The faces of a finite horn and witnesses of the compatibilities have a common cutoff. Above it the program rule of §2 fills the horn, including on $EG$ by the free filtration. For $|M|>0$ this gives Kan levels, and the structure adjoints are weak equivalences by the same relative argument applied to the local adjoints, untwisted on free cells. A homotopy group element is thus represented by a program map with a fixed finite sphere parameter in sufficiently high stabilization, and equality is represented by a program homotopy. A finite shift, subdiagram, path comparison or inverse comparison uses the same description. For finite cofibers and paths the exactness of §2.2 passes to these groups by taking a common cutoff for each finite witness. A germ whose representatives vanish individually admits a germ null whenever there is a **uniform search** for the null on that tail. For finite sources this is search for a finite local simplicial path. For an infinite free resolution we only use the program lifts, equations and reductions proved below. Pointwise nullity on such a resolution by itself will not be used.

Multiplication by a fixed nonzero integer is invertible on the germ groups. For $p$ not dividing the integer use the local comparison with the degree map and the relative program rule. This works with group actions by applying the rule on the free resolution. Consequently the stable groups of (6) are rational. For the ordinary unit with no weight shift they are concentrated in degree zero by (5), since a fixed positive-stem null can be found by finite-source search and the negative groups vanish. The degree-zero ring is
$$
 D=\{\text{germs of ordinary programs with value in }\mathbb Z_{(p)}\},
 \qquad \varpi=[p].
$$
To recover the value of a representative search for a comparison to a degree divided by an integer prime to $p$. The telescope and finite-source comparison prove termination at each prime in the tail. The inverse construction uses the same search for local division. Clearly $\varpi$ is regular, and $D/\varpi$ is the ring of residue-program germs. A unit in this quotient lifts to a unit of $D$, by taking the least positive integer representatives on the tail certified by its inverse, and their reciprocals. We will not infer invertibility from mere nonvanishing of a germ.

After forming (6), rational chain and algebra constructions use a different convention. Finite rational words and **proofs of relations** are enumerated in $S_*$. In a kernel, cycle or pullback include proofs of the defining equalities. An equality after passing to homology includes a finite boundary witness. Tensor, sums, quotients, shifts, cones, polynomial differential forms on the interval, and bars all have finite words and finite relation proofs. To solve a lifting problem known to have a solution search this enumeration. When a free cell resolution on presented objects is used, index a generator by a witnessed term without testing that its equivalence class has no earlier representative. Duplicates can be killed by later witnessed kernel attachments. Thus taking homology, forming pullbacks and performing successive lifts do not require a new oracle at each step. An equality after a quotient comes with a finite derivation using the earlier relations. For a kernel use a word and a derivation that its image is zero. The quasi-isomorphism assertion is arithmetic relative to the fixed table and need not be decided by it on a later presentation. Any use of a basis in an exactness proof is only a proof of existence of the finite witness in this enumeration. **No map relative to $S_*$ is used as a primewise program.** Returning from the rational calculation always uses the representation of a homology class or a path difference by a numerical program of (6). Its index and a cutoff are numbers.

### 4.2 Multiplication and rectification

Apply the chain functor of §3 over $\mathbb Q$ to the germ spectra. Include any other finite-set axes by simplicial replacement, as specified below. Block products of the input mapping spaces give an action of the Barratt–Eccles operad on the resulting complexes. Here is a chain description. A permutation simplex $(\sigma_0,\ldots,\sigma_q)$ acts on $r$ strings of indices of length $q$ by taking their block sum at vertex $i$ in the order $\sigma_i$. Conjugate each block arrow by the two endpoint reorders. Use the product of the initial coefficients in the order $\sigma_0$. The first face uses exactly the first block arrow and reorders to $\sigma_1$. Interior faces cancel the intermediate reorders. Repetition of a vertex is a degeneracy, and substitution is ordered block substitution at each vertex. On chains use normalized shuffle in the parameter and string directions with total chain signs. Associativity and symmetry of shuffle and even orientation signs give the operad identities, before passing to homology.

For all algebra and module operations take the **diagonal** simplicial replacement in the finite-set and signed-word bar axes. Its $q$-simplices have strings of length $q$ in every axis. A permutation simplex uses precisely the same block order at each vertex of each axis. The internal normalized simplex chains of the coefficient have their own chain degree and total signs. Thus the block construction is an action of the simplicial permutation operad in the bar direction on simplicial chain complexes before its normalization. Relabeling an inserted complementary block preserves the even orientation chain literally by shuffle symmetry. This gives compatibility also for the face at the initial vertex. Applying normalized shuffle gives the action on total chains. A block-preserving inclusion of an axis, a constant empty axis, and the row and column maps in §6.3 all respect this formula. For computing homology only, compare diagonal and iterated bars by shuffle. On a finite collection of bidegrees this is the prism decomposition of the product of simplices, with inverse on homology given by the front-face and back-face sum. The standard homotopy can also be obtained on the universal pair of simplices by coning each previously obtained boundary error to their initial vertex and then using naturality. Degeneracies contribute a contractible subcomplex, by filtering by the first degeneracy and inserting its repetition. This proves the comparison first on nonnegative simplicial degrees, with a further bounded-below coefficient complex by total degree filtration, then by good truncations and direct unions. We need no assertion that a shuffle to an iterated bar equipped with a separate coproduct on permutation chains is a strict map of operad algebras.

We need strictly commutative differential graded algebras, homological differential of degree $-1$, together with maps and specified **chain** nulls. Here is a direct version of the passage to them. For the normalized permutation operad $\mathcal E$, take a free graded $\mathcal E$-algebra resolution $P(Z)\to Z$ with triangular differential on its added generators. Hit all cycles and all elements (by disk generators containing the generator for their boundary) and successively kill every source cycle with a supplied target null. This is a surjective quasi-isomorphism by finite support. For the initial chain bars equality of coefficients is decidable in $S_*$. Use all actual pairs of cycle and null data with canonical coefficient labels, with the following convention at zero. At each step free words have decidable equality by finite block permutations and linear reduction in the finite support. Thus the resolution can here be made functorial, sending an index pair to the pair of images. It preserves compositions and identities. For later algebraic resolutions that need no such functoriality use the proof-term convention of §4.1.

Use the following reduced convention in every degree of the free resolution, retaining the arity-zero operad unit in degree zero. Omit the all-zero label of a disk, cycle, or cycle-and-null pair. A generator whose label is sent to that zero label is sent to zero. The differential of the omitted label is zero. This still gives the required lifts, since the zero data can be lifted by zero. Compositions are preserved because the next map sends zero to zero as well. This rule uses decidable equality on the initial chain bars and their free resolution stages. It implies that the independent module resolution sends the zero module and every zero map of modules to literal zero. Using the same rule in every degree also makes it compatible with maps that forget an auxiliary grading.

Change the free operad on this resolution along $\mathcal E\to{\rm Com}$, writing $P_{\rm c}(Z)$ for the resulting strict algebra. The comparison
$$
 Z\longleftarrow P(Z)\longrightarrow P_{\rm c}(Z)
\tag{7}
$$
consists of quasi-isomorphisms. Assign each added generator an auxiliary positive integer larger than the mass of any word in its boundary, adding masses in a product. The internal operad differential preserves mass and the generator differential lowers it. On the associated graded the comparison uses the contractible free permutation resolutions and exact coinvariants over $\mathbb Q$ by finite averaging. Induction on a finite mass bound and union prove the claim, including in negative degrees. The arity-zero summand is the common unit. This filtration is for the proof of equivalence and need not be preserved by all the diagram maps. The resolution maps themselves are natural. The same comparison handles modules and bilinear pairings. For one module use a nonnegative extra grading with the module in degree one and square zero. For a balanced pairing use two such gradings, putting the paired module in degree $(1,1)$ and the inputs in $(1,0),(0,1)$, with all unavailable products zero. The action identities and bilinearity give the operad identities on these components. Extract the indicated degrees of (7). Degree zero is the resolution of the underlying algebra, since no positive extra degree can occur in a degree-zero word. This avoids rectifying a category of all diagrams at once.

For the pairing in extra bidegrees one must keep track of its output model. The $(1,1)$-component of the joint resolution can contain products of two named inputs, even before a generator representing their image is added. The resolution of the output module alone maps by inclusion to this joint component. The map is a quasi-isomorphism by (7) and the identity on the original output. In degrees $(1,0),(0,1)$ the independent resolutions agree literally with the joint components, since terms of higher extra degree cannot occur in them. Consequently a balanced pairing gives a pairing into the indicated quasi-isomorphic output, with the inclusion from the independent output retained in the zigzag. This is natural for diagrams of pairings by functoriality of the initial resolutions. Hom out of a finite semifree module or tensor with such a module respects the output comparison by the finite filtration. The same observation works for module versus algebra comparison. For a map $R\to X$ of algebras use the additional nonnegative grading with $R$ at zero and $X$ at every positive degree, with the given action and products. Degree one of its resolution is the independent module resolution, since only degrees zero and one can contribute. Sending each positive copy to $X$ and $R$ by the given map induces the comparison to the algebra resolution of $X$, by mapping generator labels to their images. On the degree-one component it is a quasi-isomorphism by (7). The same device with further nonnegative degrees compares the products, by retaining their whole multiplication diagram.

Use the same comparison for restriction or repetition of grades by an additive index map. Resolving a reindexed algebra maps to reindexing its resolution, by sending the generator over a witnessed cycle and null to the one over their images at the specified index. This is an equivalence componentwise by (7) and the identity on the underlying reindexed input. It does not assert that reindexing commutes with arbitrary tensor products. One can retain strict diagrams by the common functorial construction on their initial bars, and use quasi-isomorphism zigzags under the indicated subdiagrams thereafter.

Two details about homotopies will be important.

* A represented sphere and a null disk give a cycle $c$ and a chain $b$ with $d b=c$ by oriented chains including the shifts in (6). Lift $c$ through the left arrow of (7). A disk with the chosen lifted boundary can also be lifted by surjectivity and acyclicity of the kernel. Two lifts of this disk with that boundary differ by a boundary in the kernel. Transport to the right. This is natural up to a boundary for maps of diagrams taking the original disk to another. Changing a topological disk relative boundary changes the algebraic null by the Hurewicz class of the glued sphere, by subtracting the oriented chains. By §3 and §4.1 **every** required homology-class difference at the fixed color arises this way. This comparison works for homotopies of two maps by using cylinders, including a preassigned boundary. In particular a new free generator is represented by the attaching null minus any prescribed correction at its boundary. The generator labeled by a product in a free resolution need not equal the product of the two labeled generators.
* For a quasi-isomorphism of algebras, maps from a finite triangular free extension lift up to path relative to an already compared base. A convenient path object is $Z[s,ds]$ with $d s=ds$, $|ds|=-1$. Evaluation at one endpoint is a surjection with contractible kernel by integration of rational polynomials. Both endpoints together give a surjection of graded modules. For $f:A\to B$ replace it by the pullback of paths starting at $f$ with map to the other end. This is a surjective quasi-isomorphism if $f$ is. To lift an added generator choose any graded lift, then correct its differential in the acyclic kernel. This also lifts a path with fixed old base by the same argument for the endpoint comparisons. More explicitly extension of a base path with given starting map uses the kernel of evaluation at the starting end, so requires no quasi-isomorphism. If two path segments need concatenation, piecewise polynomial paths with matching values work, or replace them by a single path using the acyclic restriction to a horn of a polynomial triangle. For the latter, in coordinates $s,t$ extend forms on the two axes by their sum minus their common vertex value. The kernel is the tensor of the two endpoint ideals, contractible by integration. Lifting over these axes one generator at a time supplies the third edge. All these tests are on finite polynomials. The module version uses the same argument on a finite free basis with triangular differential.

Consequently one can transport a finite list of generator choices and relative paths through the indicated zigzags. The first point, applied to the actual cell boundaries and disks, ensures compatibility with represented maps. A general assertion that homotopy categories of algebras agree would not specify that compatibility.

### 4.3 Grading and the finite module comparison

Fix $n>0$. Let $\Omega$ be freely generated by $w_0,\ldots,w_n$, $\Lambda$ by $w_0,\ldots,w_{n-1}$. Write $d(w_j)=d_j$ and $\nu(w_j)=1$, extending additively. For $j>0$ use the sphere $L_j=K^{\wedge m_j}$ in free level zero and its inverse $F_{m_j} S^0$. Evaluation is the actual stabilization into the sphere, hence invertible stably. The $w_0$ sphere is literally the unit. Keep its integer weight even though its sphere is the unit. For a constant coefficient one may repeat the ordinary normalized complex identically in this direction, multiplying by addition of formal weights. For a weight-dependent coefficient retain the actual coefficient weight.

For each of the nonzero suspension directions use finite words with positive and negative letters of the given colors. A morphism inserts letters by injections preserving sign and color, and matches the unused letters of the target in opposite-sign pairs of the same color. To compose, transport old matches and adjoin new ones. Take the source spectrum $W$ to be the smash of the indicated positive and inverse spheres. Evaluate matched pairs and reorder to obtain a map of spheres in the reverse direction. Thus (6) has a covariant diagram on the words at given net weight. Add one neutral color using $K,F_1S^0$, constrained to have net weight zero. This lets one represent classes at a positive free level even at zero stabilization in (6). Do not require this extra pair at the unit of the algebra. Take the bar of this diagram as well. All evaluations are literal and multiplicative on the indicated sources. In equivariant mappings below a complementary pair will sometimes evaluate into the positive local base ring with an $EG$ parameter. In that case copy the parameter by its iterated diagonal and multiply into the coefficient. Composition and permutations still hold on the nose by the action axioms. In particular the chain edge adjoining an opposite pair represents the *actual evaluation* minus the preceding vertex before (7).

Each arrow induces an isomorphism on stabilized homology by evaluation. Automorphisms act trivially. For positive letters it suffices to interchange two identical complex blocks. On their sum fix the diagonal and rotate the anti-diagonal from $1$ to $-1$ by two rational quarter-circle paths, the first given by $(1-u^2+2iu)/(1+u^2)$ for $0\le u\le1$. These paths commute with the identical permutation actions on the two blocks in §6. For inverse letters adjoin dual pairs and reduce to the positive interchange, since simultaneous permutation of the pairs fixes their evaluation.

Here is a uniform cylinder comparison for this argument. On a prequotient cube or its linear section the unitary $U$ acts by $x\mapsto\|x\|_\infty Ux/\|Ux\|_\infty$, extended by zero. This preserves the boundary. The estimate $\|Ux\|_\infty\ge\|x\|_\infty/\sqrt d$ in ambient real dimension $d$ gives a computable modulus by subtraction, with the factor $\|x\|_\infty$ canceling the denominator estimate. Use a subdivision of the cylinder so each vertex star maps into an open vertex star, respecting the boundary. This is finite search using the modulus and rational simplices. The stabilizer of a vertex fixes every vertex of the carrier of its image, since the triangulations are ordered on each simplex. Thus the choices can be translated over each orbit. On the two ends the approximations are contiguous to the subdivision maps followed by the indicated permutations. Taking flags restores simplex orders, and the two inclusions in the union carrier give the comparison prisms for contiguous maps. After the subdivision comparisons, projection gives a common homotopy inverse to the two end inclusions. Apply §2 to these comparisons, with the free group resolution when required. All subdivisions take place at the prime. The resulting comparison uses a fixed number of arrows as the prime varies.

For precision on possible higher bar homology, add a vertical direction of strings of isomorphisms of horizontal strings of arrows, with the coefficient at the initial corner. In fixed vertical degree the inclusion of constant vertical strings is a homology equivalence on horizontal bars, by evaluation at the first vertex and the prism through the given isomorphisms. For a fixed horizontal degree the groupoid above any nondecreasing string of extra pair counts is finite up to a finite skeleton and connected. Order the initial letters, transport their orders, and order the pairs added at each step. This identifies any two lifts and describes their stabilizers as products of finite symmetric groups. The homology of the stabilizer bar in positive degrees vanishes by rational averaging, and degree zero is the common coefficient homology by triviality of automorphisms. The remaining count diagram consists of isomorphisms over a poset with least count. The bar thus computes the same homology as any one chosen word. For unbounded complexes use the truncation and union argument of §3. This justifies the claim also when the homology comparison of the arrows is established only after taking other bars.

Write $h_\Omega(X)$ for this normalized rational model out of the indicated spheres with target the appropriate grade of $X$. For a constant target the weight is exclusively a source shift. Use $h_\Lambda$ similarly. If a specified coefficient spectrum is positively replaced, choose once a flat positive local commutative model $A_p$ of the sphere by positive filling extensions. Work with $A_p$-algebras and modules throughout. For another algebra take a flat positive free resolution, smash with $A_p$, then make a positive local extension. These operations are connected to the original by actual algebra maps and stable equivalences by §2.3. They can be made under the base also for the stage diagrams below. Smashing a flat object with $A_p$ leaves its stable type unchanged. For shifted free modules, ordinary spectra and modules over this model of the unit have identical derived maps by adjunction, and finite cofiber induction extends this to the modules used here.

Let $A=h_\Omega(\mathbf1)$ and let $D^\bullet$ be the ungraded unit calculation, a differential graded algebra with homology $D$ concentrated in degree zero. Use the empty-weight inclusion into the graded calculation, with the common signed comparison if needed. Keep $D^\bullet$ as scalars, choosing a single representing cycle for $\varpi$. This avoids choosing a strict multiplicative section of homology. Under a change of grading the same ungraded unit complex maps in. The power operation will be defined over $\mathbb Q$, with no presumption that it preserves these scalars.

In the finite module comparison each formal generator has **fixed** weight $\gamma$ and chain degree $v$. In a diagram its generating color and filtration order are fixed as well. These data may depend on the finite construction, including $n$, and are independent of $p$ on the chosen tail. The stable degree is $d(\gamma)+v$. The suspension coordinates, triangulations and supports realizing it can vary with $p$. Use a fixed finite expression of such free generators, sums, shifts and cones of program maps, with cellular equivalence steps allowed as below.

This restriction matters even for one cell. The family $\Sigma^{2p^{n+1}}S_{(p)}$ has zero normalized homology in every fixed weight and degree because $d(\gamma)+v<2p^{n+1}$ eventually, whereas its identity is nonzero at every prime. Similarly, a free diagram generator at moving weight $p w_0$ over coefficients concentrated at weight zero is invisible at each fixed weight. Neither family is a formal generator for the comparison.

For a finite module built by cones from the specified shifts of the unit, $h_\Omega$ identifies maps and path differences to another such target with the homology of the graded module Hom out of the corresponding finite semifree $A$-model. A semifree module here means a free graded module with a finite ordered basis and differential of each basis element in the preceding span. There is also a comparison for free cells over an actual weight-dependent coefficient algebra, now using free diagram cells in any specified color. Here are details of the comparison.

* On a shifted unit it is evaluation of the Hom on the generator, just (6) and the signed calculation. Under multiplication the external comparison with a shifted unit is a shift equivalence by cancellation. In the diagram case the free cell at $\gamma$ pairs with the coefficient at weight $\beta-\gamma$ to compute the term at $\beta$ by (3) and its color version. This works at **all** target weights for a fixed generating map. A filtration step in the diagram simply shifts the residual order.
* For a cone the comparison uses the actual disk, as detailed below. For a square of cones apply this to the two successive directions using the oriented tensor of the relative disks.
* External multiplication gives the balanced tensor comparison for a module with a finite free filtration. On a free summand it is the shift calculation and on the extensions it is the map of cofiber sequences just described. In using a zigzag, take Hom out of the finite semifree model or tensor with it. These procedures preserve quasi-isomorphisms by the finite basis filtration.

For the external product on a shifted free generator of weight $\gamma$, concatenate a word for $\beta-\gamma$ with a word for $\gamma$ to test weight $\beta$. Up to chain suspension the product is smashing the residual test with $W_\gamma$. Smash back with $W_{-\gamma}$ and evaluate complementary pairs on cellular models. These composites induce the identities on stabilized groups by the signed-word calculation. The inversions on free domains use the program lifting rule. This proves a componentwise comparison. Separately, an actual map at the generating color and its chosen homotopy extend to the whole free module by adjunction on the original tail. In the ordinary $\delta$ direction of (20) the residual weight is $p\lambda+\delta-\gamma$. The same adjunction therefore covers this moving weight, without any common cutoff for all componentwise inverse comparisons.

**Proof for a cone.** For a module $X$ built by actual free shifted cells, make its positive local replacement by free module fillings. The result is still a cellular module for maps out, and extension across the extra cells is available by §2.3. Keep a finite semifree model $F_X$ with a quasi-isomorphism to the independent normalized module $hX$ of (7), using the indicated base algebra. Degree and weight shifts are understood. One may take cones using the original cellular modules and apply functorial replacements to the diagram. In a diagram containing a zero module map the induced map on normalized modules can be taken to be zero. For the topological module replacement one uses the same reduced convention on the zero attaching square, sending its cells to zero, since its filling is already provided by the zero map. Thus the composite along a submodule and its quotient is literally zero. Alternatively retain the factorization through the acyclic model of the zero module and its specified contraction on the finite free test.

Suppose the new cell of $X$ is attached to $X_0$ by $\alpha$. Choose $a\in F_{X_0}$ representing the attaching class. In the normalized module of $X_0$ choose a chain comparing its image with the oriented representative of $\alpha$ lifted through (7). Set $F_X=F_{X_0}\oplus A e$ with $de=a$. Send $e$ to the actual attaching disk lifted through (7), corrected by this comparison on the old part, so that its differential is the selected image of $a$. On passage to the cell quotient the correction drops out and the disk is the oriented suspension class. The diagram of the two module cones gives a quasi-isomorphism $F_X\to hX$. Indeed the map from the algebraic cone of $hX_0\to hX$ to the normalized quotient induces the cofiber isomorphism. Before (7) this follows by applying the cellular tests to the cone square and the oriented chain boundary, and (7) transfers it by the maps of these squares. For the cell of positive filtration order use the corresponding representable step and the same construction at its generating color.

Here is a direct check of the assertion about maps. A program map induces a map of the independent normalized modules. Homotopic maps give the same derived map. Indeed factor a homotopy through the cotensor of the target with the interval. Its two evaluations have the same common quasi-inverse given by constant paths, and Hom out of the finite semifree source preserves these quasi-isomorphisms. For a generator use free adjunction and the sphere comparison. Suppose an algebraic map $g:F_X\to hY$ is given and its restriction to $F_{X_0}$ is represented by $f_0$, with a chain homotopy between the two old maps. The image $f_0\alpha$ has class zero since $g(a)=d g(e)$. Take an actual null and so an extension $f$. The difference of the two images on $e$, corrected by the old homotopy applied to $a$, is a cycle. Changing the actual null changes this cycle in homology by exactly the oriented sphere difference. To check this, choose the lift of the disk on $X$ in (7) with its fixed boundary lying in the old part. Two extensions agree on the old part, hence their difference on this lifted disk is a cycle upstairs in (7). On the unrectified side it represents the glued sphere, and on the strict side the old correction cancels. Thus a sphere difference realizes the required correction, giving a chain homotopy on all of $F_X$.

In these comparisons suspension is natural. Apply the cone square just proved to $Z\to CZ\to\Sigma Z$ and maps of such diagrams. Since $h(CZ)$ is acyclic, the result identifies $h(\Sigma Z)$ with the chain suspension of $hZ$ by a natural span of quasi-isomorphisms whose map on a sphere is the oriented suspension. Finite wedges are sent to direct sums up to quasi-isomorphism by the same argument on the split cofiber square. The comparison on maps is additive, as the diagonal and fold of a biproduct are determined by inclusions and projections.

For injectivity a class inducing zero restricts to zero on $X_0$ by induction. Use the cellular homotopy extension rule to represent it as a map from the cell quotient. Its sphere class maps to zero upon restriction from the quotient to $X$. In the algebraic Hom sequence it therefore comes from a degree-one map on $F_{X_0}$ by precomposing with the suspended attaching map. The latter map on spheres is computed by evaluating that degree-one map at $a$. By induction on the old part in all degrees, represent this class by an actual suspended map. Its sphere restriction is the stated class by the oriented suspension comparison and naturality on the attaching map. The actual cone sequence now kills the original class. This proves the comparison using only finite successive sphere choices. For path differences apply the same proof with the extra suspension degree and preassigned faces.

**What counts as a cell.** In a prime family of finite cell modules allow a finite list of blocks. Each block is either a whole positive filling extension, or an attachment of a shifted free disk with its boundary as one pair. The list length is bounded in terms of the formal construction. A disk can have varying dimension and support only subject to the fixed formal shift and color condition above. The disk blocks count the cells of the specified cone expressions. A filling block does not change the comparison for maps out by the relative program rule, or the normalized module up to quasi-isomorphism by (6) and (7). More generally a cellular equivalence block between positive cellular modules can be treated this way by §2.3. Take the positive model for the first unit to be $A_p\wedge F_1K\to A_p$ by stabilization. Record the bottom map through this comparison. The Moore step is the cone on multiplication by $p$, represented into a positive local target on the generating sphere. At a fixed positive level the required multiple is represented by finite simplicial addition and horn filling, or by the finite path search for that multiple.

This convention is closed under the actual cones used in (21). If $f:X\to Y$ is represented into the chosen local cellular model, keep its whole target, including any filling blocks. For successive source stages $X_l$ use
$$
     Y\cup_{X_l} C X_l\ \subseteq\ Y\cup_X CX.
$$
The relative map at a source block is the pushout of the product of its inclusion with the interval, relative to both ends and to the old cylinder. At a filling block it is a cellular equivalence by the relative parameter tests of §2. At a disk block the relative pair is a disk times the interval with its full boundary. Use triangulated cubes with boundary, so that smashing by a sphere $I^b/\partial I^b$ simply appends $b$ coordinates to the relative disk, mapping the new boundary faces to the basepoint. Tensoring the filling blocks by the sphere preserves their equivalence. The number of disk blocks at each cone is therefore at most the sum on its two inputs. In particular the $j$th tower requires at most $2^j$ generating disks, independently of the prime. This counts the formal cells, with all subdivision and triangulation work inside the primewise programs. The Moore step adds a cell in chain degree one with $w_0$ contributing no ordinary suspension. The cone on a map from $\Sigma^{d_j}Y_j$ adds a copy of each old source generator with $\gamma$ increased by $w_j$ and $v$ increased by one. These are exactly the fixed labels of the exterior words. The coefficient and exterior generators of §8 also have fixed generating weights, orders and degrees. In (18) the auxiliary cones have fixed sphere degrees, with $p(p-1)$ occurring in the map.

For the comparison with the algebraic cone, apply the quotient calculation to the two rows
$$
\begin{array}{ccccc}
X&\longrightarrow&CX&\longrightarrow&\Sigma X\\
\downarrow f&&\downarrow&&\Vert\\
Y&\longrightarrow&C_f&\longrightarrow&\Sigma X .
\end{array}
$$
At every probe the maps from the two chain cones on the first arrows to the normalized quotients are quasi-isomorphisms by the cofiber test, hence also after (7). The reduced replacements preserve the zero composites. The row comparison identifies the connecting arrow on the lower row with the suspension of $h(f)$, by the upper row. Equivalently the induced map from the algebraic cone of $h(f)$ to $h(C_f)$ uses the second vertical map and the contraction of $h(CX)$ on the finite semifree test. It is an equivalence by comparison on the old part and on the quotient. Thus one may use the finite semifree model of $X$ and the chosen chain representative of the map. For two representatives differing by $dH+Hd$, the cone comparison adds $Hx$ on the old summand at a suspended input $s x$, preserving the old inclusion. For multiplication by $b_j$ the identification of the new summand with the exterior adjunction sends $s x$ to $(-1)^{|x|}x e_j$ in homological conventions. Its differential is $(-1)^{|x|}(dx)e_j+x b_j$. This verifies the comparison on the bottom unit and the actual cone used at the next step.

More precisely, take the comparison $F_X\to hX$ from the finite semifree test. Its composite into $h(CX)$ is a boundary in $\operatorname{Hom}(F_X,h(CX))$ since this Hom is acyclic by the finite basis filtration. Compose a witnessing homotopy with $h(CX)\to h(C_f)$. On the quotient this is the suspension comparison of the upper row. A homotopy on the old part correcting the chosen representative of $h(f)$ is added in $hY$ before inclusion. This procedure uses a finite list of chains and needs no contraction of an arbitrary acyclic module on all generators.

There is a useful precaution for a prism of varying dimension. Its entire attaching boundary need not descend through the collapse of the boundary of a suspension block. Induct on the cone expressions themselves, using the two rows above. To spell out the cofiber comparison for an inclusion $U\to V$ in those rows, the chain cone maps to the normalized quotient by projection on the old target and zero on the suspended source. At a fixed probe, represent a connecting class in the homology of $U$ by a sphere program on a signed word with positive stabilization. If it dies on $V$, choose the germ null on this sphere. The oriented cylinder and initial sphere form a cone cycle. Its projected cylinder has the prescribed connecting class by the ordinary boundary formula. Any other lift of the same connecting class differs in homology by a class from $V$. This proves compatibility with the connecting map and identifies the two exact sequences. The reduced resolutions in (7) transport this comparison to the strict models. Only the sphere parameters of the tests are fixed. No simplex of unbounded dimension has to be included in one fixed-degree germ chain.

Now map out of the cone triangle into a local target and compare the two long exact sequences, using the natural suspension comparison above. The vertical maps on $X,Y$ and all their fixed shifts are isomorphisms by induction, so exactness gives the assertion for $C_f$. A finite semifree test for it is the algebraic cone on a lift of $h(f)$ between the old tests, retaining the old target summand. Path differences with prescribed boundary use the suspended comparison. In particular the calculation with an individual attaching disk above need only be made on a generating sphere. The cone calculation deals with all subsequent prisms.

We also spell out how the generating spheres in this section and §8.2 deal with shifts depending on the prime. If the positive and negative letters of the weight contribute $m^+(p)$ and $m^-(p)$ complex slots, choose a fixed $M\ge1$ with $2M+v\ge0$ for the chain degree $v$ under consideration. Then

$$
 W_p\wedge F_M S^{2M+v}
   = F_{M+m^-(p)} S^{2m^+(p)+2M+v}
$$

up to the given block order. The right side is the required primewise free positive sphere of degree $d(\gamma)+v$. The left side is the fixed-parameter probe of (6). This also handles a neutral pair. Use $v-1$ at the boundary of a new generator. If an ordinary finite representative is first given at a later level depending on $p$, pass to a positive local target and search for a representative at this specified probe and a homotopy after stabilization to a common level. The positive adjoints give existence. This keeps a fixed stabilization index in the germ colimit.

For a **free algebra** extension a map out is prescribed on the old algebra and by a null on the new attaching sphere, by the actual adjunction. To realize an algebraic evaluation, first transport the old specified evaluation along its path. A zero obstruction now gives an actual primewise null on a tail by (6) for that sphere. Correct the null on this finite source by the difference class in the next degree as in (7). This gives an actual map on the whole free extension together with the chosen algebraic comparison up to relative path. A positive fibrant extension of the source made of filling cells is harmless for an evaluation into an actual positive local algebra, since the free adjunction gives the same program lifts for those cells. This argument does not claim full faithfulness on arbitrary commutative algebras. We use it on finitely many free generating maps with their relative nulls. Its algebraic comparison on free **targets** will be verified by a separate bounded-weight calculation in §8.

## 5. Finite Thom carriers and the coefficient calculation

This section verifies the geometric input, including existence of the comparison data in §1. We use [Quillen's generation argument, §§3–6](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/QuillenElem.pdf) in the finite lens version of V §4. It is important to prove the coefficient result **before** using evenness to describe a lens ring.

### 5.1 Geometry with finite codes

Finite graph calculations can use ordered-field elimination as follows. For a list of univariate polynomials with parameters, branch on zero coefficients and Euclidean pivots and take the squarefree product of the nonconstant factors. On the finite quotient algebra by this product $F$, the trace quadratic form with multiplier $g$ has signature $\sum_{F(a)=0,\ a\ {\rm real}}\operatorname{sgn}g(a)$. Indeed the real linear factors give their signs and the conjugate quadratic factors give zero. Take all monomials of exponents $0,1,2$ in the list of input polynomials and their derivatives as $g$. Inverting the tensor of the three-by-three sign evaluation matrix gives the counts of all sign patterns at roots. The one-sided signs are given by the first nonzero derivatives. Include signs at infinity and the case of no roots. This lists the possible sign patterns, eliminating that variable by finite rational operations and sign branching. The signature uses symmetric elimination and zero-pivot branches. Iteration on syntax gives a finite proof trace, with algebraic constants represented by isolating data. This is also a proof over the ordered field of real algebraic numbers by univariate factorization and sign isolation.

A few compactness details help when dimensions vary. A nonempty semialgebraic fiber admits a definable selected point by successive one-coordinate projection, choosing the first component, a point or an interior midpoint, with the evident one-unit choice at an infinite end. A bounded semialgebraic function of a positive parameter has a limit at zero. Its graph lies in the zeros of a nonzero polynomial since a sign condition with all signs strict is open. Divide out the largest common power of the parameter to get a nonzero specialization. In a bounded interval the roots for small parameter must lie near the finitely many roots of that specialization, by the polynomial lower bound on the complement of small neighborhoods. The inverse image of each neighborhood is a finite union of intervals and points by elimination, so only one can occur arbitrarily close to zero after disjoint neighborhoods are chosen. Refining proves the claim. Apply this coordinatewise to selections. Unboundedness of a continuous map on a closed bounded carrier, failure of uniform continuity, or failure of a Lebesgue radius of a finite open cover would give violating points or pairs selected at each positive scale. Taking the limits contradicts the corresponding property at the limit. Similarly a continuous bijection of compact carriers has continuous inverse. Thus all the finite radius and star-refinement searches below terminate with algebraic data. Ordinary piecewise linear arguments on these carriers can equivalently be done with the same formulas over the reals.

For $r=|A|>0$, level $A$ of the complex Thom model uses rank-$r$ planes in $\mathbb C^{A\times[N]}$ as $N$ increases. Use an orthogonal projection $P$ and vector $v$ in its image. For a compact model put $u=v/(1+\|v\|^2)^{1/2}$, $s=1-\|u\|^2$ and take $(sP,su,s)$ including zero at the boundary. Block sum of planes and of the original vectors, infinity absorbing, is strictly associative and commutative on disjoint tagged coordinates. Continuity at infinity follows by adding squared norms. Pad by unused coordinates to a common $N$. Use $S^0$ in rank zero and a fixed degree-one oriented identification of the square with collapsed boundary with the compactified complex line for each new suspension slot. Its block products are the suspension maps. For an actual simplicial model take singular simplices with semialgebraic graphs and algebraic coefficients. Equality after padding the carriers is decidable as above. Horns fill by piecewise linear retraction. Thus the construction gives a commutative symmetric $K$-spectrum and actual ring maps to compare its positive free and local models. We denote its localized coefficient by $M=MU_{(p)}$.

Here are explicit finite cells. For pivots $a_1<\cdots<a_r$ in ambient dimension $D$, take $z_j$ in the closed complex unit ball on coordinates before $a_j$ excluding earlier pivots. On these coordinates and the pivot use the unitary block
$$
 R_j=\begin{pmatrix}
 1-z_jz_j^*/(1+c_j)&z_j\\
 -z_j^*&c_j
 \end{pmatrix},\qquad c_j=\sqrt{1-\|z_j\|^2},
$$
fixing the other coordinates. Use the frame $R_1\cdots R_r e_{a_j}$. Later factors fix earlier pivots. On interiors one recovers successively the unit vector in each new flag dimension with positive last coordinate after undoing preceding rotations. At $c_j=0$ the first $j$ vectors lie in the preceding coordinate flag, so boundary pivots are componentwise no larger and somewhere smaller. The frame is defined on the whole disk product. Appending a fiber disk and collapsing its sphere gives closed characteristic disks with boundary in earlier cells, of dimensions
$$
 2r+2\sum_j(a_j-j).
$$
The quotient identifications follow by the compact-carrier comparison. Increasing ambient dimension past $D$ adds Thom cells in dimensions at least $2D+2$. Stabilization with the first line fixed has first pivot one. The remaining rank-$(r+1)$ cells have dimension at least $4(r+1)$. Coordinate order can be changed by paths of unitaries. Thus after subtracting twice the rank, the new stable cell dimensions go to infinity with rank and ambient excess. More precisely for a required degree $b$, choose both $2r$ and $2(D-r)$ greater than $b+2$ and keep them increasing. The cofiber sequences then give stability in the indicated degree including the boundary test. The changes of order are the paths also needed for (3a). This proves connectivity, $\pi_0 MU=\mathbb Z$, and finite generation in each degree by §3.

For pullback bundles on a disk use a continuous family of projections $P(x)$. Choose $N$ with consecutive projections at $jx/N$ at distance $<1/2$ uniformly. A frame $W$ for one step is replaced at projection $P'$ by
$$
 P'W(W^*P'W)^{-1/2}.
$$
The positive inverse square root exists and is uniquely specified by polynomial conditions. Starting at an algebraic frame at zero gives a finite frame on the disk. This constructs the required characteristic data for projective and full flag towers by product with the fiber cells, and for their Thom pairs. For a finite free orbit cover embed the associated regular bundle by evaluating bounded-degree monomials on the orbit points and using the adjoint with its Gram normalization. Products of squared distances interpolate any list of values on the orbit, so the bound twice the number of points suffices. The embedding is natural under reordering. Restrict to any summand. Finite quotient models can use coefficients of $\prod_g(t+\|z-gx\|^2)$ as orbit coordinates since its zero locus at $t=0$ recovers the orbit. Invariant sphere triangulations come from the boundary of the convex hull of the orbits of signed coordinate vectors, subdividing by face chains, and radial projection. This handles the finite covers and weighted lenses used below.

The finite cell carriers have finite polyhedral **homotopy** comparisons, which suffice here. Induct on attachments. Transport an attaching map across the current homotopy equivalence, approximate in the polyhedron by a simplicial map by the star test, and form a finite mapping cylinder and cone (one may use the face-poset cylinder for degeneracies). The comparisons are by cylinders and collars. For precision, for $u:Y\to L$, $v:L\to Y$ inverse with homotopies $P:vu\simeq1$, $Q:uv\simeq1$, arrange $uP\simeq Qu$ relative ends. With $\ell=(Qu)^{-1}*(uP)$ a loop at $u$, replace $Q$ by $(\ell v)*Q$. The homotopy square running $P$ in the source gives $(\ell vu)*(uP)\simeq (uP)*\ell$. Composing with $(uP)^{-1}*(Qu)$ proves the claimed compatibility. On a new disk use $v$ on the base, a doubled inner disk and an outer collar following $P$ on the attaching sphere in the required direction. Expanding the disk radially from half to full radius removes the collar in one composite, and the just-specified relative homotopy permits the same removal in the other. The comparison for a homotopic attaching map uses its homotopy as the collar. All these formulas are finite piecewise semialgebraic. For a pair use the subcomplex comparisons first and mapping cylinders to keep the subcomplex maps fixed. Maps out of a finite simplicial set into the graph singular complex are precisely finite compatible graph maps, with the same assertion on simplicial cylinders. Star approximation after these comparisons thus gives finite simplicial representatives and paths for the geometric data used in (1).

### 5.1a Subdivision and the finite carrier comparison

We pass from the level tests of §2.1a to finite polyhedral witnesses by the following calculation with the last vertex. We use the standard subdivision and extension functors, as in [the last-vertex construction](https://kerodon.net/tag/00YR). In this subsection write $S$ for subdivision, $E$ for its right adjoint, $\lambda:S\to1$ for last vertex and $j:1\to E$ for its mate. On $\Delta^n$ subdivision is the nerve of the poset of nonempty faces, and $(EX)_n$ means maps $S\Delta^n\to X$. Subdivision preserves monomorphisms by the skeletal construction with the subdivided boundary pairs. The last-vertex map is a weak equivalence by gluing over those pairs, starting with each simplex and its subdivision, both contractible. Countable unions use finite supports for horn completion.

On double subdivision the maps $S\lambda$ and $\lambda S$ are naturally homotopic. On a flag of faces the set of their last vertices lies in the largest face. Inclusion gives the prism on nerves, natural also for degeneracies. If $\varepsilon:SE X\to X$ is the counit, then
$$
 \varepsilon S j_X=\lambda_X,\qquad
 j_X\varepsilon\simeq\lambda_{E X}.
$$
For the second statement the two adjoints are $\varepsilon\lambda_{S E X}$ and $\varepsilon S\lambda_{E X}$. Precompose the just-described prism with $S(S E X\times\Delta^1)\to S^2 E X\times\Delta^1$ given by the two projections and last vertex on the interval. This gives the required adjoint homotopy. Thus $\varepsilon\lambda_{E X}^{-1}$ is an inverse for $j_X$ in the homotopy calculation. Each $j_X$ is a monomorphism by the section of last vertex on a simplex using the initial segments of the vertex set.

The increasing union $E^\infty X$ using $j$ at each stage is Kan. For a horn with missing face opposite $i$, the forbidden nonempty faces are the whole simplex and the face omitting $i$. On a flag of faces take the largest allowed member, or the empty set if none, and adjoin $i$ if any forbidden face occurs. This gives an allowed nonempty face and is monotone on flags ordered by inclusion. Hence it defines $S^2\Delta^n\to S\Lambda^n_i$, equal to last vertex on the subdivided horn. Composing with last vertex again extends the twice-iterated transition on the horn by naturality of $\lambda$. A finite horn at any stage therefore fills two stages later. All comparisons to $E^\infty X$ are weak equivalences by the finite-support argument.

For a finite ordered simplicial complex $L$, its natural map into the semialgebraic singular complex of its realization is a weak equivalence. To verify this take finite triangulated sphere tests. These may replace the simplex quotients because collapsing the contractible zeroth horn in $\partial\Delta^{n+1}$ gives $\Delta^n/\partial\Delta^n$ and is a weak equivalence by gluing. A map into $E^\infty L$ factors at a finite stage and by adjunction gives a map from a subdivision into $L$. Its homotopy class after precomposition with the last-vertex maps is that of this subdivided representative by the two counit identities. On complexes last vertex is homotopic to the subdivision identification by straight lines in the carrier simplex. In the other direction a finite graph map into the polyhedron is approximated by the star test of §5.1. If the vertex map is unordered, pass once to face posets and follow by last vertex. For injectivity approximate a homotopy on a subdivided cylinder. At each end the approximation and the old map after last vertices are contiguous by the star condition. Ordered contiguous maps are simplicially homotopic by passing through their pointwise maximum in the target order. The two end inclusions into the subdivided cylinder agree in the homotopy calculation since both invert its projection. These arguments keep a specified base vertex fixed. Every algebraic point in a simplex is joined to a vertex there.

The same assertion for a finite simplicial set with degenerate attaching faces can be verified by cell induction. This avoids assuming its iterated subdivision is an ordered complex. Suppose $Y$ has already been treated, write $Z$ for its graph singular complex, and attach $\Delta^n$ to $Y$ along $f:\partial\Delta^n\to Y$. The vertex case is immediate. Use a finite complex comparison for $|Y|$ as in §5.1. Approximate the attaching map on a subdivision in that complex and pass to face posets. Put $P=S^a\partial\Delta^n$ for the resulting source. The finite poset cylinder $W$ of the face map contains $P$ at its source and retracts to the target face poset. Indeed order a source face below a target face precisely when its image is contained there. The identity is below the retraction followed by inclusion. Its nerve supplies the homotopy. The resulting map $W\to Z$ is a weak equivalence by the complex case. On $P$ it is homotopic to the map through $f\lambda^a$ by the chosen graph comparison. Extend that track on $W$ by the prism rule so the two maps on $P$ agree literally.

Now attach the cone $CP$ in each of $W,Y,Z$ along these matching maps. The two maps to the construction on $Z$ are weak equivalences by gluing. The construction on $Y$ maps by a weak equivalence to $Y\cup_f\Delta^n$ since $P\to\partial\Delta^n$ is last vertex iterated and $CP\to\Delta^n$ extends it by sending the cone point to the final vertex. The map from the construction on $Z$ to the graph singular complex of this last attachment uses the inclusion on $|Y|$ and the displayed map on the cone. Its composite from $W\cup_P CP$ is a weak equivalence by the complex case. Indeed the latter source is an ordered complex, and the corresponding geometric comparison is a homotopy equivalence by the collar argument of §5.1 applied to the maps of attaching data. Thus the asserted comparison follows by two-out-of-three. A compact graph carrier for a disk attached by a graph map $f$ can be written by embedding the old carrier as $(y,0,0)$ and mapping the unit disk by
$$
 x\longmapsto \big(r f(x/r),(1-r)x,1-r\big),\qquad r=\|x\|,
$$
with first coordinate zero at the center. This has precisely the required identifications and all pieces are semialgebraic. Pairs are compared by the same construction on the subobject first. Smashing the resulting comparisons with finite labels preserves the level comparison. This applies in particular to a finite Thom carrier smashed with the old finite cone in §11.

The subdivision, horn and cylinder calculations use numerical codes of finite diagrams, simplices and paths. For a countable input every finite request in a horn completion factors through a finite subobject. Mapping tests in the gluing argument can equally be made by finite relative parameters with the two specified completion targets. The induction on the number of cells of a finite simplicial set says that its numerical comparison induces the sphere and path tests after horn completion. Those tests have fixed arithmetic descriptions even for varying dimensions. No new oracle depending on the depth of subdivision or attachment is required.

### 5.2 Orientation and generation

For the bundles in use choose finite isometric embeddings. Tautological bundles and their pullbacks, orthogonal summands, duals, sums and tensor products have these directly. For the permuted sums use the finite orbit embedding of §5.1. More generally on a finite trivializing cover one may take the direct sum of the local coordinate maps multiplied by the distances to the respective closed complements, extending by zero, and normalize the resulting injection by its Gram matrix. Here one uses unitary local frames, with multiplier one for a chart covering the whole base. The distance functions have semialgebraic graphs by elimination and compactness. Two embeddings stabilize in disjoint blocks and are joined by $(\sqrt{1-t}f,\sqrt t\,g)$. Restriction and direct sum therefore give natural and multiplicative Thom classes from the finite classifying Thom maps. Multiplication by a Thom class is an isomorphism on the relative cells by its degree-one normalization on every fiber. The exact sequences of the attachments give the Thom isomorphism.

Write $t=e(\lambda)$ for the Euler class of the tautological line. On $\mathbb CP^j$ the powers through $t^{j-1}$ extend the induction basis on $\mathbb CP^{j-1}$, so restriction is onto in every degree. Its kernel is the copy of the coefficient groups from the top cell. The class $t^j$ gives a generator there. In fact project the first $j$ coordinate vectors to the line, giving a section of $\lambda^{\oplus j}$ whose only zero is the last coordinate line. In affine coordinates at that line its components are the conjugate coordinates times a common positive factor in the unit frame. Rescale the section to unit length outside a small ball about the zero, using a positive constant inside a smaller ball and interpolating. Pullback of the Thom class then factors through the ball modulo boundary with local degree $(-1)^j$, a unit. For the dual convention the sign changes accordingly. The section, as a map into the disk bundle, is homotopic to the zero section. This proves the basis assertion without a parity assumption on coefficients. For the bundle of lines $\mathbb P(E)$ of a rank-$r$ complex bundle the map with components $1,t,\ldots,t^{r-1}$ from the shifted copies of the base cohomology is an isomorphism on each relative base cell by this same calculation. Apply the attachment sequences, also for pairs. Successive passage to bundles of lines and their orthogonal complements thus injects base cohomology into that of the full flag bundle. These arguments apply both in $MU$ and in ordinary integral cohomology.

Denote the formal group law for the line coordinate by $F$, formed by tensor product on two finite projective spaces, with each coefficient determined on a sufficiently large product. The projective basis and the tensor identities give the formal identities to every finite order.

Here is why symmetric polynomials in the roots define classes on the original base. Define $c_i(E)$ uniquely by the monic relation in the projective basis
$$
 t^r-c_1(E)t^{r-1}+\cdots+(-1)^r c_r(E)=0
 \qquad\text{on }\mathbb P(E),
$$
suppressing the base pullbacks. The coefficients are natural by uniqueness. On pulling $E$ back to its flag bundle it splits as a sum of lines with Euler classes $z_i$. The bundle $\operatorname{Hom}(\lambda,E)$ over the projective bundle there has a nowhere-zero section, the tautological inclusion. Normalizing it into the sphere bundle shows its Euler class vanishes, giving
$$
 0=\prod_{i=1}^r F(\bar t,z_i).
$$
Here $\bar t$ is the formal inverse, realized by taking the dual line. Since $F(\bar T,T)=0$, formal subtraction gives $F(\bar T,Z)=(Z-T)\epsilon(T,Z)$ with $\epsilon(0,0)=1$. All the line Euler classes in these formulas are nilpotent. Indeed a product of degree-two classes of total degree above the dimension vanishes by connectivity and cell induction, before any multiplication by coefficients of negative degree. Each evaluated $\epsilon$ is therefore a unit. The resulting relation $\prod_i(t-z_i)=0$ and uniqueness in the projective basis identify the pulled-back $c_i$ with the elementary symmetric polynomials in the roots. Every integral symmetric polynomial descends by successive leading-monomial subtraction using these elementary polynomials. In particular, for a weakly decreasing exponent list $\alpha$ use $\prod_i c_i^{\alpha_i-\alpha_{i+1}}$ with $\alpha_{r+1}=0$ to remove its leading monomial with coefficient one. This terminates in each fixed total degree and requires no division by a group order. The argument works with further coefficient variables and finite series truncations. Ordinary cohomology uses the additive law. In particular the classes $\sum_i z_i^m$ exist and the flag test in §1 determines them uniquely. The ordinary normalized Thom class in §1 is unique as well, since under the Thom isomorphism it is the class $1$ in degree zero on the connected Grassmannian.

Let $C$ be the subring of the coefficients of $MU$ generated by those of $F$. Work at a prime $p$ (the argument in this subsection also allows two). For $X=S^1,S^2$ we show in descending even cohomological degree that the reduced classes are generated over $C_{(p)}$ by their positive even degree classes. Those starting groups are zero except for the degree-two class on $S^2$, by connectivity. At degree $-2q$, $q\ge0$, take an integral representative
$$
 f:S^{2(m+q)}\wedge X\to {\rm Th}(\gamma_m)
$$
of $x$, with $m>0$. Integral classes suffice as denominators can be inverted at the end. Let $L_N=S^{2N-1}/C_p$ be the scalar lens, $v$ its faithful character Euler coordinate, $E=1\oplus V_{\mathbb C}$ the regular bundle and $w=e(V_{\mathbb C})$.

Take $G=\operatorname{Gr}_m(\mathbb C^D)$ large enough for $f$ and write $P=S^{2N-1}$. Over $(P\times G^p)/C_p$ let $\Gamma$ be the quotient of the sum of the $p$ tautological bundles with the factors cyclically permuted. It embeds in the pullback of $E^{\oplus D}$, hence in a finite trivial bundle. This quotient base has finite cell data. Subdivide the invariant sphere triangulation until each closed simplex is disjoint from its nonidentity translates, using the positive minimum displacement on the free sphere. Over each chosen lifted simplex use its product with the cells of $G^p$. On a change of lift the product factors are permuted. This gives the quotient attachments and the corresponding Thom pairs.

On the cover take the smash of the $p$ copies of $f$, inserting the reduced diagonal on $X$, and retain the point of $P$. It descends to
$$
 \widetilde f_N\colon
 \operatorname{Th}(E^{\oplus(m+q)})\wedge X
       \longrightarrow \operatorname{Th}(\Gamma).
$$
Indeed the smash of the target Thom spaces is the Thom space of the external sum with the common point at infinity, so that no target plane has to be chosen at a basepoint value of $f$. Write $P_N(x)$ for the inverse Thom image of $\widetilde f_N^*U_\Gamma$, a class in $\widetilde{MU}^{-2pq}((L_N)_+\wedge X)$. For this argument it suffices to make this choice for the given $f$ and one initial $N$, using restrictions thereafter. On one lens point the result is $x^p$ by external multiplicativity. On the trivial summand of the source the map repeats $f$ on the diagonal, and $\Gamma$ there pulls back along the base diagonal to $\gamma_m\otimes E$. The unnormalized diagonal and the unitary diagonal differ by a positive real rescaling, which gives the same Thom comparison by radial homotopy. Inclusion of the trivial summand pulls the source Thom class back to the Thom class of that summand times $w^{m+q}$. Inclusion of the diagonal target summand pulls $U_\Gamma$ back to $U_{\gamma_m}e(\gamma_m\otimes V_{\mathbb C})$. Comparing after sphere desuspension gives
$$
 w^{m+q} P_N(x)= f^*\big(U_{\gamma_m} e(\gamma_m\otimes V_{\mathbb C})\big).
\tag{8}
$$
This derivation uses the literal permuted Thom map on a finite lens.

For each weakly decreasing exponent list $\alpha$ of length $m$, let $m_\alpha$ denote the sum of the distinct monomials in that root orbit. On passing to flags over $G\times L_N$ we get
$$
 e(\gamma_m\otimes V_{\mathbb C})
 =\prod_{j=1}^m\prod_{i=1}^{p-1} F(z_j,[i](v))
 = w^m+\sum_{|\alpha|>0} A_\alpha(v)\,m_\alpha(\gamma_m).
$$
The equality on flags implies the equality downstairs by the preceding descent and injectivity. The series $A_\alpha$ have coefficients in $C$, since the coefficient is read at **one** ordered exponent list. In (8) the factor paired with $A_\alpha$ is the desuspension of $f^*(U_{\gamma_m}m_\alpha(\gamma_m))$, of degree $-2q+2|\alpha|$ on $X$. This is precisely the earlier induction range. Factoring $w=v^{p-1}\prod_{i=1}^{p-1}([i](v)/v)$ and inverting the latter product to the required finite order preserves coefficients in $C_{(p)}$ since its constant term is $(p-1)!$.

Only finite orders enter, by the dimension filtration on the finite bases. Consequently (8) gives
$$
 v^h(w^qP_N(x)-x)=\Psi(v),\qquad h=m(p-1),
$$
with coefficients in the induction submodule, at any sufficiently large finite stage.

Use the faithful character convention in which the associated line is pulled back from the tautological line $\lambda_N$ on $\mathbb CP^{N-1}$. The identification $L_N\cong S(\lambda_N^{\otimes p})$ sends $[z]$ to $(\mathbb Cz,z^{\otimes p})$. This is a continuous semialgebraic bijection of compact carriers, compatible under inclusions. The connecting map in the Gysin sequence commutes with multiplication by the base class $v$ by the relative cup product. Thus the calculation with $v z=0$ applies in all degrees, even when the connecting group is nonzero.

Here is the cancellation that makes the argument independent of evenness. The Gysin sequence for the sphere bundle of the $p$-th power of the line on $\mathbb CP^{N-1}$ uses the map $[p](v)$ on $\widetilde {MU}^*(X)_{(p)}[v]/v^N$, working relative to the basepoint of $X$. If $v z=0$ at stage $N+1$, the connecting image of $z$ lies in $(v^N)$. Restriction to stage $N$ makes it zero, so lift the restricted $z$ to a polynomial $q_0$. Then $v q_0=[p](v)t$ there. Put $\vartheta=[p](v)/v$ before truncation. It follows that $q_0-\vartheta t$ lies in $(v^{N-1})$. At stage $N-1$ we obtain $z=\vartheta t(0)$ since $v\vartheta=0$ in lens cohomology. Thus losing two stages suffices.

Start at $N\ge 2h+2$. At an equation $v^{h'}z=\Psi(v)$ where $h'>0$ and $z=w^qP_N(x)-x$, restriction to a point gives $\Psi(0)=0$. Write $\Psi=v\Psi_1$. Cancellation at the cost of two stages gives $v^{h'-1}z=\Psi_1+\vartheta y$. For $h'>1$ the degree of $y$ is strictly above $-2q$ and its coefficients belong to the induction submodule, so this is another equation of the same form. At $h'=1$ restrict to a point. The factor $w^q$ vanishes there for $q>0$, and for $q=0$ the restricted power is $x^p=0$ by the suspended diagonal of $X$. Since $\vartheta(0)=p$ we have $-x=\Psi_1(0)+py$. Thus for the finitely generated local quotient $L$ by the induction submodule we have $L=pL$. Express a finite generating column by a matrix congruent to zero modulo $p$ applied to the column. Subtraction from the identity gives a matrix with unit determinant annihilating the generators. This proves $L=0$ by the adjugate identity. The count $2h+2$ allows all the stage losses. No Gysin kernel term has been discarded at a fixed cutoff. Working integrally by testing the finitely generated quotient at all primes proves generation over $C$. This says that the odd coefficient groups vanish, by $S^1$, and the even ring is generated by the formal law, by $S^2$.

For the final integral step, for each fixed class take the ideal of integers whose multiples of that class lie in the asserted integral submodule. For every prime the localized calculation gives a member prime to that prime by clearing denominators, including any denominator in the equality witness. The ideal is nonzero and its positive generator has no prime divisor. This proves integral generation by a numerical argument on each class.

### 5.3 Polynomial generators and Newton numbers

For completeness, in weight $b-1$, $b\ge2$, the indecomposables of the formal group law presentation have generators $a_i$ for $X^iY^{b-i}$, $0<i<b$, with
$$
 a_i=a_{b-i},\qquad \binom{i+j}{i}a_{i+j}=\binom{b-i}{j}a_i
 \quad(i,j>0,\ i+j<b).
$$
These are exactly the linear parts of symmetry and associativity. Write $g_b=\gcd_{0<i<b}\binom bi$. The vector of binomial coefficients divided by $g_b$ gives a surjection of this group to $\mathbb Z$. To bound the dimensions of its field-valued solutions, differentiate the polynomial cocycle $f$ in the last variable at zero in associativity. It gives
$$
 \partial_Y f=a_{b-1}\big((X+Y)^{b-1}-Y^{b-1}\big).
$$
In characteristic zero this determines the solution from one value. In characteristic $\ell$, if the right side vanishes, symmetry forces both exponents to be multiples of $\ell$. This gives zero if $\ell\nmid b$ or $b=\ell$. If $\ell\mid b$ and $b>\ell$, subtract the place value of a nonzero higher base-$\ell$ digit from $b-1$ to get a $Y$ exponent congruent to $-1$ modulo $\ell$ with nonzero binomial coefficient. This is impossible in a derivative unless $a_{b-1}=0$. Then descend to the same cocycle problem in degree $b/\ell$ by substitution of $\ell$-powers. Thus in every characteristic dimension is at most one. Integer matrix reduction shows the group is free of rank one. The binomial formula modulo primes gives $g_b=1$ except when $b$ is a prime power $\ell^r$, when it equals $\ell$ by the valuation at $i=\ell^{r-1}$.

Take a Bézout combination $u_b$ mapping to one. The corresponding elements generate the universal ring by degree induction. The modified ordinary Thom class
$$
 U_\gamma\prod_i\left(1+\sum_{j\ge1}B_j z_i^j\right)
$$
for ordinary Chern roots $z_i$ defines an integral coefficient map to $\mathbb Z[B_1,B_2,\ldots]$ on actual finite Thom representatives. Here $B_j$ are indeterminates distinct from the integers of (1). Only terms through the given dimension are used. Write $B(X)=X+\sum B_jX^{j+1}$.

Give $B_j$ cohomological degree $-2j$. The modified Thom class defines a natural multiplicative comparison on even cohomology of every finite complex needed here. For a representative $S^{2r-d}\wedge Y\to\operatorname{Th}(\gamma_r)$ in degree $d$, pull back the modified class and desuspend. The ordinary symmetric polynomials descend as above, stabilization by a trivial line gives the suspension of the same class, and finite homotopies and further suspensions account for equality by (3a). Pinch proves additivity and the external sum proves multiplicativity. On a line with ordinary Euler class $T$ the zero section gives $B(T)$. Thus applying the comparison to the tensor identity on finite products of projective spaces gives
$$
 F^{\rm image}(B(X),B(Y))=B(X+Y)
$$
to every finite order. The ordinary tensor identity itself follows in degree two by restriction to the two factors. This proves the coordinate substitution used here directly on finite representatives.

The induced law is the additive law conjugated by $B$. Hence $u_b$ maps to $g_b B_{b-1}$ plus lower terms with a consistent choice of sign. Triangularity over $\mathbb Q$ shows that the polynomial ring on the $u_b$ maps injectively to $MU_*$. Generation in §5.2 proves it is the coefficient ring. The coefficient of $B_j$ alone in the Thom number is exactly the normal Newton number, hence vanishes on positive decomposables.

Put $x_0=p$, $x_j=[Z^{p^j}][p](Z)$ for $j>0$ in $M_*$ and $I_a=(x_0,\ldots,x_{a-1})$. Conjugating $pX$ by $B$ shows that $x_j$ has indecomposable coefficient $(p^{p^j}-p)/g_{p^j}=p^{p^j-1}-1$ on $u_{p^j}$ up to sign. Thus it has Newton valuation one, and the $x_j$ give a regular sequence at $p$ by triangular variable substitutions. For $1\le i<p^a$ one has
$$
 k_i=[Z^i][p](Z)\in I_a .
\tag{9}
$$
Indeed in characteristic $p$ a first nonzero term of a formal endomorphism must have $p$-power exponent. Compare its homogeneous part in the defining identity. If the exponent has a nonzero middle binomial coefficient modulo $p$, that coefficient is a unit in the quotient. The $p$-power terms in the range were killed by definition, proving (9). These arguments are finite integer computations at each truncation.

To obtain numerical representatives of the formal law, take a product of projective spaces large enough for the required order. Enumerate finite coefficient lists of the indicated degrees together with witnesses of the equality expressing the tensor Euler class in the projective basis. Existence follows from the basis theorem and finite support, and uniqueness holds as classes. Thus every requested coefficient, Bézout combination and coefficient of the $p$-series has an integral representative by a terminating search. For an arbitrary homogeneous input representative one can also recover its polynomial expression by searching polynomial lists and equality witnesses, using the proved generation and injectivity. Equivalently, evaluate the modified ordinary Thom class and invert the finite triangular calculation over $\mathbb Q$. Include a common prime-to-$p$ denominator for local classes. These searches require neither a choice of representatives in all degrees at once nor a decision procedure for general stable homotopy. The induction in §5.2 used only existence of finite spanning lists from §3 and membership expressed by finite linear combinations and equality witnesses. The odd-prime stem estimate (5) plays no role. At $p=2$ the leading factor $(p-1)!$ is one and the triangular coefficient $p^{p^j-1}-1$ is odd for every $j>0$.

## 6. The permutation operation and its value before inversion

### 6.1 The two diagrams

For each odd prime let $P=\mathbb F_p$ be the set of letters, $G=C_p\rtimes\mathbb F_p^\times$ the affine group, $\rho$ its real permutation representation and $V=\rho-1$ the sum-zero subspace. Put $T=S^V$, $J_k=S(kV)_+$ and $J=J_1$. Write the Euler triangle as
$$
 J_k\longrightarrow S^0\xrightarrow{a_k}T^k .
$$
Put $L=T^2$ and $a=a_2$. We use naive equivariance, testing weak equivalences for replacement on underlying spectra.

Let $Q$ be the ordered simplicial cone on the barycentrically subdivided boundary of $V\cap[-1,1]^P$, with apex $o$ first. Its base is $\partial Q$. Model $T$ by $Q/\partial Q$ and $J_k$ by $(\partial Q^k)_+$, using ordered simplicial products. Radial projection identifies the pairs with representation balls and their boundaries. The map $a_k$ uses the apex in each factor. For $r:[q]\to[1]$ replace the initial entries with $r=0$ in a $q$-simplex of $Q$ by apices, keeping the rest. This defines a simplicial homotopy $b_r$ from the apex to the identity fixing $o$. Use it coordinatewise on products.

The path $x\mapsto[b_r(x)]$ on $\partial Q^k$ from the apex to the basepoint is the cofiber null of $a_k$ on $J_k$. Indeed the induced map from the cone on the boundary into $Q^k$ is the identity on the boundary and an equivalence on contractible total spaces, hence an equivalence on the quotients. On $x\mapsto(x,o,o)$ the path for $k=4$ is exactly the path for $k=2$ with the last two entries fixed. This gives a single simplicial interval at every prime for the comparisons in §7.4.

Write
$$
 E_b=G^{*b},\qquad \widetilde E_b=\operatorname{cofib}(E_{b+}\to S^0).
$$
By the pushout-product description of the join, use for $\widetilde E_b$ the smash of $b$ copies of the cone on $G$ modulo its base, with apex as unit. For $b=0$ take $S^0$. All the finite complexes, actions and subdivisions used here are uniform on finite labels.

Take
$$
 I=\Lambda\oplus\Lambda\oplus\mathbb Z,\qquad i=(\lambda,\delta,m),
 \qquad \tau=(0,0,1).
$$
Let $F:I\to\Omega$ take $w_j$ on the first axis to $w_{j+1}-w_1$, on the second to $w_j$, and $\tau$ to $-w_1$. Thus
$$
 d(Fi)=p\,d(\lambda)+d(\delta)-2(p-1)m .
\tag{10}
$$
Given an actual commutative graded coefficient $X_p$, use source and target
$$
 W_i=N(S^\lambda)\wedge{\rm Tr}(S^\delta)\wedge T^{-2m},
 \qquad \widetilde E_b\wedge{\rm Tr}\big(X_p(p\lambda+\delta)\big).
\tag{11}
$$
Here $N$ takes the permutation smash over $P$, $\operatorname{Tr}$ gives trivial action and $S^\lambda$ uses the signed words of §4 with their prime-dependent degrees. Use separate neutral colors of net count zero in the first and second directions. Order $N(S^\lambda)$ as the smash of the permutation powers of its individual letters in word order. For a constant coefficient ignore the target weight. Take (6) on a free $EG$ domain, with a bar over finite sets and injections for the join stages. Write $B(X)$ for the resulting $I$-graded differential graded algebra. Before the bar, multiply disjoint stage supports and let injections insert units. A second variant includes another finite-set axis of target factors $L$, with $a$ inserted along injections. These are the Euler stages. We will identify this variant with $B(X)[t^{-1}]$ for a specified $t$ of index $\tau$.

Take a positive local replacement of the stages **as one diagram algebra** under the original flat diagram, as in §2.3. Multiplication with the image of the original unit-coefficient term at a fresh stage gives actual multiplications by new stage tensors. Their restriction along the coaugmentation is the stage arrow. Include the maps of empty stages, constant coefficients and units in the diagram. In particular the ordinary action
$$
 h_\Lambda(X)\longrightarrow B(X)_{0,*,0}
$$
places the word, including its neutral color, in the $\delta$ direction with trivial action, retaining ordinary stabilization and using the $EG$ augmentation and the empty join stage. Unused words and stages are empty. Keep this same $\delta$ word and its neutral color in the joint calculation of §7.3.

There are two unit conventions. The constant coefficient has a copy of the sphere in every coefficient weight, with the products given by addition of weights. For a varying graded coefficient $X_p$, use also the graded sphere $\mathbf1_0$ concentrated in coefficient weight zero, with the zero spectrum elsewhere. There are actual unit maps
$$
 \mathbf1_0\longrightarrow X_p,\qquad
 \mathbf1_0\longrightarrow\operatorname{const}(\mathbf1)
$$
using the fixed base model of the sphere. Keep these arrows in the diagram throughout the positive replacements. We can restrict the common calculation to the subgrading with $\lambda=\delta=0$ and arbitrary $m$ before performing (7). Here the coefficient weight $p\lambda+\delta$ is identically zero. The comparison to the same subgrading for the constant sphere is an equivalence, since on this coefficient it is the identity before replacement. The ordinary and Euler-stage variants and their comparison have the same property.

In this common calculation choose a cycle $t$, a cycle $x$ representing its inverse after adjoining Euler stages, a null of $tx-1$ and the two cofiber nulls in (19). Carry these choices to each full algebra by its actual maps, applying (7) functorially. At the joint grading in §7.3 make the same choice on the subgroup of difference indices $(\alpha,-\alpha)$ with ordinary $\delta=0$. There again the coefficient weight is identically zero. Thus the exchange cycles $c_\alpha$ and their inverse classes come from the common calculation as well. The products over these subgradings are closed since the indicated weights add. This gives the same strict $\mathbb Q[t]$ structure on all arrows used in §9. It requires no map from the constant sphere in every weight to a nonconstant graded algebra.

A unital map from the algebra with a unit copy in every grade would supply mutually inverse degree-shift elements at every pair of opposite grades. A polynomial algebra supported in nonnegative weights need have no such elements. Restricting *after* choosing an arbitrary cycle of the commutative resolution is also unsafe. A cycle of total coefficient weight zero can contain separate named generators at opposite nonzero weights. Making the choices in the subgrading avoids both problems. This is the unit convention for these choices throughout §§6.2, 6.3 and 7.4. In (37) the use of a **constant** coefficient in the $w_0$ direction is intentional and independent of $\mathbf1_0$.

For later calculations the bar over either stage axis computes the successive colimit on homology. For $R=Q^2$ or the ordered cone on $G$ use the homotopy
$$
 [x]\longmapsto \big([x],[b_r(x)]\big)\quad
          \text{into }(R/\partial R)^{\wedge2}.
$$
It descends because the first coordinate retains the boundary. It joins insertion of a unit to the diagonal. Reverse the factors for the other insertion. Thus parallel injections of target stages become homotopic after adjoining fresh slots. Compare each injection to a third with disjoint range, one slot at a time. These comparisons on the original stages give the same homology maps on the replacements by §2.2.

For a group diagram $D_0(A)$ with this eventual equality, set $D_\infty(A)=\operatorname{colim}_r D_0(A\sqcup[r])$. The map from $D_\infty(\varnothing)$ is an isomorphism since every finite element or equality witness can be moved into fresh slots. The bar of $D_0$ has the same homology as the bar of $D_\infty$. To check this, use for each $r$ the map to the bar with coefficient $D_0(-\sqcup[r])$ induced by inclusion, and the map back given by appending the $r$ slots to **all indices**. One composite is homotopic to the identity by the inclusion prism. For the other, the two inclusions of $A\sqcup[r]$ into $A\sqcup[r]\sqcup[r]$ that use opposite copies of $[r]$ need not yet agree. After passage to the colimit on coefficients they agree by eventual parallel equality. More directly, for a cycle in the latter colimit bar choose one common $r$ for it and its boundary relations, move it into the original bar by appending those slots, and then apply the natural inclusion prism in the constant diagram $D_\infty$. This gives surjectivity. If a cycle from the original bar bounds in the colimit bar, move that finite bounding chain with a common $r$ back to the original bar. Its boundary is the shifted original cycle, homologous to the original by the inclusion prism. This gives injectivity. The constant diagram has the homology of its value since the index has an initial object. Applying the calculation to homology using the bounded-below truncations of §3 proves the assertion for chains. In particular only sequential colimits of **germs** are taken here. No colimit over stages has been moved inside a prime-indexed computation.

### 6.2 The Euler pair with prescribed restriction

The inverse letter for $L$ is $D_T=F_P K$. Let $\lambda_P:F_P(K^{\wedge P})\to S$ be the product of ordinary single-slot stabilizations. We require an actual evaluation $e:EG_+\wedge D_T\wedge L\to{\rm Tr}(A_p)$ whose restriction along $a$ is, after $EG$ augmentation,
$$
 c:\ D_T\xrightarrow{F_P(\Delta_K)} F_P(K^{\wedge P})\xrightarrow{\lambda_P} S\to A_p ,
\tag{12}
$$
where $\Delta_K$ repeats the same point in all $p$ slots. The prescribed restriction will identify the operation.

Use the rational cube for $K^{\wedge P}$ before collapsing its boundary. For $K\wedge L$ use the square times $Q^2$. Identify $V\oplus V$ with $V_{\mathbb C}$ by $(v,w)\mapsto v+iw$, using its complex orientation. The splitting by the average identifies $\mathbb C\oplus V_{\mathbb C}$ complex linearly with $\mathbb C^P$, with the first summand as the diagonal plane. Both balls have the same diagonal square as section. Refine their fans of cones on faces, including the group translates of the hyperplanes defining this plane, and subdivide by rational barycentric rays. In each refined simplicial cone the two radial sections cut simplices with corresponding endpoints on the rays, since the cone lies in the cone on a face of each polytope. Mapping the simplices linearly gives an equivariant piecewise linear comparison of degree $+1$ fixing the diagonal section. Choose a common prequotient subdivision compatible with boundary and diagonal. Use the ordered product triangulations on the original balls. Both restrict to the usual square triangulation on the diagonal. On flags of the refinement the last vertex of the smallest old carrier gives equivariant simplicial approximations, with the same last vertex on the diagonal. The carrier homotopies give a roof of finite underlying equivalences
$$
 K\wedge T^2\xleftarrow{f} W\xrightarrow{g}K^{\wedge P},\qquad
 f|_{W_D}=(1\wedge a_2)f_D,\quad g|_{W_D}=\Delta_K f_D
$$
with $f_D:W_D\to K$ an equivalence. This construction may use a subdivision of the cone models before the roof. Face chains, rational intersection of polyhedral cones and the last-vertex maps are uniform finite procedures.

Inside the mapping cylinder of $f$ the inclusion of $W\cup_{W_D}{\rm Cyl}(f_D)$ is an acyclic monomorphism on underlying spaces. Both this subcomplex and the large cylinder receive equivalences from $W$. On the subcomplex use (12) on $K$ and $\lambda_P F_P(g)$ on $W$, with the constant equality on the intervening cylinder, followed by the coefficient unit. After adjoining $EG_+$ extend this prescription to the whole cylinder. On each free $EG$ cell the local request is a lift at level $P$ against the acyclic inclusion times a simplicial boundary. Its first finite filler gives the program of §2.1. Restriction to the other end gives $e$, a stable equivalence on underlying spectra with **literal** restriction (12). Two extensions are homotopic relative to the prescribed data by the same lifts with both ends of one more interval given. Use $e$ in the signed words by the diagonal rule of §4.3.

To verify cancellation, use the relative module calculation of §2.3. Extend the evaluation $EG_+\wedge D_T\wedge T^2\to A_p$ to an $A_p$-linear map with one $EG$ copy retained by the diagonal. With the other free source factors denoted by $W$, it gives
$$
 A_p\wedge EG_+\wedge D_T\wedge T^2\wedge W
      \longrightarrow A_p\wedge EG_+\wedge W .
$$
Retain a positive free support in $W$ when computing stable homology. These are cellular modules in the preceding sense. On the underlying object first contract $EG$, and use the evaluation equivalence and the action of the unit. Hence restriction through the displayed map gives an equivalence on the program tests. Under free adjunction that restriction is the prescribed operation of copying the parameter and multiplying the coefficient. This supplies the cancellation used in the signed words.

Define $t$ by lifting the degree-zero point cycle $c$ in the common unit calculation of §6.1 through (7) and taking its image in the strictly commutative model. Denote its images in $B(\mathbf1)_\tau$ and the other algebras by the same letter.

Compute the Euler transitions in the homology of the bars before (7), which (7) identifies multiplicatively with the homology of the strict models. For the moment write $C_{b,s}$ for the replaced target with $b$ join and $s$ Euler slots, suppressing the coefficient weight. The structure map
$$
 L^{\wedge u}\wedge C_{b,s}\longrightarrow C_{b,s+u}
$$
is an underlying stable equivalence. On precomposing with the original stage presentation it is the original stage identification followed by replacement. Use flatness of the finite label for the other comparison. The levelwise adjoint $C_{b,s}\to \operatorname{Map}_*(L^{\wedge u}, C_{b,s+u})$ is a stable equivalence between positive local objects. Indeed the underlying label is a finite even sphere and suspension is invertible. The finite cotensor is positive local by the finite parameter tests. This adjoint therefore induces an equivalence on the program tests with positive support, by the free $EG$ rule. Take the cotensor at the prime, where its label is finite.

Let $x$ denote the unit-coefficient class at Euler stage one with source $L$ given by the extra slot itself. Its weight is $-\tau$. If $W$ represents $i+s\tau$, the word $W L^{\wedge s}$ represents $i$. At these words multiplication on the right by $x^s$ from stage zero to stage $s$ is the adjoint comparison just proved. It gives an isomorphism on stabilized homology, also after the join and signed-word bars. In the single new slot $t x$ equals the coaugmentation of the unit in homology. On the word $D_T L$ the two expressions are
$$
 e(d,a)\,\ell,\qquad e(d,\ell)\,a ,
$$
with $d,\ell$ the two input labels and the $EG$ variable suppressed. The second expression uses evaluation of the signed pair. The insertion homotopy of §6.1 on $\ell$ followed by evaluation of the first coordinate against $d$ compares them. Thus multiplication by $x^s$ intertwines successive $t$ multiplications and Euler coaugmentations. Order all existing slots before the new one, since $t$ occupies no Euler slot. This identifies the stage colimit at $i$ with the direct limit of $H_*B(X)_{i+s\tau}$ under multiplication by $t$, with the specified map from stage zero.

### 6.3 Two stabilization directions

For the Euler-stage variant take two free stabilization sets $M_0,N_0$ and the source
$$
 EG_+\wedge W_i\wedge F_{M_0}S^0\wedge F_{P\times N_0}S^0 .
$$
Horizontally use ordinary stabilization. Vertically add one $P$-block with the single parameter $K$, by
$$
 F_P S^0\wedge K \xrightarrow{F_P(\Delta_K)}
 F_P(K^{\wedge P})\xrightarrow{\lambda_P} S .
\tag{13}
$$
These commute by reordering the two tagged blocks. The normalized double bar uses chain shift $-2(|M_0|+|N_0|)$, even though each new vertical block adds $p$ free slots.

For a represented ordinary simplex of (6) at index $N_0$ with word $S^\lambda$, take its permutation smash and multiply in $X$. Use the $EG$ augmentation and the empty stages. This gives a based simplicial map into the column $M_0=\varnothing$ at $(\lambda,0,0)$, since $N(F_{N_0}S^0)=F_{P\times N_0}S^0$. In detail, write the whole free source as $F_A U$. On $U^{\wedge P}$ evaluate the adjoint of the simplex at level $A$ on each letter with the **same** simplex parameter. Multiply on the disjoint copies of $A$, ordering the slots by old slot first and letter in $P$ second. Equivariance follows by simultaneous reordering of the input blocks and their slot labels. This formula is numerical even without a presentation for the smash of arbitrary output spectra.

An injection of old slots gives the injection of whole $P$-blocks. A new stabilization parameter is repeated in each letter, giving exactly (13). An evaluated pair in the signed word gives the evaluation of the entire permuted pair. On products the two orders of calculation read the same rectangular array of labels, transposing the two block indices. This verifies compatibility with each endpoint reorder and each arrow of a block string in §4.2, including the empty product. Taking normalized chains and using naturality of shuffle gives a map of the permutation-operad algebras on the diagonal bars. The diagonal on parameters was taken on simplices, so this calculation involves no permutation of $p$ copies of an odd chain. Complementary stabilization slots have even orientation chains.

We check the row and column comparisons. With any additional positive support, including an existing vertical block, precomposition by $\lambda_P$ adds a whole permuted pair and is a weak equivalence on program tests. On a free $EG$ cell it untwists to the product of $p$ ordinary stabilizations, so the local adjoints and relative lifting rule apply uniformly in $p$. Through the relative roof of §6.2 the remaining precomposition in (13) is by $1_K\wedge a$.

For the part involving $a$ write the two sources as $A$ and $A\wedge L$. An inverse to $a^*$ one stage later takes a map on $A$ to the map on $A\wedge L$ obtained by multiplication with the new $L$ label. One composite is the stage transition. The other is homotopic to it by interchanging $a\wedge1_L$ and $1_L\wedge a$ as in §6.1. The same homotopy compares the positions of the fresh slot when a transition precedes the inverse. These homotopies preserve the zero map and use one new slot on the whole $EG$ domain. They give inverse maps on the direct limits of based groups and on components. The spaces with positive support are grouplike up to homotopy via their ordinary additional $K$ adjoints, natural for these maps, so this tests all basepoints. Finite horns and the fixed loop parameter $K$ commute with this successive colimit of germs.

Thus after stage colimits the vertical $K$ adjoint is an equivalence whenever $M_0\ne\varnothing$, and the ordinary horizontal one whenever $N_0\ne\varnothing$. At fixed $N_0$ the horizontal chain bar computes stable rational homology by §3. Adding one vertical slot is a $K$ suspension equivalence for that horizontal spectrum, since its adjoint is a level equivalence on positive horizontal levels. Insertion of the oriented two-cycle induces the suspension isomorphism by the free-cell computation and cell filtration. After the indicated chain shifts the vertical diagram of horizontal bars therefore has quasi-isomorphic transitions. Reversing the roles proves the corresponding assertion in the other direction. In either case the constant diagram at the initial empty index maps by objectwise quasi-isomorphisms into this diagram.

To apply the computation to the original bars, use the sequential stage bars mapping both to the full stage bars and to the stage colimits. These are quasi-isomorphisms by §6.1 at each pair of stabilization indices and each word, natural in the other axes. The lower truncation, simplicial degree filtration and union of §§3–4 justify passing through the remaining bars. Thus the original row and column inclusions into the double bar are quasi-isomorphisms. They preserve the products by the block construction.

The Euler-stage algebra is naturally compared under $B=B(X)$ to homogeneous localization $B[t^{-1}]$. For a strict zigzag use
$$
 B[t^{-1}]\ \longleftarrow\ B[x,z],\qquad
 |x|=0,\ |z|=1,\quad dx=0,\ dz=tx-1,\quad
 {\rm wt}(x)=-\tau,\ {\rm wt}(z)=0.
$$
The left arrow substitutes the inverse and zero. On polynomials $tx-1$ is injective by the lowest nonzero coefficient, even with zero divisors. Its cokernel is literal localization. Thus the displayed map is a quasi-isomorphism. On the Euler-stage algebra of the common unit choose a cycle for the class of $x$ of §6.2 and a null of its product with $t$ minus one. Send these choices into every coefficient diagram. They give the other map from the same middle algebra to the Euler-stage algebra, a quasi-isomorphism by the stage colimit computation. Fractions on the left, with equality witnessed after further multiplication by $t$, give the exact filtered colimit of the complexes. Only in this left model will we multiply positive and negative Laurent powers as strict inverses.

Combining the column map, the row comparison, and this zigzag gives the natural algebra comparison
$$
 P_X:h_\Lambda(X)\longrightarrow B(X)[t^{-1}]^\flat,\qquad
 U^\flat_\lambda=U_{(\lambda,0,0)} .
\tag{14}
$$
An arrow here may be a zigzag with quasi-isomorphisms reversed, used on finite free extensions by the relative lifting rule. Naturality holds for actual coefficient algebra maps. They commute with the simplex formulas and the stage arrows, while the inverse cycle and the null come from the common unit. Use the functorial comparisons of §4.2 for the reindexings. All arrows are over $\mathbb Q$. The power need not preserve the scalar action of $D$. For a degree-zero represented class $u$ there is a particular class
$$
 {\cal P}(u)\in H_0 B(X)_{(\lambda,0,0)}
$$
whose image under inversion is $P_X(u)$. It is given by the permutation smash and multiplication **before adjoining any Euler stages**.

To verify this, write $R_N=F_N K^{\wedge N}$ with augmentation $\lambda_N$. A degree-zero representative $f:W R_N\to X_p$ in ordinary stabilization $N$ also gives a point on the word with $|N|$ new neutral pairs. Adjoin these pairs to the old representative and stabilize the new point by $N$. On $W R_N R_N$ the two expressions are
$$
 f(w,r_1)\lambda_N(r_2),\qquad f(w,r_2)\lambda_N(r_1).
$$
One $K^{\wedge N}$ is the parameter sphere and the other is in the word. Interchanging the two pairs fixes $\lambda_N\wedge\lambda_N$. Retain one further positive test pair if needed, so restriction along this double augmentation is an equivalence on the program tests by §2. Thus the interchange acts trivially there. Both orientations use the same shuffle of two-dimensional orientations. This proves that moving the suspension into the word represents the original Hurewicz class.

Given two point representatives of the same class, adjoin pairs to place them on a common word with positive free support. Inclusion of this word induces an isomorphism on stabilized rational homology by §4.3. Its mapping spectrum is an $\Omega_K$ spectrum even at index zero by positivity of the word. Its components there give the stable group in degree zero, already rational by §4.1. Equality thus gives a germ homotopy. Applying the power to the homotopy uses its one parameter on all letters. Each extra neutral pair introduced the **entire** permuted evaluation
$$
 F_P S^0\wedge K^{\wedge P}\xrightarrow{\lambda_P} S ,
$$
an equivalence in the signed calculation without Euler stages. The single parameter $K$ in (13), which introduces the additional Euler insertion, is used only for the vertical stabilization comparison.

At the common empty stabilization corner the point simplex of the permuted map enters both the row and the column unchanged. On the row it comes from zero Euler slots. The two inclusions commute with (7), and the two resulting lifts of the same point cycle in the resolution of the double bar differ by a boundary in the acyclic kernel. Consequently transport through the row and through the zigzag under $B$ gives precisely the localization of the represented power as the value under (14). Before that transport, multiplication of these points is the rectangular array calculation above, and adjoining a neutral pair to the empty word identifies the represented unit. In particular $u v=1$ implies $\mathcal P(u)\mathcal P(v)=1$ in $H_0 B(X)$ itself.

## 7. Computing the Euler quotient

Write $\mathcal H(Z)$ for the ordinary stable germ calculation from the unit to a spectrum $Z_p$, with no formal grading. For an equivariant spectrum $U_p$ let $\mathcal F(U)$ use the free $EG$ domain in (6), and $\mathcal J(U)$ use in addition the join stages of (11). Write cofibers and tensor products in the localized calculation, using cellular replacements as above.

### 7.1 Partial orbits and the norm

There is an exact triangle
$$
 \mathcal P_{\rm orb}(U)\longrightarrow\mathcal F(U)
       \longrightarrow\mathcal J(U),\qquad
 \mathcal P_{\rm orb}(U)=\operatorname{colim}_b
  \mathcal H\big((E_{b+}\wedge U_p)_{hG}\big).
\tag{15}
$$

We give the norm construction and the particular value needed on a fiber. Put $R=S[G]$ in this paragraph. Take an ordinary cellular local sphere $S_{\rm loc}$ with unit and give $P_G=\prod_G S_{\rm loc}$ its two permutation actions, with $(g,h)$ acting on indices by $k\mapsto gkh^{-1}$. Map $R$ by inclusion into the corresponding coordinates after the unit, and the trivial bimodule $S$ by the diagonal. Factor these two maps together as
$$
 R\vee S\longrightarrow P_G^c\longrightarrow P_G
$$
by free boundary cells with $G\times G$ tags followed by a level trivial fibration. The middle spectrum is cellular on forgetting the actions. Of the two maps $j:R\to P_G^c$, $\Delta:S\to P_G^c$, the first is an underlying stable equivalence by the finite biproduct property, using the local product factors.

Take an underlying cellular model for $U$ with action. The norm uses the roof of two-sided bars
$$
 B(S,R,U)\xrightarrow{\Delta} B(P_G^c,R,U)
 \xleftarrow{j}B(R,R,U)\xrightarrow{\rm act} U .
$$
The arrows are equivariant in the remaining left action, trivial on the first object. The middle comparison is an underlying stable equivalence by the bar filtration, whose relative terms use lists of nonidentity group letters and the smash with the cellular input. The last arrow is one by the extra degeneracy. The first term computes ordinary homotopy orbits. Use the $EG$ augmentation on this trivially acted term and then the indicated maps on free-domain tests, inverting the comparison by §2.2. This gives the natural norm on programs. Each bar simplex uses finite lists and actual actions.

On the inclusion of the underlying fiber, the map before taking free-domain tests is the equivariant stable morphism
$$
 \operatorname{Tr}\underline U \xrightarrow{\Delta\wedge 1}
 P_G^c\wedge \operatorname{Tr}\underline U
 \xleftarrow{j\wedge1} G_+\wedge\operatorname{Tr}\underline U
 \xrightarrow{\rm act} U .
 \tag{15a}
$$
Here the underline forgets the action. Indeed insertion of the zero simplices gives a map of these roofs. Project $P_G^c\wedge \underline U$ to the product of the local replacements of $S_{\rm loc}\wedge\underline U$ by the component maps. On precomposing with $j\wedge1$ this gives the wedge-to-product comparison, and with $\Delta\wedge1$ the diagonal. Thus after forgetting the action (15a) sums the group actions. It also commutes with tensoring by a trivial factor, using the same roof smashed with that factor.

For $U=G_+\wedge Z$ the extra degeneracy gives $B(M,R,R\wedge Z)\simeq M\wedge Z$ for each of $M=S,P_G^c,R$. The norm becomes the diagonal into the coinduced product. Evaluation at the identity index identifies the free-resolution mapping problem into this product with the ordinary one on the underlying contractible $EG$. Its explicit contraction and the identity component of the diagonal identify the norm with the identity of $Z$. These are comparisons on programs, also for a computed wedge of prime-dependent finite length. At a subgroup $K$ of order prime to $p$, the diagonal into coinduction, the inverse of the finite sum-to-product comparison and the induction counit have composite of underlying degree $|K|$ on the input. Inverting this equivalence by §2 gives a retract of a free induction, without identifying the composite with a prescribed coherent scalar. Induction to $G$ preserves the retract.

For $E_{b+}\wedge U$ the free filtration has length bounded by $b$, with one free induction on a computed wedge at each step. Exactness therefore gives the norm equivalence for this input. Apply the free-domain tests to the join triangle, replace the first term by this comparison and take the colimit of the germ calculations as in §6.1. This proves (15). Its first arrow on a point at the identity vertex uses (15a), by naturality for projection off the join.

### 7.2 The sphere with affine action

Let $r=r(p)$ be a numerical program on a tail, of fixed parity, with either sign allowed, and let $Z_p$ have trivial action. The answer for the first term of (15) on $T^r {\rm Tr} Z$ is the ordinary calculation on $\Sigma^{r(p-1)} Z_p$ in the even case, by the inclusion of a fiber at a point, and zero in the odd case. The suspension shift in this expression is taken **primewise**.

To verify this, fix $b\ge2$ and first omit $Z$. Write $r=2q$ or $2q+1$. For $q<0$ use $(D_T)^{-q}$ for $T^{2q}$ by §6.2. The augmentation from the orbit bar of $E_{b+}\wedge T^r$ to its actual orbit spectrum is an equivalence on a free orbit and hence on the finite free filtration. The comparison commutes with the successive join inclusions. Over a chosen lift of a join simplex the label is the underlying shifted sphere with its free spectral slots. A change of lift acts by the specified group action. Thus the quotient is a finite cell spectrum with finite labels, in relative degrees $0,\ldots,b-1$ after subtracting $r(p-1)$.

Ordinary homology has one orientation row, giving the free join chains with determinant twist after taking orbits. The augmented join complex is exact in dimensions below $b-1$ by the tensor formula for joins. In that range we obtain group homology by extending the partial resolution. Write $H=C_p$ and $K_0=G/H=\mathbb F_p^\times$. The $H$ resolution in characteristic $p$ has differentials alternating $g-1$ and $(g-1)^{p-1}$. A multiplier $a$ takes $g-1$ to $(g-1)(1+\cdots+g^{a-1})$. A semilinear lift in degree $j$ uses the latter parenthesis to power $\lceil j/2\rceil$, by checking the two differentials in the truncated group algebra. After augmentation the character has this exponent or its negative, according to the duality convention. The sign of the affine permutation restricted to the multipliers has exponent $(p-1)/2$ by the Vandermonde determinant.

Passage from $H$ to $G$ takes $K_0$-coinvariants in homology, or invariants in cohomology. Indeed use $EH\times EK_0$ with the multipliers acting on $EH$ through their action on $H$. This is a free contractible $G$-resolution, comparing with the original one by projections from their product. Take the two orbit bars successively. The multiplier bar reduces to coinvariants by the averaging contraction over $\mathbb F_p$ or $\mathbb Z_{(p)}$. In the fixed low range for sufficiently large $p$ only the degree-zero group remains for even $r$, and nothing for odd $r$. The local integral vanishing follows by finite generation and the universal coefficient sequence.

In the even case cone off the indicated point fiber, using the identity vertex of the first join slot consistently. The additional relative cell is in degree one. In the odd case take the entire spectrum. Either remainder has top relative cell dimension at most $b-1$ and is connective in that relative degree by first Hurewicz. Its transition to the remainder for $b+4$ is null since the target is connective in relative degree $b+3$, by induction on the source cells. In the local replacement of the target search for this path on the entire finite source. This gives a numerical program on a tail for each fixed $b$. Smashing the null with arbitrary $Z_p$ proves the assertion, even in the absence of a common lower bound on $Z_p$.

**The coefficient of the untwisted point.** The sphere $S(V)$ has a finite equivariant triangulation by the boundary of the permutation simplex and is free over $H$. In mod-$p$ cohomology of its $H$ quotient the same partial resolution gives dimension one in degrees $0,\ldots,p-3$. In top degree $p-2$ the comparison is injective from group cohomology by extending the partial resolution, and the dimension is one by Euler characteristic zero. All the positive degrees through $p-2$ have nontrivial multiplier weights. Averaging leaves just the unit. Thus $J_{hG}\to S$ is a local equivalence by the universal coefficient sequence, degreewise finite generation and connective Hurewicz.

Compute $\mathcal F(J^\vee\operatorname{Tr} Z)$ by maps out of $J$ into $\operatorname{Tr} Z$, with the $EG$ domain retained. This is the ordinary program calculation from $J_{hG}$ into $Z$ by orbit adjunction. Here the finite-label comparison $J^\vee\wedge Z\to F(J,Z)$ in the stable calculation follows on finite cells, with replacements as detailed below. The augmentation identifies this term with $\mathcal H(Z)$ via constant classes, with evaluation at a point as inverse. The dual Euler triangle $T^{-1}\to1\to J^\vee$ identifies $\mathcal P_{\rm orb}(J^\vee\operatorname{Tr} Z)$ with $\mathcal H(Z)$ by the preceding parity calculation, using the point and the unit of $J^\vee$. With these identifications the first arrow of (15) acts on homology as
$$
 a_G=p(p-1):H_*\mathcal H(Z)\longrightarrow H_*\mathcal H(Z).
 \tag{16}
$$
Indeed (15a) sums $|G|$ copies of the constant-unit class after evaluation. At each fixed sphere parameter the equality with this program scalar is witnessed by finite-source comparison. There is no sum with a variable number of terms in a single germ chain.

**The norm on the varying sphere.** Put $L_q=T^{2q}$, $X=L_q\wedge J$, $d=2q(p-1)$ and $m=p-2$. Choose a point of $S(V)$ and use it to include $i:\underline L_q\to\underline X$. We claim that the point in partial orbits followed by the norm gives an equivalence
$$
 \mathcal H(\underline L_q\wedge Z)\longrightarrow
 \mathcal F(X\wedge\operatorname{Tr} Z).
 \tag{16a}
$$
The point already identifies this source with $\mathcal P_{\rm orb}(X\wedge\operatorname{Tr} Z)$. Indeed projection off $J$ is a partial-orbit equivalence by the Euler triangle since $T^{2q+1}$ has odd exponent. The point maps to the prescribed even generator. To prove (16a) we will test one specified ordinary map for all primes. This avoids taking a prime-dependent number of extensions in the germ calculation.

The finite $X$ has the form $F_A U$ for a finite simplicial label $U$, carrying along the action including permutations of $A$. Take $DX$ to be a cellular model of $F(X,S_{\rm loc})$. At slot $B$ the latter uses maps from the finite label $U$ into $S_{\rm loc}(A\sqcup B)$. Thus evaluation $DX\wedge X\to S_{\rm loc}$ is a program. For a functorial ordinary local replacement $X'$ of $S_{\rm loc}\wedge X$ the map
$$
 X\wedge DX\longrightarrow F(X,X')
$$
adjoint to evaluation and the replacement is an underlying stable equivalence. In fact for the finite input $V'$ the same map from $X\wedge DV'$ to $F(V',X')$ is inverse suspension on the free shift of a sphere. Cell induction using the two contravariant exact sequences proves it for any finite free label, in particular $V'=X$. This verification is an induction at the individual prime. The map itself is the single evaluation formula.

Lift the represented identity $X\to X'$ through this comparison on the free resolution of the unit, using local replacements and §2. This gives a coevaluation in the equivariant program calculation. One triangle identity is the chosen comparison to the identity. For the other, test endomorphisms of $DX$ by composing with evaluation against $X$. This is injective on classes by finite-label adjunction and $DX\simeq F(X,S_{\rm loc})$. After that composition the required equality is the first triangle identity. Compositions use the diagonal of the free parameter. Thus tests into $X\wedge\operatorname{Tr} Z$ identify, by evaluation and coevaluation, with tests out of $DX$ into $\operatorname{Tr} Z$, and hence with ordinary maps out of $(DX)_{hG}$ into $Z$. Include the testing sphere on the source for any other degree. No internal mapping spectrum on the countable source $DX$ is required.

Let $\beta:\operatorname{Tr}\underline L_q\to X$ be (15a) after $i$. Its adjoint is the pairing
$$
 \underline L_q\wedge(DX)_{hG}\longrightarrow S_{\rm loc}.
 \tag{16b}
$$
Tensor the roof for $\beta$ with $DX$, take homotopy orbits, evaluate and augment the orbits of the trivial sphere. This gives a numerical roof of ordinary maps. The adjoint for $\beta\wedge\operatorname{Tr} Z$ is (16b) tensored with $Z$ and followed by the unit comparison, since (15a) carries along the trivial factor. Thus it suffices to prove that (16b) is a stable equivalence.

The dual Euler triangles give $DX\simeq\Sigma T^{-2q-1}\wedge J$. Work in ordinary $\mathbb Z_{(p)}$ homology. Relative to the shift $1-(2q+1)(p-1)=-d-m$, the $H$-orbit calculation is the homology of $S(V)/H$ on the orientation row. The determinant is trivial on $H$. The underlying-to-orbit map on this row is induced by the covering projection. Indeed over each lifted cell the orientation generator is unchanged by changing the lift by $H$, so projection identifies the translates of each cell. In degree $m$ this map multiplies by $p$ up to a unit. To see it integrally use oriented facets in a subdivision small enough that each closed simplex misses its nonidentity $H$-translates. The adjacent boundary equations require equal oriented coefficients on all top facets, before and after quotient, since the facet adjacency graph is connected. The quotient is orientable because translations are even permutations. Each quotient facet has $p$ lifts. The sum of the oriented facets generates top homology in either case.

On passage to $K_0$-coinvariants the top class survives. The complement acts by the permutation sign on the boundary of the permutation simplex, times the same sign from the odd determinant twist. In lower relative degrees $0\le j<m$ the mod-$p$ calculation has no invariants. The multiplier exponent is $\pm\lceil j/2\rceil$ shifted by $(p-1)/2$, nonzero modulo $p-1$. There are no higher relative degrees. Finite generation and the universal coefficient sequence therefore give $H_*((DX)_{hG};\mathbb Z_{(p)})=\mathbb Z_{(p)}$ in degree $-d$ alone. The map from $DX$ is multiplication by $p$ up to a local unit in that degree.

Precompose (16b) by the underlying-to-orbit map on its second factor. The value on generators in degrees $d,-d$ is $|G|$ up to a unit. Indeed (15a) sums the translates of the point inclusion. All give the same generator since $S(V)$ is connected and $L_q$ has trivial determinant twist. Evaluation pairs this generator with its dual with value one, using the unit of $J^\vee$ and the dual of the sphere $L_q$. It follows that (16b) itself acts by a local unit, since $|G|=p(p-1)$ in the free rank-one ordinary homology group. Both sides are bounded below at each prime, so §3 proves the stable equivalence. Apply the free cellular comparison to this specified roof to obtain the comparison on program tests. It remains valid after tensoring with arbitrary $Z$ by the flat replacements. This proves (16a).

For odd $r$ apply (16a) with $2q=r-1$. Since $T^r J^\vee\simeq\Sigma T^{r-1}J$, exactness of (15) now gives
$$
 \mathcal J(T^r J^\vee\operatorname{Tr} Z)=0\qquad(r\ \text{odd}).
 \tag{17}
$$

### 7.3 Arbitrary coefficients and the multiplicative comparison

Write $\Psi(Z)=\mathcal J(J^\vee\operatorname{Tr} Z)$ and $\mathcal L=\Psi(\mathbf1)$, with product from the diagonal of $J$. By (15), (16) and regularity of $\varpi$ in §4.1, $H_*\mathcal L$ is $D/\varpi$ concentrated in degree zero. The constant unit map induces the quotient map. A chosen null of the cycle $\varpi$ therefore gives a quasi-isomorphism of algebras
$$
 D^\bullet//\varpi=D^\bullet[\chi],\qquad |\chi|=1,\quad d\chi=\varpi
 \quad\longrightarrow\quad \mathcal L .
$$
Here $//$ denotes a free null attachment. Its underlying module is the two-term multiplication cone since the null generator is exterior over the rationals. External multiplication gives
$$
 (D^\bullet//\varpi)\otimes_{D^\bullet}\mathcal H(Z)
          \longrightarrow\mathcal J(J^\vee\operatorname{Tr} Z).
 \tag{18}
$$

To specify the map, use the $A_p$-module convention of §4.3. Constant maps on $J$, the $EG$ augmentation and the empty join stage give the map from $\mathcal H(Z)$ to $\Psi(Z)$. This construction before (7) gives a map also on the two square-zero extensions with module parts $\mathcal H(Z)$ and $\Psi(Z)$ over the respective unit calculations. Applying (7) in extra degrees zero and one gives a strict $D^\bullet$-linear map into the $\mathcal L$-module. Compose with the indicated action of $D^\bullet//\varpi$ to obtain (18). For algebra inputs use the same maps on algebras and the product, with the module comparison of §4.2. The map is natural and exact. Indeed on a cofiber diagram the comparisons of the two termwise chain cones to the corresponding quotients use their projections. These are quasi-isomorphisms by the argument of §4.3 on the free tests, here also with $EG$ and the finite $J$ label, and then by the join colimit. The reduced module replacements preserve the zero composites. Tensoring with the two-term free module on the left is exact.

We check the equivalence also with a fixed ordinary word $O$ on the source of both tests, possibly of prime-dependent degree. In that case write $\mathcal H_O(Z)$ for the ordinary maps out of $O$, and $\Psi_O(Z)$ for the same replacement of the source by $\operatorname{Tr}O$ in $\Psi(Z)$. Equation (16) holds for these tests by moving the ordinary sphere dual to the coefficient, using the free shift and signed pair evaluations of §4.3. Thus either side $\Theta(Z)$ of (18) with this source has a natural exact sequence
$$
 H_k\mathcal H_O(Z)\xrightarrow{a_G}H_k\mathcal H_O(Z)
 \longrightarrow H_k\Theta(Z)\longrightarrow
 H_{k-1}\mathcal H_O(Z)\xrightarrow{a_G}H_{k-1}\mathcal H_O(Z).
$$
On the left rescale the cone by the unit $p-1$. At $Z=O$ the source identity generates $D$ in degree zero before reduction and there are no other homology groups, by cancellation. Its constant image generates the quotient on the right by (15) and (16). Hence (18) is an equivalence on $O$, on its fixed suspensions, and by exactness on finite sums and cones of these shifts.

Every class on either side at $Z$ factors through such a finite object. Its connecting image is a shifted $O$-class $y$ in $Z$ killed by $a_G$. A witnessed null extends the representative to the cone on $a_G$ of that shifted sphere. The bottom class of this cone is killed by $a_G$ and hence lifts in the exact sequence of the functor for the cone. Subtract the image of this lift. The remaining class comes from an ordinary shifted $O$-class. A wedge of the two finite objects suffices. This proves surjectivity.

For injectivity, a class on the right at a finite object $W$ dying in $Z$ can be killed in a finite enlargement over $Z$. First attach a cone on its connecting image using the actual null in $Z$. In the resulting object the class comes from an ordinary class $u$ whose image in $Z$ is $a_G v$. Wedge on the shifted sphere representing $v$ over $Z$, then attach a cone on $u-a_G v_{\rm new}$ using the null of its image. The right-hand class is now zero. Given a class on the left mapping to zero, factor it through a finite $W$, apply this enlargement to its image and use the equivalence on the enlargement. This proves injectivity. The test $O$ will be the unit or the ordinary sphere of the fixed formal weight $Fi$. All attachments use fixed chain shifts relative to that sphere. The proof identifies the external product without requiring a multiplicative map of norm triangles.

**Removing the source twist.** Over $J$ every rank-zero virtual difference of the complex spheres in use has a degree-one section, meaning a stable map from the twisted $J$ to the local unit of fiber degree one. Work first over the free $H=C_p$ quotient. Choose degree one on zero-cells, compatible along one-cells by orientation. At a cell of dimension $j\ge2$ the obstruction is in the stable stem $j-1$, and the relative ambiguity at dimension $j\ge1$ is in stem $j$. All these positive stems through $p-2=\dim S(V)$ vanish by (5). This is the disk boundary lifting calculation on each chosen free orbit cell, with the same calculation relative to the ends for a path. Free inverse shifts cancel in these tests. The opposite twist gives an inverse by uniqueness of the product section.

For either $Y_+=J$ or $Y_+=J_4$ in §10, the nonbase part is free under $H$. On restriction, $W\wedge Y_+$ for a finite signed word $W$ has a finite free cellular presentation. Untwist at the representative of each orbit cell, including the action on spectral slots. Insert an ordinary neutral pair for positive support if necessary. The augmentation from its free resolution is an underlying equivalence between free cellular models. The tests and relative homotopies on restriction are thus computed on this finite source by §2. In particular a primewise existence proof of a map of given fiber degree gives a numerical search, using a comparison on that fiber to verify the degree.

Restriction to $H$ is injective on the groups of program classes. Indeed restriction followed by transfer back is precomposition by the diagonal into coinduction on the source, the inverse of the finite wedge-to-product comparison, and the induction counit. Its underlying degree is $p-1$, so the free-resolution lifts invert this endomorphism on program tests. Conversely restriction after transfer is the sum over $K_0$ of the translates, by the coset projections. An invariant restricted class lifts by transferring and dividing by $p-1$ via the local degree comparison. The comparisons with the translates and the equality after division can be witnessed on the finite free $H$-source. A single procedure given $p$ finds these finitely many witnesses. This injectivity argument works for any target, including a specified join stage.

For $J$ the degree-one class is invariant by uniqueness and orientation. Transfer the opposite class in the same way. The product is one on restriction and therefore on $G$-program classes. For $J_4$ use the normalized Thom orientation and its inverse of §10.1. The full $EG$ domain is used only for the specified comparisons of equivalences and the actual transfer construction.

**Joint grading.** Keep the ordinary $\delta$ axis shared and use two copies of the first and last axes of $I$. Use (11) on the first copy and ordinary spheres on the second, with the combined index for the coefficient weight. More explicitly, at $(\lambda_1,m_1;\lambda_2,m_2;\delta)$ the source uses the permuted and Euler factors for $(\lambda_1,m_1)$ and the ordinary sphere of $F(\lambda_2,\delta,m_2)$. The target coefficient is at $p(\lambda_1+\lambda_2)+\delta$. Signed block substitution for $F$, reversing signs for negative coefficients, gives the arrows on matched words. Use the ordinary $\delta$ word and its neutral color in common. This gives the two embeddings from the permuted and ordinary calculations with $J^\vee$, agreeing on $\delta$.

In the common unit calculation of §6.1 choose degree-zero cycles $c_\alpha$ by (7) for the exchanges of generators of $\Lambda\oplus\mathbb Z$ at difference indices $(\alpha,-\alpha)$ with $\delta=0$. The two spheres there have total ordinary dimension zero by (10), with complex twist. The sections just proved give these cycles and their inverses on homology already before the join. Carry them by the actual unit maps. Regrade by the sum of the two copies, keeping direct sums over the difference directions, and adjoin exterior nulls for $c_\alpha-1$. In one such direction multiplication by $c_\alpha-1$ is injective on chains by the least difference grade of a finite sum. Its cokernel is the filtered colimit under multiplication by $c_\alpha$. These maps are quasi-isomorphisms, so inclusion of any one grade is an equivalence to the null attachment. Iterate over the other directions, whose actions commute in the strict model and remain invertible on homology. Thus both original embeddings into the resulting quotient are equivalences of algebras, equal on the shared ordinary direction. Together with (18) at the ordinary word of $Fi$, this gives a multiplicative comparison using only finitely many section choices.

### 7.4 One and two Euler factors

For $s=1,2$ the dual Euler cofiber $T^{-2s}\to1\to J_{2s}^\vee$ identifies
$$
 (B(X)//t^s)_i
 \ \simeq\
 \mathcal J\big(W_i^\vee\wedge J_{2s}^\vee\wedge
                    {\rm Tr}X_p(p\lambda+\delta)\big).
\tag{19}
$$

Use the cotensors of the replaced targets by $J_{2s}$ with the diagonal product, so the map $\iota$ from $B(X)$ and the restriction to the smaller sphere use literal precomposition. Write $L=T^2$ and $c=e(-,a_2)$ for the represented point of (12), using the evaluation $e$ of §6.2. On $\partial Q^{2s}$ use the cofiber null $v\mapsto[b_r(v)]$ of §6.1 from the apex to the basepoint. After evaluation in the $s$ ordered pairs use minus its oriented chain for $n_s$, so $dn_s=\iota(c)^s$. On $v\mapsto(v,o,o)$ with $o$ the apex, the path for $s=2$ is precisely the first path with the last two entries at the apex. It follows that $n_2$ restricts to $n_1\iota(c)$ in the binary identity order. The same $EG$ variable is duplicated by its diagonal throughout.

We check the particular cone map. At the raw permutation-operad level use right products in that same order. At a fixed index $i$ use a word $W$ for $i-s\tau$ and the word $W D_T^{\wedge s}$ for $i$, writing juxtaposition for smash. The map from the chain cone sends
$$
 b\longmapsto \iota b,\qquad
 \operatorname{susp}(u)\longmapsto (-1)^{|u|}(\iota u)n_s ,
 \qquad d\operatorname{susp}(u)=u c^s-\operatorname{susp}(du).
$$
The sign results from moving the interval chain past the total degree of $u$. The point $c$ and the path $n_s$ have bar degree zero and all stabilization shifts are even.

Precompose the test on $W$ by adjoining $s$ evaluated pairs to obtain the test on $W D_T^{\wedge s} L^{\wedge s}$,
$$
 (w,d,\ell)\longmapsto u(w)\,e^{\wedge s}(d,\ell),
$$
multiplying the unit values. This is an equivalence after stabilization by §6.2. Precomposition by $a_2^{\wedge s}$ on the last label gives $u c^s$ literally. The cofiber homotopy gives $(\iota u)n_s$ with the indicated orientation. Thus the chain map just given is the comparison for mapping out of the triangle
$$
 W D_T^{\wedge s} J_{2s}
 \longrightarrow W D_T^{\wedge s}
 \longrightarrow W D_T^{\wedge s} L^{\wedge s}
$$
composed with the equivalence on its source term.

In detail let $Z(U)$ denote the mapping test on $W D_T^{\wedge s}U$. The disk quotient identifies $Z(L^{\wedge s})$ up to equivalence with the path fiber of $Z(S^0)\to Z(J_{2s})$, with path coordinate the indicated cofiber homotopy. The normalized chain comparison from the path fiber to the algebraic fiber uses the initial coordinate and the oriented prism on the path. Over zero in the initial coordinate this is the loop suspension comparison on stable chains, an equivalence by the sphere test of §§3–4. On the initial coordinate it is the identity. Exactness on these fibers proves the assertion for this particular comparison. Keep the join slots throughout and then use the signed-word equivalence of §4.3. The argument uses one simplicial interval at every prime.

In (7) choose $\tilde c$ over $c$ in the common unit calculation and lift $n_s$ with differential exactly $\iota(\tilde c)^s$. Use the same formula for the map of cones in the middle resolution. It compares to the raw map on the left and to the free null attachment on the right, where $\operatorname{susp}(u)$ corresponds to $(-1)^{|u|}u z$ for $dz=t^s$. Both comparisons on cones are quasi-isomorphisms by their two coefficient comparisons. The difference between the restriction of the second lifted path and the first lift times $\iota(\tilde c)$ is a cycle in the acyclic kernel. After commutativization its primitive gives a relative path between the two values of the generator. For difference $dH$ and initial value $v$ use $v+r\,dH+dr\,H$. All these choices pass by the unit to the coefficient diagrams. This proves (19) as an algebra comparison in which restriction is the identity on $B$ and sends the null of $t^2$ to $t$ times the null of $t$ up to the specified relative path.

The fiber of restriction from $J_2^\vee$ to $J^\vee$ is $T^{-1}J^\vee$, since the complement of $S(V)$ in $S(2V)$ is $S(V)$ times the open $V$-ball. In (11) the permuted positive complex slot is $K^{\wedge P}\simeq K\wedge T^2$ by §6.2. The permuted negative slot is its inverse by the full pair evaluation $\lambda_P$. Hence up to an ordinary sphere shift the twisting exponent of $W_i$ in $T$ is $d(\lambda)-2m$. After moving $W_i$ to the target the fiber therefore has odd exponent. By (17) restriction is an equivalence after applying $\mathcal J$. Removing the twist over $J$ and applying (18) gives
$$
 (B(X)//t)_i\simeq Q(X)_i\otimes_{D^\bullet}(D^\bullet//\varpi),
 \qquad
 Q(X)_i=\mathcal H\big(\Sigma^{-d(Fi)}X_p(p\lambda+\delta)\big).
\tag{20}
$$
Use the ordinary signed model for the shifts on the right. The comparison is natural for the actual coefficient maps, preserves products and units and agrees on the ordinary $\delta$-action. For modules use the same pairings. For example tensoring with a finite module of free coefficient shifts commutes with the calculation by the free summand case of §4.3 and exactness. For the constant unit and $M$ the ordinary complexes on the right are the reindexed $h_\Omega(\mathbf1)$ and $h_\Omega(M)$, respectively. These statements are about the indicated calculations, without a claim that general fixed points commute with tensor products.

## 8. Universal coefficients, their realizations and the vanishing estimate

### 8.1 Which objects are realized

Retain $A=h_\Omega(\mathbf1)$ and $M=MU_{(p)}$. The induction uses strictly commutative complexes
$$
 C_j=A[e_0,\ldots,e_{j-1}],\qquad
 |e_i|=1,\quad{\rm wt}(e_i)=w_i,\quad de_i=b_i\in (C_i)_{w_i,0}
$$
where the last indices denote weight and chain degree. In formulas involving chain differential $d$ is distinguished by its argument from the prime-dependent integer degree $d(\lambda)$. Start with $b_0=\varpi$ in the copy of the unit at $w_0$. The $w_0$ grading on a constant object can always be taken as the repetition described in §4.3.

Maintain $h_\Omega(Y_j)\simeq C_j$ as **modules** over $A$, with unit comparison. Given a closed $b_j$, the $A$-linear map on $C_j$ of multiplication by $b_j$ from the free weight shift is realized by an actual map
$$
 \mu_j:S^{d_j}\wedge Y_j\longrightarrow Y_j
$$
on a tail by the finite module comparison of §4.3. The domain is a shifted finite cell spectrum and its normalized module is finite semifree. On the bottom sphere the comparison is the represented class $b_j$. Taking an actual cone realizes the underlying module of $C_{j+1}$, since the exterior adjunction has precisely the two terms of that cone. Comparing nulls as in §4 gives the unit and comparison on the old part. For $j=0$ take the ordinary Moore cone. This construction does not put a commutative ring structure on the primewise finite spectrum. Similarly
$$
 C_j^M=h_\Omega(M)\otimes_A C_j\simeq h_\Omega(M\wedge Y_j)
\tag{21}
$$
is a module comparison by the finite free filtration, agreeing on the unit. Thus statements about images on $M$-homology of the bottom maps can be checked on these complexes. All products on the right side of subsequent layer comparisons involving $C_j$ or $C_j^M$ are products of these algebraic models.

Suppose the cycles through $b_a$ are known, $0\le a<n$. Over $\mathbb Q$ introduce variables
$$
 z_{j,S},\qquad 0\le j\le a,\quad S\subseteq\{0,\ldots,j-1\},
 \qquad |z_{j,S}|=-|S|,\quad
 \gamma_{j,S}=w_j-\sum_{h\in S}w_h
$$
of weight $\gamma_{j,S}$. For exterior words in increasing index order define
$$
 b_j^u=\sum_S z_{j,S} e_S,\qquad de_j=b_j^u .
$$
Define the differential on coefficients by comparing the exterior coefficients in $d b_j^u=0$. In $d z_{j,U}$ each term uses a $z_{j,S}$ with $S$ larger in binary order, and one coefficient from a smaller $j$. Indeed differentiating an $e_h$ replaces index $h$ by indices below $h$. This is triangular for increasing $j$ and decreasing subset. For instance $d z_{1,\varnothing}=z_{1,\{0\}}z_{0,\varnothing}$. Squaring the derivation and using the earlier equations in $d^2 b_j^u=0$ gives $d^2 z_{j,U}=0$ by coefficient comparison. Denote the resulting rational free algebra by $R_a$, and put
$$
 K_a=R_a[e_j:j\le a],\qquad K_{-,a}=R_a[e_j:j<a].
$$
The coefficient expansion of each $b_j$ gives an evaluation $R_a\to A$ by the same equations. For evaluating into the finite sphere model use the restriction to the $\Lambda$ grading. The $K$ modules have a finite free filtration by increasing binary order of the exterior basis.

We also need a larger calculation when, for $j\le a$, the image of $b_j$ in $C_j^M$ is homologous to $u^{(j)}x_j$ coming from the unit, for $u^{(j)}\in D^\times$. This is the detection induction hypothesis. Add closed generators $X_j$ of degree zero and weight $w_j$ and generators $h_{j,S}$ of degree $1-|S|$ and weight $\gamma_{j,S}$ with differential prescribed by
$$
 h_j=\sum_S h_{j,S}e_S,\qquad d h_j=b_j^u-X_j .
\tag{22}
$$
Use increasing $j$ and decreasing subset after the $X$'s. Comparing exterior coefficients gives a triangular differential with square zero as above. Choose the evaluation to $h_\Omega(M)$ by the actual coefficient $u^{(j)} x_j$ and a chain witnessing the equality in the **previous** module $C_j^M$. Use a strict cycle representative for each coefficient and the given evaluation on $R_a$. Write $H_a$ for this algebra and
$$
 K_{H,a}=H_a[e_j,f_j:j\le a],\qquad de_j=b_j^u,\qquad df_j=X_j
$$
with $f_j$ exterior of degree one and weight $w_j$.

The auxiliary positive mass $\sigma(w_j)=3^j$ has $\sigma(\gamma_{j,S})\ge(3^j+1)/2$. Filter decreasingly by total order. In the original calculation give $z,e$ order one. In the enlargement double those orders, give $X,f$ order two and $h$ order one. Doubling is just reindexing the old filtration by $\mathcal F'_s=\mathcal F_{\lceil s/2\rceil}$ and does not change the unfiltered input. Products respect orders. The coefficient differentials increase order strictly. In the associated graded only $de_j=z_{j,\varnothing}$ and, in the enlargement, $df_j=X_j$ remain. There are only finitely many orders and monomials at a fixed weight, by the positive masses. The unfiltered test is the term at zero.

### 8.2 Actual coefficient diagrams

The power (14) requires actual commutative inputs on a tail of primes. Construct $R_{a,p}$ by the positive free diagram procedure of §2.3. The argument works for both coefficient algebras. Denote the rational free algebra currently being built by $R$ and its actual version by $R_p$. Multiplication by the unit and the named generator choices give the comparison
$$
 D^\bullet\otimes_{\mathbb Q} R\ \simeq\ h_\Lambda(R_p)
\tag{23}
$$
in every fixed filtration order and fixed weight, together with the evaluation maps. Here $h_\Lambda$ uses the actual target grade of $R_p$. All comparisons in (23) are in germs.

Apply (7) **with free steps** for the descending filtration, indexed as in §2.3. At an order $s$, in any weight, a witnessed disk, cycle or cycle with chosen target null gives a generator at that order. Its occurrences at lower orders are supplied by the representable step. The triangular differential lands in at least the specified order. The free words at order $i$ are precisely the words of total order at least $i$. This includes the empty word at $i\le0$. For a module give the same construction the extra nonnegative degree of §4.2. The finite-mass proof of (7) works at each order since permutation and operad differential preserve total order on words. The comparison to the original filtered bar is a surjective quasi-isomorphism in each color by the construction there. In particular both free models have injective filtration arrows. These constructions still use finite words and the original predicate table. The ordinary unfiltered resolution maps naturally to order zero of the step resolution by using order-zero labels. This is an equivalence there, by comparison with the identity on the original bar. Doubling orders also compares naturally, assigning a generator at $s$ to its label at $2s$. The image of the initial filtration under doubling has term $\mathcal F_{\lceil i/2\rceil}$ at order $i$, and the comparisons are equivalences componentwise.

Here are details of the comparison on quotients. Write $Z=h_{\mathrm{raw}}(X)$ for the chain bar before (7) for a filtered spectral coefficient with monomorphic filtration maps, and $Z'=h_{\mathrm{raw}}(\operatorname{gr}X)$ with an ordinary positive local extension of the quotient diagram. There is a multiplicative map
$$
 \operatorname{gr}P(Z)\ \longrightarrow\ Z'
$$
on the permutation-operad side. Use $P(Z)_s\to Z_s$ followed by projection to the normalized calculation of $X_s/X_{s+1}$. The composite kills $P(Z)_{s+1}$ literally, because the spectral projection collapses $X_{s+1}$ before the quotient's local extension. The cofiber sequences and exactness of the sphere tests show that this map is an equivalence. On the other side $\operatorname{gr}P(Z)\to\operatorname{gr}P_{\rm c}(Z)$ is an equivalence since the two order inclusions are injective and (7) holds at both orders.

One can keep a strict projection on the commutative side as well. The underlying graded permutation-operad algebra of $\operatorname{gr}P(Z)$ is free on the step generators, with words of total order exactly $s$ at order $s$. The generator differentials retain the terms of exactly the same order, still triangular. Lift the displayed map through $P(Z')\to Z'$ by choosing a graded lift of each generator and correcting its differential in the acyclic kernel. Each request uses the finite tree of earlier terms in its boundary. Take the first witnessed lifts and corrections in the enumeration of §4.1, relative to its single predicate table. Changing the operad to $\mathrm{Com}$ gives a quasi-isomorphism
$$
 \operatorname{gr}P_{\rm c}(Z)\longrightarrow P_{\rm c}(Z')
$$
by (7), since taking words of exact order commutes with this change on free graded algebras. The composite from $P_{\rm c}(Z)_s$ represents the original projection by construction. The same proof with the extra module degree preserves the action. Along an arrow of diagrams the two lifts of the same raw map agree up to a path over that map. Extend such a path one generator at a time with both endpoints prescribed. The correction complex is the acyclic kernel of $P(Z')\to Z'$ tensored with polynomial forms vanishing at both endpoints. The latter forms retract onto the span of $ds$ by integration, with homotopy $ds\,g\mapsto\int_0^s g-s\int_0^1g$. Thus the correction complex is acyclic, also when the earlier paths are fixed.

In particular an attached disk in order $s$ with boundary coming from order $s+1$ lifts to $P(Z)_s$ with the prescribed lifted boundary. Any correction from order $s+1$ vanishes on the quotient. Thus the associated graded comparison takes the relative generator to the class of the projected disk. In (24) we keep the projection of the whole boundary comparison, including its path.

Suppose the previous generators have been attached. For a generator of weight $\gamma$, chain degree $v$ and order $s$, the proposed differential is a cycle in order $s+1$ in the old object. By the previous comparison at that color it can be represented by a sphere of degree $d(\gamma)+v-1$, with a comparison path in that stronger order. Take a positive finite free representative, for example $F_m S^{2m+d(\gamma)+v-1}$ for $m$ sufficiently large, and map it to that level of the old positive local target. If a weight sphere is needed in its source use the signed evaluation comparison with this free shift. The sphere is null-attached at order $s$ by a free algebra cone. The attaching arrow to $\mathcal F_s$ factors through $\mathcal F_{s+1}$ by construction. Take the new algebraic generator to the chain of the attached null corrected by the already chosen boundary comparison. This gives (23) as a map on the extended free algebra using (7), preserving the old map. The correction is in strictly higher order and therefore the new generator maps to the canonical relative generator in the associated graded.

For each closed $X_j$ in the enlargement take the **zero** attaching map in order three and the zero boundary comparison. Its free cell in order two gives an actual generator
$$
 \chi_j:F_1 S^{d_j+2}=S^{w_j}\wedge F_1 K
        \longrightarrow (\mathcal F_2 H_{a,p})(w_j),
$$
where $K$ in this formula is the stabilization sphere. With one neutral pair and empty stabilization index, $\chi_j$ is a vertex of the raw bar. Lift its degree-zero cycle through $P(Z)_2\to Z_2$ and send $X_j$ to the image of this lift in $P_{\rm c}(Z)_2$. In the ordinary resolution $P(Z_0)$ lift the **same vertex** after inclusion to order zero. In $P(Z)_0$ the image of this second lift and the first lift restricted to order zero differ by a boundary in the acyclic kernel over $Z_0$. This gives the comparison path on $X_j$ after commutativization. On the remaining free generators lift along $P_{\rm c}(Z_0)\to P_{\rm c}(Z)_0$ relative to the previously chosen maps and paths, using §4.2. Thus the ordinary input to (14) uses the specified vertex even before Euler inversion.

We verify (23). In a positive cellular filtered algebra starting with representable steps, the filtration arrows are monomorphisms. In the support description of §2.3, increasing the required order simply restricts the residual coefficient at the same words. Thus the relative quotients at order $s$ are obtained by taking the residual coefficient modulo its next order. A new boundary landing in stronger order becomes the zero boundary in that quotient. Consequently in the associated graded the extension is the free graded attachment with trivial boundary. Equivalently filter by number of new inputs and use the tensor cube of the filtration-arrow cofibers. On representable steps their product is the step at the sum of orders. This gives the same description and the multiplicative comparison on all finite extensions. Intermediate positive local replacements do not change the calculation since they are equivalences at each filtration color and hence also on the successive cofibers. In applying these assertions after replacement, the relative quotient calculation (4) also proves boundedness up to equivalence. For a newly attached variable the $l$-th relative term takes the old coefficient at weight $\gamma'-l\gamma$ and order $s'-ls$. If $l\sigma(\gamma)>\sigma(\gamma')$ this is stably zero. By induction there are no nonzero terms for $s'$ above twice the mass at that weight. An infinite list of stably zero relative terms cannot contribute a new homotopy class, by finite support on the successive union. Thus the filtration exact sequences used at a fixed prime and weight have a finite effective range even if the replacements themselves have extra cells.

There is a small point about the unfiltered term at order zero. For every $u\ge0$ the map
$$
 \mathcal F_0 R_p(\beta)\longrightarrow\mathcal F_{-u}R_p(\beta)
$$
is a stable equivalence at each prime of construction and every weight $\beta$. The same holds for the module. It is initially the identity. For an actual algebra generator at nonnegative order $s$, the arity-$l$ comparison in (4) uses the old coefficient map between orders $-ls$ and $-u-ls$ at the residual weight. That is an equivalence by the preceding stage and two-out-of-three. The positive symmetric-power quotient preserves the comparison by the bar and support arguments of §2.3. Use the cofiber sequences and finite supports in the arity filtration. Intermediate local replacements preserve the assertion by their objectwise equivalences. The module proof uses the one-generator quotient, and doubling orders preserves the assertion too.

In particular a filtered free module cell placed at weight $\alpha$, order $s$, when evaluated at order zero, is compared with a free module cell over $\mathcal F_0 R_p$ by the coefficient inclusion at the residual weight from order zero to order $-s$. This is an equivalence even in the moving weight used below. Under that comparison its attaching map is obtained from the prescribed generating map by following the order-$s$ inclusion to order zero. The forgetful comparison for a filtered cone thus uses an equivalence on the relative free term at **all** weights. This supplies the unfiltered free-cell step of (29) even when the chosen local replacements have introduced extra cells at negative orders.

For a fixed $\gamma'$ all relevant multiplicities are bounded independently of $p$. The prime eventually exceeds all of them. By (4) an associated graded monomial is the smash of the homotopy-orbit powers of its sphere generators. The latter, through the fiber inclusion, are ordinary sphere powers for even-degree inputs and zero for odd-degree inputs of multiplicity $\ge2$. Indeed the ordinary orientation row has just the coinvariants by averaging, and the odd case is killed by a transposition. Use first Hurewicz on the bounded-below cofiber. The multiplication on the surviving generators is exactly concatenation of the fibers. This proves (23) on the associated graded and then in every filtration by exactness. The lower-dimensional or negative nominal sphere degrees are harmless since each fixed summand has an explicit suspension shift. Equivalences on the computed sphere groups use finite-source search on the applicable tail.

Extend the evaluation to the constant primewise sphere algebra at each free attachment as in §4.3. Give the target its constant filtration at all orders. The boundary is null there since the algebraic coefficient value has the prescribed differential. Choose an actual null on the generating sphere and correct its relative homotopy class by the difference in the next degree. This matches the prescribed evaluation up to the specified algebraic path. Continue relative to that path by §4.2, using the common subgrading comparison there when restricting $h_\Omega$ to $\Lambda$. The free adjunction gives a map of whole diagrams.

Extend the evaluation across $H_{a,p}$ into the constant $M$ diagram under the composite on $R_{a,p}$ with the sphere-to-$M$ unit. On $\chi_j$ prescribe an actual representative of $u^{(j)}x_j$ at the indicated positive free level, available by §4.3. Keep that choice on the subsequent attachments. A difference by a boundary from the cycle used in (22) enters its evaluation path. Use the chosen chains of (22) for the $h_{j,S}$ as above. Similarly the evaluation of $R_{a,p}$ extends the old one on $R_{a-1,p}$ strictly. Doubling orders leaves the old unfiltered maps unchanged. This construction takes a common cutoff for the finite list of generator choices and homotopies. The assertions of (23) at arbitrary fixed weights do not enter this maximum.

### 8.3 Actual modules and leading entries

Construct the primewise module $K_p$ for $K=K_a$ or $K_{H,a}$ over its actual coefficient $R_p$. Its fixed-weight comparison is $D^\bullet\otimes K\simeq h_\Lambda(K_p)$. One must keep additional data to compute in a weight growing with $p$.

Use the triangular order of exterior basis words, interleaving $e_j,f_j$ when appropriate and with the lower indices preceding the higher ones in the list of bits. A differential of a basis word only uses earlier words, in at least its order. For the **associated graded** keep an increasing flag of modules $L_q$, corresponding under the algebraic comparison to words of exterior length at most $q$. Keep one map from the largest term to the associated graded, an equivalence, and use its restrictions on the smaller terms. After an intermediate local extension compose this map with the induced equivalence on associated gradeds. The original filtered attachments need not respect exterior length, since their higher-order terms can have greater length.

Start at length zero with the unit, using the positive free representative of §4.3. For a word of length $q>0$, weight $\alpha$ and order $s=q$ or $2q$, attach the free module generator of dimension $d(\alpha)+q$. The prescribed algebraic boundary lies in $\mathcal F_s$ of the old module and projects to the indicated leading expression in $L_{q-1}$ of the associated graded. Lift at this generating weight to the homotopy pullback
$$
 (\mathcal F_s K_{\rm old,p})_\alpha
 \ \times^h_{(\operatorname{gr}_s K_{\rm old,p})_\alpha}\
 ((L_{q-1})_s)_\alpha .
\tag{24}
$$
The algebraic boundary and its leading expression have equal images in the middle complex. Use this equality as the specified path. By the finite pullback comparison of §§2 and 4 this gives an actual boundary, a leading map into the shorter part and a homotopy comparing their projections. The choice of homotopy matters when two words have the same weight.

Here is the compatibility for successive attachments. In a generating color denote the three complexes by $A_*\xrightarrow{\pi}G_*\xleftarrow{\iota}L_*$, suppressing the shifts. A degree-$d$ cycle of the mapping fiber for (24) is
$$
 (a,b,c),\qquad da=db=0,\qquad dc=\pi a-\iota b,
 \qquad |a|=|b|=d,\quad |c|=d+1 .
$$
The sphere comparison realizes the class of the **whole triple**. Indeed the two projections and the oriented cylinder of the comparison path give the map from the normalized pullback to this fiber. The relation for $dc$ is the cylinder boundary formula, and the long exact sequences give the isomorphism on homology.

For a cone on this triple adjoin $x,y,z$ in degree $d+1$ at $A_*,L_*,G_*$ respectively, with
$$
 dx=a,\qquad dy=b,\qquad dz=\pi a,\qquad
 \pi x=z,\qquad\iota y=z-c .
$$
These are the maps induced by the chosen path, since $d(z-c)=\iota b$. For a comparison with a primed diagram write $f_A,f_L,f_G$ for the maps on the old parts. Allow homotopies
$$
 dH_\pi+H_\pi d=\pi'f_A-f_G\pi,\qquad
 dH_\iota+H_\iota d=\iota'f_L-f_G\iota .
$$
The map on the fiber sends $c$ to $f_Gc+H_\pi a-H_\iota b$ in the last component. If the new triple differs from the image by the boundary of $(u,v,w)$, then
$$
 a'=f_Aa+du,\qquad b'=f_Lb+dv,\qquad
 c'=f_Gc+H_\pi a-H_\iota b+\pi'u-\iota'v-dw .
$$
Extend the comparison to the cones by
$$
 F_Ax=x'-u,\qquad F_Ly=y'-v,\qquad
 F_Gz=z'-\pi'u-H_\pi a .
$$
Indeed $dF_Gz=\pi'f_Aa-dH_\pi a=f_G\pi a$. The discrepancies $(\pi'F_A-F_G\pi)x$ and $(\iota'F_L-F_G\iota)y$ are $H_\pi a$ and $H_\iota b+dw$, respectively. Hence extend the old homotopies by $H_\pi(x)=0$, $H_\iota(y)=w$. Extend from the generating color by free module adjunction, with $H(r x)=(-1)^{|r|}rH(x)$ for a homotopy. The exact sequences show that all three cone maps are equivalences whenever the old maps are.

Take the filtered cone. Keep $L_j$ for $j<q$ and for $j\ge q$ attach along the same leading map through $L_{q-1}$. Use one cone, comparison and homotopy on all levels where the new word occurs. The path of (24) identifies the largest term with the associated graded of the new filtered cone. Only $L_q/L_{q-1}$ gains a free summand, with the named generator since the corrections lie in the old parts. This proves the induction for the additional filtration and the original fixed-weight comparison by §4.3.

With $L_{-1}=0$, project the new boundary to $L_{q-1}/L_{q-2}$. Its entries on the free summands are the signed multiplications by $z_{j,\varnothing}$ or $X_j$ of the algebraic Koszul differential, and zero elsewhere. This follows at the generating color by (24) and injectivity of the fixed-color comparison. The free module adjunction extends the finitely many equality homotopies to maps of whole modules. Thus these entries, including all the zeros, hold on one tail at **every** weight.

### 8.4 The symmetric group bounds

Fix $\lambda,\delta\in\Lambda$ and use the moving weight $\beta=p\lambda+\delta$. Set $C=1+\max(0,\sigma(\lambda))+|\sigma(\delta)|$. By positivity every variable multiplicity $k$ is at most $Cp$, hence $k<p^2$ for $p>C$. The bounds are proved in ordinary homology at each prime, before taking germs. For $k=lp+b$, $0\le b<p$, a Sylow subgroup of $\Sigma_k$ is $P_0^l$ with $P_0=C_p$ on its $p$-blocks. Its normalizer quotient is
$$
 \big((\mathbb F_p^\times)^l\rtimes\Sigma_l\big)\times\Sigma_b.
$$
Restriction to this Sylow in mod-$p$ cohomology with trivial or sign coefficients is injective with image the normalizer invariants. Indeed transfer after restriction is the prime-to-$p$ index. Restriction of a transfer decomposes over double cosets, by summing the homogeneous bar translates. Intersections proper in the elementary abelian Sylow have transfer zero since restriction onto any subgroup is surjective by linear retraction, and transfer after restriction multiplies by the index. The sign is trivial on the Sylow since $p$ is odd. Thus transfer of an invariant restricts to the normalizer index times that invariant, which is invertible. The tensor of the cyclic resolutions in §7.2 now gives the calculation, with the permutation signs from interchanging chain degrees.

Write $\operatorname{Sym}^k(S^d)$ for the homotopy-orbit power. The ordinary homology is the group homology row twisted by $\operatorname{sgn}^d$ shifted by $kd$. In particular it starts in degree at least $kd$. For odd $d$, $b\ge2$ gives zero by the leftover transposition. For $b\le1$ the independent multipliers require character exponent $(p-1)/2$ in each cyclic factor, so the least possible relative degree is $l(p-2)$. Thus the lower bound is
$$
 kd+k-(2C+1).
\tag{25}
$$
For even $d$ consider instead the multiplication map
$$
 S^d\wedge\operatorname{Sym}^{k-1}(S^d)\longrightarrow
                    \operatorname{Sym}^k(S^d),\qquad k\ge1 .
\tag{26}
$$
In cohomology it induces restriction to the block subgroup, since it adjoins a distinguished factor. This is not a transfer. If $b>0$ restriction identifies the same invariants. If $b=0$ write $U=\mathbb F_p\oplus U_+$ for the cyclic multiplier invariants, whose positive degrees start at $2p-3$. Restriction is augmentation of the last factor from $(U^{\otimes l})^{\Sigma_l}$ to $(U^{\otimes (l-1)})^{\Sigma_{l-1}}$. Decompose by the subset of factors in $U_+$. An invariant is determined by one component per size, invariant under its stabilizer, and is restored by taking all its translates over subsets with the Koszul signs. This uses no division by the number of subsets. Discarding subsets containing the last factor gives surjectivity and kernel $(U_+^{\otimes l})^{\Sigma_l}$. The kernel starts in relative degree $l(2p-3)\ge2k-3C$. Thus (26) is injective in homology with cokernel starting at least in degree
$$
 kd+2k-3C .
\tag{27}
$$
The case $k=0$ simply contributes a unit. These statements include arbitrary integer sphere shifts by using the virtual free models. Integer local homology is finitely generated in each relative degree by the finite-group bar. Universal coefficients and local Nakayama followed by first Hurewicz give the corresponding connectivity assertions for bounded-below inputs and their cofibers.

Apply ordinary mod-$p$ homology to the finite $L$-filtration of the associated graded at weight $\beta$ and fixed original order. Its first page consists of the free exterior-word summands. Their adjacent differential has the entries just proved in §8.3. It preserves each finer vector of variable multiplicities, counting a word letter as one copy of the variable it kills. On such a vector this is the tensor of the maps (26) for the killed variables of positive multiplicity, with the source in exterior length one, and the uncut homology factors for other variables. This follows from the block multiplication on the associated graded, the exterior signs and ordinary Künneth over a field. The killed variables are even. The maps are injective and the tensor complex therefore has homology only at length zero, the tensor of the cokernels and uncut factors. No later differential changes this answer. This argument works with just the adjacent entries, so it does not require the vanishing of a family of higher Toda brackets.

For $z_{j,S}$ put $r=|S|$. Its nominal shift relative to $d(\gamma_{j,S})$ is $-r$. Use (27) for $r=0$, (25) for odd $r$, and the uncut bound otherwise. The resulting slope in its multiplicity is at least
$$
 -r+\mathbf1_{r\ {\rm odd}}+2\mathbf1_{r=0}\ \ge\ 2(1-r)=2\nu(\gamma_{j,S}).
$$
Use (27) also for $X_j$. For $h_{j,S}$ the nominal extra degree is $v=1-r=\nu(\gamma_{j,S})$. If $v\le0$, $v\ge 2v$ suffices. If $v=1$ use (25) for the extra unit of slope. With $N_g$ the number of coefficient generators, $E=N_g(5C+1)$ bounds all the errors. Degreewise finite generation and a lower bound follow from the finite products of shifted group bars and the finite effective filtration at that weight. Applying universal coefficients, local Nakayama, first Hurewicz, and the filtration sequences now gives
$$
 K_p(\beta)\quad\text{is }\big(d(\beta)+2\nu(\beta)-E\big)\text{-connective}.
\tag{28}
$$
For a weight with no monomials the assertion holds by the zero object calculation. All the estimates concern finite tables at a prime. The length of the filtration at $\beta$ may grow with $p$.

For $B=B(R_p)$, $R$ acts on the ordinary $\delta$ grades by (23) and the coefficient unit in (11). Combining the free module comparison for $K_p$ with (20) gives
$$
 \left(K\otimes_R (B//t)\right)_{(\lambda,*,m)}=0
          \quad\text{in homology whenever }m>-\nu(\lambda).
\tag{29}
$$
Indeed the tensor uses a finite semifree module over $R$, or its base extension by $D^\bullet$. On each free shift it is just shifting the grade $\delta$ of the coefficient in (20). On a cone it is the comparison of the attaching entries and their nulls, giving the ordinary calculation of $\Sigma^{-d(Fi)}K_p(\beta)$ tensored with the scalar Moore cone. Its connectivity before the Moore cone is at least
$$
 2p\big(\nu(\lambda)+m\big)+2\nu(\delta)-2m-E
$$
by (10) and (28). This goes to positive infinity. In each fixed homotopy degree the null on the ordinary sphere source is found by finite-source search past a cutoff. Thus the germ groups vanish. This uses the order of quantifiers “each fixed index and degree, then a cutoff.” The finitely many **module maps** used in proving (28) were already valid uniformly in the moving weight, which is the other order of quantifiers.

## 9. Normalization by finite cubes

### 9.1 Strict models and a lifting lemma

Use the common cycle $t$ of §6.1 and take functorial surjective quasi-isomorphisms $\widetilde B(X)\to B(X)$ under $\mathbb Q[t]$ on the original commutative models. Start with $\mathbb Q[t]$, add free disks surjecting onto the given algebra and successively null every witnessed kernel cycle. Use all labels as in §4.2, where equality in the original bars and their free resolutions is decidable relative to the fixed table. This keeps the coefficient arrows and the evaluation squares strict. Each model is graded free over $\mathbb Q[t]$ before applying the differential. Hence multiplication by $t^s$ is injective and its two-term null attachment maps quasi-isomorphically to the strict quotient. The comparison from $s=2$ to $s=1$ sends the null of $t^2$ to $t$ times the null of $t$, as in (19). Thus (19) and (20) compute the two reductions and their comparison.

For the ordinary action of (29), insert $R\to h_\Lambda(R_p)$ of (23) into $B(R_p)$ at $(0,\delta,0)$ by the trivial action, $EG$ augmentation and the stage units. The ordinary stabilization row and signed pairs give this map before rectification. Lift to $\widetilde B(R_p)$ on the finitely many free generators of $R$ under the preceding lift. In the enlargement lift $H_a$ under the image of the chosen lift on $R_a$. Define the ordinary actions on the targets by composition with the actual evaluation arrows on these replacements, then by reduction and inclusion in the towers below. The two routes from $R_a$ to the $M$ target therefore agree strictly. Retain the evaluation paths of §8.2 for comparing the first layers with the ordinary complexes. The comparison on null attachments is $R$-linear and stays a quasi-isomorphism after tensoring with the finite semifree $K$, so (29) holds with these choices.

For $\widetilde B(\mathbf1)$ write $U_{0,2}$ for the two-step reduction and $U_{0,1}$ for its first layer. Write $U^M_{0,s}$ similarly. Extend these algebras successively by finitely many exterior nulls, obtaining $U_{a,s}$ and $U^M_{a,s}$. In either case, suppressing indices, there is an exact sequence of complexes
$$
 0\longrightarrow U_1\langle\tau\rangle\xrightarrow{\ t\ }U_2
       \longrightarrow U_1\longrightarrow0 .
\tag{30}
$$
Here $\langle\tau\rangle$ increases grade by $\tau$. This follows from graded freeness for the two-step reduction and persists under exterior extension with the reduced differential. The subcomplex $tU_2$ has square zero.

Let $R\to K$ be one of the finite free Koszul extensions of §8, embedded in the $\delta$ direction. For a complex $V$ over $R$ write
$$
 C_r(V)=\operatorname{holim}_{\varnothing\ne S\subseteq\{1,\ldots,r\}}
        V\otimes_R K^{\otimes_R |S|},\qquad r\ge1 .
\tag{31}
$$
Distinguish this cube functor by its argument from the complexes $C_j$ of §8.1. Arrows insert units. A finite chain implementation, also for algebras, is
$$
 C_1(V)=V\otimes_R K,\qquad
 C_{r+1}(V)=C_r(V)\times^h_{C_r(V\otimes_R K)}(V\otimes_R K).
$$
Use pairs and a polynomial path between the images. The endpoint surjection and integration of polynomial forms identify the underlying complex with the homotopy fiber of the difference of maps. This proves exactness of (31) by finite induction. The tensor with $K$ is computed by its finite free module because its differential is triangular. For the full cube, iterating fibers in each direction gives
$$
 \operatorname{fib}(V\to C_r(V))\simeq I_R^{\otimes_R r}\otimes_R V,
 \qquad I_R=\operatorname{Cone}(R\to K)[-1].
\tag{32}
$$
For $\eta:R\to K$ take $I_R$ in coordinates $(a,z)$ with $|z|=|a|+1$, differential $(da,\eta a-dz)$ and projection $\alpha(a,z)=a$. In the shifted cone convention of §4.3 this pair corresponds to $(-z,sa)$. We check (32) with its maps forgetting the last direction.

For $P\xrightarrow{u} Z\xleftarrow{v}Q$ use a polynomial path $\gamma=x(s)+ds\,y(s)$ from $vq$ at zero to $up$ at one, with $ds$ on the left. Send it to the fiber model
$$
 (p,q,z),\qquad z=\int_0^1 y(s)\,ds,\qquad
 \partial(p,q,z)=(dp,dq,up-vq-dz).
$$
The chain identity follows by integrating $\partial_s x-dy$. On paths vanishing at both endpoints, the kernel of integration contracts by the primitive with value zero at zero, which now also vanishes at one. Thus this is a natural quasi-isomorphism. It sends a constant path to zero in the last component. For $L_r(V)=\operatorname{fib}(V\to C_r(V))$, the path model therefore yields
$$
 L_{r+1}(V)\simeq
 \operatorname{fib}\big(L_r(V)\to L_r(V\otimes_R K)\big).
$$
Indeed write the square with corners $V,C_r(V),V\otimes_R K,C_r(V\otimes_R K)$ as maps $f,g$ from the initial corner, then $u,v$ to the last, with $uf=vg$. After integration the differential in the left total fiber is
$$
 (da,\ fa-db,\ ga-dc,\ -ub+vc+dw).
$$
On the right the last component is $ub-vc+dw'$ with $w'=-w$. Forgetting the last direction is projection to $(a,b)$ in both models. Starting with $L_1(V)=I_R\otimes_R V$ this gives (32) by induction, with projection $\alpha$ on the new factor. The calculation applies to arbitrary $V$ since $K$ and its cone have finite semifree bases.

Suppose the **ordinary** action of $R$ on $U_1$ extends to an algebra map $K\to U_1$. Write $\phi:I_R\otimes_R U_2\to U_2$ for the action via $\alpha$. Modulo $t$ it is null $U_1$-linearly by the homotopy $(a,z)\mapsto z$ of $\eta\alpha$ followed by the given map and multiplication. Lift this homotopy on the finite basis of $I_R$ to a graded $U_2$-linear map $H$. Then $\phi-(dH+Hd)$ is a chain map into $tU_2$. In the composite of two actions replace the inner one by this map. On $tU_2$ the outer action is null by the shifted $U_1$ homotopy of (30). Thus the composite is null $R$-linearly, also after tensoring with any further $I_R$ factors. By (32), for $r\ge2$,
$$
 H_*U_2\longrightarrow H_* C_r(U_2)\text{ is injective},\qquad
 {\rm im}\big(H_* C_{r+2}(U_2)\to H_* C_r(U_2)\big)
       \subseteq {\rm im}\big(H_*U_2\to H_* C_r(U_2)\big).
\tag{33}
$$
For the second assertion use naturality of the connecting map and the null map on total fibers after deleting two coordinates. The proof needs an action on the first layer only.

We use (33) in the following form. For an $I$-graded algebra write
$$
 U^\#_\lambda=U_{(\lambda,0,-\nu(\lambda))},\qquad
 U^\flat_\lambda=U_{(\lambda,0,0)} .
$$
These are subgradings by additivity. Write $c_r$ for coaugmentation. Let $T=S[x]$ be one step of a triangular free algebra with $dx\in S$, and suppose given
$$
 \theta:T\to C_r(U_2)^\#,\qquad P:S\to U_2^\#,\qquad
 H:c_rP\simeq\theta|_S .
$$
Use the contractible kernel of final evaluation on polynomial paths to extend $H$ to $T$ with final map $\theta$, as in §4.2. Its initial map $\theta'$ agrees strictly with $c_rP$ on $S$. Since $c_rP(dx)=d\theta'(x)$, injectivity in (33) gives $P(dx)=dy$ downstairs. The difference $\xi=\theta'(x)-c_ry$ is a cycle. Let $\rho$ delete the last two coordinates, with $r-2\ge2$. By (33) choose a cycle $u$ downstairs and a chain $w$ upstairs at height $r-2$ with $dw=\rho\xi-c_{r-2}u$. Set $P(x)=y+u$. A path from $c_{r-2}P$ to $\rho\theta'$, constant on $S$, is given on $x$ by
$$
 c_{r-2}(y+u)+s\,dw+ds\,w .
$$
With $ds$ on the left the two differential terms containing $ds\,dw$ cancel.

Follow this path by the restricted path from $\rho\theta'$ to $\rho\theta$. To keep the old comparison literally, put these two edges on $01,12$ of a polynomial triangle. Over $S$ prescribe $\rho H$ pulled back by the barycentric coordinate of vertex $2$. This is constant on $01$ and gives $\rho H$ on both $12$ and $02$. The acyclic restriction to $01\cup12$ of §4.2 extends the triangle to $x$. Its edge $02$ is the desired comparison. Each new generator thus costs two coordinates, independently of its weight and degree. The ordinary action in (33) is independent of the map $P$ into $U_2^\#$.

### 9.2 Finding the normalized map upstairs

For the universal $R_p$ of §8 write $B_0=B(R_p)$ and $B=\widetilde B(R_p)$ with its ordinary $R$-action. Multiplication by $t$ into any row $m>-\nu(\lambda)$ of $C_r(B)$ is a quasi-isomorphism. At a nonempty vertex of (31) the first $K$ factor kills the cone by (29). Every further factor has a finite filtration by free shifts in the $\delta$ direction and chain degree, leaving $\lambda,m$ fixed. This uses (29) separately at every fixed residual index and degree. Exactness of the finite pullbacks proves the assertion. Consequently
$$
 C_r(B)^\# \longrightarrow (C_r(B)[t^{-1}])^\flat,\qquad
 z_\lambda\longmapsto t^{\nu(\lambda)}z_\lambda
\tag{34}
$$
is a quasi-isomorphism of algebras. In a fixed weight localization is the successive colimit along $t$ and all transitions out of the boundary row and above it are equivalences. This includes negative $\nu$, using literal Laurent powers in (34).

On the finite free source $R$ of (23), follow (14) by the backward quasi-isomorphism $B[t^{-1}]\to B_0[t^{-1}]$ in the flat grading, induced by the replacement. It is an equivalence by the same colimit calculation. Then localize the coaugmentation $B\to C_r(B)$ and lift through (34) to a map
$$
 q:R\longrightarrow C_r(B)^\#
\tag{35}
$$
with a comparison path. At each tensor vertex the maps $R_{a-1}\to R_a$, $K_{a-1}\to K_a$ and the map of actual coefficient algebras carry the previous cube to the new one. The defining zigzags for the power, the coaugmentation, multiplication by $t$ and restriction to smaller heights are natural for these arrows. The same applies to $R_a\to H_a$ with the rational algebra map $K_a\to K_{H,a}$ sending each $e_j$ to $e_j$. The two primewise **module** constructions supply (29) independently. No map between them is needed.

For clarity consider an arrow in the normalization zigzag pointing backwards. For a quasi-isomorphism $f:L\to Z$ replace it by
$$
 \widetilde L=\{(\ell,\gamma):\gamma(0)=f(\ell)\},\qquad
 \widetilde L\longrightarrow Z,\quad(\ell,\gamma)\mapsto\gamma(1).
$$
The second map is a surjective quasi-isomorphism by §4.2. The old lift to $L$ and prescribed comparison path, transported along the preceding diagram maps, give one lift to $\widetilde L$ on the old subalgebra. Correct the differential of a graded lift of each new generator inside the acyclic kernel. Projecting to $L$ retains literal agreement on the old generators and the prescribed comparison path. At a forward arrow extend the old path using evaluation at its initial end, with the new initial map given by the composite. Proceed through the zigzag in order, applying the backward-arrow argument also to (34). This gives (35) relative to the previous choices without requiring $D$-linearity of the power.

One assertion must be made before mapping into a ring in which $t$ is nilpotent. If $X_j$ is one of the enlarged closed coefficient generators of weight $w_j$, then
$$
 t\, q(X_j)=\operatorname{coaug}\big({\cal P}(X_j)\big)
       \quad\text{in }H_0(C_r(B))_{(w_j,0,0)} .
\tag{36}
$$
On the right take the raw permutation smash and multiplication of the vertex $\chi_j$ chosen in §8.2, at the empty corner of §6.3. Lift that cycle through the left arrow of (7), take its image in $B_0$ and lift again through $B\to B_0$. Its class is independent of the lifts by acyclicity of the kernels. The neutral-corner calculation identifies its localized class with the value of (14) on $X_j$. Thus (35) gives (36) after localization. At weight $w_j$ the flat row $m=0$ already lies above the boundary row $-1$, so its map to localization is injective on homology by (34) and the row calculation. This proves (36) in the unlocalized universal cube, before evaluating into the two-step target.

### 9.3 Two successive lifts

At the beginning of stage $a$, $0\le a<n$, we have $C_{a+1}$ and $C_{a+1}^M$, the ordinary module towers of §8.1 and their Hurewicz equalities through $b_a$. Write $s_j=(w_j,0,0)$ and $i_j=s_j-\tau$. Then $F(i_j)=w_{j+1}$. We maintain
$$
 \begin{aligned}
 U_{a,2}&=U_{0,2}[e'_0,\ldots,e'_{a-1}],&
 U_{a,2}^M&=U_{0,2}^M\otimes_{U_{0,2}}U_{a,2},\\
 U_{a,1}&\simeq F^* C_{a+1},&
 U_{a,1}^M&\simeq F^* C_{a+1}^M ,
 \end{aligned}
\tag{37}
$$
where $e'_j$ has degree one, index $i_j$, and differential $g_j$ constructed at stage $j$. The comparisons preserve the ordinary $\delta$-evaluation and its unit and map along the sphere-to-$M$ arrow. They are comparisons of **algebraic** models. At $a=0$ use (20). The Moore generator may be placed at the $w_0$ grade by literal periodicity of the constant input there. Equivalently the summand with $e_0$ at $F(i)$ uses $A_{F(i)-w_0}=A_{F(i)}$. Ordinary $b_0=\varpi$ and its Moore null give precisely this comparison.

First supply the ordinary actions for (33). Under (37) and the evaluation paths of §8.2 the action of $R_a$ on $U_{a,1}$ is compared with the ordinary coefficient evaluation. In $F^* C_{a+1}$ this evaluation extends to $K_a$ by the ordinary nulls $e_0,\ldots,e_a$ in the $\delta$ direction. Transport the extension across the zigzag (37) **under the specified $R_a$ map**, using §4.2 on these finitely many generators. This gives an actual $K_a$ action on $U_{a,1}$. For the $M$ layer use the images of the nulls and the ordinary evaluation of $H_a$. In $F^* C_{a+1}^M$ take $f_j=e_j-h_j$ with the exterior words in (22) evaluated at the ordinary nulls. Then $df_j=X_j$. Transport this extension under $H_a$ to give the $K_{H,a}$ action on $U_{a,1}^M$. These actions use the Hurewicz equalities only through $b_a$.

Begin with height
$$
 r_0= 2+4\cdot 2^n+2n .
$$
At stage $a$ keep the height left from the preceding **sphere** lifts. Take (35) for $R_a,K_a$, extending the preceding $q$ under the vertex comparisons. Evaluate into the cube for $U_{a,2}$. For old generators the preceding downstairs map and comparison path are available, since $U_{a-1,2}\to U_{a,2}$ and the maps between universal tests give the corresponding maps of cubes over the old algebra. Apply §9.1 to the $2^a$ new $z_{a,S}$. This gives
$$
 P_a:R_a\longrightarrow U_{a,2}^\#
$$
extending the preceding map literally after inclusion, with comparison path at the decreased height. Restrict $q$ to that same height. Extend $P_a$ to $K_{-,a}$ by $e_j\mapsto e'_j$, $j<a$. These images have the prescribed differential by strict agreement on old generators. Call the extended map $f_a$, and put
$$
 g_a=f_a(b_a^u)\quad\text{of chain degree }0\text{ and index }i_a .
$$
It is closed. Denote its image in $U_{a,2}^M$ by $g_a^M$.

Now perform a **separate** lift for the enlarged coefficients. Take (35) for $H_a,K_{H,a}$, relative to the just-chosen map on $R_a$ at the decreased height. Pass to the enlarged $M$ cube by the actual evaluation of §8. The base comparison is the image of the sphere comparison path under the map of cubes induced by $R_a\to H_a$, $K_a\to K_{H,a}$ and $U_{a,2}\to U_{a,2}^M$. Thus on the old base take precisely the image of $P_a$. Apply the lemma one new generator at a time to the $a+1$ generators $X_j$ and $\sum_{j=0}^a 2^j$ coefficients $h_{j,S}$. This gives a map $P_H:H_a\to (U_{a,2}^M)^\#$ agreeing strictly on $R_a$ with the image of $P_a$, and an upstairs comparison.

The sphere lifts together cost $2(2^n-1)$ coordinates. The auxiliary lift costs $2(2^{a+1}+a)$ and is discarded before the next sphere stage. The total cost along any one calculation is therefore at most $4\cdot 2^n+2n-4=r_0-6$, leaving enough coordinates for (33) after every deletion.

Extend the enlarged map on the older $e_j$ by the images of $e'_j$ for $j<a$. Applying (22), the image of $X_j$ in homology is zero for $j<a$, because it agrees with the boundary of the corresponding $e'_j$. The image of $X_a$ is $[g_a^M]$. Evaluate (36) into this last cube and use the comparison with $P_H$. Injectivity in (33) gives **in the unlocalized two-step algebra**
$$
 \mathcal P(x_j)=0\ (j<a),\qquad
 t[g_a^M]=\mathcal P(u^{(a)})\,\mathcal P(x_a).
\tag{38}
$$
Indeed the evaluation carries the raw term of (36) to the permutation smash of the chosen representative of $u^{(j)}x_j$, by the actual map on $\chi_j$. Its class is $\mathcal P(u^{(j)})\mathcal P(x_j)$ by represented multiplicativity in §6.3. The first factor is a unit already before inversion, so it can be removed for $j<a$.

### 9.4 Passing to the next layer

Reduce $g_a$ modulo $t$ and take its image under (37) at $F(i_a)=w_{a+1}$. Choose a strict representing cycle $b_{a+1}$ in $C_{a+1}$ and a comparison path. By §8.1 its multiplication on the finite semifree module gives an actual primewise map on $Y_{a+1}$ with the prescribed bottom restriction. Form the new cone. Adjoin $e'_a$ with differential $g_a$ to the two-step tower and do the same by base change to $M$. The comparison path on the boundary extends (37) to the new exterior adjunction. On an arrow $f$ of the comparison zigzag with $f(b)=b'+dz$, send the new generator to the new generator plus $z$. This is an equivalence by the two-term filtration. On the $M$ side use the images of the same corrections. Reindexing commutes with this particular extension because in index $i$ the new summand is precisely the old component at $F(i)-F(i_a)$ times the new basis element. This proves (37) for the next stage. It remains to verify that this $b_{a+1}$ has the desired Hurewicz image, so that the enlarged calculation of the next stage is available. This will use (38) only for the current $a$.

## 10. Detection on a finite lens

### 10.1 The twisted classes and transfers

Let $Y=S(4V)$, so $Y_+=J_4$. It has free $C_p$ action and prime-to-$p$ stabilizers. Each $W_i$ represents the virtual complex representation sphere for
$$
 E_i=(d(\lambda)/2)\rho_{\mathbb C}+(d(\delta)/2)\mathbb C-m V_{\mathbb C},
 \qquad V_{\mathbb C}=V\otimes\mathbb C .
$$
This is the block decomposition of the signed sources, including the inverse evaluation (12). Its rank is $d(Fi)/2$. We use equivariant maps out of $Y_+$ in the naive sense of §2 with a free resolution, writing $M_G^*(Y)$ for the ordinary-degree groups with target $\operatorname{Tr}(M_p)$. Restriction to $C_p$ identifies these with the complement invariants in $M_p^*(Y/C_p)$ by §7.3. The same holds with a specified sphere twist. The complement has invertible order, so one uses the induction and coinduction retraction and the coset formulas for the cover.

For an actual complex representation $E$ of rank $e$ let $u_E$ be the normalized Thom orientation for the twist $S^{E-\mathbb C^e}$ over $Y$. This is a class of maps out of the twisted $Y_+$ into $M_p$. Over $C_p$ use the finite associated bundle on the free quotient and §5.1. The normalized Thom class has fiber degree one. Multiplication by it gives an isomorphism from the untwisted groups to the ones with this twist, and likewise after any extra twist, by the relative disk calculation over finite cells. Apply that assertion to the opposite twist to get an inverse. This handles virtual differences. The orientation is invariant under the complement by the embedding comparison. Restriction and averaging give the units and inverses over $G$. All comparisons use the restricted finite free sources and the program transfers in §7.3. Ratios of two such choices, or of a product with the orientation chosen at the sum, are ordinary degree-zero units with point value one.

Multiplication by these units gives maps on program families
$$
 \theta_i:M_G^{-d(Fi)}(Y)\longrightarrow
 H_0(U^M_{0,2})_i\longrightarrow H_0(U^M_{a,2})_i .
\tag{39}
$$
After twisting, the classes are represented maps from $W_i$ into $J_4^\vee M_p$. Use the join coaugmentation, (19) and (37). Take the ordinary identity orientation on $\delta$. Products in (39) agree up to the degree-zero units just described and $\theta_0$ is a ring map. Write $\epsilon=e_M(V_{\mathbb C})$. Zero-section pullback identifies
$$
 \theta_\tau(\epsilon)=t
\tag{40}
$$
for the inverse normalized twist choice, and up to a unit otherwise. Here are the twist conventions in detail. Put $q=p-1$ and $A=V_{\mathbb C}-\mathbb C^q$. Take the inverse for the representation sphere $S^{V_{\mathbb C}}$ using the actual evaluation of §6.2. The twist at $\tau$ is $-A$. The Euler class is the zero-section pullback of $u_A$, with its ordinary shift of $-q$ complex dimensions. After multiplying by $u_{-A}$ the two Thom units cancel. With the free parameter understood, the remaining map over $Y$ is

$$
 D_T\xrightarrow{1\wedge a_2} D_T\wedge L
      \xrightarrow{e}\operatorname{Tr}(A_p)\longrightarrow\operatorname{Tr}(M_p).
$$

This is the specified restriction (12) and proves (40) at the level of representatives.

For a class $z\in M_p^{2b}(X)$ on a finite complex with trivial action, let $\Pi_p(z)$ be its permuted external smash power along the diagonal of $X$, corrected over $Y$. The uncorrected source shift is $-b\rho_{\mathbb C}$. Multiplication by $u_{bA}$ makes the shift $-pb$ ordinary complex dimensions. Products agree up to normalized units depending only on the degrees, since the corrections and their products live over $Y$ independently of $X$. On the other hand the twist multiplying the resulting ordinary class in (39) is $u_{E_i-\mathbb C^{d(Fi)/2}}$. At $s_j$ this is the twist $m_j A$, whereas in $\Pi_p(x_j)$ we have $b=-m_j$. The two corrections cancel. In particular
$$
 \theta_{s_j}\big(\Pi_p(x_j)\big)=\mathcal P(x_j)
\tag{41}
$$
up to a normalized unit. For this equality a **single positive pair** suffices for all the primes. For fixed $j$ choose a representative of $x_j$ in the positive local target on

$$
 F_1 K^{\wedge(m_j+1)}\longrightarrow M_p .
$$

The positive adjoints identify this level's group with the stable group. Search here for a representative with a comparison to the specified finite Thom map at a common higher level. The search terminates by §2 on finite domains. When starting with the positive free algebra resolution of the Thom model, lift the finite positive maps and homotopies through its positive level trivial fibration and then apply the actual ring maps into the local extension. Represent units in degree zero by the same rule, and fractions by multiplication by the inverse of a represented unit as in §6.3.

Move the one pair into the word, using the empty stabilization corner of §6.3. Use this **same** representative in the definition of $\Pi_p(x_j)$. Its permuted evaluation uses the entire $K^{\wedge P}$ in $\lambda_P$. The opposite twist corrections above leave the actual permutation smash and multiplication, restricted to $J_4$ and carried through (19). These operations commute with ring maps before passage to homology. This proves (41) before Euler inversion. At an individual prime any further ordinary stabilization inserts the full permuted pair, an equivalence on the free-domain test even before Euler stages. A homotopy passes to powers by the diagonal on the homotopy parameter. Thus the primewise calculation can use any convenient common higher level. This use of the whole pair is distinct from vertical stabilization in (13), which uses the single diagonal $K\to K^{\wedge P}$ and contributes an Euler factor. Only the former is used to compare these unlocalized representatives.

For a finite sum of classes of the same degree the difference between the corrected power and the sum of corrected powers is a sum of maps through inductions from prime-to-$p$ stabilizers. Factor addition through the stable biproduct, distribute the $p$-fold smash over the finite wedge and index terms by label tuples on the letters. Constant tuples give the individual powers. The stabilizer of a nonconstant tuple cannot contain the transitive subgroup $C_p$. Each other orbit therefore has the claimed factorization. One may perform this with cofibrant finite suspension sources and then pass along stable comparisons. The diagonal into the biproduct has all projections the identity. Its permuted composites on constant tuples are the identity. Tensor, Thom correction and multiplication preserve induction factorizations by the coset formula.

The source in the Borel test still contains $Y_+$, so we use the general induction formula. For any naive $G$-spectra $A_0,B_0$ the composite $A_0\to\operatorname{Ind}_H^G W\to B_0$ is the transfer of the composite of the adjoint maps $\operatorname{Res}_H A_0\to W\to\operatorname{Res}_H B_0$. Use the product identification of induction for the first adjoint and the sum identification for the second. The inverse wedge–product comparison between them gives exactly the coset transfer. There is no assumption of trivial action on either endpoint. Smashing an induced object with an arbitrary factor $L$ gives induction with the factor $\operatorname{Res}_H L$, by untwisting on each coset. Thus the factorization survives the diagonal on $Y$, any remaining Thom correction and products with arbitrary classes. To take projective coefficients first move $\mathbb CP^r_+$ to the target by inserting its ordinary finite dual. The middle object of the factorization remains induced. To extract a coefficient, $1,Z,\ldots,Z^r$ give an equivalence from the finite wedge of shifted free $M_p$-modules to the cochain module, by the projective calculation on all homotopy groups. Use the inverse comparison on cellular models and postcompose with the required coefficient projection. This keeps the same subgroup, so the one-stage join null applies to all the projected errors as well.

**One join for the collected difference.** A prime can have arbitrarily many summands. Restrict to $H=C_p$. On restriction every induction from a prime-to-$p$ stabilizer is free induction, by partitioning the cosets into $H$-orbits with trivial stabilizers. The map $S^0\to\widetilde E_1$ smashed with $H_+$ is null by the section $h\mapsto(h,h)$ of $G\times H\to H$ and the cone path. At each prime this kills the whole finite sum after one more join.

For the numerical witness in (43), form the **difference** of its two sides with $T_*$ omitted, after collecting coefficients, taking products and twisting to the total index. There are only a fixed number of displayed terms for fixed $a$. Search for a single null of this restricted difference in the local target after that join. The source $W_{s_a}\wedge J_4$ admits the finite free $H$ calculation of §7.3, with a neutral pair inserted for positive support if necessary. The pointwise calculation proves termination on a tail. Restriction is injective on $G$-program classes at this very stage, since the restriction-transfer comparison in §7.3 works for any target. Thus the desired equality holds for the program classes. No sum of unboundedly many program chains or list of prime-dependent bar lengths enters the germ calculation.

### 10.2 Finite lens identity

The free $C_p$ quotient of $Y$ is a weighted lens on $m=2(p-1)$ complex coordinates of nonzero weights. It maps to the scalar lens by raising each coordinate to a power in $\{1,\ldots,p-1\}$ inverse to its weight modulo $p$, followed by normalization. On the covering spheres this is equivariant of degree the product of the powers, by varying the amplitudes to the join of the circle maps. Thus it is an underlying local stable equivalence, and hence induces one on free orbit spaces. It preserves the faithful associated line. Write $x$ for its Euler coordinate. By the Gysin calculation of §5.2 and the evenness now established, the even cohomology of this lens is
$$
 M_p^*[x]/(x^m,[p](x)).
$$
Every positive $x$-order layer $i<m$ is $M_p^*/p$ with the indicated shift. The first nonzero coefficient of a multiple of $[p](x)$ is $p$ times the first coefficient of the multiplier by regularity of $p$. The complement action on that layer has character $i$ or $-i$. By exact averaging only $i=p-1$ contributes to invariants. The ordinary constant coefficients split off by restriction to a point, and the restriction of $\epsilon$ has leading coefficient $(p-1)!$ on $x^{p-1}$ since $V_{\mathbb C}$ splits into the nontrivial characters. Consequently
$$
 M_G^{\rm even}(Y)=M_p^*\oplus (M_p^*/p)\epsilon ,
 \qquad p\epsilon=\epsilon^2=0.
\tag{42}
$$
A degree-zero class of point value one is a unit and acts by the identity on the second summand.

Take $s=p^a$, $r=p^{a+1}$, and the line Euler coordinate $Z$ on $\mathbb CP^r$. Equation (42) and the finite projective formula identify the even ring with the corresponding polynomials modulo $Z^{r+1}$. Put $h(Z)=\Pi_p(Z)$. On a point of $Y$ this is $Z^p$, and at the projective basepoint it is zero.

We compute the coefficient of $Z$ by restricting to $\mathbb CP^1$. Identify the pointed projective line with the sphere $K$ on finite carriers, with the sign for which the restricted class is the positive suspension of the unit, by §5.2. Pullback from the reduced class along $K_+\to K$ is compatible with powers since that quotient and its $p$-fold smash commute with the diagonals. The reduced class has representative $F_1K\to S\to M_p$. Its uncorrected power on the reduced diagonal is literally

$$
 F_P K\xrightarrow{F_P\Delta_K}F_P(K^{\wedge P})
     \xrightarrow{\lambda_P} S\longrightarrow M_p .
$$

Removing the ordinary $K$ of the reduced coefficient leaves uncorrected source $-V_{\mathbb C}$, and the correction $u_A$ for $b=1$ leaves ordinary source $-\mathbb C^q$. By (12) this is the preceding zero-section calculation of (40) in reverse, over $Y$ before any join or Euler quotient. This argument needs no injectivity of $\theta_\tau$. All higher powers of $Z$ vanish on the line. The coefficient is therefore $\epsilon$ up to a normalized degree-zero unit, which acts as one on $\epsilon$ by (42). Thus
$$
 h(Z)=Z^p+\epsilon g(Z),\qquad g(0)=0,\qquad [Z]g=1\bmod p .
$$
The map $[z_i]\mapsto[z_i^p]$ of the same finite projective space pulls the line back to its $p$-th tensor power by $v^{\otimes p}\mapsto(v_i^p)_i$. Naturality and additivity modulo transfers give
$$
 h([p](Z))=\Pi_p([p](Z))
   \equiv\sum_{u=1}^{r}\alpha_u\Pi_p(k_u)\,h(Z)^u
       \pmod{\text{transfers}},
$$
where $k_u$ is from (9) and the $\alpha_u$ are degree-zero units of the lens ring. All coefficients are calculated at this finite stage.

Extract $Z^r$. On the right use $h^u=Z^{pu}+u\epsilon g Z^{p(u-1)}$. Terms $u>s$ cannot contribute, and at $u=s$ the coefficient is one if $a>0$ and $1+\epsilon[Z^p]g$ if $a=0$, always a unit. For $u<s$, (9) expresses $k_u$ by earlier generators $x_j$, $j<a$. Take homogeneous coefficients. The power is in the ideal of earlier powers modulo transfers by the sum and product formulas. On the left all terms of $[p](Z)^p$ and of the nonlinear part of $\epsilon g([p](Z))$ in degree $r$ contain at least two coefficients of positive indices $<r$. Those coefficients lie in $I_{a+1}$. The linear part gives $\epsilon x_{a+1}$. Therefore, including $a=0$,
$$
 C\Pi_p(x_a)=C'\epsilon x_{a+1}
    +\sum_{j,k\le a}D_{jk}x_j x_k
    +\sum_{j<a}H_j\Pi_p(x_j)+T_* ,
\tag{43}
$$
with $C,C'$ degree-zero units, the other coefficients homogeneous and $T_*$ a transfer error of §10.1. The polynomial identities, coefficient choices and their finite Thom comparisons are uniform in $p$ and $a$. For instance a needed expression in a graded ideal is a finite combination of monomials at the specified homogeneous degree of §5.3. Equality of its topological representatives can be found on finite carriers. In (43) the number of displayed groups of terms depends only on $a$, and the prime-dependent sums giving $T_*$ have the uniform join null.

### 10.3 Cancellation and induction

Assume $M_*Y_j=M_*/I_j$ through $j=a+1$ via the unit, and the $M$-Hurewicz identities through $b_a$. These hold initially for $p$ and its Moore cone. The known quotients are even. Every $d(Fi)$ is even, so by (21) and (37) we have $H_1(U_{a,1}^M)_i=0$ in every index. Indeed any element there is an ordinary sphere program which is zero at each prime on a tail by evenness, hence admits a null program by the finite-source rule. Thus (30) gives an injection
$$
 t:H_0(U_{a,1}^M)_{i-\tau}\hookrightarrow H_0(U_{a,2}^M)_i .
\tag{44}
$$

Apply (39) to (43) in total index $s_a$. Place the powers at $s_j$, the old $x_j$ at $\delta_j=(0,w_j,0)$, $\epsilon$ at $\tau$ and $x_{a+1}$ at $i_a$. Place every multiplier at the complementary index. This is allowed since the ordinary cohomological degrees match by (10), in particular $d_{a+1}=p d_a+2(p-1)$. The products have the unit factors described in §10.1. The earlier power terms disappear by (38) and (41). An old $x_j$ at $\delta_j$ reduces to zero in the first layer by (37) and the shared ordinary action in (20). Hence by (30) it is in the image of the square-zero submodule and any pair of these images has zero product in homology. All of $T_*$ vanishes by §10.1. Using (40), (41) and (38) for the one remaining power gives
$$
 t\big(U [g_a^M]-U'\theta_{i_a}(x_{a+1})\big)=0
$$
with $U,U'$ units at index zero. Multiplication by $t$ here factors as reduction followed by (44). Cancel by that injection to get equality of the two reduced classes up to a unit.

Restrict the orientation of the second class to $J$ using (19). Over $J$ compare the chosen normalized twist to the image of the degree-one stable spherical section used to remove that twist in §7.3. Their ratio is an ordinary degree-zero unit. For the spherical section the class in (20) is exactly ordinary $x_{a+1}$ by external multiplication and the $F$ reindex. This identifies the coefficient including the ordinary unit map. By (37) and §9.4 the Hurewicz image of $b_{a+1}$ is a unit times $x_{a+1}$ in $C_{a+1}^M$.

In index zero and chain degree zero the first $M$ layer has homology $D/\varpi$, since $M_*Y_{a+1}$ is cyclic via its bottom inclusion and all other killed generators have positive degree. To make this identification on programs, search for an equality to one of $0,\ldots,p-1$ times the bottom class. Existence and uniqueness follow from the quotient at that prime, and comparison is on a finite sphere source. The unit acts through the ordinary bottom inclusion. By §4.1 the unit factor lifts to $u^{(a+1)}\in D^\times$. This gives the next Hurewicz identity by a represented homotopy on a tail. By $M_*$-linearity the whole action of $\mu_{a+1}$ is multiplication by that multiple of $x_{a+1}$, since its value on the bottom generator is the restriction just computed. Regularity of §5.3 gives $M_*Y_{a+2}=M_*/I_{a+2}$ by the cone sequence. This holds in **all** ordinary degrees on that one tail by the single identity on the generating sphere and the polynomial ring argument at each prime. No intersection of the tails of individual homology comparisons is needed.

This closes the induction for $a=0,\ldots,n-1$. No later Hurewicz identity was used in deriving the one at stage $a$. In particular (22) only used the classes through $b_a$ in their respective earlier cones.

## 11. Extraction, uniformity and the PA conclusion

The finite record at the final induction step includes, for each $j$, the numerical indices of the actual attaching map and its bottom inclusion, a representative of its scalar unit and inverse with tail witnesses, and the single homotopy of the two bottom sphere maps in the local coefficient calculation. Include the finite comparison paths used for these maps. Taking the maximum of the cutoffs in this record gives $P$. This maximum uses no family indexed by all weights or degrees. The use of every ordinary degree of $M_*Y_j$ at a prime is justified by linearity on the cyclic quotient there from that one sphere equality. For $n=0$ use the Moore spectrum directly. At an odd prime $p$ beyond the cutoff we give an integral certificate. The distinction between finite stable source and computational presentation matters. An $A_p$-module cell is stably the localized sphere cell, and the tower of §8.1 consists of a finite list of cones of maps of such finite objects at this prime. An actual presentation may have many extra filling cells. For extracting the finite tower we compare in order with ordinary integral finite representatives using §2.2.

Start with the unit and the literal integral Moore cone. Keep the comparison to the actual module tower on underlying spectra, including the bottom triangle. The comparison can use a span into cellular local replacements with the inverse and homotopies given by the program rule of §2. These are numerical data at a fixed prime. Suppose the old integral finite representative has been identified after localization with $Y_j$, preserving the bottom inclusion. Transport $\mu_j$ along this identification. For finite source and target it is a fraction $f_j/s$ with $p\nmid s$, by the multiplication telescope. Take $f_j$ for the integral attachment. The square with $s$ on the source and identity on the target compares this cone to the old one after localization, preserving the bottom inclusion. In the Hurewicz identity the unit coefficient has simply been multiplied by $s$. Suspend the finite diagram as far as necessary to use actual simplicial maps and cones.

For $a_j$ use $x_j$ of §5.3, integral for the integral line coordinate, or an integral representative after clearing a prime-to-$p$ denominator. Its Newton number has the prescribed valuation. By (3a) and §5 the map into $MU$ is represented at a finite Thom carrier. After smashing with the finite cone $Y_j$ the same finite-support comparison holds. The localized equality between the two restrictions has a scalar ratio in $\mathbb Z_{(p)}^\times$. Write it as $A_j/B_j$ with $p\nmid A_j B_j$. For example, if the original scalar was $t/h$ and the integral representative is locally $a_j=r x_j$, $p\nmid r$, take $A_j=st$ and $B_j=rh$. After cross multiplication a localized null is witnessed by a null of some further integer multiple $C_j$ prime to $p$. Indeed the maps have finite sphere source into the ordinary multiplication telescope. Move the finitely many simplex and homotopy labels of the null to one common stage. Using (3a) again, the integral null occurs at a finite Thom stage and a finite suspension. This is exactly (1).

To use (3a) after smashing, first use the roof comparison for $MU$ itself, then smash this comparison with a finite cellular representative of the integral cone. A finite stable representative can be written after a common even shift as $F_b V$ with $V$ finite. The terms of the smashed roof are $F_{a+b}(MU_a\wedge V)$ by (3). Their sphere maps and paths are computed by the free shift and ordinary suspension-spectrum comparison. Thus no converse to the naive stable-group test is needed for an arbitrary smashed symmetric spectrum. Move the finite witnesses to a common roof stage, ordinary suspension and finite ambient Thom carrier. The cone inclusion and the chosen representative of $a_j$ are transported through those same comparisons. All the carrier homotopies and integer cochain tests can now be supplied in the finite record.

The Newton cochains, flag pullbacks, pair comparisons and integer evaluations in §1 exist by §5. Enlarging finite carriers does not affect the normal number, by the trivial-line identity. Thus the construction supplies all the fields and traces accepted by $V(n,p,c)$.

For clarity about the proof-theoretic conclusion, the following are the types of induction used.

1. A statement of stable equivalence has the fixed arithmetic test of §2.2. Maps between finite sources, homotopies on a chosen cell, cutoffs and traces of lifting algorithms are numbers. Relative extensions to cellular sources are made by §2.1. Pointwise nullity at an infinite source has never been substituted for a null program. Spectra and grading recipes at every stage of the primewise construction remain ordinary programs. The comparisons (15)–(20) at free-resolution domains are provided by the actual transformations, lifts, and specifically the transition nulls and finite-cell reductions there.
2. After germs take the single predicate table of §4.1. All subsequent complexes, tensor relations, paths, cycles, comparison squares and finite relative lifts admit presentations by indices for enumerations in the same table. Homology surjectivity or injectivity, being an equivalence, and preservation of a specified finite set of nulls all have fixed arithmetic descriptions relative to these presentations. For example a quasi-isomorphism says that given each witnessed target cycle there are a witnessed source cycle and a boundary comparison, and that each source cycle with witnessed image boundary has a boundary. The quantified codes in this test never acquire a truth predicate specific to the current algebra. In (7) the diagrams needing functorial resolutions have decidable initial chain labels relative to the fixed table. The later paths use the finite extension and proof-term convention. This distinction prevents an iteration of jumps.
3. The induction records the bounded list of starting data, the completed part of the towers, comparisons on all fixed indices by one arithmetic property of the presentations, and the finite set of primewise choices and cutoffs for the generators already processed. In (23) and (29) assertions at arbitrary indices are separate from the finite choices for (24) and (38). The construction at the next stage uses only the latter type of choice for actual program indices. Cube dimensions in §9, the lists of monomials in §10, and the chains of finite models in §11 are all integer parameters. All inductions on them use a fixed formula with number parameters and the fixed arithmetic tables.

The arguments can therefore be carried out in $\mathsf{ACA}_0$ using arithmetical comprehension and induction. The conclusion (2) has only number quantifiers, so first-order conservativity gives (2) in PA. Euclid's argument then gives the requested varying-prime existence statement. Neither an explicit prime bound nor a bound on the computation histories has been extracted.

**Scope of the replay.** As a separate check I ran the repository's [height-zero script](../scripts/check_height_zero.py). It regenerates the checked-in examples after normalization of the single final line ending. Both reduced Betti vectors are $(0,0,0,0,1,1)$. The winding-three Bockstein pairs to $2$ and the winding-nine one to $0$ in $\mathbb F_3$. This checks only the two examples for the alternative test in V's appendix. The proof of (2) uses (1) throughout.
