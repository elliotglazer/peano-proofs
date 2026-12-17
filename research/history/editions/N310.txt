# Chromatic Smith · Smash nilpotence and finite tensor ideals

[Main proof and chapter guide](../314-chromatic-smith.md) · [Previous part](tests.md) · [Next part](layers.md)

We state (D1) and set up the chain calculations in D.1. Chapter B proves the geometric comparisons used in the proof of (D1), which resumes in D.2. Chapter H deduces the finite tensor ideal theorem and constructs the finite maps used in the next two parts.

## D. Smash nilpotence detected by complex cobordism

Write $S$ for the $p$-local sphere. The result needed below, uniform in $p$, is
$$
 \begin{gathered}
 F\ \text{finite},\qquad f:F\longrightarrow Y,\qquad
 F\xrightarrow{f}Y\longrightarrow MU_{(p)}\wedge Y\ \text{null}\\
 \Longrightarrow\quad
    f^{\wedge a}: F^{\wedge a}\longrightarrow Y^{\wedge a}
                   \ \text{null for some }a\ge1 .
 \end{gathered}
 \tag{D1}
$$
The target can be finite, a retract, or a coded countable cellular spectrum. In particular it suffices that $MU_{(p)}\wedge f$ be null. The conclusion includes a finite stable nullhomotopy for a finite input and target. For an element of any coded ring spectrum, one can follow a vanishing smash power by any iterated multiplication. Thus an element whose cobordism Hurewicz image is nilpotent is nilpotent, with no connectivity hypothesis on that ring. For this last version apply (D1) to a power with zero Hurewicz image. Only homotopy associative multiplication is needed to identify all bracketing conventions.

