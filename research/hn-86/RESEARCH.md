# Research notes on the two lower bounds

[Article](../../releases/v1.48.0/lower.pdf) · [Applications](PROJECT.md) · [Computations](CHECKS.md)

## The progression of the argument

The [earlier papers](../hn-459/RESEARCH.md) gave 459 unit pairs and 85 vertices. At 85 vertices the [distance computation](../hn-459/lower/continuation/NOTES.md) still left the counts 459 through 464. The first [order argument](../hn-459/lower/eighty-six/five/bands/RESEARCH.md) treated those six cases. See its [text](../hn-459/lower/eighty-six/five/bands/lower86.tex), the [geometric correction](../hn-459/lower/eighty-six/five/active/INVENTORY.md) and the [first independent review](../hn-459/single/review86/REVIEW.md).

The [new working notes](../hn-459/lower/eighty-six/five/clean/RESEARCH.md) develop a bound on the number of unit pairs without fixing the order. They include the matching restriction, the discount at both endpoints, and the passage from a degree list to bounds on its prefixes. See the [pair-count manuscript](../hn-459/lower/eighty-six/five/clean/pairs466.tex), the [claim inventory](../hn-459/lower/eighty-six/five/clean/INVENTORY.md), [computational findings](../hn-459/lower/eighty-six/five/clean/REVIEW.md) and the [second calculation](../hn-459/single/review466/REVIEW.md).

The [assembly record](../hn-459/lower/eighty-six/five/clean/combination/ASSEMBLY.md) explains the additional cases and the use of the same distance certificate at both orders. The [complete reading](../hn-459/single/review466full/REVIEW.md) checks the resulting manuscript. The [changes for the edition](article.py) preserve the estimates. Earlier texts are retained to document their distinct hypotheses and the correction of the geometric search. The current statement is Theorem 1 of the article.

## Limits

The degree optimum belongs to a relaxation. It yields no realization of the maximizing sequence. A construction of order 86 or with exactly 466 determined unit pairs would be a separate result. The [finite construction](../../releases/v1.47.0/double.pdf) and its [generator](../hn-459/generate.py) provide the upper bound.

## A finite-field comparison

The [obstruction to the proposed use of fibres](../hn-459/lower/eighty-six/five/fibres/obstruction.tex) refers to two earlier working documents. The [rigidity argument](../hn-459/single/unrestricted.tex) treats a graph on 625 vertices over the field of order 25. The [continuation](../hn-459/single/CONTINUATION.md) describes a proposed use in the plane and identifies the subsequent [construction modulo powers of five](../hn-459/single/congruences.tex). The earlier degree-six proposal is preserved in its original form. The finite-field calculation alone does not give a planar obstruction. None of these documents is a premise of the bound on unit pairs.
