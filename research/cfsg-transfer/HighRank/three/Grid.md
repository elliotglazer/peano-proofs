# Two independent dihedral quotients at three

Let $G$ be finite nonabelian simple, $H$ strongly 3-embedded, and suppose there is a surjection
$$
                       \pi:H\longrightarrow S_3\times S_3.
$$
Label the ordinary irreducibles of $S_3$ by $\lambda_0=1$, $\lambda_1$ the sign and $\lambda_2$ the degree-two row, and put $\epsilon_0=\epsilon_1=-1$, $\epsilon_2=1$. Write
$$
             f=\lambda_2-\lambda_1-\lambda_0,
              \qquad \rho_{ij}=\lambda_i\otimes\lambda_j.
$$
The function $f$ is $-3$ on the nonidentity rotations, zero elsewhere. Let $\mathcal S$ be the set in $H$ whose image has a nonidentity rotation in at least one coordinate.

**Grid theorem.** There are nine signed ordinary irreducibles $X_{ij}$ of $G$, distinct up to sign, with $X_{00}=1$ and
$$
                     X_{ij}|_{\mathcal S}=\rho_{ij}\circ\pi .
                                                                         \tag{1}
$$
Their signed degrees have the form
$$
                 \begin{pmatrix}
                    1 & a & a+1\\
                    b & c & b+c\\
                    b+1 & a+c & 1+a+b+c
                 \end{pmatrix},
                  \qquad a,b,c\equiv1\pmod3.                        \tag{2}
$$
Each entry other than $1$ has absolute value greater than one. No involution class of $G$ can have the following two properties simultaneously.
* In $H$ the class projects only to the identity or to a pair of reflections.
* Some member projects to a pair of reflections.

All character operations below use [Volume I, Chapter 3](../../OddOrder/03-characters.tex). We require neither a condition on the kernel of $\pi$ nor any hypothesis on the Sylow subgroups apart from strong embedding.

## 1. The inner products and two class averages

Write a superscript $G$ for inflation to $H$ followed by induction and form the six virtual characters
$$
          L_j=\epsilon_j(f\otimes\lambda_j)^G,\qquad
          M_i=\epsilon_i(\lambda_i\otimes f)^G .
$$
Their local supports have trivial intersections outside $H$ by strong embedding. Indeed all support elements have order divisible by three. Thus induction preserves all these inner products, and on $H$ the induced functions have their indicated local values. Every column has norm squared three and degree zero. Within either family distinct columns are orthogonal, and
$$
         (L_j,M_i)=1,\qquad \sum_j L_j=\sum_i M_i=(f\otimes f)^G .
                                                                         \tag{3}
$$
The only occurrences of the principal character are with coefficient $+1$ in $L_0,M_0$. Every support in the irreducible basis consists of three distinct members with coefficients $\pm1$. Two columns of opposite families meet in exactly one irreducible, with the same sign there. Otherwise they would have to use the same three irreducibles, whose positive degrees determine the signs up to an overall sign since the largest is the sum of the other two. That is incompatible with inner product one.

Fix a conjugacy class $\mathcal I$ of involutions in $G$. Let $u,v,w$ count the cosets $Hg$ such that $g y g^{-1}$ is in $H$, for fixed $y\in\mathcal I$, and projects respectively to
$$
           (\text{reflection},1),\quad (1,\text{reflection}),\quad
                         (\text{reflection},\text{reflection}).
$$
They are independent of the representative. Let $m=[G:H]$ and let $\mathcal A(L)$ be the average of $L(xy)$ on independent uniform $x,y\in\mathcal I$. We have
$$
       \big(\mathcal A(L_0),\mathcal A(L_1),\mathcal A(L_2)\big)
                 =\frac{2}{m}\big((u+w)^2,(u-w)^2,-2u^2\big).      \tag{4}
$$
For $M$ interchange $u,v$. In particular $u+w,v+w$ are both positive by [Dihedral](Dihedral.md).

