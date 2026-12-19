# The elementary quotient of rank five

## 1. The commutators

Use Case II of [SevenOne §§5–7](SevenOne.md).
Thus $H_t/O(H_t)=2\times S_7$ and the red
members among the involutions in $H_t$ are
detected by adding their central coordinate
and permutation sign in the specified splitting.
Every red involution is a nonsquare. Write
$$
 \begin{aligned}
   &P=\langle t,e_0,e_1,V\rangle,\qquad
     V=\langle z_0,z_1\rangle,\quad d=z_0 z_1=[e_0,e_1],\\
   &U_i=\langle V,e_i\rangle,\qquad E_i=\langle t,U_i\rangle,
        \qquad D_i=\langle d,e_i\rangle .
 \end{aligned}
$$
The groups $E_i$ are the two elementary groups
of order sixteen in $P$. They are not
$G$-conjugate. In each the red directions are
$tU_i$. We continue to use multiplicative
notation in the groups and addition in
elementary sections. The parameters $\delta_i$
are those of SevenOne (10).

Recall that $R$ is Sylow in $N_G(P)$, with
$|R|=128$. It fixes $V$ pointwise and is
regular modulo $P$ on $tV$. For $i=0,1$
choose $r_i\in R$ sending $t$ to $tz_i$.
After multiplying by suitable powers of
$e_0,e_1$ its actions on both $E_k$ are
translations as in SevenOne (10).
Indeed the induced operator on $D_k$ modulo
$\langle z_k\rangle$ fixes $d$, so the
unwanted transposition can be removed
independently by the other $e$. In particular,
for $\{i,j\}=\{0,1\}$,
$$
   [t,r_i]=z_i,\quad [e_i,r_i]=1,\quad
            [e_j,r_i]=z_j^{\delta_j}.                         \tag{1}
$$
We can and do take $r_i^2=1$. Its square
centralizes $P$ by (1), lies in $P$ and is
fixed by $r_i$, so belongs to $V$. Its action
on $E_i$ is the central translation by $z_i$.
In $N_G(E_i)/O(C_G(E_i))$ all lifts of this
translation have the same square modulo
$\langle z_i\rangle$, since their differences
are in $E_i$ and the displacement is just this
line. The square modulo the line is therefore
fixed by the three-cycle on $D_i$. As it is
in $V/\langle z_i\rangle$, it vanishes.
Multiplication by $t$ now gives the required
square, preserving (1).

The commutator $[r_0,r_1]$ is in $P$ and
centralizes $P$ by (1). Moreover it is inverted
by each $r_i$ since they are involutions, so
is fixed by them as $Z(P)$ is elementary. Thus
$$
 [r_0,r_1]=z_0^{m_0}z_1^{m_1},\qquad
 Z(R)=V,\qquad
 \bar R=R/V=\langle t,e_0,e_1,r_0,r_1\rangle\simeq C_2^5.
                                                               \tag{2}
$$
Here and below the same generator names denote
vectors when working in this quotient. For the
center use $C_R(t)=P$ and (1). The square
$q:\bar R\to V$ and its polarization, the
commutator $b$, are now completely specified.
In the displayed order of coordinates,
$$
 \begin{aligned}
 q(T,a,b_1,c,h)_0 &=Tc+ab_1+\delta_0 ah+m_0 ch,\\
 q(T,a,b_1,c,h)_1 &=Th+ab_1+\delta_1 b_1c+m_1 ch .
 \end{aligned}                                                  \tag{3}
$$
Both coordinates are binary.

## 2. Regularity

A coset of $V$ in $R$ containing a red involution
$x$ consists entirely of red involutions by the
local color functional at $x$, since $V$ is
nonred. For any such $x$, the bound on the
commutators in (2) gives
$$
      |C_R(x)|\ge32=|H_x|_2 .
$$
Thus equality holds and $P_x=C_R(x)$ is normal
in $R$ and Sylow in $H_x$. As in
[SevenPair §1](SevenPair.md),
$$
             \Theta=N_G(R)/(R C_G(R))
       \quad\text{acts regularly on the red cosets}.          \tag{4}
