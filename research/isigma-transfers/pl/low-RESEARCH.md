# Research guide to the three low-dimensional sphere tests

**19 December 2026 UTC · Intended version `pl-low-isigma1-v1.0.0`**

[Edition and exact hashes](low-EDITION.md) · [Paper](low.tex) · [Proof](L.tex) · [Original notes](L-notes.md) · [Author checks](L-record.md) · [Separate mathematical review](Review/low.md)

## The problem and the result

The question is whether first-order $I\Sigma_1$ proves that a finite coded simplicial complex with a passing combinatorial homotopy sphere certificate has a legal bistellar trace to the boundary of a simplex. This paper treats one numerical dimension variable restricted to $0,1,2$. It gives primitive recursive choices of both witnesses from the complex. A pure complex qualifies precisely when it has two vertices at zero, is a cycle at one, or has connected edge graph, cyclic vertex links and Euler characteristic two at two. See [Theorem 1.1 and the output bounds](L.tex#L69-L99).

The wider [PL project](PROJECT.md) concerns all dimensions. Its other cases are separate. The [original study](FEASIBILITY.md) surveyed the positive problem outside dimension four. Its later extension to the negative case at four did not alter the definitions here. Use the [edition record](low-EDITION.md) for the verification scope of this paper. Older assessments retain the scopes and versions at which they were made.

## From the PA proof to the current construction

**17 December 2026.** All public sources linked below are pinned to Peano Proofs revision `6edd00c8bd8b5f804e899241593ad09293353378`. The [L0 proof][l0], [A4 proof][a4] and [combined v1.29.0 proof][oldproof] use ranks over the binary field for the surface filling. Proposition 3.1 gives $n-3$ graph exchanges and at most $3(n-4)$ surface exchanges. The [statement][language] fixes the arithmetic input and output, with arbitrary submitted lengths and names. The [earlier history][history], [claim checks PL-L01–02][checks], [witness analysis PL-PC01–06][witnesses], [topology check LT-01][finite] and [assembly findings PL-JF1][findings] document this stage.

Three public diagnostics are useful for comparing conventions. The [move experiment][mt] has [source][mp] and [output][mo]. The [small surface experiments LT-D1–2][st] have [source][sp] and [output][so]. The [numerical certificate controls PL-PD1][ct] have [source][cp] and [output][co]. They address the earlier proofs, without supplying any computation for the new theorem.

**19 December 2026, first reduction.** The [feasibility study, finite cases](FEASIBILITY.md#the-finite-cases) distinguished a primitive recursive test from a successful builder. [P1](../FINDINGS.md) records the original question. A proof by induction asserting that every input of a smaller size admits a trace can quantify universally over arbitrary labels and witnesses. Bounding all those inputs by the number of vertices fails even for a triangle with very large names. [L.N1](L-notes.md) proposes following a single execution. The actual [§1.1](L.tex#L100-L159) includes the elementary list extension argument suggested by [the contemporary arithmetic notes](../vojta/V2.tex#L27-L59). The last paragraph of the [main proof](L.tex#L439-L457) applies that argument to the computed prefix, with two flip slots and one deletion slot per round. The backward verification of a supplied trace has its own bound.

**19 December, integral witnesses.** [L.N2–3](L-notes.md) give the original working argument. Counting binary fillings would establish the flip lemma but would leave the signed bases and loop reductions to be constructed separately. For the stronger result, choose any primal spanning tree $T$. Its complement is a dual tree because the binary boundary of a separated dual component would be a nonzero cycle on $T$. A root coefficient and prescribed boundary off $T$ determine all triangle coefficients in parent order by [equation (8)](L.tex#L293-L321). Over the integers this yields a unit top cycle and the signed descendant columns of the inverse. Over the binary field the same recursion fills each three-edge cycle even if its triangle is absent. In a fundamental walk the descendants count the successive triangle edits before the remaining tree walk contracts. The [complete construction](L.tex#L325-L384) supplies the same tree to all the loop witnesses.

**19 December, quantitative checks and corrections.** [L.N4–6](L-notes.md) contain the two degree thresholds, numerical pairing depth, tetrahedral signs and a nonfacial cycle in a suspension. The [findings L.F1–4](L-record.md) preserve two earlier proof digests and the reasons for revising the statement and the short-link hypothesis. The list $a,b,c,a$ in a triangle link shows exactly why a four-term walk does not suffice. [PL.RL5a](Review/low.md) checks the repaired [Lemma 4.1](L.tex#L388-L402) at the initial choice and after a flip. The graph deletion stops at three vertices and the surface deletion stops at four. At six and twelve vertices the respective minimum degrees four and five can occur. These equalities account for both positive-part terms in (5).

The second sign test also matters. Simultaneously negating a lower partner and the corresponding row of its inverse leaves the two inverse products unchanged. It changes $+1$ to $-1$ in the transformed differential. [PL.RL3](Review/low.md) multiplies the actual block maps in both directions and checks both differentials. The two diagnostic programs make this a negative control.

## Additional size check for this edition

These calculations explain the size conventions in [Remark 4.2](L.tex#L459-L486). For a surface with $n$ vertices, $E=3n-6$ and $F=2n-4$. If $k_v$ is the degree of $v$, its link trace starts with a cycle of length $k_v$. It has $k_v-3$ deletions and at most one bijection. Thus the total number of **states** of all link traces, including their initial entries, is at most
$$
 \sum_v(k_v-1)=2E-n=5n-12 .
$$
Each state uses at most $3(n-1)$ label occurrences counting vertex and facet lists, since all facets there are edges. The two matrices in each degree together use $2(n^2+E^2+F^2)$ entries. Every fundamental walk reduction uses at most $4n-8$ edits, hence at most $4n-7$ recorded walks, each containing at most $4n-5$ labels. The walk lists alone therefore use at most
$$
 (2n-5)(4n-7)(4n-5)
$$
label occurrences. The tree list, distinguished edges and link move records cost only linearly many more labels. In the trace to the tetrahedral boundary, each state has at most $n+3(2n-4)$ labels and there are at most $3n+2$ states. This verifies the cubic and quadratic table estimates including the intermediate objects. These counts concern arrays, and arbitrarily large labels still matter in a numerical encoding.

For an optional improvement see [PL.RL4 and PL.RL6](Review/low.md). Root each tree at a vertex whose removal leaves components of size at most half the tree. Moving into an oversized branch strictly decreases the size of the next offending branch, so this choice is primitive recursive. Primal paths then have length at most $\lfloor n/2\rfloor$, and dual subtrees have at most $n-2$ triangles. The expanded tree walk has length at most $2\lfloor n/2\rfloor+1+n-2\le 2n-1$, and its length is even. There are at most $n-2$ expansions followed by at most $n-1$ deletions. The resulting **$2n-3$ edits per loop** are specific to this choice. The article allows arbitrary roots. PL.RL6 gives a concrete nested-pair grammar and numerical bounds for both certificate constructions.

## Reproduction and continuation

Use the [edition commands and checks](low-EDITION.md#diagnostics-and-assembly) from this directory. The [tree program](L/check_trees.py) and [expected output](L/check_trees.txt) correspond to L.N5 and L.T1. The separate [recognition program](Review/low/audit.py) and [output](Review/low/audit.txt) correspond to PL.RL7. Both use only the Python standard library. All examples are generated in the programs. The current proof itself uses no test result. A local assembly of [the wrapper](low.tex) takes [one included section file](L.tex), with a populated TeX bundle. The production copy is prepared by the release lead.

To continue the mathematics, first retain the precise move and certificate rules in [§1](L.tex#L1-L68). For a different tree choice check (8), (9), both inverse identities, the two signed differential blocks and the one-parent expansion count together. For a different reduction order check the ambient missing face and the three incidence invariants after every step. An optimal bound on the shortest surface trace, a bit complexity estimate and extensions above dimension two remain outside this paper.

The feasibility study is the preserved original under a standardized filename. The numbered L notes, original checks, review, scripts and outputs are the actual contributions, linked above. This guide and the edition record are new editorial documents. No source was reconstructed or redacted for this guide. The two superseded working texts identified in L.F2–3 are documented by hash and finding, without separate full copies in this handoff. No additional original low-dimensional note is known to be missing. Those earlier hashes do not describe the corrected edition. No earlier tag is changed.

[l0]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low/drafts/l0/easy.tex
[a4]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low/drafts/a4/easy.tex
[oldproof]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L422-L491
[language]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L246
[history]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low/RESEARCH.md
[checks]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low/VERIFICATION.md
[witnesses]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/witnesses.md
[finite]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low-topology/FINITE.md
[findings]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/FINDINGS.md
[mt]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low/checks/TESTS.md
[mp]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low/checks/check_moves.py
[mo]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low/checks/moves.txt
[st]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low-topology/CHECKS.md
[sp]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low-topology/surfaces.py
[so]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/low-topology/surfaces.txt
[ct]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/CONTROLS.md
[cp]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/certificates.py
[co]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/pl-spheres/predicate-audit/certificates.txt
