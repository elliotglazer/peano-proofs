# Two unitary lines with a common circle

## 1. A subgroup centralizing a pair

Take the reflection case of [UnitaryLines §3](UnitaryLines.md).
Thus $y,z$ are commuting involutions at $i,j$, with
$y$ defining a unitary line and $z$ acting on that line by a
reflection. Put
$$
       B=\langle y,z\rangle,\quad E=A\times B,\quad
       A=A_i,\quad C=C_G(A),\quad M=\langle A_i,A_j\rangle.
$$
All three nonidentity members of $B$ belong to $Y$ since
they fix two points. They centralize $M$ and their lines
meet pairwise in its circle $c$, the fixed set of $B$.
For every $u\in B^\#$ the other two nonidentity members
act on $\Delta_u$ as reflections, since they cannot act
trivially by UnitaryLines (3). On this line let $Q_u$
be the root group at $i$. The pair torus in $M$ acts
by the full scalar group on $A$ and centralizes $B$.

Use the coordinates of UnitaryLines §1 on $\Delta_y$,
chosen so that $z$ acts as $\tau$ by a norm-one scalar
change. The centralizer of $\tau$ in $Q_y$ is $A$, and
in the dihedral pair group it is $\langle\tau\rangle$.
By UnitaryLines (1),(3) this gives
$$
                              C_G(E)=E.                        \tag{1}
$$
Consider the kernel $S$ of the induced action
$N_C(E)\to\mathrm{GL}(E/A)$. It acts on $E$ by shears,
fixing $A$ pointwise. Every shear fixing $y$ is realized
by an element of $Q_y$. In fact for $x=U(v,w)$ with
$v\in k$, we have
$$
                    [x,z]=U(0,v^2)=x^2.
$$
This follows by $w+\bar w=v^2$ and the product law
of UnitaryLines §1. Those elements and $E$ realize the
entire kernel of evaluation at $y$. The same applies
at $z$ and $yz$. Consequently $S$ is a 2-group of
order $4q^3$, and
$$
       S/E\simeq A\oplus A,\qquad sE\mapsto(d,e)=([y,s],[z,s]).
                                                                    \tag{2}
$$
We identify $A$ additively with $k$.

All squares in $S$ belong to $A$. If $d,e$ are independent
over the binary field, the element $s$ fixes no member
of $E-A$ and $s^2\in E$. In the dependent case it
centralizes some $u\in B^\#$, so is a product of
an element of $Q_u$ as above with an element of $E$.
The assertion then follows by squaring and using $[S,E]\le A$.

## 2. The square map and a larger normalizer

In the elementary abelian group $V=S/A$, lift the two
coordinates $d,e$ by the corresponding root elements in
$Q_z,Q_y$. These lifts are linear modulo $A$ since
the first root parameter is the unique square root of
the shear parameter. In coordinates $(d,e,a,b)$,
where the last two entries give the factor $y^az^b$ with
$a,b\in\mathbf F_2$, the square map is
$$
               Q_*(d,e,a,b)=(1+a)d+(1+b)e+\sqrt{de}.         \tag{3}
$$
Indeed the two axes square to their own parameters.
The lifts are invariant as subspaces under the pair
torus in $M$, since it preserves $Q_y,Q_z$, centralizes
$B$ and stabilizes $A$. Its full scalar action on $A$
forces the binary bilinear cross term to be $h\sqrt{de}$
for some $h\in k$. To see this, write the form in the
monomials $d^{2^s}e^{2^t}$ with $0\le s,t<n$. The only
sum $2^s+2^t$ congruent to 1 modulo $q-1$ is $q$.
For equal $d=e$ the lift in $Q_{yz}$ gives square $d$
and has last two coordinates zero. Indeed its image
modulo $A$ is an invariant linear lift for the diagonal
shear module, and any difference of such lifts would
map this nontrivial scalar module to the trivial $B$.
Thus $h=1$. Commuting with $y,z$ supplies the other terms.

