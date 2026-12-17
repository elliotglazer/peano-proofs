# One prime table and a short search in each block

**TG-OFC01. Scope.** The [finite proof](finite.tex) gives a proof
in $I\Sigma_1$ for every odd integer in $[7,2^{29}-1]$.
It uses no analytic assumption. A bound for larger odd integers
starting at $2^{29}$ combines with it by a single comparison.
Counts in the analytic range and the numerical conditions from
which they follow are separate.

**TG-OFC02. Closed evaluations.** For $B=61000$ first enumerate
the odd primes through $B$. For a bit $i$ the candidate is $2i+1$.
In [the calculation](cover.py), the entries cleared for $d$
are precisely the odd multiples of $d$ beginning at $d^2$. Each is
composite, and the least prime divisor of an odd composite occurs on
the list of $d$ since it is at most the square root. The candidate
one starts unset. The bit for the last candidate $60999$ is
included. The reversal of the bits is solely for numerical input
with the most significant digit first. The result $A$ is the
integer with $i$th binary digit one exactly for those primes.

The initial $D$ has bits $k=2,\ldots,30499$ set. A shift by $j$
with bit $j$ of $A$ set clears precisely the remaining positions
$k$ for which $k-j$ indexes an odd prime. The complement of a
shifted word occurs only in its intersection with $D$, so all bit
operations can be restricted to the original $30500$ positions.
For each $6\le 2k+2\le61000$ this gives an explicit odd-prime
pair. The remaining target four is $2+2$. The zero test after
shift 50 and the stated cardinality occur on line one of
[the output](cover.txt).

Take $h=60060=2^2\cdot3\cdot5\cdot7\cdot11\cdot13$. Its many
small factors permit a short fixed list of offsets. The proof
uses the first $8938$ positive multiples of $h$. Indeed
$X=2^{29}-1=8938h+54631$. In each row try just
$$
 1,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103 .
$$
These are obtained simply by testing $(a,h)=1$ through $103$.
Each candidate $ih+a$ is odd, exceeds $23170$ and is at most
$X-4$. Since
$23170^2=536848900\le X<536895241=23171^2$,
the gcd test against the product of the $2584$ odd primes through
$23170$ is exact. A composite candidate has a prime divisor
through that endpoint. For a prime candidate all the factors of
the product are strictly smaller. Each row needs at most $22$
trials. Line two of the output records success of all $8938$ rows
in $32208$ trials, counting the successful trials as well.

Each selected prime $q$ supplies every odd number from $q+4$
through $q+B$. Appending the selected primes to the initial list
consisting of $3$ makes the first left endpoint seven.
Consecutive gaps, including the first, are at most $60060+102$.
Adding two gives the exact allowance needed for adjacency among
odd integers. The last remainder belongs to $[54528,54630]$,
inside $[4,B]$. This argument requires no check of every odd
target in turn.

The largest shifted word is bounded by $2^{61000}$ even if one
allows every shift in the table. The product in the gcd test is
bounded by $23170^{30500}$. All loops can use primitive recursive
bounds, including the Euclidean algorithm by decreasing remainders.
The same arithmetic gives the closed evaluations on numerals.
The role of the program is to record and check those evaluations.
The mathematical proof uses the indicated bit invariant, trial of
factors and interval arithmetic.

**TG-OFC03. Parameter choices and challenges.** A first version
of the search used $B=65536$. The cutoff then required 61 shifts,
through 293, because of the target $63274$. Reducing the binary
interval to $61000$ keeps a round endpoint safely above
$60060+104$ and uses just 50 shifts. On the second half, using
$30030$ instead would require $17877$ rows and more than twice
as many gcd tests with the same rule extended to offset $127$.
A larger spacing of $90090$ would have required a longer binary
interval. No optimality claim is needed.

[The independent validator](verify.py) uses trial division of
the odd candidates, tests all $30498$ even targets directly by
searching for an odd prime complement, and tests odd offsets
in increasing order in each row. For the row trials the possible
divisors come from independent trial division. A successful
candidate cannot have a common factor with $h$, so trial of all
odd offsets gives the same first success as trial of the shorter
list. The validator computes the first-success ranks in the list
and compares the total and all closed outputs to the record.
It then advances the rightmost covered odd value, checking
adjacency at each row. It has no shifted bit words and no gcd
against a large product.

The following deliberately weakened tests fail as required by
[the independent output](verify.txt).

* The first 49 shifts alone leave the even target $54244$.
* Limiting offsets to $102$ leaves rows 604 and 1240 with no prime.
* At row $6674$ the candidate $400840441=20021^2$ would pass
  a prime-divisor test using only $p^2<n$. The offset one must
  be refused. The first valid offset is 23.
* The actual maximum gap is $60162$ between $74414341$ and
  $74474503$. A binary interval ending precisely at that gap
  misses the odd integer $74474505$. The first prime after 3
  is $60077$, so omitting the initial 3 fails at seven.
  Omitting the last row also fails, since only the last interval
  reaches $X$.

**TG-OFC04. Reproduction.** I used CPython 3.9.6 and the
standard library. Run these two commands in this directory.
Each stdout stream reproduced its named output byte for byte.
The finite proof needs the first calculation only.
The proof fragment uses the project's LaTeX preamble and
the macro `\IS`. I checked typesetting with the preamble of
the odd-frequency text.

```sh
python3 -I -B cover.py
python3 -I -B verify.py
```

| File | SHA-256 |
| --- | --- |
| [Finite module](finite.tex) | `3335a6aa4c820ad53ad547c6ac04d729f2607b9e0ed1e03a847c6c35341204e5` |
| [Primary arithmetic](cover.py) | `d08fedcd6283d8fe7bb75f88f11ee0946dd5a2b67b571a850c8576a1175cb537` |
| [Primary output](cover.txt) | `256dd8ad3e5d1a44221a9cc5ad65933e8c52a7370adf4e8c30e08c716fd0ae5e` |
| [Independent arithmetic](verify.py) | `ed135c811988f8810a43abc80478288cb46d0202e2a0bd41253cc90482d954d8` |
| [Independent output](verify.txt) | `f192c8a24cdc291e4f541630b65a2fecb6c3b2120fa46b470f565538a167d847` |
