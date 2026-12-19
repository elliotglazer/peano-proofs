# The common centralizer of the four

## 1. The quotient by the four

Continue [SharedSylow](SharedSylow.md), in either of
the alternatives of §9 there. Thus $V=Z(P)$ is a
Sylow four in the five-letter component $L_i$,
$U$ is a Sylow four in $C_i=C_G(L_i)$, and
$W=VU$. Write
$$
                    M=C_G(V),\qquad R=O(M).
$$
The result of this section is
$$
    |M/R|=192,\qquad RP/R\lhd M/R,\qquad M=R N_M(P).
                                                                   \tag{1}
$$
The action of a Sylow group on $V$ in SharedSylow
§§7–9 shows that $P$ is Sylow in $M$. In fact
the only permitted operations outside $P$ in those
conclusions involve field squaring.

In $\bar M=M/V$ the group $\bar P=P/V$ is elementary
abelian of rank four. Its normalizer induces precisely
the three maps
$$
                       (u,r)\mapsto(a u,a^{-1}r)
                       \qquad(a\in\mathbf F_4^\times).           \tag{2}
$$
Indeed its preimage is $N_M(P)$, and the action
fixes all of $V$. Use SharedSylow (6) and the two
independent multipliers. An exchange fixing $V$
pointwise would have exchange parity without field
parity, excluded there. The action in (2) is free
off zero. Thus for every $y\in\bar P^\#$ the
normalizer of $\bar P$ in $C_{\bar M}(y)$ centralizes
$\bar P$. Burnside transfer gives a normal odd
complement $Y_y$ in $C_{\bar M}(y)$.

For $y,z\in\bar P^\#$, every odd-order member of
$C_{\bar M}(z)$ lies in $Y_z$. This gives
$C_{Y_y}(z)\le Y_z$. By [I.4, c04:completion](../../OddOrder/04-uniqueness.tex)
at two, $D=\langle Y_y:y\in\bar P^\#\rangle$ is odd.
In detail, on any three-space this follows by I.4
with odd solvability supplied by I.11. For an arbitrary
$y$, generation of $Y_y$ by its fixed groups under
the three nonzero members of a four in that three-space
already places it in the same completion. The assertion
therefore holds on the whole four-space.

The group $N_{\bar M}(D\bar P)$ contains every
$C_{\bar M}(y)=Y_y\bar P$ and the whole normalizer
of $\bar P$. If it were proper, it would contain the
centralizers of all its involutions by Sylow conjugacy.
This makes it strongly embedded. Indeed two distinct
cosets fixed by an involution would give, after
conjugating a Sylow group on each side, a conjugation
between members of $\bar P$ outside the subgroup.
Such a conjugation is a product of one in the normalizer
of $\bar P$ and one centralizing the target, by matching
Sylow subgroups in the target centralizer. This is
impossible. Strong embedding gives a single involution
class by [II.1](../../Embedding/01-reduction.tex);
here the orbits have length three by (2) and the
same fusion argument.

Thus $D\bar P\lhd\bar M$. Its odd core $D$ is
characteristic, and every normal odd subgroup of
$\bar M$ lies in $D$ by four-group generation.
Consequently $D=O(\bar M)$ and $\bar M=D N_{\bar M}(\bar P)$.
The inverse image of $D$ in $M$ has central Sylow
group $V$, so splits as $V\times R$ by transfer.
The centralizer of $\bar P$ has no further odd
part since it is in each $C_{\bar M}(y)$.
For instance a Sylow odd complement there is
contained in $D$ by the central Sylow transfer test.
This proves (1) using (2).

## 2. Taking the odd core at an attachment

For $t\in U^\#$ the full centralizer $H_t=C_G(t)$
preserves $L_i$ by attachment. Therefore
$$
 O(H_t)=O(C_{C_i}(t))=C_{O(C_i)}(t)=C_R(t),\qquad
 R=O(C_i),\qquad C_i/R\cong A_4 .                               \tag{3}
$$
We prove each assertion, including the one involving
$O(C_i)$, without assuming that $U$ is normal.

