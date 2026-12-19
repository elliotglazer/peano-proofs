# T03 numerical evidence

## Reproduction

Run in this directory with Python 3.10 or later. The combined check uses NumPy for the original convolution implementation. The observed interpreter was CPython 3.12.16, with NumPy 2.3.5. The checked scripts contain no search through group tables of unknown order.

~~~text
python -B -X utf8 replay.py
~~~

[Replay driver](replay.py) · [deterministic output](replay.txt) · [file digests](SHA256SUMS)

The driver checks three source digests after normalizing line endings to LF, compares the complete ordered lists of candidates, and runs the four programs below in sequence. All four can also be run separately. Assertions must be enabled in the original NumPy program.

~~~text
python -B -X utf8 local_checks.py
python -B -X utf8 small_action.py
python -B -X utf8 ../../HighRank/projective/ree/exponent.py
python -B -X utf8 ../../HighRank/projective/ree/independent.py
~~~

[The original input file](../../HighRank/projective/ree/witnesses.json) and both exponent programs are taken from the baseline `a353e318d13a88a08780c78c7e65853d8389bec6`. The first two commands and the final integer replay have no NumPy dependency. Either exponent program checks both finite tests, using the same supplied specializations and moduli.

## Local identities

[local_checks.py](local_checks.py) uses the relation $X^3=X+1$ over both $\mathbf F_2$ and $\mathbf F_3$. Neither cubic has a prime-field root. The code uses coefficient convolution, substitutes for terms of degrees four and three in that order and checks $v^{q-1}=1$ at every nonzero label. A packed label $i$ represents its three base-$p$ digits as coefficients, constant term first.

* **L1.** The permutations in [the nine-point calculation](01-thompson.tex) are computed by field arithmetic, composing from right to left. The checker compares the two sides of each product and the printed nine digits. It checks the orders, the two Frobenius alternatives and all 27 distinct products $\eta^iY^j$ for $0\le i<9$, $0\le j<3$. Negative controls substitute $t$ for $s$ in the products and try a singular matrix. This fixed calculation is not an assumption that a copy of the nine-point group is present. The construction of the subgroup and of its faithful action is in the proof.
* **L2.** The check of the degree-three case in [the exponent proof](02-exponent.tex) finds $y$ by inspecting all 27 labels for each $z$. The trial $j=1$ violates the identity for 24 inputs including $X$, whereas $j=2$ violates none. For $j=2$ the independent [scalar obstruction](03-conjugacy.tex) at $X$ is label 10, or $X^2+1$. Changing the polynomial to $X^3-X$ fails the unit test.
* **L3.** The additional [small-action check](small_action.py) applies the two recurrences directly by the group law. It uses the 27 possible constants and the two successive 27-label loops described in [the explicit calculation](Explicit.md). Every wrong constant fails the vector test on exactly 18 of the 25 eligible pairs. The remaining trial satisfies the explicit formula on all 27 labels. The uniform proof requires only L2's single nonzero scalar obstruction in this field. L3 checks the signs and the separate explicit proposition.

## Two bounded polynomial calculations

The mathematical specification and proof of the bounds are in [Determining the Ree exponent](02-exponent.tex). Write $D=507$. The first elimination gives a polynomial in eight iterates of degree at most $47D^2+1<3^{15}$. Contraction needs a separate nonzero relation at each of 181 triples. The resulting upper bound on the degree of a field giving a failure is 357. Neither computation assumes that testing through a chosen cutoff settles all larger degrees.

**P1.** [exponent.py](../../HighRank/projective/ree/exponent.py) forms the four rows by recurrence, takes minors, and checks the quadratic resultant and the nine squared factors separately against the specialized binomial. [independent.py](../../HighRank/projective/ree/independent.py) uses the direct powers for the numerators and denominators, computes the determinant of a symmetric two-by-two matrix (the negative of the resultant), multiplies by the nine unsquared factors and takes a single gcd. A polynomial factor and its square have the same irreducible divisors. The second code computes the unit of the binomial from $\prod C_i^{(-2)^{\ell-1-i}}$, valid after the tests $C_i\ne0$. Both check cyclic generation in each auxiliary field and exact coverage. The tested counts by auxiliary degree $3,4,5,6,7$ are $120,45,12,3,1$. In particular a success certifies nonvanishing before specialization even if the degree in $Y$ of the first polynomial drops, because the binomial still has full degree.

**P2.** The original code filters odd prime powers. The independent implementation tests all proper divisors. The driver separately computes the cyclic distance as the absolute value of the centered residue. All three give the same 1,153 ordered pairs on 71 degrees, the largest 337. The digest in the log is of the concatenated ASCII rows `f j` with one separating space and one LF after each, increasing $f$ and then $j$. The driver verifies the maximal block widths 64 and 40. Both exponent programs check $X^{3^f}=X$ in the supplied quotient for every retained degree, then evaluate the identity in that quotient for every pair. Each nonzero remainder certifies a failure at **some** root since the modulus divides a square-free split polynomial over the target field.

### Arithmetic limits

The NumPy operations are integer convolutions on reduced vectors of length at most 357 with entries in $\{0,1,2\}$. A coefficient is at most $4\cdot357=1428$. The high tail is reduced modulo three before substitution of the polynomial $a(X)$ for $X^f$. Each replacement adds at most $5\cdot4$ at a given digit. Its degree drops by at least $\lceil f/2\rceil$, so at most four passes are needed even from degree $3(f-1)$. The final linear combination and all these bounds fit signed 32-bit arithmetic.

The integer replay uses 24 bits per coefficient. Up to a reduction the products and weighted sums have coefficient bound $16\cdot357+2$. Two replacements of $X^f$ suffice from degree $2f-2$ and multiply this bound by at most $(1+5\cdot2)^2$, still below $2^{24}$. Thus the polynomial convolutions cause no carry across digits. Each even split width $k$ permits adding the low $k$ bits of a digit to its remaining bits without changing its value modulo three. Masks keep the splits internal to each digit. For $k=12,6,4,2,2,2,2$, successive upper bounds are $8190,190,26,9,5,4,3$, using a direct check on $0,\ldots,4$ at the last step. Subtracting three at the digits with both low bits set gives canonical digits.

### Controls and limits

The original checks reject an invalid specialization, a zero input label, a missing list and a repeated-factor modulus. They verify zero remainder for the correct indices at degrees $3,5,7,9,11$. The integer replay independently rejects the specialization of the target triple $(2,1,+1)$ at labels $3,4$ in degree three and the modulus $X^3-1$, and checks the same positive indices. Neither program treats interpreter success as a logical premise inside arithmetic. The author evidence assumes the stated implementations performed the reviewed finite operations. The argument in $I\Sigma_1$ uses the fixed integer computations and the uniform polynomial bounds, with no theorem of general program soundness.