For the calculation, an involution pair whose product contributes at a given coset must both belong to the subgroup there, by normalizing the three-part of their product and strong embedding. The first images must both be reflections. For each of the three indicated types the images are uniform on a full conjugacy class by surjectivity. Conditional on the types, the two coordinates are independent. The product of two uniform reflections is a uniform rotation with $f$-average $-2$. In the second coordinate, the sign is the product of the signs, and the degree-two character has average zero unless both images are trivial, when it is two. The probabilities of the three types at each coset are $u/m,v/m,w/m$ by double counting. Summing over the $m$ cosets gives (4).

If $L$ is any of the six virtual characters, let its three terms have signed degrees $r,s,t$ summing to zero and corresponding normalized traces on $\mathcal I$ equal to $\alpha,\beta,\gamma$. Normalization divides a signed trace by its signed degree. Then $r\alpha+s\beta+t\gamma=0$ because every column vanishes on involutions. Taking ordinary class averages as in Dihedral gives
$$
                \mathcal A(L)=-\frac{rs}{t}(\alpha-\beta)^2.         \tag{5}
$$
Thus a nonzero average is positive for two positive terms and negative for two negative terms. A zero average forces all three normalized traces equal. All three traces are rational since the class consists of involutions.

## 2. Orthogonal columns have disjoint supports

Write $L_0=1+U-V$ for irreducibles with $U(1)=d$, $V(1)=d+1$, $d>1$. Suppose $L_j$ for $j=1$ or $2$ meets $L_0$. Orthogonality gives an overlap of two terms, necessarily $U,V$, with the same signs as each other in $L_j$. Its third member has degree $2d+1$. Its average is nonzero by (4)–(5) since the normalized traces of $U,V$ differ. In fact the ratio of its absolute average to that of $L_0$ is exactly $1/(2d+1)$ by (5) evaluated on those two members. At $j=2$ this would be twice the square of a nonzero rational by (4), impossible since $2d+1$ is odd. Thus $j=1$, $2d+1$ is an integer square, and $L_1=U+V-T$ with $T(1)=2d+1$ by positivity.

Now $M_0$ meets $L_0$ only at $1$, so it contains $T$ with negative sign in order to meet $L_1$. Hence $M_0=1+W-T$ with $W(1)=2d$. Using (5), the ratio of the averages of $L_0,M_0$ is the ratio of $d(d+1)$ and $2d(2d+1)$ up to a nonzero rational square. The ratio itself is a rational square by (4). Since $2d+1$ is a square, $2(d+1)$ is also a square. The two positive integers $2d+1,2d+2$ cannot both be squares. This excludes the overlap, and the same argument applies to $M_0$.

Finally if $L_1,L_2$ overlap, their signs agree on one common member $B$ and disagree on the other. The coefficient of $B$ in the sum in (3) is $\pm2$ since $L_0$ is disjoint from both. Hence $B$ occurs in two $M$ columns, necessarily $M_1,M_2$ because $M_0$ is disjoint from both. The member with disagreeing signs cannot occur in any $M_i$ since opposite families meet with agreeing sign. Therefore $M_0$ meets $L_1,L_2$ at their separate members. These members have signed degrees summing to $-1$ since $M_0$ has degree zero and its remaining term is $1$. But $L_1+L_2$ then has degree $\pm 2B(1)-1\ne0$, impossible. This also proves disjointness in the $M$ family by symmetry.

## 3. Multiplication forces all nine local values

Let $e_{ij}$ be the signed irreducible at the intersection of $L_j$ and $M_i$, with the sign in those columns. We have nine distinct irreducibles up to sign by §2. Thus
$$
       L_j=\sum_i e_{ij},\qquad M_i=\sum_j e_{ij},\qquad e_{00}=1 .
$$
Complete this to a signed orthonormal irreducible basis and consider the operator $N$ of pointwise multiplication by $L_0$. The matrix is integral and symmetric since $L_0$ is real. It satisfies $N^2=3N$, because $L_0$ is three times the indicator of the translates of the set with nonidentity rotation in the first coordinate. Directly from the local products and the trivial intersections,
$$
                       NL_j=3L_j,\qquad NM_i=\sum_j L_j.             \tag{6}
$$
Indeed on the support of $L_0$ one has $\epsilon_i\lambda_i=-1$ in the first coordinate and the right-hand function in the second identity is $(f\otimes f)^G$.

