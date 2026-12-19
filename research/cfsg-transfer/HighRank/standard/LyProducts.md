# Products of two involutions in the forty-two classes

Use the assumptions and labels of [LyClasses](LyClasses.md).
We prove the values of $n(g)$ in its two tables.
Every involution of $G$ belongs to the same class.
For $g\ne1$ this count is the number of involutions
$s$ such that $sg$ is also an involution.
Equivalently $s$ inverts $g$ and $s\ne g$.

## 1. All even orders by two flip counts

For $g$ with involution power $t$, every inverter
belongs to $H=C_G(t)$, since it fixes that power.
The inverter $s=t$ is impossible unless $g=t$, when
it is excluded by $s\ne g$. Likewise $sg=t$ is
impossible. Thus the projections $v$ of $s$ and $vw$
of $sg$, with $w$ the projection of $g$, must both
have four flips. Conversely this is sufficient, since
both lifts of a quadruple flip are involutions.
Each such $v$ gives two ordered products.

Here is a two-variable coefficient calculation for
all of §5 of LyClasses. It counts flips on $v$ by
$X$ and on $vw$ by $Y$. Write $m_j$ for the number
of $j$-cycles of $w$ including fixed points. The
condition that both permutations square to one
is $v^2=1,\ w^v=w^{-1}$. Thus on a cycle preserved
by $v$ one has a reflection of the form
$i\mapsto a-i$ on $\mathbf Z/j$, including $j=1,2$.
The contribution of the $j$ choices is
$$
 R_j=
 \begin{cases}
 j(XY)^{(j-1)/2},&j\text{ odd},\\
 \tfrac j2 (XY)^{j/2-1}(X+Y),&j\text{ even}.
 \end{cases}
$$
On two cycles interchanged by $v$ there are $j$
choices of the reversed matching and the contribution
is $j(XY)^j$. Choosing the pairs exchanged gives
$$
 n(g)=2[X^4Y^4]\prod_j\left(
 \sum_{i=0}^{\lfloor m_j/2\rfloor}
 \frac{m_j!}{(m_j-2i)!\,2^i i!}
       j^i(XY)^{ji} R_j^{\,m_j-2i}\right).                  \tag{1}
$$
There is no parity correction left since four flips
are even. The formula includes $w=1$, where
$n(t)=2\cdot11!/(2^4\,4!\,3!)=34650$.

For a shorter arithmetic replay the following are
the coefficients before multiplication by two.
The entries with sums separate the contributions
with and without paired cycles, or the different
choices of the even reflections.
$$
\begin{array}{c|r@{\qquad}c|r@{\qquad}c|r}
 2A&17325&4A&210+210&6A&3\cdot420\\
 6B&9\cdot15+3\cdot10&6C&27+27&8A&4\cdot15\\
 8B&3\cdot2\cdot4&10A&5\cdot45&10B&25\\
 12A&36+18&12B&18+6&14A&7\cdot6\\
 18A&9&20A&10+10&22A,B&0\\
 24A&4\cdot3&24B,C&2\cdot3\cdot2&28A&2\cdot7\\
 30A&15\cdot3&30B&45&40A,B&4\cdot5\\
 42A,B&21&&&
\end{array}
$$
For instance at $8B$ two of the three transpositions
must be exchanged, since otherwise the mean number
of flips on the four-cycle and the three pairs would
be three and only one fixed letter remains.
At $24B,C$ the two reflections have types $(2,2)$
or $(1,3)$ in the first flip count, both contributing
six. These checks use only the projected cycles, so
the split lifts give the same result.

## 2. A counting rule over an odd subgroup

For odd $|g|>1$ let $N^\pm(g)$ denote the subgroup
acting on $g$ by the identity or inversion. If
$U\triangleleft N^\pm(g)$ is an odd subgroup
centralizing $g$, each involution in the inversion
coset modulo $U$ lifts to a single $U$-orbit of
involutions in the coset, by Sylow conjugacy in
the inverse image of the order-two group.
Thus a lift $s$ contributes precisely
$$
                      |U:C_U(s)|.                            \tag{2}
