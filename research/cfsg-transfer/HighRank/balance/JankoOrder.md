# The order at the five-letter centralizer

**Theorem JO.** Suppose $G$ is finite nonabelian simple with elementary Sylow group of order eight at two and $C_G(t)=\langle t\rangle\times L$ for an involution $t$ and $L\cong A_5$. Then
$$
              [G:C_G(t)]=1463,\qquad |G|=175560.
$$
The classes, ordinary degrees and portions of the ordinary rows needed in [JM](JankoModule.md) are as below. This gives a direct input to [09 §1](../projective/09-descent.md), independent of any uniqueness theorem at five. We use only [01](../projective/01-eight.md), [02](../projective/02-columns.md), [03](../projective/03-short.md) and [04](../projective/04-seven.md) of that series. The five-letter input itself follows from 01 §§1–4 for the actual normal component there. Conversely here $L$ is already an actual normal simple subgroup with the projective description $A_5=\operatorname{PSL}_2(5)$.

For historical comparison, see [Chevalley, *Le groupe de Janko*, §§II.2–4](https://www.numdam.org/article/SB_1966-1968__10__293_0.pdf#page=11), reporting Janko's calculation. We use the two-section equations and small integer constraints to obtain just the columns needed. The calculation uses no ordinary table of the group as input.

## 1. The order

Write $H=C_G(t)$, $r=[G:H]$. By 01 there is one involution class. By 04 only the eight-row principal array of 02 remains. Use the notation in 02 (6)–(11):
$$
      (d_0,d_1,d_2,d_3)=(1,5,-3,-3),\qquad
           y=y_0,\quad z=r/y,\quad M=1+y,\quad s=r+z.
$$
Here $x_0=1$, $z$ is an odd integer, $s=Mz$ is divisible by 15 and $y\equiv1\bmod8$. The sign on each degree applies to its entire character. Every signed degree $u$ in a nonprincipal position of trace $j$ at $t$ satisfies
$$
             u\equiv j\bmod8,\qquad u(u-j)>0,\qquad u(u+7j)\ge0.       \tag{1}
$$
Indeed multiplying the row by its sign back to a positive degree, the multiplicities of nonprincipal weights and of the trivial weight on the eight are nonnegative. The former are equal and strictly positive since the row is faithful. In particular $y\ge9$ or $y\le-7$, and $s=r(1+1/y)$ is positive and divisible by 30.

For the pair of degrees $u,v$ at either trace $j=5,-3$, 02 (9) and (11) give
$$
 \begin{gathered}
        u+v=M,\qquad
        \frac1u+\frac1v=\frac{s-900+900/j}{j^2 r},\\
                    uv=\frac{j^2sy}{s-900+900/j}.                \tag{2}
 \end{gathered}
$$
The denominator is nonzero since $M\ne0$. At $j=-3$ any positive degree is at least 21 by (1). If $s>1200$ the reciprocal sum is positive. For $y>0$ this gives
$$
                \frac{(1-1200/s)(1+1/y)}9\le\frac2{21},
$$
so $s\le8400$. For $y<0$ we have $M<0$ and the reciprocal sum positive, so the signs in this pair differ. Now the upper bound is $1/21$ and $1+1/y\ge6/7$, giving $s\le2400$. In all cases $s\le8400$.

For each of the 280 positive multiples of 30 up to 8400 take the nonzero signed divisors $M$ with $M\equiv2\bmod8$ and $M\ne2$. Set $z=s/M$, $y=M-1$, $r=yz>0$. For both traces require the product in (2) to be integral, the discriminant to be a nonnegative square, and both roots to satisfy (1). Here is the full list from [the arithmetic replay](janko_one.py), procedure *index_data*.

| $s$ | $M$ | $z$ | $r$ | pair at 5 | pair at $-3$ |
|---:|---:|---:|---:|---|---|
|1470|$-14$|$-105$|1575|$-35,21$|$-35,21$|
|1470|210|7|1463|$77,133$|$77,133$|

At prime three use [03 §5](../projective/03-short.md) with the odd torus of order $(5+1)/2=3$, $a=1$ and trivial field group. The valuation of $r$ is zero or at least three. This removes $1575=3^2\cdot5^2\cdot7$. Hence $r=1463$, the order is $120r=175560=2^3\cdot3\cdot5\cdot7\cdot11\cdot19$, and all eight displayed principal degrees are positive.

## 2. Classes and odd normalizers

For each odd prime $p\mid |G|$ choose a subgroup $P_p$ of order $p$. Denote $|C_G(P_p)|$ by $c_p$ and the order of the automizer by $a_p$. For $p=3,5$ choose $P_p$ in $L$. The centralizer of $t$ in $C_G(P_p)$ has order $2p$, so $\langle t\rangle$ is Sylow in this latter group by normalizer growth. Thus $(c_p)_2=2$. There is inversion in $L$ and $a_p=2$, as all two-subgroups of $G$ have exponent two. At $p=7,11,19$ the centralizers are odd since $H$ contains no element of these orders. For seven, $3\mid a_7$. Indeed for $P$ Sylow at two, 01 gives $C_G(P)=P$ and $N_G(P)/P$ nonabelian of order 21. A complement exists by coprime splitting. The normal subgroup of order seven in the complement admits an automorphism of order three there.

None of the $a_p$ is one by the normal complement theorem. Since $a_p\mid p-1$, $a_p c_p\mid |G|$, the possible sets to check are
$$
         \{2\},\ \{2\},\ \{3,6\},\ \{2,5,10\},\ \{2,3,6\}
$$
in increasing prime order. Check all $c_p$ with the indicated two-part, namely that two-part times $p$ and a product of a subset of the four other odd primes. Require $|G|/(c_p a_p)\equiv1\bmod p$, and
$$
                       l\mid c_p\quad\Longleftrightarrow\quad p\mid c_l
$$
for distinct odd primes $p,l$, by Sylow conjugacy of commuting prime subgroups. Procedure *normalizers* gives $(c_7,a_7)=(7,6)$ and the independent choices
$$
 \begin{aligned}
    ((c_3,a_3),(c_{19},a_{19}))&=((30,2),(19,6))
                     \quad\text{or}\quad ((570,2),(57,2)),\\
    ((c_5,a_5),(c_{11},a_{11}))&=((30,2),(11,10))
                     \quad\text{or}\quad ((330,2),(55,2)).
 \end{aligned}
$$
For $c_3=570$ the centralizer has a normal odd complement to its Sylow two-group, of order 285. Modulo its central group of order three this complement has order 95 and is cyclic by Sylow's theorem. A group cyclic modulo a central subgroup is abelian. This would give a commuting pair at 5 and 19, impossible. For $c_5=330$ the analogous odd group of order 165 is cyclic modulo its central group of order five, since $3\nmid 10$. This gives the excluded commuting pair at 3 and 11.

Thus $c_3=c_5=30$. The odd complements there are cyclic of order 15, and each involution in the centralizer inverts the other prime subgroup. For instance the involution in the three-centralizer cannot centralize the five as well, since $H$ has no element of order 15. In particular
$$
 C_G(P_3)\cong C_3\times D_{10},\qquad C_G(P_5)\cong C_5\times D_6,
$$
where the dihedral subscripts are the orders. For a commuting choice of $P_3,P_5$ their product is the characteristic odd part of each centralizer. It has centralizer of order 15 and normalizer of order 60, acting by independent inversions. The normalizer is the normalizer of either prime subgroup since the two prime subgroups are characteristic in the product. All groups of order 15 are conjugate by this uniqueness at three.

The resulting classes are shown with the multiplicities of classes of a given order.

| order | 1 | 2 | 3 | 5 | 6 | 7 | 10 | 11 | 15 | 19 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| number |1|1|1|2|1|1|2|1|2|3|
| centralizer |175560|120|30|30|6|7|10|11|15|19|

Indeed even elements have their unique involution power conjugate to $t$, with fusion in that section controlled by $H$. The odd possibilities are exhausted by the prime centralizers. Each nonidentity power of an odd prime subgroup has fusion controlled by its normalizer. **Every element is conjugate to its inverse**, including at 19 by the even cyclic automizer. There is a single 11-singular class.

## 3. Completing the degree list

We specify the local table to fix signs. For an element of order five write $X=\zeta_5+\zeta_5^{-1}$ with a chosen primitive fifth root, and $X'=-1-X$ for its conjugate. Thus $X^2=1-X$. Use the same five-elements and their products with $t$ as representatives, recording only the first class of each conjugate pair.

| degree | involution in $L$ | 3 | 5 |
|---:|---:|---:|---|
|1|1|1|1|
|3|$-1$|0|$-X$|
|3|$-1$|0|$1+X$|
|4|0|1|$-1$|
|5|1|$-1$|0|

The degree four is the augmentation on five letters and the degree five is the projective augmentation. Both actions are doubly transitive. The degree threes are those of 02 §1 with signs restored. Their order-three values agree by root substitution and sum to zero by 02 (2). On the cyclic translations of order five each has the trivial weight once and one of the two pairs of opposite nontrivial weights, giving the displayed values.

For the eight positions in 02 (6) the traces on $tL_{\rm odd}$ are the signed rows of degrees $1,5,-3,-3$ in this table, each twice. The other ordinary rows on that section are multiples of the degree-four restriction. In detail, let $p_\chi$ have values $\chi(tu)$ for $u\in L$ odd and zero otherwise. Adjunction with the three induced differences of 02 gives zero against all three local differences for such a remaining position, since it occurs in none of the supports. Those differences span the three-dimensional space of the signed four rows on odd elements by the Gram matrix of 02 (2). The remaining dimension is spanned by the row of degree four, which vanishes on even elements of $L$ and so is orthogonal to that space.

The multiplier is an integer. It is rational at $t$ because an involution has eigenvalues $\pm1$, and it is an algebraic integer by evaluation at order six. Column orthogonality at $t$ leaves
$$
          120-2(1^2+5^2+3^2+3^2)=32
$$
for the other squared traces. Thus exactly two further rows have nonzero multipliers, each of absolute value one. The signs are opposite and the degrees equal by orthogonality against the degree column, because the eight known terms sum to $210(1+5-3-3)=0$. This common degree is four modulo eight, and the last five degrees are multiples of eight by restriction to $P$.

The remaining sum of squares is $61024$. Check positive divisors of $175560$ up to $\lfloor\sqrt{61024}\rfloor$ as the common degree and the five weakly increasing remaining ones with these residues. This gives 34 lists. At primes seven and eleven the column is rational integral by full fusion and its entries are congruent to their degrees modulo the prime, by the equal multiplicities of all nontrivial weights. For $p=7,11$ a column entry has square at most $p$, so must be the centered residue. Require the squared norm $p$ and orthogonality to the degree column. Procedure *degrees* leaves exactly
$$
       (1,209,77,133,77,133,77,133,76,76,56,56,120,120,120).       \tag{3}
$$

## 4. Restriction to the five-letter centralizer

For the later characteristic-eleven calculation remove the degrees divisible by eleven. In (3) the other rows have known even traces. We need only their restrictions to $H$. In the following vector the entries stand for
$$
 (d,t_0,h,w,u,z,a,b)=
 \big(\chi(1),\chi(t),\chi(t x_3),w,u,\chi(x_3),a,b\big),
 \quad
 \chi(t x_5)=w+uX,\quad \chi(x_5)=a+bX,                           \tag{4}
$$
where $x_3,x_5\in L$ have orders three and five, respectively. The choice of order-five labeling for the two degree-three rows is arbitrary but fixed. Inversion in $L$ gives the indicated integer coordinates. Put
$$
        T(a,b;c,e)=2ac-ae-bc+3be
$$
for the sum of a product and its quadratic conjugate.

There is a short test for an ordinary character on $H$ in these coordinates. For $s=\pm1$ and each of the five rows $(D,i,j,l+mX)$ of the local table require
$$
 \begin{aligned}
 D(d+s t_0)+15i(1+s)t_0+20j(z+s h)
     +12T(a+sw,b+su;l,m)\ \in\ 120\,\mathbf Z_{\ge0}.             \tag{5}
 \end{aligned}
$$
These are precisely the ten multiplicity formulas, since the involutions of $L$ and their products with $t$ are all conjugate in $G$. The same test applies to a modular character restricted to $H$ at a prime not dividing 120 by [Fields, FM-06](../../Transfer/Fields.md).

For each remaining nonprincipal position run $z,a,b$ from $-5$ to $5$. This covers all possibilities. The partial contribution to the squared norm from the classes of orders $1,2,3,5,6,7,10,11$, multiplied by $175560$, gives the inequality
$$
 \begin{aligned}
  d^2+1463t_0^2+29260h^2+17556T(w,u;w,u)
    +25080[d]_7^2+15960[d]_{11}^2
    +5852\big(z^2+T(a,b;a,b)\big)&\le175560 ,
 \end{aligned}                                                    \tag{6}
$$
where brackets are centered residues. In particular $z^2+T(a,b;a,b)\le30$, and $T(a,b;a,b)\ge a^2+b^2$. Also require
$$
            z\equiv d\pmod3,\qquad a+2b\equiv d\pmod5,\qquad
         (z,a,b)\equiv(h,w,u)\pmod2 .                             \tag{7}
$$
The first two follow on reducing the corresponding roots to one, or by the opposite weight pairs. The last follows by decomposing the module into the eigenspaces of $t$ on restriction to $L$.

Applying (5)–(7) gives the following complete list of the required restrictions. Procedures *possibilities* and *rows* do this for each prescribed even row. Only degree 56 with zero even traces gives two possibilities, and they must both occur since a root substitution interchanges them. Degree 120 has three positions, all with the same restriction. The labels here are used in [JM](JankoModule.md).

| label | $d$ | $t_0$ | $h$ | $w$ | $u$ | $z$ | $a$ | $b$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|1|1|1|1|0|1|1|0|
|1|56|0|0|0|0|2|0|$-2$|
|2|56|0|0|0|0|2|2|2|
|3|76|4|1|$-1$|0|1|1|0|
|4|76|$-4$|$-1$|1|0|1|1|0|
|5|120|0|0|0|0|0|0|0|
|6|133|5|$-1$|0|0|1|$-2$|0|
|7|133|$-3$|0|0|1|$-2$|0|$-1$|
|8|133|$-3$|0|$-1$|$-1$|$-2$|1|1|

## 5. Scope and replay

Run [janko_one.py](janko_one.py) with Python 3.10 or newer, for example
~~~text
python -B -X utf8 janko_one.py
~~~
It needs no packages or data files and assumes only the specified integer, tuple and iterator operations. SHA-256 of the script is a97e2104f7db9b0658529274abd462258abe441c6c2c0367c4ab0d9cddd74e97. The searches and all three mutation controls were run. The script first checks both discriminants and signed roots over the full ranges, then checks Sylow indices and symmetry of commuting primes. It reconstructs the degree list by ordinary divisibility and centered-column norms, then generates the restrictions from the even rows in §3. The last search and the meaning of its six survivors are in JM. The controls reject changed degree data, a zero denominator case, a changed odd class coefficient and an inconsistent even row. All conclusions above can also be checked by the formulas over the stated finite ranges.

The use of the section calculation is at a fixed parameter and independent of the subsequent field descent using this result. No cyclic defect theory enters the order or ordinary degrees. The projections in 02 use the finite section theory of Part IV. The bound on $s$ uses only rational inequalities. In (6) the discarded terms are nonnegative because the two real quadratic conjugate values are counted together and the other omitted classes also come in complete power orbits. Equivalently take normalized field traces of the ordinary norm as in [Part I, Chapter 3](../../OddOrder/03-characters.tex).
