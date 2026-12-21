# Local tests in the determinant proof

The [first audit](../teams/25/mi-audit.md) concerns §§23–29. The [second audit](../teams/21/mi-audit.md) concerns §§35–44. The reviewed draft (`sigma.tex`, growth v3) has SHA-256 a4855b1d70ff65fe1608761156694fc4fae6a90180a0b9ed4a78779b09b8c2ef with LF line endings. The revised paper (`sigma.pdf`) supplements these sections with §§47–48. The assembly script (`sigma.py`) keeps the originals separate from the passages as printed.

## The auxiliary prime

The rational span argument in §24 is on the full lattices. To handle a prime p omitted at the start, first establish the span for primes outside the exclusion, using only the original action. When p is the coefficient prime, choose 3 or 5 different from p and change the torsion exponent on the full groups. The extra prime columns are each in the earlier rational span. An augmented minor with one such column therefore vanishes as an integer. Use this before reducing modulo the new power. This order avoids reducing a rational denominator in the new coefficient ring. Proposition 47.9 uses the original lattices throughout. In the main comparison the omitted good prime five is tested on a three-adic lattice, so the same-prime problem does not arise. The first review (`teams/25/mi-review.md`) identifies the exact original passages.

## A translation in residue characteristic three

Write $A=3u$, $v_3(A)=1$, $v_3(B)=0$, $v_3(\Delta)=5$. Since $\Delta=-16\cdot27(B^2+4u^3)$, the last parenthesis has order two. Choose the lift of $s\equiv-B\bmod 3$ satisfying $s^2\equiv-u\bmod27$. It exists by two elementary lifts since the derivative $2s$ is a unit. In $B^2-4s^6$ the second factor $B+2s^3$ is a unit. Therefore $B-2s^3$ has order two. As $f'(s)$ is divisible by 81, the constant term $f(s)$ has order two as well. In the polynomial in $X=x-s$ the term $3sX^2$ has order $7/3$ at $v(X)=2/3$ and the linear term has still higher order. The cubic and constant terms tie there. At every other order the minimum is unique. In particular the denominator is three, as required.

For $x^3-3x+11$ take $s=1$. The constant term is nine. This disproves the uniform order one in the earlier proof. The earlier PA companion ML, Corollary 44.9, correctly distinguishes the two orders for discriminant order five. Lemma 48.1 in the revised paper uses the classification of coefficient rows in Lemma 42.7 only for the list to be tested. Its calculation of the translations is independent of the later application to inertia.

## Checks and limits

The calculations in the first replay (`mi-audit-checks.txt`) are pinned to the original paper. The second replay (`mi-local-checks.txt`) uses the same script as the second audit, printing its return value with a reporting wrapper (`working/mi-local-report.py`). The finite checks (`teams/21/mi-audit-checks.md`) cover the character signs, rows, two symbol calculations and losses of precision.

An LF line comparison against the reviewed paper gives exactly three changes. In the original numbering lines 14975–14978 and 29136–29141 are replaced, and the two appendices are inserted after line 34056. The text of AH1, RC and PU is unchanged. Their citation tables have been regenerated for the new edition. The paper audit (`audit-growth-v4.txt`) verifies the labels and the rendered documents. These are author checks of the integration. Neither independent audit checks all the prior geometry, the full chain of finite modularity or the general BSD rank comparison.