$$
Fixed subgroup orders on odd groups multiply through
invariant normal sections by fixed-point lifting.
We use both facts also when the element is a product
of commuting primary components. In that case an
inverter must invert each component.

## 3. At three, nine and the inverters at seven and eleven

For $3A$ take the element $r$ of LyClasses §2.
All inverting involutions are conjugate under $C_G(r)$
and the joint centralizer has order $7920$ by (3)
there. Thus
$$
                    n(3A)=2694384000/7920=340200 .
$$

For $3B$ use $x=ab$ and $C_G(x)=Q\rtimes B$ from
[D11](DoubleEleven.md). Take $j$ lifting $(12)(45)$,
so $j^2=t$, and $j$ inverts each of $a,b$.
Then $N^\pm(x)/Q$ has inversion coset $jB$ in
the coordinates at $t$. In fact $j$ normalizes $B$
and commutes with its $2.A_5$ on the spare letters.
For $v\in B$ projecting to an odd permutation,
$[j,v]=t$. It suffices to check the transposition
corrected by $(14)(25)(36)$, where the double
$(12)(45)$ is a different pairing on two of the
four pairs of this corrected involution.

An involution $jv$ in this coset must have $v$
projecting to the identity, a transposition or
a double transposition in $S_5$. The identity fails
because $j^2=t$. Above a transposition $v^2=1$
and the commutator contributes $t$. Above a double
$v^2=t$ and $j$ commutes with $v$. This gives $20$
and $30$ involutions, respectively. On
$P=\langle a,b\rangle$ the fixed subgroup has
order three for the former and one for the latter.
On $Q/P$ both have fixed dimension two. Indeed
$jv$ is conjugate to $tjv$ by $v$ itself for
a transposition, and for a double by a lift of
a different double on its four letters. Since
$t$ acts as minus one on $Q/P$, this interchanges
the two eigenvalue multiplicities. From (2) we get
$$
              n(3B)=20\cdot27+30\cdot81=2970 .
$$

For $9A$ take $g$ the odd lift of a nine-cycle.
Its centralizer has order $54$ by D11 and contains
$t$, with $|C_H(g)|=18$. Let $U$ be its normal Sylow
three-group of order $27$. Take an involutory
inverter $s\in H$ from a reflection on the nine
letters. Then $s,ts$ represent the two classes
of cosets over $U$ inverting $g$. Both invert
$\langle g\rangle$ of order nine. On the quotient
$U/\langle g\rangle$ of order three, $t$ acts by
inversion since $C_U(t)=\langle g\rangle$.
The two inverters therefore have opposite signs
on that quotient. Thus
$$
                       n(9A)=9+27=36 .
$$

At $7A$ and $21A,B$ every inverter lies in $H$
by (5) of LyClasses. For an odd lift $g$ the test
in $H$ is the same at $g$ and $tg$. Hence the counts
are $84$ and $42$ by §1. At $11A,B$ and $33A,B$
the count is zero since inversion is not a square
power modulo eleven.

## 4. At five and twenty-five

Use the notation of [L5](LyFive.md).
At a single five-cycle $f$, work over $P_f$
of order $5^5$. The quotient of $N^\pm(f)$
by $P_f$ is represented by $L=2.A_6$ and a lift
$j$ of a double on the five letters inverting
$f$. Indeed its centralizer part is $P_f L$
and $j$ centralizes $L$, with $j^2=t$.
The involutions of the inverter coset modulo $P_f$
are $jv$ for $v$ above any of the $45$ doubles
on the spare six letters, with two lifts each.
On $P_f/\langle f\rangle$ each has fixed dimension
two since $v$ is conjugate to $tv$ in $L$ and
$t$ acts negatively. The central line is inverted.
Hence
$$
                     n(5A)=90\cdot125=11250 .
