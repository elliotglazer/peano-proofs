# Bistellar moves and integral certificates in dimensions zero, one and two

**19 December 2026 UTC · Intended version `pl-low-isigma1-v1.0.0`**

[Paper](low.tex) · [Proof](L.tex) · [Research and reproduction](low-RESEARCH.md) · [Original verification record](L-record.md) · [Independent internal review](Review/low.md)

## Mathematical verdict

**Protocol A tracked author verification.** The seven-page argument passed the final mathematical author reading for part L of the [project](PROJECT.md). This record covers the text after the correction to Lemma 4.1. The author and the separate internal reviewer both checked the correction. The final reading rechecked the complete argument against the earlier numerical predicates. No unresolved mathematical premise or source question remains in this range. The edition awaits the release checks. No tag, external review or formal proof is asserted.

For a coded complex $K$ and $0\le d\le2$, $C_d$ is the submitted certificate test, $M_d$ the trace test and $S_d$ the incidence test. All three require purity. Theorem 1.1 proves in first-order $I\Sigma_1$, uniformly in $d,K$,
$$
 S_d(K)\longleftrightarrow\exists w\, C_d(K,w),\qquad
 S_d(K)\longleftrightarrow\exists r\, M_d(K,r).
$$
There are fixed primitive recursive $W,R$ with $S_d(K)\Rightarrow C_d(K,W(d,K))\land M_d(K,R(d,K))$. Thus for **every** submitted $w$, $C_d(K,w)\Rightarrow M_d(K,R(d,K))$. On a valid input the first facet determines $d$ by its cardinality minus one. This explains why the abstract can say that the constructed witnesses depend on the complex alone. A default value outside the domain makes the functions total.

All output bounds concern the constructed witnesses on $S_d$. Every basis and inverse entry is $0$ or $\pm1$. With $n$ vertices, the numbers of exchanges are bounded respectively by
$$
 0,\qquad n-3,\qquad (n-4)+(n-5)_++(n-11)_+,
 \qquad x_+=\max(x,0).
$$
The construction uses no vertex insertion and allows one final bijection. It places no bound on submitted labels, trace lengths, intermediate states or integral matrix coefficients. A cycle needs at least $n-3$ exchanges. No optimality claim is made for the surface bound.

## Texts checked

The table gives SHA-256 of UTF-8 text with LF endings. The proofs and programs were read at these digests. The historical hashes in [L.S and L.F](L-record.md) and [PL.RL1](Review/low.md) remain attached to their respective versions.

| File | SHA-256 |
|---|---|
| [low.tex](low.tex) | `dc650e8c6afda04bff55c8271118d8f35041c172dbba205e4a81f9ecd190eba0` |
| [L.tex](L.tex) | `b518e119f1853a69661385f941725e9f6c3934cb685c5971c2b596de9474e0c3` |
| [L-notes.md](L-notes.md) | `c20e41bb15ec07122619b83ea58bc7e9f8a704fbc5e83eec68ff53cbc006c4aa` |
| [L-record.md](L-record.md) | `958877bab9ab845251e7b7f661b6ec007832e3a4e0339108f06343c9f00bf2bd` |
| [FEASIBILITY.md](FEASIBILITY.md) | `8edf670dd07d1822854915ea74524ced5b245cb5a7787e9fe999b8c569295c5e` |
| [L/check_trees.py](L/check_trees.py) | `10f74ea3197240312a5cccc9c535e4c3e5f82bdc97398ba4b480d57bb90a256d` |
| [L/check_trees.txt](L/check_trees.txt) | `ca6b1d521f58e2502e070e70f8d8139a7b1a97e1e7ea6460b052d0ff1c6646b2` |
| [Review/low.md](Review/low.md) | `5c3e69124d83b717da740e69451b492919dc090f78bd024a083b3b31dd1d1d7f` |
| [Review/low/audit.py](Review/low/audit.py) | `f4e729bcd69de7c78af9caa6a1709f642fbf00ddc5397085824e3df8fc0b1ca2` |
| [Review/low/audit.txt](Review/low/audit.txt) | `fb98ab4edf9a29f3f1c4033d10d5f328576929bdd02b97a4104c078c755d8021` |

