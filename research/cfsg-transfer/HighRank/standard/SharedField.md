# Excluding the field action without the exchange

## 1. The two kinds of involutions in the Sylow group

Continue [SharedLocal](SharedLocal.md), supposing
$$
                  S=P\rtimes\langle\alpha\rangle
$$
with no exchange, in (8)–(9) of
[SharedSylow](SharedSylow.md). Put
$$
        E=W'=\{(0,r,w)\},\qquad N=N_G(E),\qquad
        \Gamma=N/C_G(E).
$$
The unattached involutions of $S$ are precisely
$E^\#$ by SharedLocal §4. The group $S$ is Sylow
in $G$ and normalizes $E$. Recall $M=C_G(V)$,
$R=O(M)$ and $C_G(E)=E\times R$. The subgroup
$N_G(P)$ lies in $N$ and supplies the independent
multipliers on $(r,w)$, the field shears
$w\mapsto w+c r$ and simultaneous field squaring.
In particular a Sylow two-group of $\Gamma$ is
the group of order eight of these shears and
field squaring. Every involution in $\Gamma$
has fixed dimension two on $E$. Indeed a nonzero
shear has this property, and for an involution
involving squaring the fixed elements have $r$
in the prime field, with each fixed $r$ allowing
at most two choices of $w$. The difference of an
involutory action from the identity has square
zero, so the dimension is at least two.

Use the coordinates
$$
 e=(1,0,0),\quad f=(0,1,0),\quad
 v=(0,0,1),\quad z=(0,0,\omega).
$$
Here $v,z$ span $V$ and $e$ has attachment $i$.
We use $H_x=C_G(x)$. The two-part of $|H_e|$ is
thirty-two. Indeed $W\langle\alpha\rangle\le H_e$,
and $H_e\le N_i$ with $|N_i|_2\le32$ since the
outer action has order at most two. The only
unattached involutions of this Sylow subgroup
are $V^\#$. Therefore every unattached involution
centralizing $e$ belongs to $L_i$, by normality
of the component in $H_e$. This conclusion holds
at every attached involution by conjugacy.

## 2. A three-cycle and the full local action

The plane $D=\langle e,\alpha\rangle$ consists of
attached involutions off zero. The two generators
have different attachments and each induces a
transposition on the letters of the component at
the other. For $\alpha$ this follows from §1 and
SharedSylow §2. At the attachment $k$ of $\alpha$,
choose a Sylow four through $\alpha$ in $C_k$
normalized by $e$. This four cannot centralize
$e$ since it would then normalize $L_i$ with a
regular four action, though $\alpha$ acts by a
transposition. Thus $e$ acts nontrivially on this
four, proving the assertion by the sign rule.
Conjugating by a moved member of that four takes
$e$ to $e\alpha$ and fixes $\alpha$. Conjugating
by a moved member of $U$ takes $\alpha$ to
$e\alpha$ and fixes $e$. Hence $N_G(D)$ induces
the full symmetric group on $D^\#$.

Put $B=\langle D,v\rangle$. It is Sylow in $C_G(D)$.
Indeed a two-subgroup of that centralizer maps
on $L_i$ into the centralizer of a transposition
in $S_5$, of two-part four. Its kernel has order
at most two by the impossibility of a four of
$C_i$ centralizing $\alpha$, again using SmallFive §2.
Thus the bound is eight, attained by $B$. We may
adjust representatives of the symmetric action by
$C_G(D)$ so as to normalize $B$.

Now $v$ is the unique unattached involution of
$B$. On $B$ the group $N_G(B)$ contains all four
maps adding multiples of $v$ to the two coordinates
of $D$, induced by $f$ and $z$. It also acts as
the full symmetric group just found modulo
$\langle v\rangle$. The inverse image of the four
additions in $N_G(B)$ has Sylow subgroup
$$
                             J=B\langle f,z\rangle.