A normal odd subgroup of $H_t$ centralizes $L_i$
by normality and trivial intersection. The subgroup
$C_{C_i}(t)$ is normal in $H_t$, proving the first
equality. Also $C_M(t)=V\times C_{C_i}(t)$ by the
letter centralizer of a regular four. Modulo $R$
the centralizer of $t$ in $M$ is a two-group,
since the nonidentity multipliers in (2) fix no
nonzero vector of $P/V$. Thus $O(C_{C_i}(t))$
lies in $R$. Conversely $C_R(t)$ is odd normal in
$C_M(t)$ and belongs to $C_{C_i}(t)$. Hence
$C_R(t)=O(C_{C_i}(t))$.

Four-group generation under $U$ now gives
$R\le C_i$. Since $C_i\le M$, the group $R$ is
normal in $C_i$. Conversely the fixed group of
$O(C_i)$ at each $t\in U^\#$ is contained in
$O(C_{C_i}(t))$, so the same generation proves
$O(C_i)\le R$. Finally $C_i/R$ embeds into $M/R$
and has Sylow four, necessarily normal there by (1).
Its order divides twelve by (1). It has a rotation
on $U$ supplied by the multiplier on $u$ in
SharedSylow §6. More explicitly a representative
in $N_G(W)$ can be chosen to preserve $U$ and to
fix $V$ pointwise, hence lies in $V C_i$. This
proves the last assertion of (3).

It follows that $R$ is independent of the choice
of Sylow four $V$ of $L_i$. Also it equals $O(C_k)$
for every component $L_k$ containing $V$ as a Sylow
four. Thus
$$
                  N_i\le N_G(R),\qquad N_G(V)\le N_G(R).
                                                                  \tag{4}
$$

## 3. Centralizing the opposite four-space

Write $W'$ for the other elementary group of order
sixteen in $P$. Then
$$
           [W',R]=1,\qquad C_G(W')=W'\times R.                 \tag{5}
$$
Choose a rotation $c\in L_i$ normalizing $V$ and
acting on $W$ by $(u,v)\mapsto(u,\omega v)$.
It centralizes $R$ by (3). The group $N_G(V)$
normalizes $RP$ since $P$ projects onto the normal
Sylow subgroup of $M/R$. We claim that on $RP/R$
modulo the image of $V$, the action of $c$ has
displacement space precisely the image of $W'$.

To see this, adjust $c$ to normalize $P$ by (4)
of SharedSylow using an element $d\in T$. Here
$T\le R$, because the image of $C_G(W)$ in $M/R$
centralizes $U$ and so is a two-group by (2).
Thus the action on $RP/R$ was unchanged. The
adjusted action has the indicated displacement space
by SharedSylow §§3,7. This proves the claim.

Both $[RP,c]$ and $V$ centralize $R$. For the first
assertion use normality of $R$ in $N_G(V)$ and
centralization by $c$. Consequently $W'\le C_G(R)R$.
Its two-elements therefore induce inner automorphisms
of the odd group $R$, necessarily trivial. This gives
the first assertion of (5). The centralizer of the
image of $W'$ in $M/R$ is that image itself, by
(2) and the commutator formula of SharedSylow §3.
This proves (5).

