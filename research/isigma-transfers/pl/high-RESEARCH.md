# Research guide to bistellar moves and handle cancellation

19 December 2026 UTC · Intended version `pl-high-isigma1-v1.0.0`

[Paper](high.tex) · [Edition, proof checks and SHA-256](high-EDITION.md) · [Project](PROJECT.md)

The output is a single primitive recursive construction, in the sense of a provably correct witness function, on certified homotopy spheres in dimensions $d\ge5$. The inputs are $(d,K,w)$, including the link paths, edge reductions and integral change of basis. The witness gives the whole path from the supplied triangulation to a simplex boundary by relabellings and valid bistellar moves. The [current introduction](high.tex#L28-L114) explains the passage from the proof in $I\Sigma_1$ to existence of one such function. No evaluated program or useful running time is claimed.

For the shortest reconstruction, read [H](H.tex) through the marked product theorem, then its two applications at a single puncture and its double. At five read [E](E.tex) in the order of the paper, retaining the double's two boundary markings. Use the last paragraph of E to return to the earlier criterion. Read the two arithmetic propositions with [the proof of conservation and extraction](../vojta/V2.tex). The [arithmetic check, §§1–3 and 6](Review/conservation.md) also explains how to isolate a primitive recursive output for the intermediate marked filling. All arguments involving compact names have to finish before applying conservation to a numerical assertion.

## How the problem reached this form

The public research references below use `6edd00c8bd8b5f804e899241593ad09293353378` in `elliotglazer/peano-proofs`. Keep the text of the relevant version beside its findings. The original PA project and this transfer have distinct proof obligations.

* [PL four v1.27.0, §§3–4][pl4] supplies the starting finite PL language. Its [research notes][pl4old], [verification][pl4ver] and [findings][pl4find] retain the development files. The dimension-four obstruction is outside this paper. A four-dimensional link in H already has a sphere model from the input or from a product chart.
* [PL spheres v1.29.0][pp] supplies the precise [predicate][pp1] and [last inference][pp32]. See [project][project], [development][guide], [findings][find], [applications][ppverify] and [inventory][man]. For the two directions of the comparison of labels and witnesses read [the predicate review][pred], [witnesses][pword], [uniformity][puni] and [controls][ptest]. A new triangulation of a homeomorphic space alone will not pass that test.
* In the 17 December PA work, [H1][h1] and [H2][h2] preceded [H3][hwork]. Compare the [statement][hq], [moves][hm], [disks][hd], [handles][hh] and [criterion][hfive] with the [working history][hprior] and [objections][hver]. Removing both end collars at the start left a vertical one-handle with one foot. Including the outgoing faces fixes the filtration and must also work after reversal. A single primitive row of the intersection matrix permits clearing one handle at a time. Trying to diagonalize the entire matrix geometrically would require control of many unwanted intersections. The [uniformity review][hu] treats [exchange order][huword], [marked Whitney disks][hud], [cancellation][huh] and [the final applications][huj].
* At $d=5$ the ordinary handle proof would have to separate pairs of two-disks in a four-dimensional level. A new hyperbolic pair can absorb one intersection while putting another on its partner. The inverse-cobordism approach does not identify the missing point by a PL chart. A bounded-valence method would need a controlled extension across precisely the difficult last links. These investigations are in [the original five-dimensional discussion][hprior]. The successful argument starts instead with the filling of the **double** by a product. It produces an embedded collar on the puncture. A second, newly constructed filling is required for the original input.
* [F1–F4][fprior], including [three earlier snapshots][fhist], [the final collection][fwork], [applications][fver], [findings][ff] and [adversarial checks][fadv], developed the [sweep][fc], [collar][fcol], [fixed homotopy generators][ffix], [framed level][flev] and [surgeries][fsur]. [PH-05][ph] exhibits a planar parallel-edge diagram capping to a torus. The tree condition on **both** resolutions is essential. [PH-01–10][phall] follows the other model choices. The [HF comparison][hfroot] includes [fixed targets][hffix], [the projection and surgery correction][hfgeom], [tables][hftab] and [rechecking on the combined text][hfass]. [The further reading][fsroot] covers [joins][fsjoins], [fixed applications][fsfix] and [the integral pairing][fsgeom]. In particular individually primitive zero-pairing vectors can span a sublattice of index two in a maximal isotropic summand.
* [The assembly history][jn] retains [J1][j1], [J2][j2], the [assembler][jdrv], [edit list][jed], [source map][jmap] and [final split][jend]. The [PA replay record][r33] specifies the earlier file bindings. The PA induction on every possible input of smaller rank and its unrestricted compact constructions still required new arguments in the weaker theory.

The [first study](FEASIBILITY.md) and [P1 in the original findings](../FINDINGS.md) record this last problem. The early project snapshot `0edd90f95f5d3c9b582be00ca9c4c1b9f97ed9a9` belongs to the study history. Its estimates and scope predate the completed two parts. The study considered the [ERH conservation route][erh]. The present text uses the separate [Vojta manuscript](../vojta/vojta.tex) only for the arithmetic propositions `V2:conserve` and `V2:witness` in [its §2](../vojta/V2.tex). See its [research guide](../vojta/RESEARCH.md). No geometric result from that paper is needed.

## How the transfer was made

### H. The variable dimension

[Original notes](H-notes.md) · [H01–19, sources and findings](H-record.md) · [Revised proof](H.tex) · [References](H-bib.tex)

The idea from the first study was to order the requests twice. When preparing an exchange, its final facet list and its PL identification by a common stellar subdivision are known before its trace. Thus all smaller residual links on a path, even the ones needed to create new labels, can be requested in one descending calculation. The return calculation concatenates traces at endpoints fixed in advance. A subdivision inserted because $D$ occurs outside the old star affects **both** sides of the exchange. Merely seeing that $D$ is absent in the residual link fails the ambient test. The same order of requests works for marked remainders of links. For a Whitney disk it works when the supports of all smaller moves can be separated before calling the lower operation.

The low ends of that last assertion are subtle. In the $(3,3)$ descent one can first establish the full two-dimensional sheet procedure, move the other sheet, and use one inverse at the end. At index two of a handle cancellation one needs a filling of the displaced loop in the actual deleted-belt complement. The old exterior and the other replacement pieces give such a disk after the part in the new tube is pushed to the rim. With these inputs the product argument uses positive finite records for each passage through the marked cobordism. A Euclidean reduction on the upper handles needs an integral unit. The revised proof obtains a primitive by passing through the quotients of the filtration.

| Reading and retained supplement | What to check when resuming |
| --- | --- |
| [Common PL calculus](Review/common-calculus.md) and [dimension bounds](Review/dimension.md) | Ratios on nonconvex chart overlaps, both marked remainders, inherited link models and the two sides of a stellar path. The optional move bound includes the matched subdivisions. Along a chain of residual exchanges the remaining path lengths do not increase. Removing those size parameters would change the result. |
| [Whitney operation](Review/whitney.md) and [optional simultaneous proof](Review/whitney.tex) | Keep the arcs off the other marked sheets, prepare their fillings with compact clearance, and check which sheet is fixed on return. In the four-dimensional level the annulus argument avoids a graph. It requires no pairwise disjointness of all filling triangles. |
| [Handle application](Review/handles.md) | Read the ordered bridge word before sliding. Carry the relative chain contraction, including the cap at the reversed end. In dimension six both sweeps use the index-two case. Apply the product theorem to the punctured filling only after both relative tests have been checked. |

Other papers use parts of this calculus. For the hypotheses at those uses, see the [three-dimensional return](Review/reconstruction.md), [earlier restart check](Review/restarters.md), [order of the numerical argument](Review/order.md), [four-complex certificate](Review/exceptional.md), [framed motions](Review/motions.md) and [negative-trace comparison](Review/negative.md). In particular, removing a cone from an identified sphere in a reconstruction uses a given ball. The lemma cannot recognize either side of an arbitrary separating wall. These are separate consumers of the shared procedures. Their lower-dimensional conclusions do not enter the present theorem.

### E. The fixed dimension with variable input

[Original notes](E-notes.md) · [E01–27, sources and findings](E-record.md) · [Revised proof](E.tex) · [References](E-bib.tex)

1. **Diagrams.** A fixed target and degree leave the lengths and coefficients of the input chains free. The [previous relative comparison][stable] entails further inductions, and a fat realization gives even a degenerate constant simplex a new cell. Work instead with simplices labelled on a locally ordered triangulation. Make a single collar for each lower face. For a cycle the collar terms cancel. For a relation, lift from normalized to unnormalized chains before joining matching patches by tubes. Erasing all degenerate patches first would lose the prescribed boundary. The bar calculation then needs a loss of two degrees after transfer because the next homotopy can add one. A shuffle that would lose just one already has a repeated ordinal on the part where the twist is evaluated.
2. **Events.** A sign elimination procedure in variable degree was considered in the initial study. Four-point jet interpolation and finite polynomial avoidance exclude the bad configurations. Inverse tests produce a cover by regular and single-event intervals, so a mesh can be chosen without deciding equality of event names. The comparison signs come from chart changes supported in the interiors of both solids. In closed sewing both contributions add. The partner of $x$ is therefore $-x-d$ with the chosen reference offset $d$. Construct all partial surfaces before the first sequence of chart choices. Freeze one reference chart on each. Store the integer combinations of the local relations with witnesses of the required paths. The resulting induction never has to test that two diffeomorphisms lie in different components.
3. **Smoothing.** A narrow band disjoint from the isolated vertices suffices. Smoothing the vertices of the five-dimensional shell too would call for an angular assertion on $S^4$. The four actual rounds end on $S^3$. Near a lower face the distant facets must drop out of the scale function exactly to preserve homogeneity. For rational approximation restrict to transverse affine slices and retain the radial direction in the larger incident face before taking a unit section. Value control alone does not preserve injectivity. Even a small Lipschitz difference between $R$ and $Q$ can become large under left composition by a creased $Q^{-1}$. Interpolating on the target by $Y=R+\chi(Q-R)$ gives a small displacement of $YQ^{-1}$, with all inverse differentiation confined to the smooth band.
4. **Filling.** The level in a nineteen-disk yields a framed six-manifold with the required smooth boundary. Produce the PL identification of its rim separately from the cylinder used to compute the relative groups. First kill normal generators of the edge group, then all integral second homology generators in the resulting model. Freeze the last PL projection before the third homology calculation. For a tube with inverse bound $L$ choose the interpolation mesh afterwards. Its small error on **image secants** is at most $17/64$, independently of $L$. Individual representatives have normal three-disk products. A complete symplectic basis gives the primitive half to separate and its dual half to test surjectivity. The final surgeries need orientations and the unchanged exterior marking. No stable framing must cross them.

| Reading and original supplementary material | Scope |
| --- | --- |
| [Homotopy and finite chains](Review/homotopy.md), [cylinder calculation](Review/homotopy.tex) | Multiplicity and sign at repeated faces, the kernel filler and the two filtrations, the cylinder of a noninjective map and its explicit comparison. The whole rim remains marked. |
| [Published sources and parameters](Review/parameters.md) | [Hatcher's theorem][sm] at $k=0,1$ on the fixed models and comparisons. [The group entries][at] and [corrections][err] give exactly the two degrees for $SO(6)$ and the fifth stable stem. The fixed successful finite tests are provable numeral instances. The proof for arbitrary inputs first reduces them to these instances. |
| [Smooth comparison and sweep](Review/smoothing.md) | The near-diagonal conditions, two permissible resolutions, regular tails, chart transport and simultaneous uses in the normal fan. The optional clarifications in §8 are retained here. |
| [Shell and marked rim](Review/shell.md) | The slice restriction, small interpolation error, closed double for the tube exterior and inverse on rational subdivisions. The initial counterexample to left composition remains instructive after the repair. |
| [Surgery and filling](Review/fillings.md) | The sign on the PL fiber, inward push of a finished tube, inverse fan at a creased crossing and top-degree comparison by primitive rim cycles. This also gives a second proof in upper degrees by the two replacement sequences. |

## Recovery and edition boundaries

The 19 December [H notes](H-notes.md) and [E notes](E-notes.md) contain the original authors' mathematical calculations. This guide and the [edition checks](high-EDITION.md) are later editorial work. The active proofs are the two revised TeX files used by the master. The project bibliography and proofs can be read from those sources alone together with the cited arithmetic and ordinary inputs.

* The [first complete H](H/initial.tex) is a **recovered copy**. Reversing [six documented changes](H-notes.md#draft-recovery-and-reuse) gave the recorded digest. [The reconstruction instructions for the still earlier prefix](H-record.md#earlier-working-prefix-and-supplement) preserve the original bend calculation and give the precise cut and replacement. The quantitative supplements on the link recursion are later additions. The original H author check left construction of an arbitrary filling open. Read the [subsequent application check](H-record.md#assembly-check-after-the-five-dimensional-addition) at its own E revision.
* The [first complete E](E/initial.tex) is preserved for comparison. The later proof includes the normalization and total signs, fixed versus variable names, transverse slices, the target interpolation, the orientation block, the direct mixed-prism homotopy, the closed double for the tube, the inward push and the reverse fan degree. The [filling review](Review/fillings.md#evidence) distinguishes the original, intervening and revised sources. Earlier working prefixes and every intervening state are not separately supplied in these two draft folders. Some are identified by digests or preserved passages only. No conjectural reconstruction of missing passages is used as evidence.
* The earlier master announced a result at $d\ge6$ and a criterion at five. The current one includes the full result at five. Compare the [earlier boundary](H-record.md#evidence-and-status) with the [current assembly](high.tex). All previous reviews retain their version-specific limits. The [current reading](high-EDITION.md#versions-read) covers the final H and E proof texts together and identifies the records used. This folder preserves research material. There is no inference here that an intended version has been released.

## Computations, replay and continuation

The transfer introduces no empirical test or numerical program needed for its proof. For the current paper compare the SHA-256 values by the code in [the edition](high-EDITION.md#versions-read). The edition also describes the source name check and its controls. Read [the master](high.tex) with [H](H.tex), [E](E.tex), [H references](H-bib.tex) and [E references](E-bib.tex) in one directory. Follow the two rows of requests and answers on symbolic inputs in H. In E trace which objects are fixed before arbitrary diagrams, then which remain fixed after cutting or changing a representative. The final matrix must test the original $K,w$ and the entire returned trace. Typesetting does not check these steps.

The earlier PA diagnostics remain reproducible at the public pin. These are saved historical experiments, outside the current mathematical reading. Use their own inputs and outputs. The original H, F and auxiliary controls used Python 3.9.6 with the standard library. The [combined replay][r33] used CPython 3.12.14 and covers other dimensions too.

| Archive | What the control can detect |
| --- | --- |
| [Predicate programs and reports][predtree], [specification][ptest] | Malformed certificates and failures of the shared face, link, witness or label interpretation. |
| [Move generator][hprog], [output][hlog], [block test][hbprog], [output][hblog], [ambient test][huprog], [output][hulog] | A corrupted move, a missing foot on a vertical edge and a residual exchange obstructed outside the link. See [H3][hver] and [HU][hu]. |
| [Event generator][fp], [output][fl], [second generator][fcp], [output][fcl], [assembly check][fap], [output][fal] | One- and two-node rotation systems, the parallel-seam torus and a wrong criterion reference. See [the two model tests and the build instructions][fchecks] for dependencies and saved versions. |
| [HF program][hfd], [report][hfdl], [FS program][fsp], [report][fsl] | The excluded twist degree, corner orientations and the index-two lattice example. See [the parameter ranges][hfroot] and [the second set of controls][fsroot]. |

From the root of a separate checkout of that public revision the documented commands are

~~~sh
python3 -E -B -X utf8 research/pl-spheres/join/assemble.py --verify releases/v1.29.0/pl-spheres.tex
python3 -E -B -X utf8 scripts/check_spheres.py
~~~

The [checker][checker] has a fixed list of programs. The [replay record, R33-K3–5][r33] explains its source-map comparisons, saved-output tests and deliberate wrong targets. The old F4 auxiliary-file checks require the historical builds described in [C2][fchecks]. No such program prints a complete system of homotopy fillings or proves the universal claims of this transfer.

To continue toward an executable construction, first specify verifiers for the fixed models of `E:fixed` and the generating diagrams of `E:targets`. Retain the positive margins and the actual projection fillings. Next extract the two finite row procedures in `H:rows` and compare the output with the full-link and global-absence clauses after each concatenation. Explicit sizes for the fixed ordinary witnesses, a practical bound on the trace, formal derivations and recognition from an uncertified $K$ are outside the present result. The dimensions below five have separate papers under the [project plan](PROJECT.md).

[pl4]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L475-L1257
[pl4old]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl4/RESEARCH.md
[pl4ver]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl4/VERIFICATION.md
[pl4find]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl4/FINDINGS.md
[pp]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex
[pp1]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L246
[pp32]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L10208-L10235
[project]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/PROJECT.md
[guide]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/RESEARCH.md
[find]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/FINDINGS.md
[ppverify]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/verification/pl-spheres.md
[man]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/SHA256SUMS
[pred]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/README.md
[pword]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/witnesses.md
[puni]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/uniform.md
[ptest]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/CONTROLS.md
[h1]: https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/history/01
[h2]: https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/history/02
[hwork]: https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high
[hq]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/common/statement.tex
[hm]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/moves.tex
[hd]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/disks.tex
[hh]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/handles.tex
[hfive]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five.tex
[hprior]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/RESEARCH.md
[hver]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/VERIFICATION.md
[hu]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-uniform/README.md
[huword]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-uniform/moves.md
[hud]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-uniform/whitney.md
[huh]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-uniform/handles.md
[huj]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-uniform/join.md
[fprior]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/RESEARCH.md
[fhist]: https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/history
[fwork]: https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work
[fver]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/VERIFICATION.md
[ff]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/FINDINGS.md
[fadv]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/ADVERSARIAL.md
[fc]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/cerf.tex
[fcol]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/collar.tex
[ffix]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/fixed.tex
[flev]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/level.tex
[fsur]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/surgery.tex
[ph]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-audit/price.md#L57-L67
[phall]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-audit/price.md
[hfroot]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-fixed-review/RESEARCH.md
[hffix]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-fixed-review/fixed.md
[hfgeom]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-fixed-review/geometry.md
[hftab]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-fixed-review/tables.md
[hfass]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-fixed-review/assembly.md
[fsroot]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/five-skeptical/RESEARCH.md
[fsjoins]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/five-skeptical/joins.md
[fsfix]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/five-skeptical/fixed.md
[fsgeom]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/five-skeptical/geometric.md
[jn]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/join/RESEARCH.md
[j1]: https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/join/drafts/01
[j2]: https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/join/drafts/02
[jdrv]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/join/assemble.py
[jed]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/join/revisions.py
[jmap]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/join/drafts/02/pl-spheres.tsv
[jend]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/join/end.tex
[r33]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/verification/r33/README.md
[erh]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L195-L217
[stable]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.0.0/316.tex#L3081-L3321
[sm]: https://pi.math.cornell.edu/~hatcher/Papers/SmaleConjecture.pdf#page=1
[at]: https://pi.math.cornell.edu/~hatcher/AT/ATch4.pdf#page=47
[err]: https://pi.math.cornell.edu/~hatcher/AT/corrections.html
[predtree]: https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit
[hprog]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/audit.py
[hlog]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/audit.txt
[hbprog]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/audit_blocks.py
[hblog]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/audit_blocks.txt
[huprog]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-uniform/ambient.py
[hulog]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-uniform/ambient.txt
[fp]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/audit_models.py
[fl]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/audit_models.txt
[fcp]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/challenge_models.py
[fcl]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/challenge_models.txt
[fap]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/audit_assembly.py
[fal]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/audit_assembly.txt
[fchecks]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high/five-work/CHECKS.md
[hfd]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-fixed-review/diagnostics.py
[hfdl]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/high-fixed-review/diagnostics.txt
[fsp]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/five-skeptical/controls.py
[fsl]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/five-skeptical/controls.txt
[checker]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/scripts/check_spheres.py