This is an arithmetic proof of the smash form of the [Devinatz–Hopkins–Smith theorem, *Nilpotence and stable homotopy theory I*](https://doi.org/10.2307/1971440), abbreviated DHS. We use the [original proof, especially pp. 220–237](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/dhs.PDF) for the James filtration and the two connecting maps. We replace the convergence argument by a connectivity estimate on a bar construction, and give a proof of the required mod-$p$ detection by configurations. This last verification is important. Knowing the homology ranks of the double loop space alone would not prove the assertion about its telescope.

### D.1. Arithmetic conventions for spaces and bars

Use the finite stable calculus and its countable cellular extensions from [§§2–3 of the Smith–Toda argument](../308-smith-toda.md). In particular a spectrum is $a$-connective when its homotopy groups below $a$ vanish. Smash adds lower connectivity bounds. On bounded-below spectra ordinary $\mathbb Z_{(p)}$-homology detects equivalences and detects the first possible nonzero group. One quick verification of the latter assertion is to replace an $a$-connective spectrum by cells in degrees $\ge a$. Both $\pi_a$ and ordinary homology in degree $a$ give the same presentation by the bottom cells and relations from the next cells. Apply this at the least hypothetical nonzero degree of a cone. There is no inference from vanishing ordinary homology of an unbounded telescope.

Here are details of the space conventions used both here and for the Bott comparison and splitting in B. Singular simplices on a finite geometric carrier may throughout be taken with semialgebraic graphs and algebraic constants, as in §5.1 of the Smith–Toda argument. Use a finite stage for each simplex in a union. In a path or loop space a simplex consists of a family of paths with the simplex parameter. Use Moore lengths $L\ge0$, constant extensions beyond $L$, and concatenate by adding lengths. These operations, including shortening a path linearly or appending its reverse, are operations on finite codes. A zero-length path is constant. One can replace variable lengths by length one by first padding by a constant segment and then rescaling. Products, endpoints, pullbacks and homotopies of these families have the same convention. For quotients by face identifications one can alternatively work directly with the simplicial pushouts, using cylinders for relative pairs. All degeneracy and face formulas for a bar are finite tuples.

The ordinary homology rules used here have the following concrete justifications.

* Use normalized chains, with the alternating face boundary. The prism of a simplex gives homotopy invariance. For a product use the signed sum of ordered shuffles for cross product and the front-face and back-face formula in the other direction. These are chain maps by cancellation of interior faces. The composite on normalized tensor chains is the identity. The other composite is homotopic to the identity by filling the difference on the universal pair of simplices after its proper faces have been filled, using the contraction in the product of the simplices. This can first be done on all chains, then passed to normalized chains by the degeneracy splitting. Degenerate chains are contractible by removing the least repeated degeneracy index successively, or by the usual projection successively subtracting $s_i d_i$ on the previously normalized part. The same argument with the two simplex directions gives the total-chain formula for bisimplicial objects. In that formula the shuffle comparison respects the shuffle products. The two orders of expanding a multiple shuffle give the same signed interleavings. Künneth over a field follows by choosing bases of cycles, boundaries and their complements. In countable chain spaces all choices can be made by the first independent element rule, with membership in a span a test on finite lists.
* Filtering an ordinary fibration by base cells gives on each relative cell its fiber chains shifted by the cell dimension. Over a disk use the contraction and lift it, with its reverse. On the boundary this gives the cellular differential with transport on fiber homology. In the simplicial version, take the ordinary pullbacks over individual simplices, gluing faces before adding the next dimension. This also proves the filtered formula for a family given by path pullback. One can check it on successive simplicial skeleta, since the map from the pullback over a disk to the product with a chosen fiber is a fiber homotopy equivalence there. A semialgebraic bundle with explicit local sections uses the same proof after subdividing the compact simplex into charts. Subdivision uses a Lebesgue radius as in §5.1 cited above, and the ordinary subdivision prism proves excision on small chains. The filtration thus has second group $H_a(B;H_b(\text{fiber}))$. Base transport is trivial for simply connected $B$ by lifting a contracting disk. All uses below are in the first quadrant, also for the chain cone of a comparison over the same base. At total degree $s$ only degrees through $s+1$ of chains enter. Higher differentials here simply mean taking a boundary after lifting through a finite number of lower filtration levels.
* In particular an isomorphism on total homology for a comparison over a connected, simply connected base implies an isomorphism on fiber homology. In the relative filtration the first nonzero fiber-cone group in column zero could neither support an outgoing differential nor be hit from a lower fiber degree. Conversely fiberwise homology equivalences over such a base give total equivalences. In a pullback of a fibration with trivial homology transport over that base, a homology equivalence of bases suffices too, using ordinary coefficient change. A homology equivalence between simply connected spaces induces a homology equivalence on loop spaces. To see this, pull back the path fibration on the target to the source. Its total space is homologically a point by the preceding comparison. Compare to the path fibration of the source and use the fiber-cone argument. These statements apply with integral or localized coefficients. In applying a comparison to virtual complex Thom spectra use the same filtration over trivializing simplices. Ordinary chains then have the orientation shift, canceled by the virtual desuspension, and transition maps act with sign $+1$.
* For a connected based $Z$ let $\Omega Z$ use Moore loops. The map $B\Omega Z\to Z$ on a bar simplex of loops evaluates the concatenation at the barycentric average of the successive end times, including time zero. This is compatible with faces and degeneracies. It is a homology equivalence. Indeed use the two-sided bar with an extra final path starting at the basepoint and with arbitrary end. Forgetting that path is a degreewise equivalence since this path space contracts. The endpoint map to $Z$ has over each base simplex a bar with last factor equivalent to the regular left loop space, by a chosen path to that simplex and its reverse. Its fiber bar contracts by the extra degeneracy inserting the unit at the end. The comparison over cells just described applies degreewise and then on total chains. Endpoint and barycentric evaluation agree up to the homotopy moving the evaluation time to the end. The formula also respects products when the corresponding path lengths are synchronized.

For use below recall explicitly the James calculation. Write $J S^D$ for words in $S^D$, deleting a letter at the basepoint, and $J_i S^D$ for length at most $i$. Take $D\ge2$. The successive quotients are $S^{iD}$. The map $J S^D\to\Omega S^{D+1}$ extends the suspension adjunction on a letter by concatenation. One can give a letter a length tending to zero at the basepoint. It induces an integral homology equivalence. In the path fibration of $S^{D+1}$ only columns $0,D+1$ occur after cellular homology. The differential between them must give an isomorphism from fiber degree $a$ in the top column to fiber degree $a+D$ in the bottom column, with the positive bottom degrees below $D$ zero, since the total space contracts. Concatenating a loop at the path's source preserves base filtration, so these differentials are multiplication by the transgression of the fundamental class. The one-letter adjoint realizes this class by lifting the two cones of the suspension, with their difference on the equator the indicated loop. This proves that the homology is polynomial on that class, as is the homology of the James model by concatenating its product cells. The spaces are simply connected, so the loop comparison also holds by the preceding rule.

One compact semialgebraic carrier for $J_i S^D$ is the image of the product of $i$ spheres by the word formula $\prod_h(1+\xi(x_h))$ in the tensor algebra truncated above degree $i$, where
$$
          \xi(x)=(\|x-*\|^2,\ \|x-*\|^2 x)
$$
in Euclidean sphere coordinates. The highest nonzero tensor gives reduced length and, by dividing one changed-coordinate entry by the all-first-coordinate entry, each coordinate of each remaining letter. Thus the fibers are exactly the deletion identifications. The quotient is compact, and all word formulas on finite stages are continuous semialgebraic maps by the finite quotient and ordered-field tests of §5.1. The relative word-cell argument can be made by shrinking a neighborhood of the basepoint in each letter to the basepoint, through maps fixing it and not increasing the distance in that neighborhood. For example use a radial cutoff in a small spherical cap. This deforms a neighborhood of $J_{i-1}$ in $J_i$ into $J_{i-1}$ and preserves the smaller stage throughout. Excision then compares the relative pair to the product of $i$ letter disks with its boundary. The same holds for the pullback of the path family to the word cell, lifting the deformation by appending the corresponding endpoint path. Thus no triangulation of an arbitrary family of word-valued maps is needed.

All these verifications use countable simplicial objects and first-order assertions about chains, maps from finite spheres, and their relative fillings. A countable connected union requires only finite simplices at a time. Programs for singular products, cones, free bars, successive words and the finite Thom formulas have a single arithmetic description for varying indices. In particular a comparison of homology groups means assertions of lifting and equality for finite chains, even where no uniform bound on a lifting search is asserted.

## B. Bott and configuration comparisons for D

We use the conventions of D.1. Spaces of finite-dimensional matrices, points, rectangles and loop parameters below use semialgebraic singular simplices with real algebraic constants. A simplex in a union uses one finite stage. Relative chains can be computed by subdivision on compact simplices as in §5.1 of [the Smith–Toda argument](../308-smith-toda.md). For the stable constructions use the free spectra, smash products and telescopes of its §§2–3. We give the integral comparisons before any localization.

### B.1. The map from $BU$ to $\Omega SU$

This is the geometric Bott comparison, compare [May–Ponto, §21.6](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/mayponto.pdf#page=348). Give $\mathbb C^\infty$ two interleaved lists of axes, the reference and the auxiliary axes, with the first reference axis $e_1$. Write $R_a,U_a$ for the first $a$ axes in each list, meaning their spans. Take
$$
 BU=\bigcup_a\operatorname{Gr}_a(R_a\oplus U_a),
 \qquad W\longmapsto W\oplus(R_{a+1}\ominus R_a)
$$
under stabilization, with basepoint $R_a$. Write $SU=\bigcup_n SU(n)$ on the first $n$ axes in the interleaved order. Denote orthogonal projection by $P$. The virtual bundle is $W-R_a$ and the map is
$$
 b(W)(z)=(1+(z-1)P_W)(1+(z^{-1}-1)P_{R_a}),\qquad |z|=1 .
 \tag{B1}
$$
The determinants cancel, the loop is based at $1$, and the formula is unchanged on adjoining a reference axis. Use a piecewise rational degree-one parameter for the unit circle starting and ending at $1$, for example stereographic parametrization with the omitted point at the ends. For a based Moore map take the length $\|P_W-P_{R_a}\|$ in the Euclidean matrix norm. At length zero take the unit. Continuity there follows by subtracting the two first factors with $W$ and $R_a$ and bounding uniformly in $z$.

For block sum $\oplus$ embed the two copies of each list in its odd and even positions. There is a specified based homotopy
$$
 b(W\oplus W')\simeq b(W)*b(W')
 \tag{B2}
$$
with loop concatenation on the right. At first the formula is the pointwise product on disjoint blocks. Move each of the two embeddings of the axes to the identity, using conjugation $g\mapsto 1+J(g-1)J^*$ for an isometric inclusion $J$. Such a path is uniform on all finite inputs. Starting with the identity, place one basis vector at a time at its specified image by a swap among the axes still available in that list, keeping earlier images fixed. Use the unitary path to a swap obtained by multiplying the difference line by a half-circle of phases. Use successive time intervals ending at $1-2^{-l}$ for $l=1,2,\ldots$ and take the specified embedding at $1$. On the first $l$ vectors of a list the path is already fixed after $l$ steps. This gives finite formulas for every family and allows both conjugations even when their moving supports overlap. To pass from pointwise multiplication to concatenation, first change to total length $L+L'$ for input lengths $L,L'$. At time $t$ interpolate linearly from the two clocks $tL/(L+L'),tL'/(L+L')$ to $\min(t,L),\max(t-L,0)$. The zero-length case is the unit. These homotopies keep the pair of basepoints fixed.

We verify the homology identification and the finite-stage generators. For $n\ge2$ use the bundle
$$
 SU(n-1)\longrightarrow SU(n)\xrightarrow{\pi_n} S^{2n-1},
 \qquad \pi_n(g)=ge_n .
$$
Over nearby unit vectors $v,w$, transport $v$ to $w$ and take the unitary part of orthogonal projection $v^\perp\to w^\perp$ on the complement. Correct the determinant on the latter by the $(n-1)$-st root of its required phase nearest $1$, shrinking the neighborhood if needed. This continuous semialgebraic transport is the identity for $v=w$. Thus one can lift on compact parameter disks by finitely subdividing homotopy time. The same formula lifts for fixed-length loops, keeping the endpoints fixed, and gives the loop fibration with fiber $\Omega SU(n-1)$. Here and below use this argument with **fixed-length** loops to compute homotopy fibers. Rescaling and padding compare with Moore loops compatibly with the projections and with concatenation up to homotopy. Constant loops of variable length have the canonical contraction by shortening. The homotopy sequence gives $\pi_1 SU(n)=\pi_2 SU(n)=0$ starting from $SU(1)=*$.

For $L\in\mathbb CP^{n-1}$ use the loop $a_n(L)$ given by (B1) with $W=L$ and $R=\mathbb C e_1$ in $\mathbb C^n$. Restricting to a smaller coordinate projective space gives the earlier formula. The adjoint of $\Omega\pi_n\,a_n$ is
$$
 (z,L)\longmapsto e_n+(z-1)P_L e_n .
$$
It takes the collapsed part $z=1$ or $L\subset e_n^\perp$ to $e_n$. Off this part it has a continuous inverse. For $y\ne e_n$ the line must be $\mathbb C(y-e_n)$, and the equation for $z$ has exactly one solution, of modulus one since $y$ and $e_n$ have equal norm. Indeed on that line the two projections differ by $y-e_n$ and have equal nonzero norm, while the complementary projections agree. Thus on the quotient $S^1\wedge(\mathbb CP^{n-1}/\mathbb CP^{n-2})$ the degree is $\pm1$. By the path-fibration calculation in D.1 the top class of the projective space therefore maps to a polynomial generator in $H_{2n-2}\Omega S^{2n-1}$.

Write $z_i$ for the image under $a_n$ of the coordinate $\mathbb CP^i$ class, $1\le i<n$. Then
$$
 H_*(\Omega SU(n);\mathbb Z)=\mathbb Z[z_1,\ldots,z_{n-1}],
 \qquad |z_i|=2i .
 \tag{B3}
$$
Induct in the loop fibration. The base and fiber groups are free in even degrees, so no differential is possible. The filtration is multiplicative by applying the cross product on base simplices and then concatenation over base concatenation. On the second page this uses the corresponding base and fiber products, since transport is trivial. The previous generators are in fiber filtration zero and the last one projects to the generator just computed. Their ordered monomials give the associated graded basis and hence a basis by the finite filtration in each degree. Products commute by the interchange of loop concatenation and pointwise multiplication, each having the constant loop as unit up to reparametrization.

The Schubert disks and line calculation of §§5.1–5.2 of the Smith–Toda argument give $H^*BU=\mathbb Z[c_1,c_2,\ldots]$ for the virtual Chern classes. To recall the integral basis check, in degree $2l$ the stable cell count is the number of partitions of $l$, with no odd cells. Restriction to sums of lines gives the elementary symmetric functions in the degree-two roots. The monomial symmetric functions are integral polynomials in them by subtraction of leading monomials. They pair with products of the line homology classes indexed by partitions by the identity matrix, with signs fixed by the root convention. Thus those products are an integral basis. A line minus a fixed line is represented in our model by using $e_1$ and sufficiently many auxiliary axes and padding with fixed reference lines. Its image by $b$ is $a_n$ up to a fixed coordinate change, joined to the ordinary inclusion by a finite unitary path. Equations (B2) and (B3) show that $b$ induces an integral homology isomorphism. It is a weak equivalence since both spaces are simply connected, by the fiber comparison and bottom Hurewicz argument of [§1 of the Curtis proof](../316-curtis.md). In particular this direction of the equivalence supplies the virtual complex bundle on the loop side without having to choose inverses separately for different finite subgroups.

### B.2. Thom spectra and the product

Let
$$
 E_n=BU\times^h_{\Omega SU}\Omega SU(n),\qquad
 X(n)=E_n^{W-R}.
 \tag{B4}
$$
A simplex of $E_n$ records $W$, a loop $\gamma$ in $SU(n)$, and a path from $b(W)$ to the inclusion of $\gamma$. Use the constant data for its basepoint. The projection to $\Omega SU(n)$ is a weak equivalence by (B1) and the homotopy pullback. There is a homotopy fiber sequence
$$
 E_n\longrightarrow E_{n+1}\longrightarrow \Omega S^{2n+1}
$$
where the last map uses $\Omega\pi_{n+1}$. Indeed after projecting it is the loop sequence just proved, with the nullhomotopy on the composite given by shortening the constant loops. All these maps respect the virtual bundle on the first two spaces. They may be used as path pullbacks. In particular a path replacement of a total space carries the bundle by projection. The line maps of B.1 have lifts to $E_n$ with bundle $L-\mathbb C$, using the unitary paths there.

For the product on $E_n$ take block sum in $BU$ and concatenate the loops in $SU(n)$. The comparison path first uses (B2) with Moore length the sum of the two lengths in (B1), then the two given comparison paths with the loop concatenation performed pointwise in the path parameter. For Moore paths one may run their parameters simultaneously on the sum of their lengths, staying at the endpoint of a finished path. This produces maps compatible with increasing $n$, over block sum. Either unit insertion induces a weak equivalence by the projection to $\Omega SU(n)$. In the union $E_\infty$ the loop endpoint is unrestricted, so projection to $BU$ is a homotopy equivalence by shortening the comparison path at its free end.

Here are details realizing the Thom objects and their comparisons. These apply also to pullbacks to the spaces in D. Restrict first to a fixed reference rank $a$ on the base, meaning the inverse image of the displayed Grassmannian of B.1. For the rank-$a$ bundle use the fiberwise one-point compactification with the entire infinity section then collapsed. This can be done simplicially. First take the simplices of the base with an extra semialgebraic family of points of the compactified plane over them, retaining the base even at infinity. Quotient the simplicial set by the infinity section. A compactified-vector coordinate is the pair
$$
 (su,s),\qquad u=v/\sqrt{1+\|v\|^2},\qquad s=1-\|u\|^2 ,
$$
with $(0,0)$ at infinity, and $v\in W$. Direct sum of the original vectors and absorption at infinity are continuous and semialgebraic, since the squared norms add. This gives actual maps on the simplicial quotients. On a base simplex the bundle has a frame by the projection formula of §5.1 cited above. The relative chains over this simplex modulo its boundary give the base orientation times the top reduced class of the compactified plane. Indeed the compactified bundle and its section are a product pair there. Changes of unitary frames act by degree $+1$. Filtering by these simplices proves the ordinary integral Thom isomorphism, compatible with direct sum and restriction. It proves the same assertion for a relative Thom object of a pair.

Desuspend the Thom space by $2a$. On increasing $a$ use addition of the standard new complex coordinate, and take the telescope of the resulting maps of shifted suspension spectra. These are connective spectra. For example the filtration by framed base simplices has successive cofibers the ordinary base cells shifted up by $2a$ before the desuspension, by the product-pair calculation on a simplex. The Thom isomorphism thus identifies their ordinary homology with that of the base, naturally for all the comparisons. Any homology equivalence used on the bases therefore gives a stable equivalence after taking these Thom objects, by bottom Hurewicz. The fixed fiber gives $\eta_n:S\to X(n)$. In particular $\eta_1$ is an equivalence. The homology map $X(n)\to X(\infty)$ identifies under Thom isomorphism with the polynomial inclusion of (B3). On pullbacks to the Moore path families of D, adjoining a base loop leaves the plane and compactified vector unchanged. Consequently the module actions there commute strictly with the rank transitions.

For clarity, the product $X(n)\wedge X(n)\to X(n)$ uses direct sum, including the same ordering of the two reference spaces as of the ambient axes. One can keep the suspension choices literal using the free spectrum roofs (3a) of the Smith–Toda argument. For the rank-$a$ space $T_a$ in this paragraph use $F_{[a]}T_a$ and pass to the next term across
$$
 F_{[a]}T_a\ \longleftarrow\
 F_{[a+1]}(K\wedge T_a)\ \longrightarrow\ F_{[a+1]}T_{a+1},
 \qquad K=S^1\wedge S^1 .
$$
On two inputs use common ranks and the interleaving bijection $[a]\sqcup[a]\to[2a]$ on the free supports. Use the same bijection for the plane coordinates. On the two middle objects the two new suspension coordinates go to axes $2a+1,2a+2$. Thus one gets a map of roof diagrams to the diagram with rank step two. Both squares commute by the actual direct sums and the equality of the path formulas after padding. This uses the free smash formula (3) there. The rank-step-two telescope maps by the usual two-step structure comparisons to the same stable object. Equivalently pass through the roof for the two consecutive steps by first moving one suspension coordinate to its level and then the other. These comparisons are equivalences on the unions, since every finite initial segment of roofs compares by the last term. The same finite-segment argument on a rectangle of two indices shows that the common-rank diagram of smashed roofs represents the smash of the two telescopes. Here the backwards arrows are stabilization equivalences and remain so under the displayed cellular smashes. Thus there is a single product $\mu_n$ in the stable category. The endomorphisms $\mu_n(\eta_n\wedge1)$ and $\mu_n(1\wedge\eta_n)$ of $X(n)$ are equivalences by the base calculation and Thom isomorphism.

Finally
$$
 \operatorname{hocolim}_n X(n)\simeq X(\infty)\xrightarrow{\ \simeq\ } MU .
 \tag{B5}
$$
The first comparison follows by finite support, or by homology and connectivity. For the second, forget the comparison path and loop and include the two lists of axes in $\mathbb C^{[a]\times[N]}$ as slots with second coordinate $1,2$. Use the same compactified-vector formula, forgetting the base at infinity, in the model of §5.1 of the Smith–Toda argument. This gives a map from the roof diagram to $MU$ by free adjunction. It induces the stable Grassmannian identification on Thom homology. Indeed the rank and the ambient excess in $\operatorname{Gr}_a(\mathbb C^{2a})$ both tend to infinity. The Schubert dimension estimate there gives the comparison in every fixed degree. This proves (B5). The map preserves the fiber unit and intertwines the product with the stated $MU$ product. In the two-input roof diagram this follows from block addition on the original vectors, with the very same permutation on support slots and on the target of the free adjunction. In particular the identification needed for nilpotence holds with the prescribed unit and multiplication. No choice of a strictly multiplicative inverse of (B1) is involved.

### B.3. Configurations, columns and the bar of a strip monoid

Set $D=2m\ge2$, $q=D-1$. Write $\mathcal R_k$ for ordered $k$-tuples of closed axis-parallel rectangles with positive side lengths, pairwise disjoint and contained in the open unit square. Use
$$
 D_k=\Sigma^\infty\big((\mathcal R_k)_+\wedge_{\Sigma_k}(S^q)^{\wedge k}\big),
 \qquad D_0=S .
 \tag{B6}
$$
Taking centers gives the same model up to equivalence as $\operatorname{Conf}_k(\mathbb R^2)$. Indeed first shrink each half-side to its minimum with a common safe radius and then change to equal squares of that radius. Take for example one tenth of the minimum of all center-to-wall and pairwise center distances in the maximum norm. The homotopy fixes centers, hence also the number of different horizontal coordinates. Use increasing semialgebraic homeomorphisms from the two open coordinate intervals to $\mathbb R$. Products are juxtaposition by affine rescaling into the left and right half-strips. The choices of positive widths and their reparametrizations are joined by linear interpolation of the dividing points.

There are finite models equivariant for all the permutation actions needed here. Triangulate the closed cube of center coordinates by ordering the $2k$ coordinates. Its outer faces and the pairwise collision loci form an invariant subcomplex. Retract their complement to the subcomplex of the barycentric subdivision on vertices corresponding to faces outside that subcomplex. In the barycentric coordinates erase the weights of excluded vertices and divide by the remaining positive sum, using linear interpolation for the homotopy. This construction commutes with permutations. Take a finite triangulated based sphere for each label, form the finite product pair relative to the faces where some label is the basepoint, and pass to the balanced quotient. The finite comparison to the singular model follows by the simplex product calculation on this free configuration carrier. Thus each $D_k$ has an explicit finite stable model, also for finite subgroups in place of $\Sigma_k$.

**The column calculation.** Here is the signed version of the [Fox–Neuwirth decomposition](https://nsalter.science.nd.edu/teaching/braidsspring2024/foxneuwirth.pdf). In the unordered configuration space of $k>0$ points let $O_r$ be the open subset where at least $r$ distinct horizontal coordinates occur. Filter the reduced chains in (B6) by these subsets, with empty set at $r=k+1$. On the base the coefficients are the sign system since $q$ is odd, and the degree shift is $qk$. This follows directly by trivializing the ordered cover on simplices. The label smash has just its orientation group in degree $qk$, and permutations act by their signs. Equivalently take the Thom space of $q$ copies of the permutation representation, by compactifying the labeled vector coordinates. The simplicial and compactified smashes have identical relative groups by the ordinary product-pair calculation on a simplex.

For $O_r$ relative to $O_{r+1}$ the strata are indexed by compositions $[i_1|\cdots|i_r]$ of $k$ into positive integers. Sort the columns from left to right and the points in a column by height. Each stratum is contractible, with coordinates given by these strict orders. Its normal coordinates are the horizontal displacements in each column modulo translation of that whole column, of total dimension $k-r$. Relative homology contributes one orientation group in degree
$$
 qk+k-r=Dk-r
$$
for each composition. For the excision description take tubes with mean-zero displacements in each column, of radius less than one tenth of the minimum distance between column centers, consecutive heights in a column and the walls, omitting empty minima. The $r-1$ largest horizontal gaps then recover the grouping, so different composition tubes are disjoint. The punctured tubes are exactly their parts in $O_{r+1}$. Subdivision of the compact supports of chains proves the excision comparison with the ordinary normal disk pairs. The same calculation without labels on an ordered space or any intermediate covering uses one generator in degree $k-r$ per lift of a stratum. In particular such spaces have zero homology in degrees $\ge k$.

The resulting chain groups for $D_k$ have product concatenation and differential
$$
 \partial[i_1|\cdots|i_r]
 =\sum_{s=1}^r(-1)^{s-1}\sum_{a=1}^{i_s-1}{i_s\choose a}
 [i_1|\cdots|i_{s-1}|a|i_s-a|i_{s+1}|\cdots|i_r].
 \tag{B7}
$$
Indeed the normal sphere meets the next strata in the rays separating one column into two. There is one transverse meeting per choice of the heights for the left part. A permutation of the particles permutes orientation blocks of size $q+1$, so all these choices give the same sign. More explicitly, orient the space $V$ consisting of $q$ label axes and one horizontal axis per particle, in that order. Let $C$ be the ordered list of the $r$ column translations. Orient the relative generator $N$ by
$$
 (C,N)=(-1)^{r(r+1)/2}V
$$
in the determinant line. For juxtaposition of $r$ and $r'$ columns, moving the second list of translations before the first normal contributes $(-1)^{rr'}$, canceled by the change in the displayed exponent. When column $s$ divides, appending its outward splitting direction to $C$ gives the new translation orientation times $(-1)^{r-s}$. The old common translation followed by the direction moving the right part to the right is positive in the two new coordinates. Changing the exponent now gives $(-1)^{s-1}$ with the outward-normal-first boundary convention. This proves (B7). There are no higher differentials or additive extension choices, as $Dk-r$ determines the filtration. The products on homology are the products calculated by these chains for the same reason. This is the cobar complex of a polynomial coalgebra with primitive generator of degree $D$, the column $i$ corresponding to its $i$th power after the cobar desuspension.

The column calculation also gives the indicated Bockstein on mod-$p$ classes in the top degree, as used in D.5. Factor out the part over $O_3$, taken empty if necessary. Its homology vanishes above $Dk-3$, so the quotient induces an isomorphism in degree $Dk-1$ and an injection in degree $Dk-2$ over the field. In this two-layer quotient lift the integral relative generator of the first layer to a chain. Its boundary lies in the second layer, where it represents exactly the sum in (B7). Subtract a chain of the second layer so this boundary literally equals the sum of chosen integral cycles with those coefficients. When all coefficients are multiples of $p$, division by $p$ before reduction therefore computes the homology Bockstein. The injection just noted determines its value in the full configuration spectrum.

**The strip model.** Let $T$ be the monoid of strips of width $L\ge0$ carrying such rectangles in $(0,L)\times(0,1)$ with labels in $S^q$. Multiply by horizontal concatenation, adding widths. The unit is empty of width zero. More precisely a simplex consists of a semialgebraic family of widths, a finite list of rectangles and labels, modulo permutation and deletion of labels identically the basepoint on that simplex. Restrict on faces and delete again. Width may be zero only for the empty list. These rules are compatible with degeneracies, and representatives with no identically trivial label are unique up to a permutation. Thus the model is a simplicial quotient, with finite equality tests. It is connected since the labels can all be moved to the basepoint and an empty strip contracts by its width. Filter by particle number $F_kT$. The empty part $F_0T$ is contractible. For $k>0$ the quotient $F_kT/F_{k-1}T$ is the configuration smash in (B6) with an extra positive width parameter. Indeed after collapse any face losing a particle goes to the basepoint. Normalize the nonempty strips to width one to remove this parameter.

Put $Z=\Omega S^{D+1}$ with ordinary unit-length loops, and $M=\Omega_{\rm Moore}Z$ in the horizontal direction. Scanning gives a monoid map $s:T\to M$. In a rectangle take the two normalized interval coordinates and its label in
$$
 S^1\wedge S^1\wedge S^q=S^{D+1}.
$$
Outside the rectangles use the basepoint. Use horizontal time of length $L$ and unit vertical time. All formulas agree on the boundaries, are semialgebraic on a simplex, and respect the label deletions.

**Scanning is an integral homology equivalence.** Filter the associative bar $BT$ by total particle number. In the quotient of weight $k>0$, filter in turn by at least $r$ total vertical columns, counted separately in each horizontal bar slot and then added. Nonempty strips have strictly positive widths and no centers at the edges. Thus merging adjacent strips preserves total column count. An end face deleting a nonempty strip vanishes in the weight quotient.

Here are details of the two filtrations on chains. In a fixed horizontal degree $a$, the weight quotient is a wedge over lists $k_1+\cdots+k_a=k$ of the smashes of the listed weight quotients, with $(F_0T)_+$ in a zero slot. For given $r$ relative to $r+1$, take the open condition of at least $r$ columns in the product of the configuration spaces of these slots. The same normal disk argument as for (B7) gives vertical homology only in degree $Dk-r$, one generator per composition of $k$ with $r$ parts together with its grouping by slots. The positive widths and the widths of empty strips give contractible extra factors. This relative calculation can be made on the simplicial quotients directly. In each ordered compact family of rectangles relative to trivial labels, the number and positions of columns are conditions on the rectangle parameter alone. The face maps losing a label are collapsed on both sides. Taking lifts of the ordered cover on a small parameter simplex gives exactly the orientation-system calculation above. The total-column open condition uses the sum across slots, so it also treats families for which the column counts in different slots vary.

Normalize horizontally. This commutes with the vertical homology comparison by the simplicial degeneracy splitting. A zero slot has on these groups just the class of the empty strip of width zero, so all lists containing one disappear. For each composition there remain the choices of $a-1$ cuts in its $r-1$ gaps. The internal faces remove one cut with the bar sign, by the juxtaposition orientation in (B7). This is the augmented simplex complex on $r-1$ vertices up to grading and overall sign. It contracts by adjoining the first vertex when $r>1$. For $r=1$ it gives just one generator in horizontal degree $1$. There are no further differentials since the vertical group for this relative calculation occupied one degree. The column filtration is finite for fixed $k$. Consequently the reduced weight-$k$ quotient of $BT$ has just one integral generator in degree $Dk$. Weight zero is contractible by scaling all widths to zero. Taking finite weight stages and then their union, $H_*BT$ is free of rank one in each degree $Dk$ and zero in the other degrees. Here $D\ge2$ separates successive degrees and all chains have finite support.

Compose $Bs$ with the evaluation $BM\to Z$ of D.1. It hits the degree-$D$ generator. Indeed take the bar edge of a singleton with a fixed rectangle in width one, parametrized by $S^q$. Use the cross product of the label fundamental class and the edge with endpoints identified, so that the empty strip of width one need not equal the monoid unit. After evaluation the adjoint collapses the complement of the chosen rectangle and has degree one on $S^1\wedge S^1\wedge S^q$.

For the higher powers, let $T\times_L T$ consist of two strips with the same width and multiply them vertically by rescaling their heights to the lower and upper half. This is a strict homomorphism to $T$ for horizontal concatenation. The inclusion $T\times_L T\to T^2$ is a homotopy equivalence of underlying spaces. Add padding on the right to give each strip the sum of the two widths. Scaling the amount of padding gives the two comparison homotopies, preserving equality of widths on synchronized inputs. Hence its bar induces an equivalence by the degreewise bar comparison. Scanning vertical multiplication is pointwise concatenation of vertical loops. The evaluation on the bar at the barycentric average of the successive horizontal times is compatible with it since those times coincide. Thus the homology image in $Z$ is closed under loop product, by lifting a cross product across the synchronized bar. By D.1 the degree-$D$ class generates $H_*Z$ polynomially. The ranks just computed prove that $BT\to Z$ and hence $Bs$ induce integral isomorphisms.

To deduce the assertion for $s$, both $T$ and $M$ are connected. Suppose the reduced chain cone of $s$ first has nonzero homology in degree $h$. In horizontal bar degree $a\ge1$, the comparison cone on normalized vertical chains has homology starting no lower than $h+a-1$. Indeed modulo degeneracies the vertical calculation is the tensor power of the reduced chains by shuffle. Replace one factor at a time and use the integral tensor sequence, since each other factor starts in homology degree at least one. This argument uses free nonnegative chains and permits torsion. The nonzero cone group in bidegree $(1,h)$ cannot be hit and cannot leave, as degree zero of the horizontal comparison has acyclic cone. This contradicts the bar isomorphism. Thus $s$ induces an integral homology isomorphism and a stable equivalence on suspension spectra by connectivity.

### B.4. The multiplicative stable splitting

Use the James comparison of D.1 and the scan of B.3 to identify the suspension spectra of $\Omega J S^D$, $M$ and $T$, with disjoint basepoints, respecting multiplication. We prove the precise Snaith splitting needed here, compare [Cohen–May–Taylor, *Splitting of certain spaces CX*](https://math.uchicago.edu/~may/PAPERS/26.pdf).
$$
 \bigvee_{k\ge0}D_k\ \xrightarrow{\ \simeq\ }\ A=\Sigma^\infty_+\Omega J S^D .
 \tag{B8}
$$
Its product is juxtaposition, its weight-zero inclusion and projection are the unit and augmentation, and its weight-one projection is stable double evaluation. In the James model the latter means the suspension of loop evaluation followed by the James evaluation $\Sigma J S^D\to S^{D+1}$, with the two suspension coordinates then removed.

Write $Y=(S^q)_+$, $B=\Sigma^\infty Y$, let $e:S\to B$ pick the basepoint label and let $\epsilon:B\to S$ forget the label. The cofiber of $e$ is $\Sigma^\infty S^q$, with quotient $c$. The pair $(\epsilon,c)$ is a stable equivalence onto $S\oplus\Sigma^\infty S^q$ by the split cofiber sequence. Write $i:\Sigma^\infty S^q\to B$ for the resulting section of $c$ with $\epsilon i=0$. In particular $ic=1-e\epsilon$. Map $D_k$ for $k>0$ to $\Sigma^\infty_+ F_kT$ by
$$
 (\mathcal R_k)_+\wedge_{\Sigma_k}i^{\wedge k},
$$
followed by forming the configuration in width one. Use the same map $i$ on every label. This is well-defined equivariantly. Represent $i$ by a zigzag of maps of cellular spectra with the backward arrows stable equivalences. Apply the permutation smash power to this zigzag and use the free parameter $\mathcal R_k$ before taking orbits. The resulting backward arrows remain equivalences by smash on cellular objects and then filtration by free parameter simplices. The same argument applies to comparisons of the zigzags and to a homotopy with the same parameter used on all factors. This is the free-action calculation of §§2.1–2.3 of the Smith–Toda argument. No averaging by $k!$ occurs.

For an explicit roof let $L=\Delta[1]/\partial\Delta[1]$, $K=L\wedge L$. Let $J$ here be the simplicial circle with two edges $a,b$ both from vertex $0$ to vertex $1$, based at $0$. Send $a$ to the nondegenerate edge of $L$ and $b$ to its vertex to obtain a degree-one equivalence $j:J\to L$. Put $K'=J\wedge L$. Use the space versions of $e,\epsilon,c$ and form
$$
 C=(K'\wedge Y)\cup_{K'\wedge e} CK' ,
$$
with a reduced cone, apex at parameter $u=0$, attached at $u=1$. Define $P:C\to K\wedge Y$ on the first piece by projecting each edge to the edge of $L$, using the original label on $a$ and $e\epsilon$ on $b$. On the cone use the label $e$ and send the first coordinate to $\min(r,u)$ modulo the endpoints of the interval, where $r$ is the edge parameter on either edge. Keep the second $L$ coordinate throughout. Then $Q=(1\wedge c)P$ collapses the cone and applies $j\wedge1$ on the suspension coordinates. This is an equivalence by the quotient by a contractible subcomplex. The composite $(1\wedge\epsilon)P$ has a simplicial nullhomotopy, from zero to that map, given by $\min(r,t)$ on the first piece and $\min(r,u,t)$ on the cone modulo endpoints. The min formulas are order preserving. Thus the maps $Q,P$ followed by stabilization give the roof $F_{\varnothing} S^q\leftarrow F_1 C\to F_{\varnothing}Y$. The composite with $c$ is literally its left leg, and the nullhomotopy for each forgotten label is uniform under permutations.

Projection onto the filtration quotient applies $c$ to every label, giving the identity by $ci=1$. Take the empty width-zero strip for $D_0$. This splits each stage by the cofiber sequence and (B8) follows by union. Under concatenation two width-one representatives give a width-two strip. Rescaling horizontally to width one gives exactly the juxtaposition defining $D_j\wedge D_k\to D_{j+k}$. This comparison is already compatible with all basepoint deletions before applying the reduced sections, and restriction of the permutation action to the two ordered blocks gives the two smash powers of the same $i$. It proves multiplicativity on the stable maps. Augmentation on positive weights is zero by $\epsilon i=0$.

To check weight one, suspend twice. Double evaluation of the scan on unreduced labels uses the collapse of the complement of the rectangles. Keep the rectangle list as a parameter. First pinch $S^2$ to $k$ marked copies of $S^2$, using the normalized coordinates of the unique rectangle containing a point in its interior, and using the basepoint elsewhere. This construction is equivariant with the action on the rectangle list and on the marks. On a marked copy only its own label is used, and all other labels are forgotten. Thus on balanced smashes one first singles out one position, leaving the group $\Sigma_{k-1}$ on the others. Forgetting the other labels after their reduced sections is the balanced smash of $k-1$ copies of $\epsilon i$ with the free parameter. It is zero for $k>1$, by using the same nullhomotopy on all those positions. For $k=1$ the rectangle space contracts and the collapse has degree one, giving the identity after applying $c i$. Weight zero evaluates to the basepoint.

For a simplicial implementation the pinch lands first in the semialgebraic singular complex of the geometric wedge. Thus a simplex meeting different rectangles is allowed to cross between the lobes. The map from the wedge of the individual singular complexes into this singular complex is equivariant and an ordinary homology equivalence by excision. After stabilization and the free-parameter comparison it is invertible. On the individual lobes the evaluation rule just given is literal. This proves the projection assertion including the finite transfer implicit in the choice of one distinguished position.

**Subset transfers.** For D.5 we also spell out the stable map for choosing a subset of size $j$ of $k$ points. Over an ordered configuration of distinct complex centers $z_l$ embed the set of choices in a fixed real coordinate space by the coefficients of the monic polynomials $\prod_{l\in I}(t-z_l)$, $|I|=j$. They are distinct and permutation of the input permutes these choices. Use disjoint open coordinate cubes about the images of the choices, with radius one tenth of the least positive separation in the maximum norm, or radius one for a single choice. On the compactified coordinate space pinch the complement of these cubes to the basepoint and expand each cube by the orientation-preserving coordinate identification with Euclidean space. Retain the configuration, its sphere labels and the chosen subset on each marked copy. Use the singular wedge comparison of the preceding paragraph and descend along the free permutation parameter. Desuspending gives the transfer to the subset cover with the pulled-back labels. Then send the two subconfigurations to the two factors.

This construction is natural for the pullbacks and products of covers used there. Two choices of separating coordinates give stably homotopic pinch maps. Put them in disjoint blocks, interpolate the centers by $(1-t)f\oplus tg$ and use continuously varying sufficiently small radii. At either end extra coordinates are ordinary suspensions, since in the unused directions the coordinate collapse of a cube has degree one and is homotopic to the identity by expanding the cube. Product covers can take product boxes, one factor for each choice, adjusting radii by shrinking before expanding. For disjoint sums of covers arrange the families in separate larger boxes, which gives addition of stable maps. On trivialized simplices the transfer is the sum over sheets with degree one on each, so the construction agrees also with the covering transfer in ordinary homology. All formulas admit finite semialgebraic codes, including their homotopies.

### B.5. Two facts about the ordered configurations

Write $P_k=\operatorname{Conf}_k(\mathbb C)$, in the ordered convention. Projection forgetting the last point has fiber the plane with the preceding points removed. For local trivializations move each old point by a translation on a small neighborhood, tapered linearly to zero at the boundary of its own disjoint disk. For displacements less than half the disk radius these maps are homeomorphisms. Along lines parallel to the displacement they are strictly increasing with continuous inverse, which is also semialgebraic by its graph formula. Over a compact family one can use disjoint disks with uniform radius by the positive minimum separation. This proves the fibration comparison on simplices used in D.1. The punctured plane has reduced integral homology free in degree one on its puncture circles, by excision in the pair with the full plane.

Let $\omega_{ij}\in H^1P_k$ be the class of the argument of $z_j-z_i$, using the map to the unit circle. Reversing the difference does not change the class. The classes $\omega_{ik}$ for $1\le i<k$ restrict to the basis dual to the puncture circles. Consequently an integral cohomology basis is given by
$$
 \prod_{a=1}^s\omega_{i_a j_a},\qquad i_a<j_a,\qquad j_1<\cdots<j_s .
 \tag{B9}
$$
Indeed $1$ and the indicated global classes give the fiber basis on every simplex. The comparison using cup product with them is an isomorphism by the base filtration, first on the cells and then in each total degree. Induct from the contractible $P_1$. This proof works over a field as well. For three indices the cyclic sum of $\omega_{ij}\omega_{jl}$ is zero. To verify this take coordinates $z_i$, $v=z_j-z_i$ and $w=(z_l-z_i)/v$ in $\mathbb C\times\mathbb C^\times\times(\mathbb C-\{0,1\})$. The three classes are represented by arguments of $v$, $v(w-1)$ and $vw$ up to constant phases. Expanding gives zero since the last factor has no degree-two group. Squares of the individual classes vanish by restriction from the circle.

**Cyclic restriction.** In (B9) group basis monomials by the partition into connected components of their edge sets. This decomposition is permuted by relabeling. Indeed the triangle identity reduces two edges with the same larger endpoint to terms with strictly smaller sum of larger endpoints, preserving the partition. Every basis edge set is a forest since the largest vertex of a cycle would have two smaller neighbors. For $k=p$ prime, the regular group $C_p$ thus acts freely on the indexing partitions in degrees $1,\ldots,p-2$. A partition invariant under a transitive cyclic group of prime order has equal block sizes, hence is discrete or indiscrete. Consequently in those degrees $H^s(P_p;\mathbb F_p)$ is free over $\mathbb F_p[C_p]$, by taking a basis on one partition of each orbit and translating it.

It follows that
$$
 H^{p-1}(BC_p;\mathbb F_p)\longrightarrow H^{p-1}(P_p/C_p;\mathbb F_p)
 \quad\text{is injective}.
 \tag{B10}
$$
Indeed use the simplicial free resolution for the action and filter over $BC_p$. It computes the quotient cohomology since the action is free, by contracting the resolution over each lifted simplex. In the second page $H^a(C_p;H^sP_p)$ the positive columns in the indicated rows vanish by freeness, as is also immediate from the cyclic resolution. In column zero the invariants there are norms. They lift by the transfer for the ordered covering, since restriction after transfer sums the translates. Thus no differential from the intervening rows can hit $(p-1,0)$, proving (B10). This proof includes $p=2$ with no intervening rows. In homology the map onto $H_{p-1}BC_p$ is surjective by duality over the field, while $P_p/C_p$ has no homology above $p-1$ by B.3.

**Ordered operations.** The homology of the ordered little rectangles is spanned by iterated insertions of the zero-dimensional binary product, the degree-one binary class and the singleton, with relabelings. The degree-one class is the loop taking the second center once around the first. For the proof forget the last point as above. The product with a new singleton placed on the right gives a homology section. Also, at each input $i$ insert the binary loop with the extra point labeled $k$. With rectangles this uses a small loop inside the $i$th rectangle around its center. Forgetting the new point keeps all old centers fixed. On this family $\omega_{jk}$ has circle coefficient $\delta_{ij}$ because the loop misses every other rectangle. Pairing against (B9), the section detects the basis pulled from $P_{k-1}$, and the inserted loops on old cycles pair dually with the products by $\omega_{ik}$, up to the ordering signs. They vanish against old classes with no such factor. This proves spanning by induction and identifies the two generating operations without requiring a presentation of the full operad.

All comparisons in B use explicit maps or finite diagram constructions from D.1 and the stable calculus. In particular the arity in (B6) changes the size of a finite list acted on by a finite permutation group. Bar and column arguments in a given degree use bounded horizontal degrees and finite weight stages, followed by union on finite supports. The inductions on rank, on the number of labeled points and on the ordered monomials assert arithmetic statements on chains and finite fillers. They do not build a sequence of successively stronger comprehension oracles.

## D. Proof of the cobordism criterion

### D.2. A sequence of intermediate spectra

Use the following results of the geometric calculation in B. There are spaces $E_n$ with rank-zero virtual bundles and Thom spectra $X(n)$, with compatible unit maps, for $n\ge1$. We have
$$
 X(1)\simeq S,\qquad \operatorname*{hocolim}_{n} X(n)\simeq MU_{(p)} .
$$
The product on each $X(n)$ gives an equivalence after inserting its unit in the first factor. The composite $E_{n+1}\to\Omega SU(n+1)\to\Omega S^{2n+1}$ has homotopy fiber $E_n$ with the restricted bundle. Pull it back along $J S^{2n}\to\Omega S^{2n+1}$. The total space $E$ of this homotopy pullback has Thom spectrum equivalent to $X(n+1)$ by D.1. Its map to $J S^{2n}$ still has fiber $E_n$. Use paths for these and all subsequent homotopy pullbacks.

For $D\ge2$ even define
$$
 H:J S^D\longrightarrow J S^{pD}
$$
by taking the lexicographically ordered $p$-subwords, smashing the letters of each. This is compatible with deletion of basepoints. On the cell in degree $apD$ its degree is
$$
       \frac{(ap)!}{a!\,(p!)^a}.
$$
For the count, on a product of $b$ letter spheres the pullback of the cohomology generator of degree $aD$ is the sum of the products of generators over all $a$-subsets. This follows by setting all but the selected letters to the basepoint and using the degree of the quotient onto the word cell. For the $p$-subwords only partitions into disjoint $p$-blocks can therefore contribute. All signs are positive since $D$ is even. The degree is prime to $p$, by counting multiples of successive powers of $p$ in the factorials.

There is consequently a $\mathbb Z_{(p)}$-homology equivalence
$$
       J_{p-1}S^D \longrightarrow \operatorname{hofib}(H)
 \tag{D2}
$$
using the constant nullhomotopy on words of length below $p$. We give details to justify the assertion about the fiber. Write $z_i$ for the cohomology basis dual to the cell of length $i$ in the source of $H$. Cohomology there is free over the target cohomology, on $z_0,\ldots,z_{p-1}$. Indeed multiplying the pullback of the length $a$ class by $z_i$ yields the preceding degree times $\binom{ap+i}{i}z_{ap+i}$, with binomial a $p$-unit by the product formula for $i<p$. This uses the same calculation on letter products. Replace $H$ by a fibration. The chain map to the direct sum of copies of the base chains shifted by $iD$, obtained by cap product with those $z_i$ followed by projection, is an isomorphism in total homology. This follows by evaluating against the base basis, since the two ordinary homologies being compared are degreewise free. It preserves base skeletal filtration, with map on each relative cell given by the fiber restrictions of the $z_i$. For example one may take the front-face cap formula in the product over the cell, where excision and contraction identify these restrictions. By the lowest fiber-cone degree argument of D.1, the restrictions give an isomorphism from fiber homology to this list of coefficients. They already pair as the identity on $J_{p-1}S^D$. This proves (D2).

The cap comparison in (D2) can use actual arithmetic cochains. Over $R=\mathbb Z_{(p)}$ order the basis of each group of normalized chains. In the image of $d:C_s\to C_{s-1}$, for every position $l$ form the ideal of $l$-th coordinates of boundaries supported through $l$. For a nonzero ideal take an element of least valuation, normalize that coordinate to a power of $p$, and keep a preimage in $C_s$. These choices are arithmetic tests on finite chains. Descending elimination at the last occupied position expresses any boundary uniquely in this basis. The resulting section $h$ makes $1-hd$ a projection to cycles. At $s=iD$ on the James space take the coefficient of the word generator of $H_s$ on those cycles. Search for the multiple with a witnessed bounding difference. The projection followed by this coefficient is a cocycle representing $z_i$. Pull it back along the projection of the fibration replacement. This works in one arithmetic table for all the needed indices.

Set $D_j=2np^j$ for this paragraph only, $B_j=J S^{D_j}$, and let $h_j:E\to B_j$ be the given projection followed by $j$ successive James maps $H$. Use $G_j$ for the Thom spectrum on its homotopy fiber at the empty word. Thus $G_0\simeq X(n)$. For fixed $j$ put $D=2np^j$, $B=J S^D$. By (D2) the Thom spectrum on the homotopy pullback of $h_j$ along $J_{p-1}S^D\to B$ is equivalent to $G_{j+1}$. Indeed first pull $h_j$ back to the fiber of $H$ to get the fiber of $Hh_j$, then use (D2) on the bases. The homology transport of the pulled-back fibration comes from the simply connected $B$.

The ring used in this single step is
$$
       A=\Sigma^\infty_+\Omega B .
$$
Let $K_i$ be the suspension spectrum with disjoint basepoint of paths in $B$ from the empty word to $J_i S^D$, for $0\le i\le\infty$. Prepending loops gives a left $A$-action, with $K_0=A$ and $K_\infty$ equivalent to the trivial module $S$ by augmentation. Appending loops to the fiber paths of $h_j$ gives $G_j$ a right $A$-action. It leaves the point of $E$ and its bundle data unchanged. Write $\otimes_A$ for the two-sided bar smash. We have
$$
     G_j\otimes_A S\simeq X(n+1),
     \qquad G_j\otimes_A K_{p-1}\simeq G_{j+1}.
 \tag{D3}
$$
In fact, concatenate the incoming path, the loops of the bar simplex and the outgoing path. This gives the comparison to the homotopy pullback over each $J_i S^D$ with the indicated Thom data. Over a disk of the base the outgoing path family is equivalent by appending a chosen path to the regular left action. The comparison is then the augmentation of a bar with last factor $A$, an equivalence by the extra unit degeneracy. Filtering by base cells proves the equivalence globally. All these spectra are connective. Alternatively one can check the same argument on ordinary homology and use connectivity once at the end.

Over a parameter simplex a path family is trivialized up to homotopy by appending a chosen path from the chosen vertex to the parameter and, in reverse, appending its reverse. Use the radial segments of the parameter simplex and its given base map. Cancel the resulting backtracks by shortening. The formulas commute with prepending loops. They change no bundle coordinate of the incoming Thom data. Hence the comparison of (D3) over each relative cell is the augmentation of the regular bar tensored with the cell pair. The Thom construction in B.2 gives this assertion rank by rank, with the same rank transitions, and the bar contraction inserts the final loop as a bar slot and replaces the final factor by the unit.

Here are precise conventions for the elementary module arguments. We only use modules with an action by the explicit loop monoid, and cylinders, bars, quotients, smashes with trivial factors and shifted cones of such modules. Take derived bars by the simplicial formula with terms $M\wedge A^{\wedge a}\wedge N$, replacing underlying smash factors by cellular ones as needed. In the geometric model all loop actions are strict by the Moore formula. One can use the ordinary free-module resolution $B(A,A,N)\to N$, split on underlying objects by an extra degeneracy. Its terms are free on the underlying factors. Thus a map from a shifted free module $A$ in this calculus is specified up to homotopy by the image of its generator. To see this also after local replacement, attach the free-module images of the ordinary tests of §2 of the Smith–Toda argument. Lifting is ordinary lifting on the generator, and the added filling cells are stable equivalences on underlying objects by the ordinary smash formula. Equivalences of modules are tested on underlying spectra, by the same cellular lifting rule with free-module cells. These assertions also follow using an underlying cellular replacement in the free-module bar. Levelwise the loop factors are just simplicial spaces with disjoint basepoint, tensoring which preserves cellular equivalences by filtration over their simplices. The simplicial degeneracies insert the unit, a simplicial inclusion. The bar therefore preserves triangles, preserves equivalences and adds lower connectivity bounds for connective $A$, by filtering by bar degree. The argument for triangles uses the same finite face identifications on the two ends and the cylinder. For connectivity it uses that the bar degree adds a nonnegative suspension. Every object and every free-filling recipe in this paragraph has a uniform countable presentation. We take only ordinary homotopy groups or bar smashes of them, not sets of all their module maps.

### D.3. The connectivity estimate

Fix a finite spectrum $V$ with cells in degrees $\ge-d$ for $d\ge0$ and a map $u:S\to V$. Use the telescope
$$
        T=\operatorname*{hocolim}_{b\ge0} V^{\wedge b}
$$
with transition appending $u$. Suppose $X(n+1)\wedge u$ is null. For $D=2np^j$ satisfying $D-1>d$ we claim
$$
                    G_j\wedge T=0 .
 \tag{D4}
$$
The proof only needs connectivity and lifting across successive triangles, avoiding any convergence assertion about Adams filtration on $T$.

Start with the left module $I_0=A$. Given $I_s$, put $C_s=S\otimes_A I_s$ and let $I_{s+1}$ be the fiber of the natural map $I_s\to C_s$ with trivial action on the right. Represent this map by the roof
$$
   I_s\ \longleftarrow\ B(A,A,I_s)\
          \longrightarrow\ B(S,A,I_s).
$$
Use the shifted cone of the right arrow. The left arrow is the bar equivalence. On underlying objects the map from $I_s$ is the inclusion of bar degree zero on the right. If $I_s$ is $c$-connective, its cofiber is $(c+D)$-connective. Indeed the positive-degree layers have the form
$$
       \Sigma^a\overline A^{\wedge a}\wedge I_s,\qquad
       \overline A=\operatorname{cofib}(S\to A),\quad a\ge1,
$$
and $\overline A$ is $(D-1)$-connective. This latter assertion follows from the $(D-1)$-connectivity of $B$ as a space and the reduced loop-space cells or Hurewicz. More directly, in the path-space calculation of D.1 no base column of positive index below $D$ is available to kill positive fiber homology in degrees $<D-1$, and the fiber is connected. Consequently $I_s$ is $s(D-1)$-connective by number induction.

Set $W_s=G_j\otimes_A I_s$. These spectra have the same lower bounds and $W_0\simeq G_j$. The cofiber of $W_{s+1}\to W_s$ is $X(n+1)\wedge C_s$ by (D3), since the action on $C_s$ there is trivial. Take any degree $e$ class at $W_0\wedge V^{\wedge b}$. After $s$ appends it lifts to
$$
      \pi_e(W_s\wedge V^{\wedge (b+s)}).
$$
Indeed at each step the appended map is null on the displayed cofiber, so exactness gives the next lift. The last group vanishes for $s(D-1)-d(b+s)>e$. Since $D-1-d\ge1$, we can take $s=\max(0,e+db+1)$. This proves (D4). The induction assertion about a lift has a number witness at each stage, and the objects $I_s$ themselves are given by finite iteration of a fixed bar and cone recipe.

### D.4. The two boundaries in the James filtration

Fix $D=2np^j$, $B$, $A$ as above. This is the path-module version of [DHS, Constructions 3.5, 3.7 and formula (3.13)](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/dhs.PDF). The successive quotients are
$$
         K_i/K_{i-1}\simeq \Sigma^{Di} A .
 \tag{D5}
$$
Quotients denote cofibers. Pull the path fibration back to the closed word cell. A contraction of its disk gives a chosen path to every point, identifying this pullback up to left loop-equivariant homotopy with loops times the disk, by concatenating the chosen paths and reversing them. The homotopies preserve the base coordinate. Passing to the relative cell proves (D5).

For every $r$ there is a map of left modules
$$
       \theta:K_r/K_0\longrightarrow \Sigma^D K_{r-1}
 \tag{D6}
$$
preserving the filtration with the indicated shift. Present the letter sphere by a cube modulo its boundary. Pinch to two letter spheres on disjoint closed subcubes $U,V$ in the interior. Rescale each affinely with positive orientation and send the rest to the basepoint. On words this gives two words $u(w),v(w)$ of total length at most that of $w$. Each projection is based homotopic to the identity by expanding its subcube to the entire cube. To a path ending at $w$, associate $u(w)$ and the same path extended by the path from $w$ to $v(w)$ given by that homotopy. This is compatible with prepending loops. Reduce the first word factor by collapsing the empty word. For a nonempty first word the second path now ends at a word of length at most $r-1$. Finally project the first word stably to $S^D$ by the suspension evaluation of the James map.

For a literal simplicial map on relative quotients, let $n_U(w),n_V(w)$ count letters in the two closed supports. They are upper semicontinuous on each word stage since neither support contains the basepoint. Word length $\ell(w)$ is lower semicontinuous since the smaller stages are closed. Restrict to the subcomplex of path simplices whose endpoint families $w_t$ satisfy
$$
   \max_t n_U(w_t)+\max_t n_V(w_t)\le \min_t \ell(w_t).
$$
The condition is hereditary under precomposition and preserved by the left loop action. It holds locally in the parameter by the two semicontinuity assertions and disjointness. Subdivision of each finite chain and the subdivision prism therefore show that inclusion is a homology equivalence in every stage, hence a stable equivalence. On this subcomplex either $u(w_t)$ is identically empty or the path on the right has endpoint of length at most $r-1$ over the entire simplex. Thus the map to the smash quotient used in (D6) is defined on these models, compatibly for all stages and by finite support at the infinite stage.

On the cell of length $i$, the resulting map on (D5) is multiplication by $i$. It suffices to take the degree on the bottom homology of a shifted free $A$-module, since $\pi_0 A=\mathbb Z_{(p)}$. The part where exactly one letter goes to the first word and all other letters to the second gives one degree-one term for each choice. Reordering the even-dimensional letter disks has positive sign. Other distributions land in the lower stage or at the basepoint. The path factor changes by transport, the identity on its degree-zero homology since $\Omega B$ is connected. Thus for $r=p-1$, (D6) is an equivalence, by the finite filtration.

Write $r=p-1$ and use the top and bottom boundaries
$$
 \partial_t:K_r/K_{r-1}\to\Sigma K_{r-1},\qquad
 \partial_b:K_r/K_0\to \Sigma A .
$$
Define the left-module map
$$
 \Sigma^{Dp-2} A
  \simeq \Sigma^{D-2}(K_r/K_{r-1})
  \xrightarrow{\ \Sigma^{D-2}\partial_t\ }
       \Sigma^{D-1}K_{r-1}
  \xrightarrow{\ \Sigma^{-1}\theta^{-1}\ }
       \Sigma^{-1}(K_r/K_0)
  \xrightarrow{\ \Sigma^{-1}\partial_b\ } A .
 \tag{D7}
$$
Let $\alpha:S^{Dp-2}\to A$ be its value on the unit. The module map is right multiplication by $\alpha$, with the evident suspension convention. Thus on tensoring with any right module it gives the corresponding action of $\alpha$. If $G_{j+1}\wedge T=0$, then (D3) gives
$$
    \alpha:\Sigma^{Dp-2}(G_j\wedge T)\xrightarrow{\ \simeq\ }G_j\wedge T .
 \tag{D8}
$$
Indeed after applying $(G_j\otimes_A -)\wedge T$, the two boundary maps are equivalences because the third term of each triangle is a shift of $K_r$ before applying the functor.

Only one lift on a sphere is needed to realize the inverse used in (D7). Let $a:S^{Dr}\to K_r/K_{r-1}$ name the free generator in (D5). Choose
$$
 b'\in\pi_{Dp-1}(K_r/K_0),\qquad
 \theta b'=\Sigma^{D-1}\partial_t a
      \quad\text{in }\pi_{Dp-1}(\Sigma^D K_{r-1}).
$$
This requires one sphere representative and one equality witness. Set $\alpha=\Sigma^{-1}\partial_b b'$, where $\partial_b$ denotes the bottom boundary. Extend the displayed equality by free left-module adjunction. Since $\theta$ is an underlying equivalence, the extension of $b'$ realizes the lifted part of (D7), so its composite with the desuspended bottom boundary is precisely right multiplication by $\alpha$. On a right module the resulting map is the action by the bar comparison with a free last factor. For (D8) one uses this with the stated vanishing of the bar with $K_r$.

Two components of $\alpha$ vanish. The augmentation component vanishes since the bottom boundary followed by $K_0\to K_r$ vanishes. The other map out of $A$ that we need is stable double evaluation
$$
     e:A\longrightarrow \Sigma^\infty_+\Omega^2 S^{D+1}
        \longrightarrow S^{D-1},
$$
where the first map loops the James comparison, and evaluation is zero on the unit. To check $e\alpha=0$, use the infinite version of (D6). The equivalence $K_\infty\simeq S$ identifies $K_\infty/K_0$ with $\Sigma\widetilde A$, where $\widetilde A$ is the reduced loop summand. With the boundary into $\Sigma A$ this is the inclusion of that summand up to sign. Under this identification
$$
 K_\infty/K_0\xrightarrow{\ \theta\ }\Sigma^D K_\infty
                 \longrightarrow S^D
$$
is the suspension of $e$ on the reduced summand. Indeed, write $P$ for the paths in $B$ starting at the empty word and base both $P$ and $\Omega B$ at the path of length zero. The map from the reduced cone
$$
        C(\Omega B)\longrightarrow P,\qquad
       (\lambda,t)\longmapsto\lambda|_{[0,t\,\mathrm{length}(\lambda)]}
$$
restricts at $t=1$ to the inclusion of loops. The middle objects of the resulting comparison of cofibration sequences with first term $\Omega B$ both contract. Thus the induced equivalence $\Sigma\Omega B\to P/\Omega B$ identifies the reduced boundary with the identity up to the cone sign. Passing from disjoint basepoints to these chosen basepoints projects the original boundary to precisely this reduced component.

After forgetting the second path, the formula for $\theta$ on the small subcomplex uses only the first word and extends to the whole quotient. Its composite with the cone formula evaluates the loop at the suspension parameter, applies the first pinch projection, homotopic to the identity, then the stable James evaluation. Now apply naturality of $\theta$ for the inclusion into the infinite stage. The composite of (D7) with $e$ factors, up to the shifts and sign, through
$$
       K_r/K_{r-1}\xrightarrow{\partial_t}\Sigma K_{r-1}
                          \longrightarrow \Sigma K_\infty ,
$$
which is zero since the second arrow factors through $\Sigma K_r$.

### D.5. The weight calculation

Here and below put $q=D-1$ and write $D_k$ for the weight-$k$ spectrum
$$
   D_k=\Sigma^\infty
       \big(\mathcal C(k)_+\wedge_{\Sigma_k}(S^q)^{\wedge k}\big),
       \qquad D_0=S ,
$$
where $\mathcal C(k)$ is the ordered planar little-rectangle space $\mathcal R_k$ of B. Use the equivalence $\bigvee_{k\ge0}D_k\simeq A$ from B. It identifies multiplication with juxtaposition, and the projections to $D_0,D_1$ with augmentation and $e$. We record exactly the homological consequences of the column calculation of B.

Let $\mathbb F=\mathbb F_p$ and let $H_*(-)$ in this part denote ordinary mod-$p$ homology, reduced on based spaces. Before reduction the column complex has words $[i_1|\cdots|i_a]$ with positive entries, weight $k=\sum i_b$, degree $Dk-a$. Its differential splits a letter $i$ as $u+v$ with coefficient $\binom{i}{u}$ and the alternating boundary signs. Its product is concatenation. The mod-$p$ algebra of the sum of the weights is
$$
 \begin{cases}
   \Lambda(x_0,x_1,\ldots)\otimes\mathbb F[y_1,y_2,\ldots],
                &p\text{ odd},\\[2pt]
   \mathbb F[x_0,x_1,\ldots],\qquad y_i=x_{i-1}^2\ (i\ge1),
                &p=2,
 \end{cases}
 \tag{D9}
$$
where $x_i$ is $[p^i]$ in weight $p^i$ and degree $Dp^i-1$, and $y_i=\beta_*x_i$ has weight $p^i$ and degree $Dp^i-2$. Here $\beta_*$ is the homology Bockstein. At $p=2$ the formulas for $y_i$ describe the squares, without extra generators.

Here is the algebra calculation. The word complex is the cobar complex on a polynomial coalgebra with primitive generator of internal degree $D$. In each bounded weight dualize the coalgebra to its divided power algebra. Modulo $p$ this is a tensor product of truncated polynomial algebras $\mathbb F[t_i]/(t_i^p)$ for the divided powers indexed by $p^i$. Indeed the multiplication constants count shuffles, and by expanding $(1+z)^a$ according to the digits of $a$ in base $p$ all products without carries have unit constants. The word complex computes the cohomology of the bar resolution of the trivial module, with concatenation coming from cutting a bar into two parts. For one truncated polynomial factor the free resolution alternates multiplication by $t_i$ and $t_i^{p-1}$, starting with $t_i$. Exactness is immediate from the monomial basis. Its dual with trivial coefficients has zero differential. The two-step shift of the resolution represents the polynomial generator of length two. The length-one class lifts by alternating multipliers $1$ and $t_i^{p-2}$ up to signs, so its square is zero on trivial coefficients for $p>2$ and the two-step shift for $p=2$. These calculations give the products in the bar complex as well. A comparison of free resolutions is built by lifting each basis boundary, and two such lifts are homotopic by lifting their difference one degree further. On a free bar resolution the lift of a cocycle is evaluation on the terminal part of a word, leaving the initial part, so composition gives the asserted product. Tensor the individual resolutions with the usual signs, using only the finitely many indices up to the weight bound. This proves the algebra formula. The Bockstein of $[p^i]$ for $i\ge1$ is represented by dividing its integral boundary by $p$ before reduction, by the two-layer comparison of B.3. The split with $u=p^{i-1}$ has unit coefficient after division, by the factorial valuation. No nonzero mod-$p$ boundary comes from length one in this weight. The length-two group in this weight is one-dimensional by the calculation, proving (D9) with the stated choices.

For use with operations there is a weight-preserving coproduct on (D9). On weight $k$ sum over the finite coverings choosing a subset of $a$ particles, $0\le a\le k$, followed by sending the chosen and complementary subconfigurations to the two factors. Use the transfer and carry along their sphere labels. This extends over the Thom basepoint, since the label sphere in the pulled-back bundle splits as the smash of the two label spheres. Here is a stable construction. With $G=\Sigma_k$ and $H=\Sigma_a\times\Sigma_{k-a}$, take the diagonal from the label spectrum to the product of copies indexed by $G/H$, with the diagonal $G$-action. Invert the equivariant map from the corresponding finite wedge to the product, an underlying stable equivalence. Smashing this diagram with the free parameter $\mathcal C(k)_+$ and taking orbits preserves that equivalence, by the free simplex filtration as in B.4. On the wedge it gives the space with an $a$-subset distinguished. Restriction of the coset set to a block decomposition is the disjoint union, over blockwise sizes, of products of blockwise subset sets. Subsets of a disjoint union are chosen independently in each part, so the coproduct is multiplicative. More generally for any ordered rectangle operation the coproduct of the output is given by the ordinary diagonal on the parameter and by these coproducts on the inputs, followed by performing the same operation in each output. This follows by pulling the subset covering back along insertion of the smaller configurations into the ordered rectangles. In particular the stable homology operations below preserve primitive classes by the external Cartan formula.

Each $x_i$ is primitive. In two positive weights of total $k=p^i$ the largest possible total degree is $Dk-2$. Thus each $y_i$ is primitive as well. The primitives in (D9) at odd $p$ are spanned by the $x_i$ and $y_i^{p^b}$, and at $2$ by $x_i^{2^b}$. In fact a monomial involving two distinct generators admits a nonzero split along generators, and a power other than a prime power has a nonzero proper split by the digit calculation. Different monomials cannot cancel at that pair of tensor monomials.

The only nonzero weights mod $p$ are $k=ap+\epsilon$ with $\epsilon=0,1$, and the least possible degree there is
$$
                   Dk-2a-\epsilon .
 \tag{D10}
$$
Indeed one can use $y_1^a x_0^\epsilon$, and all other generators use at least the same weight per unit of word length. At $2$ the same bound is $Dk-k$. The integral column calculation in any one weight has finite free chain groups, so vanishing below this bound implies the corresponding $p$-local connective bound by ordinary coefficient change, finite generation and the connective Hurewicz argument. The same argument kills a whole positive weight if its mod-$p$ homology is zero. Over $\mathbb Q$ the divided power algebra is just a polynomial algebra, with a length-one resolution. Thus weights $k>1$ have zero rational homology.

Put $d_0=Dp-2$. Every weight $k>p$ has lower bound strictly larger than $d_0$, and weights $1<k<p$ vanish. The element $\alpha$ of (D7), having zero components in weights zero and one, consequently comes from $\pi_{d_0}D_p$. That group is cyclic of order $p$. Indeed the bottom homology modulo $p$ is one-dimensional on $y_1$ with $\beta_*x_1=y_1\ne0$. The bottom integral group localized at $p$ is finite torsion by the rational calculation, hence cyclic by reduction. Its element of order $p$ coming from the integral connecting map has nonzero reduction, forcing exponent $p$. Apply bottom Hurewicz. Fix a class
$$
              \gamma:S^{d_0}\longrightarrow D_p
$$
mapping to $y_1$. In particular $\alpha$ is a scalar multiple of its image in $A$. We will need no normalization calculation for that scalar.

### D.6. The telescope to be identified and a dimension bound

Consider the connective telescope
$$
       J_\gamma=\operatorname*{hocolim}_{a\ge0}
          \Sigma^{-a d_0}D_{ap},
 \tag{D11}
$$
whose maps append $\gamma$ by configuration multiplication. The connectivity is (D10). Its homology is the part of weight zero in (D9) with $y_1$ inverted. Multiplication here and below means the product on the homology groups from juxtaposing representatives at stages $a,b$ into stage $a+b$. The inverted class is even, and the product is well-defined by associativity and graded commutativity of the homology calculation. We will prove
$$
                           J_\gamma\simeq H\mathbb F .
 \tag{D12}
$$
This is the telescope detection used in [DHS, Proposition 3.27](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/dhs.PDF). The proof here needs only an upper bound on the dimension of ordinary operations and the first positive operation on a particular family of classes. We supply both calculations.

For odd $p$ put
$$
 X_i=x_{i+1}y_1^{-p^i},\qquad Y_i=y_{i+1}y_1^{-p^i}\quad(i\ge0).
$$
Then $Y_0=1$ and
$$
 H_* J_\gamma=\Lambda(X_i:i\ge0)\otimes\mathbb F[Y_i:i\ge1],
 \qquad |X_i|=2p^i-1,\quad |Y_i|=2p^i-2 .
 \tag{D13}
$$
Indeed the $x_0$ factor cannot occur in weight zero. At $p=2$ the answer is
$$
 H_* J_\gamma=\mathbb F[X_i:i\ge1],
 \qquad X_i=x_i y_1^{-2^{i-1}},\qquad |X_i|=2^i-1 .
 \tag{D14}
$$
Here $x_0$ can occur only to an even power and $x_0^2=y_1$.

We verify that $\dim_{\mathbb F}H_s(H\mathbb F)$ is at most the dimension in degree $s$ of (D13) or (D14), as appropriate. Use iterated simplicial bars of the abelian group $C_p$, in the spirit of [Cartan's calculation as described by J. C. Moore](https://www.numdam.org/article/AST_1976__32-33__173_0.pdf). Write $U_0=C_p$ and $U_{a+1}=B U_a$ with the diagonal simplicial model and coordinatewise addition. These are simplicial abelian groups. The bar with a final group factor contracts by the extra degeneracy and is a principal bundle over the reduced bar. In each simplex one chooses the last factor, and the face rules transport it by the group action. This gives the usual one-step shift of the homotopy groups. Equivalently, in simplicial vector spaces normalization for **addition** gives one extra suspension at each step. In the bar direction the normalized complex is concentrated in degree one, and taking total chains gives the claim. A simplicial abelian group's homotopy groups are homology of its additive normalization, by filling all faces but the last to write sphere and disk representatives. Thus $U_a$ models $K(\mathbb F,a)$. The inclusion of the one-bar term gives the suspension maps for the corresponding ordinary Eilenberg–Mac Lane spectrum.

Some further details fix the cohomology interpretation of this model. The simplicial vector space of degree-$a$ cocycles on simplices has additive normalization with homology $\mathbb F$ in degree $a$ alone. A simplex with all faces zero is a relative cocycle of the simplex and its boundary, and a boundary in normalization is a relative coboundary by the cone formula. Its maps from a simplicial set are exactly ordinary cocycles, with cohomologous ones homotopic by the cylinder formula. Comparison with $U_a$ can be made by splitting the additive normalized chain complexes over the field. A chain map on normalization extends to a simplicial linear map by applying it before the degeneracies in the normalized decomposition. To check that decomposition, successively subtract degeneracies of the faces from a simplex until only the last face can be nonzero. The simplicial identities recover a unique sum of degeneracies of normalized terms, indexed by order-preserving surjections. Those same identities check the extension on faces. This gives comparison weak equivalences and hence the ordinary cohomology description. Here weak equivalences of Kan models induce homology isomorphisms by the relative lifting construction of §2, or by first using the mapping-path fibration and extending over simplices against a trivial fibration.

We now take ordinary mod-$p$ chains, using the **free** vector space on simplices. These chains have the graded-commutative shuffle product induced by addition on $U_a$. At the next stage they are computed by the reduced algebraic bar of the preceding chains, with shuffle multiplication. Indeed in bar degree $r$ take the shuffle map from the $r$-fold tensor chains to the chains of the $r$-fold product. It respects the adjacent multiplication and unit faces by associativity of the shuffle, and the comparison to diagonal chains respects the product by the multiple shuffle identity of D.1. It is an isomorphism on homology by filtration in bar degree. The bar also takes augmented quasi-isomorphisms here to quasi-isomorphisms by the same filtration. Only lengths through $s+1$ enter a calculation in total degree $s$.

Every positive-degree chain has zero $p$th power in the shuffle algebra. For a homogeneous chain the cyclic permutation of the $p$ nonempty blocks acts freely on shuffles, with equal contributions modulo $p$. Odd squares at odd primes vanish by skew symmetry. Consequently whenever the homology is a tensor of exterior algebras on odd classes and truncated algebras of exponent $p$ on even classes, choosing cycles for the generators gives a multiplicative quasi-isomorphism from that homology with zero differential. At $2$ use square-zero factors in all degrees. To make the choices degree by degree, take the first cycles giving a basis modulo products of lower positive degrees. Any such lifts generate by induction on degree. The source and target have equal finite dimensions in each degree, so no additional relations arise. For the initial algebra use $\mathbb F[C_p]=\mathbb F[t]/t^p$, $t=g-1$ of degree zero.

The following rules now compute the generators at the next step.

* A square-zero factor on a generator of degree $d$, odd if $p$ is odd, gives divided powers in degree $d+1$. The bar words of repetitions have zero differential and their shuffle multiplication counts shuffles. Thus there are truncated generators in degrees $p^b(d+1)$, $b\ge0$.
* For $p$ odd a truncated factor on $t$ of even degree $d$ gives an exterior generator of degree $d+1$ and divided powers of degree $pd+2$. The alternating resolution used in D.5 computes one class at each length. Representatives at length $2a$ are repeated pairs $[t^{p-1}|t]$, and at length $2a+1$ one prepends $[t]$. They pair with the word functionals testing that each pair of exponents sums to $p$, and that the first exponent in odd length is one. These are cocycles by cancellation of the two ways of merging a triple with total exponent $p$. In a shuffle detected by the even functional each pair must stay together. Taking both initial entries $t^{p-1}$ from different words would give a sum greater than $p$. Removing the first pair proves the assertion successively. Similarly the prepended $t$ must be first in the odd test. Thus the multiplication constants on the pairs are the divided power binomials. This gives truncated generators in degrees $p^b(pd+2)$, $b\ge0$, in addition to the exterior generator.

The bar of a tensor of factors has the tensor answer. The exterior product is given by shuffling the words of the different factors. It is a comparison of resolutions on adjoining the leading free algebra factor, since the two-sided unit contraction proves exactness of the free bar resolution and the tensor resolution is exact over a field. The comparison is therefore a homology isomorphism after passage to the trivial module by the lifting argument of D.5. It preserves shuffle multiplication. In a given degree only finitely many factors are needed, since after the first bar the least positive degree increases by one at each step.

For $n>s$ the degree $n+s$ of the reduced homology of $U_n$ has no decomposables. At $2$ each generator there has a history starting in degree zero, with steps $d\mapsto 2^b(d+1)$. Read the steps backwards, with $j$ the sum of the later exponents. The step contributes $2^{j+b}-1$ to the final degree minus $n$, and changes $j$ to $j+b$. This encodes a monomial of degree $s$ in (D14), in nondecreasing order of indices. Zero contributions occur only at the start of the reverse reading and their number is specified by $n$. Hence the encoding is injective.

At odd primes start at the initial truncated generator. Group steps between consecutive truncated generators. They have the two forms
$$
  d\longmapsto p^b(d+2)\quad\text{in two steps via an exterior generator},
 \qquad
  d\longmapsto p^b(pd+2)\quad\text{in one step}.
$$
If the final generator is exterior, append the exterior-to-truncated step with $b=0$ for the calculation. This preserves the degree minus the number of steps, and whether it is needed is fixed by the parity of $n+s$. In reverse reading let $p^j$ be the product of the later linear coefficients. The first kind contributes $2p^{j+b}-2$ and changes $j$ to $j+b$. The second contributes $2p^{j+b}-1$ and changes $j$ to $j+b+1$. Thus at each index there can be any number of even generators followed by at most one odd generator. The resulting ordered monomial in (D13) recovers all the steps, with initial zero contributions again determined by the length. This proves the desired upper bound. Passing to the stable group uses only that a finite independent list in a direct limit remains independent when represented at a common sufficiently large stage.

These bar arguments are uniform at a variable number of iterations. In particular the induction may assert that through any specified total degree there exist finite lists of cycles of the indicated monomial types, with all products and basis assertions there. Bar comparison in any chosen range needs such lists only through a finite enlarged range in the preceding algebra. Equivalently choose representatives of all the generator types for a single comparison by the arithmetic first-cycle rule using the preceding basis conditions in each degree. No sequence of independent choices of chain models at variable depths is required.

For a finite spectrum $C$ we obtain a natural identification
$$
                   [C,H\mathbb F]\cong H^0(C;\mathbb F).
$$
In simplicial degree $m$ the $m$ slots of the reduced bar correspond to the $m$ nonbasepoint simplices of $L=\Delta[1]/\partial\Delta[1]$ in that degree. When two slots coalesce their entries add. Thus $U_a$ is the reduced free simplicial vector space on $L^{\wedge a}$. The even-indexed spaces $U_{2r}$ give the model of $H\mathbb F$ in §3 of the Smith–Toda argument. For $a>0$ the basis map $L^{\wedge a}\to U_a$ represents a generator of $\pi_a$ by additive normalization. Normalize the class in $H^a(U_a)$ from the cocycle comparison by requiring its restriction to be the sphere generator. This group is one-dimensional by the calculation with $s=0$. The bar suspension sends a suspended basis letter to the next basis letter, so it pulls the normalized class back to the suspension of the preceding class.

Represent $C$ by a finite based $Z$ desuspended by $2r>0$. Free spectrum adjunction into the local Eilenberg–Mac Lane model identifies $[C,H\mathbb F]$ with $[Z,U_{2r}]_*=\widetilde H^{2r}(Z;\mathbb F)$. Taking a common suspension and using the preceding normalization proves naturality under stable maps. Prime-to-$p$ denominators act invertibly on both sides and the comparison restricts to finite retracts.

### D.7. The primary operations used for detection

We specify the portion of the reduced power construction needed here. This uses the cyclic definition of Steenrod operations, for which see [May, *A general algebraic approach to Steenrod operations*](https://www.math.uchicago.edu/~may/BOOKS/Algebraic.pdf). We give the chain details and the normalization since only a special low operation will be computed.

For a based simplicial space $Z$ write
$$
      \mathcal D Z=(EC_p)_+\wedge_{C_p} Z^{\wedge p}.
$$
A reduced mod-$p$ cohomology class $u$ of degree $a$ gives the external power $\mathcal P(u)\in H^{pa}(\mathcal D Z)$. On the chains
$$
  C_*(EC_p)\otimes_{\mathbb F[C_p]} \widetilde C_*(Z)^{\otimes p}
 \tag{D15}
$$
use the tensor of $p$ copies of a representing cocycle on the second factor and augmentation on the first. The permutation has its Koszul sign. This is a chain model by the equivariant shuffle comparison before taking orbits. For clarity one may first replace the chains of the smash by the tensor complex using free $EC_p$-chains and filtering by their degree. The total product comparison descends as well, since its cone before coinvariants is a bounded-below acyclic complex of free group modules and hence split contractible by successive lifting. The same formulas apply with a free configuration space in place of $EC_p$. Cocycles representing the same class extend over a common cylinder by the relative cochain sequence, so the operation is well-defined. It is natural, and takes cross products to the corresponding products pulled back using the common group coordinate, with reordering sign $(-1)^{\binom p2 a b}$ for degrees $a,b$.

To check the product formula start with
$$
 C_*(EC_p)\otimes_{\mathbb F[C_p]}
 \big(\widetilde C_*(Z)\otimes\widetilde C_*(Z')\big)^{\otimes p}.
$$
The pairwise shuffles give the comparison to (D15) for the smash by filtration in group degree. Their composites with the front-face and back-face maps on the pairs are the identity on normalized tensor chains. For the pullback of the two external powers, shuffle the group and all label entries, apply the common-coordinate diagonal, then cut into the front and back faces for the two outputs. A surviving cut has all steps of the $Z$ labels before it and all steps of the $Z'$ labels after it. A violation gives a common degeneracy in all coordinates of an output simplex. The group steps may split at the cut. These are exactly the two shuffles obtained after cutting the group entry. The two group augmentations retain just group degree zero, and interleaving the two sets of labels gives the displayed reordering sign. This calculation descends to coinvariants. With only a group class in the first output it also gives the multiplication rule used in D.8.

Take the diagonal restriction to $(BC_p)_+\wedge Z$ and denote it by $P(u)$. The cross terms in a sum of two cocycles are transfers of nonconstant strings, since each such string has an orbit of length $p$. These transfers restrict to zero. Over the diagonal the covering is $EC_p\times Z\to BC_p\times Z$, and every class on its source is a pullback, so transfer is multiplication by $p$. In particular $P$ is additive. For odd $p$ we also have
$$
                          \beta P(u)=0 .
 \tag{D16}
$$
Indeed lift the representing cocycle to integral cochains. Its cyclic tensor is invariant with the indicated signs. Dividing its differential by $p$ and reducing gives the transfer of the tensor with the Bockstein in one place and the original cocycle in all the others. This proves (D16) by the same diagonal argument.

Use $H^*(BC_p)=\Lambda(e)\otimes\mathbb F[z]$ with $|e|=1$, $z=\beta e$ of degree two at odd primes, and $\mathbb F[e]$, $|e|=1$ at $2$. One computation is the free periodic resolution alternating $g-1$ and $1+g+\cdots+g^{p-1}$. Exactness follows by comparing the coefficients of the powers of $g$. Its Bockstein on the degree-one dual generator is the degree-two generator by the norm acting as $p$ on the integral trivial module. The two-step shift gives multiplication by that class. At $2$ the reduced resolution repeats after one step, so $e^2$ is the degree-two generator.

At odd $p$ put $L=a(p-1)/2$. The part of $P(u)$ without $e$ has the form
$$
        A_a\sum_{s\ge0} z^{L-s(p-1)}P^s u ,
 \tag{D17}
$$
where negative powers are omitted and $P^0u=u$. Here is a verification of the shape and the nonzero normalization $A_a$. The automorphism of the cyclic group given by $g\mapsto g^c$ permutes the coordinates by a permutation of sign $c^{(p-1)/2}$ in the field. Compare the Vandermonde product of the ordered residues before and after scaling. This action carries $e,z$ to $ce,cz$ and carries the tensor cochain to the sign raised to $a$. Thus the exponents in the part without $e$ are congruent to $L$ modulo $p-1$. A term in $Z$-degree below $a$ is impossible by applying the construction to the universal class of $K(\mathbb F,a)$, which has no such reduced cohomology. The term in $Z$-degree $a>0$ is a multiple of the universal class. These facts also follow from the bar calculation in D.6. Evaluate that multiple on $S^a$. The external power of the sphere generator is the Thom class of the $a$-fold real regular bundle, since it is the generator on a fiber. Its restriction along the diagonal is the Euler class of the $a$ copies of the reduced regular bundle times the generator. The reduced bundle is the sum of complex characters of weights $1,\ldots,(p-1)/2$. Their Euler classes are the corresponding multiples of $z$ up to the choice of generator. For instance lift the transition angles $j/p$ of the weight-one character to rational numbers. The obstruction on a triangle is the carry in adding these fractions, the integral Bockstein of the residue cocycle. This computes the first Chern class by the winding of a lifted boundary. Consequently $A_a\ne0$. Degree zero uses $A_0=1$.

Division by $A_a$ defines the operations $P^s$ of (D17) with degree $2s(p-1)$. The external Cartan formula holds. Indeed the two even group-degree parts multiply without a contribution from the two $e$-parts since $e^2=0$, and the reordering sign in the cross product is exactly the one relating $A_{a+b}$ to $A_a A_b$ by the sphere test. This proves the formula for external products and then for cup products by the diagonal. It proves suspension compatibility by crossing with a sphere. In particular, writing $P^1 z=c z^p$, one has $c\ne0$ from the term of group degree zero in $P(z)$, the ordinary $p$th cup power. Also $P^1 e=0$ and $P^1(z^j)=c j z^{j+p-1}$.

At $2$ the corresponding formula is $\sum_{s\ge0} e^{a-s}\mathrm{Sq}^s u$, omitting negative exponents. The leading coefficient is one since the reduced real regular representation is the sign line with Euler class $e$. The same arguments give additivity, Cartan and stability. We have $\mathrm{Sq}^1=\beta$. Indeed in degree one both operations give $e^2$ on the generator of $BC_2$. In positive degree $a$ the reduced cohomology of $K(\mathbb F_2,a)$ in degree $a+1$ is one-dimensional by D.6. For $a>1$ only a single generator contributes, and its history has shifted degree one. Suspension of the degree-one example distinguishes the nonzero operation in every degree.

These definitions on spaces give the dual homology operations $P_*^s,\mathrm{Sq}_*^s,\beta_*$ on the spectra here. For a finite spectrum suspend a finite model far enough and dualize the cohomology operations, using the suspension identity. One can do this also on a finite retract by naturality. Extend in homology by finite support to every coded cellular spectrum. This yields natural operations on maps, including the finite transfers in D.5. The Cartan formula follows by testing on external products of classes of finite pieces. The Bockstein has its degree-one derivation sign. Choices of duality signs for Bocksteins affect only nonzero scalar factors below.

### D.8. The odd-prime coefficient

For an odd prime we claim
$$
             P_*^1 y_{i+1}=\lambda_i y_i^p,\qquad
             \lambda_i\in\mathbb F^\times,\qquad i\ge1 .
 \tag{D18}
$$
This is the low reduced-power calculation underlying the use of Nishida relations in this argument. For background on those relations see [Baker, §6](https://arxiv.org/pdf/1309.2323). We prove (D18) on planar configurations directly. In particular we do not assume a comparison from all planar operations to those of an infinite loop space.

First work with the universal class $u$ of even degree $a\ge2$ on $U=K(\mathbb F,a)$. We have $H^a(U)=\mathbb F u$, $H^{a+1}(U)=\mathbb F\beta u$. For the latter assertion use the history calculation in D.6 with shifted degree one. The $a+1$ group has dimension at most one, and the Bockstein is nonzero on pulling $u$ back to the bottom class of $S^a\cup_p e^{a+1}$. Put $L=a(p-1)/2$. Through $U$-degree $a+1$, (D16) gives
$$
         P(u)=A_a\big(z^L u-e z^{L-1}\beta u\big).
$$
Apply $P^1$ and then $\beta$, retaining those same degrees. The term from differentiating the first power of $z$ in the displayed pair has coefficient $c L$ after factoring out $A_a$, and from the second power the coefficient is $-c(L-1)$, by D.7. More explicitly,
$$
       \beta P^1 P(u)=c A_a z^{L+p-1}\beta u
            \quad\text{through }U\text{-degree }a+1 .
 \tag{D19}
$$
Here and below the powers on $z$ denote ordinary cup powers.

To read (D19) before diagonal restriction, choose homogeneous homology bases with cycle representatives and dual cocycles. In (D15) replace the chains of $U$ by this graded homology via the cycle representatives, with zero differential. This is a quasi-isomorphism after taking the tensor and the free group resolution by filtration in group degree. The resulting basis strings either have free cyclic orbit or are constant. Free orbits give only the coinvariants in group degree zero, dually represented by transfers. Constant strings give the cohomology of $BC_p$ times $\mathcal P(v)$ for each dual basis class $v$. Indeed the tensor cocycle pairs with exactly its constant string. Multiplying by a group class simply evaluates that class on the group chain of the string, by the front-face formula in the group coordinate. These assertions can be checked on finite degree ranges. All homologies of $U$ here are finite-dimensional in each degree by D.6.

Expand $\beta P^1\mathcal P(u)$ in this basis. The transfers restrict to zero on the diagonal, and classes $v$ of higher degree cannot contribute in (D19). The coefficient on $\mathcal P(u)$ is zero because the $U$-degree $a$ part is zero, and its leading diagonal coefficient is a nonzero multiple of $z^L$. The coefficient on $\mathcal P(\beta u)$ is consequently
$$
                    c\,A_a A_{a+1}^{-1} z^{(p-1)/2},
 \tag{D20}
$$
a nonzero class of group degree $p-1$. Indeed $P(\beta u)$ starts with $A_{a+1}z^{L+(p-1)/2}\beta u$. This argument determines the needed coefficient without any sign convention for naming the top homology power.

Now take $k=p^i$, $a=Dk-2$ and let $Z$ be the based space defining $D_k$. Again write $u$ for the degree-$a$ class dual to $y_i$, pulled back from the preceding universal example. Its Bockstein pairs nontrivially with $x_i$. Put
$$
      W=\mathcal C(p)_+\wedge_{C_p} Z^{\wedge p}.
$$
Use the cyclic subgroup permuting the $p$ rectangles transitively. In the chain model for $W$ take the constant string of $p$ copies of a cycle for $x_i$, with group coordinate a cycle of degree $p-1$ on $\mathcal C(p)/C_p$ pairing nontrivially with $z^{(p-1)/2}$ pulled back from $BC_p$. Such a cycle exists by B.5. This defines a class $w$ of degree $p(a+1)+p-1= Dpk-1$, since the cyclic permutation of the odd cycle string has positive sign. Write $h:W\to\mathcal D Z$ for the comparison given by any equivariant classifying map $\mathcal C(p)\to EC_p$. Such a map is obtained on free simplices by successively filling boundaries in the contractible target. From (D20) and naturality,
$$
 \left\langle h^*\mathcal P(u),P_*^1\beta_*w\right\rangle
      =\pm\left\langle h^*\beta P^1\mathcal P(u),w\right\rangle\ne0 .
 \tag{D21}
$$
Indeed the tensor cocycle of $\beta u$ pairs with the constant string by the $p$th power of its pairing with $x_i$. For a transfer term, pairing upstairs uses the sum of the translates of a lift of the group chain, since the constant tensor is cyclically invariant. That sum is a cycle. Its image in $EC_p$ bounds because the group degree is positive. Thus all transfer terms pair to zero.

We check that (D21) survives insertion of the $p$ configurations into the rectangles, giving $\mu:W\to D_{pk}$ with the suspension spectrum notation understood. For this purpose all operations from positive-dimensional homology of **ordered** rectangle spaces vanish on (D9) at an odd prime. By B.5 they are generated under composition and permutation by products and the degree-one two-input bracket, using at least one bracket. The bracket is the circle moving one small rectangle around another. It vanishes on a unit input since the space of a single rectangle contracts. It is a derivation in each variable, with the ordinary graded signs. For example moving a rectangle around a pair is homologous to the sum of the two small single circuits, by the two meridians in the twice punctured plane. Substitution and the cross product give the derivation formula and the Koszul signs. The bracket of primitives is primitive by the subset calculation in D.5 and the primitive diagonal of the circle. A pair of primitive generators has weights $p^b,p^{b'}$ with sum not a power of an odd $p$. No primitive of that weight exists by D.5. Hence the bracket is zero on generators and therefore on their products.

Use (D15) with $\mathcal C(p)$ and a monomial homology basis of $Z$. In degree $pa$ a constant string with letters of degree $a'$ requires group degree $p(a-a')$. This is between $0$ and $p-1$, since the column filtration gives that upper bound on homology even on the cyclic cover of the unordered configuration space. Thus $a'=a$, and the only monomial of degree $a$ in weight $k=p^i$ is $y_i$, by the length-two calculation in D.5. In positive group degree nonconstant strings use free orbits, so their homology comes from the ordered space. They vanish under $\mu_*$ by the preceding paragraph. In group degree zero the nonconstant strings give ordinary products, none with a $y_i^p$ term, since in weight $k$ a factor of that monomial must be $y_i$. Consequently the left side of (D21) reads exactly the coefficient of $y_i^p$ in $\mu_*P_*^1\beta_*w$. It is nonzero. But $\mu_* w$ is a scalar multiple of $x_{i+1}$ by the length-one calculation. Finally $P_*^1 y_{i+1}$ is primitive of weight $p^{i+1}$ and degree $p(Dp^i-2)$, so the only available primitive in (D9) is a multiple of $y_i^p$. This proves (D18).

### D.9. Detection by the weight telescope

There is a map $J_\gamma\to H\mathbb F$ nonzero on degree-zero homology. At stage $a$ of (D11), $y_1^a$ spans $H_0$ after the indicated shift and maps to $y_1^{a+1}$. The functional taking it to $1$ gives an ordinary cohomology class, hence a map to $H\mathbb F$ by the finite models in B.3 and the comparison in D.6. At stage zero the map is the unit, and consecutive maps are compatible up to homotopy by naturality. Choose a homotopy for each consecutive pair and use it on the corresponding telescope cylinder. The representatives and paths can be chosen by uniform first-witness searches on finite sources.

We prove injectivity on mod-$p$ homology. If its kernel is nonzero, take a nonzero class of least degree in the kernel. It has positive degree and is annihilated by all positive operations of D.7 by naturality.

Here is a proof that no such class exists. The operations on (D13) and (D14) may be computed on their numerators in (D9). Indeed $\gamma$ represents $y_1$ on homology and all positive operations on it vanish by naturality from the sphere. The Cartan identities thus hold on the weight-zero algebra. Let
$$
 \mathcal S_t=\sum_{a\ge0} t^a R_a,\qquad
 R_a=\mathrm{Sq}_*^a\ \text{at }2,\quad R_a=P_*^a\ \text{at odd }p.
$$
By Cartan this is an algebra automorphism on adjoining formal series in $t$, with constant term the identity. Only finite coefficients of the inverse, found recursively, will be used. Conjugation by $\mathcal S_t$ carries a derivation to a series of derivations. If a class is killed by all positive operations and by a given derivation, then all coefficients of its conjugated derivation also kill that class. In all the applications below the conjugated values on generators are easy to read. If $\mathcal S_t$ changes every generator only by terms with coefficients that are $p$th powers of even classes, then its inverse does so too. Derivations kill such powers, so on each generator the conjugation just applies $\mathcal S_t$ to the value of the derivation. At $2$ no parity restriction is needed for squares.

At $2$ put $X_0=1$ for this paragraph. On (D14),
$$
         R_1 X_i=X_{i-1}^2\qquad (i\ge1).
$$
This is the Bockstein calculation of (D9). All $R_a X_i$ with $a>0$ are squares by weight and primitivity. In weight $2^i$ the only primitive of length one was the original $x_i$, and the others are proper powers of lower generators. The normalization by $y_1$ retains the square assertion, including the constant for weight two. Start with the derivation $L_1=R_1$. Recursively take $L_{b+1}$ to be the coefficient of $t^{2^b}$ in $\mathcal S_t L_b\mathcal S_t^{-1}$. Then
$$
     L_b X_i=0\quad(i<b),\qquad
     L_b X_i=X_{i-b}^{2^b}\quad(i\ge b).
$$
Indeed in the $2^b$th power the indicated coefficient is the $2^b$th power of the linear coefficient before taking powers. It follows that an element killed by the positive operations has all polynomial partial derivatives zero. Apply the derivations in descending order starting with the largest index present, since the value at the diagonal index is $1$. Thus this element is a square.

At odd primes the action on (D13) satisfies
$$
 \beta_* X_i=Y_i,\qquad \beta_*Y_i=0,\qquad
 R_a X_i=0\ (a>0),\qquad R_1Y_i=\lambda_i Y_{i-1}^p\ (i\ge1).
$$
The last formula is (D18). The positive powers on $X_i$ vanish since no smaller odd primitive of that weight exists. All $R_aY_i$, $a>0$, are $p$th powers by the same primitive list, now in even degree, since the original $y_{i+1}$ is excluded by degree. Normalization gives the indicated powers in the weight-zero algebra.

Start with $L_0=\beta_*$. Take $L_{b+1}$ as the coefficient of $t^{p^b}$ in $\mathcal S_t L_b\mathcal S_t^{-1}$. Then $L_b$ kills the $Y_i$ and the $X_i$ for $i<b$, and sends $X_i$ for $i\ge b$ to a nonzero scalar times $Y_{i-b}^{p^b}$. This follows by the same coefficient rule and the nonzero constants of (D18). An element killed by all these operations has zero exterior partial derivatives, working down from the largest $X$ index, and hence lies in the polynomial ring on the $Y_i$. On that subring start at $L_1'=R_1$ and use the same coefficient recursion for $b\ge1$. We get derivations zero on $Y_i$ for $i<b$ and sending $Y_b$ to a nonzero scalar. Indeed $L_b'Y_i$ for $i\ge b$ is a nonzero scalar times $Y_{i-b}^{p^b}$. Descending partial differentiation now shows the element is a $p$th power in this polynomial subring.

In either case a positive-degree class killed by all the operations would be the $p$th power of a positive class of smaller degree also killed by all the operations. For the powers this follows by Cartan and injectivity of Frobenius in the polynomial ring. For the odd-prime Bockstein it follows because that whole polynomial subring has zero Bockstein. Repeating contradicts descent of positive integers. This proves injectivity, and the upper bound of D.6 proves surjectivity degree by degree.

The map is an equivalence of spectra. The cone is connective and has zero mod-$p$ homology. Its localized integral homology is $p$-primary torsion since (D11) has zero rational homology by the weight calculation and $p$ kills $H\mathbb F$. The coefficient sequence shows multiplication by $p$ is injective there, so every group is zero. Apply the connective argument of D.1. This proves (D12). The calculations concerned a single degree, finite strings, and polynomials or series modulo any specified power. In particular the argument never infers that an unbounded spectrum with cofree mod-$p$ homology splits into Eilenberg–Mac Lane spectra.

### D.10. Descending to the sphere

Return to D.3 with $X(n+1)\wedge u=0$. For a cellular spectrum $Q$ write
$$
 L_s(Q)=\pi_s(Q\wedge T)=
      \operatorname*{colim}_{c\ge0}\pi_s(Q\wedge V^{\wedge c}).
$$
The equality is by finite support. We claim $L_s(H\mathbb F\wedge Q)=0$ for every $Q$ and $s$. Indeed $H_*(u)=0$ by the external field product, since the Thom unit gives a nonzero class in $H_0X(n+1)$. For a finite spectrum $C$ we have naturally
$$
 \pi_s(H\mathbb F\wedge C)\cong[\Sigma^s DC,H\mathbb F]
       \cong H^{-s}(DC;\mathbb F)\cong H_s(C;\mathbb F).
$$
The first comparison is finite duality and the second is D.6. For the last, the two duality identities and the external field product make the evaluation pairing on $H_*(DC)$ and $H_*(C)$ perfect in complementary degrees. A class at stage $c$ of $L_s(H\mathbb F\wedge Q)$ is supported on $H\mathbb F\wedge Q_0\wedge V^{\wedge c}$ for some finite part $Q_0$ of a projective cellular presentation of $Q$. The next transition kills it by this comparison with $C=Q_0\wedge V^{\wedge c}$ and the field product.

Suppose $G_{j+1}\wedge T=0$. By (D8) the action of $\alpha$ gives isomorphisms
$$
              L_s(G_j)\xrightarrow{\cdot\alpha}L_{s+d_0}(G_j),
                 \qquad d_0=Dp-2 .
$$
For $z\in L_s(G_j)$ represented at stage $c$, its image by the weight-zero inclusion in $L_s(J_\gamma\wedge G_j)$ is zero by (D12) and the preceding vanishing. Choose a stage $c'\ge c$ witnessing zero in this colimit, then a stage $a\ge0$ witnessing zero in (D11). Thus appending $c'-c$ copies of $u$ and multiplying by $a$ copies of $\gamma$ gives zero in
$$
       \pi_{s+a d_0}\big(G_j\wedge D_{ap}\wedge V^{\wedge c'}\big).
$$
Compose with the inclusion $D_{ap}\to A$ and the right action on $G_j$. By multiplicativity in B.4 and the scalar assertion of D.5 we obtain $z\cdot\alpha^a=0$ in $L_{s+a d_0}(G_j)$. This uses no division by the scalar. The isomorphisms force $z=0$, including when $a=0$. Hence $G_j\wedge T=0$.

For fixed $n,V,u$, the induction assertion at $j$ says that for every integer $s$, every $c\ge0$ and every sphere representative in $\pi_s(G_j\wedge V^{\wedge c})$, some finite number of further appends of $u$ gives a witnessed null. This is precisely the vanishing of all $L_s(G_j)$. Choose $J$ with $2np^J-1>d$. Starting with (D4) for $J$ and descending to $G_0\simeq X(n)$ gives
$$
                           X(n)\wedge T=0 .
 \tag{D22}
$$

To prove (D1) we first reduce to finite cell representatives. For a countable target first use an ordinary projective cellular approximation by the free spectrum cells of §2 of the Smith–Toda proof. A free cell on a finite label is stably finite. Each attaching label has a finite dependency tree, so finite closed sets of such cells exhaust this model. This detail matters if the original presentation uses symmetric-power orbit cells, which need not be stably finite. For a retract insert it into its ambient model and keep the projection for the end. Compactness gives a finite part supporting $f$. On smashing the exhaustion with a cellular $MU_{(p)}$, compactness again gives a larger finite part supporting the unit null, since that null is equality to zero in a filtered colimit of finite-source groups. Use this larger part for $Y$ in the dualization. If the source is a retract, precompose with its projection and restrict back by its inclusion at the end.

Now dualize the finite source. Put $V=DF\wedge Y$ and let $u:S\to V$ be the adjoint of $f$. Then $V$ is finite, with some lower cell bound $-d$, $d\ge0$. A vanishing smash power of the adjoint gives a vanishing smash power of $f$ by evaluation.

For the outer descent let $P(n)$ assert that for some $b\ge1$ there is a nullhomotopy of
$$
       S\xrightarrow{u^{\wedge b}}V^{\wedge b}
        \xrightarrow{\eta_n\wedge1} X(n)\wedge V^{\wedge b}.
$$
The hypothesis of (D1) gives the corresponding null after inserting the unit of $MU_{(p)}$, by duality. Thus (B5) and finite support give $P(N)$ for some $N$, with $b=1$.

Given a witness to $P(n+1)$, put $U=V^{\wedge b}$ and $v=u^{\wedge b}$. Smash the null composite with $X(n+1)$ and put the two $X(n+1)$ factors together. Postcomposing with their product gives $h\wedge v=0$ where $h=\mu_{n+1}(\eta_{n+1}\wedge1)$ is an equivalence by B.2. Consequently $X(n+1)\wedge v=0$. Apply D.3 through (D22) with $U,v$ and lower cell bound $-bd$. The unit of $X(n)$ entering at stage zero dies after some $c$ appends of $v$, with $c\ge1$ by taking an extra append if needed. This gives $P(n)$ with exponent $bc$. Descending to $P(1)$ proves (D1) since $\eta_1$ is an equivalence.

Both induction predicates use only number quantifiers on finite labels and computation histories. Sphere representatives and nulls can be taken in the local replacements of free cellular presentations. A prime-to-$p$ denominator for the original finite map may be cleared once, since all its powers remain units. In the inner predicate $G_j$ is given directly by the path model with $j$ successive subword operations, independently of the auxiliary equivalences proved for it. The auxiliary homology calculations, including the iterated bars in D.6, concern arbitrary numerical degree bounds. Thus the induction requires no sequence of choices of comparison maps as set parameters. The chain and filling tables for a comparison are available by arithmetic comprehension relative to the input diagrams. This gives the uniform informal $\mathsf{ACA}_0$ argument. For a finite input and target the assertion is arithmetical in their finite codes, so arithmetical conservativity gives its $\mathsf{PA}$ proof.

## H. Finite tensor ideals and maps between generators

The only nilpotence input here is the finite, $MU$-null case just proved. This section uses the duality argument of [Hopkins and Smith, *Nilpotence and stable homotopy theory II*, §2](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/HS.pdf). It is useful to keep track of **finite derivations**. We avoid quantifying over the subcategories of a category. We also give maps that have the required effects at all heights without needing the construction of periodic self-maps.

### H.1. From field tests to a finite vanishing power

Here is a reduction useful for specifying precisely the ordinary nilpotence input. It suffices to have smash nilpotence for a map of finite ordinary spectra which becomes null on smashing with $MU_{(p)}$. We give the short reduction to that case from the simultaneous field tests, so the role of all heights in [G.3](gluing.md) is explicit.

Write $M=MU_{(p)}$, with coefficients, regular elements $x_i$ and ideals $I_i$ as in [M.3](tests.md), in particular $x_0=p$. Put $U_i=M/I_i$, before homogeneous localization. For $f:X\to Y$ finite write $f_i$ for $X\to Y\to U_i\wedge Y$. Assume $K(i)_*f=0$ at every $i\ge0$ and $H_*(f;\mathbb F_p)=0$. Our intermediate claim is that for each $i$ some $x_i^{d_i}$ kills $f_i$. This means the shifted scalar multiplication, and $d_i=0$ is allowed.

First some homogeneous $s\notin I_i$ kills $f_i$. Indeed after inverting all these elements the resulting coefficient is the field in (M2). Its homology of $f$ vanishes. To check this for a different model of the field, apply the two field Künneth isomorphisms (M4) to $K(i)\wedge (S_i^{-1}U_i)\wedge f$, using that the two fields have nonzero smash by M.4. For a field, vanishing on homology gives a null after inserting the unit. The map $f$ followed by unit insertion represents a class of field homology of $DX\wedge Y$, which identifies with the graded matrices by duality and (M4). This proves the assertion on inverting the homogeneous elements, and then before localization with multiplier $s$, by compactness of $X$.

In $M\wedge M$ write $\eta_L,\eta_R$ for the two units. Put $L=\pi_* M$. We transfer the vanishing to the left quotient using the right action.

Regard $U_i\wedge M$ as a right $M$-module. The class of the double unit annihilates the right images of all $x_j$, $j<i$, by invariance of $I_i$ in (M5). Indeed, modulo the ideal of the earlier left parameters, a strict coordinate change preserves the coefficient of the first possible term of the $p$-series, in degree $p^j$. Thus the left and right $x_j$ agree modulo that ideal, including $x_0=p$ directly. For each $j<i$ the right unit $M\to U_i\wedge M$ therefore extends over the right module quotient $M/x_j$. The extension is a single nullhomotopy on a shifted free generator, followed if necessary by the relative lifting construction of M.3. Tensor these extensions over the right $M$ and multiply the $U_i\wedge M$ factors over $M$, using the ordered product on $U_i$. We obtain a map
$$
   U_i\longrightarrow U_i\wedge M
$$
whose restriction to $M$ is the right unit. Consequently $s f_i=0$ implies that the class given by $\eta_R(s)$ times $f$ in the left quotient $U_i\wedge M$ is zero. Indeed represent $s f_i$ by smashing $f$ with the image of the sphere representative of $s$ in $U_i$. Under our map this image goes to $\eta_R(s)$ in the left quotient. No inverse comparison on an infinite module is needed.

Expand $\eta_R(s)$ modulo the left $I_i$ in the monomials in the $b_j$ of (M5). **Each coefficient kills $f_i$** by the free splitting on the left. Concretely the splitting uses the monomials as maps out of shifts of $U_i$, and on the unit the displayed scalar has exactly those components. Compose with $f$ to read the claim off by ordinary projection.

Use the leading monomial in the $b_j$, compared first at the largest index. For $i>0$ the triangular calculation of M.4 works over the domain $L/I_i$. Each generator $a_j$ for $j+1$ not a $p$-power has leading term a unit times $b_j$. The generator $x_i$ stays $x_i$, and $x_j$ for $j>i$ has leading term $-x_i b_{p^{j-i}-1}^{p^i}$. The indices in the two lists are disjoint. Distinct monomials of the same input degree in these generators have distinct leading $b$-monomials, since the degree fixes the missing exponent of $x_i$. Thus the leading coefficient for $s$ is a unit times $x_i^{d_i}$. At $i=0$ use the original Bézout generators in all positive degrees. The triangular leading coefficients are nonzero integers up to sign by the middle binomial computation, so the leading coefficient for $s$ is a nonzero $p$-local integer. This proves the intermediate claim also with $x_0=p$.

Here is why some $t$ has $f_t=0$. We can work with bounded portions of the coefficient computation.

Write $e$ for an upper cell bound on $X$ and $d$ for a lower cell bound on $Y$. Take $c>\max(0,e-d+1)$, $t\ge 1$ with $|x_t|>c$ and $D$ with $2(D+1)>c$ and $D\ge p^{t-1}-1$. Set
$$
  B_0=M/(p,a_1,\ldots,a_D),\qquad B=B_0\wedge M .
$$
All products used here are the finite regular quotient products of M.3. The coefficients of $B_0$ are $\mathbb F_p$ in degree zero and vanish in all other degrees $\le c$. The unit times $f$ in $[X,B_0\wedge Y]$ is zero. Indeed this group is $\pi_0(B_0\wedge DX\wedge Y)$, naturally identified on unit images with $H_0(DX\wedge Y;\mathbb F_p)$ by the finite cellular spectral sequence. In total degrees $-1,0,1$ only the degree-zero coefficient row can be present, since $DX\wedge Y$ has lower bound $d-e$. Thus the first differential is the ordinary cellular one and no higher differential enters or leaves the row in total degree zero. For the image of a map from $S$ one may suspend to an actual cellular representative and use naturality of this calculation. The asserted zero follows from the mod-$p$ test on $f$ and the coevaluation. In particular the unit times $f$ in $B$ is zero.

The left free splitting gives $\pi_* B=(L/(p,a_1,\ldots,a_D))[b_1,b_2,\ldots]$. Through degree $c$ this is the polynomial calculation over $\mathbb F_p$. The right $x_j$ for $j<t$ vanish by invariance of $I_t$ and the choice of $D$. Extend the right unit over $U_t$ by the single quotient maps and multiplication just used. For each monomial of degree $\le c$ in the variables $b_{p^j-1}$, $j\ge1$, take a shifted copy of the extension and multiply by that monomial. The map of their finite wedge into $B$ is an isomorphism through degree $c$. In fact the coefficients of $U_t$ there have just the non-$p$-power generators, and the corresponding right generators have unit triangular leading coefficients at the complementary indices. The cone has no homotopy through degree $c$, so after smashing with $Y$ it gives injectivity on maps from $X$ by the cell bounds. On the constant monomial summand the unit goes to the unit. This proves $f_t=0$. For retracts use the bounds of their finite cell representatives.

Descend on $i$. If $(f^{\wedge r})_{i+1}=0$, the cofiber sequence defining $U_{i+1}$ gives divisibility of $(f^{\wedge r})_i$ by $x_i$. Taking $d_i$ external products and multiplying the $U_i$ factors gives divisibility by $x_i^{d_i}$. One more factor $f_i$ gives zero by the intermediate claim. Thus $(f^{\wedge (r d_i+1)})_i=0$, also when $d_i=0$. At $i=0$ the unit null with coefficient $M$ gives the null after smashing with $M$ by multiplication. Ordinary $MU$-nilpotence for this finite smash power proves the stated finite field version. Each descent assertion is an existential power with a finite-source nullhomotopy in a countable target, and all degree cutoffs used above are on numbers.

### H.2. Generators with prescribed support

Work with finite $p$-local spectra, allowing compact retracts. The tests are $K(i)$ for $0\le i<\infty$ and, when writing support, also $K(\infty)=H\mathbb F_p$. We may use (M2) for each finite height in any test of map vanishing as well as object vanishing by H.1. We say that $X$ has exact type $h$ if $K(h)_*X\ne0$ and every lower test is zero. The criterion (M6) gives the nesting of the finite-height tests. If a finite-height test at a positive height is nonzero, mod-$p$ homology is nonzero, by the finite cellular spectral sequence with coefficient field $\pi_*K(h)$. This also holds for a retract. Its idempotent, if zero on the ordinary mod-$p$ page, is zero on the associated graded and hence zero on the answer. For a rationally nonzero object use nesting to pass to height one. Thus an object of exact type $h$ has support precisely the tests $i\ge h$, including $\infty$.

There is a finite object $V_h$ of exact type $h$ for every $h$. Use $S$ for $V_0$ and the cone of $p$ for $V_1$. For $h\ge2$, take the underlying finite suspension spectrum of the cyclic complex of [L.4](tests.md) with $l=h-1$. Its $K(h-1)$ vanishes, but that of its fixed complex is nonzero. If its $K(h)$ were zero the cyclic theorem M.7 would force that fixed group to vanish. This proves the assertion with no appeal to a list of previously constructed generators. In particular the polyhedral codes can be produced simultaneously for all the required indices. The proof of the cyclic step preceded any use of such generators.

### H.3. Finite generation from support inclusion

Write $\langle X\rangle$ for the objects obtained from $X$ and zero by a **finite list** of suspensions and desuspensions, sums, cone triangles, retracts and tensoring with arbitrary finite spectra. In the list one can take any third term of a triangle given the other two, by rotation. The data of a derivation include witnesses for its maps, equivalences and retract identities. For every finite $Y$ whose support is contained in that of $X$ we have
$$
 Y\in\langle X\rangle .
 \tag{H1}
$$
The converse follows by the field product and exactness.

For the proof let $z:J\to S$ be the fiber of the coevaluation $S\to X\wedge DX$. On each field that detects $X$ the coevaluation is injective. In fact on homology it is nonzero by the duality triangle for $X$ and the natural external product isomorphism, and the source has rank one over the graded field. This uses only the ordered products. On every other field the coevaluation target is zero. It follows that $z$ is zero on the first set of tests and an isomorphism on the rest. In particular $1_Y\wedge z$ induces zero on all tests. H.1 gives an $a\ge1$ for which
$$
 1_{Y^{\wedge a}}\wedge z^{\wedge a}=0 .
$$
Tensor with $(DY)^{\wedge(a-1)}$ and take the retract given by the duality triangles. This proves $1_Y\wedge z^{\wedge a}=0$. The cones of all $z^{\wedge b}$, $b>0$, belong to $\langle X\rangle$. For $b=1$ the cone is $X\wedge DX$. For the next step factor through the preceding power by applying $z$ on one factor first. The cone of a composite is an extension of the cones of its factors, by the two successive mapping cylinders or the cone triangle. Now $Y$ is a retract of the cone of $1_Y\wedge z^{\wedge a}$, proving (H1).

In particular the objects of type at least $h$, meaning vanishing at every finite $i<h$, are precisely those in $\langle V_h\rangle$. This includes arbitrary finite objects killed by all finite tests and requires no separate argument about their type. All uses of (H1) below can be made by induction on a coded list. Conversely, a finite object annihilated by a localization whose unit is a $K(i)$-equivalence for $i\le h$ has type at least $h+1$, by the field product test.

### H.4. Changing the source in place of periodicity

For $k>0$ apply the fiber construction above with $X=V_{k+1}$. Denote the map by $z_k:J_k\to S$. Put $J_0=S$ and $z_0=p$. For all $k$,
$$
 \begin{aligned}
 K(i)_*z_k&\text{ is invertible if }i\le k,\\
 K(i)_*z_k&=0\quad\text{if }i>k,\ \text{including }i=\infty.
 \end{aligned}
 \tag{H2}
$$
For each $d\ge0$ take the finite map
$$
 v_k^d=1_{V_k}\wedge z_k^{\wedge d}:V_k\wedge J_k^{\wedge d}\longrightarrow V_k .
 \tag{H3}
$$
At $d=0$ use the identity. Its cone has type at least $k+1$, since both sides vanish below $k$ and the map is invertible at $k$. For $d>0$ the map is zero at every other field. To increase $d$ by $e$ first apply $v_k^e$ leaving the $d$ remaining factors alone, then apply $v_k^d$. The factor order may be fixed by this convention. The result is $v_k^{d+e}$ by functoriality of smash. At positive $k$ we have not identified the new source with any suspension of $V_k$. The arguments below need only (H2), the type of the cone, and the rule for adding the indices. This is why a finite-map version of nilpotence suffices here.
