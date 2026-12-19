# A Sylow theorem for an outer five-letter section

## 1. Statement and interfaces

Write $m_2$ for elementary abelian rank at two. A four is
elementary abelian of order four. We write actions on the right,
$[x,u]=x^{-1}x^u$, and identify an inner automorphism of a
centerless group with its inducing element.

**Theorem OS.** Let $J$ be finite nonabelian simple, $\tau$ an
outer involutory automorphism and $F=C_J(\tau)$. Suppose

1. $F$ has a normal $A\simeq A_5$ mapping to the alternating
   factor of $F/O(F)=A_5$ or $S_5$, with $O(F)$ its odd core.
2. For a Sylow four $V$ of $A$, some automorphism centralizing
   $\tau$ and normalizing $V$ induces a transposition on $V^\#$.
3. In $\operatorname{Aut}(J)$ there is a subgroup normalizing
   $V$ and $E=\langle\tau\rangle V$ and transitive on $\tau V$
   by conjugation. It contains the order-three rotation of $V$
   from $A$.

Then one of the following holds, writing $S$ for a Sylow
2-subgroup of $J$.

* $m_2(S)\le2$.
* $|S|\le64$, with an elementary abelian subgroup of order sixteen.
* $|S|=64$ or $128$ and $S$ has a subgroup $U$ of order $64$ with
  $Z(U)=U'=V$ of order four up to conjugacy. The quotient $U/V$
  is elementary of order sixteen. For each nonzero functional
  $V\to\mathbf F_2$ the resulting alternating commutator form
  on $U/V$ is nondegenerate. Also $|C_J(V)|_2=64$,
  $|N_J(V)|_2=|S|$. At $|S|=128$ the normalizer realizes
  the full $S_3$ on $V^\#$ and $F/O(F)=S_5$.

Only very small Sylow groups need then be considered among
the fixed signed presentations. In particular a tag-3
certificate alone supplies a subgroup of rank four at all but
four indices by
[Rotation §1](../../HighRank/balance/Rotation.md). The
exceptions require separate checks below. No order information
or classification of $J$ is used in this theorem.

The transposition in hypothesis 2 may come from an external
action on the section. It need not belong to $J$. The
hypotheses at the small centralizer will be checked separately.
We include all Sylow restrictions because testing only the
order of $F/O(F)$ would drop the main constraint.

## 2. The first group of order sixteen

Write $D=C_J(V)$. Here

$$
              C_D(\tau)=V\times O(F).
              \tag{1}
$$

Indeed the centralizer of the regular four in $S_5$ is the
four itself, and the odd core centralizes $A$ by normality.
In the affine action of hypothesis 3 the stabilizer of the
origin contains a three-cycle. Its projection to the linear
group lies in $\mathrm{GL}_2(2)$ of order six. Hence the
image of the whole action has order divisible by twelve,
and its intersection with the four translations is nontrivial.
Rotation forces it to contain them all. They can all be
realized in $J$ itself. Commuting a nontrivial translation
lift with the rotation in $A$ gives a nontrivial translation
in the normal group $J$, then conjugate by rotations. Thus

$$
 D_1=\{x\in D:[x,\tau]\in V\}
 \longrightarrow V,\qquad x\longmapsto[x,\tau]
$$

is a surjective homomorphism with kernel (1), since $V$ is
central in $D$. Let $Q$ be a Sylow 2-subgroup of $D_1$.
Then $Q\ge V$, $|Q|=16$ and $Q/V\simeq V$ by that map.
Also $\tau$ normalizes $Q$.

We shall repeatedly use the following way of keeping the
action on $V$. The rotation and the transposition of
hypotheses 1–2 normalize $D_1$. A conjugation in $D_1$
brings each transported $Q$ back to $Q$ and may be chosen
in $O(F)$ since $D_1=O(F)Q$. Thus the corrected actions
centralize $\tau$, preserve $Q$, and still induce the whole
$\mathrm{GL}_2(2)$ on $V$. They need not form a complement.
The map $Q/V\to V$ above respects these actions.

Commutation in $Q$ gives an alternating bilinear map on
$Q/V$ with values in $V$. The exterior square of a binary
plane is a trivial module, whereas rotation fixes no nonzero
member of $V$. Thus $Q$ is abelian. Its square map $Q/V\to V$
is either zero or the isomorphism just obtained. The only
endomorphisms of a binary plane commuting with its full
linear group are zero and the identity, as follows by
fixing a nonzero vector and using its stabilizer. Consequently

