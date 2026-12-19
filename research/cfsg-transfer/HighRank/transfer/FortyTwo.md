# The order and ordinary characters at the eleven-letter centralizer

**Theorem C11.** Let $G$ be finite nonabelian simple with $H=C_G(t)$ the perfect double cover of $A_{11}$ for an involution $t$. Then
$$
           |G|=51765179004000000=2^8 3^7 5^6\cdot7\cdot11
                                         \cdot31\cdot37\cdot67 .
$$
There are exactly 53 ordinary irreducible characters. The [computed rows](ly.txt) and §5 give the complete character table up to the stated choices of labels. In particular there are two characters of degree 2480, interchanged at eleven. This result does not by itself identify the group with a presented group.

## 1. Local inputs

Use [D11](../standard/DoubleEleven.md), [L5](../standard/LyFive.md), [the class and powering calculations](../standard/LyClasses.md), [the product counts](../standard/LyProducts.md) and [LP](../standard/LyPowers.md). In those notes the smaller group $M=C_G(s)/\langle s\rangle$ at a single triple $s$ is simple with involution centralizer the perfect double cover of $A_8$. The additional order hypothesis (A) follows from [C8](Seventeen.md). We also use C8 for the local character calculation at $s$.

Concretely we know all classes of nonidentity elements whose order has a factor in $\{2,3,5,7,11\}$. Their number is 42. The centralizer orders and the counts of ordered involution products are those of [LyClasses §§4–5](../standard/LyClasses.md). In the order of those tables merged by increasing element order the calculation [ly.py](ly.py) lists them in `LOCAL`. The primary projection conventions are those of LyClasses §6. A prime after a label in the program indicates the second **integer coordinate** on a quadratic pair, so its count is zero when the product counts at both members agree.

| Classes | Basis element $\eta$ after 1 | Discriminant |
| --- | --- | ---: |
| 11, 22, 33 | $(-1+\sqrt{-11})/2$ | $-11$ |
| 21, 42 | $(1+\sqrt{21})/2$ | $21$ |
| 24B,C | $\sqrt6$ | $24$ |
| 40 | $\sqrt{10}$ | $40$ |

Coordinates are integral by the trace and norm calculation of C8 §1. For $m=6,10$ in $(a+b\sqrt m)/2$, integrality of $a,b$ follows as there by squarefreeness. The norm congruence forces $b$ even and then $a$ even. Choose the labels of 22, 33 by the eleven-projection and 42 by the twenty-one-projection. Signs in each of the other unlinked pairs are immaterial. We use the [placement theorem](Placements.md) with these coordinates.

## 2. The section of a single triple

First take the powers of two in $M$. If $x$ has order $1,2,4,8$, its unique lift of that order, multiplied by $s$, has type $3A,6A,12A,24A$ respectively. This follows by aligning the involution in the even cases. The projection in the eight spare letters is given by the roots above the central involution in the double cover, with the three-cycle outside these letters. Equivalently the other classes at 6, 12 or 24 have their three-parts of type B. Write $a,b,c,d$ for these four values of an irreducible of $G$.

Apply [P1](Placements.md) at $p=2$ with central kernel $\langle s\rangle$ and use the first, second, third and fifth characters of C8 in the role of $\theta$. Their degrees are $1,22,231,770$. C8 gives a single class at each of $2,4,8$ in $M$ with respective centralizers $40320,96,8$. Thus in (1) of P1 the numerator on $(a,b,c,d)$ has coefficients
$$
       (\theta(1),22275\theta(2),9355500\theta(4),112266000\theta(8)).
$$
The four rows modulo $128=|M|_2$ are
$$
 \begin{pmatrix}
 1&3&108&16\\
 22&18&88&0\\
 103&21&20&112\\
 2&86&40&0
 \end{pmatrix}.
$$
All give zero modulo $128$. Combining the first and third with coefficients $3,67$, taking three times the last, and combining the first and second with coefficients $7,6$ gives
$$
        b-a\equiv0\pmod{16},\quad
        3a+b-4c\equiv0\pmod{64},\quad
        11a+b+4c-16d\equiv0\pmod{128}.                         \tag{1}
$$

For the section at five write $a,b,c$ for values at $3A,15A,15C$. Lift a Sylow five of $M$ into $C_G(s)$. It is extraspecial of order 125 and exponent five. Its four nonidentity central elements and 120 remaining elements give the two indicated mixed types respectively by L5 §9 and LyClasses §4. On a nontrivial weight of the center the trace of $s$ is $(a-b)/5$. Two elements with central commutator generating the center act on that space. The eigenvalues of the first are permuted cyclically through the five roots by the second, since the central commutator acts by a primitive fifth root. The five traces of $s$ are equal, including when the whole space is zero. Hence $(a-b)/25$ is an algebraic integer and rational. Averaging over the entire Sylow group gives the other relation
$$
 b-a\equiv0\pmod{25},\qquad -31a+b+30c\equiv0\pmod{125},         \tag{2}
