# A common simple fixed group of order sixty

## 1. Claim

Use the hypotheses of [Crossings §1](Crossings.md) with
the additional condition that every $R_a$ has rank at
least two. Assume a common literal index **1 or 6**.
Then existence of a large crossing implies existence of a
generating large crossing. In particular actual standard
components on either input have centralizer of rank one,
by the same argument as Crossings §5. In that application
one must arrange the rank assumption on $R_a$. If a
centralizer $C_i$ has rank at least two, take a Sylow
2-subgroup containing $a$. It has a central involution
independent of $a$ or else $a$ itself is central there.
In either case $C_{C_i}(a)$ has rank at least two.

The proof uses a central-extension calculation on the
Sylow groups. It also gives independent 2-centre tests on
indices 0 and 3. All group calculations below take place
on the signed image of [Signed §1](Signed.md).

## 2. Two local numerical inputs

Assume there is no generating crossing. Write $V$ for a
four of automorphisms allowed as a residual case in Signed §4.
Let $t$ be a nonidentity **inner** member of $V$, identifying
inner automorphisms with $S$. Call its class $P$ and the
other class $B$. On index 1 there is only one inner member
of $V$, and on 6 every member is inner. The following hold.
$$
 \begin{gathered}
 D=D(t)\text{ is simple of order }60,\qquad
 C_S(V)=D\times(V\cap S),\\
 C_{\operatorname{Aut}(S)}(V)\ \text{normalizes }D,\qquad
 C_{\operatorname{Aut}(S)}(V)\cap C_{\operatorname{Aut}(S)}(D)=V.
                                                               \tag{1}
 \end{gathered}
$$
All involutions of class $B$ in $C_S(t)$ are exactly
the 15 involutions of $D$. For any such $d$, $td$ belongs
to $P$. These statements require the given four only on
the particular quotient being tested.

Here are the checks in [exceptions.py](exceptions.py),
with [output](exceptions.txt). The group $D$ is obtained
as in Signed §2. For every nonidentity member its normal
closure in $D$ equals $D$ by the orbit and subgroup checks.
The complementary involutions and product classes are
checked by comparing the whole centralizer with the
class lists. At index 1, Signed §4 gives
$C_S(V)$ of order 120 containing $D$ and $t$, giving the
displayed product. At index 6 the centralizer of $D$
inside $C_S(t)$ is a central four, necessarily $V$ by the
two singleton orbits of Signed §4. Order 240 gives the
product. Now $D$ is the terminal derived group of $C_S(V)$
and is preserved by the automorphisms fixing $V$.
On 1, any outer automorphism centralizing $V,D$ differs
from an outer member of $V$ by an element of $\langle t\rangle$.
On 6 the list of possible outer automorphisms fixing $t$
in Signed §3, over **all** parameters in $C_S(t)$, has no
element fixing the generators of $D$. Thus (1) follows.

**2-centre test.** At indices $0,1,3,6$, if every involution
of $S$ has some involution lift to a perfect central cover
$M$, then $Z(M)$ has odd order. On rows 0 and 3 the hypothesis
always holds by the one involution class and the quaternion
in [Signed §2](Signed.md).

Here is the binary computation and its proof. If the centre
is even, take a quotient of it of order two and factor $M$
by the kernel. The new perfect group is a central extension
by $\mathbf F_2$, still with involution lifts. In this
extension **both** lifts of each involution are involutions.
For a Sylow 2-subgroup $P_0$ of $S$ choose representatives
$s_g$ for $g\in P_0$ with $s_1=1$. The correction in
$s_gs_h=s_{gh}\omega(g,h)$ is a normalized binary
2-cocycle with $\omega(g,g)=0$ for every involution.

The computation finds $P_0$ by starting in an involution
centralizer of odd index and adjoining elements normalizing
the current group and squaring into it until the full
two-part is achieved. Normalizer growth in a Sylow group
guarantees these steps. Take a generating list $X$,
$n=|P_0|$, $d=|X|$. Use $d(n-1)$ variables
$c_{g,x}=\omega(g,x)$ for $g\ne1,\ x\in X$, putting
$c_{1,x}=0$. By associativity
$$
 \omega(g,hx)=\omega(g,h)+c_{gh,x}+c_{h,x}.                   \tag{2}
