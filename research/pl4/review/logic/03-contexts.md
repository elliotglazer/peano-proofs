# Arbitrarily long pasted diagrams

## LG-11. Tests on the fixed presentations

Read `cloud-cap.tex` 22–150, 513–611 and 885–1006 with `cloud-calc.tex` 159–247, 1163–1192, 1354–1457. The local cap, balance and product equivalences themselves are the geometric and algebraic inputs here. The test is whether applying them in unbounded contexts needs a variable-length family of successive table choices.

For every coded closed exterior $B$, retain its directed presentation $A=\mathcal C(B)$ from `cl:exterior`. The category, the cut comparisons, and the operations on the free disk generators are specified on the fixed families of LG-04 through LG-09. For a single vertex $v$ with incoming boundaries $B_i$ and outgoing boundary $B$, the kernel is
$$
 K_v(x_1,\ldots,x_m;z)
    =v\big(A_1(x_1,-),\ldots,A_m(x_m,-)\big)(z).
$$
Here $m=2$ for a binary paste, $m=1$ for a self-paste or transport, and a product cap can be treated as the leaf $m=0$. Disjoint union uses the tensor with the corresponding labels. The variables $x_i$ are contravariant, since a morphism into $x_i$ acts by precomposition on the representable. The output $z$ is covariant. If one suppresses the angular data on an intermediate closed boundary this description could miss loops. The test uses the full lifted presentation there.

At a joining face the two occurrences of the interior variable have opposite variance by reflection. The paste coend with shift $s_p$ is a bar. The equivalence with module composition uses the comparison on the entire boundary, including the band actions at the edges. On representables the balance can be computed by inserting the identity bar in the index, transporting through its Hom by the mate, and augmenting at either end. The two triangles give the same module comparison. These are natural on the input variables before contraction. The shifts in that calculation are $-s_{p'}$ and $s_{p'}-s_p$ for the mate conversion leaving $-s_p$, canceled by $s_p$ in the paste formula. With separate edges, twice the quantum degree can always be used for indexing. A self-paste uses the two occurrences in one functor or the same calculation with a joining cylinder at the two disjoint patches.

An actual incoming covariant module $L$ has a bar of representables $L(x)\otimes A(x,-)$ integrated over $x$. The augmentation at an argument contracts by its identity. Inserting this simultaneously in all inputs gives the bar of the $K_v$ against the incoming modules. Every local construction involved uses tensor and direct-sum bar words, including the boundary cut change by its representing kernel. Thus the incoming expressions can be interchanged with those bars. There is no Hom into the product space of all transformations as a chain group. Maps of kernels can be presented after free resolution on the product of the incident categories as in LG-06(3). For choices, test the construction with the free input labels, including the outer actions, the chosen resolutions, inverse comparisons, and their homotopies. The equations are numerical on a specified family. A different geometric code at one vertex does not prescribe a new choice at another vertex. Hence the fixed local table format of `cl:finite` is available before any choice of a large pasted expression.

I tested a long sequence of unary self-identifications of disconnected patches, interspersed with transports and binary pastes with a second tree. Treating a self-identification as a unary operation is important. There is no feedback equation solving for the output of a whole tree. A cycle in the *geometry* of a glued complex is handled by a local coend over the paired arguments. All embeddings, collar charts and the test that a pair of patches is disjoint are numerical. If a self-identification is instead replaced by a joining cylinder, that is one of the local comparisons. In either description the expression under test is a tree. A finite list with shared intermediate terms can first be expanded by copying those terms.

## LG-12. One bar for the whole context

For a tree $P$ and prescribed exterior label $z$ a homogeneous summand is described by the following finite record.

* At each internal edge $e$ choose $s_e\ge0$ and the objects $a_{e,0},\ldots,a_{e,s_e}$ of its boundary category. Insert the ordered arrows $a_{e,i-1}\to a_{e,i}$ and a suspension $[s_e]$ in the tensor direction for that edge.
* At each vertex take a vector in $K_v$ with the objects $a_{e,s_e}$ at its incoming edges and $a_{e,0}$ at its outgoing edge, or $z$ at the root. For bases take single basis terms and extend by finite linear combinations.
* Fix the order of the edges and tensor factors and insert the signed bar and internal differentials. The left and right actions on a shared vertex belonging to distinct incident edges commute with the graded interchange sign. Accordingly applying two differential terms on different directions cancels against applying them in reverse order. On one edge the adjacent faces satisfy the usual bar relations and the internal differential has the sign from its shift. These tests are finite term by term.

