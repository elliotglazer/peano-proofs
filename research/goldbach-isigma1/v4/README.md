# Ternary Goldbach using the odd prime powers

[Fourth paper, 36 pages](goldbach-isigma1.pdf) · [Standalone TeX](goldbach-isigma1.tex) · [Verification](CHECKS.md) · [Proof history](../RESEARCH.md) · [Checksums](../SHA256SUMS)

The shortest route to the three-prime assertion is **Theorem 1.1 with Appendix A**. Its only numerical assumption above the finite range is the exclusion of accepted records from [§4.3 of the proposed ERH proof](../../isigma1/erh-isigma1.pdf) for cyclotomic indices $d$ with $1\le d$ and $d^2\le13n$. There is no height restriction in this version.

For every odd $n>5$, allow repetitions of primes, let $R(n)$ count ordered representations and take $l(n)=\lceil\log_2 n\rceil$. The paper gives two proofs in $I\Sigma_1$ that failure of the assertion at $n$ yields an accepted record in this range. The second uses the last row of the table to join the analytic argument at a smaller integer.

| Source | Unconditional finite proof through | Odd-prime sieve length | Shifts | GCD trials | Count under the exclusion from the next odd argument |
|---|---:|---:|---:|---:|---|
| [§2](../extras/odd-finite/next/finite28.tex) and §7 | 268,435,455 | 15,500 bits | 39 | 30,915 | $6 R(n)l(n)^3>n^2$ |
| [Appendix A](../extras/odd-finite/smaller/appendix.tex) | 134,217,727 | 8,192 bits | 39 | 29,914 | $100 R(n)l(n)^3>n^2$ |

The lengths refer to the sieve. Its shifts and the product used in the gcd tests can be longer. For the smaller proof, the 39 shifts cover even numbers up to 16,384, with 4 checked directly. In each of 8,300 successive blocks of length 16,170, the gcd tests find one prime close enough to the left endpoint that the translated intervals overlap. See [the calculation](../extras/odd-finite/smaller/checks/cover.py) and [a check by trial division](../extras/odd-finite/smaller/checks/confirm.py).

In the Fourier argument, removing the powers of two makes translation by one half reverse the sign of the sum. One can then approximate twice the frequency. A second lattice vector handles the case where a shortest one has a large even denominator. For the doubled moduli only half the characters contribute. The resulting savings, including those from smaller conductors, pay for the shorter analytic range.

The [optional change to $12n$](../extras/odd-finite/smaller/twelve.md) uses a [different lattice comparison](../extras/twelve/twelve.md) and extra harmonic terms. It is separate from the printed theorem. The [third paper](../v3/README.md) needs fewer indices and restricts the records, with a larger calculation below its analytic cutoff. These results have different premises.

**Status on 17 December 2026.** Corollary 1.2 uses the proposed ERH Theorem 1.1. The [review of the proposal](../../isigma1-review/README.md) and its [outstanding questions](../../isigma1/REVIEW.md) remain relevant. This working paper records tracked author verification under Protocol A. It includes neither a formal proof certificate nor an independent expert endorsement. The [Palomar revision](https://github.com/elliotglazer/ternary-goldbach/tree/bfc85f92f9b4bb369dd488316342444b3da4a666) provided analytic ideas. We did not rebuild its Lean development for this verification.

To reproduce the numerical checks and the source assembly, run `python3 -I -B checks/replay.py` from this directory with CPython 3.9.6 and compare with [the saved transcript](checks/replay.txt). The [final reading](../extras/four-review/final.md) includes commands to rebuild the PDF.

