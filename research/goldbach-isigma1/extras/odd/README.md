# Odd frequencies in ternary Goldbach

The [nine-page proof](short.pdf) reduces the analytic threshold to $2^{29}$, with the conditional lower count $6R(N)l(N)^3>N^2$. Its numerical exclusion allows conductors up to $d^2\le8N$. Start with [the scope](PROJECT.md) and [the TeX](short.tex). The estimates apply to every odd integer in the indicated range. The smaller arguments of the [bounded search](../lattice/lattice.tex) and the lower threshold here are different tradeoffs.

For an independent reading, take the analytic character argument of [B](../../v2/goldbach-isigma1.tex) up to the proof of Theorem 6.2 and the sharper paired inequality of [V Lemma 2.1](../window-review/narrow.tex). Then read §2 of this supplement. Doubling the lattice in §3 would lose too much at an even denominator without the restricted character average of §2. The two copies at each odd modulus in §4 have equal energy. In §5 both the odd target frequency and the sign of the translated approximation are needed to add the two main terms.

* [Original working note](notes/doubling.md) records the shift, cancellation problem, averaging and second-moment alternatives. [Cutoff and count note](notes/range.md) gives the numerical development and the reason for using an upper bound on each subtracted coefficient.
* [First manuscript](drafts/01-short.tex) established the weaker constant 24. [Second manuscript](drafts/02-short.tex) gives 6 using more precise ranges and the additional estimate for the primes dividing $N$. It is byte-identical to the TeX above. [Revision script](drafts/to-six.py) reconstructs the revision from the first text in an independent copy of the drafts directory.
* [Tracked application checks and findings](checks/ledger.md) include source pins, changes and the limits of review. [Exact rational replay](checks/bounds.py) checks the scalar bounds. [Character tests](checks/slots.py) and [energy tests](checks/savings.py) include deliberately false variants.
* [Working calculations](drafts/01-bounds.py) contain a failed bound on the rounded major cutoff. [Corrected calculation](drafts/02-bounds.py) covers the first manuscript. [Revised calculation](drafts/03-bounds.py) covers the new rows. The final replay also checks the displayed intermediate roundings. See the ledger before interpreting a draft.

To test the main estimates from this directory under CPython 3.9.6 or later, leave assertions enabled.

```sh
python3 -I -B checks/bounds.py
python3 -I -B checks/slots.py
python3 -I -B checks/savings.py
```

The corresponding transcripts are [bounds](checks/bounds.out), [characters](checks/slots.out) and [savings](checks/savings.out). A TeX build with Tectonic 0.17.0 uses `tectonic short.tex` with the usual resources. [Manifest](files.sha256) binds the distributed files including the archived PDF. Metadata in a fresh PDF can vary. No code run is needed as a premise of the mathematical proof.

An open optimization is to preserve the lower threshold with the smaller conductor or height windows of the earlier work. The short-vector argument can double the length and the proof in §2 currently budgets for that full length. A reduction would need either another choice of approximant or a bound at each conductor actually used after that choice.

