# Polynomial Szemerédi: coding audit and conditional finite counts

Mathematical extract from the research handoff of 12 December 2026.

The counting deduction assumes uniform recurrence (P). The marked-PET receipt covers finite symbolic transitions only. This does not establish (P), certify the analytic transfer, or provide a formal PA derivation.

#### Revised uniform pin and conditional finite counts (2026-12-12)

The [revised candidate](history/editions/6c9fb9872b05-polynomial-szemeredi-uniform.md.txt) (blob `e70882796375236605c7bcde133c6ac8a8932907`) changes only items 2 and 4 in §7 relative to the pin just reviewed.

- Item 2 now starts with all absolute projections and forms all intrinsic pair tables \(Z_V(Z_U(X))\) on the projected cylinder lists, before using commutation. Their seminorm comparison proves that the ambient projection onto \(Z_V\) preserves \(Z_U\), whence its self-adjointness gives commutation. Only then take intersections by composing \(t\) contractions, accumulating error at most \(\eta\) using precision \(\eta/(t+1)\) at each step. There is one simultaneous pair table, not a comprehension at each intersection depth.
- Item 4 starts with consistent nonnegative cylinder-pair masses \(\int E_Z1_C\,E_Z1_{C'}\) with the two ambient marginals, and restricts to the closed tensor span coming from \(A\). This avoids selecting level sets of arbitrary coded functions. Finite ergodic averages at the chosen stages, rather than generic near minimizers, supply the bounded invariant kernel names.
- For the finite joint-Cauchy transfer, failure at tolerance \(\epsilon>0\) gives a strict gap \(>\epsilon/2\) for one pair of boxes at every proposed shortest-side threshold \(L\). Use their coordinate bound as the control \(F(L)\), apply Appendix B at \(\epsilon/4\), and preserve the finitely many reported gaps \(>\epsilon/4\) in one sufficiently late finite approximant. This uses just arithmetic comparisons of finite cylinder computations. A sparse symbolic marked-PET test in two coefficient coordinates completed 104 traces and checked 575 nonlinear rows, including those in 45 budget-capped traces. All executed rows kept the mark maximal and decreased the type. This tests the formal transitions only, not the analytic or proof-strength argument.

**Conditional finite count corollary.** Assume the uniform statement (P); let \(H\) be its height for density \(\delta/2\) and the given degree and family-size bounds. Fix a finite group, an input family and a set of density \(\ge\delta\), and write \(C(n)\) for the normalized count of corner origins at time \(n\). A single positive dilation \(s\) changes the coefficients but does not change the universal \(H\). If \(\sum_{t=1}^H C(st)<\delta/2\), deleting all the corner origins at those steps leaves a set of density \(\ge\delta/2\) with no return in \([1,H]\) for the dilated family. Thus that sum is at least \(\delta/2\) for each \(s\). Sum over \(1\le s\le\lfloor N/H\rfloor\); each time \(n=st\) is counted at most \(H\) times. Consequently
\[
\frac1N\sum_{n=1}^N C(n)\ \ge\ \frac{\delta\lfloor N/H\rfloor}{2HN}\ \ge\ \frac{\delta}{4H^2}\quad(N\ge2H).
\]
At least \(\lfloor N/H\rfloor/H\) distinct times up to \(N\) have \(C(n)\ge\delta/(2H)\), by the same multiplicity bound. For a weight \(0\le f\le1\) of mean at least \(\delta\), threshold at \(\delta/2\), use this result at set density \(\delta/2\), and restore a factor \((\delta/2)^q\) when there are \(q\) slots. No additional ergodic limit is needed. These estimates are conditional on (P) and are uniform in the coefficients, but do not provide an evaluated \(H\), a shifted-interval result, or a verdict on the candidate.
