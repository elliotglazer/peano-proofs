# Rank one with the degree-eleven component

## 1. Statement and local information

Let $G$ be finite nonabelian simple, $t$ an involution,
$H=C_G(t)$ and $X=H/O_{2'}(H)$. Suppose $X$ has a
**normal** component with simple quotient carrying the
literal tag 3 witness at index 0.

**Theorem U.** The centralizer of this component in
$X$ cannot have 2-rank one.

No hypothesis on the action on the odd kernel is needed.
We give the local argument first and the application to
maximum quotient selection in §8.

By [Sixty §2](Sixty.md) the component is simple, since
its centre has 2-power order. Call it $M$. By
[Signed §2](Signed.md) all automorphisms of $M$ are
inner and its involutions form one class. Consequently
$$
                   X=M\times C,\qquad C=C_X(M).
$$
Suppose $C$ has rank one. Identify a Sylow 2-subgroup
$P$ of $H$ with its image, writing $P=U\times B$ with
$U$ Sylow in $M$ and $B$ Sylow in $C$. Then $B$ has
unique involution $t$. In fact the central involution
$t$ is the only involution of $C$. In $U$ take
generators $r_0,s_0$ with
$$
       |r_0|=8,\quad |s_0|=2,\quad r_0^{s_0}=r_0^3,\qquad
       z=r_0^4 .
$$
Thus $U$ is semidihedral of order sixteen. By
[Eleven §1](Eleven.md), $K=C_M(z)$ has order 48,
trivial odd core and derived subgroup $K'$ of order 24
meeting $U$ in a quaternion eight. In particular $z$
lies in $K'$ and both $r_0,s_0$ are outside $K'$.

We record the small quotient needed below. The Sylow
3-subgroups of $K$ lie in $K'$, so there are four:
one is excluded by the odd core and sixteen would
require 32 elements of order three. Conjugation on the
four gives a transitive subgroup of $S_4$ of order
divisible by three. Otherwise the kernel of order at
most twelve would contain every Sylow 3-subgroup and
also $z$, impossible by counting their products. An
image of order twelve would be $A_4$, impossible since
$K/K'$ has order two. Thus $K/\langle z\rangle=S_4$,
and $Z(K)=\langle z\rangle$. No proper subgroup maps
onto $S_4$ since the only index-two subgroup is $K'$.

Throughout, transfer gives the following simple test.
For a Sylow 2-subgroup $S$ of $G$ and a homomorphism
$\chi:S\to\mathbb F_2$, no involution of $S$ can have
all its $G$-conjugates in $S$ taking value one. Indeed
the fixed cosets in the transfer calculation are odd
in number, and two-cycles contribute the square one
of the involution, of value zero. The resulting
nontrivial homomorphism on $G$ is impossible.

## 2. The commuting conjugates

By [III.1, isolation](../../RankTwo/01-isolation.tex)
there is a conjugate $y\ne t$ of $t$ commuting with $t$.
Inside $H$ move it to $P$, and then to $z$ or $tz$,
since $M$ has a single class and conjugacy of involutions
lifts through an odd kernel. Explicitly, lift the
conjugator and use Sylow conjugacy in the preimage of
the target group of order two.

Write $J=C_G(t,y)$. Fixed lifting through the odd
kernel gives
$$
             J/O_{2'}(J)=K\times C=K_1\times C_1.             \tag{1}
$$
The first decomposition is from $H$ and the second
from $C_G(y)$, with the same two types of factors.
Indeed in the second direction $t$ has nontrivial
projection to the simple factor since $y$ is the only
involution in its centralizer factor. The corresponding
fixed groups have trivial odd core. In (1) the central
involution $y$ belongs to $C_1$ and has projection
$z$ in $K$.

The image of $C_1$ in $K$ cannot contain any involution
other than $z$. For a preimage of 2-power order the
involution power is $y$. If its image is an involution
then that power either maps to the same involution or
to the identity, proving the assertion. It follows
that $C_1$ cannot map onto $S_4$ through $K$. Since
the two commuting images generate $S_4$, the image of
$K_1$ there is full. Indeed the proper normal subgroups
of $S_4$ are contained in $A_4$, as is also seen using
the classes of transpositions and four-cycles. Hence
$K_1$ maps onto $K$ and $C_1$ maps into $\langle z\rangle$.

If $|B|>2$ then $y$ is a square in $C_1$, a
contradiction. In fact a 2-group of order greater than
two with just one involution contains an element of
order four. Thus $B=\langle t\rangle$. This also gives
$C=\langle t\rangle$ since transfer to its central
Sylow subgroup gives a normal odd complement and
$O_{2'}(C)=1$. The central involution of $K_1$ now
has $K$-projection $z$ and trivial $C$-projection,
the latter since it belongs to $K_1'$. Thus it equals
$z$ and $y$ cannot equal $z$.

We have proved
$$
  P=U\times\langle t\rangle,\quad |P|=32,\qquad
                 tz\sim_G t,\qquad z\not\sim_G t .            \tag{2}
$$
Indeed the same comparison applies to **any** commuting
conjugate. In $H$ the involutions other than $t$ have
class $z$ or $t$ according as their $C$-coordinate is
trivial or nontrivial. In particular we have the rule

> For $x\sim_G t$ and an involution $v\ne x$ commuting
> with $x$, exactly one of $v,xv$ is conjugate to $t$.
> The other is conjugate to $z$.

## 3. The first two normalizers

Fix a Sylow 2-subgroup $S$ of $G$ through $P$.
We have $C_S(t)=P$. A conjugation carrying $t$ to $tz$
can be adjusted in the target centralizer to normalize
$P$, by aligning the two Sylow groups. On $Z(P)$ it
fixes $z$, the only nonidentity fourth power there
coming from $P$, and acts by a transposition. Hence
$S>P$, since otherwise the action of the normalizer
on the centre would have odd order. Thus $T=N_S(P)>P$.
Its action on $Z(P)$ forces $[T:P]=2$, and an element
$n\in T-P$ sends $t$ to $tz$.

Such an element preserves $J=C_G(t,z)$, acting on
$K\times\langle t\rangle$ in (1). Its $K$-projection
on $K$ is an automorphism, since it induces one on
$S_4$ and fixes $z$. Its $\langle t\rangle$-projection
on $K$ is trivial. Otherwise the involution $s_0$
outside $K'$ would be sent to a mixed involution,
contrary to (2). The induced automorphism of $S_4$
is inner. For example the transpositions are
distinguished by class size among involutions, and the
stars of three pairwise noncommuting transpositions
are distinguished from triangles by generating $S_4$.
The four stars recover the letters. Since $n$ normalizes
$U$, the adjusting inner action can be taken from
$U$. The Sylow group of $S_4$ is self-normalizing by
the action on the three pair partitions. Adjust $n$
in this way. It acts on $K$ by a homomorphism
$K\to\langle z\rangle$ of central corrections. Thus
for a common $p\in\{0,1\}$ it sends $r_0,s_0$ to
$r_0 z^p,s_0 z^p$ respectively.

Now $n^2\in Z(P)$ and is fixed by $n$, so belongs to
$\langle z\rangle$. Replace $n$ by $tn$ if needed
to arrange $n^2=1$. Put $r=r_0t^p,s=s_0t^p$. Then
$$
  T=\langle r,s\rangle\circ\langle t,n\rangle,\qquad
  r^4=z=[t,n],\quad r^s=r^3,\quad s^2=t^2=n^2=1 .             \tag{3}
$$
The factors commute, with just their central signs
identified.

We claim $S>T$. Otherwise every involution in $T-P$
is conjugate into $P$ by transfer to $T/P$. In particular
$n$ and $h_0=r^2tn$ have class $t$ or $z$. Both
centralize $r$ and neither can be conjugate to $z$.
Indeed $z$ is central in $T$ and is its only nontrivial
fourth power. If a conjugation sends such an involution
to $z$, adjust in $C_G(z)$ to send also $r$ into $T$.
It then fixes $z=r^4$, impossible. Thus both have
class $t$. Since $s$ commutes with $t,n$, the two
involutions $st,sn$ have the same class by the rule
of §2. But $st$ commutes with $h_0$ and $st h_0=s r^2 n$
is conjugate to $sn$ by a power of $r$. This violates
the rule at $h_0$.

The centre of $T$ is $\langle z\rangle$, and the
preimage of the centre modulo $z$ is
$\langle r^2,t,n\rangle$. Its noncentral involutions
are the pairs modulo $z$ represented by $t,n,h_0$,
as follows directly by squaring. The stabilizer of
the pair of $t$ in $N_S(T)$ is $T$, since $C_S(t)=P$
and $t^n=tz$. Thus $N_S(T)/T$ has order two. If it
sends the pair of $t$ to that of $h_0$, replace
$n,s$ by $h_0,st$ respectively. These still give
(3) with the same $r,t$. We can now choose
$\beta\in N_S(T)-T$ interchanging $t,n$ exactly by
adjustment with $\langle t,n\rangle$.

It preserves the centralizer $\langle r,s\rangle$
of this dihedral factor in $T$. Adjust by this
semidihedral group to get
$$
        r^\beta=r z^\delta,\quad s^\beta=s,\quad
        \beta^2=z^\epsilon,\qquad \delta,\epsilon\in\{0,1\}.
$$
In fact the cyclic group of order eight is unique.
Conjugation by $s$ adjusts the odd exponent on $r$
to one modulo four, and powers of $r$ move any
reflection involution to $s$. The square now centralizes
all of $T$. With $b=t\beta$, we have $b^2=tnz^\epsilon$,
$b^4=z$ and $b^t=b^{-1}z^\epsilon$.

## 4. A maximal choice inside the Sylow group

Consequently there exists a subgroup $R\le S$ of the
following form for $m=2^{n-1}$ with $n\ge4$, initially
$n=4$. Hereafter $n$ is an integer and the earlier
involution denoted by $n$ is no longer used. Choose
$n$ as large as possible keeping $t,z$ fixed.
$$
\begin{gathered}
 R=AB,\qquad A=\langle r,s\rangle,\quad B=\langle b,t\rangle,
 \quad A\cap B=Z=\langle z\rangle,\qquad |R|=2^{n+3},\\
 |r|=8,\quad |b|=m,\qquad r^4=b^{m/2}=z,\qquad s^2=t^2=1,\\
 r^s=r^3,\quad b^t=b^{-1}z^\epsilon,\quad
 [r,b]=z^\delta,\quad [s,b]=[r,t]=[s,t]=1.                  \tag{4}
\end{gathered}
$$
Here $\epsilon,\delta$ are either zero or one. These
relations collect every word to $r^i s^u b^j t^v$ with
$i$ modulo four, $j$ modulo $m$, $u,v$ modulo two,
so they are complete by order. Modulo $Z$ this is a
direct product of dihedral groups of orders eight and
$m$, and $Z$ is the centre of $R$ by (4).

Put $c=b^{m/4}$ and $h=r^2c$. Then $h$ is an involution
and $[h,R]=Z$, so $|C_R(h)|=2^{n+2}>32$. We cannot
have $S=R$. If we did, $h$ could not be conjugate to
$z$ by the fourth-power argument of §3 using $r$.
In fact every fourth power in $R$ lies in $\langle b\rangle$
since the factors commute modulo $Z$ and the fourth
powers in $A$ lie in $Z$. Thus $z$ is the only fourth
power of order two. Also $h$ cannot have class $t$ by
its centralizer size. By the rule of §2 every conjugate
of $t$ in $R$ must then fail to commute with $h$.
Transfer using $x\mapsto[h,x]\in Z$ gives a contradiction.

We record the involutions of $R$. Those in
$\langle r,b\rangle$ are $z,h,hz$, by squaring.
For those projecting to a reflection in exactly one
factor modulo $Z$ the following list gives the four
$R$-classes and their centralizer orders.
$$
\begin{array}{c|cccc}
         & A_0 & A_1 & B_0 & B_1\\ \hline
\text{representative} & s & rs c & t & b t r^{2\epsilon}\\
 |C_R| & 2^{n+1} & 2^{n+1} &32&32
\end{array}                                                  \tag{5}
$$
Indeed if $u=1,v=0$ in the normal form then $j$ is a
multiple of $m/4$, with $j/(m/4)\equiv i\bmod 2$.
If $u=0,v=1$, then $i$ is even with $i/2\equiv
\epsilon j\bmod 2$. Conjugating by rotations moves
each reflection exponent through its parity class
and includes multiplication by $z$. Centralizer
orders follow from the dihedral quotient, since a
reflection there has centralizer of order four and
a lift is conjugate to its product with $z$.

An involution projecting to two reflections has
centralizer order sixteen in $R$ by the same calculation.
It is a product of commuting involutions from one
$A_i$ and one $B_j$ in (5). In fact in the normal
form $r^i s b^j t$ use factors
$r^{i'}s c^{i\bmod 2}$ and $b^{j'}t r^{2\epsilon(j\bmod2)}$.
Choose the exponents $i',j'$ so the even adjustments
cancel, which leaves their parities unchanged. The
product being involutory proves commutation.

## 5. The normalizer of the chosen group

Put $D=N_S(R)>R$ and $\overline R=R/Z$. As a product
of dihedral groups, $\overline R$ has its two factors
preserved up to central corrections or interchanged
up to such corrections. Indeed the images of the two
factors in any one target factor commute and generate
it. One image is nonabelian, hence contains a rotation
of order at least four and a reflection. Its centralizer
in that dihedral group consists just of the centre.
Since that centre lies in the Frattini subgroup, the
nonabelian image is full. The two target factors must
be covered by distinct source factors by order. A
factor interchange thus requires $n=4$. In particular
$D/R$ acts on the four classes (5), preserving or
exchanging the two pairs of classes. Its stabilizer
of $B_0$ is trivial: a member stabilizing this class
can be adjusted by $R$ to centralize $t$, and $R$
already contains $C_S(t)$ by (5).

First take $d\in D-R$ preserving the two factors up
to central corrections. Since the rotation subgroup
of each dihedral factor is characteristic, we have
$$
\begin{aligned}
 r^d &= r^u c^i,      &s^d &= r^a s c^j,\\
 b^d &= b^w r^{2k},   &t^d &= b^f t r^{2l}
\end{aligned}
$$
with $u,w$ odd and $i,j,k,l$ zero or one. Central signs
are absorbed in the exponents $u,w,a,f$. We have
$j\equiv a$, $l\equiv\epsilon f$ modulo two by the
involutions. The relations on $r^s,b^t$ give $i=k=0$.
For example the factor $c^i$ is fixed by $s^d$ but
must agree with $c^{3i}$, and similarly $r^{2k}$ is
fixed by $t^d$ but must agree with $r^{-2k}$.
The three commuting pairs $r,t$ and $s,b$ and $s,t$
then give
$$
            \delta f=\delta a=j+l+\delta a f=0
                              \qquad\text{in }\mathbb F_2 .
$$
Here $f$ must be odd since $B_0$ moves. Thus
$\delta=0$ and $a\equiv\epsilon\bmod 2$. In particular
there is at most one nonidentity factor-preserving
coset in $D/R$.

Adjust $d$ by $s,t$ so $u,w\equiv1\bmod4$, and by
powers of $r,b$ to get
$$
        s^d=r^\epsilon s c^\epsilon,\qquad
        t^d=b t r^{2\epsilon}.                                \tag{6}
$$
Indeed both conjugations on reflection exponents
give all even translations. Since $\delta=0$ the
adjustments on different factors are independent.
In particular $d^2\in R$ and centralizes both rotations.
For $b$, its action exponent $w^2$ is one modulo four
and hence cannot be the exponent of a reflection.
For $r$ use $u^2\equiv1\bmod8$. Thus
$d^2\in\langle r,b\rangle$.

If $\epsilon=0$, then $d^2$ also centralizes $s$, so
$d^2=b^k$ for some $k$. The two expressions for
$t^{d^2}$ give $-2k\equiv w+1\bmod m$, hence $k$ odd
and $\langle b\rangle=\langle d^2\rangle$. Consequently
$w\equiv1\bmod m$ and $k\equiv-1\bmod(m/2)$.
We have $d^t=d b=d^{-1}$ or $d^{-1}z$, since
$b=d^{2k^{-1}}$ with inverse taken modulo $m$.
Replacing $b$ by $d$ in (4) gives a group with
twice the order and twice the rotation length.
Indeed $s^d=s$ and $r^d=r z^p$ for some $p$. This
contradicts the maximal choice of $n$.

Consequently the only possible nontrivial action
preserving factors is the simultaneous interchange
$A_0\leftrightarrow A_1$, $B_0\leftrightarrow B_1$
at $\epsilon=1,\delta=0$. Call it $\sigma$.
Every nonidentity element of $D/R$ is a fixed-point-free
involution on (5). This is immediate for $\sigma$, and
for a factor exchange if $\sigma$ is absent since
the square preserves the factors. If both occur,
$n=4,\epsilon=1,\delta=0$, so the two semidihedral
factors commute and have a literal exchange
$r\leftrightarrow b$, $s\leftrightarrow t$ as an
automorphism of (4). Composing an arbitrary exchange
with this one reduces it to a factor-preserving
automorphism. The same equations above, now allowing
$f$ even, give $a\equiv f\bmod2$. Thus the permutation
of any exchange in this case is the literal exchange
or its product with $\sigma$, both of order two.
We have proved $|D/R|=2$ or $4$ with the described
free action.

## 6. Involutions outside the chosen group

If $y\in D-R$ is an involution exchanging factors,
it cannot be conjugate to $t$. Indeed $R=A A^y$ with
$A\cap A^y=Z$ and $[A,A^y]\le Z$ by the dihedral
quotient. The map
$$
               \lambda(a)=[a,a^y]\qquad(a\in A)
$$
is a homomorphism to $Z$: in the cross commutator
pairing the two cross terms cancel since
$[a,b^y]=[b,a^y]$ for $a,b\in A$ by conjugation
with $y$. Fixed elements modulo $Z$ are diagonal.
It follows exactly that
$$
         C_R(y)=\{a a^y z^i:a\in\ker\lambda,\ i=0,1\}.
$$
Its order is $|\ker\lambda|$ and its exponent divides
four since $a^4\in Z$. If the order is sixteen then
$C_R(y)\times\langle y\rangle$ has order 32 but
no element of order eight. It cannot be a Sylow
group in a conjugate of $H$. If the order is eight
then $C_R(y)$ is abelian. Indeed $\ker\lambda/Z$
has order four and is abelian, so for $a,b$ in the
kernel the two commutators $[a,b]$ and $[a^y,b^y]$
are equal central signs, and the cross terms cancel
as before. Thus $C_R(y)\times\langle y\rangle$ is
abelian of order sixteen and exponent at most four.
It cannot embed in $P$ either. Its projection to
the semidihedral group would be abelian of order at
least eight and exponent at most four, impossible
since any element outside the rotations centralizes
only two rotations.

Now suppose $\sigma$ occurs. Use $d$ as in (6), with
$\epsilon=1,\delta=0$. Write $d^2=r^i b^j$. Both $i,j$
are odd. In fact
$$
        s^{d^2}=r^{u+1}s z,\qquad t^{d^2}=b^{w+1}t z
$$
since $c^d=c$, $(r^2)^d=r^2$. Both exponents including
the sign adjustment are two modulo four. Conjugation
by $r^i b^j$ gives exponents $2i$ and
$(-2+m/2)j$ respectively, giving the assertion.

Take an involution $y=d v$ with $v\in R$. On
$R/\Phi(R)$ the four generators $r,b,s,t$ give a
basis by (4). The action of $d$ adds the rotation
coordinates $r,b$ to $s,t$ respectively, leaving
$r,b$ fixed. Since $y^2=d^2 v^d v=1$ and the two
rotation coordinates of $d^2$ are one, the coordinates
of $v$ at $s,t$ are **both one**. Also $C_R(y)$
projects into the fixed subspace, so lies in
$\langle r,b\rangle$. On these rotations the action
of $y$ has both exponents minus one modulo four.
A fixed rotation $r^a b^l$ therefore has $a$ even and
$l$ a multiple of $m/4$, by first reducing modulo $Z$.
On $\langle r^2,c\rangle$ the action is inversion,
with just four fixed elements. Thus
$$
               |C_R(y)|=4,\qquad |C_D(y)|\le16.               \tag{7}
$$

## 7. Finishing by transfer

Mark each of the four classes in (5) with one if it
is conjugate to $t$ in $G$ and zero otherwise.
In $R/\Phi(R)$ their four representatives have
coordinates
$$
                       s,\quad r+s,\quad t,\quad b+t
$$
in additive notation. Thus they form another basis.
Let $\chi:R\to\mathbb F_2$ be the homomorphism given
by the four marks in this basis. It is invariant
under $D$. All conjugates of $t$ in $R$ have value
one. For an involution projecting to two reflections
this follows by the decomposition at the end of §4
and the rule of §2 at that involution. Exactly one
of the two factors must be marked.

We first show $D=S$. Among the conjugates of $t$ in
$D$ those with centralizer in $D$ of order 32 are
precisely the marked classes of (5). For the marked
classes this follows from (5) and the Sylow order
in $H$. A conjugate of $t$ projecting to two reflections
has centralizer order sixteen in $R$, with no increase
in $D$. Indeed its vector is the sum of two basis
vectors with distinct marks, so its stabilizer in
the free permutation action of $D/R$ is trivial.
The other possibilities are excluded by §6 and (7).

If the marked classes form one orbit under $D/R$,
the normalizer of $D$ in $S$ must therefore send $t$
into its $D$-class. After adjustment it centralizes
$t$, forcing $N_S(D)=D$. Otherwise all four classes
are marked, since $D/R$ acts freely and has order
at least two. They then generate $R$ by the basis
calculation, so $N_S(D)$ normalizes $R$ and again
equals $D$. By the normalizer condition this proves
$S=D$.

Finally $\chi$ extends to $D$. For any $g\in D-R$ the
element $g^2\in R$ has vector fixed by $g$. This
vector is a sum of pair sums for a permutation of the
basis by two disjoint transpositions. The marks on
each pair coincide, so $\chi(g^2)=0$. Thus $D/\ker\chi$
has exponent two and is elementary abelian. A linear
form extending $\chi$ exists. If $\sigma$ occurs,
choose its value on the specific lift $d$ in (6) to
be $\chi(s)$. This is allowed since $d\notin R$.
The simultaneous interchange gives
$\chi(r)=\chi(b)=0$ and we have $\chi(t)=1$.
For every involution $dv$ of this coset the two
reflection coordinates of $v$ are one by §6, so
the extended form takes the value
$$
                     \chi(s)+\chi(s)+1=1 .
$$
The factor-exchanging cosets contain no conjugates
of $t$ by §6. We have therefore given a homomorphism
on $S$ taking value one on every conjugate of $t$
in $S$, a contradiction by transfer. This proves U.

## 8. Application and arithmetic

Under the [maximum quotient hypotheses](PROJECT.md)
suppose a selected simple type has the given index 0
witness. Its occurring covers in projected centralizers
are all simple by Sixty §2. Repetition is excluded
by [T08 J](../T08/07-Multiple.md),
[the block exclusion](../T08/08-Blocks.md) and
[the general completion](../T08/10-ThirdPoint.md).
At every occurrence its component is therefore normal
by conjugation invariance of selection. By U every
projected centralizer has rank at least two. Thus
[T08 C](../T08/04-Singleton.md) forces a large crossing,
excluded by [Reciprocal R](Reciprocal.md) and
[Eleven](Eleven.md). This excludes **the entire
index 0 maximum type**, subject to those general
results, including a tie in simple quotient order.

The same local theorem U excludes an actual standard
component of this simple quotient by the projected
centralizer argument of [Elementary §5](Elementary.md)
and the rank-one conclusion of [Covers L4](Covers.md)
using [Signed](Signed.md).

The only signed computations are the comparisons in
§1 recorded in [Checks](Checks.md). The other inputs
are the internal isolation and transfer theorems of
[III.1](../../RankTwo/01-isolation.tex) and
[I.2](../../OddOrder/02-solvable.tex). The normalizer
argument takes actual subgroups of the given finite
group. In §4 the largest $n$ may be chosen by testing
$n\le |G|$ and quadruples in the Sylow group, using
$2^n$ as a bound on rotation powers. The required
relations, class tests and subgroup orders are bounded
table tests. Frattini quotients in §§6–7 can simply
be formed by taking the subgroup generated by squares.
Their indicated bases follow from the complete
presentations or the independent parity maps on the
normal forms. All arithmetic on rotation exponents
is elementary modular arithmetic, and the Sylow,
coset and conjugation choices are bounded by the
subgroup masks of the given tables. This gives the
stated argument in $I\Sigma_1$.
