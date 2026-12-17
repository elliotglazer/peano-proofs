# Computations and reproduction

Run in the directory containing this file. The checks create temporary files outside the archive. The code uses integer and rational arithmetic for decisions. CPython 3.9.6 and Apple Clang 17.0.0 on arm64 were used for the full replay.

```sh
LC_ALL=C shasum -a 256 -c SHA256SUMS
python3 -I -B checks/replay.py
python3 -I -B checks/replay.py --all
```

[Replay program](checks/replay.py) · [Full output](checks/replay.txt) · [Finite lemma](finite.tex)

## TG-N1. Primary calculation

[The entire checker](finite/sparse.py) has no files or options as inputs. Run `python3 -I -B finite/sparse.py`. The [recorded rows](finite/receipts/sparse.txt) give $h,K,B$, number of shifts, greatest offset used, number of probes including skips, and inclusive endpoints. The run compares the complete output. Each block is required to finish empty before proceeding, independently of the reported statistics.

| $h$ | $K$ | $B$ | Shifts | Last offset, maximum | Probes | First odd | Last odd |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1 | 1 | 132 | 375 | 376 | 9 | 4,194,305 |
| 1,024 | 20 | 1 | 181 | 1,189 | 1,190 | 2,117,635 | 2,147,483,649 |
| 131,072 | 75 | 481 | 122,935 | 5,869 | 1,952,668 | 278,265,859 | 132,216,273,240,065 |

**Why the data suffice.** Take $W=2^{21}$ and $C=2^{13}$. The sieve for $1+hi$ erases precisely composites and the exceptional 1. For odd $d$ the inverse exists, and the first erased term divisible by $d$ is at least $d^2$. A composite's least prime factor suffices. Applying this with step two and $64h$ entries gives, for each odd $a<h$, the first prime $a+hs$ with $0\le s<128$. All searches return and $K$ is the greatest such $s$. This accounts for the largest prime table of $8,388,608$ binary entries, represented by one byte each in this implementation. The second sieve has $W+C$ entries.

An anchor on block zero has the sieve test. In a later block use $p=1+h(bW-c)$ and keep it only upon finding $a^{(p-1)/2}\equiv-1\bmod p$ and passing the short divisor test. For every prime factor $\ell$ of $p$, the order of $a$ modulo $\ell$ divides $p-1$ and does not divide $(p-1)/2$, hence contains the full power of two dividing $p-1$. In particular $h\mid\ell-1$. Testing $1+h,1+2h,\ldots$ up to $\sqrt p$ is then decisive. Failed candidates can be skipped freely. There is no assumption that any fixed list of modular bases detects all composites or accepts all primes.

Bits in the initial block have indices $t\le x<W$, with $t=2$ in row one and 2048 in the other rows. Later blocks start at zero. On block zero the two indices are $x-c,c$. On a later block they are $x+c,bW-c$. Clearing the bit requires both corresponding primes. Reversing the bytes to form the binary integer puts index zero at the least significant bit. The shift implements exactly these two additions, and bits outside the current mask have no effect. For $n-2=a+hv$ the quotient $v-s$ lies in $[t,BW)$ whenever $3+h(t+K)\le n\le1+hBW$. The two primes for its indices sum to $2+h(v-s)$. The third prime $a+hs$ completes $n$. The intervals overlap, with $7=2+2+3$ handled separately.

This finite evaluation is the only computation essential to the first implication. Bounded invariants and closed primitive recursive evaluations give the mathematical interpretation in §2. The executions rely in practice on the interpreters, compilers and hardware. No compiler or executable is assumed sound within the arithmetic proof.

## TG-N2. Separate sieve of the same ranges

[Source](grid/checks/segments.cpp) · [Output](grid/checks/segments.out) · [Mutations](grid/checks/segment-controls.py) · [Rejections](grid/checks/segment-controls.out) · [Detailed check](grid/checks/joined.md)

