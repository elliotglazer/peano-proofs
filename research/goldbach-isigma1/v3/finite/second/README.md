# Independent check of the finite cover

Run `python3 -I -B check.py` with Python 3.8 or later and compare
to [check.txt](check.txt). The checker uses the standard library.
It locates [the primary program](../checks/cover.py) relative to
its own path.

## TG-FC09. Calculation and controls

For each candidate list through a limit $Y$, the validator finds
every prime through $\lfloor\sqrt Y\rfloor$ by trial division.
It uses this small list directly up to the root. At larger
candidates, coprimality with the product of the small primes is
equivalent to primality. The validator compares these independent
decisions at all $500000+143023$ positions to the flags from
the two progression sieves. It then searches for a prime complement
for every even target from 6 through $10^6$, allowing the first
98 odd primes as a summand. The separate case $4=2+2$ is immediate.

For the odd targets the checker keeps the least odd number not yet
covered, starting at 7. Each prime $p$ from the prefixed 3 and
the second list must satisfy $p+4$ at most the current least
uncovered number. Each successful step sets the next required odd
number to $p+10^6+2$. The check passes through $2^{32}-1$.
Finally the independent counts, endpoints, last shift, gap and
terminal remainder reproduce both lines of the primary report.

The two flag alterations remove the prime 3 and mark the composite
30031. The first 97 odd primes alone fail at 503222. Omitting the
initial 3 leaves 7 uncovered. Reducing the binary cutoff to the
actual maximum gap misses 3441708273. Extending the final target
even one odd position beyond the last available interval fails
at 4295950663. The checker requires these specific failures.
It leaves the primary code and evidence unchanged.

## TG-FC10. Version record

| Source | SHA-256 |
| --- | --- |
| [Primary program](../checks/cover.py) | `958b2c9551813832493514a985beb52dc126cdf7c589e3a5e69ec010f5f6b99a` |
| [First standalone check](drafts/01-check.py) | `f2e61c011667b2dd679efdae65ab47d80fdd074a533e3d433bd6f5ec81abbc82` |
| [Final standalone check](check.py) | `8f8a69208feea5d5039ff85070dcf4837efdb7d39ce24eb561683866a7c00e2e` |
| [Expected output](check.txt) | `a7b4ac8dad6a522618bdff1e571d719ae5de2515c94433d66229b0722aedea6b` |

Both versions produced the same output in Python 3.9.6.
The final check derives the report from its own rows in place
of the earlier literal report comparison. The arithmetic proof
uses the closed finite calculation and the stated integer
invariants. The replay provides a second evaluation.