The number of edges, individual lengths, degrees of arrows and list of chosen objects are all unrestricted numbers of the model with the indicated domain tests. The set of all records at all degrees and their differentials is a table described using only the fixed local data. There is no table of bases of the cohomology of previous paste results in this definition. To group a subtree, collect precisely its summands and internal edge words, carrying the exterior action at its output. This gives literally the same numerical list of tensor entries, up to the fixed tensor permutation. The shuffle and contraction comparisons of LG-06 cover presentations using a joint simplicial direction. An induction asserting equality of the reindexed finite expressions on each word suffices.

Consider a supplied local equivalence of strict modules in this context. At total uncontracted bar length $l=\sum_e s_e$ the associated graded map is a direct sum over the choices of objects and lengths of tensor maps of coefficient complexes. Over the field a pointwise quasi-isomorphism of given complexes has a homotopy inverse by splitting its cone. For a list of such maps choose these splittings simultaneously on the indicated source and target tables. The tensor of the inverses is a homotopy inverse on the layer. Indeed the homotopy for the tensor of endomorphisms $g_i$ homotopic to $1$ is the sum, with the graded tensor signs, of the terms with all preceding $g_j$, the homotopy at $i$ and identities later. The boundary telescopes to the difference from the identity. This formula is numerical for an internally finite list. It need not respect edge actions, since those occur only in the lower layers. The direct sum of the pointwise homotopies has finite support per input. In the cone of the entire comparison, cancel a cycle's top nonzero layer, subtract the differential of its finite lift there and descend. The maximum length decreases. This uses no bound uniform over all cycles, and no convergence of a product totalization.

In particular it is enough to treat a local comparison as a span of strict maps after resolving the modules. A given zigzag of pointwise equivalences can also use common semi-free replacements of all its vertices and lifts of its arrows, using the comparison at each end and its cone. Each such lifting is independent once the replacements are fixed. Backward arrows can be inverted on those replacements by the acyclic semi-free cone. Compose the resulting strict maps using finite vectors. For several replacements at once one may use one intermediate tree with the corresponding resolving modules and take the two maps from it. No selection of a homotopy inverse for a *successive total paste* has entered.

## LG-13. An unchanged combinatorial context can have changed markings

Checked `assembly.tex` 14–78, 80–123, 138–178, 250–265 together with `cloud-cap.tex` 22–35, 96–100, 103–150, 547–587, 888–1006.

This was my principal concern about the last paragraph of `cl:finite`. Change a bottom piece of a long tree by a comparison with a boundary identification $f$. For each later attaching patch $S$ the new patch is $f(S)$ with its image charts. On a common seam a later identification $g$ becomes $f_2 g f_1^{-1}$ if both sides change. The resulting boundary identification is obtained by gluing the restrictions on the remaining parts. This can change the markings even at the last vertex. An argument applying the exact same fixed kernel to the two changed presentations without transporting its arguments would not suffice.

First carry all such maps forward on the **numerical markings**. This only uses composition, subdivision, restriction and gluing of finite PL maps. At any internal edge there is a single prescribed $f_e$ on the old and new exterior used by both incident vertices. In the raw model `cl:exterior` an oriented PL change of a closed exterior sends the final exterior, its lifts and the maps in its simplices by that change, leaving its inputs and all disk factors untouched. All substitutions and face operations commute with this relabeling. This allows use of the transported generating model in the comparison. On it the edge words can simply be reindexed. The altered one-vertex kernel with its incoming and outgoing labels thus reindexed compares with the old one by the indicated naturality, including balance. Resolutions chosen independently of relabelings need only be compared up to module equivalence.

Here is a second argument that does not require strict equality of the models. Write $A,A'$ for the old and new boundary categories and $f:A\to A'$ for the indicated equivalence on them. Its graph kernels in the two directions are
$$
      P(x,z')=A'(fx,z'),\qquad Q(x',x)=A'(x',fx).
$$
These mean the represented kernels up to the given comparisons if resolutions are in use. In a derived coend we have
$$
      \int^{x\in A} Q(x',x)\otimes P(x,z')\ \simeq\ A'(x',z').
