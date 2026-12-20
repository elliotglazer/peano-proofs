# Research history of the uniform abc argument

[Scope](PROJECT.md) · [Results](README.md) · [Mathematical applications](VERIFICATION.md) · [Objections and revisions](FINDINGS.md) · [Reproduction](CHECKS.md)

## Earlier work

This handoff covers the new argument in `abc-isigma1-v1.0.0`, issued in the public collection `public-v1.43.0`. Its starting point is the public edition `public-v1.42.0` at `c14ceae7bf61d1821e9f8345e06855e878e6fa06`. The links below retain the earlier papers and the available notes in that collection. Their own dates, checks and limits continue to apply.

1. [The first abc project](../abc/RESEARCH.md) treated the height estimate in PA. Its [first elimination](../abc/notes/wt-compression.md) separates qualitative membership in a derivative ideal from a degree bound. The [earlier findings](../abc/FINDINGS.md) cover, among other things, the mean loss, the label equations, lifting ranks, matching edges and the common kernel.
2. [The four-exponential construction](../abc-three/RESEARCH.md) introduced the shorter slot list, the weighted count and the correction of the channel degrees. The [application record](../../verification/four-level.md) covers the [PA paper](../../releases/v1.28.0/abc4.tex) with $K(N)=T_4(168N+590)$. See the [arithmetic](../abc-three/four/checks/wt4-author.md), [polarization](../abc-three/four/checks/wt4-polar.md) and [assembly](../abc-three/attempt/price/checks/four-release.md) readings.
3. [The Fermat project](../isigma-transfers/flt/RESEARCH.md) works at $N=3$. The [working calculations](../isigma-transfers/flt/F-notes.md) and the [prime](../isigma-transfers/flt/Review/prices.md), [elimination](../isigma-transfers/flt/Review/elimination.md) and [contact](../isigma-transfers/flt/Review/contacts.md) readings concern the mathematical predecessor. Its [edition record](../isigma-transfers/flt/EDITION.md) identifies the changes from the reviewed drafts. The later Fermat argument on fixed bounds is outside the present proof.
4. The [price construction](../../releases/v1.28.0/erh-isigma1.tex#L8993-L9031) and [conservation proof](../../releases/v1.28.0/erh-isigma1.tex#L16190-L16389) come from the induction project. See [the arithmetic review](../../verification/induction.md) and the [earlier comparison review](../isigma1-review/erh/05-adelic.md). These proofs are used as internal mathematical inputs. The target theorem on zeros is never used.

The [Vojta proof](../../releases/vojta-isigma1-v1.0.0/vojta.tex) suggests a route to an effective threshold. A primitive recursive rate alone does not control the number of exponentiations. The present argument keeps every height parameter explicit and makes no application of that theorem.

## Original notes for this paper

These are the mathematical working notes written during this project. All five are original research files. The first two contain the numerical development. The last three record the detailed checks on the proof and the changes incorporated into the manuscript.

| File | Question and outcome |
| --- | --- |
| [1. The two occurrences of a third](notes/01-parameters.md) | Which fixed constants in F can be retained? The old bound $12\tau$ fails. The short-row saving survives for all $N$. |
| [2. Spending the numerical margin](notes/02-saving.md) | The modified contact gain gives a strict improvement by a factor $99/100$ in the logarithmic loss. The same search cutoff now captures every maximizer. |
| [3. The two eliminations](notes/03-elimination.md) | Store the descent and substitution lists separately. Only the degree of the final base form enters the height calculation. |
| [4. Selecting a common prime](notes/04-prime.md) | Bound the moving dimensions first. A fixed precision at one prime controls every change of lift. |
| [5. Order of choices](notes/05-order.md) | Multiple stages of comparisons are allowed in a fixed list. All recursions of variable length keep finite witnesses. The failed integer record includes $N$. |

The [first and second complete TeX drafts](drafts.json) are stored as lossless replacements against the [release source](../../releases/abc-isigma1-v1.0.0/abc.tex). The [reproduction instructions](CHECKS.md) recover their actual bytes. The first draft already contains the strengthened exponent. The second supplies an explicit cutoff for the second reduction table and more detail on the Witt laws, dimensions and prime menu. The final article includes the strict normalized surplus, the residue-class identity and the precise conclusion of the model argument. The earlier paper texts are unmodified. The article explicitly credits the passages adapted from them.

The [input list](INPUTS.sha256) binds the predecessor texts and checks used. The [file digest list](SHA256SUMS) binds the new handoff, two draft representations, computations and release pair. The [public manifest](../../verification/public/evidence.json) also covers this list. There is no known missing mathematical file from this new derivation. Older limitations are recorded in the [collection register](../../verification/public/gaps.md). No earlier reconstruction is represented as an original in this handoff.

## Further work

A reader checking the weak-induction step should start with the last three notes and compare them with §§2, 4, 7–10. The main remaining research question about height is [the three-exponential target](../abc-three/followup/RESEARCH.md). Changing the coefficient of $N$ does not remove a level. The [transport questions](../abc-three/followup/README.md) concern the simultaneous costs of changes of basis and the number of labels, which remain in the present construction.
