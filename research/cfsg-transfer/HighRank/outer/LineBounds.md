# A projective line in an involution centralizer, the large orders

## 1. Scope

Let $r\ge5$ be an odd prime power. Let $J$ be a nonabelian simple group with a Lie index in [v2, lines 477–496 and 4103–4154](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4103-L4154). Assume
$$
                 |J|\le |\mathrm{PSL}_2(r^2)|=\tfrac12 r^2(r^4-1)
$$
and let $x\in\operatorname{Aut}(J)$ have order two. Suppose $C_J(x)$ has a section isomorphic to $\mathrm{PSL}_2(r)$. Then **no** exceptional or half index and no classical $B,C,D,{}^2D$ index of rank at least three is possible. The argument handles inner and outer $x$ alike. Only the two characteristics of the rank-two row in type $B$ and the linear and unitary families require the further [fixed-group argument](LineCentralizers.md). Use $q$ for the host parameter and $u$ for its characteristic.

The concrete inputs are [B5 Orthogonal](../../B5/Orthogonal.md), [Symplectic §5](../balance/Symplectic.md), [RootMatrices](RootMatrices.md), [IntegralSaturation](IntegralSaturation.md) and [FixedCells](FixedCells.md). In particular odd orthogonal dimension in characteristic two is read on the symplectic quotient. In the exceptional cases $J$ is the indicated derived quotient, including the two possible small index losses below. The v2 omission table has $D,{}^2D$ starting at rank four and ordinary $G_2$ at $q=3$.

The elementary projective-line groups have cyclic tori of orders $(r-1)/2$ and $(r+1)/2$, from diagonal and quadratic norm-one matrices. The two integers are consecutive. Choose one prime to $u$. There is an element of $J$ of this order by lifting the cyclic subgroup generator through a section and taking a power. Thus if $m$ bounds the orders of all $u'$-elements in $J$, then
$$
             (2|J|)^{1/6}<r\le 2m+1,\qquad
             r\mid |J|,\qquad r(r^2-1)/2\mid|C_J(x)|.            \tag{1}
$$
The strict lower bound uses the full order inequality. No rational root extraction is needed in making these tests.

## 2. Formed spaces of rank at least three

For rank $l$ the types $B_l,C_l$ have dimension $2l+1$ or $2l$ and the two types $D_l$ have dimension $2l$. By counting frames and passing to the derived and scalar quotients as in [Separation §2](Separation.md) and [TypeAFactors §2](TypeAFactors.md), their orders are
$$
 \begin{array}{ll}
 B_l,C_l &q^{l^2}\prod_{i=1}^{l}(q^{2i}-1)/(2,q-1),\\[1mm]
 D_l^\epsilon
       &q^{l(l-1)}(q^l-\epsilon)\prod_{i=1}^{l-1}(q^{2i}-1)/(4,q^l-\epsilon).
 \end{array}                                                       \tag{2}
$$
For the even quadratic rows the same frame count uses the two plane types of [EvenFactors §2](EvenFactors.md). The full orthogonal order has an extra factor two removed on taking the derived group. More explicitly for dimension $2j$ there are $(q^{j-1}+\epsilon)(q^j-\epsilon)$ nonzero singular vectors, by counting norms on a hyperbolic pair and then the residual space, starting with the two planes. For each such vector there are $q^{2j-2}$ singular partners of pairing one. The initial full plane groups have orders $2(q-\epsilon)$, by preserving the pair of singular lines or by quadratic norm rotations and conjugation. The derived index is two in even characteristic by the exchange calculation of B5 Orthogonal, and there are no central scalar signs left. For the bounds below an upper denominator of four in every odd quadratic row suffices.

A semisimple representative in the natural group has nonzero eigenvalues in reciprocal pairs. Lifting through a quotient is harmless by taking the $u'$-part of an element mapping onto a generator of the indicated cyclic subgroup. A Frobenius orbit and its distinct reciprocal, of size $d$ each, supply orders dividing $q^d-1$. A self-reciprocal orbit outside $\{1,-1\}$ has size $2d$ with inversion at the middle step, and supplies $q^d+1$. The $d$ sum to at most $l$. The signs themselves are covered by these even factors in odd characteristic whenever one is present. Consequently we may take
$$
               m=q^l+1\quad(q\text{ odd}),\qquad
               m=q^l q/(q-1)\quad(q\text{ even}).                \tag{3}
$$
For odd $q$ combine the factors by least common multiple using their common two and $(q^a+1)(q^b+1)\le2(q^{a+b}+1)$. For even $q$ the minus factors cost at most $q^d$. Among plus factors with $v_2(d)=j$, all share $q^{2^j}+1$. In forming their least common multiple only one factor needs an allowance beyond $q^d$, at most $1+q^{-2^j}$ after dividing by $q^d$. The product of these allowances is bounded by $1/(1-1/q)$ by the finite repeated difference of squares.