$$
since $a+4b+120c$ is divisible by 125.

## 3. Remaining congruences

The pure prime-power systems and the other mixed systems with noncyclic Sylow groups used in the computation are those of LP (1), (4)–(8). We list all the shorter tests explicitly. Denote the value at the first class by $a$ and that at the second class by $b$, or $b+b'\eta$ on a quadratic pair. On two quadratic pairs write $a+a'\eta$ on the first.

| Prime | Linked values | Required residue |
| --- | --- | --- |
| 2 | $(5B,10B),(9,18),(15A,30A),(15B,30B)$ | $a-b$ |
| 2 | $(11,22),(21,42)$ | $a-b,\ a'-b'$ |
| 3 | $(5B,15C),(8A,24A),(8B,24B)$ | $a-b$ |
| 3 | $(11,33)$ | $a-b,\ a'-b'$ |
| 3 | $(7,21),(14,42)$ | $2a-2b-b'$ |
| 5 | $(3B,15B),(4,20),(6A,30A),(6B,30B),(8A,40)$ | $a-b$ |
| 7 | $(2,14),(4,28)$ | $a-b$ |
| 7 | $(3A,21),(6A,42)$ | $2a-2b-b'$ |
| 11 | $(2,22),(3A,33)$ | $2a-2b+b'$ |

Each residue vanishes modulo the prime of its row. The second element is the first times a commuting element of that prime order, after conjugating representatives. For the rational entries use $\chi(g)^p\equiv\chi(g^p)\bmod p$ and rationality, since $g^p$ is a unit power of the first element. On a pair over a rational value add the two conjugate traces first. This proves the indicated trace congruences. For $\sqrt6$ at three and $\sqrt{10}$ at five it gives $2a-2b$ with the factor two invertible. When both elements give quadratic values the fields and the labels agree under projection. At two, decompose by the commuting involution as in C8 §2. At three on the eleven pair, the cube belongs to the indexed class since three is a square modulo eleven. Frobenius modulo three acts identically on $(-1+\sqrt{-11})/2$ by its equation $X^2+X+3=0$. Thus the difference is divisible by three in both integral coordinates.

There are 61 congruences. For an exact check of their locations use `congruences` in [ly.py](ly.py). The first three come from LP (1) at two, the next three from (1) here, the next eleven from LP (6)–(8), then eight of the short tests. The three-part uses the two of LP (1), the ten of LP (4)–(5) and seven short tests. The five-part uses two of LP (1), two of LP (4), the two of (2) here and five short tests. Four further conditions are at seven and two at eleven. The prime-power factors of the resulting lattice index are
$$
                      2^{46}\ 3^{29}\ 5^{15}\ 7^4\ 11^2.
$$

## 4. Placement and the order

The [change of basis](ly-basis.json) is specified as one denominator followed by 42 numerators per row. As in C8 the discovery used the projected rows of CTblLib 1.3.11 and lattice reduction. The proof reads only the proposed rational matrix and the local tests just proved. It verifies the entire index, inverse and inclusion as in P2. In particular the choice of short rows introduces no equality assumption between a candidate character table and the unknown one.

Apply P3 starting from the principal row alone. Every vector has squared length at most 25 and the sum of lengths squared bounds the number of fresh indices. The search reaches at most 60 distinct partial placements at any depth, with precisely twelve final patterns. All have 43 used indices on which $t$ is nonzero. The class product system of P4 in those 43 variables and $L=|H|^2/|G|$ has solution space of dimension three in every case. There are fifteen three-term equations (3) of P4 from the short columns with all three entries active. The linear computation on their six monomials has the following outcomes. Pattern numbers are in the lexicographic order of the canonical matrices in the program.

| Patterns | Dimension on monomials | Ratios forced | Decision |
| --- | ---: | ---: | --- |
| 1 | 4 | 41 | Consistent, minimum norm equals the order |
| 2–3 | 4 | 41 | Minimum norm equals the order but gives a degree not dividing it |
| 4–5 | 1 | 43 | Minimum squared length exceeds the order by $6194948385669120$ |
| 6–7 | 1 | 43 | Minimum squared length exceeds the order by $3067181437157376$ |
| 8–9 | 1 | 43 | A forced signed degree is $-52833687500/37841$ |
| 10–12 | 0 | — | Would force $L^2=0$ |

