# Author review and changes

## P11  ·  20 December 2026

[First draft](history/period-v1/periods.tex), [source](history/period-v1/periods.tex), LF SHA-256 e0dfb03c4ae2f2682415a6323b5d5bc73f0958b7e6981a8b965cc93e78facb70.

The first upper estimate for a seven-colouring involved the product of all coefficient denominators. Its logarithm could be of order the square of the permitted number of steps. It did not give the matching growth claim of version 2. The lower bound applies to the generated group. A larger ambient group with finer denominators could make a step zero in many quotients. P5–P7 check the generated group explicitly. A remark after §5 about loops omitted the restriction $h\le M$ on large primes. The sieve supplies units there only up to $M$. This qualification is now explicit.

## P12  ·  21 December 2026

[Second draft](history/period-v2/periods.tex), [source](history/period-v2/periods.tex), LF SHA-256 003897bfb696c85baf39cd1c6478b39e8e122b030daae6e57a7672a2465303d6.

The revised abstract, Corollary 1.2 and §6 use the prime cycle of 6.1. The new averaging is over linear forms on an ambient integer lattice after all steps have been cleared. It only needs cancellation on **nonzero** relation vectors. Even if the linear form is not onto on a chosen group, restricting is legitimate. After imposing the two simultaneous approximations a zero restriction would give a loop, contradicting the distance estimate. Two independent prescribed phases can be approximated on all the steps by multiples of one linear form, because a nonexceptional pair of relation vectors gives at most one bad slope modulo a prime.

The lifts in §4 are checked before §5 selects the finitely many directions. The rank-four condition uses invertibility modulo two, including the inverse sign matrix with denominator four. The height of each endpoint uses five denominators at most. The prime approximation in §6 separately uses one denominator for all directions. Its bit length appears only inside a logarithm. The exponential statement uses the permitted length $s+4$, including multiplicities. All title and abstract assertions follow from P1–P10 of [the inventory](INVENTORY.md).

[Arithmetic checks](checks.txt) cover cancellation by the last digit, split and nonsplit conics and traces, mixed-prime lifts, even truncation bounds, finite constants and simultaneous survival of two forms at a prime. The strict upper cases in the toy sieve and the 85 exceptional reductions in the cycle test would be lost by assuming exact independence. They are retained as checks against those shortcuts. The replay covers the current paper. This is author review only. The theorem does not rule out an unrestricted five-colouring and no such claim is made. No complete graph of the size guaranteed by the generator was enumerated.
