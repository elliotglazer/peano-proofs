# Orders, mixed classes and involution products at the double cover

## 1. The columns needed before the group order is known

Let $G$ be nonabelian simple with $C_G(t)=H\cong 2.A_8$, the perfect cover. In §§1–2 there is **no assumption on the order of $G$**. We use [D8](../standard/DoubleEight.md), with $a$ the odd lift of a single triple, $b$ the lift of a disjoint single and $x=ab$ the lift of the double triple. Write $P=O(C_G(a))$, $Q=O(C_G(x))$. The three involution product counts below use no named-group table.

The involutions form one class as in D8. For any element $w$ of even order, align its involution power with $t$. Conjugation between two such elements has to centralize $t$, so both fusion and centralizer are computed in the double cover. The factorizations $w=uv$ by involutions come from involutions $u$ inverting $w$, omitting $u=w$ in the involution case. Every such inverter is in $H$. Here is the complete even part. Two rows of the same order and size are displayed as a pair.

| Order or type | Classes | Centralizer order | Ordered involution factorizations per element | Inversion |
| --- | ---: | ---: | ---: | --- |
| 2 | 1 | 40320 | 210 | fixed |
| 4 | 1 | 96 | 12 | fixed |
| $6$ over a single | 1 | 360 | 0 | fixed |
| $6$ over a double | 1 | 36 | 6 | fixed |
| 8 | 1 | 8 | 0 | fixed |
| 10 | 1 | 30 | 0 | fixed |
| 12 | 1 | 12 | 0 | fixed |
| 14 | 2 | 14 | 0 | exchanged |
| 30 | 2 | 30 | 0 | exchanged |

The finite calculation in §4 uses a checked copy of the cover. For an independent check at six, a four-pair permutation cannot invert a single triple. For a double it must swap the two triples by one of the three reversing matchings and flip the spare pair. Each has two involutory lifts and the odd-order lift being inverted is unique. A four-pair permutation inverting a five would have a fixed point in its five-letter support. At order twelve the cube projects to a double transposition, so its commuting three-part is a single and gives no involution inverters. At fourteen the seventh-order subgroup has only odd-order automorphisms induced within $H$.

At order three the respective numbers of factorizations are
$$
                               0,\qquad 54.
$$
Indeed $N_G(\langle a\rangle)=P N_H(\langle a\rangle)$, since $C_G(a)=P C_H(a)$ and $H$ realizes inversion. Passing to the quotient by $P$, an inverting involution would lift to an inverting involution already in $H$ because the kernel on $N_H(\langle a\rangle)$ is the odd group $\langle a\rangle$. This is impossible on a single triple.

For the double put $M=N_G(Q)/Q$. By D8 the group $N_M(\langle x\rangle)$ has order 24 and contains $C_M(x)=A_4$. Here $x$ is regarded as a vector in $Q$. The stabilizer of its line is the image of $N_G(\langle x\rangle)$ since that normalizer preserves $Q$. This order-24 group is $S_4$. Indeed $V=\langle t,u\rangle$ of D8, with $u$ exchanging the triples and flipping the remaining pair, is the characteristic four in $A_4$. Its centralizer in $M$ is $V$ since the centralizer of $t$ is semidihedral of order sixteen and the centralizer of this four there is itself. Therefore $C_M(A_4)=1$, and conjugation embeds the group of order 24 in $\operatorname{Aut}(A_4)=S_4$. For the automorphism equality use the faithful permutation on the four Sylow threes, which already gives all 24 by conjugation in $S_4$. There are six involutions outside $A_4$. Each has a fixed plane on the four-dimensional $Q$ by conjugacy to $t$ in $M$, hence nine involution lifts. They all invert $x$, giving the count.

There are two classes of order fifteen, with centralizer order 30 and inversion exchanging them. Indeed the three-part has to be a single since $|C_G(x)|=972$. A five in $C_G(a)$ is conjugate there to a power of one in $C_H(a)$ by its order $3^5\cdot120$. On $P/\langle a\rangle$ the five acts nontrivially by the faithful action in D8. It therefore acts without fixed vectors since the order of three modulo five is four. In $C_G(a)/P=2.A_5$ it has centralizer of order ten. Thus the centralizer of the fifteen has order at most 30, attained in $H$. Its unique involution forces all fusion back into $H$. The permutation of type $(3,5)$ has only even permutations in its centralizer of order 15 in $S_8$, hence its alternating class splits. Inversion is odd on the triple and even on the five, so exchanges the two classes.