For patterns 1–9 the computed value of $|H|^2 c_1/L$ is always $51765179004000000$. The minimum-norm test P5 leaves pattern 1. In patterns 2 and 3 the impossible absolute degrees are $86220288$ and $65719808$ respectively. Pattern 1 has 53 rows and exhausts the degree sum. Adjust each row by the sign of its signed degree. The last 53 lines of [the output](ly.txt) give the resulting positive degree and its 42 integral coordinates, in the order stated on the preceding line. In particular both characters of degree $2480$ have involution trace $-16$. The last step of P5 implies that no additional rows are invisible on the chosen classes.

## 5. The remaining three primes

It remains to specify the columns not selected initially. Outside the 42 nonidentity classes all nonidentity orders use only the primes $31,37,67$. Fix one of them $r$ and a Sylow group $R$ of order $r$. No prime in the earlier list divides $|C_G(R)|$, since that would put a commuting element of prime order in one of the classes whose centralizers are already known to avoid $r$. Write $|C_G(R)|=rm$, $|N_G(R):C_G(R)|=d$. Then $m$ divides the product of the other two new primes, $d\mid r-1$ and
$$
                             |G|/(rmd)\equiv1\pmod r .
$$
The tests in `residual` give $(m,d)=(1,18)$ at 37 and $(1,22)$ at 67. At 31 the options are $(1,6),(37,1)$, and the latter would contradict self-centralization at 37. Thus the remaining classes are exactly the nonidentity powers of three chosen generators modulo the unique subgroups of the units of orders $d=6,18,22$ respectively. Conjugacy of generators on each line is precisely the action of the line normalizer.

Here is a short way to recover all entries. For a row of degree $n$, write $m_i$ for the multiplicities of $\zeta_r^i$ on a chosen generator $g$. Then
$$
 \sum_{a=1}^{r-1}|\chi(g^a)|^2
     =r\sum_i m_i^2-n^2\ \ge\ b(r-b),
               \qquad b=n\bmod r,\quad 0\le b<r .                 \tag{3}
$$
The identity follows by summing the geometric series and deleting the identity power. The minimum occurs exactly when the multiplicities differ by at most one, since transferring a unit from a larger coordinate to a smaller one decreases the square sum whenever the difference is at least two. There are then $b$ larger entries when $b>0$. Summing the lower bounds over the proved degree list gives respectively $930,1332,4422$. These are exactly $r(r-1)$, the actual totals by column orthogonality. Thus every row attains equality.

The larger entries form a union of normalizer orbits on residues, one orbit being zero alone and all others of length $d$. At residues $b=0,1,r-1$ this gives the values $0,1,-1$ on all nonidentity powers. The only other residues are $r-d$, at the degrees in the following table.

| $r$ | $d$ | Degree | Multiplicity |
| ---: | ---: | ---: | ---: |
| 31 | 6 | 43110144 | 5 |
| 37 | 18 | 21312500 | 2 |
| 67 | 22 | 22609664 | 3 |

For $b=r-d$ the lower entries form a single orbit $D$ on nonzero residues and the value on $g^a$ is $-\sum_{i\in D}\zeta_r^{ai}$. Every such orbit occurs, since applying unit powers to the field of character values permutes irreducibles and sends one orbit to every other. These automorphisms may be chosen independently on the other primes by the Chinese remainder theorem. Distinct orbits give distinct periods, by linear independence of the nontrivial $r$-th roots over the rationals. Here is an elementary check of the latter statement. A rational relation is preserved by each powering, so all its nonconstant Fourier coefficients vanish. Fourier inversion makes its coefficients equal on all residues, including the zero label whose coefficient was zero. The number of rows in each of the three sets is exactly the number of orbits. Their 42 coordinates coincide within each set by the replay. This proves the full table assertion without any further matching ambiguity.

## 6. Verification scope

Use `python -B -X utf8 ly.py` with [placements.py](placements.py) and [ly-basis.json](ly-basis.json) in the same directory. Compare the entire output to [ly.txt](ly.txt). All arithmetic uses integers and rational numbers. `assess` recomputes the original Gram matrix at each solution, drops exactly the zero involution entries for the product equations and uses exact row elimination on (3) of P4. It checks the order and all forced ratios by proportionality on a basis of the monomial solution space. `min_norm` in the same file uses P5 on the full signed degree equations. The four negative controls change a denominator, change the principal entry of one placement, remove a character from the last test and demand an impossible prescribed coordinate. Discovery used a separate program for the placements. No lookup of a named group, its order, its degrees or any of its character values is required by the replay. The specified factorization is tested against the derived degree norm before §5.

All data used are from the given finite group or these fixed computations. For transfer one may apply [F4–F5](Fixed.md) with centralizer order $11!$ once, or use the finite lists of Part I for the local argument and P1–P6 for the calculations. The theorem supplies necessary invariants. An isomorphism with the exact catalogue presentation needs an additional recognition and presentation argument.
