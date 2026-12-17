# 316. Curtis's conjecture in arithmetic

## Statement

Here is an informal PA proof of the main theorem of [*The Stable Hurewicz Image of the Sphere at Two*](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-Stable-Hurewicz-Image-of-the-Sphere-at-Two-September-25-2026/build), denoted C below. I first use the stable homotopy formulation of Kervaire detection. In §§10–11 I give the finite calculation relating it to the Arf invariant of the framed manifold. Both formulations have arithmetic sentences with finite witnesses to a violation.

Write $H=H\mathbb F_2$, $\bar H=\operatorname{fib}(S\to H)$, and $F^j\pi_d S$ for the image from $\bar H^{\wedge j}$. For a finite representative of a positive stable sphere map $f$ of stem $d$ let $z=h(f)\in H_d(Q_0S^0;\mathbb F_2)$. Let $H_1(f)$ be the bit given by $\mathrm{Sq}^{d+1}$ between the two classes of the suspended mapping cone. I prove **uniformly in $d$ and the representative** that

$$
z\ne0\ \Longrightarrow\
\begin{cases}
d\in\{1,3,7\},\quad H_1(f)=1, &\text{or}\\
d=2^{j+1}-2\ (j\ge1),\quad f\in F^2,\quad f\notin F^3 .
\end{cases}
\tag{1}
$$

