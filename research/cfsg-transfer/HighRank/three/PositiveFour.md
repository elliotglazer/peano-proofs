# The centralizing order-four action on an extraspecial quotient

We extend [HundredEight](HundredEight.md) to the other possible positive sign for a nondegenerate commutator pairing in dimension four. We first strengthen the degree bound so that a projection of the original Frattini space can be used.

**Theorem.** Suppose $G$ is finite nonabelian simple, $H$ strongly 3-embedded, $P\in\operatorname{Syl}_3(H)$ with $r_3(P)=3$. Assume a 2-element $t_0$ normalizing $P$ acts with square $-1$ on $P/\Phi(P)$. There is no quotient of $H$ of the form
$$
              D=E\rtimes B,\quad B=\langle t\rangle,\quad |t|=4,
               \qquad |E|=3^{1+2r},\qquad r=1\text{ or }2,           \tag{1}
$$
where $E$ is extraspecial of exponent three and $t$ centralizes $Z(E)$ and acts with square $-1$ on $E/Z(E)$. It is not necessary to identify the image of $t_0$ with $t$.

## 1. The restriction bound on the larger Frattini space

The lower bounds twelve and sixteen of [HundredEight, §4](HundredEight.md) still hold here for a faithful restriction rational on $P$, with four order-three linear constituents for the second bound. We check the change of hypotheses. The group $P$ is nonabelian since it projects onto $E$. If a bound fails, the same dimension count gives a single dual pair of three-dimensional irreducibles of $P$, with all remaining constituents linear of order dividing three. The image $J$ on one member of the pair is $t_0$-invariant in the sense that its kernel is invariant. Thus $t_0^2$ inverts $J/\Phi(J)$.

The monomial argument there gives an abelian maximal subgroup in $J$. Its $t_0$-conjugate is distinct since a fixed hyperplane would give a one-dimensional action with square $-1$ over $\mathbf F_3$. Thus $Z(J)$ has index nine as before. We have $\Phi(J)\le Z(J)$ since the intersection of those two maximal subgroups is central of index nine. Also $Z(J)\le\Phi(J)$ because $t_0^2$ centralizes the cyclic centre. Hence the proof of the cube assertion there gives $|J|=27$ and exponent three.

By faithfulness $P$ embeds in the direct product of $J$ and an elementary abelian 3-group, with surjective projection to $J$. If $K$ is the kernel of that projection, then $K$ is central elementary abelian. Also $P'$ has order three and projects isomorphically onto $J'$, since all the other coordinates are linear. The group has exponent three. Thus
$$
                    |P:\Phi(P)|=9|K|.
$$
The dimension of $P/\Phi(P)$ is even, since $t_0$ makes it a space over $\mathbf F_3[X]/(X^2+1)$. If $K=1$ then $P=J$ has rank two. Otherwise $|K|\ge9$, and the preimage of an abelian subgroup of $J$ of order nine is elementary abelian of order at least $81$ by the direct product embedding. Both cases contradict rank three. Thus both bounds hold.

This proves the theorem when $r=1$ by [HundredEight, §§1–3,5](HundredEight.md). The two-generator hypothesis in that argument was used for the lower bound, replaced above. In particular the two characters of degree four on the small quotient still restrict with disjoint orbits of four nonprincipal linear characters on $P$ by surjectivity.

## 2. Twenty free orbits and the eight extensions

Take now $r=2$. Write $Z=Z(E)$. The eighty nonprincipal linear characters of $E$ form twenty orbits of length four under $B$. Each is closed under inversion by $t^2$. With the notation of HundredEight the twenty induced characters $\lambda_i$ thus give rational rows, each restricting to the regular character on $B$. Each nonprincipal $h$ of $Z$ gives a single irreducible character of $E$ of degree nine, vanishing off $Z$ and equal there to $9h$. Indeed induce from the preimage of a maximal isotropic plane in $E/Z$, an abelian normal subgroup of order $27$. The commutator pairing gives nine conjugate extensions of $h$, exhausting the choices, so restriction gives the stated values and norm one. The sum of the squared degrees is $81+2\cdot81=243$.

