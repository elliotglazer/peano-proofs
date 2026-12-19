# Replay of the small T06 checks

Run from the directory containing this file with stock Python 3.11
or later. The interpreter version line can change. There are no
third-party packages, network calls, random state or output files.

~~~text
python -B -X utf8 check.py
~~~

Observed on 2026-12-19, using [check.py](check.py) on
[45-orders §2](../../HighRank/projective/45-orders.md). Hashes use
the file bytes with CRLF converted to LF. Mathematical inputs from
the table are **proposed order multiples**, with the enlargement at
index 14 justified by [47-lines §1](../../HighRank/projective/47-lines.md).
See the [ledger](README.md) for the status on actual simple tables.

~~~text
Python 3.12.16
45-orders.md SHA256 (LF) e552c4814ce0e3f64dbf12189e941090dc69731fac78d9cb5f5bc6315070a3e4
check.py SHA256 (LF) 676c79b12ae2bfb5e7804404bf7c26085e940a42ed764acedb7253d36e954a01
26 arithmetic rows, row 14 relaxed by factor 6, maxima 3,5,>=7 [20, 9, 6]
valuation 3 >=16 [20, 25] valuation 5 >=8 [25]
valuation 3 >=13 [19, 20, 24, 25] valuation 3 >=10 with 121 [25]
12 altered arithmetic rows rejected
F6 hyperplanes [15, 31, 63] D3 even hyperplanes 15 2 bad spaces rejected
projected rows F3/F4/D2/D4 [30, 62, 126, 30, 31]
P2 row counts 31, P5 kernel incidences 775
Q5 hyperplanes 63 Q3/Q6 middle rows [35, 70] 2 bad spaces rejected
I4 hyperplanes 127 I2/I3 nonzero rows 127
V3 hyperplanes 31
X3 three-spaces [155, 1395] X5 hyperplanes 60 X6 minima 70
6 quaternion examples including 3, 1 bad determinant rejected
PASS
~~~

## Extended replay for O, H and W

The preceding block records the first script revision. After
adding the O3 arithmetic test, O5 and H4, a replay passed at LF
SHA256 `897562c08f0369fb90e3db3dc0d86b416bb56110f1508536f1be09a284b3d239`.
That intermediate output was the following block without the
W4/W5 line and with the indicated intermediate script hash.
The complete current revision also includes W4/W5. It was
replayed with the same command and table on 2026-12-19.

~~~text
Python 3.12.16
45-orders.md SHA256 (LF) e552c4814ce0e3f64dbf12189e941090dc69731fac78d9cb5f5bc6315070a3e4
check.py SHA256 (LF) 7faafa7dbba1876666390d3869c641e91d83b8c64e6c3f6813b1d9df3999bfa6
26 arithmetic rows, row 14 relaxed by factor 6, maxima 3,5,>=7 [20, 9, 6]
valuation 3 >=16 [20, 25] valuation 5 >=8 [25]
valuation 3 >=13 [19, 20, 24, 25] valuation 3 >=10 with 121 [25]
13 altered arithmetic rows rejected
F6 hyperplanes [15, 31, 63] D3 even hyperplanes 15 2 bad spaces rejected
projected rows F3/F4/D2/D4 [30, 62, 126, 30, 31]
P2 row counts 31, P5 kernel incidences 775
Q5 hyperplanes 63 Q3/Q6 middle rows [35, 70] 2 bad spaces rejected
O5 hyperplanes 31 2 bad spaces rejected H4 pointed incidences 76880
I4 hyperplanes 127 I2/I3 nonzero rows 127
V3 hyperplanes 31
X3 three-spaces [155, 1395] X5 hyperplanes 60 X6 minima 70
W4/W5 unitriangular centralizers [243, 243] 80 mixed seeds, 1 bad action rejected
6 quaternion examples including 3, 1 bad determinant rejected
PASS
~~~

## Meaning of the calculations

1. Read all 26 indexed products, check their prime factors by trial
   division and compare eleven decimal orders. At index fourteen
   multiply the proposed number by six. Divide each result by all
   primes through 1199, require residual one, and check the maxima
   in N1.1–2 and the extra factors at parameter nine. The only
   possible exception to the small 5-bound in N1.3 is 25. Its **exact**
   order, when used, exceeds the separately computed order of
   $\operatorname{PSp}_{10}(5)$. Verify also the two divisibility
   tests in P1, the divisibility tests involving $11^2$, 41 and 61
   and the upper bounds $2\cdot3^{99}$, $3^{105}$ and $3^{55}$ on
   the indicated small source orders in B2 and X1. At least 13 at
   three occurs only on rows 19,20,24,25. These are checks of the
   arithmetic implication.
   A lower bound or a known divisor at an index cannot be used in
   place of an upper multiple.