$$
Starting at $\omega(g,1)=0$ and fixing the first reached
positive word for each $h$ therefore expresses the full
table in these variables. Impose (2) for all $g,h\ne1$
and all $x\in X$, as well as the involution conditions.
The identities at $h=1$ hold by using the single-letter
words. The possible cocycles inject into this solution
space.

Further impose the following necessary fusion conditions.
For each involution class occurring in $P_0$ take $y$
there with largest centralizer in $P_0$. For every $t$
in that class in $P_0$ take a transporter to $y$ and
postcompose by representatives of the left action of
$C_{P_0}(y)$ on $C_S(y)$. Let $\rho$ be each of the
resulting conjugations and take
$$
                  Q=C_{P_0}(t)\cap \rho^{-1}(P_0).
$$
For each such operation there must exist a function
$\ell:Q\to\mathbf F_2$ vanishing at 1 with
$$
 \omega(a,b)+\omega(\rho(a),\rho(b))
                     =\ell(a)+\ell(b)+\ell(ab)
                         \qquad(a,b\in Q).                    \tag{3}
$$
Indeed lift the conjugator and compare representatives,
the discrepancy being central. Eliminate the $\ell$ variables
separately for each conjugation by binary row reduction,
retaining the resulting conditions on the $c$'s. It is
irrelevant whether these conjugations generate all fusion.

| Index | $n$ | $d$ | After (2) and involution conditions | After (3) | Coboundary dimension |
| --- | --- | --- | --- | --- | --- |
| 0 | 16 | 2 | 14 | 13 | 13 |
| 1 | 64 | 3 | 60 | 60 | 60 |
| 3 | 128 | 3 | 125 | 124 | 124 |
| 6 | 128 | 3 | 126 | 124 | 124 |

For the last column take the rank of the linear forms
$\lambda(g)+\lambda(x)+\lambda(gx)$ in the $n-1$
variables $\lambda(g)$ with $\lambda(1)=0$. Their image
satisfies all the conditions because the split extension
realizes them by changing representatives. Equality of
dimensions proves that changing representatives makes
every $c$ zero, hence all of $\omega$ zero by (2). This
splits the extension on the Sylow group. Transfer from
the perfect group to this Sylow preimage and then its
direct central factor of order two is nontrivial on that
factor, since the index is odd. This contradiction proves
the test.

## 3. A pair of commuting fours

Take a large crossing $a,b,F$. There is a four $U$
through $b$ in $R_b$ centralizing $F$. To see this let
$T$ be an $F$-invariant Sylow 2-subgroup of $R_b$ and
put $T_0=C_T(F)$. Such a Sylow group exists by parity.
For every $f\in F^\#$,
$$
                          C_T(f)=T_0.
$$
In fact any member of $C_T(f)$ normalizes $R_f$, so
its commutators with $F\le R_f$ belong to $R_f\cap T=1$.
If $T=T_0$, use the rank hypothesis. Otherwise the
nontrivial 2-group $N_T(T_0)/T_0$ has a nonidentity coset
$xT_0$ fixed by $F$. The map $v\mapsto x^{-1}x^v$
is then a homomorphism $F\to T_0$ with trivial kernel
by the displayed equality. Thus $T_0$ has rank at least
two in either case and contains $b$ centrally, giving $U$.

Choose $f\in F^\#$ inducing an inner involution $t$ on
$S_b$ by (1). The crossing $b,f,U$ is also large, with
$V'=\alpha_f(U)$ one of the residual fours. Write
$V=\alpha_b(F)$ and $D_b,D_f$ for the groups of order
sixty given by (1) on these two quotients.

## 4. The common subgroup

Take
$$
                       A=C_{K_b}(FU)^{(\infty)} .
$$
It maps onto $D_b$ under $\alpha_b$. Indeed $U\le R_b$
acts trivially on $M_b$, and the action of $F$ on the
preimage of $D_b$ in $M_b$ has central displacement,
hence fixes its terminal derived subgroup pointwise.
This perfect group maps onto $D_b$. Lifting through
the odd kernel of $K_b$ works for the whole 2-group
$FU$ by parity. Conversely the image of $A$ is in
the perfect residual of $C_{S_b}(V)$, namely $D_b$.