Write $e=2l^2+l$ or $2l^2-l$ respectively. Since $\sum_{i\ge1}q^{-2i}\le1/3$ and $l\ge4$ in type $D$, (2) gives
$$
 \begin{array}{ll}
      2|J|>\tfrac23 q^e & (B,C),\\
      2|J|>\tfrac14 q^e & (D),\\
      2|J|> q^e &(\text{either line in even characteristic}).
 \end{array}                                                       \tag{4}
$$
For $B,C$ in even characteristic one also has $2|J|>(4/3)q^e$ using the finite product. These estimates may all be read with finite partial sums.

For $B,C$ of rank at least four, in even characteristic $(2m+1)/q^l\le4+1/16$, whose sixth power is below $(4/3)2^{12}$. Here $e-6l\ge12$. In odd characteristic use $2+3/3^4$ and $(2/3)3^{12}$. For $D$ of rank at least five use $e-6l\ge15$ and the same two upper bounds against $2^{15}$ and $3^{15}/4$. All contradict (1).

For $B_3,C_3$ with odd $q\ge5$ compare $(2+3/125)^6<(2/3)5^3$. For even $q\ge8$ use $(16/7+1/512)^6<8^3$. For $D_4^\epsilon$ with odd $q\ge5$ compare $(2+3/625)^6<5^4/4$, and with even $q\ge8$ use $(16/7+1/4096)^6<8^4$. The monotone bounds leave precisely the following checks. In each row list possible odd prime powers dividing (2) after imposing the indicated interval from (1), (3), (4).

| Type and $q$ | Interval used | Candidates | Check |
|---|---|---|---|
| $B_3,C_3$, $2$ | $11<r\le33$ | $27$ | $13\nmid \lvert J\rvert$ |
| $B_3,C_3$, $3$ | $43<r\le57$ | none | The odd primes besides three are $5,7,13$, each once. |
| $B_3,C_3$, $4$ | $r>128$ | none | The odd part is $15\cdot255\cdot4095$, with largest prime power $125$. |
| $D_4^\epsilon$, $2$ | $25<r\le65$ | $27$ | $13\nmid \lvert J\rvert$ |
| $D_4^\epsilon$, $3$ | $130<r\le165$ | none | The nondefining odd prime powers are at most $41$, and $3^4<130<165<3^5$. |
| $D_4^\epsilon$, $4$ | $r>640$ | none | Multiply the odd part for rank three by $255$ or $257$. Its largest prime power is at most $625$. |

For the two candidates $27$ the last divisibility in (1) requires $13$. Thus all the indicated formed groups are excluded.

## 3. A torus order bound on the exceptional letters

In an ordinary row of absolute rank $l$ take $m=(q+1)^l$. In a half row take
$$
                    m=(\sqrt q+1)^l.                             \tag{5}
$$
Lift a $u'$-element to a $u'$-element of the finite fixed group using a power as before. Use [OddGeometry §1](OddGeometry.md), whose argument on semisimple elements applies in either characteristic, to conjugate the lift into the geometric diagonal torus. Denote its value by $s$. For the defining endomorphism $F$, the element $F(s)$ is conjugate to $s$. The unique cell comparison there gives $F(s)=w(s)$ for a Weyl element $w$.

On the character lattice of rank $l$, $F^*$ is $q$ times an isometry for an ordinary row, and $\sqrt q$ times an isometry for a half row. For the latter assertion the signed simple coordinate powers have product $q$ on each exchanged pair, and their ratio is the squared root-length ratio. This is the normalized direction calculation of [Radical §1](Radical.md), with $\sqrt3$ for the triple edge. Thus $s$ annihilates the image of $F^*-w^*$. The adjugate gives
$$
                      |s|\mid |\det(F^*-w^*)|.
$$
The determinant is nonzero since the dilation ratio exceeds one. Its absolute value is at most the corresponding quantity above by the column length inequality in an orthonormal basis. The argument also applies to a semisimple element fixed by an inner conjugation times a second such endomorphism, using that second dilation ratio. The calculation uses integer lattice maps and rational quadratic forms. The determinant inequality follows by Gram elimination.

## 4. Ordinary rows of rank at least four

For $F_4,E_6,{}^2E_6,E_7,E_8$ the pairs $(l,N_+)$ of absolute rank and number of positive roots are $(4,24),(6,36),(7,63),(8,120)$ from [RootMatrices §1](RootMatrices.md). The largest cell and the positive subgroup give $|J|>q^{2N_+}$ by [FullOuter §1](FullOuter.md). In all four cases
$$
                     2(q+1)^l+1<q^{N_+/3}.
