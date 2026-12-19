# Check of the large rank-one case

This is an author check of SR and SP6. Each hypothesis
is used in the stated group. In particular the
independent replay below is a test of the calculations,
not a uniqueness premise.

## Versions

SHA-256 of the checked files follows.

| File | Digest |
|---|---|
| ShortRoots.md | 51BF2FF0AD7C7741EC3BBBA0223DBF88B9F96E4998AE73077E7D014DFF2B37DE |
| SixRoots.md | FE86DE5B37CAACA3B08C9542E7D4829B6700778B415C37179D60E7AAF1E15D84 |
| SixCentral.md | 0EBFFA4122731381DB184D35211377E3DA720A99EDCB0EF29D581A1514115222 |
| SixThree.md | 089396D133CFB5C9D854C8BBD325BC94F14BA425E4FB1606628D074B5A3618B4 |
| SixSpace.md | 400DCD4C33214583200B81E43A8ED4A507F27A4FEB91F764B442A3CDBDF7D426 |
| six_check.py | F23209B9AC3F9B296BB674B7EF2F2524AC11BD80B0BBBF04FD6CA0CC71330895 |
| ../lifting/AbelianGuide.md | 39454E9FEE144A8B4B7223E198CA3C5F1B0F0E24D324A16E499D0F08D01F7393 |

## Scope and failure tests

* The actual odd-center perfect lift in SR gives
  $[L,B_t]=1$ since the displacement homomorphisms
  from $L$ to its center vanish. This is essential at
  seven letters. It gives $B_t=B_d$ and centralization
  of the direct base in SixRoots (7). No assertion that
  an arbitrary perfect lift centralizes an odd core
  is used. All other local steps of SixRoots work in
  the quotient without (7).
* In §2 of SixRoots the outer centralizer of a double
  has order $32$, and the pointwise centralizer of
  the inner dihedral eight is elementary of order four.
  Hence the opposite kernel, once shown to embed,
  cannot centralize that eight. This forces the two
  red elements to belong to the opposite inner groups.
  Distinguish their central involutions when passing
  to the quotient by an odd core.
* In §4 the comparison by $L_t$ acts within one
  coset of $L_t$. The extra change by $t$ is by
  a generator of $Q_t$ on an inverting element,
  as now explicit there. With $\epsilon=0$ the two
  conjugate transposition cosets give counts six
  and two. With $\epsilon=1$ there is one ten-space
  in each row and column. The action on their two
  labels works even when the two outer groups are full.
* In §7 the transfer calculation needs more than
  the absence of red squares in the nonletter
  coset of $P$. A conjugate of $\gamma^2$ outside
  $P$ fixes the unique ten-space containing its red
  mixed square. A negative red involution outside
  $P$ would give the four commuting conjugates in
  the six-space calculation, impossible by (5).
  A red involution in $P-P_0$ has
  $|C_S(u)|\le16$ and $|H_u|_2=128$, so the number
  of possible negative four-cycles of this type
  is even after dividing the fixed-coset count by
  four. These tests cover all divisors of eight.
* In SixCentral §§2–4 the six nonsingular vectors
  of $A$ lift to roots of $z$. Pairing the red lifts
  alone would not yet prove strong closure. The
  independent actions on the two directions of the
  singular array give order $36$ by their full Sylow
  two-part of four. The two unpaired cosets cannot
  fuse on involutions because such a transporter at
  $z$ would interchange the two types of four at $t$.
* The kernel $K$ of the transfer homomorphism has
  **index four** in $X=C_G(z)/\langle z\rangle$,
  so a Sylow group in $K/O(X)$ is still the actual
  elementary $A$ of order sixteen. Its action by
  $C_3^2$ has two irreducible planes. Any minimal
  nonabelian normal subgroup has its Sylow factors
  supported on either these planes or the full space.
  Only in the latter event is the rank-four row of
  [AbelianGuide](../lifting/AbelianGuide.md) needed.
  It would give a single nonidentity fusion class,
  contrary to the three orbits of $C_3^2$. The
  **recognition** of rank-three simple groups in
  the projective series is outside the dependency
  chain. The other simple factors use III.8 only.
* For SixThree one must first know that the two
  mixed classes in $H_z$ remain distinct. At a
  mixed element the nonred involutions are fused
  in its centralizer by the Sylow dihedral eight.
  A mixed transporter can therefore be adjusted
  to fix $z$. This proves the distinction before
  any count of their two orbits in $D$. For a
  single the quaternion Sylow group makes $z$
  isolated inside its centralizer. III.1 applies
  to that arbitrary finite centralizer and does
  not require simplicity. The induced action of
  $N_G(D)$ is derived from the determinant form
  by stabilizer generation, without assuming that
  every similitude has determinant one.
* In SixSpace the $(-1)$ scalar on $D$ supplies the
  eigenspace splitting of $\Omega/\langle x\rangle$.
  In characteristic three one must still exclude
  the nonsplit action of an order-three element on
  the multiplicity factor. The nonzero tensor
  $2N_0\otimes N_1$ would contradict (7), so the
  two natural submodules do lift to the asserted
  elementary groups. For the geometry, line
  stabilizers of length-nine orbits would require
  at least $13\cdot9$ points. The surviving thirteen
  length-three orbits establish both required
  double transitivities before use of the design
  intersection numbers.
* The conclusion $C=C_4$ uses $C\le H_d$ and the
  rotation $q_d t$ in the actual $L$. The mere
  equality $C_C(t)=C_4$ would not suffice.

## Replay

Run **python six_check.py** from this directory
with standard Python 3. The calculation enumerates
block matrices projectively modulo the two scalars.
It uses $t$ squaring to minus the identity and $z$
having two eigenspaces of dimension two. These
labels test the formulas in the eventual model
without being used in the mathematical proof of
its recovery. The results of a clean run were

| Centralizer tested | Order | Red | Other | Pairs |
|---|---:|---:|---:|---:|
| $H_t$ | 2880 | 106 | 105 | 3285 |
| $H_z$ | 1152 | 42 | 97 | 792 |
| $C_{H_t}(y)$ for a mixed $y$ | 72 | 7 | 6 | 36 |
| $C_{H_z}(y)$ for the same $y$ | 36 | 3 | 4 | 9 |

The rejected larger centralizer gives order
$234576000$ with candidate Sylow counts $1,32400$
at $181$. The retained order is $6065280$. The
order and orbit divisibilities in SixThree §4
leave only $(m,j)=(24,2)$. The faithful operation
set on the ternary four-space has size $576$
and the three orbit lengths are $32,24,24$.
The last test finds $40$ projective points,
$27$ affine points and all $39$ affine planes.

All these tests use only bounded permutations or
matrices over the prime field and exact integers.
There is no use of an ordinary character table,
external group catalogue, or permutation-model
isomorphism oracle.