$$
 \begin{array}{c|c}
 Q & \tau\text{ on }Q\\ \hline
 C_2^4 & (\tau-1)Q=C_Q(\tau)=V\\
 C_4^2 & \text{inversion}.
 \end{array}
 \tag{2}
$$

## 3. Elementary $Q$

Here $Q$ is Sylow in $D$. To see this first choose a
$\tau$-invariant Sylow 2-subgroup $R$ of $D$ containing $Q$,
by taking a Sylow subgroup through $Q\langle\tau\rangle$
in the extension by $\tau$ and intersecting with $D$.
If $Q<R$ then $N_R(Q)/Q$ has a nonidentity fixed element
under $\tau$. For a representative $x$ the element
$[x,\tau]\in Q$ is inverted, hence fixed and in $V$.
This puts $x$ in $D_1$, contrary to Sylow maximality of
$Q$ there.

Set $C=C_J(Q)$, $N=N_J(Q)$ and
$L=N/C\le\mathrm{GL}(Q)$. Then $C=Q\times O(C)$ by
centrality of its Sylow subgroup. For example transfer
to this central Sylow subgroup is the odd index power
map there, so its kernel is the odd complement.
Write $u$ for the action of $\tau$ on $Q$. The subgroup
$L$ is normalized by $u$, and

$$
 C_L(u)\ \text{acts faithfully on }V
 \text{ and contains a rotation }a .
 \tag{3}
$$

For this, every element of $C_L(u)$ lifts to $C_N(\tau)$.
Indeed modulo $O(C)$ the displacement of a lift lies in
$Q$ and is inverted by $\tau$, so belongs to
$V=(\tau-1)Q$. Correct it by a member of $Q$. The remaining
odd fiber has a fixed representative. Members of $C_N(\tau)$
centralizing $V$ belong to (1). Their $V$-factors act
trivially on $Q$. The odd factors do too, since they fix
both $V$ and $Q/V$ pointwise by the displacement map,
and the kernel of this pair of actions on $Q$ is a 2-group.
The rotation of §2 was corrected by $O(F)$ inside $J$,
so lies in $L$ and acts fixed-point-freely on $Q$ by
the two layers. This proves (3). Its order on $Q$ is
three since it acts as an element of $C_L(u)$.

### Eight letters for the action on $Q$

We recall the elementary realization
$\mathrm{GL}_4(2)=A_8$. On the exterior square of a
four-space take the quadratic form
$X_{12}X_{34}+X_{13}X_{24}+X_{14}X_{23}$ in the exterior
basis coordinates. It is preserved by elementary additions
by substitution and by basis permutations. The exterior
action is faithful, since preserving each decomposable
vector preserves its two-space, recovered by wedging with
vectors, and hence preserves their intersections.
This six-dimensional hyperbolic form is also the form on
the even subsets of eight letters modulo complements given
by half the size modulo two. Its polar form is intersection
parity and has zero radical on that quotient. There are
$35$ nonzero singular vectors. For the isometry, split off
a hyperbolic pair by taking a nonzero singular vector with
one pairing to one, adjusted to be singular by adding the
first if necessary. With $s$ zeros including zero in the
orthogonal complement of size $n$, the original number of
zeros is $3s+(n-s)$. Thus $36$ gives $s=10$ on the
four-space, then $3$ on the plane, proving the splitting.

The nonsingular vectors are the $28$ pairs. Their graph
of nonzero pairing is the meeting relation, whose maximal
cliques of size seven are exactly point stars since a
family without a common point is at most a triangle.
The pairs span, so all isometries are letter permutations.
The exterior image is perfect, since elementary additions
are commutators using a third coordinate. Its order is
$15\cdot14\cdot12\cdot8=20160$, giving $A_8$. The involution
$u$ acts with rank two after subtracting the identity,
a class of size $35\cdot6=210$ by choosing the common
kernel and image plane and the isomorphism from the
quotient. Thus $u$ is a double transposition. The
rotation $a$ has centralizer $\mathrm{GL}_2(4)$ of order
$180$ by the quadratic irreducible action. Hence it is
a single three-cycle, since a pair of three-cycles has
centralizer of order eighteen in $A_8$.

### The normal closure of the rotation

