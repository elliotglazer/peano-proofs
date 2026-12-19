# The wreathed Gram calculation, including the boundary at four

Use [w-fourier.md](w-fourier.md). We determine all the integer vectors $\Delta_{ij},D_i,V_o,W_s$ there. The group order calculation will exclude the second configuration below. The labels $a_i,b_i,c_j,p,r_o$ in this note are **signed coordinate vectors of different global irreducibles**. The letter $e$ here denotes the principal coordinate, and $a_0=e$. Write $o_i$ for the repeated orbit of $(i,i,-2i)$, $i\ne0$. Write $o$ for a free orbit when labeling $r_o$.

## 1. The result

In both configurations one has
$$
               \Delta_{ij}=a_i-b_i+c_j,\qquad
               D_0=e-a_M+p,\qquad D_M=b_0-b_M+p.
\tag{1}
$$
Define the following template vectors:
$$
 \begin{aligned}
    U_0&=e+b_0+2p,\\
    U_{o_i}&=a_i+b_i\qquad(i\ne0),\\
    U_o&=r_o\qquad(o\text{ free}),\\
    T_s&=[s=0](b_0+p)
        +\sum_{i\ne0}\bigl([s=-i](a_i+b_i)+[s=2i]b_i\bigr)
          +[s\text{ odd}]c_s+\sum_{o\text{ free}}m_s(o)r_o .
 \end{aligned}
\tag{2}
$$
In the first configuration the actual vectors are
$$
                 V_o=U_o-U_0,\qquad W_s=T_s-T_0 .
\tag{3}
$$
In the second, adjoin one extra signed coordinate $r_*$ and apply the orthogonal reflection
$$
           \mathcal R(v)=v-\tfrac12(v\cdot u)u,\qquad
                    u=a_M+b_M+p+r_*
\tag{4}
$$
to the right sides of (3). This fixes all of (1). The reflection is a description of an integer alternative for these vectors, without any assumption that a reflected basis consists of characters.

## 2. The three-term vectors

