# Ternary Goldbach with $\Sigma_1$ induction, second draft

[29-page paper](goldbach-isigma1.pdf) · [TeX](goldbach-isigma1.tex) · [First draft](../article/goldbach-isigma1.pdf) · [Bounded-record supplement](../extras/local/local.pdf) · [Finite calculation](checks/cover.py)

For any counterexample $n$ to ternary Goldbach, $I\Sigma_1$ proves that an accepted numerical ERH record exists for a cyclotomic polynomial $\Phi_d$ with $1\le d\le2\sqrt n$. The arithmetic test, with its preliminary checks, is the one in [§4.3 of the ERH proposal](../../isigma1/erh-isigma1.tex). For odd $n\ge2^{38}$, exclusion of those records at this $n$ also gives
$$
                 6R(n)\lceil\log_2 n\rceil^3>n^2
$$
for the number $R(n)$ of ordered triples of primes, repetitions allowed. **Corollary 1.2 uses the proposed ERH theorem.** It is the only step depending on a proof of the exclusion. See the [scope](../PROJECT.md), [update and proof checks](CHECKS.md) and [open questions on that proposal](../../isigma1/REVIEW.md).

| Quantity | First draft | Second draft |
| --- | ---: | ---: |
| Analytic threshold | 132,000,000,000,000 | 274,877,906,944 |
| Last odd integer covered by the finite proof | 132,216,273,240,065 | 274,877,906,945 |
| Largest prime table in the primary calculation, bits | 8,388,608 | 4,194,304 |
| Quotient blocks | 483 | 3 |
| Word shifts | 123,248 | 593 |
| Coefficient $c$ in $cR(n)\lceil\log_2 n\rceil^3>n^2$ | 21 | 6 |

The inputs to the finite proof are three integers $h$ and three lower cutoffs. [This short program](checks/cover.py) verifies all the required sums. [A second check](checks/add.cpp) recomputes the primes, adds the indices directly and rejects five deliberate errors. The analytic argument pairs conjugate characters with the same additive twist, uses the Euler terms averaged over the full character group, and charges the major and minor arcs against one integral.

**Separate refinement.** [Corollary 4.1 of the supplement](../extras/local/local.tex) gives the count from absence of a *bounded* family of the original records. Put $\ell=\lceil\log_2 n\rceil$. Its range includes only indices with $200d^2\le729n$. The record center $a+iT$ and radius $b$ satisfy
$$
 0<T,\qquad d(T+2b)<\tfrac52\sqrt n\,\ell,\qquad
 \tfrac12+\frac1{5\ell}<a-2b,\qquad a+2b<1 .
$$
There are additional explicit restrictions on the precision, order, coding and inputs. This shows how local the analytic argument is. The upper bound on the search is far too large to be a practical verification of ERH. No such search is used to obtain the finite proof below $2^{38}$.

## Reproduction

In this directory run

```sh
python3 -I -B checks/replay.py
python3 -I -B checks/replay.py --all
```

The first command checks [assembly](combine.py) and the three sums of sets. With `--all` one also needs C++17. See [recorded results](checks/replay.txt), [computation notes](COMPUTATIONS.md) and [the research guide](../RESEARCH.md). These are mathematical working papers dated 17 December 2026. The original releases and their verification status are unchanged.