As $A$ centralizes $U$, its image under $\alpha_f$
is perfect in $C_{\operatorname{Aut}(S_f)}(V')$,
hence in $D_f$ by the outer bound and (1).
For any nontrivial such image the map is onto $D_f$.
Indeed the kernel of $\alpha_b$ on $A$ is soluble:
it is odd-by-central-abelian by the cover and Part I.
Every proper quotient of $A$ by a normal subgroup
mapping onto $D_b$ is therefore soluble, hence
trivial by perfectness. A nontrivial image has order
at least 60 and equality identifies the two kernels.

If $\alpha_f(A)=1$, then $A\le R_f$, so its kernel
on $S_b$ is odd by odd intersection. Lift any involution
of $D_b$ to an involution $d\in A$. Now
$\langle f,d\rangle\le C_{R_f}(b)$ gives a generating
crossing since the image of $d$ has class $B$, excluded
from every residual four. Thus the nontrivial case holds.
The common kernel of $A$ on the two simple groups is
odd because $R_b\cap R_f$ is odd. In particular $A$
contains an involution $d$ inducing the complementary
class $B$ on **both** quotients. The same argument gives
an involution preimage in $A$ of every involution of $D_b$.

## 5. Lifting the other class and changing the crossing

Choose $x\in K_b$ mapping to $t$ and centralizing $f$
and $U$. First choose the lift on $M_b$, where $f$
acts by $t$ and $U$ acts trivially. Every such lift
is fixed. Then lift by odd fibres. The automorphism
$\alpha_f(x)$ centralizes $V'$ and thus normalizes $D_f$.
In $M_b$ this $x$ commutes with the image of $A$ by
perfectness and central displacement. Hence
$$
        [x,A]\le O_{2'}(K_b)\cap H_f.
$$
The image of this last odd group on $S_f$ is normalized
by $D_f$, so it intersects $D_f$ trivially by simplicity.
Consequently $\alpha_f(x)$ centralizes $D_f$, whence
$\alpha_f(x)\in V'$ by (1). Now $x^2\in R_f\cap R_b$,
so an odd power of $x$ is an involution lifting $t$.
Both classes have involution lifts to $M_b$ by §4
and conjugacy. The 2-centre test gives
$$
                    \ker(\alpha_b|_{K_b})\text{ odd}.          \tag{4}
$$

Write $\delta=\alpha_b(d)\in D_b$. On $S_b$ the product
$t\delta$ is conjugate to $t$. Choose $g\in K_b$ with
$\alpha_b(f^g)=t\delta$. For the inverse transport we have
$$
                  \alpha_b(f^{g^{-1}})=t\delta',
$$
where $\delta'$ is the conjugate of $\delta$ by the
inverse transporter and commutes with $t$.
Being in class $B$, it lies in $D_b$ by §2. Take an
involution $d'\in A$ above it. The two involutions
$f^{g^{-1}}$ and $fd'$ differ by an element of the odd
group in (4), since their ratio lies in $K_b$.
By Sylow conjugacy above this odd group one may adjust
$g$ by the kernel so that $f^{g^{-1}}=fd'$. This keeps
the prescribed image of $f^g$. Thus $F^g$ centralizes $f$.

Finally $f^g$ and $fd$ also differ by a member of (4),
now in $H_f$. They are conjugate by a member of its
intersection with $H_f$, again by Sylow conjugacy.
It follows that $\alpha_f(f^g)$ belongs to class $B$
on $S_f$. Hence $f^g,f$ are unmatched, and the crossing
$f^g,f,F^g$ generates by Signed §4. This contradiction
proves the claim.

All enlargements and transports above use bounded choices
in the given tables. In (2)–(3) the largest matrix width
on the four inputs is 381 plus at most 127 temporary
coordinates, and the numbers of equations per transport
are bounded by $128^2$. The transports are taken from
fixed finite conjugacy and centralizer lists. Row
reduction is pivoting and addition of binary vectors
with these fixed bounds. The rank comparison, the
application of transfer at odd index and the subgroup
arguments therefore use only bounded recurrences
as in [I.1](../../OddOrder/01-arithmetic.tex), together
with the indicated Part I and Signed inputs.