These nonlinear rows are $t$-invariant. They extend to $D$ and the endomorphism-module argument of HundredEight, §1 gives the squared norm of the restriction to $B$ as $(81+3)/4=21$. Thus the four multiplicities sum to nine with squared sum 21. They are $3,2,2,2$ in some order, since this is the minimum squared sum and two entries differing by at least two would admit a strict decrease by balancing. Denote the extension with extra copy of $\beta_j$ by $\theta_{h,j}$.

Inflate to $H$ and induce to $G$ the virtual characters
$$
          f_i=\lambda_i-\sum_k\beta_k,\qquad
          g_{h,j}=\theta_{h,j}-2\sum_k\beta_k-\beta_j .
$$
Once again they vanish on all $3'$-elements and have trivial-intersection support. We use capital letters for their inductions. As in HundredEight the integral Gram calculation gives distinct signed rows
$$
       F_i=D_i-\sum_k A_k,\qquad
       G_{h,j}=T_{h,j}-2\sum_k A_k-A_j,\qquad A_0=1.                 \tag{2}
$$

Here are details for the new sizes. For each pair of $F_i$ the norm-five and degree-zero difference calculation in HundredEight gives identical signed coordinates on four rows and one private signed coordinate apiece. To see the common set does not vary, every two differences from a fixed base row are differences of two positive basis vectors, up to sign, and have inner product one. They must all share a coordinate with the same sign. In fact for two differences sharing their positive coordinate, any third difference pairing to one with both must have this positive coordinate since it cannot have two distinct negative coordinates. The case of a shared negative coordinate is the same. In the pairwise calculation there are no opposite signs on common coordinates, so the common coordinate of the differences is exactly the private coordinate of the base row. This proves the first assertion of (2) with the four common labels initially unordered apart from the principal one.

A row $G_{h,j}$ has norm squared 22 and inner product nine with each $F_i$. Thus it has a common coefficient $c$ on all twenty signed $D_i$ and the sum of its coefficients on the $-A_k$ is $9-c$. A nonzero $c$ is impossible by the squared cost $20c^2+(9-c)^2/4>22$. The common coordinates therefore have sum nine and squared sum at most 22, hence exactly 21 by parity and the minimum. This gives an extra unit on one of the four common coordinates, and a single signed unit outside. The extra coordinate is the principal one precisely for $j=0$ by adjunction.

Two distinct $G$ rows have inner product 21 at equal $j$ and 20 otherwise. Their common parts have inner product 21 at equal extra coordinate and 20 otherwise. If two rows at one $j$ had different extra coordinates, they would have to share an outside signed unit. No row at another index could use either extra coordinate, since its two required inner products would then be inconsistent. For a nonzero $j$ this leaves only one common nonprincipal coordinate for both other nonzero indices, impossible since a pair at one such index has orthogonal outside units while a row at the other would have to be opposite to both. Thus each index has a unique extra coordinate, different indices have different ones by the same orthogonality argument, and the outside units are all on distinct coordinates. This completes (2). The construction is unique in the given labels, so the same cyclotomic argument as before gives $A_1,A_3$ complex conjugate, all $A_j$ rational on $P$ and all $D_i$ rational.

## 3. The new signed equation

Write $a_j=A_j(1)$, $a_0=1$, $a_1=a_3=a$, $a_2=b$, $d=\sum a_j=D_i(1)$. Thus $b=d-1-2a$. The degree of $T_{h,j}$ is $2d+a_j$. For an involution $y$ write $v_j=A_j(y)$ and $u=\sum v_j=D_i(y)$. Thus $T_{h,j}(y)=2u+v_j$. By §1,
$$
                            |d|\ge16,\qquad |a|\ge12.               \tag{3}
$$
For the larger bound use $D_i-D_\ell$ on $P$ as in HundredEight, §5.

On products of two involutions the same strong-embedding argument gives
$$
                             9G_{h,j}=\sum_{i=1}^{20} F_i .
$$
Indeed any nonzero contribution comes from an image in $E\setminus Z$, and there $g_{h,j}=-9$, $\sum f_i=-81$. Let
$$
           R=\sum_k v_k^2/a_k,\quad L=R-u^2/d,\quad e_j=v_j-a_j u/d .
