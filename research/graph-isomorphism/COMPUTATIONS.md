# Computational evidence for the unrestricted graph argument

This ledger covers the first working revision `d9c04ab4e22ee38140fdea03252b543096704bb0` and the subsequent application reviews of 19 December 2026. The [execution record](CHECKS.md) preserves the original checks and records the replays. The [manifest](SHA256SUMS) binds the programs, saved outputs, mathematical notes and manuscript. Earlier reviews retain their own input hashes.

[Problem](PROJECT.md) · [Applications](INVENTORY.md) · [Findings](FINDINGS.md) · [Research](RESEARCH.md)

The theorem concerns one deterministic program on **all** pairs of graphs. [The proof](graph.tex) constructs its primitive procedures, proves exact transport and bounds every generated execution in arithmetic. S locates sources and C compares definitions. A, B, D and the review programs test particular calculations and expose false shortcuts. No test runs the complete graph algorithm. The proof uses no oracle and assumes no proof assistant is sound.

## Inputs and replay

The recorded tools are CPython 3.12.16 with assertions and Git 2.50.1.windows.1. Use the Python standard library with optimization disabled, `PYTHONOPTIMIZE` unset and no module overrides. The finite checks rely on exact integer operations and the stated permutation conventions. Only S and C read Git objects. Both use `--no-lazy-fetch` and require the corresponding objects to be present locally. They never execute programs from the source repositories.

