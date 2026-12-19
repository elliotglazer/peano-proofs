# Detecting normal alternating subgroups by short orbits

Assume the class and automorphism hypotheses of [SP-DATA and SP-AUT](Sporadic.md#5-evidence-transfer-and-remaining-source-obligations), including the index-two extension data where relevant. The only power maps here are squaring and the indicated third and fifth powers. We use the same model-identification conditions as [SP-HIT](Sporadic.md#sp-hit-exact-input-bridge). The proof below does not identify any named group from just an order or tuple.

## 1. A test with no prescribed index

Let $J$ be one of the simple groups under these hypotheses. Let $\tau\in\operatorname{Aut}(J)$ be an involution and $F=C_J(\tau)$. Suppose $F$ has a **normal subgroup** $D\cong A_s$, $s\ge5$. No hypothesis on $O(F)$, the index of $D$ or the action on $D$ is needed. Under the data hypotheses the only possibilities are as follows. We list necessary conditions only.

| Degree | Group and class | Type of $\tau$ | $\lvert F\rvert$ |
| --- | --- | --- | --- |
| 5 | M12 2 | inner | 240 |
| 5 | M12.2 13 | outer | 120 |
| 5 | J1 2 | inner | 120 |
| 5 | J2 3 | inner | 240 |
| 6 | HS 3 | inner | 2880 |
| 8 | HS.2 22 | outer | 40320 |
| 10 | HN.2 45 | outer | 3628800 |

In particular this permits the extra factors of two considered in a reduction with a larger elementary abelian centralizer. It gives no exclusion for a mere alternating **section**, since the orbit argument takes place on the actual subgroup.

**Proof.** Work in $K=J$ if $\tau$ is inner, identifying $\tau$ with its unique representative in $J$. Otherwise take $K=\operatorname{Aut}(J)$. In the latter case $C_K(\tau)=F\times\langle\tau\rangle$ by the assumed outer index. In both cases $C_K(\tau)$ induces the same conjugation action on $D$ as $F$. Necessarily $s!/2$ divides $|F|$. For inner $\tau$ also $s!$ divides $|F|$ since $\tau$ centralizes the centerless $D$ and cannot belong to it.

Take a single $p$-cycle $x\in D$, $p=3$ or 5. Write $c(z)=|C_K(z)|$. The product $\tau x$ has order $2p$ with $p$-th power $\tau$, and $\tau$ and $x$ are powers of the product. Consequently
$$
                   |x^F|=\frac{c(\tau)}{c(\tau x)}.          \tag{1}
$$
The right side is read among all classes other than that of $\tau$ mapping into its class under the $p$-th power map. Put
$$
                      b_p=\frac{s!}{p(s-p)!}.
$$
This counts the single $p$-cycles by choosing their letters and a cyclic order. We have the necessary conditions
$$
\begin{array}{c|c}
(p,s) & |x^F|\\\hline
(5,5),(5,6)&b_5/2\text{ or }b_5\\
(3,6)&b_3\text{ or }2b_3\\
\text{all others}&b_p .
\end{array}
$$
Indeed with at least two spare letters the $A_s$ class already contains all single $p$-cycles, by correcting the conjugating sign on two spare letters. These are the only images under automorphisms by [Alternating §1](Alternating.md#1-the-full-intersection), except possibly at degree six. At degrees five and six the single five-cycles split into exactly two $A_s$ classes, since no odd permutation centralizes one. They exhaust elements of order five. At degree six the two types of order-three element are each a single class of forty. Thus both the unmixed and the fused possibilities are allowed. No classification of the outer actions on $A_6$ enters this test.

The [calculation](sporadic_normal.txt) gives the displayed table and two further rows,
$$
    \text{McL, inner class }2,\ s=8,\ |F|=40320,
    \qquad
    \text{Ly, inner class }2,\ s=11,\ |F|=39916800.
$$
In both, $|F|=s!$ forces $F=\langle\tau\rangle\times D$. Each group has just one involution class by the [full involution list](sporadic_nine.tsv). A product of a four-cycle with a disjoint transposition in $D$ has nonidentity involutory square. Conjugating this square to $\tau$ gives a square root in $F$, impossible by the first projection. This proves the assertion.

## 2. The enlarged eight-letter question

Suppose the 2-part of $|F|/|A_8|$ can be $2,4,8$ when $\tau$ is inner and $1,2,4$ when it is outer. Even if the odd part is unrestricted, §1 leaves just HS.2, class 22. The five new size candidates over [the earlier test](Sporadic.md#4-outer-involutions-and-the-nine-letter-test) under the earlier odd-part conditions are excluded already by a single fifth-power comparison.

| Group and class | $\lvert F\rvert$ | All possible values of $c(\tau)/c(\tau x)$ for order five |
| --- | --- | --- |
| He 2 | 161280 | 8064 |
| Suz 3 | 161280 | 8064 |
| O'N 2 | 161280 | 8064 |
| Suz.2 38 | 1209600 | 4032, 24192 |
| HN.2 45 | 3628800 | 6048, 72576 |

Every number in the last column exceeds $b_5=1344$ at eight. The extra factor in the extension when $\tau$ is outer cancels in (1).

When an application supplies the interchange condition at $s=8$ or 10 of [SP-all](Sporadic.md#4-outer-involutions-and-the-nine-letter-test), use its fixed three-cycle count to remove the corresponding remaining outer cases. Indeed $|F|=s!$, so $D$ has index two. The HS.2 and HN.2 rows have just one ratio $b_5$ for the fifth-power test, but **that alone** does not force the action on $D$ to be outer. To apply the count it suffices that the designated three-cycle $z\in D$ is centralized by the interchanging automorphisms on every choice of four of the $s-3$ spare letters. Then $|C_F(z)|=|F|/b_3=3(s-3)!$ by the cycle count above. Thus
$$
     1+3\binom{s-3}{4}\le |\tau^{C_K(z)}|
              = |C_K(z)|/(6(s-3)!) ,
$$
contradicting the bounds in SP-all, without an additional assumption that $F$ is the symmetric group.

## 3. Verification

Use the [archive and parser of SP-DATA](Sporadic.md#sp-data-pinned-inputs) with the same extension subtraction as in [sporadic_nine.py](sporadic_nine.py). Run
~~~text
python -B -X utf8 sporadic_normal.py path/to/ctbllib-1.3.11.tar.gz
~~~
The index loop is bounded by 127, with $128!/2>|F|$ checked. The number of involution rows is 67 and the number of degree choices after the divisibility test is 230. Require a fifth-power ratio of the stated size before reading the third-power ratios. Keep all options at the two small split or fused boundaries. Exactly nine rows survive, before the square-root argument. The negative comparison is implicit in membership of the ratios in explicit finite sets. There is also an explicit check of all four exceptional and ordinary target sets used for boundary testing. Raw output under CPython 3.12.14 agreed with the [record](sporadic_normal.txt).

| File | SHA-256 with LF |
| --- | --- |
| [sporadic_normal.py](sporadic_normal.py) | `6954ea2ac0b1c422ac2a850aac2b29b6d5d5b7484c726c0147e453a01f2fb2cb` |
| [sporadic_normal.txt](sporadic_normal.txt) | `94d397266f121ead4a9eef61bc947ff1008fa63c424f1fa3585c1a5d67dc8aed` |
