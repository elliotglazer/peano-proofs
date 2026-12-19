# Two translation groups and their field projections

## 1. Selected classes

Continue [Theorem L](12-EvenLine.md) with a reciprocal pair
$a,b$ and the consequences (L5). Take
$$
                   \mathcal D=a^G\cup b^G\ \subseteq\ \Delta .
$$
We do **not** require that $\mathcal D$ be closed under taking
all involutions in $R_x$ for $x\in\mathcal D$. Call its elements
selected in this proof. Every $x\in\mathcal D$ has a reciprocal
partner, and **every involution of $K_x$** is a selected
reciprocal partner of $x$. Indeed such involutions are conjugate
in $K_x$ by translation conjugacy and Sylow lifting above the
odd kernel. Also $Q_x$ is soluble with a characteristic elementary
abelian group $D_x$ of order $q$ by L §6. Every involution
lifting $D_x^\#$ is selected: at a reciprocal pair $x,y$ the
group $D_x$ is the translation group through $x$ in $M_y$
in the common quotient of L §4. A simultaneous Sylow lift
there consists of involutions in $K_y$ and the identity.
Every other involution with the corresponding projection at
$x$ is conjugate to the chosen one by $U_x$.

For any commuting selected $x,y$, the action of $y$ on $M_x$
is inner. Otherwise they are a crossing, and
$\rho_x(C_{R_y}(x))$ is soluble of rank at least two. Indeed
$C_{R_y}(x)$ maps onto $C_{Q_y}(\pi_y(x))$ by parity, and the
fixed space of the involution on $D_y$ has dimension at least
$\lceil h/2\rceil\ge2$. The kernel on projection by $\rho_x$
is odd by the crossing condition. Solubility follows from
that of $Q_y$ and odd-order solvability. But the group in
question is in the automorphism centralizer of the field
involution and normalized by its simple subfield group,
as in L §3. Its commutator with that subfield group must
be trivial by solubility and simplicity. The centralizer
has order two by L §1, impossible.

Consequently if $y$ is matched to $x$, then
$\pi_x(y)\in D_x$. Indeed choose an involution $z\in K_x$
centralizing $y$, by parity on fibres since $y\in R_x$.
The action on $M_z$ identifies $Q_x$ faithfully with a
subgroup of the translation group extended by field powers
as in L §6. Its intersection with the inner automorphisms
is the translation group, which corresponds to $D_x$.
Now $z$ is selected and $y$ acts by an inner automorphism
at $z$, as required.

## 2. The two subgroups in an elementary group of order $q^2$

Fix a selected $x$. Any elementary group $V$ of order $q^2$
through $x$ has the form
$$
             V=P\times D,\qquad
             P=V\cap K_x,\quad D=V\cap R_x,\quad
             |P|=|D|=q,\quad \pi_x(D)=D_x.                    \tag{L6}
$$
Indeed the elementary image on $M_x$ and the kernel in $Q_x$
both have order at most $q$ by L §1 and L §6, so equality
holds for both and the action is by translations. Thus
$\pi_x(V)\le M_x\times Q_x$. Its projection to $Q_x$ is
elementary of order at most $q$, so is exactly $D_x$.
This gives the decomposition by the order of $V$.
Such groups exist and are conjugate by $H_x$ since one can
choose a translation group of $M_x$ freely and then lift
the product with $D_x$ through the odd kernel. Centrality
of $x$ ensures the lift contains $x$.

Call $P,D$ the axes of this decomposition. Both have their
nonidentity elements selected by §1. Moreover for $y\in P^\#$
one has
$$
                        V\cap R_y=P,\qquad V\cap K_y=D.        \tag{L7}
$$
In fact $x,y$ are reciprocal, so (L5) identifies the
translation group at $x$ through $y$ with $D_y$, and the
translation group at $y$ through $x$ with $D_x$.
Use the common quotient of L §4, into which $V$ injects.
For $y\in D^\#$ the decomposition is unchanged from $x$
by (C1). The normalizer of $V$ induces the independent
multiplicative groups on its two axes. For example the
scalars on $P$ fixing $D$ are realized at $x$ by the
normalizer lifting of L §2. Use (L7) for the other axis.

No element of $V$ with both entries nonzero is selected.
Otherwise all are by the independent scalars. Then on all
of $V^\#$ the matching classes are the nonzero parts of
groups $V\cap R_y$ of size $q$, by (C1) and (L6). These
$q+1$ classes are paired without fixed points by taking
the opposite axis in (L6), well-defined by (C1) and an
involution on the set of classes by (L7). This is impossible.