$$

For $x=fb$ of class $5B$ use the group
$S=O_5(C_G(x))$ of L5 §8. Its center is $\langle x,d\rangle$,
its derived group is $\langle d\rangle$ and
$C_G(x)/S=S_3$, with $t$ projecting to a transposition.
Take $s\in H$ the lift of the product of two doubles
inverting $f$ and $b$ separately. Then $s$ is an
involution commuting with $t$. On the $S_3$ quotient
its action is inner by $1$ or the image of $t$.
Indeed all automorphisms of $S_3$ come from the
permutation action on its transpositions. Thus
$N^\pm(x)/S$ has four inverting involutions, one
central and three conjugate, with $s,ts$ giving
representatives of their two types.

Either of these representatives $y$ inverts the
group $\langle f,b\rangle$ of order $25$ in $S$.
This group meets the center in $\langle x\rangle$
since $t$ fixes $f,b$ and inverts $d$. On
$S/Z(S)$ one eigenvalue of $y$ is therefore $-1$.
The determinant on that plane is its action on $S'$
by the alternating commutator. If the sign on $d$
is $\epsilon$, the second eigenvalue is
$-\epsilon$. Thus the fixed subgroup in $S$ has
order five in both cases. Formula (2) yields
$$
                      n(5B)=4\cdot125=500 .
$$

For class $25A$ the centralizer is the cyclic
group itself and the element is conjugate to its
inverse by L5. Therefore all twenty-five elements
of the inversion coset are involutions, by (2).

## 5. At fifteen

For $15A,B$ take $g=fr$ with $f$ single at five,
$r$ respectively a single or double triple on the
six spare letters. The centralizer of $g$ equals
$C_{P_f}(r)\rtimes C_L(r)$ from the decomposition
$C_G(f)=P_f\rtimes L$. Use the same $j$ as at $5A$.
The group $U=C_{P_f}(r)$ is normal in $N^\pm(g)$
since an inverter preserves $P_f$ and the line of
$r$. Modulo $U$ the entire coset of inverters is
represented by $jv$ with $v\in L$ inverting $r$.
Indeed such an element gives one inverter, and
multiplication by $C_L(r)$ gives all of them modulo $U$.
As at five $v$ must lift a double for $jv$ to be
an involution. There are nine such doubles in
each case. For a single triple choose one flip
among its letters and one on the spare three.
For two triples take one flip in each, since
interchanging the triples reversingly takes three
flips. Both lifts work.

At $15A$ the group $U$ has order $125$ and is
extraspecial, the fixed plane being nondegenerate
in the symplectic space of L5. Each lifted inverter
acts on the plane with determinant $-1$ since
it inverts the center $\langle f\rangle$.
It therefore has five fixed points in $U$.
At $15B$ we have just $U=\langle f\rangle$.
This proves
$$
                  n(15A)=18\cdot25=450,\qquad
                  n(15B)=18\cdot5=90 .
$$

At $15C$ write $g=xr$ with $x$ of class $5B$
as in §4 and $r$ of order three in its centralizer.
By L5 §8 and LyClasses §4,
$C_G(g)=\langle r\rangle\times\langle x,d\rangle$
has order $75$. The class is rational, so an
involutory inverter $s$ exists by its odd centralizer.
It inverts $r$ and $x$. The action of $r$ on
$S/Z(S)$ is irreducible of order three. Hence
$s$ interchanges its two eigenlines over a splitting
field, and has determinant $-1$ because it is an
involution. This inverts $d$ by the commutator
pairing. We conclude $n(15C)=75$, completing the list.

For an arithmetic check, with $h=11!$ the counts give
$$
     \frac1h+\sum_{\text{the 42 classes}}\frac{n(g)}{|C_G(g)|}
        =\frac{51765179004000000}{h^2}-10.
$$
This is an identity of rationals obtained by addition
alone. The displayed integer is not assumed to be the
order of the group in deriving any of the counts.
