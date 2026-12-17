# Optional finite certificate and auxiliary checks

17 December 2026. The [4096-bit proof](../shorter/appendix.tex)
and its [computations](../shorter/README.md) are the primary
argument. The certificate here gives a separate verification of the
same finite coverage below $2^{26}$. It supplies no premise to the
primary calculation. The conductor comparison at the end concerns
the separate $12N$ refinement.

## TG-CP01. Exact interpretation

The [TeX paragraph](single.tex) includes a
[3152-bit integer](certificate.hex), printed most significant
hexadecimal digit first, without a prefix. Concatenate the lines,
then read bits starting at the least significant bit. For each
of the first fifteen auxiliary rows and then the last 558 rows,
consume one bit per allowed positive offset, in increasing order,
starting over with that list's smallest offset at the next row.
A zero discards the offset. A one requests the ordinary test of
coverage at that hit. In the auxiliary rows stop once the required
3780 positions are all present. In a final row stop at the first
one. A row with no such stop invalidates the certificate.

The first $1321$ bits account for $526$ successful offsets. In
the first auxiliary row these select $34$ entries at most $8191$
and the prime indicator is checked for each. The other $492+558$
selected entries are strictly larger than $8191$ but below
$2^{26}$. They are odd. Form their product. This one product of
bit length $21459$ has gcd one with the product of all odd primes
through $8191$, of bit length $11634$. Every possible composite
in the specified range has a prime divisor through $8191$.
This proves primality of all retained entries. The shifts and
interval endpoints are exactly the tests of TG-B02. No condition
on a discarded offset is necessary. This verifies coverage, while
the primary proof and its independent controls check the exact
trial counts as well.

The generator uses direct trial division. It computes the bits
by deleting targets with an ordinary prime complement from a
finite set. The validator has a separate prime-word calculation,
using the geometric sum of a progression of bits for each odd
$d$. The [first validator](drafts/01-check.py) and
[output](drafts/01-check.out) used individual clearings.
The [current validator](checks/check.py) and [output](checks/check.out)
use the unexpanded sum. For each $d$, $u=(d^2-1)/2$ and
$m=1+\lfloor(4095-u)/d\rfloor$ the word to clear is
$\sum_{j=0}^{m-1}2^{u+jd}=2^u(2^{md}-1)/(2^d-1)$.
This quotient is integral by the finite geometric identity.
No software axiom is needed for these bounded integer operations.

[The generator](checks/generate.py) and validator were tested with
CPython 3.9.6. To reproduce the comparison and all negative tests
run the following from this directory.

```sh
python3 -I -B checks/generate.py | cmp - certificate.hex
python3 -I -B checks/check.py | cmp - checks/check.out
LC_ALL=C shasum -a 256 -c files.sha256
```

Setting the first discarded bit corrupts the indicator check.
Blanking the auxiliary or the final bits separately leaves a
required row unfinished. A trailing high bit fails the exact
consumption test. Toggling bits 1321 and 1322 chooses
$120137=19\cdot6323$ in place of $120121$ and the modified rows
still cover the interval geometrically. The final gcd rejects
this example. Inserting [the paragraph](single.tex) and a blank
after the test assembly in TG-B08, before the references,
gave TeX digest
`0116c52fe75f7b53a2cd890790c483693bfdbda5e4fb08edfab31498e04bf2c9`,
40 pages with Tectonic 0.17.0. This was an optional typesetting
test using that assembly.

## TG-CP02. Candidate-selection experiments

The files in `drafts` preserve search programs. The outputs of
these programs are not passed to the proof. In particular
their timings, selection heuristics and trial counts have no
logical role.

