# An even companion in the Goldbach lattice

Read the [three-page supplement](lower.pdf) with [O](../odd/short.pdf). The [source](lower.tex) replaces the estimates needed at $2^{28}<N<2^{29}$. For larger odd $N$, its hypothesis implies O's and hence gives the same coefficient 6. The tradeoff is the enlarged conductor range $d^2\le13N$. See [scope](PROJECT.md) for the conditional statement.

* [Working note](notes/selection.md) develops the active character and companion argument, with an obstruction to tightening the two length constants to $1.62,5.05$.
* [One schedule over the entire range](notes/common.md) gives a second derivation suitable for a single article, using the same estimates at all odd $N\ge2^{28}$. It requires a separate check on local arc widths and the transition in the number of negative terms.
* [Protocol A ledger](checks/ledger.md) records both proof checks, dependencies, quantitative tests and findings, with [file hashes](files.sha256).
* [First text](drafts/01-lower.tex), [second](drafts/02-lower.tex) and [final text](drafts/03-lower.tex) preserve the preparation. They differ by layout only. The first [arithmetic draft](drafts/01-lower.py) checks the two low rows. A [later exploratory test](drafts/03-lower.py) includes an invalid relaxation to $L=20$ in the integrated schedule. Its failure and correction are documented in the ledger.

Replays from this directory, with assertions enabled under CPython 3.9.6, are

```sh
python3 -I -B checks/lower.py
python3 -I -B checks/conductors.py ../odd/checks/slots.py
```

Compare the results to [scalar transcript](checks/lower.out) and [diagnostic transcript](checks/conductors.out). The arithmetic checks use standard library rational operations. The small group tests take [the previous character enumeration](../odd/checks/slots.py) as input and verify its hash. No program output is a premise of the argument. Use `tectonic lower.tex` with Tectonic 0.17.0 and the usual resources to typeset the article.

Further progress on the threshold would require better major estimates or an additional saving in the total energy, since both the minor estimate and the near-center estimates become less favorable at smaller scales. The [working example](notes/selection.md) shows a limitation of further reductions in the lattice bounds alone.

