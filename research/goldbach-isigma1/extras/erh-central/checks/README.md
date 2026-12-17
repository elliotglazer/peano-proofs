# Exact controls for the central estimate

The diagnostics are original standard-library Python. They are examples and provenance checks. No theorem or asymptotic assertion is inferred from sampled data. I ran them with CPython 3.9.6 in isolated mode on the reviewed input editions in [the ledger](../README.md). Run from the parent directory of this guide after installation at `research/goldbach-isigma1/extras/erh-central/`.

```sh
python3 -I -B checks/exact.py | diff -u checks/exact.out -
python3 -I -B checks/phases.py | diff -u checks/phases.out -
python3 -I -B checks/graph.py | diff -u checks/graph.out -
python3 -I -B checks/edition.py | diff -u checks/edition.out -
LC_ALL=C shasum -a 256 -c SHA256SUMS
```

In an independent copy, supply the path to the root containing `research/` and `releases/` after `checks/edition.py`. This last invocation used `../../pe` from the original construction folder. The locale override avoids a local Perl failure with an unavailable UTF-8 locale. The same manifest was also checked with Python’s standard SHA-256. No other file input is used by the calculations. Each diagnostic raises an error on an unexpected result, including if a required deliberately altered case is indistinguishable in the tested data.

## TG-EC43. Two inversions

[exact.py](exact.py) and [reference output](exact.out). The test computes coefficient rows by multiplying the Lagrange polynomials over the rationals. It tests all their moments on $BM+1$ integer nodes, then enumerates the translated wire labels for the indicated small box. It uses the alphabets $(0)$, $(-1,1)$ and $(0,1,3)$ with $B=3,3,2$ respectively, and primes $2,2,3$. In each system $z\in\{-1,0,1\}$. The rows selecting degree $\sum e_j$ act on the values at the **common** scalar, then the transposed interpolation rows on the alphabet recover each basis vector. The checks passed for 114 moment equalities, 117 wire counts and 2,484 entries, including reduction of the recovered integer coefficients.

The deliberately altered calculations have a repeated interpolation node, a missing sample, the opposite sign of the translation, extraction of degree $BM$ for every exponent vector, reuse of one scalar across two independent sector copies with only the original degree-one extraction, selection of the highest nonzero degree when the prescribed coefficient vanishes, and identification of the two alphabet entries $0,3$ modulo 3 before interpolation. All seven were detected. The field in the examples is $\mathbb Q$. The proof for a general number field uses invertibility of the two determinants and the embedding bounds in [TG-EC36–38](../copies.md).

## TG-EC44. Signs, translations and valuation

[phases.py](phases.py) and [reference output](phases.out). Ordinary coefficient convolution computes both the initial mask and the reverse paired exchange, stripping the matching formal power of $\pi$ on the exponential side. Degrees $0$ to $7$, independent private exponents through one beyond the total, and $x=-2,0,3$ give 852 tests of both exchanges. The score check uses tag two. Opposite diagonal ratio and omission of the negative private factors are detected. For the two-tap translation the direct substitution in the fixed bivariate weight in the test is compared with the inverse coefficient formula at both shift signs and tags one through three. All 2,400 coefficient comparisons pass. Omitting the translation sign or the tap-binomial corrections is detected.

For $p=2,3,5,7,11$ and degree $0\le n\le 2p^2+2$, the coefficient of $Z^n$ in $\exp(\pi(Z-Z^p))$ divided by $\pi^n$ is
\[
 \sum_{j=0}^{\lfloor n/p\rfloor}\frac{1}{p^j(n-pj)!\,j!}.
\]
Here $\pi^{p-1}=-p$ cancels the sign. The script checks rational numerator and denominator orders plus $n/(p-1)$ against $nd_p$ for 431 coefficients. Changing $p^j$ to $(-p)^j$ fails at degree $p$ for all four odd primes. No sign failure at $p=2$ is required. Finally the two individual marker assignments at degree one in $(1+S)^2$ cancel in characteristic two. See [TG-EC17–21](../phases.md) for the proof without a truncation bound.

## TG-EC45. Rank increase on a masked path

[graph.py](graph.py) and [reference output](graph.out). Incidence matrices use a common deleted origin, with the dummy computed on the identified terminals. Elimination over $\mathbb Q,\mathbb F_2,\mathbb F_3$ checks all subsets of six old edges and either one new edge or four new edges including parallel choices. The Boolean path test is computed independently of the rank calculation. The 3,456 cases give 3,276 zero and 180 unit differences. Ignoring the old connecting paths, allowing any partial new path or requiring all parallel alternatives are each distinguished by counterexamples. The graph proof with arbitrary path lengths and numbers of edges is in [TG-EC13](../masks.md).

## TG-EC46. Editions and consumers

[edition.py](edition.py) and [reference output](edition.out). This reads E, R, P and G from the paths listed in the ledger, with fixed SHA-256 checks. It also computes the historical content identifier on P by the object framing on its bytes. The E 9212–16556 and R 9209–16553 blocks, inclusive, agree exactly. The printed citation inventory concerns literal citation commands in the indicated TeX ranges only. These checks are for version control. They cannot certify the meaning of a citation. For earlier controlled alterations of the edition inputs see [TG-EQ29](../../erh-qualification/README.md).

