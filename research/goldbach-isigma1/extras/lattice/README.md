# Frequency shifts and the conductor range

Read the [five-page supplement](lattice.pdf) ([TeX](lattice.tex)). Theorem 1.1 gives a proof in $I\Sigma_1$ of two **conditional** lower bounds on the number $R(N)$ of ordered triples of primes summing to an odd $N$. Put $\ell=\lceil\log_2 N\rceil$.

* From $2^{32}$ onward, $4R(N)\ell^3>N^2$.
* From $2^{38}$ onward, $R(N)\ell^3>N^2$.

The hypothesis is the absence of accepted records in the restricted search defined in §1. It uses [the bounded search](../window-review/narrow.tex), but only at $4d^2\le13N$, with $4d(H+2b_0)<7\ell\sqrt N$ for the height $H$ and radius $b_0$, and with input code below $2^{2^{3N}}$. No claim about a feasible runtime is made. For odd $5<N<2^{32}$ the first two rows of [B, Lemma 2.1](../../v2/goldbach-isigma1.tex) give existence unconditionally.

The [working note](notes/shift.md) explains the parity obstruction. Lemma 2.1 uses a half-period shift to reduce the determinant of the rational lattice and handles the unavailable parity class by choosing between two vectors. The bound near the original major boundary is a separate step. For the shorter range the additional changes are in Lemmas 4.1 and 4.2. The other steps use the proofs of [P and W](../windows/README.md) with their unaltered partitions.

[The ledger](checks/ledger.md) identifies all inputs and versions, including a review of the reduced-height clause of the bounded search. To reproduce the numerical comparisons with a standard Python 3.9 installation run the following here.

```text
python3 -I -B checks/endpoints.py
python3 -I -B checks/critical.py
```

Compare the outputs with [the endpoint transcript](checks/endpoints.txt) and [the gamma transcript](checks/critical.txt). The former reads this source and [the short-interval estimate](../windows/threshold.tex). The latter includes a separate polynomial positivity check for the gamma estimate using the Bernstein basis. The TeX source compiles with Tectonic 0.17.0. See [PROJECT.md](PROJECT.md) for the scope and relation to the parent article.

