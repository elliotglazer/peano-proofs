# Findings on the variable exponent

[Inventory](VERIFICATION.md) · [Revisions](RESEARCH.md) · [Final reading](REVIEW.md) · [Reproduce drafts](CHECKS.md)

20 December 2026 · Published predecessors A, F and E are identified in the inventory. D1 and D2 refer to the two working manuscripts in [drafts.json](drafts.json), in chronological order. The edition is [abc-isigma1-v1.0.0](../../releases/abc-isigma1-v1.0.0/abc.tex). These are author findings. No separate referee verdict on this extension has been received. The earlier [abc findings](../abc/FINDINGS.md) and [Fermat record](../isigma-transfers/flt/EDITION.md) concern their own files.

## AF1 · Uniformity of the theorem

F, Theorem 1.2 has a numerical height cutoff and a fixed exponent. Substituting another numeral in its *conclusion* cannot prove AI1. Nor does extraction of an unspecified primitive recursive function from a different proof locate its value below the specified tower. The proposed use of F is justified by reconstructing its arithmetic argument for variable input. [Note 1](notes/01-parameters.md) identifies the dependence on three. [Note 5](notes/05-order.md) separates the proof through F §8.1 from the later finite Fermat box. The new proof includes $N$ and the entire computation record in the model argument. Applications 01 and 14 cover this change.

## AF2 · Degree and count

F's estimate $D\le12\tau$ fails for $N=4$ already. The coarse replacement $4N\tau$ is suitable for a degree estimate. Using it in the *definition* of $D$ would lose the second-order count. Sections 4 and 5 retain the ceiling involving $\log s$ and prove the separate bound $D\le4N\tau$. For the finite geometric lists the endpoint mass changes the mean. D1 and D2 treat the tail by an estimate. The final proof states the normalized inequality after all endpoint losses. [Note 3](notes/03-elimination.md) and [the exact checks](constants.txt) give the positive difference. Applications 03–05 were checked with both inequalities.

## AF3 · Strengthening the power

The original allowance $0.03\tau$ used with logarithmic loss $1/N$ does not follow from the new gain estimate at $99/(100N)$. Its constant term after the stated estimates is only $2.6854$, whereas $2.68+0.03=2.71$. The calculation in [note 2](notes/02-saving.md) leaves $\tau/200$ and a further $\tau/2500$. Only two units are required in absorbing the degree cost. The $1/3$ in the short rows is separate and still exceeds $1/4$. Rechecked the contacts, exceptional row, lifted polynomials, Taylor dimensions and both corollaries at these margins. The altered-input test at $98/100$ rejects this particular certificate. It establishes no optimality.

## AF4 · Variable number of eliminations

An existential identity for each stage requires actual multipliers to propagate by induction. D1 also left the second reduction size implicit. D2 makes both reduction tables explicit. For the final proof, [note 3](notes/03-elimination.md) checks why powers in characteristic $p$ permit projection to an exponent class over the rational function field. The coefficients need no $p$th roots. The final proof gives the identity after projection. The two derivative steps and the round trip fit the allowance in application 04. Rechecked applications 05 and 07, the only uses of the resulting degree and the elimination identity in the arithmetic construction.

## AF5 · Moving formats and the order of primes

A bound on a fixed tensor format would leave the conclusion at a selected prime unjustified. The moving factors have dimensions bounded by a power of the prime with an exponent fixed before its choice. D2 expands both the estimate and the construction of the finite menu. [Note 4](notes/04-prime.md) checks the thresholds including minors, denominators and nonzero entries. The same note explains why an upper inequality alone would lose the lower comparison on $W_*$. Rechecked applications 08–13 including copying, the two rank estimates on a common array and the final subtraction. No exchange of limits with a growing format is used.

## AF6 · Induction and order decisions

D1's use of coefficient calculations and long finite constructions requires a precise interpretation in the auxiliary theory. D2 supplies more details of the Witt operations and the nonstandard lengths. The release specifies the extent of the cut argument and the first-order transfer. [Note 5](notes/05-order.md) checks which choices are made from a fixed list and which are parts of witness-producing recursions. The obstruction requires a matrix at each sufficiently large prime. It does not require a single function picking a matrix at every prime simultaneously. The actual construction at the selected prime suffices. Rechecked AI4, AI5 and the last inference to AI1.

## AF7 · Ties in the finite search

A non-strict estimate outside the box at the value of $1+1=2$ would give a maximizer inside without ruling out others. The gain in AI1 yields the exponent difference $Nu+99((N-1)u-v)\ge Nu$ even when $u$ divides $v$. Since $c>2^{100}$ outside the box, the estimate there is strict. The scan includes $c=K(N)$ and the original comparison uses $c>K(N)$. This settles the endpoints in AI2 and AI3.

## Scope after revision

There is no known open required check among AF1–AF7. They are resolved by author argument. The existence of a three-exponential bound remains a [different question](../abc-three/followup/README.md). The model construction and the proof of the price theorem are mathematical arguments. The replay does not decide their validity.