The group $N_C(\langle A,y\rangle)$ induces all $q$
translations on $yA$ by (2). Its kernel $C_C(y)$ has
Sylow 2-subgroup $Q_y B$ of order $4q^3$ by
UnitaryLines (1),(3). In particular $S$ lies properly
in a 2-subgroup of order $4q^4$ in this normalizer.
We can take that 2-subgroup to be $Q_y S$ as a product
of sets. Indeed in a Sylow subgroup over $S$ its intersection
with $C_C(y)$ contains $Q_y$ by normality there and
contains $B$. Now apply normalizer growth inside this
Sylow subgroup. It supplies
$$
                    x\in Q_y-S,\qquad x\in N_C(S).
$$
Write $x=U(v,w)$. Then $v\notin k$. The induced action
on $V$ fixes $y$ and the entire $e$ axis, since
$Q_y/A$ is abelian. It sends $z$ to $z$ plus the
vector on the $e$ axis with parameter
$c_0=(v+\bar v)^2\ne0$. Indeed $[z,x]\in Q_y$ has
first root parameter $v+\bar v$. By conjugating under
the torus in $M$ every $c_0\in k^\times$ occurs.

The map preserves (3) and its polarization. Pairing with
$y$ keeps the coordinate $d$ unchanged. The image of
$(d,0,0,0)$ is therefore $(d,f(d),a(d),b(d))$.
Pairing with the $e$ axis gives $b(d)=0$, and with
the image of $z$ gives $f(d)=\sqrt{c_0d}$. Preserving
the square gives for every $d\ne0$
$$
               a(d)=\sqrt{c_0/d}+(c_0/d)^{1/4}\in\mathbf F_2. \tag{4}
$$
As $d$ varies the right side ranges over the trace-zero
subspace, by the map $u\mapsto u^2+u$. Thus $q=4$.

## 3. The three binary planes when $q=4$

Consider the three scalar forms obtained by applying
$\operatorname{Tr}_{k/\mathbf F_2}(\lambda\,\cdot)$ to the
polar map of (3) for $\lambda\in k^\times$. Their radicals
are the binary planes
$$
       R_t=\langle y+(0,t,0,0),\ z+(t,0,0,0)\rangle,\qquad
                                t=\lambda^{-1}.               \tag{5}
$$
Here $y,z$ denote their own images in $V$. For example the
coefficients at the test variables $d',e'$ give
$\lambda^2 e+\lambda a=0$ and $\lambda^2 d+\lambda b=0$.
The tests against the last two coordinates then hold since
the trace of 1 is zero. The three planes are in direct sum.
Indeed on the first displayed generators a relation needs
an even number of the three parameters with sum zero, which
is impossible for distinct nonzero parameters unless the
relation is empty. The other three generators lie on disjoint
coordinates and have the same independence. In particular
$y$ is the sum of the three first generators and $z$ the
sum of the three second generators.

The normalizer $N_C(S)$ acts on these planes, each with
the displayed basis. The elements $x$ of §2 fix the first
generator on every plane and add it to the second precisely
when $c_0\ne t$, by (4) with $d=t$. They therefore realize
each two-plane support of the first elementary transvection.
Interchanging $y,z$ gives each two-plane support of the
other transvection. This interchange needs no group element
swapping them. The argument of §2 applies with $Q_z$ in
place of $Q_y$, and the two chosen lift subspaces interchange
their roles. Commutators on supports meeting in one plane
give a 3-cycle on that plane and identity on the others,
by multiplication in $\mathrm{GL}_2(2)$. In particular
$$
                           27\mid |C|.                         \tag{6}
