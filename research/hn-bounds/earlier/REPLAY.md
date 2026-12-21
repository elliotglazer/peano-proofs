# Replaying the lower-bound calculations

Python 3.11 or later suffices for the exact checks. Begin in this archive. The following two commands require only the standard library.

```sh
python3 -B H83/bessel83.py
python3 -B replay83.py
```

The [historical checker](H83/bessel83.py) returns terminal counts $2,3,1,4$ and maximum depths $1,2,0,3$ for the three near cases and the far case. Its negative control has positive endpoint values and a negative interior value.

The [second implementation](replay83.py) was written for this archive. It imports no historical checker. It generates the Chebyshev terms by recurrence, takes the Bessel coefficients directly from the factorial formula, and uses eight equal closed intervals in each case. For a lower polynomial $p$ of degree at most $N$ and an interval $[u,v]$ it forms

$$
(1+x)^N p\!\left(\frac{u+vx}{1+x}\right).
$$

The program clears denominators by a positive common multiplier. Strict positivity of every coefficient proves positivity on the whole interval, including the two endpoints by the constant and leading coefficients. For two common neighbours the polynomial at $4-z$ uses the reversed interval $[4-u,4-v]$ with the same scale. The check gives 1,024 positive coefficients on 32 intervals. It also checks the denominator brackets, tail constants and crossing margins. The analytic energy identity for the infinite tail is proved in H83, Lemma 8.

| Tested order | Lower estimate or threshold | Journal cap | Conference cap |
| ---: | ---: | ---: | ---: |
| 78 | 4250 | $37978/9$ | $38072/9$ |
| 81 | 4576 | $40552/9$ | $40664/9$ |
| 82 | $292699/60$ | $14210/3$ | 4748 |
| 83 | 5000 | $44726/9$ | $44818/9$ |

These caps apply to the sum of the degree binomial coefficients, with twice the number of pairs farther than two added in the refined argument. At order 83 the new script checks only the comparison with 5000. Deriving the lower estimate at that order requires H84.

## Shared enumeration

Run the following commands in the H84 directory containing the [pinned files](PINS.md). The original `output.txt` referenced by both earlier checks ledgers is the table in that directory, with digest `4d8a3f2cf09f5551a4c269e3f32cc5294a8b3193ba625cf6a8444efb707a3a82`. The inputs to the enumeration are constructed internally. The table records expected results.

```sh
python3 -B verify.py
python3 -B check_controls.py
python3 -B mixed.py
python3 -B mixed_controls.py
```

H79 gives four graphs and 2,098 boxes. H82 gives 50 cases, 3,044 positions and 168,998 boxes, with maximum depth 39. The mixed controls exercise 90 circle configurations. Check that a search reaching its depth limit without an exclusion raises an error. The H82 interval proof uses closed children and discards a box only on a proved contradiction. In particular the change of width must occur before the geometric tests.

## H84 comparison

The separate H84 release contains the following checks. Run them beside its matching TeX source. The historical two-frequency calculation is unnecessary for them.

```sh
python3 -B triples84.py
python3 -B table_controls.py
```

The expected triple count is 29,225 boxes. The four pair counts are 443, 8,027, 14,583 and 1,313. The controls compare all 35 rows and 210 coefficients with the paper, count multiplicities on all 1,024 labelled graphs on five vertices and compare rational evaluations at 193 distances. The lower estimate at 83 vertices is $20754360299/4150000>5000$.

The archive check used Python 3.12.16. It reran the H79 enumeration, the structural and mixed controls, the H83 checker, the second implementation and the H84 table controls. The larger enumeration and H84 interval totals above come from the earlier replays recorded for those versions. This is a computational cross-check of the printed arguments.