$$
In fact $C_G(B)$ has two-part eight and $J$ has
order thirty-two by (8)–(9) of SharedSylow. Choose
a representative of a three-cycle preserving $J$
by Sylow adjustment in this inverse image.
On $J/B$ its action is the dual of the rotation
on $B/\langle v\rangle$, by the four additions.
It preserves
$$
                  F=J\cap E=\langle f,z,v\rangle
$$
since this is the set of all unattached elements
of $J$ of order at most two. As $F/\langle v\rangle$
maps isomorphically onto $J/B$, the action there
is a three-cycle. The fusion assertion of
SharedLocal §4 realizes this action by a member
of $N$ fixing $v$.

We claim
$$
               |\Gamma|=2520,\qquad
               \Gamma_v\cong\operatorname{GL}_3(2)
                     \text{ on }E/\langle v\rangle.           \tag{1}
$$
The indicated action of $\Gamma_v$ is faithful.
A nonidentity element in the kernel would be an
involution with at least a three-dimensional fixed
space, impossible by §1. Its order is divisible
by eight by §1 and by three by the multipliers on
$r$ alone. Moreover it is transitive on the seven
nonzero vectors. The shears and these multipliers
are transitive on the six with $r\ne0$, and the
three-cycle just found links them to the vector
$z\langle v\rangle$. Thus $8\cdot3\cdot7=168$
divides its order, giving equality with the full
linear group. The same three-cycle joins the
two orbits $V^\#$ and $E-V$ in the original
four-space, giving (1).

In particular $N$ is transitive on the attached
involutions of $S$ as well. They act nontrivially
on $E$ by $C_G(E)=E\times R$. Their images in
$\Gamma_v$ are involutions in a single class by
(1), since each on the binary three-space is a
nonidentity rank-one change and all such involutions
are conjugate by a basis choice. Here every element
of $S$ fixes $v$. For each involutory action on
$E$, the image of its difference from the identity
equals its kernel, by §1. Thus any two involution
lifts over that action modulo $R$ are conjugate by
$E$. Finally lifts through the odd $R$ are conjugate
by Sylow conjugacy in a group of twice odd order.

## 3. The whole centralizer of $v$

We prove $H=H_v\le N$. Consider the conjugates
$E_i$ of $E$ under $H$, with stabilizers
$B_i=N_H(E_i)$. Every $E_i$ contains $v$.

Two distinct $E_i$ meet only in $\langle v\rangle$.
Indeed (1) gives transitivity at each on the planes
through $v$. The normalizer of each such plane in
$H$ stabilizes $E_i$, by conjugating from $V$ and
using SharedLocal (6). If two $E_i$ had a common
plane through $v$, a transporter between them
could be adjusted at the target to preserve that
plane, which is impossible.

Any unattached involution in $B_i$ lies in $E_i$,
by adjoining it to $E_i$ in a two-group. Nor can
two distinct stabilizers share an attached involution
$t$. Indeed its fixed plane in either $E_i$ has
order four by §1. Both planes would lie in the
component at $t$ by §1, and both contain $v$.
But an involution in $A_5$ belongs to just one
Sylow four. Hence two distinct $B_i$ have only
$v$ as a common involution.

There is a useful further restriction. For
$a\in E_i-\langle v\rangle$ and
$b\in E_j-\langle v\rangle$ with $i\ne j$, the
product $ab$ has **odd order modulo $\langle v\rangle$**.
Indeed its two-part $d$ is inverted by $a$, so
$\langle a,d\rangle$ is a two-group. The element
$ad$ is conjugate to $b$ in the dihedral group
$\langle a,b\rangle$ since $d$ can be taken to
be an odd power of $ab$. Thus $a,ad$ are both
unattached and commute, since in any two-group
all such involutions lie in a common conjugate of
$E$. This gives $d^2=1$. If $d\ne1$ it centralizes
both $a,b$, so lies in both $B_i,B_j$: each of
$a,b$ belongs to a unique $E_i$ in this $H$-orbit.
Consequently $d=v$.

