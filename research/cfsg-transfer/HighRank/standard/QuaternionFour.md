# A quaternion obstruction to a four in the centralizer

## 1. Statement and scope

**Theorem QF.** Let $G$ be finite nonabelian simple and
$L\le G$ quasisimple. Write $S=L/Z(L)$, $C=C_G(L)$
and $N=N_G(L)$. Suppose
$$
   |Z(L)|\text{ even},\qquad
   S\text{ has dihedral Sylow two-groups, allowing a four},
   \qquad N_G(C)=N,\qquad |C\cap C^g|\text{ odd for }g\notin N.
$$
Then $r_2(C)=1$.

This includes every standard component with generalized
quaternion Sylow two-groups. The obstruction requires
no choice among components by maximality, and no order
bound on other simple sections. The proof of existence
of an intersecting four uses only the first part of
[Four §2](Four.md) concerning a central involution.
In particular we do not assume that $L$ itself has a
noncentral involution.

## 2. The Sylow group of the cover

Let $Q$ be Sylow at two in $L$ and let $B=Q\cap Z(L)$.
Then $B\le Q'$ by transfer from the perfect group $L$
to $Q/Q'$. On $B$ transfer takes the $[L:Q]$-th
power, prime to $|B|$. The quotient $Q/B$ is a
dihedral Sylow subgroup of $S$, of order $2n$, with
$n\ge2$ a power of two.