$$
Averaging products of two class members of $y$ gives
$$
             9\left(\frac{(2u+v_j)^2}{2d+a_j}-2R-\frac{v_j^2}{a_j}\right)
                         =-20L,
               \qquad \frac{9d e_j^2}{a_j(2d+a_j)}=L .              \tag{4}
$$
For the second equality subtract the common term $-18L$ on expanding the first. As $e_0\ne0$ by faithfulness, put $x=e_1/e_0=e_3/e_0$, so $e_2/e_0=-1-2x$. Then
$$
   x^2=\frac{a(2d+a)}{2d+1},\qquad
   (1+2x)^2=\frac{b(2d+b)}{2d+1}.
$$
Subtracting four times the first equation yields
$$
              4(2d+1)x=3d(d-2)-4a(4d-1).
$$
Squaring, substituting $x^2$ and dividing by $d\ne0$ gives
$$
          32(8d-5)a^2-8(12d^2-19d+10)a+9d(d-2)^2=0.                \tag{5}
$$

## 4. A short integer check

The discriminant of (5) as a quadratic in $a$ is $64\cdot5(2d+1)(3d-2)(7d-10)$ by multiplication. Thus $d\ge16$ by (3), since $d<0$ would give a negative discriminant. Put $k=16a-3d$. Substituting into (5) gives
$$
                105d^2-(8k^2+46k+168)d+5k(k+8)=0.
$$
In particular
$$
       c=\frac{5k(k+8)}d=8k^2+46k+168-105d\in\mathbf Z,
       \qquad c=\frac{525d+90k-840}{8d-5}.                         \tag{6}
$$

We detail a bound for $c$. Put $s=|k|/\sqrt d$. Dividing the quadratic relation by $d^2$ gives
$$
          105=(8-5/d)s^2+(46-40/d)k/d+168/d.
$$
For $d\ge16$ this implies $s<5$, since at five the lower bound $(8-5/16)s^2-(46/4)s$ is greater than 105 and is increasing thereafter. Thus $192\le 16|a|\le3d+5\sqrt d$ by (3), forcing $d\ge50$. With this bound $s<41/10$ by the same test using $(8-5/50)s^2-(46/7)s$ at $41/10$. Formula (6) gives
$$
           \left|c-\frac{525}{8}\right|
                    \le\frac{369\sqrt d+4095/8}{8d-5}<8 .
$$
For the strict inequality divide numerator and denominator by $d$, and use $\sqrt d\ge\sqrt{50}>7$ and $d\ge50$. Hence $58\le c\le73$.

Eliminate $d$ by multiplying the integer expression for $c$ by $c$ and using $cd=5k(k+8)$. The result is
$$
                  (8c-525)k^2+(46c-4200)k+(168-c)c=0.
$$
Its discriminant is $16(70-c)(150-c)(2c+105)$. In particular $c\le70$, and for $j=70-c$,
$$
                   0\le j\le12,\qquad j(80+j)(245-2j)
                                    \text{ is a square}.           \tag{7}
$$
The following primes have odd valuation for the indicated values, by multiplication of the three factors.

| $j$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prime | 3 | 41 | 3 | 7 | 5 | 3 | 11 | 11 | 89 | 11 | 3 |

For $j=0$, $c=70$ gives the double root $k=14$ and $d=22$, contrary to $d\ge50$. For $j=10$, $c=60$ gives $k=4,-36$, so $d=4,84$ respectively. In the latter case $k+3d=216$ is not divisible by sixteen. This exhausts (7) and proves the theorem.

## 5. Scope and checks

The condition $t_0^2=-1$ on the original Frattini space is used for the degree bound. The square-discriminant check itself uses only (3) and (5). All comparisons with square roots above can be cleared and squared with positive sides. The bounds 105 and 525 arise after substituting a variable for the repeated leading slope of the quadratic, which converts the last check into the thirteen integers of (7).

This leaves open the order-four action that **inverts** the centre of the extraspecial group. In that case the two nonlinear characters are interchanged and their individual extensions to the full quotient do not exist. The calculation of eight extensions above must not be used in that case.
