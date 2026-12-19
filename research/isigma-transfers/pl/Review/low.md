# Low-dimensional recognition, signed incidence matrices and witness sizes

This review checks [the low-dimensional manuscript](../low.tex) and [its mathematical sections](../L.tex). It also gives a shorter loop bound obtained by re-rooting the two trees and explicit numerical bounds on the complete certificates. Those additional bounds are proved here separately. They are unnecessary for the recognition theorem.

## PL.RL1. Claim, inputs and versions

For $d\in\{0,1,2\}$ and all numerical inputs $K$, let $S_d$ include purity and the indicated incidence test. In dimension zero require two vertices, in dimension one a connected cycle, and in dimension two a connected edge graph, cyclic vertex links and Euler characteristic two. The claim in L, Theorem 1.1, is

$$
 S_d(K)\ \longleftrightarrow\ (\exists w)\ C_d(K,w)
 \ \longleftrightarrow\ (\exists r)\ M_d(K,r).
$$

There are single primitive recursive choices $W(d,K),R(d,K)$ on the positive inputs, and the proof is in $I\Sigma_1$. In particular the implication from a submitted $C_d(K,w)$ to $M_d(K,R(d,K))$ is uniform even in the lengths of the submitted link traces, matrix entries and edge reductions. The witness $w$ supplies none of the parameters in the bound on the newly generated trace.

The earlier paper is [The combinatorial PL Poincaré problem in Peano arithmetic, v1.29.0, §1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L246) and [Proposition 3.1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L422-L491), read at revision `6edd00c8bd8b5f804e899241593ad09293353378`. Its predicate declarations fix the target. Its PA proof is background. The verification below uses direct finite arguments and no external classification, homology or conservation theorem.

SHA-256 digests of the principal texts read, with UTF-8 and LF line endings.