In the second line there is a canonical bit $K_j(f)$ with kernel $F^3$ in this stem. It is the coefficient of $h_j^2$ in the two-step Adams obstruction. Thus (1) implies equality of the image with the span of the images of $\eta,\nu,\sigma$ and **any one** representative with $K_j=1$ in each degree where one exists. This uses no decision about existence for all $j$. The classical elementwise identification of this bit with framed Kervaire invariant one is [Browder's theorem as stated in Behrens–Hill–Hopkins–Mahowald, Theorem 1.1](https://arxiv.org/pdf/1708.06854v4). Formula (29) below proves that identification for the arithmetic representatives. The further upper cutoff in a separate corollary of C uses the Hill–Hopkins–Ravenel nonexistence theorem. It is unnecessary for the main theorem.

The proof incorporates the finite algebra calculations of C. Elementary abelian restriction gives the needed free infinite-loop homology calculation. A length-two bar chain computes the cone square. A three-step lifting argument with simplicial vector spaces supplies the special case of the ideal-power lifting theorem used here. The first three cofiber sequences suffice for Adams detection. A relative Thom class then compares the resulting bit with the framed quadratic form.

## 1. Codes and range of the argument

One can use $\mathsf{ACA}_0$ on the way to PA. The following conventions detail the proof-theoretic content of this use.

1. A stable representative is a based simplicial map on finite subdivisions $S^{d+r}\to S^r$. Use further common suspensions, subdivisions, contiguous maps and finite simplicial homotopies. Stable equality is existence of a finite homotopy after some suspension. The same conventions give the category of finite spectra as shifted finite pointed complexes. Each **finite** list of attaching maps, squares and homotopies is realized after a common suspension by taking successive maxima. Cofibers are mapping cones. In the stable range fibers of maps between finite spectra are their desuspended cofibers. Exactness for maps out of a finite sphere follows by the comparison of the cofiber and fiber sequences after suspension, detailed below.
2. A countable cellular spectrum used in this proof is a list of cells with each attaching map factoring through a finite earlier part. All finite observations, including nullhomotopies, use finite parts. One may equivalently use the increasing system of those finite parts, with stable homotopy and ordinary homology the direct limits. Attaching maps, finite subcomplexes, cycles, comparisons and fillers are numbers. Cells and maps can be recorded by arithmetic enumerations, with one table for a sequence of constructions. Smash products use pairs of cells. A homotopy cofiber of an increasing compatible diagram is made by taking finite mapping cylinders, inserting the given homotopies on the cylinders. No compatibility beyond consecutive stages is needed for a telescope. For a nonnegative cell spectrum and a map from it one can arrange cellular representatives in nonnegative degrees. For a connective fiber below, start with a desuspended cone. If negative cells occur, take a connective replacement by successively mapping in wedges of spheres surjecting onto the first relevant homotopy group, then attaching cells to kill the enumerated kernel, and continuing. More explicitly enumerate all finite sphere representatives and every witnessed homotopy to zero of a composite. On a kernel attachment use that very nullhomotopy to extend the map. Dovetail by dimension and finite support, repeating until every such finite request has been processed. New cells still have nonnegative degrees. This gives an isomorphism in nonnegative stems and hence an equivalence for a connective target. The last assertion follows by applying finite cellular extension to the cone with zero homotopy groups. In particular there is no need for decision procedures for the stable stems.
3. For an explicit cellular model of $H$, use the simplicial abelian groups of normalized $r$-cocycles on standard simplices, with the suspension maps representing suspended cocycles. Their normalized Moore complexes consist of one $\mathbb F_2$ in dimension $r$. Indeed the vanishing faces leave only that possibility by the cocycle equation. This verifies the homotopy groups directly. Telescope their shifted suspension spectra, using the evaluation of suspension. The unit is the fundamental cocycle. Finite cones, smashes and the three fibers required for (1) therefore have fixed arithmetic enumerations. The assertion $f\in F^3$ has a finite witness consisting of a map to a finite part, and a stable homotopy for its composite with the structure map. For this test use the raw desuspended mapping cones, with the map to $S$ given by collapsing the $H$ part, and their threefold smash. Each finite telescope stage and each finite simplicial skeleton can be listed directly from the cocycle formulas. No choice of connective replacement enters the witness. In particular this is an existential arithmetic test. Cofiber exactness passes to these diagrams by finite support. Ordinary homology over a field is computed by cellular chains, with tensor product for a smash, by filtering by cells and using the cellular boundary. Its identification with $\pi_*(H\wedge -)$ follows by the same filtration, since $H$ has just the one homotopy group. Multiplication on $H$ here is the external cup product of universal cocycles $K_a\wedge K_b\to K_{a+b}$. On every finite diagram the unit, associativity, symmetry and suspension identifications are homotopies of the representing maps, since the corresponding cocycles differ by coboundaries. This supplies all the identities on homology and homotopy groups used below.
4. Spaces in the calculation have countable simplices, with normalized chains of finite support. Use diagonal simplicial realizations of the bars, shuffle and Alexander–Whitney for products. For loops use the based mapping simplicial set from a finite sphere into $\operatorname{Ex}^{\infty}$, the union of the subdivision stages. For example, the double subdivision of $\Delta^d$ maps to the subdivision of its $k$th horn as follows. A vertex is a chain of nonempty faces. Take the union of its faces contained in the horn and adjoin vertex $k$ if the chain has any other face. This is a nonempty horn face and increases under chain inclusion. On the subdivided horn the rule is last vertex. Composing with last vertex once more and further subdividing gives the required horn fillers at later stages, by naturality of the last-vertex maps. Subdivision approximation gives the same homotopy groups and finite homotopies as in cellular realizations. This replacement preserves finite products and hence the operations used below. Cellular approximation, the homotopy exact sequence and simplicial approximation use the ordinary finite relative disk and cylinder arguments on these codes. A connected complex can be replaced by a reduced cell model with cells above its connectivity, by the sphere-and-kernel construction starting in the first allowed degree. The first nonzero homotopy group of a simply connected model is then computed by degrees of maps into its bottom wedge and the relations from the next cells. Indeed the bottom wedge agrees with the product in that range by cellular approximation, and the next attaching spheres impose exactly their degree relations by cutting the source disk around inverse images of interior cell points in a simplicial approximation. This proves the bottom integral Hurewicz calculation. In degree one use abelianization. Homotopy inverses of countable cellular weak equivalences are made on the mapping cylinder by extending over cells with the least finite relative filling. These choices use a single arithmetical search relative to the diagrams.
5. When using a first-quadrant double complex, the pages in total degree $b$ and its incoming differentials use finitely many filtration indices in degrees $b,b+1$. Kernels, images, comparisons and homological vanishing for a coded complex are arithmetic. A basis for a countable vector space with arithmetic equality can be selected by testing each element against the span of its finitely many predecessors, and duals of finite type can be handled a degree at a time. For an unbounded parameter (weight, dimension, bar length or degree), assertions about finite cycles, homotopies, presentations and bounds all use **fixed** arithmetic predicates. The constructions depending on this parameter are uniform formulas on finite strings. No induction forming a new comprehension oracle at each weight is used.

Here are useful range checks. For a fibration $D\to E\to B$ with connected base, filtering over the base simplices gives the homology spectral sequence with second page $H_p(B;H_qD)$, also relative to the fiber over a basepoint. One can use pullback over the characteristic simplices, each contracted to a vertex by path lifting. Relative to their boundaries this gives the shifted fiber groups with cellular differential transported on faces. Equivalently subdivide by the category of simplices, using strings of face maps, whose resolution contracts on each represented simplex. All filtrations here are bounded in each total chain degree.

A map $U\to V$ of simply connected spaces inducing an integral homology isomorphism through $R$ induces homotopy isomorphisms below $R$ and a surjection in degree $R$. In fact for its homotopy fiber $D$, a first nonzero homotopy group in degree $i<R$ would give $H_iD\ne0$, also for $i=1$ since $\pi_1D$ is a quotient of $\pi_2V$. In the fiber calculation this group in position $(0,i)$ could be hit only from $(i+1,0)$, whose full group survives by surjectivity on $H_{i+1}$. Survival in $(0,i)$ contradicts injectivity on $H_i$. The same proof gives weak equivalence for a homology equivalence of connected simple spaces, including components of grouplike $H$-spaces. Here simple means abelian fundamental group acting trivially on higher homotopy, as follows for a connected $H$-space by multiplying a sphere family by a moving point. The fundamental groups agree by $H_1$. For a first nonzero fiber group use its coinvariants at $(0,i)$. They are nonzero since the homotopy sequence presents it as an extension of a kernel by a cokernel with trivial action on both, using the isomorphism on fundamental groups.

If $X$ is $(n-1)$-connected with $n\ge2$, the path fibration of $\Sigma X$ gives an isomorphism
$$
 H_{i+1}(P\Sigma X,\Omega\Sigma X)\longrightarrow \widetilde H_{i+1}(\Sigma X)
 \quad (0<i\le 2n-1).
$$
Indeed entries of positive fiber degree on the relative second page start in total degree $(n+1)+n$. Via the boundary isomorphism this map is homology suspension, by the cone of the evaluation path. Its composite with $X\to\Omega\Sigma X$ induces ordinary suspension. Thus the latter adjunction map is a homotopy isomorphism below $2n-1$ and surjective there. For a cofibration $A\to X$ of $(n-1)$-connected complexes with $n\ge3$ let $D$ be the homotopy fiber of $X\to C=X/A$. It is $(n-2)$-connected. Similarly $H_i(X,D)\to\widetilde H_i(C)$ is an isomorphism through $2n-2$ since the mixed terms begin in degree $n+(n-1)$. The composite from $H_i(X,A)$ is the usual quotient isomorphism, so $A\to D$ is a homology isomorphism through $2n-3$. This gives the growing homotopy range needed for stable cofiber exactness. The calculations apply over finite subcomplexes and by finite support in the stated countable models.

In §9 I give a $\Pi^0_1$ version of (1) with a direct witness for the premise. The argument is a proof on paper and contains no claim of mechanized verification.

## 2. Free configurations, suspension and group completion

Use the simplicial operad $\mathcal O(r)=E\Sigma_r$, modeled in dimension $q$ by $q+1$ total orders on $r$ labels. Faces omit orders, degeneracies repeat, and composition is ordered substitution. Order restriction deletes labels. Write $C(X)$ for the reduced free algebra on a pointed simplicial set $X$, deleting basepoint labels, and put

$$
D_rX=E\Sigma_r{}_+\wedge_{\Sigma_r}X^{\wedge r}.
$$

The weight filtration by at most $r$ labels has this successive quotient. The identity order gives strictly associative multiplication, and permutations are joined by the order simplices. Write $T$ for the positive-arity free algebra monad in simplicial $\mathbb F_2$-vector spaces,

$$
T(V)=\bigoplus_{r\ge1}\mathbb F_2[E\Sigma_r]\otimes_{\Sigma_r} V^{\otimes r}.
$$

For an $\mathcal O$-space $A$ with unit, $I(A)$ is the augmentation ideal of $\mathbb F_2[A]$, a nonunital algebra under these same operations. The natural isomorphism

$$
I(CX)\cong T(\widetilde{\mathbb F}_2 X)
\tag{2}
$$

uses $[x]-[0]$ as generator, where $[0]$ is the empty configuration. It is triangular in label number with identity diagonal. Its inverse sends a configuration to the sum over its nonempty subsets with their induced orders and reduced labels (subtract the empty configuration on the source). This verifies also substitution and naturality. The monad $T$ and each arity range preserve weak equivalences of simplicial vector spaces. To see this use separate simplicial directions for $E\Sigma_r$ and the tensor, apply the shuffle comparison, and use that the resolution is degreewise free. The corresponding assertion for $C$ follows from the filtration by labels, using the free action before orbits and the cofibrations of filtration stages.

Here are details of the delooping argument, to specify the precise amount of recognition theory used. Put

$$
D(A;K)=\left|[q]\longmapsto C(K\wedge C^q A)\right|
$$

for a pointed simplicial set $K$, using the two-sided monad bar. Its first face distributes the same $K$ parameter to all labels and flattens, its last uses the action on $A$. For $K=S^0$ the augmentation to $A$ is a weak equivalence by an extra degeneracy. There is a common-parameter map
$$
 D(A;S^0)\longrightarrow\Omega D(A;S^1)
$$
of $\mathcal O$-algebras. In each bar degree attach the circle parameter to all the outer labels. This commutes with the faces by substitution. We need the assertions that this is an equivalence if $\pi_0A$ is a group, and that it computes group completion in a specified free case. Here are details, following the classifying-space argument of [Segal, *Categories and cohomology theories*, Proposition 1.4](https://abel.math.harvard.edu/~dafr/M392C-2012/Readings/Segal2.pdf).

First compare with the ordinary associative bar $BA$. In circle degree $b$ there are $b$ nonbasepoint slots. For free $CU$ the map
$$
 (CU)^b\longrightarrow C\left(\bigvee_b U\right)
$$
by concatenation in slot order is a weak equivalence. Projecting to colors and restricting orders gives a retraction. The composite is homotopic to the identity by interpolating the original and regrouped lists of orders, compatibly with deletion. Concatenation respects the two end deletions and adjacent multiplications of the associative bar. It is natural even for a free algebra map given by $U\to CV$, since substituting ordered lists distributes over concatenation. Apply this in each degree of the resolution $C(C^\bullet A)$ and realize. The resulting zigzag compares $D(A;S^1)$ with $BA$ and identifies the adjunction map above with the single bar edge. The multiplication on loops used in the $\mathcal O$-algebra model agrees up to homotopy with loop concatenation. Indeed multiply pointwise after moving the first loop into the first half and the second into the other half.

Write $M$ for the resulting associative monoid being delooped. Its multiplication is homotopy commutative by the order homotopies. If $G=\pi_0 M$ is a group use $T_M=M$ with its right action and component projection to $G$. The other case needed is $X=Y_+$ with $Y$ connected and $M=C(X)=\coprod_{j\ge0} E\Sigma_j\times_{\Sigma_j}Y^j$. Then use $G=\mathbb Z$ and the right $M$-space $T_M$ given by the telescope of left multiplication by a fixed particle $t$, with projection to $G$ by component number minus telescope stage. Consider
$$
 B(T_M,M,*)\longrightarrow B(G,M,*).
$$
The source is contractible up to weak equivalence, by the extra degeneracy for $B(M,M,*)$ and, in the second case, taking its telescope. The target is the simply connected covering of $BM$. It is the pullback of the group covering over $BG$, since the presentation by edges and triangles gives $\pi_1 BM$ the group completion of $\pi_0 M$. Over a simplicial piece of the target the fiber is the corresponding component of $T_M$. All face transports on those fibers induce integral homology isomorphisms. The first face acts by right translation and the others are identities. In the group case translation is a homotopy equivalence. In the telescope case it agrees in homology at each stage with left translation by the appropriate power of $t$, inverted by the telescope.

The path comparison can use countable simplicial sets throughout. Write $B=B(G,M,*)$ and $B'=\operatorname{Ex}^{\infty} B$. Use
$$
 B\times_{B'} P_* B'\longrightarrow B
$$
for the endpoint fibration. Its source is weakly contractible by the homotopy sequence and the isomorphisms on homotopy groups of $B\to B'$. A simplicial nullhomotopy in $B'$ of the composite from $B(T_M,M,*)$ gives the comparison over $B$. Explicitly put $E=B(T_M,M,*)$ and first extend $E\to\operatorname{Ex}^{\infty}E$ over the simplicial cone $\Delta^0\star E$ sending its initial cone point to the chosen point. Here every boundary admits a filler because the target is a weakly contractible Kan complex. These fillers can be chosen by least finite witnesses, in increasing dimension. Precompose the cone extension by the simplicial quotient from the cylinder and compose the resulting contraction with the fibrant replacement of $E\to B$. The comparison uses no set of all continuous paths.

Compare this projection to the based path fibration of its target using a contraction of the source. The relative homology of the comparison on fibers forms a local system. Use the filtration calculation of §1, first realizing vertically. On each horizontal bar piece the vertical realization is the product with the selected component of the telescope, since realization of the product uses the shuffle subdivision. Now filter over the cells of the horizontal simplex times the vertical simplex of the base, omitting the pieces from either degeneracy. On a facet of a cell the product on its characteristic disk maps to the product for the face by the identity or right translation. On a path fiber the corresponding map is transport along a path in the disk. The comparison between the two intertwines these maps up to the homotopy obtained by varying the point of the disk. Thus the relative comparison groups are transported by isomorphisms, by the exact sequence of a chain mapping cone. On each two-cell the two ways to transport agree on those groups by the same disk homotopy and associativity. In particular the first differential is the cellular differential with these coefficients. This only invokes homology invariance of telescope translation. The local system is constant by simple connectivity. A least nonzero relative group in degree $j$ would survive in position $(0,j)$ from the second page. Both total spaces are weakly contractible, a contradiction.

The resulting map of $T_M$ to $\Omega BM$, using all endpoints in $G$, is therefore a homology equivalence component by component. On a fixed stage the path comparison uses the extra edge for $B(M,M,*)$, preceded in the telescope case by a path from $0$ to $-a$ at stage $a$. This computes the same homology map for any contraction since that stage total space is contractible and the cover is simply connected. The maps at the telescope stages thus translate the single-edge comparison by the inverse of $a$ particles. They respect multiplication on homology by the bar triangles and homotopy commutativity. In the group case the comparison is a weak equivalence by simplicity of the components and §1. In the telescope case two reduced suspensions of each based component give homotopy equivalences by simple connectivity and integral homology.

For $A=CX$ the bar $D(A;K)$ contracts to $C(K\wedge X)$ by a free extra degeneracy. This identifies $CX\simeq\Omega C(\Sigma X)$ for connected $X$. In a highly connected suspension the one-label inclusion into $C$ is a homotopy isomorphism in each fixed stable range eventually. For the connectivity argument, prior to collapsing any labels the $r$th stage is attached along the subspace of $E\Sigma_r\times_{\Sigma_r} X^r$ on which some coordinate is the basepoint. Indeed the attachment deletes those coordinates, with order restrictions. Use the product cells in the iterated realization. The group acts freely on the cells of the resolution, so an orbit of a relative product cell contributes a cell of the same dimension. With one vertex and all other cells of $X$ in dimensions at least $n\ge2$, all these relative cells have dimension at least $rn$. In particular the one-label inclusion induces isomorphisms through degree $2n-2$. This proves the claim on fundamental groups directly. It also proves the increasing range after looping. If a sphere pinch in §3 needs subdivision, use the same subdivided sphere for both projected maps and the subdivision comparison. Consequently $CX\simeq QX$ for connected $X$ and $\Omega C(\Sigma X)\simeq QX$ in general. Here $QX$ means iterated loops of suspensions in the stable limit. The comparisons use the common suspension parameters, with the one-label inclusions agreeing with stabilization. In particular for each fixed finite source a map and its homotopies into this loop model are represented by maps of sufficiently high ordinary suspensions. To see the range, after looping $s$ times the one-label comparison in $C(\Sigma^s X)$ is an isomorphism at least through degree $s-2$ by §1.

All the resolutions above are indexed by finite simplices, finite tuples of labels, finite permutations and finite words. Realization can always use the diagonal or the cellular model with its shuffles. A realization comparison of degreewise weak equivalences in these arguments uses the skeletal filtration and the gluing lemma for inclusions. The checks are uniform on the input codes.

## 3. The weights without an infinite-loop homology black box

By (2) the reduced homology of $CX$ splits as the sum of the homologies of $D_rX$. The homology projections commute with Steenrod operations. Here is a direct check of that potentially subtle assertion. Send a configuration to the configuration of all its $r$-element subsets labeled in $D_rX$. At each order use lexicographic order on the subsets and the induced order within each subset. This commutes with faces and deletion. Compose with stabilization to $Q D_rX$ and stable homology evaluation. This last composite on $C(Y)$ for $Y=D_rX$ just sums the individual labels in reduced chains. Indeed the simplicial linear map on reduced chains sends a configuration to the sum of its nonbasepoint labels. This commutes with the common-parameter suspension, and in sufficiently high suspension on each finite source its homology is the inverse to the one-label inclusion in the required degree. This argument also works integrally. In particular homology or cohomology evaluation commutes with stable operations by the high suspension comparison. By inclusion-exclusion the resulting map on the reduced monomials of (2) is exactly the weight-$r$ projection. Thus it is induced on homology by a stable map. The same parameter in all labels gives the weight suspension $\Sigma D_rX\to D_r\Sigma X$.

For $X=S^n$, $D_rX$ is the Thom space of $n\rho_r$ over $B\Sigma_r$ with $\rho_r$ the permutation representation, using a disjoint basepoint at $n=0$. Products on weights are block induction on homology. The **linear** coproduct to weights $i,r-i$ is transfer for the two-block subgroup. To check this for $n>0$, apply $C$ to the pinch $X\to X\vee X$ and project configurations to the two summands. Together these two projections are homotopic to the space diagonal. Writing $V=\widetilde{\mathbb F}_2X$, (2) makes this operation substitution of $V\to V\oplus V$ followed by restriction of orders separately on the two colors. The linear map on generators is homotopic to $(1,1)$ since each projection of the pinch is homotopic to the identity. Tensoring a common simplicial homotopy on every label preserves equivariance. Expanding $(1,1)$ now gives the sum over all subsets of size $i$, each with its induced orders. Before restriction of orders this is the chain transfer, summing the cosets of $\Sigma_i\times\Sigma_{r-i}$ in $\Sigma_r$. Restriction is the equivalence of the free resolutions for this subgroup. When $n=0$ the diagonal of $u=t-1$, $t$ the particle, also has the term $u\otimes u$. All occurrences of this term strictly increase total reduced weight, so the leading coproduct is still linear.

### Elementary abelian detection

We calculate these Hopf algebras using finite group bars. Restriction in mod-two cohomology of $\Sigma_r$ to all elementary abelian subgroups together is injective. We prove this by induction on $r$, starting with the trivial groups. If $r$ has at least two nonzero binary digits, choose $s=2^b$ for one of them. Restrict to $\Sigma_s\times\Sigma_{r-s}$. Its index $\binom{r}{s}$ is odd since the coefficient of $z^s$ in $(1+z)^r$ is one modulo two by the binary expansion. Transfer gives injectivity, and the inductive restrictions on the two factors detect their product by the field Künneth formula. A product of elementary abelian groups is elementary abelian. If $r=2a$ is a power of two, restrict to the subgroup $\Sigma_a\wr C_2=(\Sigma_a\times\Sigma_a)\rtimes C_2$ preserving an unordered pair of blocks of size $a$. Its index is
$$
 \frac12\binom{2a}{a}=\binom{2a-1}{a-1},
$$
which is odd because $2a-1$ has every digit up to its top digit equal to one. Again transfer gives injectivity.

For the wreath product use the resolution of the action on $BG\times BG$, $G=\Sigma_a$, swapping factors. With the periodic resolution on generators $e_j$ with differential $1+\tau$, homology has the unequal unordered pairs in column zero and $e_j\otimes z\otimes z$ on equal pairs for all $j\ge0$. Indeed choose cycle representatives of a homology basis of $BG$, tensor the same choice twice, and compare on the first page of the resolution filtration. The free resolution and shuffle comparison justify the calculation even at two. In cohomology the equal-pair classes are $t^jP(x)$, with $t\in H^1BC_2$ and $P$ the external square. The same resolution calculation with basis cocycles shows that these are dual to the equal pairs. The unequal-pair duals are transfers of the ordered ones. Restriction to $G\times G$ detects column zero, by induction and the tensor product. On the diagonal $C_2\times G$,

$$
P(x)\ \longmapsto\ \sum_{u=0}^{|x|} t^{|x|-u}\mathrm{Sq}^u x.
\tag{3}
$$

This is the cochain definition of the squares. Among remaining terms of one total degree choose a least $|x|$ with nonzero coefficient. The highest power of $t$ detects that linear combination of $x$'s via $\mathrm{Sq}^0$. Apply induction on $G$, now with the extra central $C_2$. This proves detection by finite induction and supplies its homological dual, generation by images from elementary abelian subgroups.

Identify each Thom homology with group homology shifted by $rn$. A nontransitive elementary abelian subgroup contributes only products from lower weights. A transitive one is regular of size $2^k=r$ since it is abelian and acts faithfully. Its image $L_k$ in weight $2^k$ is primitive for the linear coproduct. Indeed on restriction to this subgroup $V$, every proper two-block transfer is a sum of transfers from proper subgroups of $V$ by the finite double-coset decomposition. Those vanish because restriction from $V$ to a subspace is surjective and transfer of the unit is the even index. The mod-two Thom class is natural, so this calculation works with the Thom twist.

Write $H^* BV=\mathbb F_2[x_1,\ldots,x_k]$, $|x_i|=1$. Put

$$
\prod_{\lambda\in\langle x_1,\ldots,x_k\rangle}(U+\lambda)
=\sum_{j=0}^k d_j U^{2^j},\qquad d_k=1,\qquad D_k=\mathbb F_2[d_0,\ldots,d_{k-1}].
$$

Restriction from $\Sigma_{2^k}$ lands in the invariants of $\mathrm{GL}_k$ by the normalizer, and contains all the $d_j$ by restricting the Stiefel–Whitney classes of the permutation representation, which splits into the real characters. These generate the invariants. For instance the root polynomial is additive by adjoining one vector at a time. The variables are integral over the coefficient ring, so the $k$ coefficients are algebraically independent. The splitting field over their fraction field has exactly the indicated linear group as automorphisms and the roots are simple. An invariant is in the fraction field and is integral over the polynomial ring, hence in the ring. These are finite field-extension and polynomial calculations, as in C, weights, Dickson-ring lemma. Thus $L_k$ is dual to $D_k$ with shift $2^kn$.

The following argument checks both freeness and the possible primitive squares, without any independence assumption about operation words. Under the block product, squaring maps $L_{k-1}$ injectively to $L_k$ with image dual to $D_k/(d_0)$. To see this, represent a class downstairs by a polynomial-dual homology vector on $BV_{k-1}$. Double the multi-indices of its monomial-dual expansion. Under the diagonal on $BV_{k-1}$ the unequal splits cancel in pairs after the block product, and the equal splits give precisely the square. The diagonal subgroup acts by two copies of the regular action, hence is contained in $V_k$. Its restriction sends $d_0$ to zero and $d_j$ to the square of the rank-$(k-1)$ generator $d_{j-1}$ for $j\ge1$, by squaring the root polynomial. This proves the assertion, including $k=1$ with the bottom class for $L_0$. The shifts in the product just add, by the mod-two Thom isomorphisms.

Choose a homogeneous complement to these squares in each $L_k$ and the full bottom $L_0$. The polynomial algebra on these choices surjects by elementary abelian detection. In the source declare the generators primitive. Its primitives have basis the iterated two-powers of the generators, by comparing cross terms in the polynomial identity for a primitive. They map independently by the complement construction and square injectivity. A nonzero kernel element of least weight would be primitive because all smaller weights inject, a contradiction. This proves freeness and shows that the primitive spaces are exactly the $L_k$. The argument uses minimum **weight**, so degree-zero generators cause no problem.

### Action, suspension and the zero component

Pull back the Thom class on $BV_k$ along the $n$ trivial lines in the regular bundles. The complement has Euler class $d_0^n$, a non-zero-divisor. Thus as Steenrod modules the dual primitive spaces are

$$
M_k(n)=\Sigma^n d_0^nD_k \ (k\ge1),\qquad M_0(n)=\Sigma^n\mathbb F_2 .
\tag{4}
$$

The suspension map is induced by including the diagonal line in $\rho_r$, with complement Euler class $d_0$. Its dual on (4) is the shifted inclusion of the next ideal. At weight one it is the shifted identity. All these Thom facts use only finite degrees of the classifying spaces. One can construct the Thom isomorphism by filtering over base cells. The mod-two generator is orientation independent and the cellular relative groups are the shifted base groups. The Euler and Whitney formulas follow by restriction to sums of line bundles, or by the projective-bundle splitting argument using the cellular basis of projective space. This also gives the integral Chern classes used below on finite skeleta, with compatibility by restriction.

At level zero the particle algebra before group completion also has a basis in **particle** weights, with generator $t$ instead of $u=t-1$. It is the same free vector-space algebra on one generator under the unbased construction. A positive-degree class in $L_k$ in particle coordinates has exactly the same expansion in reduced coordinates, concentrated in weight $2^k$. Indeed applying the subset projection of size strictly between zero and $2^k$ factors through the corresponding proper transfer, which kills it. Its constant term is zero. Denote the positive-degree complement generators by $y_\lambda$, with weights $w_\lambda$. Group completion therefore gives

$$
H_*QS^0=\mathbb F_2[t,t^{-1},y_\lambda],\qquad
H_*Q_0S^0=\mathbb F_2[t^{-w_\lambda}y_\lambda].
\tag{5}
$$

Expansion in $u=t-1$ with truncation to any finite weight uses the finite geometric inverse of $1+u$. Multiplication by any power of $t$ preserves the first nonzero reduced weight, so the projections jointly detect and the leading component of a primitive is linearly primitive. Stable projections on this localization are justified in §5 below. Homology suspension kills positive products and ignores component translations by the pinch description of loop multiplication. Clearing denominators with $t$ thus proves the suspension rule on the leading weight. For an odd-degree leading component it is nonzero, since all degrees in $D_k/(d_0)$ are even.

For positive $n$, the kernel of suspension on positive classes is exactly the decomposables. It kills products, and on the primitive complements it is injective by the square calculation and (4). At level zero use the translated generators (5) and the same argument. A decomposable primitive in any of these connected polynomial algebras is a square, including at level zero where the actual coproduct can be nonlinear. Indeed apply $(1\otimes\pi)\Delta$, with $\pi$ the projection onto indecomposables killing the unit. This is a derivation taking each homogeneous generator to one times its own class plus terms of smaller second degree. Descending through the degrees in a polynomial in its kernel shows every partial derivative is zero. A square root of a primitive is primitive by injectivity of Frobenius in the tensor product. If the square is annihilated by positive dual Steenrod operations, the same holds for the root by Cartan and injectivity. This proves all the weight and root assertions used below.

## 4. The finite Steenrod calculation used here

Here are details to fix both the input to the Dickson calculation and the coalgebra needed in §9. In the $C_2$ resolution of §3 the external square of a cocycle $c$ is $c\otimes c$ in column zero. A change by $\partial b$ changes this square by the total coboundary with columns $c\otimes b+b\otimes c+b\otimes\partial b$ and $b\otimes b$. Multiplication by $t^i$ uses the resolution shift, since dropping $i$ columns identifies the tail resolution with the original one and lifts the cocycle for $t^i$. The shuffle into chains of the product is equivariant. Thus the resolution with label tensors computes the Borel construction, with the product obtained by a resolution diagonal lifting the diagonal of the unit. Such diagonals are equivariantly homotopic by the free lifting recursion. In particular pulling external squares back to a common double cover multiplies them in the ordinary external product formula. One verification is to take the shuffle comparisons in both factors, regroup the four tensor coordinates equivariantly, and compare the two lifted chain diagonals on each free-resolution generator times a standard simplex. Their degree-zero evaluations agree and the products of simplices are contractible, giving the homotopy by successive lifting. Pullback along the Borel diagonal gives (3), or equivalently the usual cup-$i$ construction. Recall the elementary checks. Use the Alexander–Whitney diagonal in resolution degree zero, and lift its symmetrization successively on each standard simplex by the chain contraction to a vertex. The lifting equation in the next degree has right side $(1+\tau)$ times the preceding lift. It is a cycle and the same contraction gives uniqueness up to homotopy. These are natural comparisons by applying the universal formulas to each simplex, or using unnormalized chains before dividing out degeneracies. Unequal cross terms are transfers, so on pulling back to the diagonal they vanish. Indeed restriction to the pulled-back cover $EC_2\times X\to BC_2\times X$ is surjective and transfer of the unit there is zero. Applying the same lifting uniqueness to the product comparison gives the Cartan formula. The degree-zero column gives the cup square, and a diagonal carried by each simplex has no bidegree $(m,m)$ on simplices of dimension less than $m$. Thus there are no negative operations. For the generator of $H^1S^1$ the column-one diagonal of an edge contains the edge tensored with itself, with coefficient one by the lifting equation. External product with this generator proves suspension compatibility. The degree-preserving square is the identity, for example by evaluating on each relative $m$-cell and using $H^m(X)\hookrightarrow H^m(X^{(m)})$ and surjectivity from the relative group of the $m$-skeleton. These arguments apply to pairs as well.

Let $A$ be the stable mod-two operation algebra and $I=A^{>0}$. The following proof of the needed presentation avoids taking any limit of unspecified choices of operations. Write $K_m$ for the model in §1 and $u_m$ for its fundamental class. For fixed $m\ge1$,

$$
H^*K_m=\mathbb F_2[\mathrm{Sq}^I u_m:
 I=(i_1,\ldots,i_l),\ i_j\ge 2i_{j+1},\ i_l>0,\
 e(I)=i_1-\textstyle\sum_{j>1}i_j<m],
$$

including the empty word of excess zero. Here a superscript word means successive operations, rightmost first. To check independence, first include the two-powers of all the displayed generators. These are exactly the individual words of excess $\le m$, since an initial top operation has excess $m$ and can be removed. Test on the class $x_1\cdots x_m$ of $(BC_2)^m$ using the cocycle model of $K_m$. The largest lexicographic monomial has $i_l$ successive exponents $2^l$, then $i_{l-1}-2i_l$ exponents $2^{l-1}$ and so on, ending with $m-e(I)$ ones. Indeed at each stage each exponent, a power of two, can only stay or double. Attaining the largest possible first group forces the variables chosen at the first step and their doubling at every later step. The same condition determines each next group uniquely. This proves coefficient one and separates all the words. The generators are primitive under addition on $K_m$ by additivity. A least-degree polynomial relation would therefore be a sum of two-powers, as in §3.

For the upper bound start with $K_1=BC_2$, and use the additive bar $BK_{m-1}\simeq K_m$ for $m\ge2$ (the bar deloops, or compute the Moore complex of the abelian bar). Its filtration has second page the bar homology of the Pontryagin algebra of $K_{m-1}$. This algebra is exterior on the duals at the two-power exponents of the polynomial generators, by the binary binomial formula. For each exterior generator of degree $z$ the one-generator periodic resolution gives one class in each total degree $a(z+1)$, $a\ge0$. Tensor the resolutions. These factors count exactly the proposed polynomial generators for $m$, since the words of excess $\le m-1$ at level $m-1$ index these exterior generators. This proves the bound by arithmetic induction in $m$, with only terms of bounded total degree relevant for each calculation.

In fixed operation degree $j$, evaluation on $u_m$ for $m>j$ is now stable. There are no products in degree $m+j$, and suspension identifies the individual words. In particular $A$ has basis the admissible words without the excess bound. Equivalently the degree-$j$ homology of $H$ is dual to this operation space, by the telescope of §1. This argument uses operations as compatible actions on finite complexes, so no assertion about maps invisible on all finite subcomplexes is needed.

The operations in a fixed degree are already determined on finite skeleta. For $m\ge1$ and a degree increment $j\ge0$, use $K_m^{(m+j+1)}$. Every simplicial degree is finite in the cocycle model of $K_m$. Restriction of the degree-$(m+j)$ cohomology to this skeleton is an isomorphism, since cycles and coboundaries in that degree involve chains only through the next degree. A class on a finite source is represented by the map to $K_m$ evaluating its chosen cocycle on simplices. After restricting the source to its $(m+j+1)$-skeleton the map lands in the finite test just specified. Naturality therefore determines the operation there from the universal class, and restriction detects its value back on the original source. Conversely a universal cohomology class acts by pullback, independent of the cocycle because a coboundary comparison is a cocycle on the cylinder. In the stable range $m>j$ the word basis above identifies successive degrees by suspension. This gives the finite stable operation calculation even if one only defines operations on finite complexes. The bar induction can always use the two adjacent direct cocycle models $K_{m-1},K_m$. Its induction predicate is the numerical basis assertion through an arbitrary degree bound.

Put $\xi_i$ equal to the functional taking the coefficient of $x^{2^i}$ on the degree-one variable $x$, with $\xi_0=1$. The Cartan formula and the tests on products show that the monomials in these functionals span the dual. Their counts agree in each degree with the admissible words by $c_j=i_j-2i_{j+1}$ and $\sum i_j=\sum(2^j-1)c_j$. Acting twice on the one variable gives

$$
A_*=\mathbb F_2[\xi_1,\xi_2,\ldots],\qquad
\Delta\xi_i=\sum_{j=0}^i \xi_{i-j}^{2^j}\otimes\xi_j .
\tag{6}
$$

Composition is dual to the coproduct here. In spectrum notation this is the coproduct of $H_*H$ inserting the unit between two copies of $H$. Indeed pairing with two universal operations evaluates the second operation on a cocycle and then the first on the result, by representability and the unit. Equivalently compute on $K_m$ with $m$ above the degrees in question. The antipode $\chi$ exists by the recursion in positive degree in this connected Hopf algebra. The inverse of the total square is $\sum_i\chi\mathrm{Sq}^i$ by Cartan and the antipode identity. It respects products and relative products by inversion in each finite degree. The operation $\mathrm{Sq}^a$ is dual to $\xi_1^a$ in the monomial basis. Indeed on the product test it doubles the exponents on an $a$-subset and leaves the others alone. We will use that $\mathrm{Sq}^1$ is the Bockstein, as both are the nonzero stable operation of degree one (test the Bockstein on $BC_2$ by its cellular differential). Also $(\mathrm{Sq}^1)^2=0$ and $\mathrm{Sq}^1\mathrm{Sq}^{a-1}=\mathrm{Sq}^a$ for odd $a$. On a product of degree-one variables the latter coefficient for a given $a$-subset is $a\bmod2$, and the same test proves the first identity. These tests detect by the calculation above.

## 5. Fourth powers and mapping cones

Write $*$ for the additive Pontryagin product and $\circ$ for the pairing coming from smash of stable representatives. Use $X_i=(B\Sigma_i)_+$, including $X_0=S^0$, and the block union pairing $X_v\wedge X_w\to X_{v+w}$. Write $\varepsilon_*$ for stable homology evaluation, with ordinary homology on the source $QX_i$ and reduced homology on the target $X_i$. It sends the zero component point to zero in degree zero.

Here are explicit conventions on finite sources. For a based pairing $X\wedge Y\to Z$ and families from finite $K,L$ into $QX,QY$, represent them by $\Sigma^s K\to\Sigma^s X,\ \Sigma^r L\to\Sigma^r Y$ as at the end of §2. Smash the maps with parameters kept in order and apply the suspended pairing. This gives a family from $K\wedge L$ into $QZ$ well-defined up to homotopy, compatible with increasing $s,r$ and with restriction. Adjoin disjoint basepoints for unbased families. This suffices on arbitrary homology classes, including their iterated products, since chains and bounding chains have finite support. Associativity and commutativity in the block case follow by smashing representatives and using block permutations, whose conjugations give simplicial homotopies. Pairing distributes over addition of maps in each variable by the suspension pinch. On homology this involves copying the other input by its diagonal. Stable evaluation adds on sums of families and takes a paired cross product to the block product of evaluated classes, directly by the suspension definition. Dually for cohomology on $Q\Sigma X_i$ use the sum-of-labels cochain map of §3 on $C(\Sigma X_i)$. It realizes stable evaluation with either integral or mod-two coefficients.

### Weight projection on the group completion

Here is a construction specifying the multiplicativity needed for C, powers. On $M=C(S^0)$ take the subset maps of §3 with targets $QX_i$ and package them as a series $j$ through any fixed weight $N$, with constant entry one. Partitions of a subset give

$$
j(x+y)\simeq j(x)j(y).
\tag{7}
$$

Multiplication on the right is convolution with the block pairings. For the verification, the pairing on $C(X)\times C(Y)$ sends two lists to all pairs of particles with paired labels and lexicographic orders, followed by the comparison to $QZ$. Indeed applying the $s+r$ suspension parameters to this list is literally the same as applying $s,r$ to the two input lists and then forming pairs. On finite sources the two suspended families can now be moved to the one-label inclusions by §2. The output is precisely the prescribed smash. Partition a subset of $x+y$ by its two source lists. Within each part the induced order is the block order. Interpolate the orders on the lists of subsets to group by the two cardinalities and use lexicographic order. This gives (7) on every finite source.

We also need the version where the second family is a map from a finite $L$ into $QY$. Fix its representative $\Sigma^r L\to\Sigma^r Y$. There is an actual family of $\mathcal O$-maps
$$
 C(X)\longrightarrow\Omega^r C(\Sigma^r Z)
$$
parametrized by $L$. Send a label to the indicated one-label loop by the pairing with this representative, then extend freely using pointwise operations. To check its effect on any finite source in $C(X)$ apply a further $s$ suspension parameters to the first family. The formula now factors through $C(\Sigma^s X)$ by distributing those parameters to the first labels. Moving that suspended family to the one-label inclusion gives exactly the smash description. In particular the homology calculation with the extended square below uses the full parameter $L$.

We construct actual maps $j_i:QS^0\to QX_i$, so that the images of spherical classes remain spherical. Write $\jmath_i$ for the original subset entries on $M$, with $\jmath_0$ constant at the one-letter component point of $QX_0$. Let $u$ denote the component point of a single letter of $QX_1$ for this series. At telescope stage $a$ use the coefficient of $(1+u)^{-a}\jmath$,
$$
 j_i^{(a)}
   =\sum_{k=0}^i(-1)^k {a+k-1\choose k}\,
          Q(\iota_k)\,\jmath_{i-k},
$$
where $\iota_k:X_{i-k}\to X_i$ adds $k$ singletons by block inclusion. At $a=0$ only $k=0$ is used. These are sums and inverses of maps into a grouplike loop model. Homotopy inversion can also be obtained from a homotopy inverse of the shear $(x,y)\mapsto(x,x+y)$, a weak equivalence by translation on each fiber. On adjoining one particle the subsets split according as they contain that particle or omit it. Order interpolation and the binomial identity give homotopies of consecutive restrictions on all of $M$. Thus each entry is a map on the telescope.

By §2 the comparison $\Sigma^2(T_M)_+\to\Sigma^2(QS^0)_+$ is a homotopy equivalence. Use $QX_i\simeq\Omega^2 Q\Sigma^2 X_i$, adjunction and a homotopy inverse of this comparison to extend the telescope entry up to homotopy to $QS^0$. At the zero point all positive entries are homotopic to zero, so take based representatives for them. On homology (7) still holds since two classes at stages $a,b$ multiply at $a+b$, and on their finite supports the inverse series multiply as indicated by distributivity. Under stable evaluation these formulas give exactly expansion in $t=1+u$ of (5). On the free stage this was proved in §3, and adjoining $k$ singletons to a label implements multiplication by the $k$th power of the weight-one class. This also proves Steenrod naturality of each truncated weight projection on the localized homology.

Write $J_i=(j_i)_*$. For a positive primitive $B$ on the zero component, (7) and the two primitive diagonals give
$$
 J_i(B^{*2})=(J_i B)^{*2}+
 \begin{cases}(J_{i/2}B)^{\circ2}&i\text{ even},\\0&i\text{ odd}.\end{cases}
\tag{8}
$$
Indeed the two positive inputs either go to the two linear terms or to the same bilinear term. The terms for unequal block sizes cancel. The maps $J_i$ preserve primitivity on the zero component and annihilation by the positive dual Steenrod operations.

### Pairing with a primitive

We need the following small part of the operation calculation. In the unordered extended square of a space, with the resolution of §3, write $Q^i c$ for the image under the additive action of $e_{i-a}\otimes c\otimes c$ for $|c|=a,\ i\ge a$. In particular $Q^a c=c^{*2}$. For a positive class $B$ of degree $b$ killed by positive dual squares,

$$
 (Q^i c)\circ B=
 \begin{cases}
 Q^i(c\circ B)& i\ge a+b,\\
 0&i<a+b .
 \end{cases}
\tag{9}
$$

It suffices to take the operation in the first variable on a free particle stage. Compute $B$ on a finite subcomplex $L$ in the second variable. Enlarge $L$ to contain bounding chains witnessing $\mathrm{Sq}_*^j B=0$ for $1\le j\le b$, and any primitive diagonal equality used there, by finite support. Use the parametrized $\mathcal O$-maps above. Before doing the label pairing, copy the parameter to both factors. This sends $(e_{i-a}\otimes c\otimes c)\times B$ to the equal-pair class of $c\times B$ in resolution column $i-a-b$, interpreted as zero for negative column. Indeed transfer to the ordered cover detects the unequal pairs, and the input has zero transfer, also in column zero since the two ordered terms coincide. The parameter-copying map respects the double cover. Test the remaining terms with $t^lP(\alpha\times\beta)$ as in (3). Its pullback is
$$
 t^lP(\alpha)\sum_j t^{|\beta|-j}\mathrm{Sq}^j\beta .
$$
This follows by the external product formula over the common double cover. Only $j=0$ survives on $B$, giving $|\alpha|=a$, $|\beta|=b$, $l+b=i-a$. This proves (9). If $B$ is primitive on the zero component, distributivity also gives $(c_1*c_2)\circ B=0$ for two positive classes. Translating a positive class by a component point does not affect this pairing. Both statements follow by putting the zero point at the other end of the primitive diagonal.

For $Y=B\Sigma_v$, write $M_r=E\Sigma_r\times_{\Sigma_r}Y^r$. Every positive-degree class of $C(Y_+)$ is a sum, up to translations by component points, of single-particle classes, products of two positive classes, and extended squares $Q^i c$ on classes of smaller particle count. Induct on the particle count $r$. The subgroups of odd index used in §3 still give homology surjections with these labels. Indeed the covering for $H\le\Sigma_r$ has total space $E\Sigma_r\times_H Y^r$, and projection after transfer multiplies by the index. If $r$ has at least two nonzero binary digits, choose $s$ as in §3. The total space for the two ordered blocks is equivalent to $M_s\times M_{r-s}$ and its projection induces the product. If $r=2a$ is a power of two, the total space for the two unordered equal blocks models $EC_2\times_{C_2} M_a^2$. Indeed the product resolution $EC_2\times(E\Sigma_a)^2$ is free and contractible for the wreath group, and substitution of block orders compares it with the restriction of $E\Sigma_{2a}$. Its projection is the extended-square action. The unequal pairs give products and the equal pairs give the displayed operations. In either reduction a product having a degree-zero factor is a translate of a class of smaller particle count, since each $M_s$ is connected. This proves the asserted span. The same description holds after group completion by allowing translations in both directions.

Products of two positive classes and positive-degree extended squares have zero stable evaluation. For the operations one can see this directly. Summing labels on the two-block space factors on homology through transfer to the ordered cover followed by projection to one block and summation. This is the chain identity summing over both choices of a distinguished block. Transfer kills the equal pairs, including column zero. The same formula kills positive products, and translation leaves positive evaluation unchanged. Single-particle evaluation is the identity.

It follows that for $B$ as above with $\varepsilon_*B=0$ in $H_*X_v$, one has $B^{\circ3}=0$. Indeed after translations and discarding positive decomposables, the single-particle terms sum to zero, leaving terms $Q^i c$ with $i+a=b$. By (9) only $a=0$ can contribute to $B\circ B$, and this gives the additive square of $c\circ B$. Another pairing is zero. This derivation uses the spanning assertion and does not require independence of operation words.

### A length-two chain for the cone square

Suppose $g:S^{2m-1}\to T$ with $m\ge2$ has adjoint $a:S^{2m-2}\to G=\Omega T$ of Hurewicz image $x*x$, $|x|=m-1$, on the zero component. We use the connected targets of this proof, with $T\simeq BG$ via §2 and the evaluation comparison $D(\Omega T;S^1)\to T$ verified in §8. Use the ordinary associative bar via that comparison, replacing by a fibrant model when needed. The adjunction is given by the single bar edge. Since suspension kills the product, $h(g)=0$, so in $C_g$ the relative top class $a_{\rm top}$ injects and each $v\in H^mT$ extends uniquely. If $v^2=0$, then

$$
 \widetilde v^{\,2}=\langle v,\sigma_*x\rangle\, a_{\rm top}.
\tag{10}
$$

Take $T$ fibrant with its pointwise operations, and $G=\operatorname{Map}_*(S^1,T)$. The action by the identity order gives the strict monoid used in $B_\bullet G$. The two maps from the common resolution of $G$ in §2 to the loop spaces of $BG$ and of $D(G;S^1)$ agree under the comparison, because in circle degree one the slot concatenation is the identity. Composing the second one with the loop of evaluation in §8 gives the augmentation of that resolution. Thus the attaching map really is represented by $\Sigma a$ followed by the single bar edge, up to the indicated weak equivalences. Replacing an attaching map by a homotopic one uses the homotopy on its collar and preserves the relative generator. In particular this replacement remembers the adjunction, which is needed in addition to the equivalence of the underlying spaces.

Here is an explicit chain proof. Represent $x$ by a cycle $X$ and choose a chain $B$ of $G$ with $\partial B=a_*[S^{2m-2}]+X*X$, using the shuffle for $*$. Model the cofiber by gluing $\Sigma C S^{2m-2}$ to the horizontal one-skeleton $\Sigma G$ in $BG$, via $\Sigma a$. Use the reduced cone and, if needed, a mapping cylinder. This is a bisimplicial pushout with a horizontal simplicial circle and a vertical cone. A cycle mapping to the relative generator is the sum of the cone chain on the single horizontal edge, the edge chain $[B]$, and the horizontal length-two term $[X\mid X]$ given by the vertical shuffle. The middle face of the last term gives $[X*X]$ and the outer faces vanish by positive degree. The boundaries thus cancel. This uses the associative bar with the unit degeneracies divided out in normalization. In horizontal degree one the new cone is attached to $G$, and in higher horizontal degrees the added simplices from the horizontal circle are degenerate. Hence the indicated edge, cone and length-two chains are chains in a single double normalized complex. In the double normalized complex use Alexander–Whitney horizontally and vertically for the diagonal. This computes the ordinary cup product by the shuffle comparison (both diagonals lift the simplex diagonal and are chain homotopic by simplex contraction). Positive cochains vanish on horizontal length zero since that space is a point. Hence the first two terms give zero in the square, and the only remaining split is $1+1$. In bidegrees (horizontal, vertical) the three summands of the cycle have degrees $(1,2m-1),(1,2m-1),(2,2m-2)$. On the last summand the horizontal split $(1,1)$ uses the two projections $d_2,d_0:G^2\to G$. Applying vertical Alexander–Whitney to this projected shuffle is exactly the identity on $X\otimes X$ in normalized chains. The value is $\langle v,\sigma_*x\rangle^2$, giving (10). No simple-connectivity assumption on $T$ entered this computation.

### Excluding fourth powers

Suppose $h(f)=z^{*4}\ne0$. Its root $z$ is primitive and annihilated by §3. Let $r=2^k\ge2$ be its leading weight and $z_r$ the nonzero leading component. Put $x=z^{*2}$, $b=|x|$, $s=2r$. The leading class of $x$ is $p=z_r^2$ in weight $s$. By §3 it is detected by a monomial in $d_j$ with $j>0$, hence by a class $v\in H^bB\Sigma_s$ which is a polynomial in **even-index** Stiefel–Whitney classes. From (8),
$$
 J_s h(f)=(J_s x)^{*2}+(J_r x)^{\circ2}
          =(J_s x)^{*2}+(J_{r/2}z)^{\circ4}
          =(J_s x)^{*2}.
$$
Indeed the additive square term in $J_r x$ pairs to zero with itself by primitivity and decomposability, the mixed terms cancel, and $J_{r/2}z$ has zero stable evaluation by weight. In contrast $\varepsilon_*J_s x=p$.

Take the adjoint $g:S^{2b+1}\to Q\Sigma X_s$ of $j_s f$, and $u=\varepsilon^*(\Sigma v)$. Then $\langle u,\sigma_*J_s x\rangle=1$ and $u^2=\mathrm{Sq}^{b+1}u=0$ by stable naturality and instability on $v$. Formula (10) with $m=b+1$ gives a nonzero $\mathrm{Sq}^{b+1}\widetilde u$. Yet $\mathrm{Sq}^b u=\varepsilon^*\Sigma(v^2)$ has an integral torsion lift. In fact $w_{2i}^2$ lifts to $(-1)^ic_{2i}(\rho_s\otimes\mathbb C)$, by taking the underlying real bundle and using the Whitney formula. Transfer to the trivial subgroup and back kills positive integral cohomology by $s!$. This argument uses just the group bar through one degree above the calculation, and its integral cochains. The torsion lift pulls back to zero on the sphere of dimension $2b+1$, hence extends to the cone. Restriction from the cone in that degree is injective mod two. Thus $\mathrm{Sq}^b\widetilde u$ is an integral reduction. These comparisons can also be made on a finite part containing the adjoint map and the chains of (10), pulling back the integral sum-of-labels cocycle and its torsion witness. As $b$ is even,
$$
 \mathrm{Sq}^{b+1}\widetilde u=\mathrm{Sq}^1\mathrm{Sq}^b\widetilde u=0 .
$$
This contradiction proves the exclusion.

## 6. The algebra obstruction, with bounds

Suppose (10) applies to $T=QS^n$, $n>0$, and $x$ is primitive and annihilated. Then $\lambda(v)=\langle v,\sigma_*x\rangle$ vanishes on decomposables and Steenrod hits. By §3 the cohomology in positive degrees is the positive part of an exterior algebra, since it is the degreewise dual of a polynomial algebra on primitives. Its indecomposables are $\bigoplus_{k\ge0}M_k(n)$. For any $v$ in one such summand of degree $m$ with $\lambda(v)=1$,

$$
 \mathrm{Sq}^m\otimes v\ne0\quad\text{in } I\otimes_A M_k(n).
\tag{11}
$$

Here are the details of the passage to the tensor. Choose exterior generators making $\lambda$ nonzero on just one generator in degree $m$, and lift them to the cone. Products with $a_{\rm top}$ vanish in positive degrees by the relative cup product, and only that one generator has nonzero square by (10) and degrees. Quotient out the span of squarefree products of two or more distinct lifts. That span is an $A$-submodule by Cartan. The only possible extra term after expansion is a square of two linear occurrences of the distinguished generator. A positive square cannot contribute its linear coefficient by annihilation, and two identity operations cannot supply it from distinct generators. Thus the quotient gives an extension of the indecomposables by the top class. Pull back to the summand and take an additive graded section $s$. For $|\alpha|+|y|=2m$, $\alpha\in I$, the coefficient of $a_{\rm top}$ in $\alpha s(y)-s(\alpha y)$ is balanced over $A$ since every intervening degree before the leftmost positive operation is $<2m$. This functional takes value one on (11), by (10) and instability before shifting by $n$.

I include the algebraic details of [C, algebra](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-Stable-Hurewicz-Image-of-the-Sphere-at-Two-September-25-2026/build/algebra.tex) to specify the uniformity in $m,k,n$. For $k\ge1$ write $v$ for a monomial with unshifted polynomial $d_0^c\prod_{1\le j<k}d_j^{b_j}$. We will use two conclusions.

* For odd $m\ge3$, (11) is impossible.
* If (11) holds and the underlying monomial is detected by an annihilated functional in $M_k(n-1)$, then $m$ is a power of two and $n=k=1$.

**Coinvariants.** In (6) the quotient killing generator squares is an exterior Hopf algebra on primitive generators. Dually obtain the exterior algebra $E=\Lambda(q_0,q_1,\ldots)\subset A$ with $q_i$ primitive dual to $\xi_{i+1}$. The dual $V$ of Frobenius is surjective, takes $\mathrm{Sq}^{2i}$ to $\mathrm{Sq}^i$ and kills odd squares. Its kernel is $I_E A=A I_E$ with $I_E=E^{>0}$. Indeed projecting the first coproduct factor in (6) to the exterior quotient leaves just the two end terms. Coinvariants for this coaction are exactly squares, as seen by taking each first partial derivative. Dualize and apply conjugation for the other side. In particular $M/I_EM$ is a module over the halved algebra.

The $q_i$ are derivations with $q_i x_j=x_j^{2^{i+1}}$. Apply them to the root equation in §3 on all binary linear forms. Uniqueness of an additive polynomial of degree $<2^k$ with these values gives
$$
 q_i=d_0\partial_{d_{i+1}}\quad (i<k-1),\qquad
 q_{k-1}=d_0\sum_{j<k}d_j\partial_{d_j}.
\tag{12}
$$
For $t\ge0$, $q_{k+t}=\sum_{j<k}d_j^{2^{t+1}}q_{j+t}$ by the same equation raised to a two-power. Hence the later operations are square-coefficient combinations of the first $k$. The ideals $d_0^pD_k$ are stable under all squares, since $d_0$ is the product of nonzero linear forms and each divides its total square. Modulo $I_E$ on this ideal, the surviving basis consists of the entire floor $c=p$ and
$$
 c>p,\quad c\equiv k\pmod 2,\quad b_j\ \text{odd for every }1\le j<k.
\tag{13}
$$
In fact (12) raises $c$ by one. Above the floor any even $b_j$ permits a preimage by the first formula, and otherwise the second formula on the monomial with $c$ decreased by one has coefficient $c+k$ mod two. The square coefficients can pass inside the derivations.

**Halving the functional.** On the span above the floor in these coinvariants, an $A$-submodule, the transformation
$$
 C_x(v)=d_0^{(c+k-2)/2}\prod_{1\le j<k}d_j^{(b_j-1)/2}
\tag{14}
$$
takes the halved action to the ordinary one. Its image is the full ideal starting at $(c_0+k-2)/2$ where $c_0$ is the least $c>p$ of parity $k$. Internal degrees change by $a\mapsto(a-k)/2$.

To verify this, in the $x_i$ variables extract monomials with all exponents odd, subtract one in each coordinate and halve. The binomial formula gives $C_x\mathrm{Sq}^{2i}=\mathrm{Sq}^iC_x$, $C_x\mathrm{Sq}^{2i+1}=0$, $C_x(f^2g)=f C_x(g)$. For $y=(d_0,\ldots,d_{k-1})$ the Jacobian is $J=d_0^{k-1}$. Differentiate the root equations to obtain the matrix product with $(x_s^{2^j})_{sj}$ equal to $d_0$ times the identity. The determinant of this latter power matrix is $d_0$ by divisibility by all the linear factors and degree. For any polynomial substitution one has $C_x(J f(y))=J(C_y f)(y)$. Indeed the one-variable polynomial de Rham complex has cohomology with basis $1,[x\,dx]$ over the squares. Tensoring, the map from forms to cohomology given on functions by squaring and on differentials by $dx\mapsto[x\,dx]$ is an isomorphism. It is natural since $[f\,df]$ is additive (the cross term is exact) and obeys Leibniz with coefficients squared. On top forms the inverse extracts the indicated odd exponents, proving the formula. Apply it after multiplying by a sufficiently high even power of $d_0$ to make division by $J$ polynomial, and cancel. This proves (14), including vanishing on the above-floor hits. All these differential-form arguments concern polynomials of finite support.

Now let $m$ be even and assume the lifted functional hypothesis. Since $c\ge n$, we are above the old floor $p=n-1$, so (13) applies and $n\equiv k\pmod2$ by $m\equiv n+c$. Restrict the functional to the above-floor submodule and transport it by (14). The first possible exponent was $n$, so with
$$
 m'=m/2,\qquad n'=(n+k)/2,\qquad c'=(c+k-2)/2
$$
we have an annihilated functional on $M_k(n'-1)$ in degree $m'-1$. If $m'$ is even it pairs above the new floor since the floor has even total degree. Iterate $t=\nu_2(m)$ times. With $b=2^t$,
$$
 n_t=\frac{n+(b-1)k}{b},\qquad
 c_t-n_t+2=\frac{c-n+2}{b}\ge1.
$$
Thus
$$
 n\equiv k\pmod b,\qquad c\ge n+b-2 .
\tag{15}
$$
If $m=b$ the last detected degree is zero, so $n_t=1$ and $n=k=1$.

**Injectivity on even cycles.** For $M=M_k(n)$ and $n\equiv k\bmod2$, project $I\otimes_A M$ to $I_{A/\ker V}\otimes_{A/\ker V}(M/I_EM)$. On the kernel of the action to $M$, in even total degrees, this projection is injective. In fact by right exactness its kernel comes from $I_E\otimes_E M$ since $I_E A=\ker V$. A preimage of a cycle still has zero action. Write it $\sum q_i\otimes z_i$. Each $z_i$ has odd total degree, hence exponent $c\ge n+1$ of parity different from $k$, and is a hit by (13). On such coefficients the later $q_i$ may be replaced in the tensor by the square-coefficient expressions in the first $k$. Indeed for $z_i=q_s y$ move $q_s$ to the left, interchange the primitives, apply $q_i$ to $y$ and move the square coefficients through $q_s$. This gives $q_i\otimes z_i=\sum_{j<k}q_j\otimes a_j^2z_i$ if $q_i=\sum a_j^2q_j$ on $M$.

Over $\Lambda=\Lambda(q_0,\ldots,q_{k-1})$, the Laurent ring $L=D_k[d_0^{-1}]$ is projective. Put $v_0=d_0^{-k}\prod_{1\le j<k}d_j$, so $q_{\rm all}v_0=1$ by (12). The action $\Lambda\otimes_{\mathbb F_2}L\to L$ has section
$$
 z\longmapsto \sum_{U\subseteq\{0,\ldots,k-1\}} q_U\otimes v_0(q_{U^c}z).
$$
Reindexing gives linearity and Cartan leaves only the full subset, since each proper subset of differentiations on $v_0$ occurs an even number of times. Consequently our cycle has a filling in degree two in the tensor product of the periodic exterior resolutions over $L$. Explicitly the first differential sends $e_i y$ to $q_i y$, and the degree-two images are $e_iq_i y$ and $e_iq_j y+e_jq_i y$. These are exactly the tensor relations. The section proves the filling assertion by splitting off a free resolution calculation, using only finite Laurent polynomials. Discard every filling coefficient monomial of exponent $<n$. Its differential has exponent $\le n$ by (12), whereas all the cycle terms have exponent at least $n+1$. What remains still fills, now over the original ideal. This proves injectivity.

**Killing the tensors.** For odd $m\ge3$ balance $\mathrm{Sq}^1\mathrm{Sq}^{m-1}\otimes v$. If $n\ge2$ the right operation is unstable. If $n=1$ it gives the internal square of $v$, a $\mathrm{Sq}^1$-image inside the ideal by (12). For $k>1$ decrease $2c$ by one and increase the doubled exponent of $d_1$ by one to get a preimage. For $k=1$ just decrease $2c$ by one. Balancing again gives zero.

If $m$ is even but not a power of two, use (15). The tensor is a cycle by instability. For $b\ge4$ project using even-cycle injectivity. Since $c\ge n+2$, either the monomial dies or it comes from the above-floor part for $p=n$, whose first allowed exponent is $n+2$. Under (14) this part with degrees halved is exactly $M_k(n')$, and the projected tensor comes from $\mathrm{Sq}^{m'}\otimes C_x(v)$. The transformed parameters still satisfy (15) with $b'=b/2$. Induction thus reduces to $m=2L$ with $L\ge3$ odd.

All coinvariants now have even total degree. After dividing degrees by two, the projected tensor is $\mathrm{Sq}^1\otimes\mathrm{Sq}^{L-1}[v]$. Its right factor is the class of the original $\mathrm{Sq}^{m-2}v$. For $n\ge3$ this vanishes by instability. For $n=2$, $k$ is even and the internal square dies by (13). For $n=k=1$ the halved module is $\Sigma D_1$ by (14) including the floor, and the right factor is $d_0^{2L-2}=\mathrm{Sq}^1d_0^{2L-3}$. This suffices since $(\mathrm{Sq}^1)^2=0$.

For $n=1$, $k\ge3$ odd, the root polynomial $P$ of §3 gives
$$
 \sum_j\mathrm{Sq}(d_j)(U+U^2)^{2^j}=P(U)P(U+1),\qquad
 \mathrm{Sq}(d_j)=d_j^2+\left(\sum_{i\le j}d_i\right)\left(\sum_{a>j}d_a\right)
$$
for $j<k$ in the second formula, by summing consecutive coefficient equations. Hence the operation one below the internal top gives $\sum_{j:b_j\ {\rm odd}}v^2d_0d_{j+1}/d_j^2$, writing $b_0=c$. At most one positive-index exponent in each term is odd. Thus only a floor term can survive, namely $d_0d_1 w^2$ when $v=d_0w$ at the floor. But
$$
 \mathrm{Sq}^2(d_0d_2w^2)=d_0d_1w^2+d_0^3d_2(\partial_{d_1}w)^2,
$$
and the error is $q_0(d_0^2d_1d_2(\partial_{d_1}w)^2)$. This is again a halved $\mathrm{Sq}^1$-image in coinvariants. Injectivity finishes the argument. This proves both conclusions of the obstruction uniformly. The tensor products here can all be taken in a fixed total degree. In particular the references to all primitives and all relations do not involve a choice of an infinite presentation in PA.

## 7. Last nonzero suspension

Let $z_i$ be the mod-two Hurewicz image of the adjoint in $QS^i$, in degree $d+i$. All these classes are primitive and annihilated. For $i>d$ the degree is strictly between $i$ and $2i$ and the homology is zero. If $z_0\ne0$, choose the greatest $e\le d$ with $z_e\ne0$. By §3
$$
 z_e=w^{*2},\qquad |w|=m-1,\qquad d+e=2m-2,
$$
where $m\ge2$ and $w$ is primitive and annihilated. At $e=0$ the root suspends nontrivially by §5.

For $e\ge2$ take a nonzero weight $2^l$ of $z_e$. Necessarily $l\ge1$. The functional on $M_l(e)$ dies on the next ideal, so it pairs at exponent $c=e$. Its lift from $z_{e-1}$ is annihilated. By (13) $e\equiv l\bmod2$ and every $b_j$ for $1\le j<l$ is odd. Now
$$
 m-1=2^{l-1}e+\sum_{1\le j<l}(2^{l-1}-2^{j-1})b_j
$$
is odd, from $j=1$ if $l>1$ and from $e$ if $l=1$. For $e=1$ we have $d$ odd. The leading weight of $z_0$ survives suspension by §3 and has the same lifting property from $M_l(0)$. Thus the identical calculation works. The odd-degree root at positive $e$ cannot be a square, so it suspends nontrivially too.

Set $n=e+1$. The next adjoint has zero Hurewicz image and supplies (10) and (11) with $x=w$. Since $\sigma_*w\ne0$ there is a detected monomial. Odd $m$ is impossible by §6 on every nonbottom weight, and on the bottom because $\mathrm{Sq}^m\in I^2$ and the tensor is a shift of $I/I^2$.

For $e\ge1$ all detected nonbottom summands would satisfy the lifted functional hypothesis from $w$, forcing $n=1$ by §6. Thus detection is on the bottom, $m=n$, $d=e=n-1$. Apply stable evaluation on a finite part of $QS^n$ containing the adjoint sphere map, the bottom sphere and a bounding chain for the Hurewicz cycle. The construction of §2 gives a stable map of this part to $S^n$, taking the bottom class to itself and the adjoint sphere map to the suspension of $f$. Thus it gives a map of cones with identity on the relative sphere. The bounding chain ensures the top relative class still injects on that finite cone. By (10) and naturality $H_1(f)=1$.

For $e=0$, $|w|$ is now odd. Its leading weight $2^k$, $k\ge1$, survives to the suspension and supplies (11) with the functional lifted from that leading weight. By §6, $k=1$ and $m=2^j$, $j\ge1$. Hence
$$
 d=2^{j+1}-2,\qquad \text{the leading weight of } z_0\text{ is }4 .
\tag{16}
$$

**The Hopf bound in the first case.** Here are details of the small input from $K$-theory, following [Adams–Atiyah, *K-theory and the Hopf invariant*](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/adamatiy.pdf). By the surjection at the edge of the suspension range choose a representative $S^{2n-1}\to S^n$. Its ordinary cone $Y$ has bottom square an odd multiple of the top, since $H_1=1$. Write $n=2h$. In complex reduced $K$-theory take a lift $x$ of the sphere generator and $y$ from the top sphere. They freely generate by exactness and Bott periodicity. The reduced diagonal factors through the top sphere into the $2n$-skeleton of $Y\wedge Y$, a bottom $S^{2n}$, by cellular approximation. Its degree is the ordinary square coefficient. Thus $x^2$ is the same odd multiple of $y$ by external Bott products. With $\psi^2x=2^h x+a y$ one has $a$ odd, since $\psi^2x\equiv x^2\bmod 2$. Write $\psi^3x=3^h x+c y$. Commuting these operations and using $\psi^l y=l^{2h}y$ gives
$$
 3^h(3^h-1)a=2^h(2^h-1)c .
$$
So $\nu_2(3^h-1)\ge h$. The valuation is one for odd $h$ and $2+\nu_2(h)$ for even $h$ by successive difference of squares. This leaves $h=1,2,4$.

For clarity here are arithmetic details of the periodicity input, following the finite-complex proof of [Hatcher, *Vector Bundles and K-Theory*, Chapter 2, fundamental product theorem](https://pi.math.cornell.edu/~hatcher/VBKT/VBpage.html). Use projections in finite trivial complex bundles over finite polyhedra, with semialgebraic maps and homotopies as in §11.5. Finite bundle charts give this model by embedding with a partition of unity. An orthogonal projection is obtained from an approximate self-adjoint matrix within $1/8$ by spectral projection above $1/2$. This allows finite approximations on charts and cylinders. Close projections have isomorphic image bundles by projection, so homotopies give isomorphisms by subdivision of the parameter. Complements in trivial bundles suffice for stabilization. Exactness of reduced $K$ for a pair follows by extending a stable trivialization over the cone. Indeed add complements to express a reduced difference as bundle minus trivial bundle, and a stable trivialization on the subspace then glues this bundle to the trivial one on the cone. Apply to consecutive cofibers for the longer sequence.

For a finite $X$ clutch a bundle over $X\times S^2$ by an automorphism $f(x,z)$ of a bundle $E$ over $X$ along the unit circle. The bundle on each hemisphere is pulled back from $X$ by homotopy invariance. Normalize $f(x,1)=1$. A change of the two trivializations gives up to homotopy a common conjugation, by contracting each hemisphere to the shared point $1$. Approximate uniformly by a Laurent polynomial $z^{-p}q(z)$, $p\ge0$, where $q=\sum_{j=0}^N a_j z^j$ has endomorphism coefficients over $X$. For this use polynomial approximation on the compact product, sandwiching matrices with the bundle projection. Invertibility has a positive margin by the minimum singular value. Approximate on a homotopy cylinder the same way, interpolating to its end approximations within the error margin.

Let $L_N(q)$ be the pencil on $(N+1)E$ with first $N$ outputs $v_i-zv_{i+1}$ for $0\le i<N$, and last output $\sum a_j v_{N-j}$. Triangular elimination identifies its clutching class with the sum of $q$ and $N$ identity clutches. Normalize a linear pencil $L$ on the left by $L(1)^{-1}$ to write $1+(z-1)A$. It is invertible on the unit circle precisely when the eigenvalues of $A$ avoid the line $\operatorname{Re}\lambda=1/2$. Let $E_{\rm in}$ be the generalized eigenspace bundle on the $>1/2$ side. The projection is continuous and semialgebraic. Factor the characteristic polynomial into the two monic factors across the gap and use their Bézout identity. The coefficients vary continuously by the elementary root estimate in §11.5. Deform $A$ to the identity on this summand and to zero on the other by straight lines, preserving the gap. The normalized pencils end at $z$ and $1$.

If $H_0$ denotes the line clutched by $z$, put $\beta=H_0-1$, so $\beta^2=0$ by the reduced diagonal on $S^2$. Undoing the twist by $z^p$ and subtracting the identity clutches gives the inverse product formula
$$
 [E,f]\longmapsto [E]+\big([E_{\rm in}]-p[E]\big)\beta
 \quad\text{in } K(X)[\beta]/(\beta^2).
$$
Increasing $N$ adds an identity diagonal block to a block triangular pencil. Passing to $L_{N+1}(zq)$ adds a $-z$ block, as seen in the last column after interchanging the last two rows. Scaling the off-diagonal blocks to zero preserves invertibility of these pencils, so the inside class respectively stays unchanged or increases by $[E]$. The formula is therefore independent of $N,p$. Homotopies and conjugations preserve the subbundle class, and the calculation respects sums. It inverts the product map in both directions, by the elimination above and by testing the clutches $1,z^{-1}$ which generate the displayed module over $K(X)$.

The restriction to $X\times\{1\}$ splits, also after suspension. Thus the pair sequence identifies its kernel with $\widetilde K(S^2\wedge X_+)$ and multiplication by $\beta$ gives periodicity, first with the disjoint basepoint, then for reduced groups by splitting off a chosen point. On spheres iterate, starting with $\widetilde K(S^0)=\mathbb Z$ and $\widetilde K(S^1)=0$ by connectedness of the complex general linear group. A line on $S^2$ of clutching degree $l$ has reduced class $l\beta$.

Finally define the Adams operations by the Newton polynomials in exterior powers. Pull back to successive projectivizations to split the bundles into lines. These pullbacks are injective by the projective bundle basis. For the latter, on $\mathbb CP^a$ the even cells give one free generator at each even filtration degree by the sphere calculation. Powers of the reduced tautological line give these generators. Indeed the leading product on cells is the ordinary cup product times the product of Bott generators, by cellular approximation of the diagonal with the product filtration. The ordinary degree-two class has top power of coefficient one up to sign, by intersecting coordinate hyperplanes. The fiber basis now gives the projective bundle formula by induction on base cells using the pair sequences in the two parities, since over a cell the bundle is trivial. Thus the operation identities reduce to line powers, giving additivity, multiplicativity, commutation and the indicated action on spheres. The degree-two Newton identity gives $\psi^2 x\equiv x^2\bmod 2$ also on differences. These arguments use finite matrices, finite covers, polynomial error bounds and number induction on finite cell filtrations.

## 8. Three homology-zero maps force weights at least eight

This is the special case of the [Kuhn lifting phenomenon](https://arxiv.org/abs/1403.7501) needed to use (16). I give the argument in the simplicial model because the general theorem involves substantially more structured spectra. The only algebras required in this part are ordinary simplicial algebras for the operad of §2 over $\mathbb F_2$.

**Reduction to finite spectra.** Write $Y_i=\bar H^{\wedge i}$, $Y_0=S$. Each $Y_i\to Y_{i-1}$ is zero on mod-two homology, by the cofiber sequence with last map $Y_{i-1}\to H\wedge Y_{i-1}$, split after smashing with $H$ by multiplication. If $f\in F^3$, choose a finite piece of $Y_3$ through which its lift factors. Its image lies in a finite piece of $Y_2$. Enlarge the latter piece to contain bounding chains for the images of a finite homology basis of the first piece. Do the same to choose the piece of $Y_1$, using the **enlarged** second piece as source. The map to $S$ already kills mod-two homology. The pieces use nonnegative cells by connectivity and §1. After a sufficiently large common suspension by $a\ge2$ we obtain maps of finite $(a-1)$-connected pointed spaces
$$
 X_3\longrightarrow X_2\longrightarrow X_1\longrightarrow X_0=S^a
$$
zero on reduced mod-two homology, with the given map represented through this composite after stabilization. The choice of finite pieces here includes any homotopies used in realizing the maps and the factorization. Put $A_i=\Omega^a C(X_i)$ with pointwise operations and fibrant replacements understood. These are grouplike. By §2 the composite on zero spaces carries a class from the first space to $h(f)$ in the last, and $A_0\simeq QS^0$.

**Bar constructions in vector spaces.** For a nonunital $T$-algebra $R$ set
$$
 P_b R=B(T_{\ge b},T,R),\qquad L R=B({\rm Id},T,R),\qquad b\ge1.
$$
The bars use the diagonal of $T_{\ge b}T^qR$ and $T^qR$, respectively. The identity functor is a right module by projection to arity one. The first construction has its outer nonunital algebra structure, the second is viewed as an algebra with higher products zero, denoted $\operatorname{triv}L R$. There are natural maps
$$
 P_1R\xrightarrow{\ \sim\ }R,\qquad
 0\longrightarrow P_2R\longrightarrow P_1R\xrightarrow{\rho}\operatorname{triv}L R\longrightarrow0.
\tag{17}
$$
The equivalence is the extra degeneracy on underlying vector spaces. The second sequence is degreewise exact by arity. All functors preserve weak equivalences by §2 and the diagonal comparison. In particular the surjection $\rho$ is a fibration of simplicial vector spaces, by the horn formulas for simplicial groups. The ordinary kernel maps by an equivalence to the pullback of paths from $\rho$ to zero, with pointwise operations. This follows either by the exact sequence of fibers or by lifting paths along the surjection. These comparisons are by algebra maps.

For the maps $X_i\to X_{i-1}$ we will use the natural isomorphism
$$
 \pi_j L I(\Omega^a C X_i)\cong \widetilde H_{j+a}(X_i;\mathbb F_2).
\tag{18}
$$
Here $\pi$ on a simplicial vector space is the homology of its normalized complex. To prove this take $A=\Omega^a C X_i$ and use $D(A;S^n)$ from §2. In bar degree $q$ the ideal in that space is by (2)
$$
 T(\widetilde{\mathbb F}_2 S^n\otimes T^q I(A)).
$$
Projection to the unary outer term gives a map of simplicial vector spaces
$$
 I D(A;S^n)\longrightarrow \widetilde{\mathbb F}_2 S^n\otimes L I(A).
$$
For the first face check that repeating the parameter and flattening an inner monomial of arity $>1$ gives zero under the unary projection. In checking the first face, an outer generator labeled by a reduced inner configuration is sent into the augmentation ideal, so an outer monomial of arity at least two cannot give a unary term. For an outer unary term with inner reduced monomial of arity $r$, a specified label occurs in $2^{r-1}$ subsets of its alternating expansion. A repeated label is counted once for each of its positions. This gives exactly the unary projection on the inner operation, as required for $B({\rm Id},T,-)$. For the other faces this is naturality of (2). The kernel has homology zero below $2n$. In each resolution degree the tensor of $r\ge2$ copies starts in homology degree $rn$ by shuffle, and taking homotopy orbits and the bar diagonal preserves this bound. Thus in degree $n+j$ with $n>j$ the comparison is an isomorphism.

To identify the left side, first $D(D(A;K);K')\simeq D(A;K'\wedge K)$ naturally. In the double bar commute diagonals with the free constructions. With the innermost resolution degree fixed, the outer bar is on a free object $C(K\wedge C^q A)$, and contracts to $C(K'\wedge K\wedge C^q A)$. This augmentation respects the remaining faces since repeating the two parameters together equals repeating them successively. More explicitly, for a change of free generators $U\to CV$ the map of contracted objects extends the map on $K'\wedge U$ obtained by attaching that same outer parameter to every new $V$ label. This rule composes by ordered substitution, including for the first face of the inner bar. Next $D(\Omega U;S^1)\to U$ by evaluation is an equivalence for a connected fibrant $\mathcal O$-algebra $U$. In resolution degree $q$ evaluate the parameter on the loops after the actions $C^q\Omega U\to\Omega U$ and extend by the free algebra map. These maps respect the faces since evaluation at a common parameter preserves all operations. After looping, the composite with the equivalence from the resolved $\Omega U$ of §2 is its augmentation, as is seen on the one-edge description. Connectedness finishes the comparison. Iterating through the $a$ loops is allowed since $\Omega^{a-1} C X_i$ and all the preceding targets are connected. The remaining free algebra bar then gives, for $n\ge a$,
$$
 D(A;S^n)\simeq C(\Sigma^{n-a}X_i).
$$
All the terms of weight $r\ge2$ here also start in homology degree $2n$ or higher. Taking $n>\max(j,a)$ proves (18). In particular this is a calculation at a **finite** suspension in each degree. The equivalence for $A_0$ with the grouplike model of §2 is a zigzag of $\mathcal O$-maps by the same suspension construction.

The variable number of loop removals in (18) can be implemented with just the zigzags
$$
 D(\Omega^i C X;S^s)
 \ \longleftarrow\ D(D(\Omega^i C X;S^1);S^{s-1})
 \ \longrightarrow\ D(\Omega^{i-1} C X;S^{s-1}),
 \qquad 1\le i\le a,\quad s=n-a+i.
$$
Use one fixed fibrant replacement of $CX$ for the loops. Each zigzag is natural in the finite-space map under consideration. The table of all the arrows has bounded bar nesting. In $C^r$ an entry is simply a finite tree with $r$ levels. Thus iteration here amounts to number induction on the induced maps on homology in the specified degree.

**Lifting.** For $R_i=I(A_i)$, (18) makes $L R_i\to L R_{i-1}$ zero on homology. Such a linear map is nullhomotopic in simplicial vector spaces. Split each normalized chain group into boundaries, homology representatives and a complement of cycles using the arithmetic linear algebra of §1. The inverse from boundaries to the previous complement gives the contraction off homology, hence a chain homotopy. The simplicial version follows by denormalization (equivalently use the Alexander–Whitney map on the simplicial cylinder). Since both targets of the linear homotopy have trivial higher operations, it is a homotopy of trivial algebras. Composing with $\rho$ in (17) supplies the nullhomotopy needed to map $P_1R_i$ to the path fiber over $P_1R_{i-1}$. Consequently each arrow factors through $P_2R_{i-1}\to R_{i-1}$ by a zigzag in which the backward arrows are weak equivalences. This statement needs only (17) and the path pullback, with all projections algebra maps. Writing $D_{i-1}$ for the path fiber in this paragraph, the lift is $R_i\leftarrow P_1R_i\to D_{i-1}\leftarrow P_2R_{i-1}$. Its composite with augmentation is the original map after the backward equivalences are inverted, by projection of the path fiber to $P_1R_{i-1}$.

There are compatible flattenings
$$
 P_b P_c R\longrightarrow P_{bc}R .
\tag{19}
$$
Work with the two bar directions still separate. In outer degree $p$ and inner degree $q$ the source is
$$
 T_{\ge b}T^p\big(T_{\ge c}T^qR\big).
$$
Flatten the first $p+2$ levels into one, preserving the $T^qR$ labels. This lands in $T_{\ge bc}T^qR$ since no intermediate arity is zero. All outer faces and degeneracies have the same flattened image. For the first inner face the operation is further ordered substitution in those labels, so associativity proves compatibility. For the remaining faces and degeneracies it is functoriality in the labels. Taking the diagonal gives (19) as an algebra map. In particular no functorial choice of the chain nullhomotopies of the three arrows is required. Write $\ell_i:R_i\to P_2R_{i-1}$ for the lifts in this notation. The required composite to the iterated bar is $P_2P_2(\ell_1)P_2(\ell_2)\ell_3$. Naturality of the augmentations and (19) factor the composite through $P_8 R_0\to R_0$, with the same convention for equivalences. Passing to homology inverts every backward arrow, so one does not need a simultaneous strict inverse of these diagrams.

**Truncating on the target.** Let $J$ be the free nonunital algebra on one degree-zero generator $u$, truncated by killing arities (weights) $\ge8$. The space $1+J$ of the unitalization, at constant term one, is a grouplike $\mathcal O$-space. To define its operations expand over subsets, using the restricted orders when some factors are units. This obeys substitution by the same subset expansion. On components the positive ideal is nilpotent. The map $C(S^0)\to1+J$ sending the letter to $1+u$ thus extends to $QS^0$ by applying $\Omega D(-;S^1)$ and using §2 on the grouplike target. This means a zigzag of $\mathcal O$-maps restricting to the specified map on the free object, by naturality of the common-parameter map to loops. Linearization and evaluation of $[1+y]-[1]$ at $y$ give an algebra map to $J$ from the augmentation ideal, again allowing that zigzag. On homology it takes exactly the positive weights through seven of §3. On the free algebra this follows immediately from (2) and the image of the generator. On the group completion the unital map sends $t$ to $1+u$, so localization forces the finite inverse expansion. But $P_8 J\to J$ is zero in each bar degree since every product has at least eight inputs of positive weight. By naturality the lift just constructed therefore has all these truncated weights zero. This contradicts (16).

In particular $f\notin F^3$ in the case $e=0$. All the diagrams in this proof have bounded nesting of the bars. A variable sphere degree in (18) changes a tuple size and the number of evaluations, without a new search oracle. In the lifting step the linear splittings can all be based on arithmetic membership in spans and images of explicitly given countable chain complexes.

## 9. The detector, the span, and the sentence in PA

We finish the calculation of the second alternative of (1) directly by exact sequences. Take $Y_s=\bar H^{\wedge s}$ as before. In the cofiber sequences
$$
 Y_{s+1}\longrightarrow Y_s\longrightarrow H\wedge Y_s
$$
put $C^{s,t}=\pi_{t-s}(H\wedge Y_s)$. The map from one $C$ to the next in fixed $t$ is the connecting map followed by the next unit. Only lengths through three are needed. Its complex is the normalized cobar complex on (6), with terms $(\bar A_*^{\otimes s})_t$, $\bar A_*=(A_*)_{>0}$, and differential the sum of the reduced coproducts.

For an explicit verification, in $\pi_* H^{\wedge(s+1)}$ use adjacent coordinate pairs to identify the group with $A_*^{\otimes s}$. Multiply classes on the adjacent pairs using ordinary mod-two cup multiplication on shared factors. The Künneth isomorphism with the shared copy of $H$ as homology coefficient proves this assertion by adjoining one factor at a time. Unit insertions are then the two end insertions of $1$ and the internal coproducts (6). Multiplications of adjacent factors are the counits. These identities use only associativity, the unit and naturality of ordinary cohomology products, and can also be checked by pairing with finite operation words. Replacing each of the last $s$ copies of $H$ by $\operatorname{cofib}(S\to H)$ gives $\Sigma^s H\wedge Y_s$. Each insertion of the unit in those positions is split on homotopy groups by multiplying with the leading $H$, also with other factors replaced. The resulting homotopy group is thus the quotient by the sum of the images of all cofaces except the first. In that quotient the successive connecting and unit map inserts the first unit, by the cofiber construction. This is equivalently the usual normalized complex. To see it, project in order of increasing $i$ to the kernels of the codegeneracies $s^i$ by $1-d^{i+1}s^i$. The cosimplicial identities preserve the earlier kernels and kill each $d^{i+1}$ image after the earlier projections have carried it into itself. The intersection of the kernels is exactly the positive tensor factors, and the full coface sum there is the reduced coproduct differential. On the quotient it is just the first coface. This verifies the comparison without using convergence of a resolution.

Here is the requisite two-column calculation. Give each binary factor $\xi_i^{2^a}$ weight $2i-1$, adding the weights of the distinct factors in the binary expansion of a monomial, and use the sum filtration on tensors. Multiplication by carrying can only lower weight. The coproduct preserves the filtration by (6), with the middle terms on each binary factor lowering weight by one. In fixed internal degree this filtration is finite. Its associated graded coalgebra is exterior on primitive binary factors. On taking cobar cohomology the first page is polynomial on $h_{i,a}$ of length one and internal degree $(2^i-1)2^a$, by the periodic exterior resolutions, now dualized. The next differential is the derivation
$$
 \partial h_{i,a}=\sum_{b=1}^{i-1} h_{i-b,a+b}h_{b,a}
$$
read directly from (6). Thus in length one only the $h_{1,a}$ survive, each an actual cycle. Indeed every other generator has nonzero differential and the internal degrees there are distinct. In length two and internal degree $2^{j+1}$ the only first-page possibilities are
$$
 h_{1,a}h_{k,a},\qquad k=j+1-a,\quad 0\le a\le j .
$$
The two valuations must agree and two odd factors $2^i-1,2^k-1$ can sum to a power of two only if one is one. For $k>1$ the differential contains $h_{1,a}^2h_{k-1,a+1}$, unique to this product. For $k=1$ we have the actual cycle $[\xi_1^{2^j}\mid\xi_1^{2^j}]$. The sole possible source of any incoming differential is $h_{1,j+1}$, itself an actual cycle. The length-two cohomology in that internal degree is therefore exactly one-dimensional with generator $h_j^2$, writing $h_j=h_{1,j}$. This calculation is on finite filtered vector spaces and can equivalently use successive leading terms and Gaussian elimination.

A positive stem element lifts uniquely in homotopy to $Y_1$ since $\pi_dH=\pi_{d+1}H=0$. Its image in $C^{1,d+1}$ is a cycle by exactness. In positive even stems this cycle is zero by the length-one result and $C^{0,d+1}=0$. Thus the element lifts to $Y_2$. Its image in $C^{2,d+2}$ is again a cycle. Changing the lift changes the cycle by precisely the boundaries from $C^{1,d+2}$, by the same exact sequence. The resulting additive cohomology class is zero exactly when a lift can be chosen to lift further to $Y_3$. In degree (16) this is the promised bit $K_j$ with kernel $F^3$, and §8 makes it one. This also verifies directly that the arithmetic test uses the usual Adams $h_j^2$ detection of the particular element. No positive-stem finiteness, infinitely convergent spectral sequence, or choice of representatives in all degrees is involved.

The stable Hopf bit is additive by attaching two cells, then pulling the operation back by the pinch on the attaching sphere. The two relative top classes both pull back to the same top class. The classes $\eta,\nu,\sigma$ come from the ordinary complex, quaternionic and octonionic Hopf maps. For instance the unit norm algebras give sphere bundles on $S^n$ by clutching via multiplication by a unit on $S^{n-1}$, $n=2,4,8$. The total sphere is $S^{2n-1}$ by the two disk charts of the Hopf map, and the Euler number is one up to orientation since evaluation of the clutching map on the unit is the identity. The Thom space is the cofiber of the sphere projection, so its bottom square detects the top. These are three fixed semialgebraic constructions. Subtract the indicated Hopf element, or any one element with $K_j=1$ in the given stem. The difference has detecting bit zero, hence Hurewicz image zero by (1). This proves the span assertion. It also proves the sphere case of Eccles's assertion in C, since in every positive stem of a positive sphere the Hurewicz class is a suspension of the level-zero one, and terminal-stage-zero classes disappear. The bottom class comes from degree one of the self-map and there are no lower positive classes.

**A universal arithmetic version.** Here are witness conventions that avoid even a negative test for being a boundary in an infinite complex. Represent $QS^0$ by $\Omega C(S^1)$ with the simplicial fibrant replacement, and stable sphere maps by finite simplicial representatives as in §1. The Hurewicz cycle is witnessed by the stabilized map into the corresponding loop model and the comparison along the successive equivalences of §2. An inverse at a given sphere map is witnessed by its finite preimage map and a finite homotopy after applying the comparison. Equivalently start with a finite map into $\Omega C(S^1)$ and record the forward comparisons and a stabilized sphere representative at a sufficiently high suspension. In fixed dimension the one-label inclusion compares in the increasing stable range. All such finite traces give the same homology and stable class.

For a positive-degree cycle in the zero component, **nonvanishing has a finite witness**. Supply a polynomial combination of the translated generators in (5) with a nonzero coefficient and a finite bounding chain for the difference of this expression and the given cycle. One need only supply the finitely many generators occurring in the expression. To make the basis choices canonical, in each indicated weight and degree take the ordered monomial-dual basis of $D_k$ using the normalized finite-group bars through the next degree. Lift by row reduction along restriction, or push forward preimages on $BV_k$ dually. Take the duals of monomials divisible by $d_0$ for the complement of the squares. Represent the translation to component zero by the inverse of the required particle loop. The free comparison to $\Omega C(S^1)$ is the common-parameter map, so the cycles and products in this witness are computed by finite shuffles and simplicial maps. The arguments of §§2–3 prove soundness and existence of the witness. One can also use an unspecified finite telescope stage and an explicit nonzero class there since the transition maps multiply by the non-zero-divisor $t$.

In (1) the positive even stem condition $f\in F^2$ is automatic as just proved. The Hopf bit is computed by the finite cone and cup products, or suspended cup-$i$ formulas. The test $f\in F^3$ has the finite witness of §1. Thus a violation consists of a positive-stem map, the finite nonvanishing witness and either failure of the degree and Hopf alternatives, or an $F^3$ witness in a permitted Kervaire degree. In the first disjunct exclude the permitted Kervaire degrees entirely. All integer checks and finite simplicial constructions can include their computation histories, making the combined refutation predicate primitive recursive. The assertion that there is no such tuple is $\Pi^0_1$.

All uses of countable diagrams, duals and homotopies in the proof have the arithmetic descriptions above. In particular the variable parameters $d,k,n$ do not index an iteration of comprehension. Inverse searches use finite homotopy witnesses, countable linear choices use membership in spans of finite chains, and the infinite-looking polynomial algebras and filtered arguments are presentations degree by degree or weight by weight. The proof therefore takes place in $\mathsf{ACA}_0$. Its first-order conservativity gives PA provability of the stated universal sentence. This proves the stable detection formulation of the main theorem. The following sections give a finite computation and the arithmetic comparison with the framed form. The additional upper cutoff at dimension 126 in a corollary of C would require a separate arithmetic treatment of Kervaire nonexistence if included as a target.

### A second calculation of the detector

Here is a direct check of nonvanishing in every degree in question, with a [finite replay of the dimension calculation](../scripts/check_curtis_detector.py) for $1\le j\le6$. It works on the **dual** of the cobar complex. In each fixed degree all the vector spaces are finite. The bar homology in length two is
$$
 \ker\left(I\otimes_A I\xrightarrow{\ \mu\ }I\right)
$$
since the length-three boundaries impose precisely the balancing relations and the remaining differential is multiplication.

For $a+b=n$, the only monomials pairing possibly nontrivially with $\mathrm{Sq}^a\mathrm{Sq}^b$ are $\xi_1^{n-3s}\xi_2^s$. By (6) each $\xi_2$ has to contribute $\xi_1^2\otimes\xi_1$ and no higher generator can occur. The pairing is
$$
 \binom{n-3s}{b-s}\bmod 2,\qquad 0\le s\le\lfloor n/3\rfloor ,
$$
with out-of-range entries zero. The columns with $b\le\lfloor n/3\rfloor$ have last nonzero entry a one at $s=b$. They therefore give the unique expansion of every such product in admissible pairs, including $b=0$ for a single square. If $n$ is a power of two and $a,b>0$, the first entry is zero, as is the first entry of every positive admissible pair. There is no single-square term.

Set $m=2^j$ and $n=2m$. Write $\mathrm{Sq}^m\mathrm{Sq}^m=\sum_{0<s\le n/3} c_s\mathrm{Sq}^{n-s}\mathrm{Sq}^s$ by these columns. Then
$$
 [\mathrm{Sq}^m\mid\mathrm{Sq}^m]
   +\sum_{0<s\le n/3} c_s[\mathrm{Sq}^{n-s}\mid\mathrm{Sq}^s]
$$
is a cycle. The cochain $[\xi_1^m\mid\xi_1^m]$ is closed by primitivity and evaluates to one, since $m>n/3$. This gives nonvanishing independently of the filtration calculation.

For the separate dimension check, write a balanced word with the divider anywhere between two positive letters. A relation on adjacent letters can be used as long as the word has at least three letters. Put the divider on the other side of the pair and use the expansion just proved. A replacement of an inadmissible pair either shortens the word or increases it lexicographically at fixed length and total degree. Stop at length two or when the entire word is admissible. In particular the kernel is spanned by combinations of **pairs**. The admissible words of length at least three have independent products in $A$, disjoint from the span of the pair products.

The script compares the two first reductions of each triple with both adjacent pairs inadmissible. The admissible triples cancel and the remaining rows are verified relations on the $n-1$ pairs. Any such list suffices for an upper bound. If its binary rank is $R$, the kernel dimension is at most $n-1-\lfloor n/3\rfloor-R$ since the product has rank $\lfloor n/3\rfloor$. At $n=4,8,16,32,64,128$ the ranks $R$ are respectively $1,4,9,20,41,84$, giving one in all six cases. The computation concerns the detector group. It gives no existence assertion about the corresponding framed manifolds.

## 10. A finite secondary operation computing the bit

There is also a way to calculate $K_j$ directly from the input sphere map. It avoids a search through witnesses of $F^3$. The following calculation is useful for comparing the bit to the framed quadratic form. It uses just the first two connecting maps from §9. In §§10–11 put $m=2^j$, $q=m-1$ and $d=2q$. Use reduced mod-two cohomology of spectra, and write $Z=\operatorname{cofib}(S\to H)=\Sigma\bar H$. In positive degrees restriction identifies $H^*Z$ with the positive Steenrod ideal $I$.

For any $P$ and any $a:S^{2m-1}\to P$ of zero mod-two Hurewicz image, take a relation
$$
 \sum_\ell A_\ell y_\ell=0\ \text{ in }H^{2m}P,\qquad
 |A_\ell|>0,\qquad 0< |y_\ell|=2m-|A_\ell|,
\tag{20}
$$
where the $A_\ell$ are stable operations. Each $y_\ell$ extends uniquely in the cone $C_a$. The sum of the indicated operations on these extensions is the top relative class times a bit, since it restricts to zero and the top relative class injects. Call this bit $\Phi(a)$. It is natural under maps of $P$ with the relation pulled back. All these statements follow by the cone exact sequence. They hold for suspended finite models.

Let $\widehat f:C_f\to H$ extend the unit. This exists and is unique up to homotopy relative to the bottom since $\pi_d H=\pi_{d+1}H=0$. The quotient
$$
 a_f:S^{2m-1}=C_f/S\longrightarrow Z
$$
is the suspension of the lift of $f$ to $\bar H$ by cone rotation. Thus $h(a_f)=0$ by §9. For a relation (20) on $Z$ write $b_\ell\in I$ for the operation corresponding to $y_\ell$. Then
$$
 \Phi(a_f)=\Big\langle \sum_\ell A_\ell\otimes b_\ell,\ \omega_2(f)\Big\rangle ,
\tag{21}
$$
where $\omega_2(f)$ is the length-two class of §9. A boundary pairs to zero because $\sum_\ell A_\ell b_\ell=0$.

To verify the formula, a lift of $a_f$ to $\bar H\wedge Z$ extends the unit map $Z\to H\wedge Z$ to a map $C_{a_f}\to H\wedge Z$. The map on quotients $S^{2m}\to Z\wedge Z$ is the suspended lift. These lifts are exactly the shifted lifts to $Y_2$ of §9. Let $B_\ell$ be the class on $H\wedge Z$ obtained by applying $y_\ell$ to the second factor and multiplying the two $H$ factors. Its restriction to $Z$ is $y_\ell$. The class $\sum_\ell A_\ell B_\ell$ lifts uniquely to $Z\wedge Z$ since restriction $H^*(H\wedge Z)\to H^*Z$ is onto in every degree by this same extension formula. Its value on the suspended lift is $\Phi(a_f)$ by the diagram of cones.

More explicitly, before quotienting take three copies $H_0,H_1,H_2$ of $H$ in that order, with $H_0$ the homology coefficient. On the adjacent-pair representative $u\otimes v$ of §9, applying $b_\ell$ to factor two and multiplying with factor one first evaluates $v$ to $\langle b_\ell,v\rangle\in\pi_0H$. If the degrees do not match the value is zero since $H$ has no other homotopy. The remaining evaluation gives $\langle A_\ell,u\rangle$. This is just associativity of multiplication on the shared copy $H_1$. Quotient the last two factors as in §9. The resulting pairing is (21).

In particular any tensor with product zero pairing to one with $[\xi_1^m\mid\xi_1^m]$ computes $K_j$. One can find such a tensor by finite row reduction since this cycle is not in the image of the reduced coproduct. For an entirely finite convention take $a>2m+2$ large enough to suspend the input to target $S^a$. Use
$$
 H[a]=\Sigma^{-a}\Sigma^\infty K_a^{(a+2m+2)},\qquad
 Z[a]=\operatorname{cofib}(S\to H[a]),
$$
where the superscript denotes skeleton. Their maps to $H,Z$ induce cohomology isomorphisms through $2m$ by §4 and the cellular exact sequence. The suspended fundamental cocycle extends over the two-cell cone by finite cochains, giving a map into $K_a$ already in the indicated skeleton. Its quotient gives $a_f$ at this stage. Apply (20) at $Z[a]$ to the restricted relation. All cohomology operations can be calculated on finite simplicial models by §4, so this gives a finite evaluation of the detecting bit as well as the existential test for its kernel. The weight proof and this calculation require no geometry of framed manifolds.

## 11. The framed Arf interpretation on finite representatives

This section gives a comparison for readers who want the quadratic form in the arithmetic assertion. Use the functional-square definition of the framed form from [Browder, §§1–3](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/browkerv.pdf). Its agreement with the older definition using surgery on smooth manifolds is Browder's Theorem 3.2. The argument below works with that cohomological form directly. It gives the elementwise comparison with (21) by a relative Thom class, without the classification of all secondary operations or of all Wu bordism groups. The relative construction is motivated by §§6–7 of the same paper.

### 11.1 The quadratic form

Use a framed regular fiber $M^{2q}$ for a stabilized representative of $f$, with normal frame given by the target coordinates. Write
$$
 \eta_M:S^{2q}\longrightarrow \Sigma^\infty M_+
$$
for the desuspended collapse of the tubular neighborhood using the frame. Projection to $S$ gives $f$, and its mod-two top homology class is the sum of the fundamental classes. The last fact follows from the local degree one of the collapse on each normal fiber. A finite representative convention and the filling used below are justified in §11.5.

To see the orientation in the duality convention explicitly, retain the footpoint as a second coordinate in the tube collapse
$$
 S^{2q+r}\longrightarrow T(\nu_M)\wedge M_+ .
$$
After the Thom isomorphism, pairing with a class on the second coordinate gives cap product with the fundamental class, by the diagonal and the local normal degree. Thus the adjoint from the shifted finite dual of $M_+$ to $T(\nu_M)$ induces a mod-two homology isomorphism by §11.5. The finite cone has zero localized integral homology at two by the coefficient sequence and finite generation, and hence vanishes there by bottom Hurewicz. Composing the first coordinate with the projection to $S^r$ given by the frame recovers the suspended $\eta_M$. This argument uses all components of the fiber and requires no simple connectivity.

Represent $x\in H^q(M)$ by $x:M_+\to K_q$ and set $a_x=(\Sigma^\infty x)\eta_M$. The group $H^{2q}K_q$ is spanned by positive operations on the fundamental class $u_q$ by §4, since the only possible product in that degree is $u_q^2=\mathrm{Sq}^q u_q$. Thus $a_x$ has zero mod-two Hurewicz image. Define $\psi(x)$ by $\mathrm{Sq}^{q+1}$ on the extension of $u_q$ over $C_{a_x}$ as in (20). This is well-defined since $\mathrm{Sq}^{q+1}u_q=0$ by instability.

In the degrees of (20) this definition is
$$
 \psi(x)=\Phi_{\mathrm{Sq}^m,\,\Sigma u_q}(\Sigma a_x),
 \qquad m=q+1 .
$$
Suspension of the cone gives the unshifted formula above. In particular the composite into $K_q$ uses the normal frame in $\eta_M$. This is the specialization of [Browder, p. 161 and the factorization on p. 167](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/browkerv.pdf#page=6) to a framed collapse. In the sphere source the entire group $H^q(M)$ lies in the domain of his functional square.

Here is a check of its polarization. The functional for $u_q$ is additive on stable maps into $K_q$ of zero Hurewicz image, by attaching two cells and pinching as for the Hopf bit. In the stable splitting of $K_q\times K_q$ into the two factors and their smash, the sum map has the two identity components and a remaining map $w:K_q\wedge K_q\to K_q$ in the stable category. The splitting follows by the two projections and the quotient by the wedge after suspension. On the bottom $S^q\wedge S^q$ this $w$ has functional one. Indeed in the additive bar of $K_q$ the first stage is $\Sigma K_q$ and the second relative stage is $\Sigma^2(K_q\wedge K_q)$. Its stable boundary is the twice-suspended remaining map, up to sign. The three faces of a bar triangle give the two projections and the sum map, and the degenerate edges remove the wedge. The fundamental class of $BK_q\simeq K_m$ has nonzero square, already on this second stage, since all later relative stages start at dimension at least $3m$. Its restriction to the first stage is $\Sigma u_q$ and has square zero there. The relative group in degree $2m$ has dimension one, detected on the bottom smash. Pulling back to the attachment of this bottom cell proves the claim about $w$. The relative class in that attachment injects since any stable sphere map in degree $2q$ to $K_q$ has zero Hurewicz image by the calculation above.

The composite of $\eta_M$ with the diagonal and $x\wedge y$ into $K_q\wedge K_q$ is determined in the bottom degree by its mod-two Hurewicz value $\langle xy,[M]\rangle$. This is the bottom Hurewicz isomorphism, with integral group $\mathbb Z/2$ by the bottom homology tensor product. Therefore
$$
 \psi(x+y)=\psi(x)+\psi(y)+\langle xy,[M]\rangle .
\tag{22}
$$
In particular the pairing is alternating, and duality gives nonsingularity.

### 11.2 A finite lift to a real Thom spectrum

Write $U$ for the mod-two Thom class of the stable universal real bundle, $MO$ for its Thom spectrum and $\chi$ for conjugation in the Steenrod algebra. Only a bounded range of a lift of $H$ into $MO$ is required. Here is its construction.

Use real Grassmannians with arbitrarily many unused coordinates and stabilize by adding a first trivial line. The rank-$r$ Thom spaces are shifted down by $r$. The mod-two cohomology in the stable range is $\mathbb F_2[w_1,w_2,\ldots]U$. To see the dimension bound use the Schubert cells for pivots $a_1<\cdots<a_r$, of dimensions $\sum_i(a_i-i)$. Characteristic disks can be obtained by choosing at pivot $a_j$ a vector $z_j$ in the closed unit ball of the lower nonpivot coordinates. Set $c_j=(1-\|z_j\|^2)^{1/2}$ and use the orthogonal matrix on these coordinates and the pivot
$$
 \begin{pmatrix}1-z_j z_j^t/(1+c_j)& z_j\\-z_j^t&c_j\end{pmatrix}.
$$
Multiply the matrices in increasing pivot order and apply to the pivot frame. On interiors, successive orthogonalization with positive pivots gives the inverse. A boundary pivot loses its last coordinate in the corresponding partial flag, so the boundary goes to lower cells. The frame over the whole disk gives the Thom attachment. The cell counts are the partition counts, stable in any fixed degree once rank and excess ambient dimension exceed that degree. The matching independent classes are given by restricting the $w_i$ to sums of lines on products of projective spaces, where they are elementary symmetric functions. This proves the assertion, including its finite truncations.

Under multiplication by direct sum, $H_*MO$ is polynomial on $b_i$, $i\ge1$, the images of the shifted Thom homology basis from the universal line. Indeed products pair dually with monomial symmetric functions on the line roots. Under the orientation $U:MO\to H$, the image of $b_{2^l-1}$ is $\xi_l$ modulo products for $l\ge1$. Pair with $q_{l-1}$ from §6. On the line, restriction of its Thom class by the zero section is $x$, and $q_{l-1}x=x^{2^l}$, so the pairing is one. Write $P$ for the quotient polynomial algebra killing the $b_{2^l-1}$. The coaction followed by this quotient in the second factor gives an isomorphism
$$
 H_*MO \longrightarrow A_*\otimes P .
$$
It is triangular on generators ordered by degree. The counit terms give the images in $P$ and under $U$ in $A_*$, and the mixed terms have smaller positive degrees in each factor. This is a comodule map by coassociativity, so dually the cohomology is free over $A$ with bottom generator $U$.

Take a finite bound $t>2m+4$, sufficiently above the top dimension of the finite spectrum $H[a]$ of §10. Use the cohomology generators through $t$ to map $MO$ to the finite sum of corresponding shifts of $H$, including $U$ as first coordinate. This is a homology isomorphism through $t$. Its cone has homotopy groups of exponent dividing four. Indeed $\pi_0 MO=\mathbb Z/2$ by the first integral Hurewicz calculation, since transport round a line-reversing loop identifies the two signs of the Thom generator. The unit and direct-sum product then give exponent two on all $\pi_i MO$. Concretely, smash any representative with a fiber inclusion and take direct sum with that trivial plane. This is precisely stabilization, and doubling that inclusion is null at some finite stage. The target has exponent two as well. A first nonzero homotopy group of this cone through $t$ would have nonzero quotient modulo two, contradicting the bottom Hurewicz calculation. Thus this comparison is an isomorphism on homotopy through $t-1$. Cell extension lifts the map $H[a]\to H$ in the first coordinate, zero in all others, to
$$
 e:H[a]\longrightarrow MO,\qquad e^*U=u ,
\tag{23}
$$
where $u$ is the class of the map $H[a]\to H$. Lift relative to the unit $S\to H[a]$ with prescribed value the fiber inclusion in $MO$. The positive coordinates on this inclusion are zero up to homotopy by degree. This uses the same relative cell argument, replacing the unit by its mapping cylinder if necessary.

One can already do the comparison through degree $t$ on a single finite shifted Thom space. Choose rank and unused coordinates greater than $t+2$. In the Schubert descriptions stabilization appends a pivot in the first coordinate, increasing the old pivots by one. The old cells form the corresponding shifted subcomplex. New pivot types have dimension after the Thom shift at least the smaller of the old rank plus one and the old excess ambient dimension plus one. Indeed omitting the first pivot adds at least one to each of the new rank's pivot displacements, and a pivot past the old ambient bound adds at least the old excess plus one. Thus this finite shifted Thom space already has the stable homology and homotopy groups through degree $t$, by cellular approximation. Use the finitely many cohomology coordinates of the comparison on this space. Its cone has homotopy of exponent dividing four through degree $t$ by the same stable calculation, which suffices in the bottom Hurewicz argument. The relative lifting problem has source dimension less than $t$, so the resulting lift uses only finite cells. If a further common suspension is needed to realize the lift as a map of spaces, stabilize the target bundle by precisely that many trivial coordinates.

All stable lifts in (23) are on a finite source. Thus $e$ and the bottom homotopy are realized at one finite rank $r$ and ambient dimension, increasing both if needed. Write $B$ for that Grassmannian and $T$ for its tautological Thom space shifted down by $r$. Use the homotopy extension property to keep the fiber map literal. Henceforth $e$ is taken into $T$. The calculation of $MO$ above can alternatively be made on the countable union of the finite cells. Compatible cohomology representatives use the cellular cochains, extending successive restrictions by a coboundary adjustment. In a fixed range all generators and comparison obstructions are calculated on finite parts. No infinite splitting map into an infinite product is needed.

### 11.3 A common relation in a relative Thom space

Let $v\in H^m(B)$ be given by $vU=\chi\mathrm{Sq}^m U$. Use the homotopy fiber $\widetilde B$ of a based classifying map $v:B\to K_m$, and write $T'$ for the corresponding pulled-back Thom object, with the same shift. Put $E=\operatorname{cofib}(T'\to T)$. Use the mapping cylinder of $\widetilde B\to B$ for relative cohomology. The universal nullhomotopy on $\widetilde B$ gives $g\in H^m(B,\widetilde B)$ with absolute image $v$. Concretely take the map to $K_m$ on the base, following its path to zero on the cylinder. On the cone of the fiber over the basepoint this class restricts to $\Sigma u_q$, by the evaluation $\Sigma\Omega K_m\to K_m$.

On $E$ one has the relation
$$
 \sum_{i=1}^m \chi\mathrm{Sq}^i\,y_i=0,\qquad
 y_i=(\mathrm{Sq}^{m-i}g)U.
\tag{24}
$$
The product here uses the relative Thom isomorphism. Including $i=0$, the sum is $g\cdot\chi\mathrm{Sq}^m U$. This is the Cartan formula for the inverse total square applied to the product of the total square of $g$ with $U$, in degree $2m$. The missing $i=0$ term is $g^2U=gvU$ by relative cup product. This proves (24).

There are two maps into $E$. Use $G:Z[a]\to E$ induced by the map of cofibers from (23), with the bottom $S$ mapping to the chosen fiber in $T'$ over the constant path. Also use
$$
 J:\Sigma^\infty\Sigma K_q\longrightarrow E
$$
from the cofiber of the augmentation $(\Omega K_m)_+\to S^0$ on the fiber of $\widetilde B\to B$. Here the bundle is trivial on the fiber and $\Omega K_m\simeq K_q$. These are maps of shifted Thom objects, so each normal suspension is accounted for in the shifts.

The pullbacks $G^*y_i$ correspond via §10 to operations $b_i'\in A^{2m-i}$. In particular $b_m'=\chi\mathrm{Sq}^m$ by restriction to $H[a]$ and (23). Thus the tensor of (24) pulled back along $G$ pairs to one with $[\xi_1^m\mid\xi_1^m]$. Only $i=m$ has matching degrees and $\chi\mathrm{Sq}^m$ pairs to one with $\xi_1^m$, since it differs from $\mathrm{Sq}^m$ by products and $\xi_1^m$ is primitive. By (21), naturality and the cohomology comparison for $Z[a]$, we have
$$
 \Phi_{(24)}(G a_f)=K_j(f),
\tag{25}
$$
using the finite version of $a_f$. On the other map $J^*y_i=\Sigma\mathrm{Sq}^{m-i}u_q$. To evaluate on $J\Sigma a_x$ take the extensions obtained by applying these operations to the extended $\Sigma u_q$. The identity $\sum_{i>0}\chi\mathrm{Sq}^i\mathrm{Sq}^{m-i}=\mathrm{Sq}^m$ gives
$$
 \Phi_{(24)}(J\Sigma a_x)=\psi(x).
\tag{26}
$$

### 11.4 Identifying the element and the Arf invariant

Use the finite extension $e\widehat f:C_f\to T$ with the bottom fiber fixed, at a common ordinary suspension. Its top disk gives a map of pairs into the Thom space and its fiber. Make it transverse near the zero section, keeping the boundary framing. Denote the inverse image by $W^{2q+1}$ with boundary $M$. In particular the normal bundle $\nu$ of $W$ is pulled back from $B$ by a map $b:W\to B$ constant on $M$. The given frame is the induced one on $M$. The map of pairs is the relative Thom collapse for these data up to homotopy of pairs, as detailed below.

Let $v_{\rm rel}\in H^m(W,M)$ be the pullback of $v$ relative to the constant map on the boundary. Its absolute image vanishes. Indeed for $x\in H^q(W,M)$ the identity
$$
 (\mathrm{Sq}^m x)U_\nu
   =\sum_{i=0}^m \mathrm{Sq}^i(x\cdot\chi\mathrm{Sq}^{m-i}U_\nu)
$$
follows by Cartan and conjugation, and the left side vanishes by instability. Evaluate on the relative Thom collapse of the top disk modulo its boundary. All the terms with $i>0$ vanish by naturality on the sphere, since the classes to which they are applied are relative classes. This gives $\langle x b^*v,[W,M]\rangle=0$ for all $x$, so $b^*v=0$ by duality.

For the lift $\widetilde b:W\to\widetilde B$ on finite representatives, make the basepoint a vertex of the triangulated Grassmannian. Approximate $b$ simplicially relative to the constant boundary. One can send all boundary vertices to this vertex since their stars map into its open star after sufficient subdivision. Along the resulting relative homotopy transport the pulled-back planes by a finite series of projections between planes at distance less than $1/2$, orthonormalizing each projection by its positive polar factor. Use uniform continuity for the mesh. These identifications are the identity on $M$. They give a homotopy of the bundle maps and hence of their Thom collapses, keeping the boundary comparison fixed.

Now represent $v$ by a normalized cocycle zero at the basepoint. For this simplicial $b$ choose a cochain $z$ on $W$ with $dz=b^*v$, which is possible by the absolute vanishing. There is a simplicial nullhomotopy to the zero cocycle. On $W\times\Delta^1$ extend $(z,0)$ from its two ends by any normalized cochain $Z$ and use $dZ$ as the representing cocycle. The path model of $\widetilde B$ therefore gives a lift on the finite domain. On $M\times\Delta^1$ the cocycle vanishes on the ends and its relative class corresponds under suspension to $[z|_M]$. Write $c:M\to\Omega K_m$ for the restricted lift and $c$ also for its class $[z|_M]\in H^q(M)$. The relative cochain equation then gives $\delta c=[b^*v]_{\rm rel}=v_{\rm rel}$. In this step $z$ is an absolute cochain, so the construction keeps the information carried by the boundary framing.

The same lift identifies the stable class in (25) up to orientation sign.
$$
 G a_f=\pm J\Sigma a_c .
\tag{27}
$$
Here is the cofiber verification. A map on the top disk into $T$ is capped by the cone on the chosen boundary map to $T'$ to give a sphere map to $E$. The constant-path boundary lift gives $G a_f$ by construction. The boundary lift using $c$ extends on the entire disk by the Thom collapse with the lifted classifying map on $W$. Its capped class is zero since it factors through the cone of the identity of $T'$. Subtract the capped classes. To verify the cancellation put both cones on the boundary of the same disk. Collapsing the disk is a homotopy equivalence to a wedge of two spheres. With consistent orientations the sphere made of the two cones alone maps to the two summands with degrees $1,-1$. This realizes the difference by the two cones glued along their common map to $T$. Both boundary maps factor through the framed boundary collapse to $M_+$ followed by the two maps to $(\Omega K_m)_+$, constant and $c$. In the cofiber of $(\Omega K_m)_+\to S^0$ their difference is exactly the suspension of the reduced $c$ composite with $\eta_M$. This gives (27) up to an immaterial orientation sign. Each side has zero mod-two Hurewicz image by §10 and §11.1, so (25)–(27) give $K_j(f)=\psi(c)$.

To finish, $L=\operatorname{im}(H^q(W)\to H^q(M))$ is a Lagrangian for the pairing in (22). In fact its annihilator is the kernel of $\delta:H^q(M)\to H^{q+1}(W,M)$ by the cup product boundary formula and duality. For $x\in H^q(W)$ one has
$$
 \psi(x|_M)=\langle x\,v_{\rm rel},[W,M]\rangle
           =\langle x|_M\,c,[M]\rangle.
\tag{28}
$$
Here are details because the relative class, including the boundary framing, is essential. Use the map of the Thom pair into $(K_q\wedge T,K_q\wedge S)$ given by the label $x:W\to K_q$ and the normal bundle map. Composing with collapse gives a map of the cone of $a_{x|_M}$ to $K_q\wedge T$ extending the fiber inclusion on $K_q$. The sphere map being coned off is the boundary collapse, so this follows by using the relative disk on the cone. The bottom class extends by $u_q U$. The class $\mathrm{Sq}^m(u_q U)$ has a unique relative lift since restriction to $K_q$ is split onto by multiplication by $U$, and $\mathrm{Sq}^m u_q=0$. This lift is the sum of the terms
$$
 (\mathrm{Sq}^{m-j}u_q)\,\mathrm{Sq}^j U,\qquad 1\le j\le m ,
$$
where each $\mathrm{Sq}^j U$ is lifted relative to the fiber. When evaluating on the sphere of the relative collapse, move each square from the first factor to its conjugate on the second. Indeed the other terms in the Cartan identity for $(\mathrm{Sq}^{m-j}u_q)\,\mathrm{Sq}^j U$ are positive operations on relative classes and pair to zero there. The second factor remaining in the sum is the relative lift of
$\sum_{j>0}\chi\mathrm{Sq}^{m-j}\mathrm{Sq}^j U=\chi\mathrm{Sq}^m U=vU$.
Thus the evaluation is the first expression on the right of (28), and $\delta c=v_{\rm rel}$ gives the second.

By (28) the quadratic form $\psi+\langle c\, -, [M]\rangle$ vanishes on a Lagrangian, so its Arf invariant is zero. In a symplectic basis $a_i,b_i$, the Arf value is $\sum_i\psi(a_i)\psi(b_i)$. This is basis independent, since the sum of $(-1)^{\psi(x)}$ over the space factors over the symplectic pairs, with factors $2(-1)^{\psi(a_i)\psi(b_i)}$. Adding the linear form paired with $c$ changes the Arf invariant by $\psi(c)$, by translating that sum. Consequently
$$
 \operatorname{Arf}\psi=\psi(c)=K_j(f).
\tag{29}
$$
This derivation applies also for $q=1,3,7$. For a direct check of the framing convention, take the product of two regular fibers of the same Hopf map of §9. In the normed-algebra formula $(x,y)\mapsto(2x\bar y,|x|^2-|y|^2)$ the fiber at the upper pole is a framed $S^q$. The derivative in the $y$ direction is $v\mapsto 2x\bar v$, invertible also for the octonions. The two tube collapses together represent the smash square of the Hopf map. For the cohomology generator pulled from the first factor of $S^q\times S^q$, the labeled collapse uses the degree-one map up to sign onto the first sphere and the ordinary Hopf collapse on the second, followed by the fundamental label $S^q\to K_q$. Its functional is one by the cone square of the Hopf map and naturality. Interchanging factors gives one on the second generator as well. Their pairing is one, so the Arf value is one. Equation (29) applies to all the framed representatives in these degrees, independently of this example.

### 11.5 Arithmetic details of the geometric argument

For clarity I give finite conventions for the regular fibers, the relative collapse and the duality used here. All sets and maps in the finite geometry can be given by semialgebraic graph formulas over the real algebraic numbers. Conditions on such formulas, including continuity, specified derivatives and their continuity, homotopy endpoints, fiber ranks, and transversality are checked by real closed field elimination. Every finite family of formulas, charts, triangulations and successful checks has a number code. No compactness assertion over arbitrary coded manifolds is being assumed.

**Algebraic calculations.** Here are details of the uniformity of these facts, compare [the finite-cell calculations for Smith–Toda, §4.2](Smith-Toda-ACA0-candidate.md) and [Coste, *An introduction to semialgebraic geometry*, Chapters 1–3](https://perso.univ-rennes1.fr/michel.coste/polyens/SAG.pdf#page=53). In one elimination step form the squarefree product $F$ of the nonconstant polynomials in the last variable, branching on degrees and zero pivots. For the list $g_i$ of input polynomials and their derivatives, count every sign pattern at the real roots of $F$ by taking the signatures of the trace forms
$$
 (u,v)\longmapsto\operatorname{Tr}\big(uv\prod g_i^{e_i}\big)
 \quad\text{in the algebra modulo }F,\qquad e_i\in\{0,1,2\}.
$$
A real factor contributes its sign and an irreducible quadratic contributes zero by direct calculation. The sign counts follow by inverting tensor powers of the three-point Vandermonde matrix. The first nonzero derivatives give adjacent interval signs. Include the signs at infinity. Branches and signatures are finite polynomial tests on the coefficients, so the step iterates on formulas. Real algebraic arithmetic uses isolating intervals and univariate root counts. Positive square roots and roots of odd-degree polynomials are obtained in this field by isolation, eliminating algebraic coefficients by a finite field norm. For the factorization fact, in a finite normal splitting field containing $\sqrt{-1}$, the fixed field of a Sylow two-subgroup has odd degree, hence is trivial by the primitive element argument and the odd-root property. The remaining Galois group is a two-group. Adjoining $\sqrt{-1}$ already gives square roots of every element by the elementary complex square-root formula, so no further nontrivial two-extension remains.

Semialgebraic choice follows by taking a point in the first nonempty interval or point component of a coordinate projection, then repeating. A bounded semialgebraic curve has a limit at an endpoint. For each coordinate of the graph over $t>0$ take a nonzero polynomial vanishing on it, obtained by multiplying the nonzero defining polynomials after elimination, since no open sign region can be part of the graph. Remove common powers of $t$. As $t$ tends to zero, bounded roots must lie in any prescribed neighborhoods of the finitely many roots at zero, by factorization and an estimate on the other terms. Each neighborhood test in $t$ is a finite union of intervals and points. This forces a single algebraic limit. Thus on a closed bounded domain a continuous semialgebraic function attains extrema and is uniformly continuous, by selecting hypothetical violating points or pairs for errors at scale $t$ and passing to this limit. The same argument gives a positive Lebesgue radius for a finite open cover. All required radii may be decreased to positive rationals. For polynomial approximation on cubes, the Bernstein average has total squared coordinate error at most $N/(4l)$ in $N$ variables at degree $l$ on the unit cube. A uniform modulus and the bound on the function give the approximation by separating the near and far terms. On a compact semialgebraic subset one can first extend approximately to a cube. Use a fine finite grid and nearby sample values at the grid vertices, assigning zero far from the set, and interpolate on the grid. Compact estimates prove any required precision on the set.

**Finite triangulations.** The simultaneous triangulation used here has the following inductive proof. For a compact semialgebraic set with a finite family of semialgebraic subsets make a generic rational linear change so that each nonconstant defining polynomial has constant nonzero leading coefficient in the vertical variable. Avoid the zeros of the finitely many top forms. Use a containing box and include its two vertical endpoint functions as roots. Over the base of the box partition by the list of multiplicities of the ordered distinct real roots of the product, and by the signs of individual polynomials on the roots and intervening strips. These are finite semialgebraic tests. Triangulate the base compatibly by induction, so each open simplex has a fixed list. The real roots vary continuously there. Indeed small perturbations conserve the number of complex roots with multiplicities in disjoint neighborhoods of the old roots. This follows by selecting any alleged counterexamples at distance $<t$ and taking limits of all the roots, bounded by the monic root bound, then comparing factorizations. Constancy of real multiplicities gives the assertion. On the closure of an open simplex in base simplex coordinates each root extends continuously. At a boundary point all limits belong to a finite set by monicity, and the intersection of the open simplex with a small ball is convex, forcing a single limit by continuity. On each open face an extended root coincides with one fixed root there by connectedness. These arguments only need interval connectedness for semialgebraic functions.

Build upwards by base dimension, triangulating graphs first, then closed regions between adjacent graphs. A closed graph is a copy of the closed simplex, so cone off its already triangulated boundary. For a region with coincident endpoints on some boundary faces, model it by $|s|\le h(x)$ over the simplex. Here $h$ is piecewise linear on the barycentric subdivision with value zero at centers of the coincident faces and one at all other face centers. Its zero set is exactly the coincident subcomplex. Rescale each vertical interval linearly to the interval between the two extended roots, collapsing only where both intervals are points. This is a semialgebraic homeomorphism, by continuity at width zero and compactness. The model is a cone from the center at height zero onto its boundary. Indeed $h$ starts at one and varies linearly on each base ray to the boundary. Cone off the triangulation already made on both graphs and the regions over their proper faces, including any additional roots on those faces. This permits new roots there without imposing any gluing condition on the vertical rescalings. The construction gives a finite triangulation respecting the prescribed signs. Closed subsets in the list are subcomplexes.

Consequently compact semialgebraic pairs, including disk and sphere bundles, are finite pairs in the sense of §1. Quotients can use mapping cones, or embed a compact space with a closed subset collapsed by multiplying the coordinates and an extra constant coordinate by the distance to the subset. Continuous semialgebraic maps and homotopies have finite simplicial representatives by sufficiently fine vertex-star approximation, with the carrier straight-line homotopy. For diagrams use cylinders to record those homotopies and collars for fixed boundary maps. Conversely realizations of finite simplicial diagrams use semialgebraic data. For finite simplicial sets with repeated or identified faces, the polyhedral model can be made inductively. Start with the vertices, and at each nondegenerate simplex approximate the map from its boundary sphere into the model already made. The face-poset mapping cylinder is applied to that simplicial map **of complexes**, and its source end is then coned off. Replacing an attaching map by a homotopic map in this construction uses the homotopy on a collar. Thus no incidence between identified faces is lost. The classifying maps to $K_m$ and their nullhomotopies can simply use finite cocycles and cochains on such models. For the pullback $\widetilde B$ use the simplicial based path fibration of $K_m$ over the chosen cocycle on the triangulated base. It has finitely many simplices in each degree. The bundle and the cylinder constructions restrict to finite parts, with Thom cells obtained by trivializing over each simplex. Such a trivialization is given by projecting a frame successively along the radial contraction in sufficiently small steps and orthonormalizing. The universal nullhomotopy is path evaluation. Thus the relative class and both maps of §11.3 are defined on compatible finite diagrams.

**Regular representatives.** Use maps into the one-point compactification of $\mathbb R^r$ sending the basepoint to infinity, semialgebraic, $C^2$ near the inverse image of zero and transverse there. Suspension adds ordinary normal coordinates near that inverse image. Every input has such a representative after homotopy. The following construction works for this assertion and also for the disk map into the Thom space in §11.4. In the latter case first put the given regular sphere map, into the chosen fiber, on a full product collar of the boundary. Existence of the disk map with this boundary follows from the finite extension and the chosen bottom homotopy in (23). All suspensions can be increased together.

Near the zero section use coordinates $(P,z)$ with $P$ an orthogonal projection of rank $r$ and $Pz=z$. Approximate these functions by polynomials in ambient source coordinates near the inverse image of zero. Restore the constraint by taking the spectral projection of the symmetric part above $1/2$ and projecting the vector onto it. This operation is smooth there. For instance the projection is $(1+A(A^2)^{-1/2})/2$ for the symmetric part shifted by $-1/2$ to give $A$. The positive definite square root is semialgebraic and smooth by differentiating its square, since the map $Y\mapsto RY+YR$ is invertible for $R>0$. Interpolate the approximation before projection, keeping the old map outside a slightly larger neighborhood and on a smaller fixed collar. The transition in the collar uses a $C^2$ cutoff in its depth, where the original map is already regular near the zeros. Away from the collar use a continuous cutoff by the old vector norm, equal to one throughout a small norm range. All transitions away from that range stay free of zeros by choosing the approximation error small enough. The interpolation gives a homotopy of pairs. For a sphere target the projection can be taken constant.

Perturb the resulting vector near zero by $\beta(y)P(y)u$, $y$ a source point and $u$ a small constant ambient vector. Take $\beta$ positive near all possible zeros away from the fixed collar, zero on that collar and off the coordinate neighborhood. Use $C^2$ cutoffs near the zeros. At a zero the joint derivative onto the fiber is surjective by the parameter if $\beta>0$, and by the collar if $\beta=0$. Hence the joint zero set is a semialgebraic manifold there. The implicit function argument over the algebraic field follows from the ordinary derivative estimate. Normalize an invertible derivative to the identity, use the one-variable mean value estimate on line segments to bound the error Lipschitz constant by $1/2$ on a small ball, and minimize the squared distance of the image to a nearby desired value. The minimizer is interior, and invertibility forces distance zero. This also gives a continuous local inverse with the usual derivative by the difference formula. The mean value estimate uses the extrema argument above.

The critical values of the projection of this joint zero set to $u$ have empty interior. Otherwise choose a semialgebraic section of critical points on an open ball. On a smaller open ball the section is $C^1$. In fact each coordinate satisfies a polynomial equation as in the curve argument. Take a squarefree equation over the rational function field of the parameters and avoid the zeros of denominators, leading coefficients and discriminants. The ordered real roots are smooth locally, and one branch for each coordinate holds on a still smaller open ball by the finite sign decomposition. Differentiating the section contradicts criticality. This proves existence of an arbitrarily small regular algebraic parameter, which may be found by search. Regularity of that projection is exactly surjectivity of the source derivative onto the fiber at zeros by the joint derivative calculation. The product collar already has the required regularity. This proves the relative transversality assertion.

**Collapse and duality.** For a regular map the inverse image $W$ has normal quotient identified by the derivative with the pulled-back plane bundle. In local charts choose the orthogonal right inverse of that derivative to send small plane vectors to ambient displacements. This gives a tubular map by addition in the disk interior, and by radial normalization in a sphere. On a product collar use the sphere formula in each slice. These formulas can be interpolated on a smaller collar using the corresponding scale for the displacement so their first normal derivatives agree on the zero section. They are local diffeomorphisms there by the inverse function calculation. One common positive radius works by compactness. For example, a failure of injectivity arbitrarily close to the zero section gives algebraic selections limiting to the same zero and contradicts local injectivity there.

In tube coordinates $(x,w)$ the planes are close to $P(x)$, and the vector is $w+o(\|w\|)$ in the ambient coordinates, uniformly on a sufficiently small tube. This follows by the derivative estimate and compactness. Interpolate to $(P(x),w)$ with the same projection correction as above, tapering the homotopy to zero in the outer part of the tube. The error relative to $\|w\|$ can be made less than $1/2$, so no additional zeros occur. Outside the inner tube the image avoids a sufficiently small disk around the zero section. Now shrink the target by a fiberwise degree-one collapse sending the complement of that disk to infinity. Explicitly $z\mapsto z/(1-\|z\|/\epsilon)$ inside the radius $\epsilon$ and infinity outside is homotopic to the identity by varying $1/\epsilon$ from zero. This is exactly a Thom collapse in the tube, with the prescribed boundary collapse, up to radial coordinate choice. The whole procedure is a homotopy of pairs. This proves the claims used to pass from the disk map to (27) and (28), also when the fiber is empty.

For mod-two duality use the simultaneous triangulation of $(W,M)$ and local homology. A chart gives the local groups of a ball or half-ball, by excising outside smaller chart balls. These local comparisons use finite triangulations and excision, or finite semialgebraic singular chains with simplex subdivision, which give the same groups by the star approximation above. At the center of a simplex of dimension $i$ this says its link has the reduced homology of the sphere of dimension $\dim W-i-1$ for an interior simplex. For a boundary simplex the link is acyclic and its boundary link has the sphere homology one dimension lower. Include the empty link in degree $-1$. Thus each barycentric dual block, modulo its boundary of proper cofaces and its part on $M$, has just one relative generator in degree $\dim W-i$. Indeed it is a cone on the subdivided link, relative also to the cone on the boundary link when appropriate. Filter relative chains by adjoining these blocks in decreasing simplex dimension. The generator is represented by the sum of maximal flags starting at the simplex. Its boundary modulo $M$ is the sum for immediate cofaces, since all internal faces occur twice. The resulting single row of relative groups is the simplicial cochain complex of $W$ in reversed degree. This comparison is cap product with the mod-two fundamental chain. One can check it by the diagonal chain on each simplex summing its faces tensored with the dual blocks inside that simplex. Incidences cancel in pairs and the diagonal agrees with the ordinary diagonal by chain contraction on a simplex. This gives $H^iW\cong H_{\dim W-i}(W,M)$, and the other relative duality by transpose. The same proof without boundary applies to $M$. Evaluation on a Thom collapse uses this fundamental chain, since the local normal degree is one.

**Resulting arithmetic statement.** One may now include a regular representative and its stable comparison in the finite data. Compute the quadratic form of §11.1 by cochains on the triangulation and by the cone operations of §4. A symplectic basis and its Arf value are finite linear algebra. These procedures can all use calculation histories, with the preceding arguments proving their totality. In every degree $2^{j+1}-2$ equation (29) proves that every such choice gives the same Arf value, and §9 gives additivity and the kernel test. Thus one can replace the second alternative of (1) by this framed Arf value being one, with the same degree restriction. A violation still has a finite witness, now including the geometric calculation if that convention is used. The argument proves the framed-form version as well as the detection version in $\mathsf{ACA}_0$ and hence their first-order consequences in PA. It needs no general classification of smooth framed bordisms.