2. For each nonzero binary functional in F6, form the proposed
   subspace, compare its size with $2^{l-2}$ and test every nonzero
   row for membership in the hyperplane and for a position usable
   for displacement. Enumerate the fifteen representatives in D3
   and test the indicated two-position signs. For each row of the
   systems in F3, F4 and D2–D4, project the entire binary space
   onto the named positions with the point when present, identifying
   the two vectors differing by the projected central row. Taking
   the smaller integer encodes that coset. Check the bounds on image
   sizes. The reverse inclusion using only pure positions receives
   no extra point and imposes no projected row relation. For P2
   check both sizes exactly, and for P5 enumerate the hyperplanes
   in which a kernel vector has to be chosen.
3. For Q5 use representatives of weights one to three on seven
   pairs. Each nonzero row of the proposed four-space must miss a
   pair crossing the support. For Q3 and Q6 check the dimensions
   of both potential kernels at every middle word, including the
   relation with the central row when applicable. For I4 take
   representatives on eight lines with last bit zero and check
   each three-space avoiding its excluded six-position word.
   The auxiliary two-position words in I4 and the three-space
   choices at V3 are checked for the stated weights.
4. In X3 enumerate every distinct three-space in the two possible
   ranks by spanning independent triples of masks. For each test
   the pure intersection and the complementary test at a single
   sign. In X5 use the four ordinary signs and their product as
   the fifth. At every hyperplane nontrivial on the pure group,
   verify that the constructed three-space has exactly the one
   prescribed pure direction. In X6 try every pair of positions
   in a support of size at least three and check the three smaller
   positive extensions.
5. For six small primes including three, solve $b^2+c^2=-1$ by
   listing entries, multiply the displayed two-by-two matrices, and
   check determinant, squares and anticommutation. The proof in F2
   by square-set intersection supplies the result for all parameters.

6. In O3 test that simultaneous 3-valuation at least sixteen
   and 5-valuation at least three force index 25. In O5 enumerate
   all functional classes modulo the constant word. Check for
   a crossing pair on the required side and a previously tested
   opposite pair for every weight-four word. In H4 test all
   three-spaces in the pointed even six-position group against
   all noncentral rows outside the three-space. The row gives
   a possible central correction at weight two.
7. In W4 and W5 act by the 729 unit upper triangular matrices of
   size four over the ternary field on the designated exterior
   or symmetric squares. Compare the exact stabilizer conditions
   and orders. For every nonzero mixed block check the linear
   span under the row sign change, row interchange and elementary
   column additions in W5. In this test the right determinant
   correction has already been removed by the matrix algebra
   argument there.

Negative controls alter one order at a time, exceeding the three
valuation bounds, adding each forbidden prime for nine, violating
the maximum comparison, violating one of the pure-five conditions
or adding $3^{10}\cdot121$, $3^{10}\cdot61$ or $3^{13}$ at 23.
The two bad spaces in F6 respectively have a word with no usable
position or a word outside the required hyperplane. In Q5 the
even words on the first five pairs fail at a singleton in those
five. The product of the even spaces on the first two and next
four pairs contains the first two as a whole, so at support
equal to the first two it fails the missed-pair test. At three
$(b,c)=(1,0)$ fails the determinant test. The script stops on any
unexpected acceptance or rejection. The extended checks also
alter the order at 20 to $3^{16}5^3$, include the support word
and then its complement in the O5 three-spaces, and omit row
interchange at the top-left matrix unit for W5. Each alteration
must fail. In the last case the lower row would remain zero.

One attempted negative control during development used the even
subspace on the three supported positions of a weight-three
functional at $l=4$. It passed for a mathematical reason. Each
of its nonzero words misses one supported position, and F6 allows
that position to vary. The check now includes this as a valid
alternative. The genuine failing example is support $\{1,2\}$
and the span of $\{1,2\}$ and $\{3\}$, where the first word covers
both supported positions in a negative block that may be too small.

All calculations here use integer arithmetic. The finite binary and
matrix tests are supplementary to the proofs. No assertion about
the presentation orders, arbitrary fields or completeness of an
ambient classification is obtained by this program.

## Independent repeat of the E4 supporting calculation

For [Y2](Thirteen.md) I reviewed the code and ran

~~~text
node Work/T10/even.mjs
~~~

from the transfer directory on Node v24.24.0. It exited with
status zero. The hash and six negative controls are given in
[T10 Checks](../T10/Checks.md), under the entry for
[even.mjs](../T10/even.mjs), LF SHA256
`7a024558646feac46fc8a6a7a65b4a93228af0996dc63a0180a7365186ab234c`.
The output agreed with that record.

~~~text
a 2 0 2
ab 3 0 3
abc 4 0 4
abcd 5 0 5
abcde 6 0 6
abcdef 7 0 7
abcdefh 288 0 288
abcdefhi 26610 17133 9477
abcdefghi 691520 663360 28160
upper bound on nine letters 387370509926400
ten labels 11589,8006,8005,8003,8002,8001,8000,8004,8007,7999
norm lines, perpendicular, projected 1080 351 117
seed closure and distinct pairing tuples 117 729
signed comparison, highest root, negative controls passed 6
~~~