$$
The map is composition. For $x'$ in the image use full faithfulness on that variable and the represented contraction. The general case follows by the equivalence or the generator test. Insert this resolution of the diagonal at each changed edge of the new tree. A covariant lower kernel $L'$ now contracts against $Q$ over $A'$ to give $L'(fx)$. The contravariant upper kernel $U'$ contracts against $P$ over $A'$ to give $U'(fx)$. Thus both incident actions have been pulled back along the **same** $f$. In particular the use of $Q$ on the lower side does not push the lower action in the opposite direction. Interchanging the unused bars is the independent-direction calculation. These insertions may be made simultaneously using the edge list. On a whole tree the comparison with an inserted diagonal is tested as in LG-12, retaining the other bar directions and then filtering by their total lengths.

At every remaining vertex one now needs the equivalence of its two kernels in the old variables. This is a single-paste naturality assertion with the given PL map at each incident end. It can be verified with incident variables left free. It does not use the preceding subtree comparison as an input. On the common identified three-face the two restricted maps agree by the conjugation rule for $g$. The band adjunction, identity-bar comparison, and the angle restriction on that face are transported together. At a product vertex a map of its base acts on both ends and the side. Altering one end independently would not be valid. At the root an oriented PL map preserves the empty link and the trivial lift, so this same comparison applies at the selected exterior argument.

All these graph equivalences, resolutions and local vertex comparisons form independent requests on geometrically given data after the local cap construction. Alternatively fix them for the individual indices via the indicated cone calculations. Apply LG-12 to the simultaneous bar over the old variables. This proves preservation under the change in its entire marked context. In particular the long propagation of later markings does not require a table recording one fresh homotopy for each larger surrounding context.


## LG-14. Predicate propagated by number induction

Checked `cloud-cap.tex` 986–1006, `assembly.tex` 113–123, 267–321, 366–432 and `end.tex` 1–52. I take as inputs the construction of the finite lists of geometric changes, the two-class conclusion at `cl:detect` and the finite verification predicates on the completed triangulation.

On the simultaneous complex $C=C(P,e)$ use the one formula
$$
 \exists u\in C^{0,0}\ \Big(
 du=0\ \land\ \neg\exists b\in C^{-1,0}\ (db=u)\
 \land\ \forall v\in C^{0,0}\ \big(dv=0\Rightarrow
 \exists c\in k\ \exists w\in C^{-1,0}\ (v-cu=dw)\big)\Big).
$$
All variables are number indices or finite lists with the indicated conditions. The negative boundary test is permissible here. It consults the entire **fixed** differential table by number quantification, and no next differential table is recursively being defined from this answer. This contrasts with the failed operation in LG-02.

At the four-ball the product formula on the empty disk with trivial lift gives $k$ in $(0,0)$, for either transported orientation. At a puncture with two independent classes in this bidegree the formula is false. One elementary comparison, in the context of LG-13, preserves this assertion at the empty trivially lifted exterior. Lists of elementary changes, including the ones obtained from the block and subdivision rules, are finite numerical lists. Apply induction on such a list to the truth of this one formula at its entries. While producing a list one can compose all later markings geometrically as numerical data. There is no need to deduce or produce a single composite of the functor comparisons along that list.

For a closed connected oriented triangulation choose the least coded facet for the puncture test. Two adjacent choices are compared by the two collar additions in `pl:hole`. Induction on a facet adjacency path proves independence. On a move support use a facet outside for the omitted terminal block, applying independence at both ends. The old and new interior pieces are compared as ball caps on their common boundary. The chosen test is therefore also preserved by one move and by relabelings. For the putative arbitrary trace from the completed example, numerical induction on the trace gives failure of the formula at every entry. The specified final sphere has the opposite answer. This is a contradiction also when all endpoints, supports, presentations, and the trace length belong to a nonstandard model. Since the statement negated in the model is a number sentence, LG-01 is the only model extension used in this argument.

### Result

I found no need for a strengthened table-choice principle at the interfaces checked. LG-09 and LG-13 are the two places where I would insist on keeping the explicit order of construction if compressing the proof. The conclusion here concerns the arithmetic of assembling the specified comparisons and using them in unbounded contexts. It is not an independent derivation of the geometric comparison or the two-class input.

