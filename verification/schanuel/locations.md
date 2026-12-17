# Guide to the assembled argument

The [paper](../../releases/v1.23.0/schanuel.pdf) has the following starting pages and one-based [source](../../releases/v1.23.0/schanuel.tex) lines. The final column of section checks points to the review and, where applicable, the subsequent check of the assembly. For a separate order of logical use see the [claim ledger](../schanuel.md#scope-and-claims).

| Section | Page | TeX lines | Section checks |
| --- | ---: | --- | --- |
| Introduction | 1 | [68–127](../../releases/v1.23.0/schanuel.tex#L68-L127) | [Review](record-logic.md) |
| 1. Statement and the numerical sentence | 3 | [131–453](../../releases/v1.23.0/schanuel.tex#L131-L453) | [Review](record-logic.md) |
| 2. Where arithmetic induction is used | 6 | [457–807](../../releases/v1.23.0/schanuel.tex#L457-L807) | [Review](record-logic.md) |
| 3. One uniform induction | 11 | [811–1002](../../releases/v1.23.0/schanuel.tex#L811-L1002) | [Review](record-logic.md) |
| 4. Tensor prices over a number field | 13 | [1006–3790](../../releases/v1.23.0/schanuel.tex#L1006-L3790) | [Review](record-price.md) · [final](final-price.md) |
| 5. A product formula in place of a closed point | 45 | [3794–3962](../../releases/v1.23.0/schanuel.tex#L3794-L3962) | [Review](record-field.md) |
| 6. Prices over the sampled field | 47 | [3964–4364](../../releases/v1.23.0/schanuel.tex#L3964-L4364) | [Review](record-field.md) |
| 7. The fixed tensor spaces | 52 | [4368–6132](../../releases/v1.23.0/schanuel.tex#L4368-L6132) | [Review](record-cloud.md) · [final](final-cloud.md) |
| 8. Interpolation and transport on a coded surface | 74 | [6136–8441](../../releases/v1.23.0/schanuel.tex#L6136-L8441) | [Review](record-energy.md) · [final](final-energy.md) · [cost](record-numerical.md) |
| 9. Arithmetic of the register and grid constructions | 104 | [8445–13762](../../releases/v1.23.0/schanuel.tex#L8445-L13762) | [Review](record-grid.md) · [final](final-grid.md) · [cost](record-numerical.md) |
| 10. Generating the flags with two letters | 167 | [13766–14248](../../releases/v1.23.0/schanuel.tex#L13766-L14248) | [Review](record-words.md) |
| 11. Arithmetic of the finite path markings | 173 | [14252–15078](../../releases/v1.23.0/schanuel.tex#L14252-L15078) | [Review](record-covers.md) · [final](final-covers.md) |
| 12. Small transport energy for words | 183 | [15082–15528](../../releases/v1.23.0/schanuel.tex#L15082-L15528) | [Review](record-words.md) |
| 13. The word gates and the measurement comparison | 189 | [15532–16034](../../releases/v1.23.0/schanuel.tex#L15532-L16034) | [Review](record-words.md) |
| 14. Arithmetic comparison on the sampling circle | 195 | [16038–17729](../../releases/v1.23.0/schanuel.tex#L16038-L17729) | [Review](record-arrays.md) · [final](final-arrays.md) |
| 15. Specialization and the comparison used for jets | 216 | [17733–18016](../../releases/v1.23.0/schanuel.tex#L17733-L18016) | [Review](record-words.md) |
| 16. The dimension estimate on one sheet | 219 | [18020–19730](../../releases/v1.23.0/schanuel.tex#L18020-L19730) | [Review](record-rank.md) · [final](final-rank.md) · [cost](record-numerical.md) |
| 17. Counting precision requirements | 240 | [19734–19863](../../releases/v1.23.0/schanuel.tex#L19734-L19863) | [Review](record-numerical.md) |
| 18. Finite bounds for the word construction | 241 | [19867–20694](../../releases/v1.23.0/schanuel.tex#L19867-L20694) | [Review](record-covers.md) · [final](final-covers.md) · [cost](record-numerical.md) |
| 19. Finite precision on the moving line | 251 | [20698–21130](../../releases/v1.23.0/schanuel.tex#L20698-L21130) | [Review](record-numerical.md) |
| 20. The absolute constant | 256 | [21134–21323](../../releases/v1.23.0/schanuel.tex#L21134-L21323) | [Review](record-numerical.md) |
| 21. The finite computation in the plane argument | 258 | [21327–23815](../../releases/v1.23.0/schanuel.tex#L21327-L23815) | [Review](record-price.md) · [final](final-price.md) |
| References | 284 | [23819–23877](../../releases/v1.23.0/schanuel.tex#L23819-L23877) | [Review](record-logic.md) |

The [component inventory](components.json) gives the raw digests, precise module boundaries and newline conventions. The front section includes the abstract and introduction. Section 1 spans two modules, and §§5 and 6 share one. The section line ranges here omit the following module header. GitHub may show a download link for a large source. Line numbers also apply in the downloaded TeX file.

## Numbered results

| Result | Topic or source label | Line |
| --- | --- | ---: |
| Theorem 1.1 | Primitive Recursive Schanuel | [150](../../releases/v1.23.0/schanuel.tex#L150) |
| Corollary 1.2 | Separated inputs | [321](../../releases/v1.23.0/schanuel.tex#L321) |
| Proposition 3.1 | Step | [851](../../releases/v1.23.0/schanuel.tex#L851) |
| Lemma 4.1 | Number field input | [1039](../../releases/v1.23.0/schanuel.tex#L1039) |
| Lemma 4.2 | Gaussian cuts | [3290](../../releases/v1.23.0/schanuel.tex#L3290) |
| Lemma 4.3 | Scored determinants | [3408](../../releases/v1.23.0/schanuel.tex#L3408) |
| Lemma 5.1 | lem:base | [3839](../../releases/v1.23.0/schanuel.tex#L3839) |
| Lemma 6.1 | lem:span | [4097](../../releases/v1.23.0/schanuel.tex#L4097) |
| Lemma 7.1 | Simultaneous refinement | [4489](../../releases/v1.23.0/schanuel.tex#L4489) |
| Lemma 7.2 | Cold switch | [5301](../../releases/v1.23.0/schanuel.tex#L5301) |
| Lemma 7.3 | Balanced comparison | [5656](../../releases/v1.23.0/schanuel.tex#L5656) |
| Theorem 7.4 | Selected templates | [5825](../../releases/v1.23.0/schanuel.tex#L5825) |
| Lemma 8.1 | Surface calculations | [6193](../../releases/v1.23.0/schanuel.tex#L6193) |
| Theorem 8.2 | Disk interpolation | [6409](../../releases/v1.23.0/schanuel.tex#L6409) |
| Theorem 8.3 | Energy on constant boundary tuples | [6742](../../releases/v1.23.0/schanuel.tex#L6742) |
| Theorem 8.4 | Primitive and strong convergence | [7319](../../releases/v1.23.0/schanuel.tex#L7319) |
| Lemma 8.5 | Interior disk estimate | [7795](../../releases/v1.23.0/schanuel.tex#L7795) |
| Theorem 8.6 | Heat and circle steps | [7943](../../releases/v1.23.0/schanuel.tex#L7943) |
| Theorem 8.7 | Meromorphic coefficient maps | [8299](../../releases/v1.23.0/schanuel.tex#L8299) |
| Lemma 9.1 | Grid reduction | [8457](../../releases/v1.23.0/schanuel.tex#L8457) |
| Lemma 10.1 | lem:rigid | [13863](../../releases/v1.23.0/schanuel.tex#L13863) |
| Lemma 11.1 | lem:cover-existence | [14278](../../releases/v1.23.0/schanuel.tex#L14278) |
| Lemma 11.2 | lem:cover-radius | [14829](../../releases/v1.23.0/schanuel.tex#L14829) |
| Lemma 12.1 | lem:wordenergy | [15332](../../releases/v1.23.0/schanuel.tex#L15332) |
| Lemma 14.1 | lem:packet-arrays | [16085](../../releases/v1.23.0/schanuel.tex#L16085) |
| Proposition 15.1 | prop:comparison | [17757](../../releases/v1.23.0/schanuel.tex#L17757) |
| Lemma 16.1 | rk:out | [18072](../../releases/v1.23.0/schanuel.tex#L18072) |
| Proposition 19.1 | prop:finite-gate | [20707](../../releases/v1.23.0/schanuel.tex#L20707) |
| Proposition 20.1 | prop:numerical | [21141](../../releases/v1.23.0/schanuel.tex#L21141) |
