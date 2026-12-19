# Checks and source provenance

## C1. Fixed numerical tests used in the exclusion

The input revision for the existing sources below is
a353e318d13a88a08780c78c7e65853d8389bec6 of the project.
The table specification is [v2, signed data and transition test, lines
460–573](../../../../releases/cfsg-v2.0.0/cfsg.tex), including the order
of multiplication. Use [45 §§2–8](../../HighRank/projective/45-orders.md),
[47 §§1–6](../../HighRank/projective/47-lines.md) and the inputs cited
there. In particular [words.json](../../Shared/catalogue_data/words.json)
determines the relators, independently of any metadata count.

I inspected and ran the two projective replays on 2026-12-19.
With working directory the one containing [PLAN-30](../../PLAN-30.md),
Python 3.12.16, NumPy 2.3.5, the PowerShell commands are

~~~powershell
$env:OPENBLAS_NUM_THREADS = "1"
python -B -X utf8 HighRank/projective/projective_orders.py
python -B -X utf8 HighRank/projective/line_orbits.py
~~~

Here python denotes the installed Python interpreter. Its absolute
installation path is immaterial. SHA-256 on the two executed source
files agrees with 45 §8.

~~~text
78163A5D62DE80076D4FDFEFD45AC17E17656061C57D6F8D774999E4A87946BE  projective_orders.py
17C715E337B534C789FEEB57A9E880765CAFF88BCA03C789B5C3427820262D67  line_orbits.py
~~~

[projective_orders.py](../../HighRank/projective/projective_orders.py)
imports the input functions of
[rotation](../../HighRank/balance/rotation.py),
[small_images](../../HighRank/balance/small_images.py),
[binary_ap](../../HighRank/balance/binary_ap.py) and
[four_conjugates](../../HighRank/balance/four_conjugates.py).
These use the checked B5, B6, B7 and signed catalogue data at that
revision. Additional input is the numerical table in 45 §2. Its
factorizations are checked against decimal integers. The script
exercises the negative controls of §8 including a singular matrix,
false relators and element order, and a truncated orbit.
Observed output, exit zero, with spacing normalized.

~~~text
45.2 {0: [9], 1: [9], 3: [23], 11: [49]}
  pair 495 96 2 third 192 96 32 32 24 16 16 4 4 4 4 4 4 4 Out<= 2
45.3 95040 two classes of 2970
45.4 [1237, 4292, 4857, 4985, 7298]
45.6 15 (191, 7) (95, 18) 31449600000
45.6 16 (994, 1) (41, 20) 14904000000
45.6 17 (517, 2) (7, 13) 12144000000
45.7 16204632837120 two orbits 1024 59049 trials 54
PASS
~~~

[line_orbits.py](../../HighRank/projective/line_orbits.py) uses
the input and signed multiplication functions of rotation. Its
negative controls from 47 §6 include a false generator relator,
a nonpermutation, an inaccessible strip target, a false scalar base
and a zero form. Observed output, exit zero.

~~~text
13 level 0 7 135135 24
13 level 1 7 55296 8
13 level 2 7 60 3
13 all edges checked at 0
13 all edges checked at 1
13 all edges checked at 2
13 448345497600
18 [1, 0, 3, 6, 11] [3510, 2816, 1680, 243, 16] 64561751654400
21 1539000 lines
21 level 0 5 1539000 26
21 level 1 7 354816 9
21 level 2 7 500 5
21 all edges checked at 0
21 all edges checked at 1
21 all edges checked at 2
21 273030912000000
PASS 13 18 21
~~~

These computations check specific subgroup, action and numerical
conditions. They do not independently rerun every prior order proof
in 45 §2 or the separate index-fourteen proof of 47 §1. The logical
use of a successful finite computation is [Fixed §§F1–F2](../../HighRank/transfer/Fixed.md).
For indices $19,20,24,25$ use the separate action and embedding
calculation in [T11 D1–D6](../T11/Diagrams.md), and the independent
tuples in [T10 C2](../T10/Covers.md). Those rows supply their own
replay records. None of the new rank or transfer lemmas depends
on brute-force sampling of possible Sylow groups.

## C2. Proof checks

* The parity argument counts cosets in $C_P(E)/E$ having square-one
  **representatives**, which is more restrictive than square one
  in the quotient. On a fiber the translating group is the kernel
  of its particular commutator map. Translation by the entire
  centralizer in $B$ need not preserve square one.