| Item | SHA-256 |
|---|---|
| v1.29.0 source, same pin as above | `0f1edee9489e4cbb4ab3deb35902567e793f4118b4d8db639c57415195ce1090` |
| [Earlier predicate audit, PL-PC01](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/witnesses.md) | `c47dd0e5ba0f683bc50c9d85385dd617c0e5ede156150cedd2ba0c93ac55a458` |
| [Earlier finite analysis, LT-01](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low-topology/FINITE.md) | `9ee6d6012e9ae92873eac42663a4899d597f424f9d3172e1fefd7ce3f1276657` |
| [Initial feasibility analysis](../FEASIBILITY.md) | `8edf670dd07d1822854915ea74524ced5b245cb5a7787e9fe999b8c569295c5e` |
| L.tex before clarification of the chord lemma | `8abd42861302dce78a09aee06a952645d8c2e1a04b3d4fa2d292a7864d508eaa` |
| [L.tex after clarification](../L.tex) | `b518e119f1853a69661385f941725e9f6c3934cb685c5971c2b596de9474e0c3` |
| [Wrapper](../low.tex) | `dc650e8c6afda04bff55c8271118d8f35041c172dbba205e4a81f9ecd190eba0` |
| [Author's working notes](../L-notes.md) | `c20e41bb15ec07122619b83ea58bc7e9f8a704fbc5e83eec68ff53cbc006c4aa` |
| [Author's verification record](../L-record.md) | `958877bab9ab845251e7b7f661b6ec007832e3a4e0339108f06343c9f00bf2bd` |

## PL.RL2. Literal tests and their converses

| v1.29.0 source | L.tex | Check |
|---|---|---|
| 160–168 | 11–17, 144–159 | Distinct nonempty facet list of the prescribed sizes, every vertex used, all subsets including the empty face, arbitrary natural labels. An unused vertex or a repeated facet fails purity. |
| 170–182 | 19–29, 186–228 | The membership and absence conditions are ambient. Link equality includes the empty face. All exchange sizes, insertions, deletions and inverse exchanges are covered, as are zero steps and bijections. |
| 184–195, 204–206 | 31–42, 51–53, 332–334, 370–383 | The only required links are those of vertices. Each link trace has the previous dimension. The rooted tree and edits are required starting at dimension two. The single chosen tree is used for every fundamental loop. |
| 196–203 | 43–49, 230–246, 334–368 | Ordinary unaugmented integral chains in increasing label order, both inverse products, coefficient $+1$ and disjoint pairs, with exactly the prescribed unpaired vectors. |
| 208–225 | 69–93, 100–159, 439–456 | Submitted traces have no a priori length or label bound. The construction starts with the given $K$ and produces the whole trace. |
| 424–491 | 248–254, 256–321, 386–437 | The original local argument is recovered with a constructive filling and improved count for the number of surface exchanges. |

Replacing the old join adds precisely the new faces containing $B$. Indeed a face of the replacement using a proper subset of $B$ and a proper subset of $A$ already existed by the old link equality and survives. No old face contains $B$. Thus its new link is exactly $\partial A$ and the reverse is legal. These facts justify checking $S_d$ backwards on an arbitrary submitted trace, including steps absent from the reduction algorithm.

In dimension one, deletion joins the two nonadjacent neighbours of a vertex of degree two. On a three-cycle the required edge is already present. Subdivision preserves the cycle. In dimension two, a flip replaces the two incident triangles and preserves $V,E,F$. At each endpoint of the old diagonal the new link edge was absent even in the complex. At each opposite vertex the other opposite vertex was absent in its link, so subdividing the old link edge does not duplicate a vertex. Deletion changes the counts by $(-1,-3,-2)$, while insertion changes them by the negative of this vector. Link cyclicity and connectedness survive in both directions. In dimension zero the only move is a name change. Applying these checks to the inverse moves from the terminal simplex boundary proves $M_d\Rightarrow S_d$ without any assumption about the starting topology.

For $C_d\Rightarrow S_d$ in positive dimension use this implication on each vertex link. To see connectedness, in the disconnected case let $r,s$ be the mod-two indicator rows of a component and its complement. Both are nonzero and distinct. Right multiplication by the degree-zero basis matrix preserves those facts because its supplied integral inverse reduces to an inverse. Every paired degree-zero column is an edge-chain boundary and is annihilated by both rows. The unique unpaired column supports only one nonzero binary row. This contradiction proves connectedness, even in dimension one where no tree witness was submitted. In dimension two the signed counts of all pairs cancel in $V-E+F$, leaving precisely two unpaired contributions. There is no inference from the loop tests alone to sphere homology.

## PL.RL3. The matrix equations in both directions

Number the oriented edges in increasing vertex order, independently of the rooted tree order. Let $B_1,B_2$ be the ordinary simplicial boundary matrices. Let $P(x,y)$ be the signed path on the chosen tree $T$. The latest vertex incident to a nonzero tree chain has just one incident edge of its support. Therefore no nonzero integral or binary tree chain is a cycle. In particular $\partial P(x,y)=y-x$, and $P(x,y)=P(o,y)-P(o,x)$. All entries are $0,\pm1$, even if the two root paths have a long common prefix.

The degree-zero matrix $U_0$ has columns $o$ and $B_1e$ for $e\in T$. Its proposed inverse $D_0$ sends a vertex $x$ to $(1,P(o,x))$. Therefore $U_0D_0x=x$, $D_0o=(1,0)$ and $D_0B_1e=(0,e)$ as tree coordinates. This gives both inverse products. In dimension one the additional edge $f=xy$ gives top column $f-P(x,y)$. Its coefficient at $f$ is one, and the inverse expansions of the tree edges are unit columns. The inverse expansion of $f$ is $P(x,y)$ in the tree block and one on the final column. This verifies both products and the one unpaired top vector.

In dimension two use $3F=2E$ from the links and the Euler count to obtain $F=2n-4$, $E=3n-6$. The dual graph is connected by link cycles and paths in the edge graph. If the dual graph across the edges outside $T$ were disconnected, the binary sum over a component would have nonzero boundary supported on $T$. It is a cycle there because $\partial^2=0$. This contradicts the tree calculation. The complementary dual graph has $E-(n-1)=F-1$ edges, so it is a tree.

In the order of parent before child in this dual tree, let $q$ restrict to the edges outside $T$ and let $J$ include the nonroot triangles. Then

$$
 L=q B_2 J
$$

is triangular with diagonal equal to the signs of the incidences of each child at its parent edge. The off-diagonal entry in that row, when present, is the sign of the parent. Thus the recurrence in L 306–320 is exactly forward substitution. Denote the resulting full triangle vector by $A(\lambda,u)$ for root value $\lambda$ and prescribed boundary $u$ outside $T$. In particular $A(0,u)=J L^{-1}u$. A coordinate vector $u$ gives a signed column supported on the descendants of one child, including the child itself. With $a=A(1,0)$, every entry of $a$ is $1$ or $-1$. The tree argument gives $B_2a=0$ and $B_2 A(0,qz)=z$ for every cycle $z$. This proves the needed global signs without assuming orientability.

For an arbitrary edge chain $z$ let $Pz$ mean the linear extension of $xy\mapsto P(x,y)$. Then $B_1Pz=B_1z$ and $P B_2=0$, the latter by the absence of cycles on $T$. With tree coordinates understood, the matrices and inverse formulas are

$$
 U_1=(T,\ B_2J),\qquad D_1z=(Pz,\ L^{-1}qz),
 \qquad U_2=(J,\ a),\qquad
 D_2b=((b-b_\rho a)_{\ne\rho},b_\rho).
$$

Here $T$ as a matrix is the inclusion of tree edges. The identities $PT=1$, $qT=0$, $P B_2=0$ and $qB_2J=L$ give $D_1U_1=1$. Conversely $z-Pz$ is a cycle with restriction $qz$, so the filling identity gives $U_1D_1=1$. The triangular last column with $a_\rho=1$ gives $D_2U_2=U_2D_2=1$. In particular the expression $b-b_\rho a$ on a single input simplex never gives an entry of magnitude two. For $b=\rho$ the nonroot entries are $-a_s$, while for $b\ne\rho$ the root coefficient vanishes.

Now $D_0 B_1 U_1$ identifies the tree block with its degree-zero partners, and $D_1B_2U_2$ identifies the nonroot triangle block with its own boundary columns. Both identifications have coefficient $+1$. The second block in degree one has size $F-1=E-n+1$, exactly the complement of the first. In particular testing invertibility alone would miss an inverse-preserving sign error in a lower partner.

## PL.RL4. Fundamental loops and a refinement by choosing the roots

For an edge $e_s$ outside $T$ belonging to a child $s$ in the dual tree, expand its occurrence in the fundamental loop through the other two sides of $s$ in the traversal order. Its initial walk has length at most $2n-1$. Each newly introduced edge outside $T$ is the edge leading to one child of $s$. Every descendant edge occurs once by uniqueness of the parent. Induction over the parent order therefore gives exactly as many expansions as there are vertices in the subtree below $s$, counting $s$. The final expanded loop lies on $T$. A deepest vertex on any nonconstant such loop has its parent on both sides. Deleting that backtrack preserves the two endpoints, including when the loop has length two. There are no constant steps to remove.

The original bounds in L 325–330 and 370–383 follow. At most $F-1=2n-5$ expansions leave at most $2n-1+F-1=4n-6$ steps. At most $2n-3$ deletions suffice, giving $4n-8$ edits altogether. There are $F-1$ such loops. Each vertex link uses $\deg(v)-3$ exchanges and at most one relabeling. Summing gives $2E-3n=3n-12$ link exchanges. Storing every walk in every edit costs $O(n^3)$ label occurrences. Full link traces also fit within this bound. Both matrices in each degree have order at most $3n$.

**Additional bound.** One can instead choose the vertex root $o$ and the dual root $\rho$ to give **at most $2n-3$ edits per fundamental loop**. This requires no change to the spanning tree edges or their orientations. In a tree on $m$ vertices start at any vertex and, if removing it leaves a component of size $b>m/2$, move to the adjacent vertex in that component. Such a component is unique. At the next vertex the component towards the former vertex has size $m-b<m/2$, and every other component has size less than $b$. If a further move is necessary the offending size strictly decreases. Thus after at most $m$ tests one reaches a root at which each component after removal has size at most $\lfloor m/2\rfloor$. This argument uses only counts and finite paths.

Apply this procedure to $T$ and $T^*$ separately. Each primal root path has length at most $\lfloor n/2\rfloor$. Each nonroot dual subtree has at most $\lfloor F/2\rfloor=n-2$ vertices. The expanded loop has length at most

$$
 2\lfloor n/2\rfloor+1+n-2\le 2n-1.
$$

Its length is even by the tree backtrack argument, hence at most $2n-2$. Length increases through the entire expansion stage and then decreases. Every walk is therefore at most $2n-2$ steps long, and at most $n-1$ deletions are needed. Adding $n-2$ expansions proves the stated refinement. All formulas in PL.RL3 hold for these same roots. The verified article uses the larger bounds which apply to arbitrary roots.

## PL.RL5. Surface exchanges and a repaired hypothesis

**Finding PL.RL5a.** In the first checked text, L 388–391 said only that $a,b,c,h$ were four consecutive vertices in a cyclic link. If interpreted as a walk permitting repetition, take the boundary of the tetrahedron and the sequence $a,b,c,a$ about its remaining vertex. Both proposed diagonals $ac$ and $ba$ occur. Moreover $h$ is on the cycle used in the filling argument. The exact repair in the second checked text explicitly assumes link length at least four and four **distinct** consecutive vertices. This agrees with v1.29.0 lines 459–470. The construction already takes these vertices only when the degree is at least four. The corrected proof and the caller at L 414–422 were rechecked. This finding is resolved.

Indeed if $ac$ exists, a binary filling of $va+ac+cv$ gives opposite coefficients on $vbc$ and $vch$ because of the coefficient at the edge $vc$. That cycle avoids $b,h$. Going around either of their cyclic links forces constant coefficients at all incident triangles. A triangle containing $bh$ is impossible. Hence at least one proposed diagonal is absent from the entire complex. The other exchange condition is that the old edge has exactly two opposite vertices in its link, which follows from the cyclic link at $v$. The argument uses no assumption that $vac$ is a triangle. At degree three the presence of the opposite triangle would close off a whole dual component on a tetrahedron. Thus at $V>4$ the deletion is legal. At $V=4$ the cyclic links force all four triangles.

For minimum degree $k$, $kV\le 6V-12$ gives $k\le5$ for all $V$, $k\le4$ for $V<12$ and $k=3$ for $4<V<6$. Holding the selected vertex fixed while its degree drops is important. Each round in sizes $V=n,n-1,\ldots,5$ takes one deletion, a possible first flip only for $V\ge6$ and a possible second flip only for $V\ge12$. Their total upper bound is

$$
 (n-4)+(n-5)_+ +(n-11)_+.
$$

A graph cycle uses $n-3$ exchanges, and two isolated points need only relabeling. In all dimensions here the counts omit at most one final bijection. The algorithm introduces no new vertex by an exchange.

## PL.RL6. Numerical bounds and induction

For the pairing $p(a,b)=(a+b)^2+a$, different sums give disjoint intervals and the projections are bounded by the code. Lists use their length and a fixed terminator. The zero value of $p(0,0)$ is harmless because the number of projections is given explicitly. The initial remainder coding of L 110–130 avoids assuming totality of arbitrary list construction. For an append choose the new common parameter larger than the old numerator and new entry, divisible by $1,\ldots,\ell+1$. A common divisor of two distinct new moduli divides their index difference by cancellation against that parameter. It then divides the parameter, so is one. The residue calculation gives each required inverse by a search below the modulus. At each congruence step carry the current solution and a product divisible by the processed moduli and invertible modulo the remaining ones. All checks on these two numbers are bounded. The assertion that they exist has the required existential form.

The resulting list extension gives totality for each of the fixed primitive recursions by recording step witnesses in the list, with $\Sigma_1$ induction on its length. In the recognition proof a test on the actual current face table and trace prefix is therefore admissible for induction. For an arbitrary submitted trace its own length bounds the backwards run. Taking all the supplied link traces, the actual data determine every bound used in checking the input. There is no use of an induction formula quantifying over arbitrary complexes of smaller cardinality and arbitrary witnesses.

For completeness let $H(x)=(2x+1)^2$. Pairing two numbers at most $x$ gives at most $H(x)$. A list of length $a$ increases the maximum depth of its entries by at most $a+1$. The input convention includes a vertex list and a list of facets, each facet a list of labels. For $R$, each state therefore has depth at most $2n+6$. Each exchange tag and pair of simplex lists has depth at most six. Each tagged final relabeling has depth at most seven, as a list of at most four pairs. At most $3n+2$ states suffice including the initial state. Pairing the state and step lists gives depth at most $5n+10$. With $U=\max(3n+2,\max V(K))$, where $V(K)$ denotes the set of input labels, the claimed $H^{\circ(5n+10)}(U)$ follows. The largest input label cannot in general be omitted, since the first state retains the given labels.

**Explicit bound for $W$.** Here is one compatible choice of the certificate grammar. Use a four-entry list of link traces, tree, reductions, and matrix data, using an empty list for each component absent in dimension one. The zero-dimensional certificate is the empty list. Link traces are ordered by vertices. The tree is a pair of root and list of edges, with each oriented edge represented by the pair of its labels. A reduction pairs the distinguished oriented edge with the list of successive walks, each walk a vertex list. Its edits can be checked by bounded comparison of consecutive words, as required by v1.29.0. The matrix data form a list of pairs of row arrays, a basis and its inverse in each degree. Signed entries use the convention in L 144–146.

| Component | Maximum pairing depth for the original bounds |
|---|---:|
| List of link traces on at most $n-1$ vertices each | $6n+6$ |
| Root and list of tree edges | $n+2$ |
| List of all edge reductions, in dimension two | $10n-13$ |
| Matrix pairs in all degrees | $6n+7$ |

For the third row, each walk has at most $4n-5$ vertices and hence depth at most $4n-4$. At most $4n-7$ walks occur in one reduction, so their list has depth at most $8n-10$. Pairing this with the edge and taking the list of $2n-5$ reductions gives $10n-13$. For the last row a matrix has at most $3n$ rows of length at most $3n$. Its depth is at most $6n+2$. Pairing with the inverse and taking a list of at most three pairs gives $6n+7$. Thus for this grammar the following bound is valid for all three dimensions, using natural labels and the sign codes at the leaves.

$$
 W(d,K)\le H^{\circ(10n+12)}\bigl(\max(4n+2,\max V(K))\bigr).
$$

For the variant $W_*$ using the two roots of PL.RL4 the walks have at most $2n-1$ vertices, and each list of them has at most $2n-2$ entries. The third row becomes at most $6n-4$. Adding the five levels of the outer four-entry list gives

$$
 W_*(d,K)\le H^{\circ(6n+12)}\bigl(\max(3n+2,\max V(K))\bigr).
$$

These two numerical refinements specify a grammar because v1.29.0 fixes the mathematical fields but permits choices of nested pairing. They bound constructed witnesses only. They impose no restriction on a submitted certificate.

## PL.RL7. Independent finite diagnostics

[Program](low/audit.py) and [expected output](low/audit.txt), both UTF-8 with LF endings. CPython 3.12.16, standard library only, no additional files or random choices. From the directory containing this record run either command. Both invocations produced the supplied output after normalizing line endings to LF.

```sh
python -I -B low/audit.py
python -I -B -O low/audit.py
```

| Artifact | SHA-256 |
|---|---|
| audit.py | `f4e729bcd69de7c78af9caa6a1709f642fbf00ddc5397085824e3df8fc0b1ca2` |
| audit.txt | `fb98ab4edf9a29f3f1c4033d10d5f328576929bdd02b97a4104c078c755d8021` |

The input families are generated in the program. On a fixed labelled vertex set enumerate all facet lists up to reordering with the necessary number of facets, impose the incidence tests and change the labels to nonconsecutive large integers. This gives the positive examples with at most six vertices. For dimension two the counts at four, five and six vertices are 1, 10 and 195. The extra twelve-vertex example is the icosahedron, including a minimum degree of five. For each input, every old simplex $A$ determines the only possible new vertex set $B$ via its link, except that singleton $B$ may be any fresh label. The program takes one such label. It recomputes all faces by the two joins and tests membership, inverse exchanges and preservation. There were 4,033 legal exchanges checked in this manner across the 284 inputs. The separate trace construction also tested all intermediate complexes, the final relabeling and the stated count.

The certificate diagnostic chooses a primal tree by reverse edge order and component merging, then finds roots independently by checking the component sizes after deletion. It compares the inverse formulas to rational Gaussian elimination, requires integrality, tests both products and multiplies out both signed differentials. The fundamental walks are expanded at the first remaining edge outside the tree and contracted at consecutive backtracks. On the 207 surface examples these checks included 1,437 fundamental walks and 6,120 edits under the sharper bound in PL.RL4.

Negative controls changed a sign in an inverse, changed a partner sign while preserving both inverse identities, attempted a flip to an existing tetrahedral edge and submitted a repeated facet with different vertex order. Two more controls separated the tests of Euler characteristic and connectivity. A six-vertex example has connected edge graph and cyclic links, but Euler characteristic one. A disjoint union of a seven-vertex triangulated torus and a tetrahedral boundary has cyclic links and Euler characteristic two. Each control was rejected for the indicated reason.

This diagnostic tests finite examples and numerical identities. It is independent of the author's diagnostic and does not parse arbitrary submitted number codes, enumerate every spanning tree, or establish a universal implication by computation. The mathematical checks in PL.RL2–6 prove the assertions for arbitrary input sizes in the stated dimensions.

## PL.RL8. Disposition

The amended lemma, its degree-three boundary case and the calls after a flip were rechecked at the second L.tex digest. The [abstract](../low.tex) and the two equivalences, basis bounds, trace bounds and uniform induction in [the proof](../L.tex) agree on scope. No unresolved mathematical premise remains in this review of dimensions zero through two. This record makes no claim about higher dimensions or the status of a tagged release.
