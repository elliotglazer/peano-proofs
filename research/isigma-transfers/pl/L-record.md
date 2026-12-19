# Dimensions zero through two, verification record

**19 December 2026. Protocol A tracked author verification of the mathematical argument.**
The scope is part L of the [project](PROJECT.md). The assembled manuscript is
[Bistellar moves and integral certificates in dimensions zero, one and two](low.tex)
with the [proof](L.tex). The [original notes](L-notes.md) include the
induction issue, an alternative counting proof, the signed recurrence,
worked examples and the short-link correction. The [first study](FEASIBILITY.md)
predates the converse and stronger estimates. The [diagnostic](L/check_trees.py)
and [output](L/check_trees.txt) are illustrative. Release tags, assembled PDF
and the repository-wide handoff belong to the project release record.

## L.S. Scope, versions and inputs

For every numerical $d\le2$, $K,w$ the target is
$C_d(K,w)\Rightarrow M_d(K,R(d,K))$ in $I\Sigma_1$. The final statement
also identifies both existence predicates with $S_d(K)$ and proves
$S_d(K)\Rightarrow C_d(K,W(d,K))$. Here $R,W$ are fixed primitive recursive
functions and the proofs use their defining computations. No bound is
assumed for submitted traces, intermediate labels, complexes or witnesses.
The result concerns the numerical tests and these three dimensions only.
There is no conditional mathematical premise, external theorem application,
formal proof assistant verification or inference from testing a finite range.

SHA-256 of the files read after the correction to Lemma 4.1, UTF-8 with LF.

| Item | SHA-256 |
| --- | --- |
| [Wrapper](low.tex) | `dc650e8c6afda04bff55c8271118d8f35041c172dbba205e4a81f9ecd190eba0` |
| [Proof, L.3](L.tex) | `b518e119f1853a69661385f941725e9f6c3934cb685c5971c2b596de9474e0c3` |
| [Working notes, L.N1–6](L-notes.md) | `c20e41bb15ec07122619b83ea58bc7e9f8a704fbc5e83eec68ff53cbc006c4aa` |
| [Diagnostic](L/check_trees.py) | `10f74ea3197240312a5cccc9c535e4c3e5f82bdc97398ba4b480d57bb90a256d` |
| [Expected output](L/check_trees.txt) | `ca6b1d521f58e2502e070e70f8d8139a7b1a97e1e7ea6460b052d0ff1c6646b2` |
| [Feasibility study](FEASIBILITY.md) | `8edf670dd07d1822854915ea74524ced5b245cb5a7787e9fe999b8c569295c5e` |

* **L.S1.** [Peano Proofs v1.29.0, §1, lines 158–246](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L246)
  and [§3, lines 422–491](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L422-L491),
  revision `6edd00c8bd8b5f804e899241593ad09293353378`, source SHA-256
  `0f1edee9489e4cbb4ab3deb35902567e793f4118b4d8db639c57415195ce1090`.
  The first fixes the predicates. The second gives the earlier PA reduction,
  including the four-consecutive-neighbors argument and $3(n-4)$ exchange
  bound. The proof below replaces the rank calculation by complementary trees,
  uses computed state predicates in the induction and constructs the converse
  witnesses. The earlier PA theorem is not a premise.
* **L.S2.** At that revision compare
  [PL-PC01, 02, 04–06](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/witnesses.md),
  SHA-256 `c47dd0e5ba0f683bc50c9d85385dd617c0e5ede156150cedd2ba0c93ac55a458`,
  and [LT-01](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low-topology/FINITE.md),
  SHA-256 `9ee6d6012e9ae92873eac42663a4899d597f424f9d3172e1fefd7ce3f1276657`.
  These are previous research notes on exact link tests, ambient missing faces,
  ordinary integral bases and cyclicity. Their earlier diagnostics concerned
  different checks. No previous experimental output is used here.