The sources for the finite language and the earlier move argument are the [v1.29.0 statement, lines 158–246][predicate] and [Proposition 3.1, lines 422–491][oldproof] at Peano Proofs revision `6edd00c8bd8b5f804e899241593ad09293353378`. Their common source digest is `0f1edee9489e4cbb4ab3deb35902567e793f4118b4d8db639c57415195ce1090`. The [earlier witness checks][pc] PL-PC01–02 and PL-PC04–06 and [LT-01][lt] agree on the conventions. [L.S1–3](L-record.md) identifies those files and the finite-list argument in [V2, lines 27–59](../vojta/V2.tex#L27-L59). Section 1.1 proves the required arithmetic directly. The earlier PA theorem, the other parts of the dimension programme, general conservation principles, an integral normal form theorem and classification of surfaces supply no premises.

## Verification after the short-link correction

The following checks apply to both equivalences, both output functions and the bounds. The [original application inventory](L-record.md) L.C1–14 gives the individual theorem dependencies.

**L.E1. Definitions and induction, [§1](L.tex#L1-L159).** Comparing the exchange with the join formula in v1.29.0, every proposed new face using only proper subsets of both simplices was already present and survives. Every face containing $B$ in the new piece was absent before the move. This gives exactly the face table used in (1), including the empty face and both singleton rules. The certificate asks for vertex links only. At zero, two vertices and the empty certificate suffice. At one there is no loop list. The chains are ordinary integral chains on nonempty simplices, with both basis products checked. Retaining the given first table allows arbitrary input ordering.

For the preliminary remainder code, the next common parameter is divisible by the indices $1,\ldots,l+1$ and exceeds both the old numerator and the entry being appended. The gcd of two new moduli divides the difference of the indices by cancellation against this parameter, then divides the parameter and is one. For a number coprime to the modulus, the least positive residue of its multiples divides both numbers and is one. A bounded search thus gives an inverse. At the congruence stage the current solution and product suffice to check the processed residues and invertibility at the remaining moduli. These checks are bounded on the witnesses. Pairing values with the computation witnesses for the fixed step functions gives an existential induction for every needed recursion. This also permits induction on the computed test of a prefix, in either direction. For a supplied trace the bound on the backward run is its own length.

**L.E2. Necessity, [§2](L.tex#L161-L254).** Reversing each step is legal since the new link is $\partial A$ and $A$ is absent. Graph subdivision and shortening preserve cycles. A flip shortens two cyclic links along a missing edge and subdivides the opposite two. For a degree-three deletion, the opposite triangle's absence is precisely what makes all three link shortcuts new. Insertion gives the reverse changes. Connectivity and Euler count persist. This verifies necessity for arbitrary traces, including insertions. Applying the result one dimension lower gives the required neighbor counts or cycles from the link data. Two component indicator rows over $\mathbb F_2$ would stay distinct and nonzero under the supplied invertible matrix, yet both would be supported on the sole unpaired degree-zero coordinate. The basis pairs cancel in the Euler sum, leaving two in dimension two.

**L.E3. The converse certificate, [§3](L.tex#L256-L384).** In dimension two an edge has two incident triangles by link degree. A proper component of the dual across edges complementary to a tree $T$ would have nonzero binary boundary on $T$ by full dual connectivity. The latest incident vertex of this boundary in tree order sees just one supported edge, ruling out such a cycle. The complementary graph is therefore connected, and $E-V+1=F-1$ gives a tree. In its parent order the boundary restricted to edges outside $T$ and nonroot triangles is triangular with unit diagonal entries of either sign. Solving (8) with root coefficient zero and one coordinate of value one off the tree propagates only signs in the descendant subtree. The error in a cycle filling is a tree cycle and vanishes, over either ring.

Equation (9) expands each oriented edge in the tree and boundary columns. Applying the inverse to a tree column returns its coordinate, and on a triangle boundary the tree-path term vanishes because the projected walk is a tree cycle. The top cycle has root entry one. This checks the two inverse products together with the signed $+1$ pairings, including the graph's single extra column as in [PL.RL3](Review/low.md). The same two trees give the loop edits. A triangle expansion introduces only child edges outside $T$, each once. The resulting based tree walk reduces by deleting spurs without moving the endpoints. There are at most $F-1$ expansions and $V+\lfloor F/2\rfloor-1$ deletions.

**L.E4. Trace and sizes, [§4](L.tex#L386-L486).** At a vertex $v$ of degree at least four take four distinct consecutive neighbors $a,b,c,h$ in link order. If $ac$ occurs, a binary filling of $va+ac+cv$ separates $b$ and $h$ by its coefficients at $vc$. As both vertices lie off the cycle, equality of triangle coefficients around each excludes $bh$ anywhere in the complex. This tests ambient absence even when $vac$ is missing. Recompute the link after each flip at the same vertex. At degree three an occupied opposite triangle exhausts the connected dual, hence occurs only at $V=4$. The minimum degree is at most five, at most four below twelve vertices, and three below six. Counting rounds down to five gives (5). Induct on the actual computed state and prefix, with unused flip slots omitted. For the graph exactly $n-3$ deletions work and each exchange changes the number of vertices by at most one.

The final [size remark](L.tex#L459) counts occurrences and separately bounds the nested numerical trace code. A state adds at most $2n+6$ pairing levels and a tagged step at most seven. At most $3n+2$ states, the outer list length field and one pairing of the two lists give depth at most $5n+10$. For $H(x)=(2x+1)^2$ and $U$ the maximum of $3n+2$ and the original vertex names, each pairing costs at most one application of $H$. Thus $R(d,K)\le H^{\circ(5n+10)}(U)$. The [research guide](low-RESEARCH.md) checks the full certificate arrays and distinguishes the review's optional choices of roots.

## Findings and dispositions

* [P1](../FINDINGS.md) and L.F1 raised the gap between deciding a supplied trace and obtaining one. Sections 1.1 and 4 answer it in the stated range by primitive recursion on the actual run, without an induction hypothesis about every smaller input.
* L.F2 identified a possible ambiguity in the early chained statement and a need to specify the initial trace entry. The current (2)–(4) separate the two equivalences and constructors. The first entry is the literal input. Full path and state sizes are accounted for.
* L.F3 and [PL.RL5a](Review/low.md) identified the tetrahedral list $a,b,c,a$. Both proposed edges already exist if a repeated first neighbor is allowed. The corrected Lemma 4.1 requires length at least four and four distinct neighbors. Every call meets both conditions, including the possible second flip. The degree-three case uses only the deletion test.
* L.F4 concerns changing a partner sign and the matching inverse row. Such a change preserves invertibility while negating a differential entry. Proposition 3.3 uses the actual boundary as lower partner, and both programs separately check the signs.

The reading retained the corrected L.3 TeX and wrapper unchanged. The new material consists of this edition record and the [cumulative handoff](low-RESEARCH.md). The separate centroid estimates in PL.RL4 and PL.RL6 remain supplementary. No estimate in the article depends on them.

## Diagnostics and assembly

No computation is used as a mathematical premise. From this directory use CPython 3.12.16 and its standard library, without additional files or seeds.

```sh
python -I -B L/check_trees.py
python -I -B -O L/check_trees.py
python -I -B Review/low/audit.py
python -I -B -O Review/low/audit.py
```

* [L.T1](L-record.md) gives the [tree test](L/check_trees.py) and [output](L/check_trees.txt). Across two labelings of the tetrahedron, two suspensions and the icosahedron, 668 choices of roots give 10,188 fundamental loops and 97,166 edits. The test rejects a wrong inverse sign, an inverse-preserving change of partner sign, a truncated walk and an omitted edit.
* [PL.RL7](Review/low.md) gives the [second test](Review/low/audit.py) and [output](Review/low/audit.txt). It covers 284 examples including the positive labeled incidence tables through six vertices up to facet order and one icosahedron. It checks 4,033 legal exchanges using one representative fresh label, reconstructs reductions, and compares the inverses with exact rational elimination. Its centroid variant uses 1,437 fundamental loops and 6,120 edits. Controls reject a wrong inverse, a negative pair, an occupied replacement edge, a reordered duplicate facet, a connected Euler-one case and a disconnected Euler-two case with cyclic links.

The editor's four runs reproduced the recorded LF outputs at their tabulated hashes, including the controls. A separate run of both modes with CPython 3.12.14 differed only in the printed interpreter version in the second test. No test enumerates arbitrary numerical input codes or proves a universal bound.

[L.T2](L-record.md) records the seven-page assembly with Tectonic 0.17.0+20260731. For a local build from this directory with its TeX bundle cached use

```sh
tectonic -X compile --untrusted --only-cached --keep-logs --keep-intermediates low.tex
```

Both sources match that assembly. The final production PDF and release manifest are separate release checks. The mathematical verdict here covers no dimension above two, no complexity claim about bit operations, and no equivalence with tests on arbitrary continuous maps.

[predicate]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L246
[oldproof]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L422-L491
[pc]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/witnesses.md
[lt]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low-topology/FINITE.md