In fact every selected $y$ commuting with $x$ belongs to
such a $V$. The matched case follows from §1. Otherwise
write $\pi_x(y)=p d$ with $1\ne p\in M_x$ and $d\in Q_x$
using the inner action proved in §1. Both entries have
order dividing two. Lift this product retaining $y$ and
write $y=z u$ with $z\in K_x$ projecting to $p$, $u\in R_x$
projecting to $d$, and $[z,u]=1$. Then $z$ is a selected
reciprocal partner. In the common quotient at $x,z$ the
action of $u$ on $M_z$ is the action of $y$, hence inner.
The same faithful action as in §1 gives $d\in D_x$.
Extend to (L6) through $y$. Exclusion of the nonzero
mixed elements now proves the following rule:
$$
 \begin{gathered}
 \text{distinct commuting selected involutions are matched
 or reciprocal;}\\
 \text{their product is selected in the matched case
 and is unselected in the reciprocal case.}                  \tag{L8}
 \end{gathered}
$$

## 3. A Sylow subgroup of the ambient group

Fix $V$ as in (L6), $N=N_G(V)$, and $S$ Sylow at two in $N$.
Then $N$ preserves the unordered pair of axes since their
union is recognized by selection. Its subgroup preserving
each individually acts on each by semilinear maps of
$\mathbf F_q$. For example at $x\in D^\#$ an element of
this subgroup carries $x$ to a matched $x'$ and the
identification in (C1) along $x,x'$ is the identity on
the labels of $P$. Compose with that identification to
get an automorphism on $M_x$ normalizing the projected
translation group, proving the assertion on $P$. Use
(L7) for $D$. In case of an exchange, choose the coordinates
on the second axis via one exchange from the first.
Its square is semilinear, so all operations are in the
semilinear wreath product in these coordinates, and both
scalar groups remain full.

The Sylow 2-subgroup of $C_G(V)$ is $V$. Indeed a
2-element centralizing $V$ acts at $x$ by an automorphism
centralizing the full translation group pointwise,
hence by a translation. After its removal the $Q_x$
coordinate centralizes $D_x$ and so lies in $D_x$ by the
faithful action of L §6. This bounds the Sylow order by
$q^2$ by the odd kernel. Consequently $Y=S/V$ acts faithfully
on $V$. Conjugating the field coordinates in the full
semilinear wreath product by Sylow conjugacy we may take
$$
      Y\le (\Gamma_2\times\Gamma_2)\rtimes\langle\beta\rangle,
      \qquad \Gamma_2\in\operatorname{Syl}_2(\Gamma),          \tag{L9}
$$
where $\beta$ swaps the two copies. Write
$Y_0=Y\cap(\Gamma_2\times\Gamma_2)$.

An elementary subgroup of $Y$ has rank at most two: inside
the base this follows from cyclicity, and for one containing
an exchange the intersection with the base lies in the
diagonal cyclic subgroup. A nontrivial involutory field
action on one axis has fixed dimension $h/2$, requiring
$h\ge4$ even. An involutory exchange fixes a graph of
dimension $h$. Thus an elementary subgroup of $S$ outside
$V$ has rank strictly below $2h$. For an exchange the
bound is $h+2$; for a base projection of rank two it
is again $h+2$ by the two field involutions, and for a
base projection of rank one it is at most $3h/2+1$.
Hence $V$ is characteristic in $S$ and $S$ is Sylow in
$G$ by normalizer growth.

Every selected element of $S$ lies in $V$. An involution
operating with a nontrivial field part on one axis while
preserving both axes fixes a nonidentity point of the
other axis. Its action at that point has nontrivial field
part by the semilinear description above, so it is not
selected by §1. For an involutory exchange $g$, let
$T=C_V(g)$. This graph is also the image of $1+g$ on
$V$. Thus all $gT$ are conjugate involutions commuting
with $g$. If $g$ were selected, each $g t$ for $t\in T^\#$
would be a reciprocal partner by (L8), since $t$ is
mixed. The three such products for a four in $T$ multiply
to $g$, putting it in $K_g$, impossible.