The C++17 calculation forms a separate small-prime sieve, sieves the remote windows by their congruences, checks positive modular witnesses against that sieve, and marks individual sums by integer addition. It uses unsigned 128-bit intermediates for modular multiplication. It reproduces all three rows. Exactly 918 primes in the tested windows were skipped in the last row. No accepted entry failed the sieve. The four controls alter the inverse, a required sum, a positive witness and an endpoint. Each was rejected. This implementation has different auxiliary storage costs from TG-N1.

## TG-N3. Different parameters and an explicit witness file

Part of the earlier proof has a second reproducible cover. Here $W=2^{18}$, $C=2^{13}$, and $(h,t,B)$ takes the values $(2,2,5),(1024,2048,9),(2^{20},2048,481)$. The [full progression sieve](finite/sieve.py) gives [these results](finite/receipts/sieve.txt). The [producer](finite/cover.py) can omit unhelpful primes. It gives [these counts](finite/receipts/cover.txt) and a [1,656,356-byte trace](finite/independent.bin) with SHA-256 `d5f506e28d5727ac6bf821c1483b696a605ec82475097f66ce58a68113674b14`. Rebuild and compare its bytes from scratch with `--all`.

For each layer the file records $h/2$ representative bytes, one flag byte for each of $W+C$ indices and then $B$ lists. Each list has two little-endian offset bytes and a nonzero flag per anchor, ending in three zero bytes. A positive flag only asks the [independent checker](finite/replay.cpp) to check the prime. It performs its own ordinary odd sieve, computes residues by modular halving, sieves all indices in each progression and adds the accepted indices directly. It checks bounds, all required sums, interval joins and end of file. The largest index array here has $481\cdot2^{18}=126,091,264$ entries. This is an alternative to the smaller primary calculation.

[Acceptance](finite/receipts/replay.txt) · [Deliberate faults](finite/control.py) · [Results](finite/receipts/control.txt)

Controls include 6,758 direct factor tests. For instance 49141 passes a modular test and is rejected using the divisor 157. Seven invalid traces fail, covering truncation, three kinds of bad primes, an uncovered sum, an interval gap and trailing data.

## TG-N4. Further diagnostics

The [example generator](finite/triple.py) returns [actual triples](finite/receipts/triple.txt) on sample and boundary cases. The [primitive inequalities](grid/checks/primitive_bounds.py), [Fourier arithmetic](cloud/checks/fourier.py), [gap bounds](cloud/checks/gaps.py) and [optional mediant calculation](grid/checks/mediants.py) have recorded outputs alongside them. These are cross-checks. The inequalities for variable arguments are proved in the text. The last calculation concerns a separate refinement. The main result uses $d^2\le4n$.

## TG-N5. Assembly and typesetting

```sh
out=$(mktemp -d)
python3 -I -B combine.py "$out"
cmp "$out/goldbach-isigma1.tex" article/goldbach-isigma1.tex
SOURCE_DATE_EPOCH=1797490800 tectonic --keep-logs --keep-intermediates "$out/goldbach-isigma1.tex"
python3 -B checks/print_check.py article/goldbach-isigma1.pdf article/goldbach-isigma1.tex --aux "$out/goldbach-isigma1.aux" --index checks/locations.tsv --compare "$out/goldbach-isigma1.pdf"
```

[Assembler](combine.py) · [Label and page index](checks/locations.tsv) · [Print check](checks/print_check.py) · [Print report](checks/print.txt)

Tectonic 0.17.0 generated the PDF. The optional rendering comparison used Python 3.12.14 with pypdf 6.21.4, pypdfium2 5.13.0 and Pillow 13.0.0. Fonts, bundles and PDF metadata can affect rendered or binary digests. The semantic comparisons use the source and page labels. The article has 28 pages, 63 numbered or named labels in the index, 112 named destinations, 152 internal links and five distinct external URLs.