$$
For transitivity conjugate $x$ to $t$, adjust
in $H_t$ to send $P_x$ to $P$, and adjust in
$N_G(P)$ for $R$. The last adjustment sends
$t$ into $tV$. To check freeness, for an
operation preserving $tV$ adjust by $R$
to fix $t$ and then by $P$ to centralize $P$
using SevenOne (7). This gives an automorphism
of $R$ trivial also on $R/P$, as that quotient
is detected by $[t,-]$ with values in $V$.
It has two-power order by fixing $P$ pointwise
and changing each coset representative only by
a member of $P$. Since $R$ is normal Sylow in
$N_G(R)\cap N_G(P)$, it induces an inner
automorphism of $R$. This proves (4). In
particular $\Theta$ acts faithfully on $\bar R$.
It also acts on $V$ since $V=Z(R)$.

We use the following additional consequences.
The group $C_G(R)$ has Sylow group $V$ as
it lies in $N_G(P)$ and commutes with $R$,
which is Sylow there. Thus a Sylow group of
$N_G(R)$ has order $128|\Theta|_2$.
When the image of an operation belongs to
its Sylow image in $\Theta$, it can be realized
with its full action on $R$ in the Sylow group
itself. Indeed the inverse image of that
Sylow image has a two-group of actions on $R$,
with kernel $C_G(R)$.

## 3. The two operations on the quotient

The subgroup $S_i$ of SevenOne §7 normalizes
$R$ with index two. In $S_i$ choose $f_i$
acting on $E_i$ by (10) of SevenOne with
$v=e_i$, $\lambda=0$. These operations are
in every Sylow group of the action. Write
$\alpha_i$ for its action on $\bar R$.
On $V$ the operation fixes $z_i$ and adds
$\delta_i z_i$ to $z_j$.

Here are all entries of $\alpha_i$ in an
order adapted to the chosen $i$. It fixes
$e_i$, sends $t$ to $t+e_i$, and for four
bits $a,b,c,s$ has the form
$$
 \begin{aligned}
 r_i&\mapsto r_i+a e_i,\qquad r_j\mapsto r_j+b e_i,\\
 e_j&\mapsto e_j+(1+\delta_i)r_i+r_j+c e_i+s t .
 \end{aligned}                                                  \tag{5}
$$
Indeed modulo $E_i$ we read the action by
conjugating on $E_i$ itself, since $C_R(E_i)=E_i$.
The two translations induced by $r_i,r_j$
commute with that of $f_i$. The correction
modulo $V$ for either is thus in $\langle t,e_i\rangle$,
and an added $t$ would give a nonzero square
coordinate $z_i$ for $r_i$, or $z_j$ for $r_j$,
by (3). In conjugating the transposition
induced by $e_j$ one must keep the change
in $d$ by $f_i$. In fact the conjugate takes
$t$ to $t+d+\delta_i z_i$, giving exactly
the coefficient $1+\delta_i$ in (5).
Both $\alpha_i$ are involutions.

We give the small calculation retaining the
cases with nonzero $\delta_i$. The strings in
the two middle columns give $a,b,c,s$ in (5).
Interchanging the two indices is allowed in
the third row only for naming the coordinates.
No permutation of $G$ interchanging the two
types of elementary subgroups is assumed.

| $\delta_0\delta_1$ | $m_0m_1$ | $\alpha_0$ | $\alpha_1$ | Order generated | Orbit of $t$ |
|---|---|---|---|---|---|
| 00 | 00 | 0000 | 0000 | 4 | 1, 3, 5, 31 |
| 00 | 11 | 1110 | 1110 | 6 | 1, 3, 5, 25, 27, 29 |
| 01 | 10 | 0101 | 1000 | 8 | 1, 3, 5, 15, 16, 18, 20, 30 |
| 11 | 11 | 1000 | 1000 | 6 | 1, 3, 5, 15, 23, 31 |

Here labels encode the five coordinates by
weights $1,2,4,8,16$, respectively.
A direct calculation for the table follows.
For each of the sixteen strings of parameters
$\delta_0,\delta_1,m_0,m_1$ run independently
over the sixteen strings $a,b,c,s$ for each $i$.
Keep a string just when
$$
       \alpha_i^2=1,\qquad
   q(\alpha_i u)_j=q(u)_j,\quad
   q(\alpha_i u)_i=q(u)_i+\delta_i q(u)_j
                         \quad(0\le u\le31).                   \tag{6}