If there is no exchange in $Y$ there is none in $N$ by
the index at most two. The two axes then give disjoint
nontrivial strongly closed groups in $S$. Indeed all
conjugates of their nonidentity elements in $S$ are
selected, hence on an axis. A conjugation between the
axes can be adjusted inside the target point centralizer
to normalize $V$, by the conjugacy assertion of (L6).
Thus no such conjugation exists. Apply [S](02-Separation.md)
for a contradiction. We may suppose $[Y:Y_0]=2$.

## 4. Exchange involutions

Suppose $Y-Y_0$ contains an involution $y$. It lifts to
an involution $g$ in $S$. Indeed a lift has square in
the fixed graph of $y$ on $V$, which is the image of
$1+y$. Correct by a member of $V$. All involutory lifts
are conjugate under $V$ by the same equality.

We show that no involutory exchange fuses in $S$ to an
element preserving both axes. For any such exchange $g$
put
$$
             T=C_V(g),\qquad A=T\langle g\rangle .
$$
This is elementary of rank $h+1$, with no selected elements
by §3. Conversely **every** elementary group of this rank
in $S$ with no selected elements has this form. Its
intersection with $V$ projects injectively on both axes
since it misses both. If its projection to $Y$ contained
a nonidentity base involution the dimension of that
intersection would be at most $h/2$ by the fixed field,
and its full rank at most $h/2+2<h+1$. Projection to
$Y$ is therefore of order two and exchanges the axes,
since the whole group cannot lie in $V$. Equality of
dimensions gives the asserted form.

Suppose fusion to a nonexchange involution does occur.
One may choose a nonexchange target $c$ with $C_S(c)$
Sylow in $C_G(c)$. We justify the size comparison.
The centralizer in $S$ of an involutory exchange has
order at most $2q|\Gamma_2|$ since its image in $Y$
centralizes an exchange, with the base part diagonal.
If there is a target in $V$ it is mixed, and we can
move it by the independent scalars to a central point
of $S$ because $C_V(S)\ne1$ and consists off zero of
mixed points. A target outside $V$ acting by a field
involution on just one axis has centralizer of order
at least $2q\sqrt q\ge2q|\Gamma_2|$ by the fixed space,
using $\sqrt q\ge h$ for even $h\ge4$. For an involution
acting by fields on both axes the image is central in
$Y$ and all its involutory lifts are $V$-conjugate,
as fixed and displacement spaces agree. Its centralizer
therefore projects onto $Y$ and has order $q|Y|$, at
least the order at any exchange. Thus some nonexchange
target maximizes the centralizer order in $S$ over the
whole fusion class. This is the stated Sylow condition
by conjugating any larger 2-subgroup into $S$.

Adjust a transporter at $c$ to send $A$ into $S$ as well.
By the characterization above, its image $A'$ has the
same form, so the nonexchange element $c$ belongs to
$T'=A'\cap V$. The image of $T$ is a different hyperplane
of $A'$ since it does not contain $c$. The induced group
on $A'$ by its normalizer contains both full groups of
shears of order $q$ fixing these two respective hyperplanes
pointwise. Indeed $V$ induces all such shears at $A$ and
at $A'$ by the displacement calculation.

For any such $A'$ the 2-part of the order of its induced
automorphism group is at most $q|\Gamma_2|$. To check this,
replace it by a conjugate in $S$ with largest normalizer
in $S$. The normalizer in $S$ is then Sylow in the full
normalizer, by Sylow conjugacy as for centralizers above.
Its image in $Y$ centralizes the involutory exchange
of the quotient of $A'$ by its intersection with $V$,
so has order at most $2|\Gamma_2|$. Divide the bound
$2q^2|\Gamma_2|$ by $|A'|=2q$, since $A'$ centralizes
itself. But in a basis with the two hyperplanes obtained
by omitting respectively the last and penultimate vectors,
the two shear groups together contain the upper triangular
additions in the last two columns. These generate a 2-group
of order $2^{h+(h-1)}=q^2/2$, larger than $q|\Gamma_2|$
since $2^{h-1}>h$. This contradiction proves the fusion
assertion.

Use the sign of the exchange action on $Y$ as a character
of $S$. At $g$ every conjugate in $S$ has negative sign.
The coset transfer to $G$ consequently takes the value
$-1$ there, by the odd number of fixed cosets and the
trivial contribution of cycles of length two. This
contradicts perfection of $G$.

## 5. Higher order exchanges

