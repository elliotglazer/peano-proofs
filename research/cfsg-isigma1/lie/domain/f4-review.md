# Review of the represented quotient calculation

18 December 2026 UTC. I reviewed [CF-Q6](../../editor/06-quotient.md) and [its program](../../editor/f4-quotient.py) against TauCeti revision `8da081f38942c3b2b4930ac863f772106d6ef9d8`. The original program with `--tau` reproduced [its recorded output](original-check.txt). I also wrote [a separate comparison](f4-audit.py) with [results here](audit.txt). This is a second calculation by the author of the earlier point formulas. It makes no independent peer review or machine-proof claim.

**Conclusion.** The direct comparison succeeds. The signed-root pinning theorem in Q1–Q3 can be replaced by CF-Q6 for the two $F_4$ branches. The remaining input from the source consists of its definition of the carrier, basis and quotient representation, with the given rational Chevalley normalization.

## Convention checks

Several source passages give direct checks of the choices on which the comparison depends.

1. [The ideal basis](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/Modular/Basis.lean#L200-L213) preserves the ambient Chevalley coordinates. [The quotient basis](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/Quotient/Basis.lean#L245-L284) sends the numbered coordinates to the corresponding classes of long partners. In particular the coroot indices for the ideal at rows 12 and 13 are 2 and 3, while those for the quotient are 1 and 0.
2. [The quotient projection after the represented map](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/Represented/Carrier/Basic.lean#L349-L372) is the usual quotient map, also after extending scalars. Thus its graph is $(\rho(X),X\bmod I)$ in these coordinates.
3. [The adjoint action in matrix entries](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/Represented/Carrier/PointAction.lean#L105-L126) is $A\mapsto gAg^{-1}$. This agrees with multiplication on the dual numbers $g(1+\delta A)g^{-1}$, $\delta^2=0$. [Evaluation of the coordinate map](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/Represented/Carrier/PointAction.lean#L193-L218) gives the point action in the displayed quotient basis. These passages disambiguate the use of the cotangent dual and rule out reversing the multiplication or taking a transpose.

## Root coefficients and a reverse comparison

At every one of the 816 ordered sums $c=a+b$ the check reads the root and coroot coordinates and lengths directly from the pinned source. Since every root has coordinates of absolute value at most two and $a\ne0$, a shift $b+ja$ can be a root only for $|j|\le4$. Checking all nine possible shifts proves that the root strings have no gaps. The check also verifies independence of $h_a,h_b$ by a nonzero two-row minor, the root pairing, and the coroot and length identities.

For the sign, if $[x_{-a},x_c]=d x_b$, the compatible involution gives $[x_a,x_{-c}]=-d x_{-b}$. Therefore the $h_b$ term of the Jacobi expansion of $[[x_a,x_b],x_{-c}]$ is $+d h_b$. Its other term is proportional to $h_a$. For $[x_a,x_b]=N x_c$ this gives $N l_b=d l_c$. The string recurrence gives $Nd=-\sum_{j=-p}^0 (b(h_a)+2j)$. The calculation takes the exact nonnegative square root of $Nd\,l_c/l_b$ and checks that it equals $p+1$. Thus the 672 odd coefficients are independent of sign choices after reduction. Opposite pairs and toral entries are accounted for separately. All 2,704 bracket identities hold on the action matrices.

The original program row-reduces the represented matrices to express the certificate rows. The second calculation goes the other way. The 52 input matrices in [the certificate](../half/half-certificate.json) have identity columns at their pivot positions. For each of the 52 source basis matrices $M$ the audit takes the **pivot entries of $M$** as coefficients of the paired rows and checks both that they reconstruct $M$ and that their output is exactly its numbered class modulo the ideal. The source matrices have rank 52 by independent elimination. Both sides therefore give the same graph. Swapping quotient labels 0 and 1 or 12 and 13 fails, as does transposing the represented matrices.

Finally the audit compares conjugation on each of the 52 original source basis matrices with the reversed signed-root action on its quotient class. It reads the eight step tables from TauCeti. For each of eight signed letters all five coefficients, of degrees zero through four, agree. There are 2,080 checks. This proves the required identities in polynomial variables over the prime field, so products follow by composition. The word-ideal argument in H5 applies to the resulting polynomial equalities with inverse determinant coordinates.

## Reproduction and limits

The original comparison reads the short weights from the certificate. The audit also compares them directly with the pinned source. The original bit encoding by summing binary masks presupposes unique valid triples, which would need care for untrusted inputs. The audit checks the row and column bounds, binary coefficients and absence of duplicates before using the graph. These details do not affect the supplied certificate.

From this directory, substitute the path containing the `TauCeti/` source directory for `../../tauceti` if the tree is elsewhere. The new audit accepts `--source` for a checkout or a source archive and verifies the SHA-256 hashes of the five input files against the pinned Git objects. The default is `../../tauceti` relative to the audit script.

```sh
python3 -E -B -X utf8 ../../editor/f4-quotient.py --tau ../../tauceti
python3 -E -B -X utf8 f4-audit.py --source ../../tauceti
```

I left the original material unchanged. This verifies the coordinate comparison under the source specifications. It provides no formal translation of the existence of arbitrary rational Chevalley systems, and does not require their construction to run the finite test.