$$
Discard a parameter string if either list is
empty. The surviving lists are singletons.
Multiply the two operations alternately on
$t$ starting with either, stopping on return.
This gives the displayed orbit and group
size by (4).

For an independent bound on the red directions,
take each nonzero $u$ with $q(u)=0$. Keep it
only if
$$
 \begin{gathered}
          B_u=\{v:b(u,v)=0\}\text{ has order eight},\\
       \#\{v\in B_u:q(v)\ne0\}=2 .
 \end{gathered}                                                 \tag{7}
$$
Indeed for a red $u$ the inverse image is its
centralizer in $R$, transported from $P$ with
$V$ carried along, by §2. In $P/V$ only the
two elements with both $e_i$ coordinates one
have nonzero square. In successive rows of
the table (7) leaves the displayed orbit plus
respectively
$$
 \varnothing,\qquad
 \{8,10,12,16,18,20\},\qquad
 \{4,29\},\qquad
 \{2,4,8,10,16,20\}.                                           \tag{8}
$$
This test may be made by adding the three values
$q(u),q(v),q(u+v)$ from (3) for each of the
thirty-two possible $v$. Equations (3), (5)–(8)
are also checked in [seven_check.py](seven_check.py).

By (4), $|\Theta|$ is a multiple of the displayed
orbit length. Neither of $2,4$ is red, since
they represent $e_0,e_1$ and their cosets
are in $U_0,U_1$. Thus $\Theta$ is the generated
group in all rows except possibly the second,
where its order can also be twelve.

## 4. Lifts in an untwisted action

This calculation is used in the first three rows
whenever $\delta_i=0$. Write $r=r_0r_1$ and
$k=[r_0,r_1]=r^2$. In $N_G(E_i)/O(C_G(E_i))$
the operation of $r$ on $E_i$ translates $t$
by $d$ and fixes $U_i$ pointwise. The operation
of $r_i$ translates $t$ by $z_i$. Conjugate
$r$ by a member of the linear group at $t$
taking $d$ to $e_i$ and fixing $z_i$ to get
the chosen lift $f_i$ of the translation by $e_i$.
The image lies in the indicated Sylow group since
the translation preimage is a normal two-group.
Consequently it has a representative in $S_i$
with exactly these relations. We can also use
this choice in any common Sylow lift in $N_G(R)$
whose image in $\Theta$ contains $\alpha_i$,
by the last paragraph of §2. More precisely
choose there a representative with the action
of $f_i$ on $R$. It differs from the initial
representative by a member of $C_G(R)$.
The latter centralizes $E_i$ and projects in
the displayed quotient to $V$. Indeed a member
of $E_i$ centralizing $R$ is in $V$, also after
odd quotient since $R$ projects injectively.
These central factors do not affect the following
relations.

Conjugation changes $r_i$ only by a member of
$U_i$, since it still induces the central
translation and must square to one. Such a
member centralizes $f_i$. Hence if $k=z_i^a d^b$
we have
$$
       f_i^2=z_i^a e_i^b,\qquad [r_i,f_i]=z_i^a e_i^b .        \tag{9}
$$
The commutator $[r,f_i]$ lies in $U_i$ since
both are translations, and an element of $E_i$
with a nonzero $t$ coordinate would not centralize
$r_i$, while both commute with it modulo the
central $U_i$. When $\delta_i=0$ the translations
centralize $U_i$ pointwise.
The square of $rf_i$ must equal
$z_i^a(de_i)^b$ modulo $\langle de_i\rangle$,
by conjugating the same lift and using the
displacement line. Thus
$$
          [r,f_i]\in z_i^a\langle de_i\rangle .
                                                               \tag{10}
$$
Here the choice of $b$ cancels on multiplying
the three squares. Equation (5) determines
which value by testing the $e_i$ coordinate
modulo $V$.

## 5. The first row

Now $k=1$ and the $\alpha_i$ commute on $\bar R$.
Equations (9)–(10) show that $f_i$ is an involution
commuting with both $r_0,r_1$. Take the two
lifts together in a Sylow group $S$ of $N_G(R)$
as in §4. Thus $S/R$ is the four in the table.
The center of $S$ is $V$ by the faithful action
on $\bar R$ and trivial action on $V$.
The image of $(f_0 f_1)^2$ in $\bar R$ is
fixed by both $\alpha_i$, because both lifts
invert this square. It therefore belongs to
$\langle r_0,r_1\rangle$ by (5).