It remains to treat $Y-Y_0$ with no involution. Map $Y$
to $\Gamma_2$ by the product $\lambda$ of the two field
coordinates, a homomorphism by commutativity and invariance
under exchange. Then
$$
        e=|\lambda(Y)|\ge2,\qquad |\lambda(Y_0)|=e/2 .
$$
Indeed an exchange of product one would be an involution,
so the kernel lies in $Y_0$. Both coordinate projections
of $Y_0$ have the same order $d$ since an exchange conjugates
them. Every $y\in Y-Y_0$ has $\lambda(y)$ of order $e$
and square $(\lambda(y),\lambda(y))$ in the base. Thus
$d\ge e$, and each exchange has order $2e$.

We recall the power adjustment. If an operator $b$ on $V$
has order $k$ a power of two and its middle power has
fixed dimension $h$ out of $2h$, then its norm
$1+b+\cdots+b^{k-1}$ maps onto the fixed group of $b$.
Indeed $1+b$ is nilpotent of exponent at most $k$;
on a chain of length $l\le k$, its power $k/2$ has rank
$\max(l-k/2,0)\le l/2$ with equality only at $l=k$.
The rank hypothesis forces equality on all chains.
Now the norm is $(1+b)^{k-1}$. The chain description
follows by extending bases of successive kernels, or by
choosing bases of the last nonzero images and lifting
their chains successively. For a lift of $b$ in $S$ its
$k$-th power lies in the fixed group, and multiplying by
an element of $V$ changes that power by its norm. Thus
we may prescribe the power arbitrarily in this fixed group.

If $d>e$, define a sign on $Y_0$ by projection to the
first cyclic group of order $d$ and reduction modulo
squares. The second coordinate gives the same sign as
their product has order at most $e/2$. Thus the sign
is invariant under $Y$. The square of any exchange has
both coordinates of order $e<d$, so the sign extends to
$Y$: prescribe either sign on a fixed exchange and use
its coset expression. Choose $b\in Y_0$ having first
coordinate of order $d$. Both coordinates have order
$d$. Its middle power acts by the field involution
on both axes, so take a lift $g$ with $g^d$ a nonzero
point on just one axis by the power adjustment. In
particular $|g|=2d$. Every conjugate of $g$ in $S$
projects to $Y_0$, since it centralizes its selected
$d$-th power on an axis. The projected order must
be $d$ by the exponent of $V$ and of $Y_0$. Hence
the sign is negative. For $1\le l\le\log_2 d$ each
conjugate in $S$ of $g^{2^l}$ similarly preserves both
axes and its $d/2^l$ power belongs to $V$ by selection.
Its projection thus has order at most $d/2$, of positive
sign. The coset transfer at $g$ gives $-1$, impossible.

Finally let $d=e$. For any $b\in Y-Y_0$, $b^e$ acts by
the field involution on both axes. Take a lift $g$ with
$g^{2e}=1$ by the power adjustment. Then $w=g^e$ is an
involution outside $V$ and cannot fuse into $V$. Indeed
such a fusion could be to a central mixed element by
the scalar argument in §4. Choose a nonzero point $x$
on one axis fixed by $w$, and adjust the transporter
in the target centralizer to send $x$ also into $S$.
Its image is selected, so on an axis. But $w$ induces
a field action on $M_x$ as seen on the opposite axis,
whereas its image in $V$ acts by an inner automorphism
at the image of $x$ by (L6), contrary to equivariance.

Every conjugate of $g$ in $S$ therefore projects outside
$Y_0$ since the exponent of $Y_0$ is $e$. Every conjugate
of a proper square power projects into $Y_0$ by the
order $2e$ of all exchanges. Transfer of the exchange
sign at $g$ again yields $-1$, a contradiction.

For the transfer formula in §§4–5 use
[I.2, coset transfer](../../OddOrder/02-solvable.tex).
The index $[G:S]$ is odd, so the number of length-one
cycles is odd. Every other cycle contributes the sign
of the corresponding power conjugated into $S$. The
computations above apply to **all** such conjugates.
This completes Theorem L.

All groups and actions are on the input tables and their
listed sections, with $q\le |M_x|$ by II.2.8. The maps on
the field use arrays of at most $q$ entries, the operators
on $V$ use $2h$ binary coordinates, and any chain argument
has at most $2h$ strict dimension changes. The indicated
normalizer and fusion choices use finite lists and the
same bounds as [03-Transfer](03-Transfer.md). The conclusion
is exclusion and uses no catalogue hypothesis about $G$.
