# Energy near reduced fractions

Start with [the six-page supplement](windows.pdf) ([TeX](windows.tex)). It proves $R(N)l(N)^3>N^2$ for **every odd $N\ge 2^{38}$** under the exact hypotheses of [the second Goldbach article](../../v2/goldbach-isigma1.tex), referred to as B. Here $R(N)$ counts ordered triples with repetition and $l(N)=\lceil\log_2 N\rceil$. One can instead use the smaller finite exclusion in [the local supplement](../local/local.tex), Corollary 4.1. Both deductions are in $I\Sigma_1$. Neither uses the proposed proof of the exclusion itself.

For a quick check of the new step, read Lemma 3.1, then Proposition 3.3. At a squarefree denominator, add the wave over all unit numerators **before** taking the absolute value. At a common small offset this gives the untwisted wave up to a small correction at the primes dividing the denominator. The resulting lower bound for the energy lies on disjoint intervals where the coefficient in the cubic error estimate is smaller than the global one. Deducting that part of the global allowance is enough for the improved count. The original model and singular coefficient calculation still use the original arcs of B.

[The initial note](notes/first.md) explains the alternatives, including the loss from treating each center alone. The supplement incorporates the parity calculation of [TG-L19](../local/notes/two.md) and the finite singular sum of [TG-L08](../local/notes/four.md), giving their proofs where used. [The verification and version record](checks/windows.md) identifies the exact inputs, computations and changes. The [review of B](../local/checks/v2.md) covers the original analytic and Fourier calculations.

For the closed calculation in Lemma 3.2, run the following from this directory using Python 3.9 or later.

```text
python3 -I -B checks/bands.py
python3 -I -B checks/independent.py
python3 -I -B checks/bounds.py
```

The expected outputs are [the eight rows](checks/bands.txt), [a check by a separate arithmetic recurrence](checks/independent.txt), and [rational endpoint comparisons](checks/bounds.txt). To compile the paper run `tectonic --keep-logs windows.tex` with a current TeX cache. All mathematical inputs are specified in the source. This is an optional continuation, so B itself still states its original bound with coefficient six.


## Moving the analytic threshold to $2^{32}$

The [second six-page supplement](threshold.pdf) ([TeX](threshold.tex)) proves $10R(N)l(N)^3>N^2$ for **every odd $N\ge2^{32}$** under the original full cyclotomic exclusion at $d^2\le4N$. In this proof the residue calculation uses $.62$ before the enlargement to $.64$ in B. For existence below that threshold only the first two rows in B Lemma 2.1 are needed. This removes the row $h=65536$ with its 254 shifts. B itself and its original certificates remain intact.

Read Lemma 1.2 for the changed range, Lemma 3.1 for the two interval sizes, and the calculation before (4.1) for the sign of the deduction. The paper includes the harmonic estimate needed in place of any additional squarefree enumeration. [The working argument](notes/threshold.md) gives the motivation, and [the verification record](checks/threshold.md) follows the constants and applications through (4.1) and the count. [PROJECT.md](PROJECT.md) states both scopes.

Run `python3 -I -B checks/short.py` to replay the [rational endpoint checks](checks/short.txt), and `python3 -I -B checks/printed.py` for the [direct check](checks/printed.txt) of the printed tables, their cumulative weights and negative controls. The latter expects `threshold.tex` in this directory. Neither program needs a network connection or additional Python packages. The same TeX setup as for the first supplement suffices.