## 2. Checks on the three-local argument and trace congruences

The version of [DoubleEight](../standard/DoubleEight.md) checked here has SHA-256
3724195cf612c49c53cd7c4b7c59b68b33c177d5d11a37279cd413268c4d37de.
The following were the points at which the distinctions between the two types of three, and between the groups and their odd quotients, matter.

* The rank-four elementary abelian normalizer in D8 §2 has the stated order by the equal-stabilizer argument also in [McL §3](McL.md#3-the-two-actions-at-a-sixteen). A three without a nonzero fixed vector has linear centralizer of order 180 and hence becomes a single triple in the eight-letter quotient of this linear group. The commuting four in the natural $A_7$ lifts inside the three-centralizer because the original binary kernel has zero fixed space there. The Sylow comparison in D8 §2 does not assume that the two order-three types exhaust the ambient classes.
* In §3 the four rotation centralizes $x$ after Sylow adjustment and possibly squaring. The three-part of $C_G(V)$ is indeed three, since it lies over the four-pair centralizer of order $2^4\cdot4!$ and contains $x$. The cases with odd linear field size 11 or 13 would make $E=\langle a,b\rangle$ self-centralizing modulo the unique involution $t$, forcing $N_G(E)\le H$ and $|G|_3=9$. This was excluded independently by the sixteen. The equality $C_G(E)=Q\rtimes\langle t\rangle$ uses both single centralizers and faithfulness of the double-centralizer quotient on $Q$.
* In §4 the lift of the exchange has square one, the lift of a one-triple reversal with spare correction has square $t$, and the product projects to an element whose square is a double transposition. Hence the order-16 group is semidihedral. Applying [IV.1](../../FinalRank/01-fusion.tex) to a simple subgroup with this Sylow group and involution centralizer of order sixteen is legitimate and excludes that case by the factor $q(q^2-1)$ in its quotient. The other dihedral possibilities are ruled out by their centralizer orders and $7\nmid|\mathrm{GL}_4(3)|$. In the vector orbit argument an odd stabilizer would already require an orbit of size at least 80, while vectors fixed by $t$ exist.
* In §5 the order-nine subgroup in the stabilizer of $a$ cannot fix the 26 nonzero vectors of $\langle a\rangle D$, since only twenty singles have stabilizers divisible by nine. This proves nonzero pairing. Irreducibility on $D$ follows from the square $-1$ and gives the perfect pairing. The perpendicular summand in $P/\langle a\rangle$ is killed at three by the exact fixed-point argument with $b$. An element centralizing $b$ modulo $\langle a\rangle$ already centralizes it since $b$ and $ba^{\pm1}$ have different types. This avoids an invalid coprime lift at three.
* In §§6–7 the rank-two operator $b-1$ has square zero by the symplectic form. Its image is the isotropic fixed plane. The linear central correction vanishes on this plane and so factors through $b-1$. The resulting cube form on the two-dimensional quotient has nondegenerate polar form. The relation identifying its zero set with $(w-1)^2 Q=0$ is invariant under the order-eight group in the Sylow normalizer at three in $M$. This group is transitive on the eight nonzero vectors since no involution of $M$ centralizes a three-element there. Hence the form is anisotropic.
* In §8 a nonzero direction in $P/(\langle a\rangle D)$ determines 27 elements of $Pb$. Their centralizer in $P$ has order nine, the preimage of the line orthogonal to that direction in $D$. Thus each direction gives one $P$-orbit, since conjugation by $P$ changes the coordinate only by $D$ modulo the centre. In the centralizer of an element with cube $a$, the possible image in $2.A_5$ is contained in the cyclic order-six centralizer of $bP$. Its involution is excluded by negation of the nonzero direction. This gives centralizers of order 27. The 2160 roots of $a$ in $C_G(a)$ give two classes. Inversion followed by conjugation by the lift of $(1\,2)(4\,5)$ preserves the cube and the coset but changes the line, since the lift squares to $t$ acting by $-1$. The cyclic six acts on the quotient by at most sign. This proves the exchange of the two classes.

Here are explicit integer consequences used for the order calculation. Write $d,A,B$ for the values of an ordinary character at identity, a single and a double. Write $r+R(1+\sqrt{-3})/2$ at one nine. The order-nine units have subgroup of order three acting trivially on the two classes, so the field is as indicated, and algebraic integrality gives integer coordinates. Inversion gives the conjugate. Fixed-space dimensions on $P,Q,S=P\langle b\rangle$ give respectively
$$
\begin{aligned}
 d+2A+240B&\equiv0\pmod{243},\\
 d+20A+60B&\equiv0\pmod{81},\\
 d+20A+276B+216(2r+R)&\equiv0\pmod{729}.
\end{aligned}
$$
Subtracting gives $A\equiv B\pmod9$ and $A+2B+12(2r+R)\equiv0\bmod27$.

There is also $3\mid R$. In $Pb$ the two opposite nonzero directions on each line are fused by $t$. Two lines give different classes by the inverse test above. Choose two linear characters of $S$ equal to the same primitive cube root $\omega$ on $b$, and on $P$ factoring through $P/(\langle a\rangle D)$ with these two kernel lines respectively. These exist since $[P,b]\le\langle a\rangle D$. On $P$ the two characters have the same pairings against our character, since its restriction is constant off $\langle a\rangle$ and they agree there. They agree on the zero direction of $Pb$. The difference of the sums on the two opposite directions of a nonzero line is zero except on the two selected lines, where it is $\pm3$ times the common cube root. Each direction contributes 27 copies. The inverse coset reverses the class difference. Thus the numerator of the pairing difference on $S$ is
$$
 \pm81(\omega-\omega^2)\big(\chi(g)-\chi(g^{-1})\big)=\pm243R .
$$
Divisibility by 729 gives the assertion.

## 3. Five-local data after the order and recognition steps

Here assume the order of M8 and use [its identification](McL.md). There are exactly two classes of fives. Their centralizer orders are 750 and 25. A Sylow subgroup $F$ at five is extraspecial of order 125 and exponent five. Its normalizer has order 3000, with nonidentity orbits on $F$ of lengths 4 and 120.

To see this, take $z$ the five in $H$ of §4 below. We find 25 involutions in its centralizer. As $C_H(z)$ has order 30, $\langle t\rangle$ is Sylow at two in $C_G(z)$, by normalizer growth. Its conjugates are the 25 just found, giving $|C_G(z)|=25\cdot30=750$. Products with $t$ of these involutions generate a subgroup $F$ of order 125 and exponent five, with centre $\langle z\rangle$. Thus $F$ is extraspecial. The involutions together with $N_H(\langle z\rangle)$ generate a subgroup of order 3000 normalizing $\langle z\rangle$. This is the whole normalizer by the automorphism bound four. The product-generated subgroup $F$ is invariant since it is generated equivalently by all pairs of involutions in $C_G(z)$. Hence $N_G(F)=N_G(\langle z\rangle)$.

The same calculation gives the two indicated orbits in $F$. An element of the second orbit fixes no involution, so these classes stay distinct globally by Sylow conjugacy. Its centralizer cannot contain a seven or eleven by [McL §4](McL.md#4-centralizers-at-seven-and-eleven-under-the-order-hypothesis). It cannot contain a three by D8, since only the single centralizer admits fives, and its fives are conjugate there into $H$. It cannot centralize a Sylow five, which would place it in the first orbit. Its centralizer inside $F$ already has order 25, proving the assertion.

## 4. Replay

Use Python with NumPy as in [McL §9](McL.md#9-verification-and-scope).

~~~text
python -B -X utf8 HighRank/balance/mcl_glue.py
python -B -X utf8 HighRank/balance/mcl_local.py
~~~

In §1 only the specific double cover is used. It is identified by its own order, six generators and cover relations before taking any calculation from it. In §3 the ambient action is used after recognition. For $z$ choose position 173 of $H$ in the order specified in M8. The [additional replay](mcl_local.py) enumerates the cover classes directly. All stabilizer calculations for the five test use the same 22275 involutions or the 40320 members of $H$. The group closures needed afterwards have at most 3000 elements. Three negative controls reject a truncated cover, a wrong inverter and an empty involution pool.

| File | SHA-256 |
| --- | --- |
| mcl_local.py | 100f6b2b01d7a6abb8ed0fe33b008499265a916ec1a74ea69d86bad1539469f9 |
| [mcl_local.txt](mcl_local.txt) | c1f8c6406c3fcc0feacb4302d4f0f657ee72b7794140660435c84f7b498dfde5 |