$$
Using the same 3-cycle on all three planes gives $y\to z\to
y+z\to y$ on their images in $V$. Correct the two lifts by
a shear in $S$ to obtain this exact cycle on $B^\#$.
The resulting element normalizes $B$ and hence preserves
its fixed set $c$. It centralizes $A$, so acts on
$c-\{i\}$ by a translation in $A$. Correct by that
translation, which centralizes $B$, to get the cycle
in $C_G(M)$ by UnitaryLines (4).

## 4. The second point and the orbit size

Put $D=C_G(M)$. It has Sylow subgroup $B$ by the
second point bound in UnitaryLines §3. Its involutions
are conjugate by the preceding cycle. Also
$$
               |C_D(y)|=20,\qquad C_D(B)=B .                 \tag{7}
$$
Indeed the induced group in (1) of UnitaryLines fixes
the second point and contains $T_0$ of order five and
the reflection induced by $z$. These already give the
whole pair group of order ten, with kernel $\langle y\rangle$.
The second assertion follows by centralizing the reflection.

We claim $27\nmid |D|$. First $O(D)$ is a 5-group. It is
generated by its centralizers of the three involutions by
coprime generation, and these have orders one or five by
(7). To justify the prime assertion even without assuming
nilpotence, take a $B$-invariant Sylow subgroup for any
odd prime in $O(D)$ by the coprime Sylow theorem of
[I.2](../../OddOrder/02-solvable.tex). It is likewise
generated by its three fixed groups, giving only prime five.

Let $D_0=D/O(D)$. It has the same Sylow four and one
involution class. The involution centralizer has order
4 or 20 by odd fixed lifting. A nontrivial normal
2-subgroup contains the full Sylow group by conjugacy,
so then the quotient by that Sylow group has order
dividing six. Indeed the centralizer of the Sylow in
$D_0$ is the Sylow itself by (7) and odd fixed lifting
for the four. Otherwise a minimal normal subgroup of
$D_0$ is a product of nonabelian simple groups. It
contains the Sylow subgroup by conjugacy, and only one
factor is possible by the four-group lower bound for
nonabelian simple groups. Write this simple subgroup
as $J$. Its involutions are conjugate in $J$, either
by [III.5](../../RankTwo/05-four.tex) or directly by
the Sylow normalizer and transfer. Hence
$D_0=JC_{D_0}(y)$ and $[D_0:J]$ divides five.

By [III.8](../../RankTwo/08-four-recognition.tex),
$J$ is $\mathrm{PSL}_2(s)$ with Klein Sylow subgroup.
In the even parameter case $s=4$. At odd $s$ its
involution centralizer has order $s-1$ or $s+1$, hence
4 or 20 by (7). The possibilities with $J$ simple are
$s=5,19$ since 21 is not a prime power. The 3-parts
of the three possible orders are at most nine. This
proves the claim.

The orbit $\mathcal O=j^C$ off $i$ now has size
$h=|C:D|$ by UnitaryLines (4), divisible by three by
(6) and the claim. It contains all $q^3=64$ points of
$L-\{i\}$ by $Q_y$. Take the ordered orbital of $(i,j)$
under $G$. Its fiber at $i$ is still $\mathcal O$, since
$N_G(A)/C$ has odd order dividing $|\mathrm{GL}_2(2)|$,
and the pair torus from $M$ realizes its full order
three while fixing $j$. For each point of $L$ its fiber
therefore contains the other 64 points of $L$ by
transitivity of $K_L$ on that line. Count the orbital
pairs from $L$ to its complement. The group $K_L$ is
transitive on this complement by FixedLines §3, so
$$
                       \frac{h-64}{3\cdot64}
$$
is an integer. This contradicts $3\mid h$ and excludes
the last unitary case.

The proof of (3) uses only the $n^2$ monomials of binary
bilinear functions on $k^2$ and the polynomial root bound.
The calculation at four is on three two-dimensional
spaces, with no enumeration of groups. The only
classification results used at the last step are those
in Parts I–III. All choices concern finite subgroups,
cosets, line sets and matrices bounded by the table
sizes as in FixedLines §3.
