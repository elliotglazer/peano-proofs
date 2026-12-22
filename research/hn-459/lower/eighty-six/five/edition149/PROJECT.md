# Five-colourings of planar point sets with at most 467 unit pairs

[Article](lower.tex) · [Methods and history](NOTES.md) · [Review](REVIEW.md) · [Input hashes](INPUTS.sha256) · [Published sources](PREDECESSORS) · [Local hashes](SHA256SUMS)

Every finite point set in the Euclidean plane requiring at least six colours at unit distance determines at least **468 unit pairs** and has at least **86 points**. Every set of $n\le 86$ points determines at most $5n+42$ unit pairs. Thus a set of order 86 requiring six colours would have between 468 and 472 unit pairs.

The second assertion has no colouring assumption. The vertex bound applies to subgraphs by completing the edge set. The pair bound concerns all the unit distances in the resulting point set. The argument does not construct an example of order 86, rule one out, or prove a minimum number of edges for an arbitrary subgraph with edges omitted.

## Inventory

| Claim | Location and proof inputs | Checks |
|---|---|---|
| Fewer than four monochromatic edges allow repair | Sections 2–3. Recolouring and cell geometry of the [1.48.0 article](https://github.com/elliotglazer/peano-proofs/blob/public-v1.48.0/releases/v1.48.0/lower.tex) reproduced in full | Geometric lemmas before the first finite enumeration |
| Four edges force two completions and determine the component types | Section 4. [All markings](../clean/combination/allcentres.py), [component test](../clean/matching.py), [older programs](https://github.com/elliotglazer/peano-proofs/tree/public-v1.46.0/research/hn-85/proof) | [307 markings](../clean/combination/allcentres.txt) and [one final incidence list](../clean/matching.txt). The implied vertex must be present by the recolouring test. |
| Cost of an active completion when exactly four edges are bad | Sections 5 and 10. [Strip](../bands/strip.py), [one-ray computation](../singlehit/one.py) | [Two directed volumes](../ordered/vertex.txt) using the finer mesh. The alternative calculation in [controls.py](../ordered/controls.py) reverses the recurrence. |
| Bounds at the ends of a base | Sections 6–7. [Endpoint table](../clean/endpoint.dat), [apex table](../bands/profile.dat), [original angular bounds](../clean/maxima.txt), [common construction](../clean/charges.py) | The pre-existing [regeneration](../clean/audit.txt) and [full angular calculation](../clean/checks.txt) cover the shared data. The original degree and distance conclusions have been replaced. |
| Competing chains and packing of directions | Sections 7–8. [Angular program](../ordered/angles.py), [bounds reproduced in Table 1](../ordered/bounds.txt), [degree program](../ordered/vertex.py) | [132 angular entries and six quintet checks](../ordered/angles.txt), 169 packing thresholds, 41,011 tuples of chain counts. |
| At least 468 unit pairs | Sections 8–10. The prefix recurrence is applied to all 176 possible orders of a minimal counterexample with at most 467 pairs. | [Output](../ordered/vertex.txt) and [second calculation](../ordered/controls.txt). The value 228807 is the maximum of a relaxation over degree lists. Its maximizing order is 87. |
| Upper bound for unit pairs | Sections 11–13. The [distance verifier](cap86.py) uses the two-variable calculations of the [pinned predecessor](PREDECESSORS). [Results](cap86.txt) | The new normalization has $N=86$. The triple kernel is unchanged. The one-variable tests use new weights. The crossing inequalities are cited by theorem in the article. Either one suffices. |
| Lower bound for vertices | Section 13. At $n\le85$ the upper bound gives at most 467 unit pairs. | [Checks of numerical joins](interfaces.py) and [transcribed values](interfaces.txt) |

## Reproduction

Use Python 3.12 and NumPy 2.3.5. The assembly and distance calculations use only the standard library. Run from the parent of this directory. Keep the directory names in [the input list](INPUTS.sha256). Use an absolute checkout root in place of ROOT, with files matching [PREDECESSORS](PREDECESSORS). The three angular and degree commands read the saved profile and angular data. They do not regenerate the old profiles.

~~~text
python -B edition149/assemble.py ROOT/releases/v1.48.0/lower.tex --check
python -B ordered/angles.py
python -B ordered/vertex.py
python -B ordered/controls.py
python -B edition149/cap86.py ROOT
python -B edition149/interfaces.py
~~~

To verify the earlier tables and graph enumeration from their sources, also run the [original procedure](../clean/PROJECT.md). It includes the following commands, now stated relative to the same parent directory.

~~~text
python -B clean/combination/allcentres.py ROOT/research/hn-85/proof
python -B clean/audit.py ROOT/research/hn-85/proof --full
python -B clean/checks.py
~~~

The [assembly program](assemble.py) combines the typeset source for version 1.48.0, the [working proof](../ordered/ordered.tex), and [its angular bounds](../ordered/bounds.txt). Omitting the flag --check regenerates lower.tex beside the program. This step is independent of the verification of the numerical claims. No TeX input files are needed beyond the resulting manuscript and normal packages.

The input list resolves names relative to its parent directory's parent. The published sources resolve names relative to the checkout root. The [local list](SHA256SUMS) resolves names in this directory. SHA-256 values use LF line endings. Earlier commands concern the [research inputs](../clean/INVENTORY.md), whose draft has a different hash from the final version 1.48.0. Both are preserved. The draft is used by the earlier reproductions, the final typeset source by the new assembly.
