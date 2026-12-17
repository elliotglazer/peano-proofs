# CR-X · Reproduction record

17 December 2026 UTC, Python 3.9.6 standard library. The scripts were written for this project. All input tuples, finite ranges and deliberately invalid cases are generated inside the scripts. No external dataset or source code is used. From this folder's parent, run

```sh
python3 -I -B checks/filter.py | cmp - results/filter.txt
python3 -I -B checks/pattern.py | cmp - results/pattern.txt
python3 -I -B checks/five.py | cmp - results/five.txt
shasum -a 256 -c SHA256SUMS
```

All three comparisons returned identical bytes on replay. The [inventory](../SHA256SUMS) binds the exact sources, tests and outputs. Failures raise exceptions, including failures to see the designated counterexample. Code and output checks are illustrative. They are unnecessary as assumptions in any proof of the article. In particular the physical dimension cutoffs and common chart weights are given by the mathematical constructions and were not expanded. The scripting runtime has not been formally verified.

## CR-X01 · Physical alphabet and the filter

[Program](../checks/filter.py), [observed output](../results/filter.txt). Build an integer-valued Gram test $F(x,y)=f(x)\overline{f(y)}$ on two and three sites with one or two bits per pair, with a nonempty set of zero vertices. Independently sum tensor effects in integer Gaussian coordinates, keeping the nonconstant residual strings as separate indices until their outcomes are combined. Compare to direct enumeration of physical exteriors. The common denominator for $k$ supports and $\ell$ bits is $2^\ell4^k$. Each filtered chart uses scale $2^{\ell_{\rm chart}-s_{\rm chart}}$ after the scores are doubled, where $s_{\rm chart}$ is the chart support count. The raw-sum version in §3 uses the equivalent normalization $2^{\ell_{\rm chart}}$ with undoubled entries. All occupied nontrivial atoms satisfy the conditional disk inequality. The four runs include 21,704 positive-mass disk tests, 810 orientation tests, and 88 Walsh spectra entries. Each run has a nonreal entry distinguishing a transposed reading. Omitting the scale in the multi-bit models changes the positive trace and is rejected.

## CR-X02 · Root order and records

[Program](../checks/pattern.py), [observed output](../results/pattern.txt). Check 44 integer incidence identities through $M=8$ and 100 matrices at $1\le M\le4$, $2\le D\le6$ with grouped labels in a cyclic group of order $D$. For a small initial square also test all pairs of $M$-subsets directly. Read the 1,860 contiguous-window records using independent starts in each residue class. Scanning from the prescribed strips recovers every matrix. For $M>1$ and $r\ge M$, perturbing the corner and continuing the recurrence produces a different array with the same products. A constant eighth root at $M=2$ shows why dividing out one incidence factor fails. The example at CR-P04 supplies the complete law giving this alias.

## CR-X03 · Supplementary detector

[Program](../checks/five.py), [observed output](../results/five.txt). Integer arithmetic in the fourth-degree cyclotomic quotient at fifth roots checks the two eigenratios from [CR-C01](../notes/five.md) on 125 triples each, including 32 with nonzero denominator per case. In particular the other conjugate ratio fails at every one of those 32 triples. The 64 binary-label triples vanish. The 289 possible integer pairs of sums in the detector satisfy the checked $\mathbb Q(\sqrt5)$ inequality by a signed square comparison. Its only nonzero equality pairs are $(5,8),(-5,-8)$. The manuscript uses the separate two-site argument of §17.