| Argument | Repository and immutable input |
| --- | --- |
| `GI` | [GraphIsomorphismLog2](https://github.com/mahdi-jfri/GraphIsomorphismLog2/tree/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace), `e8619b6f6d1ec3be87b79aa1de09359e856e51aa`, under `Workspace` |
| `Maroti` | [MarotiOrdersOfPrimitiveGroups](https://github.com/mahdi-jfri/MarotiOrdersOfPrimitiveGroups/tree/024b9e6b063e6f74f60025cf52f70a0578f1eca0/Maroti), `024b9e6b063e6f74f60025cf52f70a0578f1eca0`, under `Maroti` |
| `CFSG` | [AxiomMath/CFSG](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG), `a41915e0ff87cecea74bdae2913db9b498a39c90`. The reference IDs in C come from [the graph dependency](https://github.com/AxiomMath/CFSG/tree/b78a4e29973b8eaa19bd9f951f597338d80ff356/CFSG), `b78a4e29973b8eaa19bd9f951f597338d80ff356`. |

From the directory containing this file, substitute the three repository paths and choose a previously nonexistent output directory in place of `survey`. The other input ranges and test groups are specified in the scripts. D imports the adjacent `recognize.py` for three permutation operations. No script uses randomness.

```sh
python -B -X utf8 Checks/survey.py GI Maroti survey
python -B -X utf8 Checks/models.py CFSG
python -B -X utf8 Checks/arithmetic.py
python -B -X utf8 Checks/recognize.py
python -B -X utf8 Checks/normalized.py
python -B -X utf8 Checks/Rev2.py
python -B -X utf8 Checks/Rev3transport.py
python -B -X utf8 Checks/Rev3generators.py
```

For a successful run require exit status zero and compare the full standard output with the linked text, normalizing CRLF to LF. For S also compare the three generated table digests. A new run uses another fresh directory. The historical in-memory mutation tests below leave every release file unchanged. Counts marked as counterexamples or rejected trials belong to the expected successful run.

## Source comparison

### S. Source and import survey

[Program](Checks/survey.py) · [Output](Checks/survey.txt) · [Uses in the paper](graph.tex#L151-L165)

The source set consists of all regular mode `100644` Lean blobs in the two indicated trees. The program strips nested block comments, line comments and ordinary quoted strings while retaining line numbers. Its traversal starts at `Workspace.Assembly.Main`. The import pattern takes the first matched module on a line and follows only the `Workspace.` and `Maroti.` prefixes. All matched imports from visited files, including external ones, enter the import table. On non-import lines the five regular-expression families at lines 13–20 record distinct matched tokens per line and family. The output files are tab-separated UTF-8, LF terminated, with no header. Their row orders are determined by lines 121–135.

| Generated file | Fields in order | Rows | SHA-256 |
| --- | --- | ---: | --- |
| `sources.tsv` | dotted module, Git object ID, byte count, line count, raw SHA-256, reached bit | 2516 | `5e625158ef0aec69681975719fbc03a7e0aa4b840155df92cfad982c7b778fc1` |
| `imports.tsv` | reached module, matched import | 5100 | `eee2a91f1470c08efb0d79a1e79799b12c5136ed326cb112a289cb6f1004b847` |
| `events.tsv` | reached module, one-based line, family, token | 4755 | `23bd4d8f4f43050ebe6f58db597880ed1cedc98fff1a6de934f0173ce107bbf4` |

The survey reached 2287 of 2420 Workspace modules (455386 lines) and 95 of 96 Maroti modules (43106 lines). Counts for `real, closure, recursion, choice, check` are $(4458,0,136,84,0)$ and $(53,0,2,22,0)$. The first category includes the token `ℂ`. These are inspection aids. Zero matches cannot exclude a hidden dependency or establish a derivation. Empty trees, malformed blob responses, missing reached local imports and an existing destination are error conditions. The first record reports two identical generations. No independent parser test is claimed.

### C. Model and data identity

[Program](Checks/models.py) · [Output](Checks/models.txt) · [G1 §5](Notes/G1.md#L69-L118) · [Application C1](Notes/Review1.md#L5-L25)

The script reads **only** the later Axiom revision. The classification input is the separate [internal paper](../cfsg-transfer/Work/Papers/transfer.tex) at `21115db5cceb25fff3bce4fcfbb27600ee69eb6c`. Its ten reference object IDs and line counts are literal inputs at lines 14–25, also preserved in G1 §5. For each named file compare the Git blob ID of the indicated prefix retaining line endings. Remove the final LF of `Open/StatedDefs` to match the older bytes. Eight prefixes concern definitions, the other two the first 4382 lines of each Baby Monster row list. For the 38 distinct data names in `Blueprint/NativeSporadic.lean`, sort by name and hash the concatenation of `CFSG/Blueprint/Data/<name>`, tab, Git blob ID and LF in UTF-8. The expected SHA-256 is `077ffd43d2ef1163b2ddc6f5c8867095529ce4cb32eaf0d9ddac3df54323e7cf`. For an independent comparison of the reference side use the older pin and the same prefix lengths, blob convention and data paths. The recorded negative test changes the Catalog prefix ID from initial `1caa` to `2caa` and fails at `Blueprint/Catalog`.

All ten prefixes and 38 data objects match. This result applies to the specific model definitions in [G1, catalogue and Schreier](Sections/G1.tex#L9-L71). Isomorphism transport and the classification argument are required separately. In particular the comparison cannot certify local group calculations from other revisions. The fixed sporadic applications use [the classification comparison, §2](../cfsg-transfer/Work/Transfer/T30/Edition.md) and [Review2, M1.1](Notes/Review2.md#L16-L24). There the ordinary theorem proves bounded implications for all actions with $5\le s\le |T|$ for each fixed $T$. This is a proof that closed evaluations succeed. No run enumerated all those actions.

## Integer comparisons

### A. Splits, progress and phase accounting

[Program](Checks/arithmetic.py) · [Output](Checks/arithmetic.txt) · [Arithmetic notes §7](Notes/G4.md#L135-L145) · [Resource proof](Sections/G4.tex)

All tests use integers. For $b=A/B$, the table entry $j=u_b(x)$ verifies $A^j\le x B^j$ and $x B^{j+1}<A^{j+1}$. Integer roots are bracketed by adjacent powers. Write $u=u_2$ and $L(x)$ for the bit length of $x+1$.

| Procedure | Inputs and checked result | Use |
| --- | --- | --- |
| A1 | All $2\le s\le65536$ and $2065\le q\le65536$ at the rounded $3s/4$ and $9q/10$ successors. The respective $4/3$ and $10/9$ floors drop and are bounded by $3L$ and $7L$. Binary floors miss 43682 and 56431 drops, first at $3\to2$ and $2276\to2048$. | `g4:base`, `g4:terminate` and `g4:mass`. |
| A2 | For $2\le d\le128$, positive $a,b$ with $ab\le d$, and $0\le c\le d$, give children the largest allowed caps $\min(a,c),\min(b,c)$. All 3370359 cases pass the rank, moment and conditional cap-sum inequalities. | [Actual subdivisions](Sections/G3.tex#L226) and [G4](Sections/G4.tex#L191-L227). |
| A3 | $N=2^k+t>2^{128}$ for $128\le k\le256$ or $k=511,512,513,1024$, $-3\le t\le3$. All 927 cases satisfy the support, binomial and next-phase tests on $\lfloor N^{1/5}\rfloor,\lfloor N^{2/5}\rfloor,1+\lfloor(N^9-1)^{1/10}\rfloor$. Also $2064!\le2^{24768}<2^{24953}$. | `g4:base` and `g2:dispatch`. |
| A4 | For $1\le j\le65536$ compare $100000j-16$ with $72000j+4$ and $400(j+1)+361c$ with $400c$ for $c=16(j+1)$. Test $2^r r!$ and the corresponding exponent loss for $2\le r\le512$ at $l=r+1$. | `g4:mass` and `g4:total`. |
| A5 | For every prime $p\le47$, $a\in\{3,5\}$ different from $p$, and $1\le d\le64$, sum $v_a(p^i-1)$ over $i\le d$. The order formula and bound $2u(p^d)$ agree in all 1792 tests. Also $6\lfloor k/5\rfloor\ge k$ for $64\le k\le65536$. | `g4:sigma` and [the separate resource estimates](Notes/ResourceCheck.md). |

**Counterexamples.** Here $Q=\sum_{d_i>1}u(d_i)u_{10/9}(\max(c_i,2))$ for ratio and cap pairs $(d_i,c_i)$. With caps two, replacing ratios $7,7$ by five twos decreases the real moment and rank but raises $Q$ from 24 to 30. Even at unchanged ratios $8,9$, changing caps $2,8$ to $4,4$ raises $Q$ from 75 to 78. Neither example asserts reachability. The [required stronger invariant](Notes/G4.md#L55-L58) assigns each new interval to a specific parent with the product of its descendants' ratios at most the old ratio. The separate [flag example](Notes/PhaseAudit.md#L56-L64) is symbolic. At $q=2^{130}$ the earlier digits can tie and a free choice of the new flag could raise a digit from two to four. The actual column constructor copies the flag, giving two to one. The constructor is checked in the proof.

### Rev2. Product bounds and affine valuations

[Program](Checks/Rev2.py) · [Output](Checks/Rev2.txt) · [Review and negative cases](Notes/Review2.md#L133-L147) · [G2](Sections/G2.tex#L281-L399)

For $2\le m\le200$, $1\le k\le\lfloor m/2\rfloor$, check complement symmetry. In the range $m+2\le(k+1)^2$ set $x=\binom mk$. There are 4386 cases with $k^4\le m^3$ and 4002 others. Check $m!\le x^{8k}$ throughout and $m!\le x^{2k}$ in the second class. The 33552 tests for $1\le r\le4$ check $8k+r\le9u(x^r)$. Four supplementary comparisons use the listed Mathieu orders at degrees $11,12,23,24$ against $s^{2u(s)-1}$. The [fixed-family proof](Sections/G2.tex#L47-L83) handles the other possible degrees. The affine test takes $p=2,3,5,7,11,13,17,31,127,257$ and dimensions 1 through 128. The odd primes give 1152 checks at 2, and $p=2$ gives 128 at 3. Direct division tests the term estimates in `g2:transitive`. For odd $p$ the cumulative valuation $v$ through dimension $i$ gives $2^v\le (2(p+1))^i$, and for $p=2$ the valuation at three satisfies $v\le i$.

At $m=2^{21}$ the natural action written on $(m-1)$-sets passes a false fallback test using the raw subset size. The lower binary exponent 20971520 for $m!$ exceeds the dispatch exponent 11004273. Taking the smaller of the two complementary sizes avoids this. A three-cycle of coordinates accepts $(2,0,1)$ and rejects $(1,2,0)$, detecting use of the forward map where the output subscript requires the inverse.

## Permutation actions and transporters

### B. Stabilizer chains and product recognition

[Program](Checks/recognize.py) · [Output](Checks/recognize.txt) · [Examples](Notes/G5.md#L85-L103) · [G5](Sections/G5.tex#L39-L221)

Products act by $(gh)(i)=g(h(i))$. On four letters fix base $(2,1,3,0)$. For all 576 ordered pairs of generators and the empty list, compare each level with the pointwise stabilizer in the explicitly generated group. Test the orbit-size product, all 24 membership queries per instance and the ordered factors on success. The empty base at degree zero also passes. Negative membership is included. The expression graph for constructive membership is implicit in this test.

On $r$ copies of the $k$-sets of $m$ letters use independent alternating groups and cyclic rotation. Relabel points by reversing the odd-indexed lexicographic entries before the even-indexed entries. Give only the generators to the reconstruction. Compare its directions and the families of stars pulled back from each quotient with incidence on the original point list.

* The cases $(m,k,r)=(5,1,1),(5,1,2),(5,1,4),(8,2,1),(8,2,2),(15,3,1)$ force recovery even though an early exit is available.
* The cases $(25,1,1),(13,1,2),(21,2,1)$ meet the recognition threshold. The output bit compares $(m!/2)^r r$ with $d^{1+u(d)}$, where $d=\binom mk^r$. The recursion's separate enumeration guard accepts equality at $d^{24953u(d)}$.
* All nine recover $r$ directions and every star. The boundary $(7,2,1)$ gives valencies $10,10$ and rejects a unique least orbital. The tests concern reconstruction. The final checks on arbitrary candidates, including membership of the single-coordinate three-cycles, are proved in `g5:cameron`.

### D. Normalized intersection

[Program](Checks/normalized.py) · [Output](Checks/normalized.txt) · [Orientation and callers](Notes/G5.md#L48-L64)

Generate all subgroups of $S_n$ by adjoining elements and taking closure, $0\le n\le4$. For every ordered pair with $H$ normalizing $G$ compare the paired group with $\{(h,hg):h\in H,g\in G\}$ and the first projection of the kernel of the second projection with $K=H\cap G$. For every $x\in S_n$ and every lift $x^{-1}=ug$, compare $Ku^{-1}$ with $Gx\cap H$. Indeed $u^{-1}=gx$ and any two answers differ on the left by $K$. Absence of a lift must agree with an empty intersection.

| $n$ | Subgroups | Cases | Nonempty |
| ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |
| 2 | 2 | 8 | 7 |
| 3 | 6 | 144 | 94 |
| 4 | 30 | 7632 | 2887 |

For example, $G=1,H=S_3$ and a three-cycle $x$ distinguish $u^{-1}$ from $u$. This check covers the normalized use of [the paired construction](Sections/G5.tex#L80-L85), with the normalizer named $H$ in the script. No general polynomial-time coset intersection is inferred.

### Rev3transport. Compatibility of local choices

[Program](Checks/Rev3transport.py) · [Output](Checks/Rev3transport.txt) · [Full input tables](Notes/G3.md#L134-L196) · [Review](Notes/Review3.md#L65-L76)

1. **Rows.** Take the seven lists of five ternary words at lines 60–63, initially translated by $(0,1,2,1,1)$. For each $c=0,1,2$ enumerate the 9720 operations given by an even permutation of the rows, $e\in\{0,1\}$ and $b\mapsto(-1)^e b+a_i$ with $\sum_i a_i=ec$ modulo three. For each $e$ the outputs agree with the independent rotation-type, parity and sum tests of [the terminal argument](Sections/G3.tex#L504-L587). The printed tuple counts distinct outputs, common multiplicity, candidates and extra acceptances on dropping parity or the sum respectively. For the first list the last two counts are 9720 and 19440. The recorded in-memory replacement of `+s*e*lift` by `+0` fails at the first list with $c=e=1$.
2. **Common translation.** All $16^4$ ordered comparisons of two tagged subsets of $\mathbb Z/4$ on each side use exchange, common sign and common translation. Independent profile matches allow 5046 pairs. The [common correction](Sections/G3.tex#L452-L502) cuts this to 2638. Testing $w_0-w_1\in B_0+B_1$ for translation cosets $w_i+B_i$ and returning the full coset modulo $B_0\cap B_1$ recovers all 4096 maps, avoiding 2408 false positives.
3. **Rectangles.** On two-subsets for $m=16,65$, fix $\{0,1\}$. Take rows disjoint from it and columns meeting it once. The two areas are 2548 and 246078. The row sum is four, column sums 13 and 62, largest equal-row class one. The code tests regularity, multiplicity, $4w>3q$ and $16w|R|\le3q^2$. To specify the scope of the coherence remark in Review3, equal intersection size characterizes an orbital of $S_m$ by matching the four membership classes of a pair. Such a permutation bijects the sets of intermediate vertices of each color pattern, proving coherence. The two runs test the resulting rectangles only.

### Rev3generators. Recovery of whole solution sets

[Program](Checks/Rev3generators.py) · [Output](Checks/Rev3generators.txt) · [Review](Notes/Review3.md#L65-L76)

* At [the row kernel](Sections/G3.tex#L561-L567) use the order-eight group of the square generated by $x\mapsto-x,1-x$. Its generator images form a basis of the elementary abelian quotient of order four. The two lifts of a basis of $2\mathbb Z^2$ are identities. They generate order one, missing the order-two kernel. Adjoining the local subgroup restores it.
* At [the rectangle projection](Sections/G3.tex#L910-L935), for each degree 5 through 8 use all $64^2$ pairs of binary $3\times2$ matrices. The permitted even permutations preserve the row and column sets. Split by row parity. In degree order the permitted groups have sizes $6,6,12,36$ and the numbers of nonempty answers are $312,312,420,420$. Omitting differences of representatives misses $56,56,276,276$ answers. Restoring all even extensions of the restriction on the rows strictly enlarges $0,312,420,420$ answers respectively. These small instances test the projected coset and the covering step, below the branching threshold.

[Review5, R5.F1](Notes/Review5.md#L91-L99) distinguishes the scalar image field from a larger supplied field. [The affine audit](Notes/AffineAudit.md) gives the subgroup and lift arguments. These are symbolic checks. The [affine and integral routines](Sections/Primitives.tex), the [count of calls](Sections/G4.tex#L365-L493) and the [fixed-machine argument](Sections/G5.tex#L411) require their mathematical proofs even on inputs far outside the enumerated ranges. The examples above isolate local mistakes that a test of mere existence or group order could miss.