* [Batching](drafts/batch.py) considered a product $Y$ of
  trial entries and the quotient $Y/\gcd(Y,M^e)$.
  A candidate prime larger than all primes of $M$ divides
  that quotient. A composite is rejected by divisibility
  if the test has stripped out all of some small prime.
  For the full final list at one offset, each such $p$ is
  at least $17$. At most $\lceil558/p^a\rceil$ of the indices
  can give a multiple of $p^a$, by invertibility of $120120$
  modulo $p^a$. The total multiplicity is at most
  $33+2+1+1+1+1=39$. In an auxiliary row use the $232$ odd
  offsets through $463$ and $p\ge11$, giving at most
  $22+2+1+1=26$. Hence power 64 works, with wide integers.
  The variant `noisy` with too few powers admits 39 composite
  entries. The other heuristic exponents have no general claim.
* [Modular filtering](drafts/ferm.py) isolated another unsafe
  shortcut. Testing $2^{q-1}=1\bmod q$ admits $75361,113201$
  and $7207201$ in the retained lists. A secondary small-divisor
  filter happens to remove the failures in this run. The only
  legitimate uses of the filter here are exploratory.
  The printed count 37 of groups in this program is a retained
  loop counter, independent of the actual modular-test cost.
* [Greedy covers](drafts/greedy.py) and
  [cyclic orders](drafts/direct.py) tested different offsets.
  These are rankings of candidate choices only. In the greedy
  report the word `min` records the greedy output and is not
  an optimality claim. In particular the cyclic ranking is
  unqualified until the entire shifted interval is certified.
  The fixed order was kept for the paper.

[Selected comparisons](checks/alternative.py) omit the timing
loops. The [output](checks/alternative.out) retains the adverse
cases. [Greedy results](drafts/greedy.out) and
[cyclic results](drafts/direct.out) can also be regenerated.

```sh
python3 -I -B checks/alternative.py | cmp - checks/alternative.out
(cd drafts && python3 -I -B greedy.py | cmp - greedy.out)
(cd drafts && python3 -I -B direct.py | cmp - direct.out)
```

## TG-CP03. Independent conductor comparison

I checked the separate TG-LG16 computation of digest
`791500693b9e4dde19cf9102b9fe2dc7b9215eeafc5f3adee5d578483f53bb65`
against [TG-S11–13](../smaller/twelve.md) and
[the 4096-bit text](../shorter/drafts/02-appendix.tex).
The premise is absence of records for $d^2\le12N$ at all heights,
and the count uses coefficient 100 from $2^{26}$. For the new
range only, take the switching threshold $1.65$ and even cap
$5.19$. The horizontal coordinate constraint before doubling is
at most six in square. This gives $q^2\le24T$ even though
$5.19^2T>24T$. The proof in TG-S13 uses the convex upper bounds
at both endpoints of the actual switching interval. I retained
lower and upper rational bounds for its nonrational endpoint.
The old small argument $X\le7660$ already fits the first cap.

The new restored-wave allowance is at most
$86257/50158720<.00171969$. The changed logarithm subtractions
$1.66$ and $.488$ fit $2.17-\log1.65$ and $2.138-\log5.19$.
The new $D$ values $1.273,1.236$ increase the slack in the
pointwise condition $t+2a<D$ and retain the sign of $h'(a)$.
The stronger cumulative mass in TG-S12 holds at $y/j$ also
for $j=4$, so it replaces the primitive in TG-B05 with
$2y\log(y/j)-.49y+8.7j^2/y$. My lower weights, in millionths,
were $(10339497,8576070,6936810)$ and
$(9975948,8264050,6677026)$. The final rounded scores are exactly
$12001/3900000$ and $770629/225375000$, both above $.003$.
All conductor and coefficient changes are fixed inequalities
on the existing arithmetic names. The transfer at TG-B06
continues to apply, using TG-S11–13 above $2^{27}$.

The [separate arithmetic check](checks/conductor.py) verifies
the digest of the earlier numerical tests and recomputes them,
then tests the changed endpoints with positive exponentials
and exact powers. [Output](checks/conductor.out).

```sh
python3 -I -B checks/conductor.py | cmp - checks/conductor.out
```