$$
After dividing by $q^l$ the left decreases and the right increases. At $q=2$ the left before division is $163,1459,4375,13123$ respectively and the right is $2^8,2^{12},2^{21},2^{40}$. This contradicts (1).

For $ {}^3D_4(q)$ with $q>2$ the order is
$$
                    q^{12}(q^8+q^4+1)(q^6-1)(q^2-1).             \tag{6}
$$
Indeed the fixed torus has order $(q-1)(q^3-1)$ and the two step sizes are $q,q^3$. In the relative dihedral list of length through six the cell sum is $(1+q)(1+q^3)(1+q^4+q^8)$ by the two alternating words of each intermediate length and the one longest word. This is the same absolute-length calculation as [FixedCells §6](FixedCells.md). The positive order is $q^{12}$ and [FixedCells §4](FixedCells.md) gives perfectness. The central kernel is trivial. Indeed a central torus word has all simple characters one by the linked positive letters. In the $D_4$ Cartan equations each of the three outside parameters has square equal to the middle parameter, and their product equals the square of the middle parameter. Squaring the latter equality forces the middle parameter one. The three sign parameters are equal by triality, with product one. At $q=2$ the full fixed group has order (6), and we handle the index issue of FixedCells §6 below without any equality for the derived order.

From (6) we have $2|J|>q^{28}$. For $q\ge7$ one has $2(q+1)^4+1<q^{14/3}$, by cubing at seven and monotonicity after division by $q^4$. For $q=3,4,5$ use
$$
     (q^8+q^4+1)(q^6-1)(q^2-1)
       =(q^4-q^2+1)(q^2+q+1)^2(q^2-q+1)^2(q^2-1)^2 .
$$

| $q$ | Interval | Candidates | Check |
|---|---|---|---|
| $3$ | $168<r\le513$ | $169,243$ | At $169$ one needs $5$ and at $243$ one needs $11$, neither present. |
| $4$ | $645<r\le1251$ | none | The four bases of the product are $241,21,13,15$. |
| $5$ | $1800<r\le2593$ | none | The bases are $601,31,21,24$ and $5^4<1800<2593<5^5$. |

At $q=2$, [Polygon §3](Polygon.md) puts every involution of $\operatorname{Aut}(J)$ inside the full chamber group. By [Radical §§1–2](Radical.md) its centralizer there lies in a proper standard parabolic up to conjugacy. This assertion uses only the minimizing vector for $\langle x\rangle$ and requires no radical hypothesis. The possible orders divide $2^{12}\cdot7\cdot3$ or $2^{12}\cdot7\cdot9$ by the cell sizes $1+2$ and $1+8$. Hence the odd prime powers allowed are at most nine. But [FixedCells §6](FixedCells.md) gives $|J|>2^{21}$, contradicting (1).

## 5. The half rows

For the Suzuki row the full fixed group has order $q^2(q-1)(q^2+1)$ from the two cells, prime to three for the specified odd exponent of two. Every $\mathrm{PSL}_2(r)$ under consideration has order divisible by three. The Tits row admits only involutions in the full chamber group by Polygon §3. As at the small triality parameter a centralizer is inside a proper parabolic, this time of order dividing $2^{12}\cdot3$ or $2^{12}\cdot5$. The odd prime powers allowed are at most five, again too small by FixedCells §6.

For $ {}^2F_4(q)$ with $q\ge8$, the positive order $q^{12}$ gives $|J|>q^{24}$ as in [FullOuter §2](FullOuter.md). But $2(\sqrt q+1)^4+1<q^4$ from $q=8$ on, contradicting (1).

For $ {}^2G_2(q)$ with $q\ge27$ the full fixed order is $q^3(q^3+1)(q-1)$ by the two cells with torus order $q-1$. The derived group has index at most two and trivial center by [FixedCells §4](FixedCells.md), so
$$
              (2|J|)^{1/6}>(2/3)^{1/6}q^{7/6}
                     > q+\sqrt{3q}+1 .
$$
For the latter inequality divide by $q$ and check at $27$. The odd parts of
$$
                 q-1,\quad q+1,\quad q-\sqrt{3q}+1,\quad
                 q+\sqrt{3q}+1
$$
are pairwise coprime. Indeed the last pair has difference $2\sqrt{3q}$ and product $q^2-q+1$, taking values $1,3$ modulo $q-1,q+1$ respectively, and three divides none. These four factors multiply to $(q^3+1)(q-1)$. The only possible prime for $r$ is therefore three, and $r>q$ forces $r\ge3q$. But (5) gives $r\le2(\sqrt q+1)^2+1<3q$ since $q\ge27$.

## 6. The ordinary $G_2$ row

Here $q\ge3$, and the two equal steps $q,q$ give the order
$$
                       q^6(q^2-1)(q^6-1).
