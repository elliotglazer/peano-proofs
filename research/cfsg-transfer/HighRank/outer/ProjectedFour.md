# Four-groups in a projected component centralizer

## 1. The point hypothesis

Let $G$ be finite nonabelian simple acting transitively on
more than one point, with point stabilizers $N_i$. Write
$$
        Q_i=O_{2'}(N_i),\qquad Y_i=N_i/Q_i,\qquad
                     \pi_i:N_i\longrightarrow Y_i .
$$
Let $J_i$ be an equivariant family of **normal** quasisimple
components of $Y_i$, each having a noncentral involution.
Use the subgroups
$$
        L_i=\pi_i^{-1}(J_i),\qquad
        R_i=\pi_i^{-1}(C_{Y_i}(J_i)),\qquad
                       V_i=\Omega_1 Z(J_i).
$$
Assume
$$
           r_2(R_i)\ge2,\qquad |R_i\cap R_j|\text{ odd}
                            \quad(i\ne j).                     \tag{1}
$$
Then a four of some $R_i$ is contained in some $N_j$ with
$j\ne i$. This uses the elementary strongly closed theorem
of [StrongGuide](../lifting/StrongGuide.md) only in the
separated case with $V_i\ne1$. Without it that case gives
a nonzero strongly closed elementary abelian subgroup of
a Sylow group missing an involution of that Sylow group.

The argument adapts [standard/Four §§2–3](../standard/Four.md).
Here $[L_i,R_i]\le Q_i$ is sufficient. The subgroups upstairs
are allowed to have nontrivial odd displacement, and a
normal complement to $Q_i$ is not assumed.

Write $D_i$ for the involutions of $R_i$, and call them
attached to $i$. Each one's centralizer is contained in
$N_i$ by uniqueness of its attachment. Assume for a
contradiction that
$$
                     r_2(R_i\cap N_j)\le1\quad(i\ne j).         \tag{2}
$$
Then an attached involution in $L_i$ projects into $V_i$
and is attached to $i$. Indeed let $x\in L_i$ be such an
involution. It centralizes $\pi_i(R_i)$ in $Y_i$. The map
$C_{R_i}(x)\to\pi_i(R_i)$ is onto by fixed lifting through
$Q_i$ (each stable fiber has odd size). Thus a four in
$\pi_i(R_i)$ lifts into $C_{R_i}(x)$, by a Sylow lift.
This forces the attachment of $x$ to be $i$ by (2).

## 2. Commuting attachments

Suppose $t\in D_i$ and $u\in D_j$ commute with $i\ne j$.
Then $u$ preserves $i$. A Sylow 2-subgroup $P$ of $R_i$
through $t$ can be chosen invariant under $u$ by intersecting
with a Sylow subgroup of $R_i\langle u\rangle$. Its fixed
subgroup $A=C_P(u)$ lies in $R_i\cap N_j$. It has just one
involution $t$ by (2) and the central involution of a
nontrivial 2-group. It is proper in $P$, so there is
another fixed coset besides $A$ in the set of left cosets
of $A$ in $P$, by parity. For a representative $x$,
$x^{-1}x^u$ is a nonidentity member of $A$ inverted by
$u$, hence equals $t$. This gives $u^x=ut$.

The same argument in the other direction shows that
$t,u,tu$ are conjugate attached involutions. The attachment
of $tu$ differs from both $i$ and $j$ since otherwise
$u\in R_i$ or $t\in R_j$. Thus the product of any two
distinct commuting attached involutions is attached, using
the subgroup $R_i$ itself at equal attachments.

First suppose $V_i=1$. Use bars in $Y_i$. The involution
$\bar u$ acts nontrivially on $J_i$ by (1). In
$T=J_i\langle\bar u\rangle$ it cannot be central modulo
$O(T)$, since $O(T)\cap J_i=1$. Here and below a component
of $Y_i$ has 2-group center, by $O(Y_i)=1$ and subnormality.
Part III, Chapter 1, on isolated involutions gives a
conjugate $\bar u'$ distinct from $\bar u$ and commuting
with it, by an element of $J_i$. The map
$C_{N_i}(u)\to C_{Y_i}(\bar u)$ is onto by fixed lifting.
Lift $\bar u'$ to an involution $u'$ in this centralizer.
It is conjugate in $N_i$ to $u$ by Sylow conjugacy above
the order-two image. Thus $uu'$ is attached and belongs
to $L_i$, contrary to §1.

Suppose instead $V_i\ne1$. The restriction of $\pi_i$ to
$P$ is an isomorphism onto a Sylow subgroup of $\pi_i(R_i)$.
In particular $V_i$ is contained in that image since
it is central there. Its nonzero fixed points under
$\bar u$ lift inside $A$ by this isomorphism. Thus the only
such point is $\bar t$, proving that $t$ projects into
$V_i$. The same holds at both ends of every commuting
pair across points.

If any such pair exists then **every** attached involution
participates in one. Suppose otherwise and take a
nonparticipant $b$ at an arbitrary point $i$. Take a
participant $y$ at any point. The two are not conjugate,
so $by$ has even order. Its involution power $w$ commutes
with both, and $bw$ is an involution conjugate to $b$ or
to $y$ by the elementary dihedral calculation. Thus $bw$
is attached at $i$, forcing $w\in R_i$ and $y\in N_i$.
A nonparticipant is available at every point by transitivity.
This puts $y$ in the action kernel, impossible by simplicity.

Hence all involutions in $R_i$ project into $V_i$, and the
rank of $V_i$ is at least two. Since $\bar u$ fixes only
the line of $\bar t$ in $V_i$ and $(\bar u-1)^2=0$ on
this space, its dimension is exactly two. The action is a
transposition on the three nonzero elements. Choose
$v\in V_i$ with $\bar u^v=\bar u\bar t$. Likewise $t$
acts as a transposition on $V_j^\#$.

Now $\bar t$ is central in $T=J_i\langle\bar u\rangle$.
In $T/\langle\bar t\rangle$ the image of $\bar u$ is
noncentral modulo the odd core. Otherwise the commutator
with $J_i$ would lie in $\langle\bar t\rangle$, since
$J_i/\langle\bar t\rangle$ has trivial odd core. A central
displacement on a perfect group vanishes. Apply III.1 to
get a conjugate $\bar u'$ by $J_i$ distinct and commuting
modulo $\langle\bar t\rangle$. If they commute exactly,
the lifting argument above would put $\bar u\bar u'$ in
$V_i$ fixed by $\bar u$, hence equal to $\bar t$, impossible.
Therefore $r=\bar u\bar u'\in J_i$ satisfies
$$
                  r^2=\bar t,\qquad \bar u^r=\bar u\bar t .
$$
As $v$ is central in $J_i$, $rv$ centralizes $\bar u$
and has square $\bar t$. Lift $rv$ to an element of order
four of $C_{N_i}(u)$. Its square and $t$ have the same image
and are conjugate by $C_{Q_i}(u)$ by Sylow conjugacy in
the preimage. Thus $t$ is a square in $C_G(u)\le N_j$.
It could not induce a transposition on $V_j^\#$. This
excludes all commuting pairs across points.

## 3. Separation

Any $s,t$ attached to different points now have odd product
order. Otherwise the involution power $w$ of $st$ centralizes
both. The involution $sw$ is conjugate to $s$ or $t$, so
attached, and belongs to the attachment of $s$ by commutation.
This puts $w$ there as well, and similarly at the other
point. Also each attached involution has just its own fixed
point, since at any fixed point it fixes an involution in
the corresponding $R_j$ by parity.

It follows that $N_i$ has odd index and controls fusion on
its 2-subgroups. Indeed any 2-subgroup $P\le N_i$ fixes a
member of $D_i$ by parity, and when $P$ is Sylow it contains
an attached involution by normality of $R_i$. All attached
involutions in $P$ belong to $D_i$ by the unique fixed point
property, hence $N_G(P)\le N_i$. Normalizer growth shows $P$
is Sylow in $G$. For arbitrary $P$ if $P^g\le N_i$ and
$i^g\ne i$, there are involutions attached at $i^g$ and at
$i$ in $C_G(P^g)$. They have odd product order. Conjugating
one to the other there adjusts $g$ into $N_i$ without changing
its action on $P$.

When $V_i\ne1$, choose $P$ Sylow. The subgroup
$P\cap\pi_i^{-1}(V_i)$ is elementary abelian, nontrivial
by Sylow lifting and strongly closed by fusion control.
It misses a lift of a noncentral involution of $J_i$ in
$P$. This contradicts the simple case of
[StrongGuide](../lifting/StrongGuide.md).

For $V_i=1$ we give the direct argument. Take a noncentral
involution of $J_i$ and lift it to an involution $a$ in
$L_i$. It is not attached, by the unique fixed point
property and its projection. Every conjugate of $a$ in a
stabilizer $N_j$ belongs to $L_j$, by transporting $i$
to $j$ and using fusion control. Choose $j$ moved by $a$
and $y\in D_j$. Write $|ay|=2e$ since they are not
conjugate, and put $w=(ay)^e$. If $e$ is even, $yw$ is
conjugate to $y$, hence attached at $j$ by commutation.
Then $w\in R_j$ gives $a\in N_j$, impossible. Therefore
$e$ is odd, $wy$ is conjugate to $a$ and $aw$ is conjugate
to $y$. The point of $aw$ differs from $j$ since $a$
commutes with $aw$.

We have $wy\in L_j$ because $w$ commutes with $y$ and
$wy$ is conjugate to $a$. Thus $\pi_j(wy)$ centralizes
$\pi_j(R_j)$. Choose a four in $\pi_j(R_j)$ through
$\pi_j(y)$. Such a four exists in a Sylow subgroup of rank
at least two by taking a central involution, or an additional
involution if $\pi_j(y)$ is itself central in that Sylow
subgroup. This four commutes with $\pi_j(w)$.
Lift it inside $C_{R_j}(w)$ to a four $B$ containing $y$.
This uses surjectivity over the four by odd fixed lifting,
then Sylow extension from $\langle y\rangle$ in its preimage.
For each $b\in B^\#$ the involutions $b$ and $aw$ belong
to $C_G(w)$ and have odd product order, so are conjugate
there. Consequently $wb$ is conjugate to $a$, and
$wb\in N_j$ gives $wb\in L_j$. Taking $b\ne y$ and then
$by$ gives $y\in L_j$. This contradicts $V_j=1$ and
finishes the proof.

## 4. Bounds

The action, attachments and point stabilizers are given by a
finite transitive action or the cosets of one proper subgroup.
There are at most $|G|$ points. The two uses of III.1 are
on subgroups of the actual quotient tables and their
central quotients. The arguments with a specified square
or a four lift through centralizers by parity on finite
odd fibers, with a Sylow subgroup in their full preimage.
No conjugate of a lift is assumed to fix an element merely
because its projection does.
