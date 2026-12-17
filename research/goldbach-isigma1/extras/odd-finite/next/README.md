# A cover for the range below $2^{28}$

17 December 2026. **TG-NF01.** The finite lemma in
[finite28.tex](finite28.tex) proves the three-prime assertion
in $I\Sigma_1$ for every odd integer from seven through
$268435455$. There is no hypothesis in that assertion.
In particular the following reduction holds in $I\Sigma_1$.
If a numerical hypothesis gives the three-prime assertion for
every odd integer at least $2^{28}$, that same hypothesis
gives it for all odd integers greater than five. No representation
count in the upper range is asserted for smaller integers.

## TG-NF02. The calculation

I adapted the [earlier finite proof](../finite.tex),
[calculation](../cover.py) and [independent checks](../verify.py)
by changing the cutoff, binary interval, row spacing and offsets.
The [previous record](../README.md) gives their arithmetic
interpretation. The changes affect only the numerical instances
and the boundary tests, so I repeated both computations.

Put $X=2^{28}-1$, $B=31000$, $h=30030=2\cdot3\cdot5\cdot7\cdot11\cdot13$.
A single sieve of $15500$ bits gives the prime indicators at
$2i+1$, $0\le i\le15499$. Striking every odd multiple of $d$
starting at $d^2$ for the odd divisors $d\ge3$ with $d^2\le B$
removes exactly the odd composites. Start with index zero unset.
The word $A$ uses the index as the exponent of two, so ordinary
numerical reading of the bit string uses the reversal in
[cover28.py](cover28.py). The word has $3339$ set bits.

The ones in $D=2^{15500}-4$ give exactly the target indices
$2\le k\le15499$. Clearing position $k$ via $2^jA$ with bit
$j$ of $A$ set gives two primes at indices $j,k-j$ and hence
an even sum $2k+2$. The use of a complement is within the
intersection with $D$, which allows bounded bitwise evaluation.
The first 39 shifts, through prime 173, leave $D=0$. Including
$2+2$ gives every even target from four through $B$.

For the second use of the word, take $M$ to be the product of
its odd primes through $16383$, since
$16383^2\le X<16384^2$. There are $1899$ factors.
We have $X=8938h+27315$. For $1\le i\le8938$ try $ih+a$
at the offsets $1\le a\le107$ with $(a,h)=1$. Every candidate
is odd, greater than $16383$ and below $X$. Thus if it has
a nontrivial common factor with $M$ it is composite, and if
it is composite its least prime divisor occurs in $M$.
The calculation tests the 23 allowed offsets in increasing order,
stopping at the first success in each row. The sum of all the
first-success ranks is $30915$. The [two recorded lines](cover28.txt)
give both results.

Prepending three covers the first odd number seven. The prime
selected in any row covers every odd number from that prime
plus four through that prime plus $B$. Consecutive selected
primes, including the initial three, differ by at most
$h+106=30136\le B-2$. The last difference $X-q$ belongs to
$[27208,27314]$, inside the binary interval. This proves coverage
through the last odd target without iterating over all of them.

## TG-NF03. Reproduction and negative tests

The [second computation](verify28.py) uses trial division and
direct tests of the prime complements at all $15498$ even targets
from six through $31000$. It tries every odd offset in order
until a prime is found and independently reconstructs the ranks
among those offsets not divisible by the six stated primes.
It checks the interval invariant and the two lines of stored
output. This avoids the shifts and multiplication of the
small-prime product. The [recorded tests](verify28.txt) include
these failures of altered conditions.

* With 38 shifts the even targets $7426,12886$ remain.
* Offsets only through $106$ leave row $8909$ without a prime.
* At row $68$ the candidate with offset one is
  $2042041=1429^2$. The least eligible offset giving a prime
  there is $19$. Strict comparison $p^2<n$ would omit the only
  prime divisor of the square.
* The maximal gap is $30136$ between $267507241$ and $267537377$.
  With a binary interval ending at $30136$, the odd target
  $267537379$ would be missed. The first prime after three is
  $30047$ and the last prime is $268408163$. Removing either
  the initial three or the final row loses an endpoint.

Both calculations terminate within the elementary bounds above.
The product is below $16384^{15500}$, and every shifted word
can be bounded by $2^{31000}$. The primitive recursive
interpretation uses only induction on integer calculations.
The closed values are evaluated on numerals. The diagnostics
below support the reading of that evaluation.

I used CPython 3.9.6 with the standard library and reran the
commands from this directory. Both outputs reproduced byte for
byte. The TeX module uses the macro `\IS` and the standard
preamble of the odd-frequency argument. I checked that
combination with Tectonic.

```sh
python3 -I -B cover28.py | cmp - cover28.txt
python3 -I -B verify28.py | cmp - verify28.txt
```

| File | SHA-256 |
| --- | --- |
| [Finite lemma](finite28.tex) | `b1fa4a3a3c1339d2ae7d3e6d3ee785e15f9a04ed8c809455e7656c444f294a23` |
| [Calculation](cover28.py) | `3e4d091fa36fa3ba9d7a8066d2a406284b916c660dda4057fa0c1554099bd524` |
| [Output](cover28.txt) | `beca11ed5f2cb5e23056f558d918177218e8364fd69ec19c1c01f0e327deebcc` |
| [Second computation](verify28.py) | `c77aa1daf78875ac8cc4f0e50ede8c20a6a02bb2265251e1a8c96e4871b21394` |
| [Output](verify28.txt) | `c897415db9b8bb6338247f1a514336ed06ec5ff7fe512adc4d0908f5c8f8f982` |
