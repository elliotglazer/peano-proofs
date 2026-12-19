# A bounded alternating-group witness

[alternate.mm0](alternate.mm0) and [alternate.mmb](alternate.mmb) include the [local proof](Local.md) and eleven more theorems. The first five check boundedness and renaming of the tag-1 trace. Six deductions redo the affected parts of the section argument with that formula inserted. The last theorem, `altLocalInputs`, still has eight mathematical premises and five syntax premises. The remaining parameter now covers tags 2 and 3.

Use $P(x,y)=(x+y)^2+x$ and right-nested pairs. For degree $i$ the ordinary payload is a list $w=(n,B,C)$. Pair the ordinary answer $a=(1,i,w)$ with the trace $t=(\ell,r,s)$. The final witness is $P(a,t)$. Its first coordinate is positive, separating this case from tag 0.

[alternate.py](alternate.py) implements these tests in arithmetic.

* Require $5\le i\le n$, positive strides and the group laws. Bound each field by the packed witness.
* The first $ni$ trace entries store $n$ permutations of $[i]$. Every row is total and injective. A first differing position witnesses strict lexicographic order for each earlier and later row.
* Next come $n$ successive blocks of length $i^2+1$. Each starts at 0. Scan positions $(u,v)$ lexicographically and increase the count by one precisely when $u<v$ and the image at $u$ exceeds the image at $v$. Each final count is twice a natural number.
* The last $i+1$ entries give factorials from $0!$ through $i!$, starting at 1 with the usual recurrence and final value $2n$.
* The list $w$ must be a bijection. For every product $xy=h$ require $\pi_{w(h)}(u)=\pi_{w(x)}(\pi_{w(y)}(u))$ at every letter $u$.

Thus $\ell=ni+n(i^2+1)+i+1$. Swapping the first two entries bijects even and odd permutations, so the rows exhaust the alternating group. Conversely every ordinary tag-1 isomorphism admits this trace. Those observations describe the mathematical interpretation. MM0 verifies the formula, its syntax and its use in the conditional deduction.

[The separate reader](alt_boundary.py) compares every subtest, five views and six specialized deductions to the earlier formulas. [The inventory](alternate_inventory.json) traces 149 theorems. The final theorem uses 134 previous theorems and 66 primitive rules. Both reference checkers accepted the proof. The JavaScript replay counted 620,981 proof steps.

## Numerical example

For the relabelled [input of order 60](../Packed.md), [permutation_trace.py](../permutation_trace.py) extends the existing ordinary answer with 1,866 entries. The saved [integer](../A5/a5.trace) is the entire 39,998,791-bit witness in unsigned big-endian order. Its SHA-256 is `1828c58c13e5266ea7acc2feb41ea7ab49caba4c1e56f3de09cfbe1653615229`. The replay extracts the nested pairs by integer square roots, reads every trace entry and checks all the conditions. It rejects four numerical changes. A separate test increments each of the 1,866 decoded cells in turn and rejects every change. The opposite product table fails with the original labels and passes with the inverse map.

~~~sh
python -B alt_boundary.py
python -B replay_alternate.py --ccheck /path/to/mm0-c --js /path/to/mm0/mm0-js/src --mutations
python -B ../permutation_trace.py --small
python -B ../permutation_trace.py --a5 ../A5
~~~

Only the final command needs the GMP Python binding listed in [Packed.md](../Packed.md).