For any involution outside $R$ write it as
$f a$ with $a\in R$ and $f=f_0,f_1$ or $f_0 f_1$.
The square modulo $V$ is the sum of the image
of $f^2$ and the displacement of $\bar a$ by
$f$. By (5) this displacement has a nonzero
$e_0$ or $e_1$ coordinate if the $t$ coordinate
of $a$ is one. Thus that coordinate is zero.
The involution centralizes both $r_0,r_1$ and
therefore the elementary group
$\langle r_0,r_1,V\rangle$ of order sixteen.
It cannot be red by the Sylow rank four at
any red involution.

By the first row of §3, the red members of $S$
span modulo $V$ the subspace
$\langle t,e_0,e_1,r_0+r_1\rangle$ of $\bar R$.
The action of $S/R$ on this subspace is faithful.
Consequently $R$ is recovered as the subgroup
centralizing the red members modulo $Z(S)$.
It is preserved by $N_G(S)$, so $S$ is Sylow
in $G$. The $t$ coordinate on $R$ extends
to $S$ by giving both $f_i$ value zero, since
their squares and commutator have zero $t$
coordinate and both preserve the functional.
On each red member the value is one. This
contradicts transfer at $t$ as in SevenPair §5.

## 6. The fourth row and a test used in the third

Suppose that $i$ has $\delta_i=1$ in row
three or four. For any involution $y$ in
$S_i-R$, its action on $\bar R$ is $\alpha_i$.
By (5) the fixed space and displacement are
$$
  \langle e_i,r_j,t+r_i\rangle,\qquad
                       \langle e_i,r_j\rangle ,
        \qquad \{i,j\}=\{0,1\}.                               \tag{11}
$$
On $V$ the action is a transposition with
fixed line equal to displacement. Hence every
fixed vector in (11) lifts into $C_R(y)$, since
the error in $V$ of any lift is fixed since
$y^2=1$, and can be removed by adjusting in
$V$. This gives $|C_R(y)|=16$.

Inside the fixed three-space the commutator
of $e_i,r_j$ is $z_i$. The vector $t+r_i$
has square $z_i$, commutes with $e_i$ and
has commutator $z_j+k$ with $r_j$, using
addition on $V$. This last value is zero
in row three and $z_i$ in row four.
Thus $t+r_i$ or $t+r_i+e_i$, respectively,
has a central lift of order four in $C_R(y)$.
It is still central in
$C_{S_i}(y)=\langle y\rangle\times C_R(y)$
of order $32$. This group cannot be Sylow
in the centralizer of a red involution, since
the center of $P$ is elementary. Hence no
such $y$ is red.

In the fourth row $S_i$ is Sylow in $N_G(R)$.
We verify that $R$ is preserved by $N_G(S_i)$.
A normal elementary group of order sixteen
in $S_i$ cannot contain an outside involution
$y$, since then it would contain $[R,y]$,
whose image in (11) has two noncommuting lifts.
Any such normal group containing red members
therefore lies in $R$, and contains $V$ by
$[x,R]=V$ for each red $x\in R$. There are two
such groups meeting in just $V$. To see this, take
$E_i$ and transport $E_j$ by the operation
$\alpha_0\alpha_1\alpha_0$ of $\Theta$.
On $\bar R$ this operation sends the five
basis members to labels $31,8,16,2,4$,
respectively. It transports $\alpha_j$ to
$\alpha_i$, so the second elementary group
is normal in $S_i$ by its invariant plane
modulo $V$. Its plane meets that of $E_i$
trivially by the listed images. Hence $V$
is the intersection of the indicated normal
elementary groups. It recovers $R=C_{S_i}(V)$.
It follows by normalizer growth that $S_i$
is Sylow in $G$.

The $t$ coordinate on $R$ extends to $S_i$.
It is invariant and $f_i^2$ lies in $U_i$,
because the square belongs to $E_i$ and
is fixed by the translation of (10) of
SevenOne with $v=e_i$. By the fourth row
and the preceding outside-involution test,
every red member takes value one. Transfer
again gives a contradiction.

The second row is treated in [SevenAscent](SevenAscent.md).
The third is treated in [SevenMixed](SevenMixed.md).