Finally suppose $w\in B_i\cap B_j$ with $w^2=v$.
On each of $E_i,E_j$ it induces an involution,
since $C_G(E)$ has no element of order four.
The image of its difference from the identity
equals its fixed plane there. Thus there is
$a\in E_i-\langle v\rangle$ centralizing $w$
and $b\in E_j-\langle v\rangle$ with $[b,w]=v$.
The latter inverts $w$. Then $ab$ inverts $w$,
contrary to its odd order modulo $\langle v\rangle$.

It follows that distinct stabilizers meet in
a group of two-part exactly two. Thus if $H$
does not stabilize $E$, the image of $N_H(E)$
in $H/\langle v\rangle$ is strongly embedded
there. The stabilizer has even image and distinct
conjugates have odd intersection. But the quotient
has at least two involution classes, since the
images of $e$ and $z$ cannot be conjugate.
Both lifts of the former are attached and both
lifts of the latter are unattached. This contradicts
II.1, proving $H\le N$.

## 4. The order contradiction

We may now use the transitive case at the end
of SharedLocal §4 to conclude $R=1$. Equations
(1), SharedLocal (3) and §1 give
$$
                |N|=40320,\qquad |H_v|=2688,\qquad
                |H_e|=480.
$$
For $H_e$ use $C_i=A_4$ and the odd-sign action of
$\alpha$, giving
$$
           H_e=(L_i\times U)\rtimes\langle\alpha\rangle .
$$
The class count of SharedLocal (8) for $v,e$
has $n_e=195$ also in this case. Indeed any
unattached involution in $H_e$ belongs to $L_i$.
An attached involution outside $L_i\times U$ has
the form $p u\alpha$, where $p\in L_i$ and
$u\in C_U(\alpha)=\langle e\rangle$ by squaring.
Its product with any member of $L_i$ cannot have
$e$ as a power. Every power projecting to the
identity on the five letters must have even exponent
by the sign, and then its $U$ coordinate is trivial.
This leaves exactly the earlier count.

In $H_v$ the unattached involutions are precisely
$E^\#$, since $H_v\le N$. The linear group on the
binary three-space has twenty-one involutions,
given by the choices of a nonzero vector and a
nonzero functional vanishing on it. Each has
exactly four involution lifts in $H_v$. Indeed
a lift has square in its fixed plane in $E$ and
one may correct the square using the full image
of the difference operator. These $84$ involutions
are all attached. As in SharedSmall §2, for each
such element precisely four members of $E^\#$
have commutator $v$, giving $n_v=336$.

The two classes exhaust all involutions, so
$$
         |G|=2688\cdot195+480\cdot336=685440=17\cdot40320 .
$$
The coset action on $N$ is faithful of degree
seventeen. As in [SharedSmall §2](SharedSmall.md),
the normalizer of a Sylow seventeen-group has order
$17d$ with $d\mid16$. But $40320/d\equiv1\bmod17$
would require $d\equiv13\bmod17$. This excludes
the remaining case without an exchange.

## 5. Independent finite check of the action

The proof in §2 uses only orbit sizes. The additional
[small replay](shared_action.py) enumerates the possible
linear lifts of the new three-cycle. With binary basis
$v,z,f,(0,\omega,0)$ a suitable power has columns
$1,4+a,6+b,8+c$ with $a,b\in\{0,1\}$, $0\le c<8$.
Use the inverse for the other orientation and take
a power killing a possible two-part in the kernel
of restriction to the three-space $F$. Among the
sixteen order-three choices, twelve generate the
full group of order $20160$ with the two shears,
squaring and the simultaneous multiplier. Four
generate groups of order $2520$. The full linear
group has too large a two-part. The replay deliberately
omits the independent multiplier on $r$, checks
that each permutation is linear, and rejects singular
and nonlinear examples. It uses only Python 3 and
the displayed four-space.