The conjugates of $a$ in $L$ generate the product of
alternating groups on the connected unions of their
supports. Indeed two alternating groups on overlapping
sets of at least three letters generate the alternating
group on the union. With two common letters use the
three-cycles through them. With one common letter,
transport a triple with two new letters under the
first group to get the same conclusion. The connected
union $S_0$ containing the support of $a$ is $u$-stable,
since $u$ normalizes $L$ and fixes $a$. On the three
letters of $a$ the action of $u$ is trivial. If $S_0$
contains a fourth fixed point, $C_L(u)$ contains $A_4$,
contrary to (3). If it contains both pairs of $u$ it
contains $u$ itself in $L$, also contrary to (3) since
$u$ fixes $V$ pointwise. Thus $|S_0|=3$ or $5$.

The stabilizer in $L$ of the first triple, if that is
$S_0$, has 2-part at most two. Indeed its pointwise
kernel there is $u$-invariant, and if even has an
involution fixed by $u$ by taking an invariant Sylow
subgroup and counting. This contradicts (3), since such
an involution commutes with $a$. There are at most two
components of size three. Even allowing them to be
interchanged gives $|L|_2\le4$.

At size five $L$ preserves $S_0$ and contains its $A_5$.
On the other three letters its projection is normalized
by the transposition induced by $u$. If even, it therefore
contains that transposition, by considering the subgroups
of $S_3$. Lift the transposition and adjust on $S_0$
by $A_5$ to get $u\in L$, impossible. Thus again
$|L|_2\le4$.

### Sylow maximality

Choose $P$ a $\tau$-invariant Sylow 2-subgroup of $N$,
so $Q\le P$ and $P/Q$ has order at most four and embeds
in $L$. If $P$ is not Sylow in $J$, choose a larger
$\tau$-invariant Sylow subgroup through it as above. In
its normalizer of $P$ take a nonidentity fixed coset
modulo $P$, represented by $x$. Then $Q_1=Q^x$ is
a different elementary sixteen, normal in $P$ and
$\tau$-stable. Indeed equality with $Q$ is excluded
by Sylow maximality inside $N$, and stability follows
from $[x,\tau]\in P$.

If $Q_1$ projects to order two on $P/Q$, that involution
is fixed by $u$. By (3) it acts nontrivially on $V$ and
also on $Q/V$ by the isomorphism given by $u-1$. Its
fixed space in $Q$ thus has dimension at most two,
although it centralizes the order-eight $Q_1\cap Q$.
Hence $P=Q Q_1$, $P/Q$ is an elementary four, and
$Z=Q\cap Q_1$ has order four and is central in $P$.
On each of the three binary planes

$$
                        Z,\quad Q/Z,\quad P/Q
$$

the action of $\tau$ is nontrivial. On $P/Q$ this
follows from (3), since an elementary four cannot inject
into $S_3$. On $Z$ or $Q/Z$ triviality would imply
$Z=V$ by (2), whence $P\le D$, already impossible.

A $\tau$-fixed coset modulo $P$ now gives a fixed
representative by correcting in these three planes,
starting from $P/Q$. In each layer the displacement
is inverted and so fixed, and every fixed vector equals
a displacement since the involution acts nontrivially on
a binary plane. The same lifting shows $|C_P(\tau)|=8$,
by two choices at every layer. Correcting $x$ gives a
larger fixed 2-group than allowed in $F$. Thus $P$ is
Sylow in $J$ and proves the second alternative.

## 4. Growing a homocyclic subgroup

Suppose now $Q=C_4^2$. We construct

$$
               A_i\cong C_{2^i}^2,\qquad i\ge2,\qquad
               A_2=Q,\qquad A_i[2]=V .
$$

At each step the subgroup is normalized by $\tau$,
and the automorphisms centralizing $\tau$ and normalizing
$A_i$ induce the whole $\mathrm{GL}_2(2)$ on $V$. Here
$A_i$ denotes an abelian group, distinct from the
alternating groups in the statement. At $i=2$ these
assertions hold by §2. The action of $\tau$ on $A_i$
is scalar, either inversion or multiplication by
$-1+2^{i-1}$, with inversion at $i=2$.

We give the growth step in detail. Write $A_i=T$,
$C=C_J(T)$ and
$$
                  W=\{x\in C:[x,\tau]\in T\}.
$$
The displacement is a homomorphism on $W$ into $T$,
since $T$ is central in $C$. The kernel is $C_C(\tau)$
and has Sylow subgroup $V$ by (1). On $T$ the image is
$2T$ by the scalar description. If $T$ is not Sylow
in $C$, a $\tau$-invariant Sylow subgroup of $C$ contains
a nonidentity fixed coset modulo $T$, so $W$ has
2-part larger than $|T|$. The displacement image
thus contains more than $2T$. It is invariant under the
normalizing action on $T$ and is all of $T$, since
$T/2T$ identifies with $V$ by multiplication by $2^{i-1}$.
In particular $\tau$ acts by inversion on $T$, as it
inverts every displacement.

