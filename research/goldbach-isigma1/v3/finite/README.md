# Two tables for all odd targets through $2^{32}-1$

[Proof](../components/finite.tex) · [Primary calculation](checks/cover.py) · [Expected output](checks/cover.txt) · [Independent check and negative controls](second/README.md) · [Review](../../extras/finite-review/review.md)

Run the following in this folder with standard Python 3.8 or later.

```sh
python3 -I -B checks/cover.py | cmp - checks/cover.txt
python3 -I -B second/check.py | cmp - second/check.txt
```

The first line contains the number of odd candidates, the number of odd primes, the number of shifts and the last prime used as a shift. The second line gives the number of candidates in the progression, its prime count, its first and last primes, the maximum gap after adjoining 3 at the beginning, and the gap to the final odd target. The primality tables have **643,023 positions** in total. Only 98 shifts of the first table are needed. This is a closed calculation with a bounded loop proof, independent of any zero exclusion.

| Input | Table length | Primes | Result |
| --- | ---: | ---: | --- |
| Odd integers through one million | 500,000 | 78,497 | Every even number from 6 through one million occurs as the sum of a listed prime and one of the first 98 listed primes. |
| $1+30030i$ through $2^{32}-5$ | 143,023 | 35,252 | Starting at 3, successive gaps are at most 990,990. The final distance is 16,634. |

The bit counter starts at zero. The absence of a bit at positions 0 and 1 of the initial missing set excludes sums 2 and 4. The latter is supplied separately. The implementation uses mutable byte arrays for the sieve and an integer for shifts. In arithmetic the two tables and every intermediate value can instead be encoded as bounded strings of bits. The demonstration of each loop invariant and the evaluation on numerals are distinct from proving a general assertion about prime gaps.

## How the progression was chosen

The [initial search](notes/search.py) and [run](notes/search.log) scored candidate progressions, including initial empty runs in a preliminary gap score. The [second search](notes/hunt.py) and [log](notes/hunt.log) separate internal gaps from endpoints. Optimizing the longer table permits smaller, less memorable parameters. We used the simple primorial $30030$ with residue one and a round binary bound. The [greedy search](notes/thin.py) and [output](notes/thin.log) give a 65-shift alternative with a longer list to specify. That script uses Python 3.10 or later. For alternative lists and the endpoints that fail under deletions see [TG-FC01–10](second/README.md) and [the separate analysis](../../extras/finite-review/review.md). The primary argument uses none of these searches or alternate lists.