* **L.S3.** The arithmetic working argument on finite codes, V2:codes,
  lines 27–59 of the companion Vojta study, SHA-256
  `48f8c9b223af036f45cc95d40406bd3cd42111ae82bc443df27faf5936850bff`,
  suggested the remainder construction. The proof in §1.1 gives the list
  extension, modular inverse and induction arguments directly. No model
  extension, conservation, collection for general number formulas or
  arithmetical soundness principle enters the proof.

## L.C. Claim and application inventory

Locations refer to [the proof source](L.tex) at L.3. Numbering uses the
wrapper above. In each row the construction is checked with its use.

| ID | Location and consumer | Application check |
| --- | --- | --- |
| L.C1 | [§1, lines 1–99](L.tex#L1), all subsequent statements | Purity checks distinct facets of cardinality $d+1$ and coverage of all labels. Faces include the empty set. Moves use disjoint nonempty sets, whole links, ambient absence and the counts in (1). The starting and intermediate complexes, inverse relabelings and exact simplex boundary agree with L.S1. Vertex link traces have target $\partial\Delta^d$, with no trace for the empty face. At zero only the two-vertex condition remains after purity. |
| L.C2 | [§1.1, lines 100–159](L.tex#L100), all finite routines | The remainder representation is a preliminary coding tool. To append, choose a common multiple of the indices larger than the old solution and the new entry. All target residues fit, and differences of indices imply coprime moduli. The least positive residue argument gives the modular corrections. Joint prefix witnesses satisfy a bounded check, so existential induction suffices for list extension and each fixed primitive recursion. Uniqueness compares the recorded values. No induction with variable program syntax occurs. |
| L.C3 | [§§1.1–2, lines 144–185](L.tex#L144), Lemmas 2.1–3.2 and Proposition 3.3 | Terminated lists use a specified pair and signed integers. Bad types fail the tests. The traversal of actual lists gives numerical decisions. Graph growth records the reached set and the unique tree paths. A nonzero chain supported on the tree would have nonzero boundary at its latest incident vertex, over both coefficient rings. Degree two forces a single cycle by the first repeat and connectedness. All simple path comparisons are bounded by enumeration on a fixed alphabet. |
| L.C4 | [Lemma 2.1](L.tex#L186), Lemma 2.2 and §4 | Because $B$ was wholly absent, its new link is exactly $\partial A$. A face losing every old facet lies in the replacement whenever it survives. This proves purity and the inverse test, including the singleton cases. Subdivision and allowed shortening preserve cycles in graphs. For surfaces the four affected links at a flip either shorten along an absent edge or subdivide, with an analogous check at insertion and deletion. Paths reroute across the retained neighbors. Changes in $(V,E,F)$ have alternating sum zero. This proves necessity by a backward pass over any submitted trace. |
| L.C5 | [Lemma 2.2 and lines 248–254](L.tex#L230), main theorem and vertex witnesses in Proposition 3.3 | A link trace implies two neighbors in dimension one and cyclic links in dimension two. Disconnectedness gives two distinct nonzero binary rows annihilating edge boundaries. The supplied integral inverse preserves distinctness and nonvanishing modulo two, contradicting support at a single degree-zero column. All pairs cancel in the surface Euler count. In dimension one only cycles longer than three permit deletion, and exactly $n-3$ exchanges are both attainable and necessary. |
| L.C6 | [§3 and Lemma 3.1](L.tex#L256), Lemma 3.2 and §4 | Cyclic links give two triangles per edge. Counting yields $3F=2E$ and the two formulas (6). The stars are connected by edge adjacency, and paths in the edge graph connect these stars. A dual component using only edges outside $T$ gives a binary boundary on $T$. This is a cycle, hence zero, whereas some full dual edge leaves any proper component. Connectivity and the count $E-V+1=F-1$ prove the complement is a tree. |
| L.C7 | [Lemma 3.2](L.tex#L293), Proposition 3.3 and Lemma 4.1 | On each edge outside $T$ only the parent and child signs occur, both units. Equation (8) specifies all coefficients once in parent order. The residual of a proposed cycle filling is a tree cycle and vanishes. The proof over the integers uses opposite vertex signs in each iterated boundary. Root input one propagates signs everywhere. A single coordinate outside $T$ starts propagation on its own subtree. |
| L.C8 | [Proposition 3.3, lines 325–369](L.tex#L325), Theorem 1.1 | The zero-degree basis is the root and the boundaries of tree edges. Its inverse uses root paths, and coefficient sum proves independence of the root. For a graph cycle use the single edge outside the tree minus its tree path. For a surface use tree edges and signed boundaries of all nonroot triangles, inverted by (9). Rooted uniqueness proves independence, and the last top column has coefficient one at the root triangle. Both inverse products follow. Each registered upper column maps to its own partner, so the differential coefficient is $+1$. The root and top cycle alone are unpaired. All entries of the bases and their inverses have absolute value at most one. |
| L.C9 | [Proposition 3.3, lines 370–384](L.tex#L370), Theorem 1.1 and Remark 4.2 | The tree for the matrix proof is the one used in the loop record. The loop uses the tree path from the root, the indicated edge once, and a tree return. A triangle edit introduces only its child edges outside the tree. Each child has one parent, so at most $F-1$ such edits occur. The remaining based tree walk has length at most $2V+F-2$. A deepest vertex gives a legal spur, so the walk contracts by at most $V+\lfloor F/2\rfloor-1$ further edits. The record contains each actual path and keeps endpoints fixed. |
| L.C10 | [Lemma 4.1](L.tex#L388), [§4, lines 414–422](L.tex#L414) | The link has length at least four and the neighbors are distinct. The binary cycle uses $ac$ if present, whether or not $vac$ is a facet. Its filling has unequal coefficients at the edge $vc$. Neither $b$ nor $h$ lies on the cycle, so the coefficients are constant around each respective link. This forbids $bh$ globally. The two choices of flip use the full edge link and the missing edge, and decrease the same degree. |
| L.C11 | [Proof of Theorem 1.1, lines 404–438](L.tex#L404), abstract and bound (5) | At $V=4$ the links force every triangle. At $V>4$ a minimum degree lies between three and five. The first possible flip is at $V=6$, the second at $V=12$. At degree three an already present opposite triangle would close a tetrahedron component in the connected dual graph. Otherwise deletion passes (1). Summing one deletion and the possible flips gives $(n-4)+(n-5)_++(n-11)_+$, at most the earlier $3(n-4)$. Relabel directly to $0,\ldots,d+1$. |
| L.C12 | [Lines 439–457](L.tex#L439), all of Theorem 1.1 | Induct on the actual computed trace prefix and its current test. Unused flip slots produce no step. Use the length of each input trace for the separate backward pass, without any relation between this length and $n$. The finite matrix columns, paths and edits are supplied simultaneously by fixed loops. The predicates use L.C2 and L.C3. Combining the three dimension cases gives one theorem with the bounded variable $d$. |
| L.C13 | [Remark 4.2](L.tex#L459) | Link exchange counts sum to $2E-3V$. There are $F-1$ loops. Their maximum lengths and edit counts follow by substituting (6) in L.C9. Thus ordinary explicit arrays take at most cubic size in label occurrences and matrix entries for $W$, quadratic in label occurrences for $R$. This counts entries, not bits. For the separate number bound the pair has growth at most $H(x)=(2x+1)^2$. Maximum depth is $2n+6$ per state, at most seven per tagged step, at most $5n+10$ for the paired lists. The bound includes large input labels. |
| L.C14 | [Title and abstract](low.tex), [Theorem 1.1](L.tex#L69) | L.C4 and L.C5 imply $M,C$ each require $S$. L.C5, L.C8–9 and L.C10–12 give both witnesses from $S$ using $K,d$ alone. The title, equivalence, signed matrix and exchange claims match the proved ranges and the convention allowing a final relabeling. |

## L.F. Findings and changes

* **L.F1.** The first feasibility study and the original [P1 finding](../FINDINGS.md)
  distinguish checking a path from obtaining one uniformly. Direct induction
  on a statement about every smaller complex can involve unrestricted
  parameters under universal quantifiers. The repair uses the state after
  a given number of rounds. L.C2 and L.C12 justify exactly this induction.
* **L.F2.** Early proof SHA-256
  `8870175f0c2551f6de8f8dc6e5fe7be1f75e5c4480807d6e7662ae8d6fb62bc2`
  displayed a chain of equivalences. To avoid any binary parsing of the
  chain, the current statement separates (2) and (3) and gives the requested
  universal implication explicitly. The representation discussion now also
  retains the literal input as the first trace entry, counts the full
  certificate arrays and bounds the simple path comparisons. These changes
  were author checks of the quantifiers and size accounting.
* **L.F3.** The wording still present in the working proof with SHA-256
  `8abd42861302dce78a09aee06a952645d8c2e1a04b3d4fa2d292a7864d508eaa`
  could be read as allowing a four-term walk around a three-cycle in
  Lemma 4.1. A separate mathematical review identified the tetrahedron
  counterexample. It gives the list $a,b,c,a$ where both proposed chords
  occur. L.3 requires length at least four and distinct neighbors.
  The proof uses $h$ off the cycle, and the caller takes four successive
  entries only for degree at least four. The degree-three deletion case
  remains separate. Rechecked L.C10–14 after this correction.
* **L.F4.** The signs of the integral pairs need independent checking even
  given both inverse products. A sign change to a partner and the same row
  of its inverse is invisible to the product tests. L.C8 uses the actual
  signed boundary as each lower partner. See [L.N5](L-notes.md) and the
  negative control for the changed differential.

## L.T. Reproduction and final check

**L.T1.** No computer calculation supplies a lemma. The enclosed diagnostic
checks the new signed matrices and fundamental loop edits on the tetrahedron,
suspensions of cycles on three and four vertices, and the icosahedron. The
triangle lists and two labelings are generated in the file. For each
labeling, each vertex root and each triangle root it grows one particular
tree and the complementary dual tree. It constructs the signed expansions
and checks both products and the differential matrices, using the three-term
oriented boundary formula separately from the generator's omission signs.
It tests each intermediate path and each single edit, with the length
bounds. The negative controls alter an inverse sign, alter a pair while
retaining both products, truncate a walk or omit an edit. The tests exercise
$668$ root and labeling choices, $10{,}188$ fundamental loops and $97{,}166$
edits. They do not enumerate all trees, all complexes, or general encoded
input and trace data.

With CPython 3.12.16, standard library only, run in the directory containing
this record. Both runs matched [the supplied output](L/check_trees.txt)
line for line after normalizing line endings to LF. The program needs no
arguments, network, seeds or additional input files.

```sh
python -I -B L/check_trees.py
python -I -B -O L/check_trees.py
```

**L.T2.** For the two TeX files at the hashes above, a clean assembly in
a scratch directory with Tectonic 0.17.0+20260731 used the following
command with locally cached resources.

```sh
tectonic -X compile --untrusted --only-cached --keep-logs --keep-intermediates low.tex
```

The assembly produced seven pages with all references resolved. The
engine reported the local Fontconfig default configuration unavailable.
The log reported the standard unicode-math and mathtools command overlaps,
with no missing-character or overfull-box warning. The build tests syntax
and references only.

**L.T3.** After the last mathematical correction, I checked the wrapper,
theorem, proof, applications and estimates above against the recorded
versions. The independent observation about the chord lemma is registered
at L.F3. The author check does not presume a separate review of every
claim. There is no known remaining mathematical or source gap in the
stated range. This record makes no assertion for any higher dimension
or about publication of a tagged release.
