# Computations for the second Goldbach draft

## TG-BN1. The only finite coverage computation needed

Run `python3 -I -B checks/cover.py` in this directory. The complete [input and calculation](checks/cover.py) use CPython's integer arithmetic, a progression sieve and three additions of sets. The [expected output](checks/cover.txt) is the table in [Lemma 2.1](components/finite.tex), with columns $h,t,K$, shifts, last shift, first odd and last odd.

For each $h$ the word has $W=2^{22}$ binary entries. Each set bit $i$ means exactly that $1+hi$ is prime, because every odd composite has a factor $d$ with $d^2\le1+hi$, and the sieve starts at or above the square. No primality algorithm from a library is used. The table for step two also suffices to find the least lift in every needed odd residue class. The last possible lift test has index $64h-1\le W-1$. The implementation stores one byte per sieve entry before forming an integer, reversing the sequence so the bit for zero is least significant.

A shift by $j$ with bit $j$ set can clear only a position $u$ with another bit at $u-j$. Thus the three final zero words for the missing positions prove a sum decomposition for each quotient in the required interval. The proof in the article handles all lifts from the same quotient interval. In particular the end value $n=hW+1$ has $n-2=hW-1$, so $v=W-1$. At the lower edge $v\ge t+K$ covers every possible $s$. The separately supplied $7$ and the three overlaps leave no odd integer uncovered through $2^{38}+1$. The induction and interpretation of this closed finite evaluation are given at the end of the lemma. These checks require neither a prime gap estimate nor verification of a binary Goldbach table.

## TG-BN2. Second implementation and controls

[Direct addition](checks/add.cpp) · [Results](checks/add.txt) · [Runner](checks/replay.py) · [Full output](checks/replay.txt)

The C++17 run performs an ordinary prime sieve through $2W$. Every necessary trial prime is below this limit since the last progression stops below $2^{38}$. Repeated modular halving starting at $-1\bmod p$ finds the unique forbidden residue. It checks this residue by multiplication and exempts the prime itself. It enumerates the surviving indices, testing individual integer sums for each chosen $j$. The number of newly covered indices is counted and every hit is checked again. The restrictions on the intended last shift, count, lift and final interval are tested independently. All products are within unsigned 64-bit range. No bit shift is used in this check.

The three tables have 564,162, 396,759 and 331,319 primes. The calculated totals are $132+207+254=593$ shifts. The runner requires a specific nonzero exit and diagnostic on substituting a bad lift, altering the modular residue, skipping a required sum, opening an interval gap and shortening the endpoint. These negative tests do not enter the mathematical conclusion. A local execution of the primary program on arm64 took about 0.6 seconds, excluding the independent check and typesetting. This timing is not a bound.

## TG-BN3. Further computations and assembly

The command `python3 -I -B checks/replay.py --all` runs the above checks plus the [range tests](../extras/range/checks/range.py), [endpoint calculations](../extras/local/checks/cutoff.py), [bounded-record checks](../extras/local/checks/scalars.py), [margin tests](../extras/cross/margins.py) and [optional coefficient tests](../extras/cross/coefficient.py). Each output is compared byte for byte to the matching sidecar. The universal arguments are in the [article](goldbach-isigma1.tex), [supplement](../extras/local/local.tex) and associated notes. CPython 3.9.6 and Apple Clang 17.0.0 were used for this replay. The programs and their arithmetic implementations are external execution evidence. No inference from the soundness of a programming language occurs in the formal theory.

For the optional PDF comparison use Tectonic 0.17.0 and the Python packages listed in [the first computation record](../COMPUTATIONS.md). Run

```sh
out=$(mktemp -d)
python3 -I -B combine.py "$out"
cmp "$out/goldbach-isigma1.tex" goldbach-isigma1.tex
SOURCE_DATE_EPOCH=1797490800 tectonic --keep-intermediates --keep-logs "$out/goldbach-isigma1.tex"
python3 -B checks/print_check.py goldbach-isigma1.pdf goldbach-isigma1.tex --aux "$out/goldbach-isigma1.aux" --index checks/locations.tsv --compare "$out/goldbach-isigma1.pdf"
```

The [print report](checks/print.txt) covers 29 pages, 67 labels, 117 named destinations, 162 internal links and five distinct URLs. The comparison uses a single rendering environment. TeX bundles and PDF metadata can vary. To verify all file hashes, run `LC_ALL=C shasum -a 256 -c SHA256SUMS` one directory above this one.