Let $T_1$ be Sylow in $W$. The kernel of displacement
is $V$ times its odd core by (1), and $W$ is the product
of this odd core with $T_1$, since the displacement image
is a 2-group. Thus the actions of $\mathrm{GL}_2(2)$ on
$V$ can again be realized while preserving $T_1$ and
centralizing $\tau$, by Sylow conjugacy corrected in that
odd core. Moreover $T_1$ contains $T$ centrally, is
$\tau$-invariant and $T_1/T\simeq T/2T$ by displacement.
The alternating commutator into $T$ is consequently zero.
It has values in $V$ by bilinearity and is fixed under
the rotation, as in §2.

Write $T_1$ additively. For $x\in T_1$, put
$q=[x,\tau]\in T$. Then $2x\in T$ and
$-2x=2x+2q$, so $2x=-q$ modulo $V$. The squares thus
map onto $T/2T$ since $V\le2T$, giving $2T_1=T$.
Taking two lifts of a basis modulo $2T$ under doubling
gives two generators of $T_1$ of order $2^{i+1}$, by
successively doubling to see generation of $T$, then
using $T_1/T$. Hence $T_1\cong C_{2^{i+1}}^2$ by order.
The endomorphism $1+\tau$ on $T_1$ factors through
$T_1/2T_1$ into $V$ and commutes with all the adjusted
actions above. It is either zero or multiplication by
$2^i$ by the plane argument of §2. This proves the
claimed scalar condition at the next step.

Repeat up to the first $T=A_i$ which is Sylow in
$C=C_J(T)$. The process terminates by strict order
growth. Again $C=T\times O(C)$ since the Sylow
subgroup is central.

## 5. The terminal normalizer

Put $N=N_D(T)$, $P=N/O(C)$. Since $N$ centralizes
$V$, the group $N/C$ acts on $T$ as a subgroup of the
matrices congruent to the identity modulo two. This is
a 2-group, using successive reductions modulo powers
of two. Thus $P$ is a 2-group, containing $T$ normally.
All the correcting actions above act on $P$. We have

$$
                   C_P(\tau)=V
$$

by (1) and lifting fixed elements through the odd kernel.
Since $\tau$ is scalar on $T$ it acts trivially on
$P/T$. Consequently $[x,\tau]\in T$ for $x\in P$
and the map

$$
           P/T\longrightarrow T/2T,\qquad
                  xT\longmapsto [x,\tau]+2T
                  \tag{4}
$$

is an injective homomorphism. Indeed conjugation on $T/2T$
is trivial, and any displacement in $2T$ can be cancelled
by a displacement from $T$, giving a representative in
$V$. By irreducibility, (4) is either trivial or surjective.
If surjective then $\tau$ inverts $T$, since it inverts
all displacements.

Suppose (4) is surjective. The conjugation action of
$P/T$ on $T$ is faithful. Choose the greatest $k<i$
such that all its matrices are congruent to the identity
modulo $2^k$, so $k\ge1$. With $v$ the vector from (4)
corresponding to $xT$, the leading term

$$
                \alpha_x=1+2^k M_v\pmod {2^{k+1}}
$$

is additive in $v$ and equivariant for the full linear
group on $T/2T$. Each nonzero $M_v$ is invertible
and not idempotent. Here is the calculation. For basis
$e,f$, the matrix $M_e$ commutes with the transvection
fixing $e$, so has form
$\left(\begin{smallmatrix}a&b\\0&a\end{smallmatrix}\right)$.
Swapping the two coordinates gives $M_f$. The sum
$M_e+M_f$ must be conjugate to $M_e$ since $e+f$
is nonzero. Thus $b=1$ and $a=1$ by nontriviality and
determinants, proving the assertion.

If $i\ge3$, the equality $\alpha_x^2=1$ excludes $k=1$
by reduction modulo eight, which would give $M_v^2=M_v$.
For $k\ge2$, squaring and reducing modulo $2^{k+2}$
shows $k=i-1$. Indeed if $k+2\le i$, only $2^{k+1}M_v$
survives above the identity. Hence
$C_T(x)=2T$ for $x\notin T$, and $x^2\in 2T$.
But for $q=[x,\tau]\notin 2T$ and $b=x^2\in T$ one has,
in the additive notation of $T$,

$$
                   -b=b+\alpha_x(q)+q .
$$

Reduction modulo $4T$ contradicts $q\notin2T$. Therefore
surjectivity is possible only for $i=2$.