$$
The cell sum is $(1+q)(1+q+\cdots+q^5)$ and the torus order is $(q-1)^2$. The center is trivial by determinant one of the Cartan matrix. At $q\ge11$ we have $2|J|>(7/4)q^{14}$ since $(1-q^{-2})(1-q^{-6})>7/8$. But $2m+1=2(q+1)^2+1$ and $(2+4/11+3/121)^6<(7/4)11^2$, a contradiction. For smaller $q$ list the odd prime powers dividing the order between the weaker bounds $q^{7/3}<r\le2(q+1)^2+1$. The second column omits the defining prime and factors out all twos.

| $q$ | Odd part outside the defining prime | Candidates |
|---|---|---|
| $3$ | $7\cdot13$ | $13,27$ |
| $4$ | $3^3\cdot5^2\cdot7\cdot13$ | $27$ |
| $5$ | $3^3\cdot7\cdot31$ | none |
| $7$ | $3^3\cdot19\cdot43$ | none |
| $8$ | $3^5\cdot7^2\cdot19\cdot73$ | none |
| $9$ | $5^2\cdot7\cdot13\cdot73$ | none |

All survivors require an element $y$ of order $13$ in $C_J(x)$. We exclude it.

**Inner $x$.** For $q=4$, Radical §§1–2 place $C_J(x)$ in a parabolic with order dividing $4^6(4-1)^2(4+1)$, which has no factor $13$. For $q=3$, conjugate $y$ to $s$ in the geometric torus as in §3. The split field power gives $s^3=w(s)$ for a Weyl element $w$. In the $13$-torsion coordinates this means a nonzero vector is an eigenvector with eigenvalue $3$ of order three. The rank-two Weyl group consists of the six rotations through multiples of sixty degrees and six reflections. A rotation fixing a nonzero vector modulo $13$ is identity, since for a nonidentity rotation $|\det(1-w)|$ is $1,3$ or $4$. The stabilizer of this vector in the Weyl group thus has at most one reflection. If it has one, $w$ normalizes that reflection, and so acts on its rational fixed line by $1$ or $-1$. The same holds modulo $13$, since the fixed line is obtained by the projector $(1+\sigma)/2$ of that reflection $\sigma$. This contradicts the eigenvalue $3$. Thus the stabilizer is trivial, and in particular no root has value one on $s$, since its reflection would fix $s$. The cell comparison of OddGeometry §1 now gives the whole geometric centralizer equal to the torus. Its rational points under the transported field map need not have odd order a priori. However they are killed by $\det(3I-w)$ as in §3, because the conjugator identifying the field image of $s$ with $s$ must normalize their common geometric centralizer. The rotation $w$ has order three, as the other nonidentity rotations have eigenvalues of order two or six modulo $13$. Thus this determinant is $13$. No involution centralizes $y$.

**Outer $x$.** At $q=3$ every type-preserving automorphism is inner by [OddCoordinates §2](OddCoordinates.md), since the field is prime and simple root scalars are realized in the rational torus by determinant one. A reversal is available by the characteristic-three half map on the signed letters of [FixedCells §1](FixedCells.md), using the powers $1,3$. Its square is the ordinary field power, so it restricts to an automorphism on the split $3$-points. This calculation uses the endomorphism, without introducing a simple index for the small half row. Thus any outer automorphism is inner times this operation. Fixing $y$ would give $13\le(\sqrt3+1)^2$ by §3, impossible.

At $q=4$ reversal is impossible. Indeed the torus in each signed simple rank-one group is the intersection of that group with the standard torus. This follows by two-by-two elimination and the opposite cell. The coroot torus on the short simple root acts trivially on the long simple group by the exponent $-3$ on the positive letter, whereas the reverse action has exponent $-1$ on a group of scalars of order three. The opposed-pair argument of [Crossing §§1–2](Crossing.md) preserves these incidences, hence cannot interchange the labels. With the labels fixed the two field powers agree by the height-two commutator there. The positive and negative scalars at each node are reciprocal by the rank-one exchange formula, and all such scalars are again realized by the rational torus. Thus the outer automorphism is inner times the field square map. Fixing $y$ would give $13\le (2+1)^2$ by §3. This finishes the ordinary $G_2$ case.

## 7. Bounds and dependencies

All arithmetic comparisons use powers of integers, or the signs of rational expressions in $\sqrt q$ by squaring. In the torus argument the finite extension and conjugation witnesses are those bounded in OddGeometry §1 and IntegralSaturation. The calculation of top cell sizes uses the finite coefficient and reflection arrays specified in v2 and the cited proofs thereon. The residual prime-power lists use only the explicit small products displayed. No claimed ambient recognition or classification of the possible simple sections of $J$ is used.