* In passing from a quotient of $K$ to $K$, an elementary subgroup
  can acquire elements of order four or a nonidentity commutator.
  The quaternion cover of a four witnesses both problems. The
  central lift in T10 addresses both before applying P3. No lift
  invariant under the operator is needed. T10 C4 gives negative
  examples for this stronger demand.
* The signed presentation comparison must go in both directions
  where used. The tag-3 witness supplies transitions for all elements
  and signed letters. Evaluation of a fixed word list alone can give
  an image too small to detect rank. The subdiagram map and the
  separate noncollapse test in T11 are needed before pulling the
  central extension back.
* A count of labels in a Sylow group does not give the full-class
  transfer sum. The coefficient is the parity of the centralizer
  index in D1. The last field case of 44 also needs contributions
  from cycles of length greater than one tested before discarding
  them, including scalar order two.
* At $m=4$ two conjugate reflections by a rotation can commute.
  Thus P2 and its applications in this row require the stated
  $m\ge8$.

## C3. External comparisons

The parity method was prompted by Benjamin Sambale,
[*Exponent and p-rank of finite p-groups and applications*,
author's preprint dated 23 September 2018, proof of Theorem 1.3,
p. 2](https://benjaminsambale.github.io/pdfs/pgroups.pdf#page=2).
The related general problem of bounding elementary rank by normal
elementary rank is discussed by Zoltán Halasi, Károly Podoski,
László Pyber and Endre Szabó,
[*On p-groups with a maximal elementary abelian normal subgroup of rank k*,
arXiv:2305.02037v2, Theorem 1.7](https://arxiv.org/abs/2305.02037v2).
The local setting is related to Justin Lynd,
[*A characterization of the 2-fusion system of L₄(q)*,
arXiv:1303.5998v3, Theorem A and §2](https://arxiv.org/abs/1303.5998v3).
The extra Baumann subgroup condition there has not been inferred.
These are comparisons only. P1 and D1–D3 give the arguments used
here, with no theorem from those sources as a premise.

## C4. Additional checks at inner Sylow order four

The script [four_space.py](four_space.py) is a supplementary
finite check of parts of [J2](TwoGrid.md), [K2–K10](TwoCrossing.md)
and [L1–L4](TwoCentralizer.md). It uses no external data and
only the Python standard library. From the directory containing
[PLAN-30](../../PLAN-30.md) the command is

~~~powershell
python -B -X utf8 Work/T09/four_space.py
~~~

Python 3.12.16 gave exit zero on 2026-12-19 with the following
output.

~~~text
J2 spreads 2, K2 rank-one maps 9, K4 stabilizer 72
K5-K6 singular lines by beta [2, 1, 1, 1]
K8 involutory actions by coset type [144, 48, 48]
Negative controls reject missing corrections and incompatible scalars
K10 involutions 35, L1 extraspecial 32, L2 singular 5, L4 centralizers 8
PASS
~~~

Field elements use two binary coefficients with
$\omega^2=\omega+1$. The first line enumerates the spreads
through two specified planes and checks the invariant planes in
J2. It tests the intersections of the three K2 translates, and
compares the K4 bound with the actual stabilizer in the binary
linear group. For the second line the script enumerates the
maps commuting with $\omega$ and the totally singular lines
for all four possible $\beta$ in K5.

The third line uses the displayed multiplication law of K7.
In order, the three families tested are the determinant action,
a linear interchange and a semilinear interchange. For the first
one the binary maps on $E,T$ have the forms $u e^2,w t^2$.
For the next two use $u t,u^{-1}e$ and $u t^2,u e^2$
respectively. The action on $A$ is determined by the mixed
commutator. For an interchange the central coordinate includes
the additional image of $et$ from reversing the factors.
The script varies the nonzero scalars and all binary linear
corrections from the first two coordinates into the centre,
testing involutory actions. Omitting the correction $et$ breaks
multiplication, and choosing unequal interchange scalars with
squaring can give an automorphism whose square is nonidentity.

The last line uses a semilinear interchange with unit scalar
and zero linear correction. It checks the two involution
counts by location, all roots of the central involution,
the extraspecial group and the five-point action, including
the three centralizer orders in the symmetric group. This
is a single model for this check. None of these tests infers
ambient fusion, the existence of an interchange from local
data, or a positive catalogue witness. The arguments K5–K10
and L1–L4 establish their assertions directly without reliance
on enumeration.

