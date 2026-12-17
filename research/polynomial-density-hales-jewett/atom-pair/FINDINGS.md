# AP findings and limits of scope

Reviewed version [P1](drafts/p1/atom.tex), 7f91b975c13ccdc9f136b165c7ea2bfc7e77c367ea32ac231803c2473e3b1558. Entries distinguish issues in candidate approaches from defects in a saved text.

| ID | Question or failed route | Disposition |
|---|---|---|
| AP-F01 | Projecting only at a chosen marked assignment need not retain a positive pairing at other words, and an arbitrary common selection can bias the marginals. | Use ap:remove on invariant products before marked evaluation, then pr:offmark on the complete lower list. [AP-N01–02](notes/approaches.md) and AP-L02 give the two distinct uses. |
| AP-F02 | The loop argument from R34 excludes nonalternating skew forms. In characteristic two this exclusion is false without loops. | P1 ap:mix includes all skew forms. AP-T01 rejects the alternating-only prediction. |
| AP-F03 | Pointwise comparison with the uniform density fails for lists supported on sparse sites, and projection onto the zero subgroup would retain a positive squared mass. | P1 ap:rectangle uses the Fourier-weighted prefix inequality before invoking mixing. In ap:rigid the full generated group uses AP-L02 rather than minimality at zero. |
| AP-F04 | Separate single-word uniqueness would not ensure common labels when marked settings disagree. | The marked statement ap:rigid uses the same incident bits for one common site at a time. It includes unequal original and auxiliary settings at the remaining marks. |
| AP-F05 | A high-energy affine subset need not give full fibers. A selected subset could be chosen after seeing \(X,h\), invalidating a product estimate. | Ap:many requires selection before drawing these inputs. Its proof uses domination at the measure step and allows independently randomized ties. In ap:kernel convexity uses only the image bound and the lower mean. AP-T02 detects strictness. |
| AP-F06 | A Lagrangian can occur inside the orthogonal complement of a cyclic subgroup in a proper nondegenerate summand. Smaller edge order cannot then be deduced from the proper size of that summand. | The statement explicitly leaves \(C=C^\perp\). For example take two hyperbolic planes over \(\mathbf F_2\), one axis from each for \(C\), and \(D\) the first selected axis. Subsequent arguments use extra intensity and pure cases. |
| AP-F07 | Input versions changed after the first reader. | AP-L08 records the two diffs, and the P1 inputs remain identified by their digests. No change to the AP text was needed. |

Within AP-P01 and its input hypotheses, no outstanding defect was found by the author recheck. The complete binary theorem and its release are outside the verdict.