Take lifts $r,s$ of a rotation of order $n$ and a
reflection generating the quotient. They generate
$Q$ with $B$. The commutator $[r,s]=r^{-1}r^s$ belongs
to $r^{-2}B$ and is inverted by $s$ since $s^2\in B$.
Its cyclic group is therefore normal and equals $Q'$.
Since $B$ is central and nontrivial, this proves
$B=\langle z\rangle$ of order two. The involutions in
$S$ are conjugate by [III.9](../../RankTwo/09-columns.tex#L88)
in the case of order at least eight,
or directly by the two outcomes of
[III.14, r14:dihedral](../../RankTwo/14-dihedral.tex#L561).
For $A_7$ they are doubles. In $\operatorname{PSL}_2(q)$
they come from determinant-one trace-zero matrices
with the same characteristic polynomial, conjugate by
a determinant-one matrix by the norm or split torus
adjustment of [III.8](../../RankTwo/08-four-recognition.tex).

Suppose $n\ge4$. Since the image of $Q'$ has order
$n/2$, the commutator has order $n$. Its $(n/2)$-th
power equals $r^{-n}=z$. Thus the involution in the
rotation group lifts to order four. Every involution in
$Q/B$ has lifts of order four in $Q$. Indeed conjugacy
in $S$ identifies their lifts up to central factors,
which for two-elements can only be $1$ or $z$.
For $n=2$ all three nonidentity elements again have
the same lift square. If this square were $1$, $r,s$
and $rs$ would all be involutions, contradicting
$Q'\ne1$. Thus in both cases
$$
                 r^n=s^2=(rs)^2=z,\qquad r^s=r^{-1}.
$$
So $Q$ is generalized quaternion and $z$ is the
unique involution of $L$. Conversely a generalized
quaternion Sylow group in a perfect cover with even
center has this dihedral quotient at two. For a perfect
group with quaternion Sylow group the unique Sylow
involution is isolated, so
[III.1, r01:isolated](../../RankTwo/01-isolation.tex#L795)
puts it in the center modulo the odd core. In a
quasisimple group the odd core is central, and the
perfect-group displacement argument makes the
involution central. Thus the even-center hypothesis
in this converse is automatic.

## 3. A four normalizing another attachment

Index conjugates $L_i$ by points $i$ and use
$C_i,N_i,z_i$ with the corresponding meanings.
Every involution of $C_i$ is attached only to $i$
by odd intersections. Its centralizer fixes $i$.
In particular
$$
                            N_i=C_G(z_i).
$$
Suppose $r_2(C)\ge2$ and no four lies in $C_i\cap N_j$
for different points. Each $C_i$ contains an involution
$b$ distinct from $z_i$. No such $b$ commutes with an
involution attached elsewhere. If it did, $b$ would
belong to the normalizer of the other point. The
involution there would also normalize $L_i$, hence
centralize $z_i$. This puts the four
$\langle b,z_i\rangle$ in the forbidden intersection.

Now let $j\ne i$ and $y=z_j$. The elements $b,y$
are not conjugate, since $z_i$ is intrinsic to its
attachment and the attachment is unique. Thus $by$
has even order. Its involution power $w$ centralizes
$b,y$. It differs from $b$ by noncommutation of $b,y$.
Then $bw$ is conjugate to $b$ or $y$ by the dihedral
calculation and so is attached. Since it commutes
with $b$ it is attached at $i$. Hence $w=b(bw)$ lies
in $C_i$, and $y$ fixes $i$ by centralizing $w$.
Allowing $i$ to vary shows that $y$ fixes all points.
There is more than one point since $L$ cannot be normal
in $G$ with nontrivial center. The action is faithful
by simplicity. We have obtained the promised four
$$
                           U\le C_i\cap N_j,\qquad i\ne j .
$$

## 4. The fixed groups in a quaternion Sylow subgroup

The four $U$ acts faithfully on $L_j$ by odd intersection,
and faithfully on $S_j=L_j/Z(L_j)$ by perfectness.
It normalizes a Sylow two-subgroup $Q$ of $L_j$ by
parity on their number. For $u\in U^\#$ the subgroup
$C_Q(u)$ lies in $N_i$ because $u$ is attached at $i$.
Consequently
$$
                  [U,C_Q(u)]\le C_i\cap Q=1 .                \tag{1}
$$
Indeed the only involution of $Q$ is $z_j$, attached
at $j$. Thus the three fixed groups $C_Q(u)$ all
equal $C_Q(U)$.

Choose a $U$-invariant cyclic subgroup $R$ of index two
in $Q$. It is unique for $|Q|\ge16$. In order eight
there are three choices, so one is invariant. Put
$m=|R|\ge4$. If the action on $R$ were faithful,
$m\ge8$ and the three nonidentity elements of $U$
would induce all three nonidentity units whose squares
are $1$ modulo $m$. These are
$$
                    -1,\quad 1+m/2,\quad -1+m/2 .
$$
Indeed in the product of the two adjacent even integers
$x-1,x+1$ for odd $x$, one has two-part exactly two.
This gives $x\equiv\pm1\bmod m/2$. Inversion and
powering by $1+m/2$ have respectively $2$ and $m/2$
fixed elements of $R$, contradicting (1). Thus some
$u\ne1$ centralizes $R$, so all of $U$ centralizes it.

The automorphisms of $Q$ fixing $R$ pointwise form
a cyclic group. On choosing $s\in Q-R$, their only
freedom is $s\mapsto r^k s$ for a generator $r$ of $R$,
with composition adding exponents modulo $m$.
Some nonidentity element of $U$ now fixes all of $Q$,
so by (1) the entire four does.

## 5. The obstruction in the simple quotient

No nonidentity element of $U$ can induce an inner
automorphism on $S_j$. Such an action lifts to
conjugation by an element of $L_j$, since a possible
central displacement on this perfect group is trivial.
Take the two-part of the conjugating element. It still
induces the same involutory action and centralizes $Q$,
so lies in $Z(Q)=\langle z_j\rangle$, a contradiction.

By [III.14](../../RankTwo/14-dihedral.tex#L561) either
$S_j=A_7$ or $S_j=\operatorname{PSL}_2(q)$ with $q\ge5$
odd. In the first case the outer group has order two,
impossible for $U$. In the second case use
[III.8, r08:automorphisms](../../RankTwo/08-four-recognition.tex#L148).
The field automorphism group is cyclic, so an element
of $U^\#$ belongs to $\operatorname{PGL}_2(q)$. But
it centralizes a four in the image of $Q$, and the
centralizer of such a four in $\operatorname{PGL}_2(q)$
is precisely that four. It is inner, again impossible.
This concludes the proof.

For the alternating groups on five, six and seven
letters one can check the last step without projective
coordinates. The Sylow orders from $m!/2$ give the
regular four for $m=5$ and a dihedral eight containing
a regular four for $m=6,7$. Take a Sylow group on
four letters and correct parity on two spare letters
in the latter cases. The groups $A_5$ and $A_7$ have
automorphisms induced by permutations. For $A_6$,
an automorphism centralizing that Sylow eight fixes
the regular four and preserves its normalizer
$(S_4\times S_2)\cap A_6$. Every element of order
three of this normalizer is a single three-cycle.
The automorphism therefore preserves the single
triples and hence is induced by relabeling by
[Alternating §1](Alternating.md). In all cases the
four must meet the inner group.

All these arguments use subgroup and automorphism
tables of the given finite groups, power calculations
with exponents at most the group order, and the
bounded constructions of III. There is no assumption
that the ambient group itself has been identified.