At $i=2$ all elements of $P$ have square in $V=2T$ by
the same centralizer calculation. Thus $P/V$ is elementary
of order sixteen, $|P|=64$ and the commutator pairing
has values in the central four $V$. For each nonzero
functional on $V$ the induced alternating form on $P/V$
is nondegenerate. Indeed $T/V$ is isotropic of dimension
two, and commutation with each $x\notin T$ maps $T/V$
onto $V$ since $M_v$ is invertible. This gives a perfect
pairing between $T/V$ and $P/T$. In particular
$P'=Z(P)=V$.

## 6. Sylow maximality in the homocyclic case

If $P=T$, then $T$ is Sylow in $D$, by normalizer
growth. Otherwise choose $U$ a $\tau$-invariant Sylow
subgroup of $N$, containing $T$ and mapping isomorphically
to the $P$ just obtained. We claim $U$ is Sylow in $D$.
Choose a $\tau$-invariant Sylow subgroup of $D$ through
$U$. If larger, take $x$ in it normalizing $U$ with
$x\notin U$ and $[x,\tau]\in U$. This is again the
fixed-coset argument. Then $x$ induces on $U/V$ a
linear map commuting with $\tau$, since inner
automorphisms of $U$ act trivially there. But on this
space the fixed subspace of $\tau$ is precisely $T/V$
by (4) and inversion on $T$. Therefore $x$ normalizes
$T$, contradicting the choice of $U$.

Write $R$ for the resulting Sylow subgroup of $D$,
either $T$ or $U$. Choose a Sylow subgroup $S$ of $J$
containing $R$. The group $N_S(V)$ has $R$ as a normal
subgroup of index at most two since $D=C_J(V)$ and
$\mathrm{GL}_2(2)$ has 2-part two.

If $R=T$, the subgroup $T$ is characteristic in
$N_S(V)$. Otherwise a second abelian subgroup of the
same order would meet $T$ in index two, centralized by
an element outside $T$ inducing a transposition on
$V$. Such an element fixes at most $2^i$ elements on
$T=C_{2^i}^2$, since the difference from the identity
has a unit entry. This is less than $2^{2i-1}$.
Consequently $V=T[2]$ is characteristic in $N_S(V)$.
If $R=U$, any automorphic image $U_1$ of $U$ in
$N_S(V)$ meets it in index at most two. The commutators
in the intersection generate $V$. Otherwise the image
of the intersection in $U/V$ would be totally isotropic
for some nonzero central functional despite having
dimension at least three. Hence $U_1'=V$, so $V$
is characteristic in this case too.

Normalizer growth gives $N_S(V)=S$. In the abelian
case a four inside $T$ is $V$, and an element outside
$T$ acts nontrivially on it. Thus $m_2(S)\le2$. In
the other case $|S|=64$ or $128$. At order $128$ the normalizer
realizes $S_3$ by the rotation and $S$. Choose $S$
$\tau$-invariant through $U$ as before and $x\in S-U$.
Then $[x,\tau]\in U$ is inverted by $\tau$, so its
image on $U/V$ is fixed, whence $[x,\tau]\in T$.
All of $T$ consists of displacements on $U$, by (4)
and $|U:C_U(\tau)|=16$. Multiplying $x$ on the left
by a suitable element of $U$ cancels its displacement.
Indeed the conjugation by $x$ preserves $T$ by the
linear fixed-subspace argument above. This gives
$|C_S(\tau)|=8$, as claimed. The proof of OS is complete.

## 7. Bounds and verification

These are finite table arguments in $I\Sigma_1$ as in
[Part I, Chapter 1](../../OddOrder/01-arithmetic.tex).
For $n=|J|$, one may enumerate $n^n$ candidate maps for
automorphisms, and subgroups of the resulting table on
at most $n^n$ elements by masks. Odd-kernel corrections
use fixed representatives in invariant fibers of odd
cardinality. A Sylow subgroup containing a specified
invariant 2-subgroup is chosen in the semidirect product
with the automorphism and intersected with the normal
group. Central Sylow subgroups split off via
[Part I, Chapter 2](../../OddOrder/02-solvable.tex),
or the transfer argument of §3. All matrix tests in §3
use dimension at most six over the binary field.
The tower of §4 increases subgroup size by four at
each step in the original $J$, so $i\le n$ and even
the residues in §5 are bounded by $2^n$. The two
generators at a growth step are actual elements of
$J$, and all their power comparisons use the group
table. No unbounded classification of 2-groups or
automorphism groups enters the argument.
