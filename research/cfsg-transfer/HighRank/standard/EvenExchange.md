# Excluding the exchange on an even projective line

**Theorem LE.** Let $L$ be a standard component of a
nonabelian finite simple group $G$ with $r_2(C_G(L))\ge2$
and $L/Z(L)\cong\operatorname{PSL}_2(q)$ for even
$q\ge4$. Then $q=4$, $L=A_5$, $C_G(L)=A_4$, and
$G=A_9$ or $J_2$.

For $q=4$ use [SmallFive](SmallFive.md),
[PureFive](PureFive.md) and [SharedGlue](SharedGlue.md).
Assume $q=2^f\ge8$. By [EvenFour](EvenFour.md)
no involution of the component is attached.
[EvenSylow](EvenSylow.md) and [EvenClosed](EvenClosed.md)
leave the exchange of two axes in $Q/V$, where
$Q$ is a two-group of order $q^3$ normal in a
Sylow subgroup $S$ of $G$, with $Z(Q)=V$ of
order $q$. The two inverse images $E,E'$ have
order $q^2$, with $E\cap E'=V$. In $Q$ the
attached involutions are exactly $(E\cup E')-V$
and the unattached ones are $V^\#$.

## 1. Exact operations on the Sylow group

Write $K=\mathbb F_q$. We may choose coordinates
and a Sylow subgroup with
$$
 \begin{aligned}
   Q&=\{(u,x,v):u,x,v\in K\},\\
   (u,x,v)(u',x',v')&=(u+u',x+x',v+v'+x u'),\\
   S&=Q\rtimes Y,\qquad
         Y\le\operatorname{Gal}(K)_2\times\langle\beta\rangle,\\
   \beta(u,x,v)&=(x,u,v+u x),
 \end{aligned}                                                   \tag{1}
$$
where field elements act entrywise. At least one
operation of $Y$ involves $\beta$, but $\beta$
itself need not belong to $Y$.

Here are details of the splitting. In $N_G(Q)$
the kernel on $Q/V$ is $Q C_T(Q)$ by EvenSylow
§4, where $T$ is the odd group in (6) there.
Also $C_G(Q)=V\times C_T(Q)$ by (6)–(7).
Indeed an element centralizing $Q$ has an $E$
part and a $T$ part. Its $T$ part then normalizes
$Q$, hence centralizes it, leaving the $E$ part
in $V$. Thus $C_T(Q)$ is normal in the full
normalizer. Work modulo this odd kernel, retaining
$Q$ unchanged. The image on $Q/V$ contains the
normal group of independent multipliers
$$
              (u,x,v)\longmapsto(a u,b x,ab v)
$$
on the two axes and the center. Its preimage
has a complement to $Q$ by the soluble complement
theorem of [I.2](../../OddOrder/02-solvable.tex).
For such a complement $D$ one has $C_Q(D)=1$
by the actions on the quotient and center.
Conjugacy of complements now shows $N(D)$ maps
onto the entire image on $Q/V$, with kernel
$N_Q(D)=C_Q(D)=1$. In this image one can remove
all multipliers from any given field and exchange
operation, since the multipliers are independent.
Choose the pure field and exchange combinations
from its two-primary image to form $Y$.

Each of $E,E'$ has a unique $D$-invariant
complement to $V$, by averaging for existence
and independence of the multipliers for uniqueness.
In fact no nonzero equivariant map from either
axis to $V$ exists. Label the coordinates on
these complements by $u,x$, and collect in this
order, then $v\in V$. EvenSylow (8) gives the
multiplication in (1). Since $Y$ preserves or
exchanges the chosen complements, collection
gives the precise operations there, including
the central correction for exchange. Sylow lifting
over the odd kernel realizes the asserted
coordinates on $S$ in $G$.

## 2. Three types of involutions

For $f$ even write $r=2^{f/2}$ and let
$\alpha$ denote the $r$-power field change.
For each of the following operations actually
in $Y$, all involutions in its coset are
$Q$-conjugate. The centralizer orders are
$$
  \begin{array}{c|c|c}
    \text{operation}&\text{fixed elements in }Q& |C_Q|\\ \hline
    \alpha & u,x,v\in\mathbb F_r&r^3\\
    \beta  & u=x=0&q\\
    \alpha\beta & x=u^r,\quad v+v^r=u^{r+1}&r^3 .
  \end{array}                                                    \tag{2}
$$
Indeed the equations for $(u,x,v)$ times the
indicated operation to be involutory are,
respectively,
$$
 \begin{array}{c|l}
   \alpha & u,x\in\mathbb F_r,\quad v+v^r=u x\\
   \beta & u=x\\
   \alpha\beta & x=u^r,\quad v=v^r .
 \end{array}
$$
The solution counts are $r^3,q^2,r^3$, the
respective class sizes from (2). For the two
trace equations the map $v\mapsto v+v^r$ is
onto the fixed field with kernel of order $r$.
The full centralizer in $S$ of each listed
operation has order $|Y|$ times its entry in (2).

No involution over $\alpha$ is attached.
The first part of EvenClosed §1 applies verbatim
to this involution, since it preserves $E$
and the other axis is irrelevant to that part.
In detail, adjust by shears to fix an attachment
group $U$ in $E$. A fixed four inside $U$ would,
by its translations on the new component, force
$\alpha$ to act by translations at the original
point. But $d=f\ge4$ ensures such a fixed four,
and $\alpha$ induces a nontrivial field change
on $V$.

No involution over $\alpha\beta$ is attached.
In its fixed group in (2) the square is
$u^{r+1}$, so every elementary abelian subgroup
has order at most $r$. If attached at $k$, its
centralizer lies in $N_k$, with $N_k/(L_k C_k)$
of order dividing $f$. All Sylow two-subgroups
of $L_k C_k$ are elementary by EvenSylow §1.
Intersecting the fixed group in (2) with $L_k C_k$
would therefore give an elementary subgroup of
index at most $f$, whereas every such index is
at least $r^2=q>f$.

No involution over $\beta$ is attached either.
Suppose it were. Write $M=C_G(V)$, $N=N_G(V)$.
By EvenSylow §5 such an involution is conjugate
to a member of $E-V$ by $N$. In $M/V$ the group
$$
                   (Q/V)\rtimes\langle\beta\rangle
$$
is Sylow since $S\le N$ and only the pure exchange
among nonidentity operations fixes $V$ pointwise.
Its center is the diagonal $\{(u,u)\}$, whose
nonzero elements have lifts of order four by (8)
of EvenSylow. The image of an element of $E-V$
cannot be central in a Sylow group of $M/V$
since it has involution lifts. Its centralizer
thus has Sylow group $Q/V$ by the index two.

In that quotient consider the elementary group
generated by $\beta$ and the diagonal. Its $q$
elements off the diagonal have involution lifts,
since $(u,u,v)\beta$ is involutory for all $v$.
Each product of two distinct ones has only
order-four lifts. After the proposed conjugacy,
adjust in the target centralizer in $M/V$ to
put the whole elementary group in $Q/V$. Within
$Q/V$ all vectors with involution lifts are on
the two axes. Two of the $q>2$ images would be
on the same axis, impossible.

## 3. Transfer when a pure field projection occurs

Suppose $\alpha\in Y$. It cannot be conjugate into
$V$. Indeed take its target central in $S$ by
the scalar action and use an attached involution
in $E-V$ fixed by $\alpha$, available from (2).
Adjust in the target centralizer to take that
involution into $S$. Its image is attached and
thus belongs to one of the axes off $V$ by §2.
At every such attachment $V$ lies in the
corresponding component, by EvenSylow §2 and
transport by exchange. This is impossible since
$\alpha$ acts nontrivially by a field map on $V$
at the source. It normalizes the source component
by attachment, and an inner involution preserving
its Sylow group would centralize that group.

Let $e$ be the order of the field projection of
$Y$. If $e\ge4$, take $\sigma\in Y$ with field
image a generator. Its order is $e$ and
$\sigma^{e/2}=\alpha$, irrespective of exchange.
Every conjugate in $S$ projects to a generator
of the field image, since otherwise its middle
power would lie in $Q$, which is impossible by
the preceding paragraph and §2. Every proper
square power of $\sigma$ has order at most
$e/2$ and its conjugates have positive sign
under the sign of this cyclic field image.
Transfer at $\sigma$ therefore gives $-1$,
contrary to perfectness.

If $e=2$ and $\alpha\in Y$, the exchange assumption
implies $Y=\langle\alpha,\beta\rangle$. The
involutions $\alpha,\alpha\beta$ cannot fuse.
If they did, their centralizers in $S$ would
be Sylow in the group centralizers since no
other possible location in $S$ gives a larger
centralizer by (2) and the preceding exclusions.
They would then be conjugate. But $C_S(\alpha)$
contains an attached involution while
$C_S(\alpha\beta)$ contains none, by (2) and
the description of the two axes. Thus every
conjugate of $\alpha$ in $S$ lies over $\alpha$
or $\beta$. Transfer the sign sending both
operations to $-1$, evaluated at $\alpha$.
Again the odd number of fixed cosets contribute
$-1$ apiece, and all longer cycles contribute
one as in [EvenFour §7](EvenFour.md).

## 4. One exchange with or without a field change

The remaining possibilities are $Y=\langle\sigma\rangle$
of order two, with $\sigma=\beta$ or
$\sigma=\alpha\beta$. Set
$$
            D=C_V(\sigma),\qquad X=D\langle\sigma\rangle,
            \qquad b=|D|.
$$
In the pure exchange case $D=V$ and $b=q$.
In the other case $D$ is the additive subfield
of order $b=r=\sqrt q\ge4$. In both cases
$D=Z(S)$ and $X$ is elementary with no attached
involution. Its normalizer induces all $b$
shears on $X$ fixing $D$ pointwise. For
$\alpha\beta$ these come from $V$ because the
field trace maps onto $D$. For $\beta$ conjugation
by $(u,u,v)$ multiplies $\beta$ by the central
element with coordinate $u^2$, giving the same
claim.

No conjugate of $X$ in $S$ lies in $Q$. Otherwise
it would lie in $V$ by the absence of attachments,
so $Q$ would centralize it. The two-part of the
order of the induced full normalizer action would
then be at most $[S:Q]=2$, contradicting $b\ge4$.
This is the place where the coupled exchange
over the field of order four must be left to the
separate analysis of the five-letter component.

Every conjugate of $X$ in $S$ is therefore
$S$-conjugate to $X$. Indeed take its element
outside $Q$ back to $\sigma$ by (2). The remaining
intersection with $Q$ lies in $C_V(\sigma)=D$
and has order $b$. It follows that $N_S(X)$
is Sylow in $N_G(X)$. To see this take a Sylow
subgroup of the normalizer containing $N_S(X)$,
conjugate it into $S$ and then restore $X$ by
an element of $S$. Consequently the two-part
of the induced full normalizer action on $X$
is exactly $b$, since $S$ centralizes $D$.

If $\sigma$ fused into $V$, choose a nonzero
target in $D$ by the scalar action. It is central
in $S$. Adjust in its centralizer to put $X$
in $S$, then use $S$-conjugacy to bring the
image of $X$ back to $X$. This gives a member
of $N_G(X)$ moving the hyperplane $D$. The
two different hyperplanes give two groups of
shears. In a basis with the hyperplanes given
by deleting the last and penultimate vectors
their upper triangular additions in the last
two columns generate a two-group of order
$b^2/2>b$. This contradicts the preceding bound.

Thus no conjugate of $\sigma$ lies in $Q$, and
the sign of $S/Q$ transfers at $\sigma$ to $-1$.
This last contradiction proves LE. No presentation
or order computation for a further sporadic group
is required in the range $q\ge8$.