For the row of $e_{ij}$, if the diagonal entry is $h$ then the sum of squares of the off-diagonal entries equals $h(3-h)$. The value zero for $h$ contradicts (6). The value three would make $N e_{ij}=3e_{ij}$, impossible by evaluating at the identity. Thus there are exactly two off-diagonal nonzero entries, each $\pm1$. If $h=2$, the first equation of (6) requires one entry $+1$ elsewhere in the same column $j$ of the grid, and no entry in a different column of the grid. The second equation then fails on $M_i$ since the entry two cannot be reduced to one. Hence $h=1$, and both entries are $+1$ in the same column by (6). This proves
$$
                          N e_{ij}=L_j .
$$
On the local support of $L_0$ we have $3 e_{ij}=L_j=-3\epsilon_j\lambda_j$, with the last character evaluated in the second coordinate. Since $\lambda_i=-\epsilon_i$ in the first coordinate, $X_{ij}=\epsilon_i\epsilon_j e_{ij}$ has the required local value. Interchanging the coordinates gives (1) on the entire stated set.

All columns vanish on the identity, giving the additive rows and columns of (2). For the congruence, lift a pair of nonidentity rotations and take a power of 3-power order projecting to a pair of nonidentity rotations. On this element $X_{ij}$ has value $\epsilon_i\epsilon_j$ by (1), congruent to $\lambda_i(1)\lambda_j(1)$ modulo three. An integral trace of an operator of 3-power order is congruent to the degree modulo three, also for signed representations. Indeed write the trace as an integral polynomial in a primitive root of order $3^\ell$ and specialize that root to one modulo three, which respects the cyclotomic polynomial since its value at one is three. This proves the congruence.

## 4. A restriction on fusion

Suppose an involution class has $u=v=0$. Then $w>0$ by Dihedral. Equation (4) gives zero averages on $L_2$ and $M_2$, so by (5) all five normalized traces in the last row and column are equal, say $r$. It differs from one by faithfulness of the nonprincipal irreducibles. The additive row and column relations at the involution give
$$
  r_{01}=r+\frac{r-1}{a},\quad r_{10}=r+\frac{r-1}{b},
           \qquad r_{11}=r-\frac{r-1}{c}.
$$
Equation (4) gives equal averages for $L_0,L_1$ and equal averages for $M_0,M_1$. Substituting into (5) and cancelling $(r-1)^2$ gives
$$
                1+\frac1b=\frac1a+\frac1c,\qquad
                1+\frac1a=\frac1b+\frac1c .
$$
Adding forces $c=1$, impossible. This proves the grid theorem.

For the application to [Cyclic](Cyclic.md) and [Quaternion](Quaternion.md), let $Q=O_2(H)$ and take a triple $E$ in $H$ at three. On $\Omega_1 Z(Q)$ choose a nonidentity involution $y$ in a simple binary summand for $E$. Its stabilizer in $E$ has rank at least two since a simultaneous character over $\mathbf F_4$ has kernel of codimension at most one, unchanged on the squared character. Thus $C_G(y)\le H$ by the local containment assumption. All members of its $H$-class map to the identity in $S_3\times S_3$ since $Q$ has trivial image. By §4 some $G$-conjugate $y'$ in $H$ projects to a reflection in exactly one coordinate. Then $3\nmid |C_H(y')|$ since the whole $G$-centralizer belongs to the other conjugate of $H$. Moreover the counts $u,v,w$ for this class are all divisible by $|C_H(y)|_3$, since that Sylow subgroup acts freely on the contributing cosets by strong embedding.

This last conclusion concerns centralizers **in $H$**. In particular the fact that the quotient centralizer of a mixed pair contains a three is insufficient by itself for a contradiction. For example the image of a double transposition under $S_4\to S_3$ is trivial but its centralizer has order eight. To use the restriction one must prove an actual lifting or fusion statement.

## 5. Sanity checks

Every restricted character in (1) refers to elements with a nonidentity rotation in the displayed quotient. The theorem makes no assertion on an element of order divisible by three whose projection is trivial or a pair of reflections. The absolute signs matter in §2. With $L_0=1+U-V$, the ratio of the averages for an overlap at $L_2$ would be negative, and it is the absolute ratio that would have to be twice a rational square. The linearly independent support argument uses the principal coefficient in both families. All calculations involve the finite character tables and exact averages of Volume I.