If an exchange is present then $P$ centralizes $R$
by (4), (5) and $P=WW'$. In the absence of an exchange
we have instead
$$
              N_G(V)\le N_G(W')\le N_G(R).                      \tag{6}
$$
Indeed $N_G(V)=R N_{N_G(V)}(P)$ by (1) and Sylow
conjugacy in $RP$. The second factor preserves $W'$
by the absence of an exchange. Now apply (5).

## 4. The case without an exchange

In this case put $E=W'$ and $N=N_G(E)$. Every
involution in $S$ outside $E$ is attached.
For $S=P$ this has been proved. For
$S=P\rtimes\langle\alpha\rangle$ suppose instead
that $\alpha$ is unattached. All involutions outside
$P$ are conjugate under $P$ by SharedSylow §8.
A conjugate in $V$ is impossible by the same
central-target argument as there. Namely $\alpha$
fixes an attached involution $a$ on the $u$ axis
and acts by an odd permutation on its component.
A map to a central target adjusted to take $a$
into $S$ would put the target in the component
at the image of $a$. That image must be in $W-V$
and all the corresponding components contain $V$.

A conjugate in $E-V$ is also impossible. Every such
element has centralizer in $S$ of order at least
sixteen by $E$, and the centralizer contains no
attached element since $C_W(x)=V$ for $x\in E-V$.
As $|C_S(\alpha)|=16$, a target among the proposed
conjugates with largest centralizer in $S$ has
Sylow centralizer in $G$. Adjusting the conjugation
to put $C_S(\alpha)$ into that centralizer is
impossible because of $a$. Thus no outside
involution fuses into $P$. Transfer of the quotient
sign at $\alpha$ contradicts perfectness.

Consequently $E$ is precisely the set of unattached
elements of order at most two in $S$. In particular
all fusion of subgroups of $E$ into $E$ is induced
by $N$. Indeed given a transport of $D\le E$ into
$E$, the transported $E$ and the original $E$ are
both contained in the centralizer of the target.
Put them together into a common Sylow group there
after adjustment in that centralizer. They must
then coincide, since in any Sylow subgroup of $G$
there are just fifteen unattached involutions.
This proves the fusion statement.

We will show in the next steps that
$$
                 C_G(v)\le N\quad(v\in V^\#).                   \tag{7}
$$
For later use, (7) forces $R=1$ if $N$ is
transitive on $E^\#$ and on the attached involutions
in $S$. Indeed $N_G(R)$
contains $N$ by (6) and $H_t$ by (4), for any
$t\in U^\#$. All attached involutions in $S$
are conjugate under $N$. This follows for $W-V$
from (1)–(2) of SharedSylow and (6), and when
$\alpha$ is present it will follow from the full
action on $E$ proved below. In any event every
unattached involution in $S$ will be covered by
(7) once $N$ is transitive on $E^\#$. If this
transitivity fails, centralizers of the additional
unattached class require separate treatment.

In the transitive case, every conjugation between
involutions of $S$ is realized by $N$ and the full
centralizers are contained in $N_G(R)$. Hence every
transporter between involutions in $S$ belongs to
$N_G(R)$. If this subgroup were proper it would be
strongly embedded by putting involutions into $S$
on the two sides. This is impossible since $G$
has at least two classes. Therefore $R=1$ by
simplicity and its odd order.

## 5. A counting identity

We use the elementary two-class counting argument
also called the Thompson order formula. We record
the version with any number of possible outcomes.
For distinct classes of involutions represented
by $x,y$, and for each involution representative
$z$, put
$$
 n_z=\#\{(a,b)\in (x^G\cap H_z)\times(y^G\cap H_z):
                            z\in\langle ab\rangle\}.
$$
Here $H_z=C_G(z)$. Since two involutions with
odd-order product are conjugate, each pair of
the two classes has a unique involution in the
group generated by its product. This involution
centralizes the pair. Counting first by the
pair and then by that involution gives
$$
               |G|=|H_x|\,|H_y|\sum_z n_z/|H_z|.               \tag{8}
$$

One count will occur several times. Let $x=v\in V^\#$
and $y=t\in U^\#$. Suppose
$H_t\le L_i\times C_i$. Each conjugate of $v$ in
$H_t$ lies in $L_i$, by the Sylow group $W$ there
and normality of the component. Each attached member
of $H_t$ has a nontrivial involution coordinate in
$C_i$. For the product in (8) to have $t$ as a
power this coordinate must be $t$, and the product
of the two remaining coordinates in $L_i$ must
have odd order. For each of the fifteen involutions
of $A_5$, thirteen of the fifteen choices of a
second involution give odd-order product. Only the
two others in its own Sylow four fail, by the
dihedral subgroup when the product is even.
The identity is also excluded as the second choice.
Thus $n_t=195$. Conversely all the choices counted
do give attached involutions after multiplication
by $t$, by the description of $W$ and conjugacy of
its choices of Sylow four in $L_i$.