The local Gram products in (1) of [w-fourier.md](w-fourier.md) give
$$
 \Delta_{ij}\cdot\Delta_{kl}=2[i=k]+[j=l],\qquad
 D_i\cdot\Delta_{kj}=[i=k]-[i'=k].
$$
All $\Delta,D$ have squared norm three. Their principal entries are read from the local principal coefficients by reciprocity. The $\Delta_{0j}$ have principal entry one, and after removing that entry their two remaining signed positions meet pairwise in one matching position. For $M\ge4$ these supports form a star. Indeed at least four distinct two-element sets meeting pairwise in one place must share one place. For $M=2$ the two supports already have one common position. Thus $\Delta_{0j}=e-b_0+c_j$. In particular the signed degrees of $b_0,c_j$ are $X,X-1$ respectively by vanishing at one.

For $i\ne0$ the coefficient $v$ of $\Delta_{ij}$ at $b_0$ forces its coefficient at $c_l$ to be $v+[l=j]$. Unless $m=4$ the squared norm forces $v=0$. When $v=0$, the common difference $\Delta_{ij}-c_j$ is a sum of two signed positions, independent of $j$ by the local identity. For different $i$ their supports are disjoint. Indeed they are orthogonal, and coincident two-element supports with opposite sign at just one place would contradict equality of their signed degrees $1-X$.

For $m=4$ there is the additional possibility $v=-1$. It gives
$$
                 \Delta_{ij}=-b_0-c_l+E_i,\qquad
                         \{j,l\}=\{1,3\}
$$
for a single further signed position $E_i$ independent of $j$. At most one index can do this. Two would need opposite signs at the same extra position by the inner products, whereas both extra signed degrees are $2X-1\ne0$. Complex conjugation preserves the common signed $b_0$ and interchanges the $c_j$. Hence such a unique index would be $i=M=2$. The other two ordinary pairs avoid the position $E_M$ by orthogonality.

We exclude this last arrangement directly. In $D_0$ the coefficient at $b_0$ equals both coefficients at the $c_j$ by its principal entry and the pairings with $\Delta_{0j}$. This common coefficient vanishes by the norm. Thus $D_0=e-E_M+T$ for another signed position $T$. This position cannot be in either remaining pair by orthogonality against their $\Delta$ vectors. In $V_{o_M}$ the principal entry is $-1$. Orthogonality to the $\Delta$ vectors forces the coefficients at $c_j,b_0,E_M$ to be $c,c-1,2c-1$ respectively. Since $V_{o_M}\cdot D_0=-4$ by [w-fourier.md (12)](w-fourier.md), the coefficient at $T$ is $2c-4$. Each of the two remaining pairs has coefficient difference of absolute value $|c|$. The squared norm is therefore at least
$$
                1+2c^2+(c-1)^2+(2c-1)^2+(2c-4)^2+2|c|>8 .
$$
For $c=1$ the lower bound is ten, for $c\le0$ the term $(2c-4)^2$ suffices, and for $c\ge2$ the first two terms suffice. This contradicts [w-fourier.md (11)](w-fourier.md).

We now have $\Delta_{ij}=a_i-b_i+c_j$ in all cases, with the orientation of each pair $i\ne0$ still free to change from $(a_i,b_i)$ to $(-b_i,-a_i)$. In any $D_i$ the coefficients at the $c_j$ are all equal. A nonzero common coefficient would require at least $M+(m-2)>3$ positions, counting one in each pair away from $i,i'$. Hence it is zero. Then $D_i$ uses one position of each of the pairs $i,i'$ with the required difference, and one further position. The latter is outside all pairs since a zero difference at a pair requires both positions or neither. Also
$$
                      D_i-D_{i'}=\Delta_{ij}-\Delta_{i'j}.
$$
For $i=0$ orient the pair at $M$ to give (1), choosing the remaining signed position as $p$. For other pairs orient so that
$$
                        D_i=a_i+b_{i'}-p_i,\qquad
                        D_{i'}=a_{i'}+b_i-p_i
\tag{5}
$$
with $p_i=p_{i'}$ a further signed position. These positions, one per unordered pair, and $p$ are disjoint by orthogonality of the vectors for different pairs.

## 3. The Fourier positions

For any $V_o$ the principal entry is $-1$. Orthogonality to all the $\Delta$ gives a common coefficient $c$ at the $c_j$ and coefficient at $b_i$ equal to that at $a_i$ plus $c$. Set $x$ equal to its coefficient at $a_M$ and $r=-V_o\cdot D_0$, equal to four at $o_M$ and three otherwise. Then the coefficient at $p$ is $x+1-r$. Consequently
$$
 \|V_o\|^2\ge
    1+(c-1)^2+M c^2+x^2+(x+c)^2+(x+1-r)^2+(m-2)|c|.
\tag{6}
$$
This forces $c=0$ even at $m=4$. Indeed for $|c|\ge2$ the first and third terms exceed eight. For $c=-1$ the first three terms and the last total at least nine. For $c=1$ their total is at least five and the three terms in $x$ total at least five for $r\in\{3,4\}$ by completing the square or testing $x=0,1$ and the two outer ranges.

At $o_M$ the norm eight now forces $x=1$ and gives $V_{o_M}=a_M+b_M-U_0$. Every other nonzero orbit has one of two initial parts, with the indicated residual squared norms.

| type | initial part | free | repeated |
|---|---|---:|---:|
| I | $-e-b_0-2p$ | 1 | 2 |
| II | $-e-b_0+a_M+b_M-p$ | 2 | 3 |

This follows from (6) with $c=0$, by $x=0,1$ respectively. All residual parts are supported outside the initial positions, have zero coefficients at the $c_j$ and use both positions of each remaining pair with equal coefficients if they use either one. The inner product of two different $V_o$ is six. Two free orbits of different types would need residual inner product two with squared norms one and two, impossible. Thus all free orbits have one type.

For type I the residual vectors at free orbits are distinct signed positions $r_o$. At $f_i$ this position equals $p_i$ by (5) and [w-fourier.md (12)](w-fourier.md). A repeated orbit other than $o_M$ cannot have type II because the needed residual inner product two with a free orbit would exceed the available norm. It therefore has type I, with residual part perpendicular to the free positions. Pairing with (5) now forces this part to be $a_i+b_i$ or $a_{i'}+b_{i'}$ at $o_i$. Indeed the required pairing is one, and $p_i$ already belongs to a free position. The two corresponding repeated orbits use different pairs by orthogonality of the residual parts. If necessary interchange the names of the two pairs within $\{i,i'\}$. In doing so we may also interchange the names of $D_i,D_{i'}$ and the first indices $i,i'$ on the $\Delta$ vectors. All formulas depending on $2i$ or the parity of $i$ are unchanged, and these are the only uses of the labels from now on. This proves (3) for $V$ in type I.

For type II and $m\ge8$ the free residual parts have squared norm two and pairwise inner product one. There are at least seven of them, so by the same support argument as in §2 they have the form $r_*+r_o$ with a common signed position and distinct further signed positions. None can contain a remaining pair, since that pair would take both positions and could not meet another support in just one place. Equation (5) again forces $p_i=r_{f_i}$, since the pairing is $-1$ at exactly that free orbit. A repeated orbit other than $o_M$ cannot have type I. Its residual part would have squared norm two and inner product two with every free residual part, which would force them all equal. Its type II residual vector has squared norm three and inner product one with every $r_*+r_o$. Thus its coefficient at $r_*$ is one and its coefficients at all $r_o$ vanish, by the number of free positions. Pairing with (5) and relabeling as before gives the remaining two positions $a_i+b_i$.

For type II and $m=4$ there is exactly one free orbit, the permutations of $(0,1,3)$. Its residual part cannot be one of the pairs at $1,3$ because complex conjugation fixes that orbit and interchanges the two pair supports by the $\Delta$ identities. Thus (5) forces the part to be $p_1+r_*$ with a further signed position. A type I repeated part of norm squared two would have to equal $p_1+r_*$, contradicting its pairing $+1$ with $D_1$. For the type II repeated parts of squared norm three, the two coefficients at $p_1,r_*$ sum to one, so exactly one is one and the other is zero. A coefficient one at $p_1$ would require a total of two at the two pair positions used by $D_1$, impossible with the remaining norm and equal coefficients on the two members of each pair. Thus the coefficient at $r_*$ is one. The other two positions are determined as before. In either size range this is precisely the reflection (4) on the $V$ vectors, since $u\cdot(U_o-U_0)=-2$ away from $o_M$ and zero there.

## 4. The central correction vectors

We verify the $W_s$ formula. The template $T_s$ has squared norm $M+2$, and $T_s\cdot T_l=1$ for $s\ne l$. For the latter equation the unique common coordinate is determined by the triple $(-s,-l,s+l)$, using a $b_i$ at a repeated triple and $r_o$ otherwise. For the norms, the numbers of free triples containing $-s$ are respectively $M-1,M-1,M-2$ for $s=0$, odd $s$, and nonzero even $s$. This follows by counting unordered pairs summing to $s$ with distinct entries and excluding those containing $-s$. The other coordinates in (2) supply respectively three, three and four. Hence the differences $T_s-T_0$ have the Gram products of $W_s$.

Their pairings with the template $V_o$ are those in [w-fourier.md (11)](w-fourier.md), since $T_s\cdot U_o=m_s(o)$ and $T_s\cdot U_0=3[s=0]$. Their pairings with the $\Delta_{ij}$ also agree, since $T_s\cdot\Delta_{ij}=-[s=2i]+[s=j]$. Relabeling within $\{i,i'\}$ in §3 does not change this last test.

In fact $T_s-T_0$ lies in the span of the template $V_o$ and $\Delta_{ij}$. To see this, a vector perpendicular to all those vectors has coordinates for some $A,C,P$ given by
$$
 \begin{array}{c|rrrrrrr}
           &e&b_0&c_j&p&a_i\ (i\ne0)&b_i\ (i\ne0)&r_o\\\hline
           &A&A+C&C&P&A+P&A+P+C&2A+2P+C .
 \end{array}
$$
All additional coordinates are immaterial. Its inner product with each $T_s$ is $m(A+P)+(M+1)C$ by the preceding counts. This proves the span assertion. Consequently the actual $W_s$ have the stated projection on that span and the same squared norm, leaving no perpendicular part. The same reasoning applies after the common orthogonal reflection (4), proving (3)–(4) completely.

## 5. The degree congruences and involution values

In the first configuration the signed values at $z$ are
$$
 \begin{array}{c|rrrrrr}
           & e& b_0 & p & a_i\ (i\ne0)& b_i\ (i\ne0)& c_j\\\hline
 z &1&h&h+1&1+(h+1)(-1)^i& h+(h+1)(-1)^i&-(h-1).
 \end{array}
\tag{7}
$$
At $r_o$ for the triple $(i,j,l)$ the value is $(h+1)((-1)^i+(-1)^j+(-1)^l)$. Indeed the regularized values of [w-fourier.md (9)](w-fourier.md) at nonzero $b$ are the vector
$$
                  U_0+\sum_{o\ne0} U_o\sum_{(i,j,l)\in o}\mu_{ij}(b).
$$
At $z=(M,M)$ add $(h-1)\sum_s(-1)^s T_s$ by (13) there. This gives (7). In the second configuration apply (4). The value of the inner product of the first value vector with $u$ is $4(h+1)$, so the changed values at $a_M,b_M,p,r_*$ are $-h,-1,-(h+1),-2(h+1)$.

In particular the signed degree $X$ of $b_0$ is odd. In the second configuration the signed degree $A$ at $a_M$ is odd too and
$$
                         X\equiv 3h-2,\qquad A\equiv 2-3h\pmod {m^2}.
\tag{8}
$$
Indeed the regularized value at every nonzero $b$ is one at $b_0$ and minus one at $a_M$ in the second configuration, since their Fourier difference coefficients are respectively $-1,+1$ at all nonzero orbits. The coordinates of $W_s$ for $s\ne0$ at these two positions are $-1,+1$ by (2)–(4). Apply [w-fourier.md (10)](w-fourier.md) to get (8).

All support arguments above use integer vectors on the ordinary list, with norms bounded explicitly by the formulas. The only separate boundary here is $m=4$. The two alternatives will be resolved by [the degree argument](wc-degrees.md).
