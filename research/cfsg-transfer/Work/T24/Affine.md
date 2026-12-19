# What follows from the full affine 2-local

## A1. Reduction

Take the hypotheses and ranges of [Linear, L1](Linear.md), replacing
its centralizer condition by the assumption that $P$ is a full 2-local.
In this note put $d=m-1$, $k=\mathbf F_q$ and $l=d+2$. Thus
$(d,q)$ is $(2,q)$ with $q\ge4$, $(4,2)$ or $(5,2)$.
The full result is A12. A2–A4 first treat the case of odd index.
The normal elementary subgroups of a unitriangular group can include
graphs mixing two ends, so A5–A11 and the two linked notes treat
the possible Sylow enlargement separately.

Use columns in the affine space of dimension $m$, so that $P$ in
homogeneous coordinates is the full parabolic
$$
      \begin{pmatrix}g&b\\0&1\end{pmatrix},\qquad g\in\mathrm{GL}_m(k).
$$
Let $A$ be its translation group. Since $P$ acts transitively on
$A^\#$ and $C_P(A)=A$, we have $O_2(P)=A$ by the fixed-vector test
on $A$. Every nonidentity normal 2-subgroup of $P$ equals $A$.
In particular the full 2-local assumption means $P=N_G(A)$.

Take a basis whose first vector is the translation parameter of $t$,
and write $B$ for the group with only its first row off the diagonal.
Then
$$
   Q=AB=
   \left\{\begin{pmatrix}1&b&c\\0&I_d&a\\0&0&1\end{pmatrix}\right\},
   \qquad X=A\cap B=Z(Q),\qquad
   H_0=C_P(t)=Q\rtimes L,\quad L=\mathrm{GL}_d(k).
$$
Here $a$ is a column, $b$ a row and $c\in k$. The parameter of $t$
in $X$ is one. Write $H=C_G(t)$ and $S$ for the full upper
unitriangular subgroup, a Sylow subgroup of $H_0$ and $P$ by the
basis count. The quotient $Q/X=V\oplus V^*$ uses the coordinates
$a,b$, and the square is $b(a)$ in $X$. The commutator is its polar
form. $L$ acts naturally and dually, with no normal 2-subgroup, so
$O_2(H_0)=Q$.

## A2. The centralizer 2-core when $S$ is Sylow in $G$

Assume now that $S$ is Sylow in $G$. Then $R=O_2(H)$ is contained in
$S\le H_0$ and is normal in $H_0$, so $R\le Q$. We have
$X\le C_Q(R)\le R$ by characteristic two. As additive $L$-modules,
$V,V^*$ are irreducible by transitivity and are inequivalent. Indeed
for $d\ge3$ the stabilizer of a nonzero vector fixes no nonzero form
by its shear group and the full $\mathrm{GL}_{d-1}(k)$. For $d=2$
an intertwiner for $\mathrm{SL}_2(k)$ is, after the usual alternating
identification, scalar even among additive maps. Commuting with each
elementary transvection forces preservation of both axes and compatibility
with multiplication by every field element. The arbitrary determinants
then exclude a nonzero intertwiner for $L$. Hence $R$ is $A,B$ or $Q$.
Indeed a submodule projecting onto both with trivial intersection with
each would be the graph of an intertwiner, and $R=X$ is excluded by
self-centralization. If $R=A$, then $H\le N_G(A)$ so $H=H_0$, which has
2-core $Q$.

Suppose $R=B$. Then $H$ acts on the elementary group $B$. The action of
$H_0$ fixes $X$ pointwise and is transitive on $B\setminus X$ by its
dual linear group and the translation shears. Thus one orbit $\Omega$
of $H$ contains $B\setminus X$. The complement lies inside $X$ and
contains $0,t$ in additive coordinates. Its additive span is invariant,
lies in $X$, and misses $\Omega$ since the orbit extends outside $X$.
Hence the complement equals this span. Its cardinality is even.
Therefore $|\Omega|$ is even. No member of $\Omega$ lies in $X$, since
any such member is fixed by the Sylow group $S$ and would have odd
orbit length. We deduce that $H$ preserves $X$.

Now the intersection of the kernels on $X$ and $B/X$ in $H$ is a normal
2-group. Indeed its action on $B$ lies in the additive shear group, and
the kernel there is $C_H(B)\le B$ by characteristic two with $R=B$.
But that intersection contains $A$, contradicting $R=B$. This proves
$R=Q$.

## A3. Graphs of alternating forms

Now $H$ acts by conjugation on $Q/X$, and its kernel is precisely $Q$.
In fact an element in the kernel preserves $A$ so lies in $H_0$,
where the assertion follows from the displayed linear action. Put
$D=H/Q$. We regard $L=H_0/Q$ as a subgroup of $D$ and write
$V=A/X$, $V^*=B/X$. The stabilizer $D_V$ is exactly $L$ and
$[D:L]$ is odd by the Sylow assumption.

Each $V'$ in the $D$-orbit of $V$ is totally singular for the square
form, since it is the image of a conjugate elementary subgroup of $Q$.
Even if the action of $D$ was initially only additive, $V'$ is a
$k$-space. The form and its polarization vanish on $V'$, hence also
on its $k$-span. This span has dimension at most $d$ by nondegeneracy
of the polar form, while $|V'|=q^d$. The stabilizer of $V'$ in $D$
acts faithfully on $V'$ by conjugacy from $L$ on $V$.

If $V'$ meets both $V,V^*$ nontrivially, choose nonzero
$x\in V'\cap V$, $y\in V'\cap V^*$. Then $y(x)=0$. The element
$1+xy\in L$ has difference on $Q/X$ given by
$$
                 (u,v)\longmapsto (y(u)x,v(x)y).
$$
It fixes $V'$ pointwise by perpendicularity to $x,y$. This contradicts
faithfulness. Thus $V'$ is a graph over $V$ or over $V^*$, of a
linear map to its dual. The singular condition says exactly that the
corresponding bilinear form is alternating. Moreover $V^*$ itself
does not belong to the orbit. Otherwise its stabilizer contains $L$
and has the same order, hence equals $L$. A transporter $V\to V^*$
therefore normalizes $L$. The only two $L$-invariant singular
$d$-spaces are $V,V^*$ by the module argument of A2. The normalizer
would interchange them, giving even $[D:L]$.

## A4. Counting the possible odd indices

The full $L$-orbits on either set of graphs are indexed by even ranks
of the alternating forms. This follows by splitting nondegenerate pairs
and the radical in a basis. When $d=2$, the nonzero forms make a single
orbit of size $q-1$, and their graphs are transverse to both halves.
The only possible index other than one is $q$, excluded by parity.

For $q=2$ the group $D$ acts linearly and preserves the square form,
since $H$ fixes its central values. The odd part of the index of $L$
in the full orthogonal group is
$$
                    \prod_{i=1}^{d-1}(2^i+1)
                    =\begin{cases}135&d=4,\\2295&d=5.\end{cases}
$$
For a direct count choose ordered hyperbolic bases. In residual dimension
$2i$ the form $b(a)$ has $(2^i-1)(2^{i-1}+1)$ nonzero singular vectors
by separating $a=0$ and $a\ne0$. A singular partner pairing to one has
$2^{2i-2}$ possibilities by adding the first vector to correct its
value. The remaining space is split. Indeed a maximal singular $i$-space
through the chosen vector is obtained by intersecting a fixed singular
half with its perpendicular hyperplane and adjoining the vector.
Projection modulo the first line gives a singular $(i-1)$-space in
the remaining space. Divide the resulting count by the order of
$\mathrm{GL}_d(2)$ from counting ordered bases. This gives the stated
odd part.

At $d=4$ the numbers of forms of ranks two and four are 35 and 28.
For rank two choose a radical plane and the unique nonzero alternating
form on the quotient, giving $(15\cdot14)/(3\cdot2)=35$.
The other count is $2^6-1-35$. At $d=5$ they are 155 and 868 by
choosing a codimension-two radical or a radical line, respectively,
giving $(31\cdot30)/(3\cdot2)$ and $31\cdot28$. A graph counted on
both sides corresponds to a nonsingular form and so occurs exactly
at rank four in dimension four. Consequently the index $[D:L]$
is among the numbers
$$
\begin{array}{ll}
 d=4: & 1+35a+28b,\quad 0\le a\le2,\quad 0\le b\le1,\\
 d=5: & 1+155a+868b,\quad 0\le a,b\le2 .
\end{array}
$$
The candidate lists are $1,29,36,64,71,99$ and
$1,869,1737,156,1024,1892,311,1179,2047$. In each list only one
divides the indicated odd part. Thus $H=H_0$ in all three ranges.

Applying [L1–L7](Linear.md) proves the asserted recognition from the
single full affine 2-local of odd index. All graph, order and module
calculations in this argument are in the table of $G$, its $Q/X$
and spaces of dimension at most ten over the given field. This uses
the finite-list bounds of L7 and does not require an enumeration of
automorphisms of arbitrary 2-groups.

## A5. A characteristic subgroup without a Sylow assumption

Drop the assumption on $[G:P]$. The group $Q$ is characteristic in $S$.
Here are details, since the analogous claim about the unordered pair
$A,B$ need not hold for abstract automorphisms of $S$.

The derived group $S'$ consists of the matrices with zero entries on
the first superdiagonal. These entries add, and elementary entries
farther up are commutators via an intervening coordinate. Suppose that
$D_0$ is elementary abelian normal in $S$, of order $q^{l-1}$, with
some $x\in D_0$ having $x_{a,a+1}\ne0$. Then
$$
                         |D_0|>q^{a(l-a)-1}.                          \tag{2}
$$
Indeed commute $x$ with $1+uE_{ia}$ for $i<a$ and with $1+uE_{a+1,j}$
for $j>a+1$, using the convention $xhx^{-1}h^{-1}$. The differences
from identity in the two lists are respectively
$$
 u(xe_i e_a^t x^{-1}-e_i e_a^t),\qquad
 u(xe_{a+1} e_j^t x^{-1}-e_{a+1} e_j^t).
$$
The first has rows at most $i$ and columns at least $a$, with
$(i,a+1)$ entry a nonzero multiple of $u$. The second has rows at most
$a+1$ and columns at least $j$, with $(a,j)$ entry a nonzero multiple
of $u$. Commuting the first with $1+E_{a+1,j}$ gives all multiples
of $x e_i e_j^t$ as differences. This gives the whole rectangle on
rows $<a$, columns $>a+1$, by triangular elimination. Products in either
list separately add the differences. In the product of the two lists
the extra cross term is in the rectangle. Reading the column above
$(a,a+1)$ and the row to its right distinguishes $q^{a-1}q^{l-a-1}$
products modulo that rectangle by triangularity. The resulting subgroup
has zero entry at $(a,a+1)$, giving the strict inequality by $x$.
For $2\le a\le l-2$ we have $a(l-a)\ge2(l-2)\ge l$, impossible.
Thus no interior first-superdiagonal entry ever occurs in $D_0$.

It suffices to treat $x_{12}\ne0$ by inverse transpose and reversal of
the basis. For $l=4$ the only position outside $Q$ is already excluded.
For $l\ge6$ take any $y\in D_0$ and any $r\ge4$. Commute $y$ with
$1+E_{3r}$ and the result with $1+E_{23}$. Since the intermediate
difference has rows at most three and columns at least $r$, the latter
difference is
$$
                         e_2 e_r^t(y^{-1}-1).
$$
Commutation with $x$ forces this to vanish by the first row, so all rows
of $y$ from four on are unit rows. For $4\le j<l$ the commutator with
$1+E_{jl}$ now has difference $(y-1)e_j e_l^t$ supported in the first
three rows. It commutes with the commutator of $x$ with $1+E_{23}$.
The latter difference restricted to the first three columns is
$x_{12}E_{13}$. Thus $y_{3j}=0$. Commutation with $x$ next forces
$y_{2j}=0$. We have proved $D_0\le Q$. Since $A,B$ are themselves
examples and generate $Q$, this proves the characteristic assertion.

For example over the binary field one can replace the first-row
subgroup by matrices with arbitrary first row off the diagonal, and
extra entries $x_{3l}=x_{12}, x_{2l}=x_{13}$. Their differences square
to zero. Multiplication adds their first two coordinates with the cross
term $x_{12}y_{13}+x_{13}y_{12}$ added at the last first-row position.
They form a normal subgroup of $S$ for $l\ge6$. In the middle
unitriangular block the alternating form on the first two row
coordinates is invariant, and conjugation by $Q$ changes only the
common center. This explains the need to allow alternating graphs.

## A6. The possible normalizer actions

Set $M=N_H(Q)$ and now write $D=M/Q$ acting on $Q/X$. The faithfulness,
stabilizer and singular-graph arguments of A3 remain valid, except
for the exclusion of $V^*$ by parity. If $D=L$, then $N_G(S)$ lies
in $P$. Indeed it preserves $Q$ by A5, thus $X$, and the diagonal
subgroup in $P$ normalizing $S$ is transitive on $X^\#$. Adjust to
fix $t$ and use $M=H_0$. This implies $S$ Sylow in $G$.

Suppose $D$ acts irreducibly as an additive group of operators.
Then $O_2(D)=1$ by the fixed-vector test, and $O_2(M)=Q$.
The normalizer observation of [UnitaryCentral, C6](UnitaryCentral.md)
gives $R=O_2(H)\le Q$. Characteristic two gives $X\le R$,
and irreducibility and self-centralization give $R=Q$. Hence $H=M$.

Every conjugate of $A$ containing $t$ is an $H$-conjugate by
transitivity in $P$, so belongs to $Q$. The same holds with any
$u\in A^\#$ in place of $t$ and the corresponding $Q_u$. For
$u\in A\setminus X$, the intersection $Q\cap Q_u$ is $A$ since their
images in $P/A$ are the shear groups with two different image lines.
Thus distinct conjugates through $t$ intersect only in $X$. For the
ones other than $A$ use conjugation by $H$, which preserves $X$.
In particular all the $d$-spaces in the orbit of $V$ are pairwise
disjoint off zero. Its size is at most $q^d+1$.

Each member other than $V$ is a graph over $V^*$. For $d=5$ a rank-two
graph orbit already has size 155, a rank-four one 868. For $d=4$
the sizes are 35 and 28. Each exceeds the bound. For $d=2$, if a
nonzero graph occurs then all $q-1$ occur. If $V^*$ occurs also, the
orbit has odd size $q+1$, impossible by the final normalizer argument
of A3. If $V^*$ does not occur, its nonzero vectors are exactly the
remaining nonzero singular vectors, since there are
$(q^2-1)(q+1)$ in the split four-space. This would make $V^*$ invariant.
Thus in every irreducible case there are exactly two members, $V,V^*$,
and $[D:L]=2$. Accordingly $H$ preserves the unordered pair $A,B$ and
interchanges them.

If $D$ is reducible and $D>L$, it preserves $V^*$ by the two
inequivalent constituents under $L$. Its orbit of $V$ then consists
of graphs of alternating forms over $V$. They include a nonzero form.
For $d=2$ the orbit therefore contains every such graph. For $d=4,5$
the action is binary linear, and the stabilizer of $V^*$ in the full
isometry group is the semidirect product of $L$ and the additive group
of alternating forms. This is obtained by reading the diagonal blocks
and imposing preservation of $b(a)$ on the shear block. The latter
module is irreducible. In general the exterior powers of a binary
natural module are irreducible for its full linear group. On exterior
monomials the difference of a transvection with identity replaces one
prescribed index by another if present and the new one absent, and is
zero otherwise. Applying this difference and its reverse projects
onto exactly the monomials having the old index and missing the new
one. Intersect the projections to isolate one prescribed monomial
of nonzero coefficient, then permute the basis. Top and bottom
degrees are immediate. The dual statement is identical. Thus in
these two binary cases $D$ is the entire indicated stabilizer of
$V^*$. This is the case studied next.

## A7. Consequences of the binary alternating subgroup

Assume the last case of A6 with $d=4$ or $5$. Write $X_t=\langle t\rangle$,
$B_t=B$, $Q_t=Q$, $H_t=H$, $M_t=M$, $R_t=O_2(H_t)$, and use
corresponding notation for every other nonzero translation, transported
by $P$. Put $V=A/X_t$. For $u\in A$ and a binary linear form $\phi$
on $A$ with $\phi(u)=0$, let $h(u,\phi)=1+u\phi$ in the linear part
of $P$. Then
$$
                 B_u=\langle u,\ h(u,\phi):\phi(u)=0\rangle
                         \qquad(u\ne0).
$$
The generators $u$ here are the translations themselves.

Take a rank-two alternating form $f$ on $A$ with radical $C$ containing
$t$. Each $s\in C$ defines a subgroup
$$
             A_s=\{a\,h(s,f(a,-)): a\in A\}.
$$
Its group law on parameters is $a+b+f(a,b)s$, so it is elementary
and contains $C$. We have $A_0=A$. For $s\ne0$ its image in $Q_s/X_s$
is the graph of $f$ on $A/X_s$, hence $A_s$ is a conjugate of $A$ by
an element $g_s\in M_s$ by A6. Choose $g_s$ inducing that pure
alternating shear. It centralizes $X_s$, and modulo $X_s$ acts on $A$
by $a\mapsto a\,h(s,f(a,-))$. Adjust by an element of $B_s$ to fix
all of $C$ pointwise, possible since the changes in its lifts there
are linear into $X_s$.

These adjustments also give
$$
                     g_s A_v g_s^{-1}=A_{v+s}\qquad(v\in C).           \tag{3}
$$
Indeed take $Q_C=A\rtimes\operatorname{Hom}(A/C,C)$ with the second
factor acting by shears. It has center $C$, and
$Q_C/C=(A/C)\oplus \operatorname{Hom}(A/C,C)$ with commutator
the evaluation pairing. In particular it normalizes $A_s$,
centralizes $C$ and acts trivially on $A_s/C$. Inside $N_G(A_s)$
the largest subgroup with these last two properties is
$g_s Q_C g_s^{-1}$ by the affine chart there. By order these groups
agree. In $Q_C/C$ the summand $\operatorname{Hom}(A/C,C)$ is intrinsic.
Each rank-one map has commutator image of dimension one and they
span that summand, while a vector with nonzero first component has
commutator image all of $C$, of dimension $m-2\ge3$. The action
of $g_s$ on the quotient by this summand is identity by its effect
on $A$. The evaluation pairing and pointwise fixation of $C$ then
give identity on the summand too. This proves (3).

Choose $u\in C$ independent of $t$. Then $g_u\in H_t$ sends $A$ to
$A_u$, which is not contained in $Q_t$ by the image directions of its
shears. It also fails to normalize $B_t$. Indeed $B_t\le N_G(A)$
but $h(t,\phi)\in B_t$ with $\phi(u)=1$ sends $A_u$ to $A_{u+t}$
since it fixes $f$. Thus neither $Q_t$ nor $B_t$ is normal in $H_t$.

We claim
$$
                     R_t\cap P=B_t.                                 \tag{4}
$$
The intersection is contained in $Q_t$ by normality in $H_0$.
It is $M_t$-invariant since it is $R_t\cap Q_t$. If contained in
$X_t$, then $N_{R_t A}(A)=A(R_t\cap P)=A$ forces $R_t\le A$,
impossible by characteristic two since then $R_t\le X_t$. The
remaining choices are $B_t,Q_t$ by the alternating shears and the
module calculation of A2, using $X_t\le R_t$. In the latter case
$Z(R_t)=X_t$ by $C_{H_t}(Q_t)=X_t$, which follows from $C_G(A)=A$
and the commutator pairing. The second center of $R_t$ normalizes $A$
since it commutes with it modulo $X_t$, so lies in $Q_t$. It strictly
contains $X_t$ by the center theorem for $R_t/X_t$. Being
$M_t$-invariant, it must be $B_t$ or $Q_t$, each impossible since it
is normal in $H_t$. This proves (4).

For independent $t,u\in A$ it follows that
$$
                 [C_{R_t}(u),C_{R_u}(t)]=1 .                         \tag{5}
$$
The factors are normal in $C_G(t,u)$. Their intersection is
$A$-invariant, with no nontrivial $A$-fixed point since $C_G(A)=A$
and (4) gives $R_s\cap A=X_s$. Counting orbits of $A$ makes the
intersection trivial. We use this stronger conclusion throughout.

## A8. The first two layers at $t$

If $J\le R_t$ is normal in $H_t$ and contains $X_t$ properly, then
$B_t\le J$. Indeed $(J/X_t)^A\ne1$ and lifts of these fixed elements
normalize $A$, so lie in $B_t$ by (4). Irreducibility of $B_t/X_t$
under $L$ gives the claim. We can choose $E_t$ normal in $H_t$
and containing $B_t$ in one of two ways, using the same choice under
transport by $P$.

* If $Z(R_t)>X_t$ take $E_t=\Omega_1 Z(R_t)$. Otherwise put
  $J=Z_2(R_t)>X_t$. If $Z(J)>X_t$ take $E_t=\Omega_1 Z(J)$.
  In both cases $E_t$ is elementary and contains $B_t$ by the claim.
* Otherwise $Z(R_t)=Z(J)=X_t$. Then $J/X_t$ is elementary since
  $[J,R_t]\le X_t$ and hence squares in $J$ centralize $R_t$.
  Its commutator form modulo $X_t$ is nondegenerate. Each $r\in R_t$
  acts on $J$ trivially modulo $X_t$, hence by an inner automorphism
  using this pairing. Thus $R_t=J C_{R_t}(J)$ and the factors
  intersect in $X_t$. The second factor must be $X_t$, since otherwise
  its quotient by $X_t$ has nontrivial center and any lift from that
  center belongs to $Z_2(R_t)=J$. Thus $E_t=R_t$ is extraspecial with
  center $X_t$.

Write $F_t=E_t\cap M_t$. Its image in $D=M_t/Q_t$ is exactly the
alternating shear subgroup. Indeed the image is a normal 2-subgroup,
hence contained in that subgroup by the fixed-vector test on the
quotient $L$. For a rank-two $f$ as in A7 take $g_u$ of (3) and
$b=h(t,\phi)$ with $\phi(u)=1$, $\phi(t)=0$. The commutator of $b$
and $g_u$ belongs to $E_t$ and sends $A$ to $A_t$ by (3), since
$b$ acts on the labels by $v\mapsto v+\phi(v)t$. As a transporter
in $H_t$ it differs from $g_t$ on the right by an element of
$N_{H_t}(A)=H_0$. Thus it belongs to $M_t$ and realizes the specified
shear in the image, by the containment just proved. Such forms span,
and the kernel is $B_t$ by (4).

All of $F_t$ centralizes $B_t$. In the extraspecial case the
commutator would otherwise give a nonzero $L$-map
$\bigwedge^2 V^*\to (B_t/X_t)^*=V$. This is impossible by the
irreducibility in A6 and the unequal dimensions. In the elementary
case commutation is automatic. We may therefore choose $g_t$ **in**
$F_t$ for every rank-two $f$ and adjust by $B_t$ as before.

For clarity the entire action of $F_t$ on $Q_t$ has the following form.
Represent $Q_t$ by triples $(a,b,c)\in V\times V^*\times\mathbf F_2$
with product $(a+a',b+b',c+c'+b(a'))$, by A1. Conjugation by a lift
of the alternating shear $f$ is
$$
              (a,b,c)\longmapsto
                      (a,b+f(a,-),c+p(a)),                           \tag{6}
$$
where $p(a+a')=p(a)+p(a')+f(a,a')$. Indeed it centralizes $B_t$,
so comparison on the first summand suffices, and the product law
gives the equation. Multiplication by members of $B_t$ changes $p$
by all linear forms. Thus $F_t/X_t$ is identified, additively and
with the natural $L$-action, with the binary polynomials of degree
at most two on $V$ modulo constants. Its linear subspace is $B_t/X_t$.
The kernel before quotienting is $C_{H_t}(Q_t)=X_t$. The action
of $A/X_t$ on these polynomials is translation of the argument modulo
constants, by taking the difference in (6).

## A9. The extraspecial option has a rigid filtration

Suppose $E_t=R_t$ extraspecial. Write $W=E_t/X_t$ with its
nondegenerate commutator form $\beta$ and invariant square form
$\mathcal Q$. The action of $H_t$ on $W$ has kernel $R_t$.
Indeed any inducing the identity acts on $R_t$ by an inner
automorphism by nondegeneracy, and $C_{H_t}(R_t)\le R_t$ by
characteristic two. Write $T_a$ for the action of $a\in V=A/X_t$,
and $\partial_a=T_a-1$. These commuting operators have square zero
and satisfy
$$
        \partial_{a+b}=\partial_a+\partial_b+\partial_a\partial_b .
$$
Put $W_0=0$ and
$W_j=\{w:\partial_a w\in W_{j-1}\text{ for all }a\in V\}$.
These spaces are $L$-invariant and eventually fill $W$, by fixed
points under the 2-group on each nonzero quotient.
We have $W_1=B_t/X_t$ since an element commuting with $A$ modulo
$X_t$ normalizes $A$. Also $W_2=F_t/X_t$. Indeed $E_t$ normalizes
$B_t$ since $[E_t,B_t]\le X_t$. An element commuting with $A$
modulo $B_t$ therefore normalizes $Q_t$, and the converse follows
from (6). These spaces have their natural descriptions by linear and
quadratic polynomials from A8.

Each nonzero successive layer embeds $L$-equivariantly into
$\bigwedge^j V^*$ by
$$
      w\longmapsto
      \big((a_1,\ldots,a_j)\mapsto
      (\partial_{a_1}\cdots\partial_{a_{j-1}}w)(a_j)\big).
$$
Here the input belongs to $W_j$ and the element evaluated in the
last position belongs to $W_1=V^*$. The formula is multilinear by
the difference identity, since an additional difference gives zero.
It is symmetric in the first $j-1$ arguments with repetitions giving
zero there. The last pair is alternating as well by (6) on $W_2$.
Thus it is alternating, and its kernel in $W_j$ is $W_{j-1}$ by
definition. The image is the whole exterior power by A6. In
particular each difference between successive layers acts by
contraction of the corresponding forms.

The last degree is exactly $d-1$. To prove this, note that
$\sum_a\partial_a W$ lies below the top layer and equals
$W_1^\perp$ by adjointness of each $T_a$ and nondegeneracy.
The quotient by this sum is $W_1^*=V$ by $\beta$. It maps onto the
top layer, thus that layer is $V$ by irreducibility. Among the degrees
$2,\ldots,d$ the dimension $d$ occurs only at $d-1$ for $d=4,5$.
Consequently $\dim W=2^d-2$, $W_{d-2}=W_1^\perp$, and the top layer
is identified with $V$ by writing a form as $\operatorname{vol}(z,-)$
for the unique nonzero volume form and $z\in V$. This identification
gives exactly the pairing with $W_1$ because an endomorphism of $V$
commuting with $L$ is scalar, by elementary matrices. The only nonzero
scalar is one.

For each nonzero $a$ the transformation $T_a$ satisfies
$$
                         \beta(w,T_a w)=0\quad(w\in W).               \tag{7}
$$
Indeed the left side is a linear function, by self-adjointness over
the binary field. It is invariant under the stabilizer $L_a$, and
vanishes on $W_1$. On any layer of degree $2\le j<d$ its possible
induced invariant functional belongs to $(\bigwedge^j V)^{L_a}=0$.
To see the vanishing, include $a$ as the first basis vector and
split using its complement of dimension $d-1$. The full linear group
on that complement leaves no nonzero exterior vectors except in
degrees zero and $d-1$, by A6. The remaining possibility is its volume
vector in degree $d-1$, which changes under adding $a$ to one
complementary basis vector. Induction up the layers proves (7).

It follows that $\partial_a$ has even rank, by the alternating
bilinear form $\beta(x,\partial_a y)$. The rank is at most
$2^{d-1}-1$ by square zero. Its lower bound from contraction on the
layers is
$$
                   \sum_{j=2}^{d-1}\binom{d-1}{j-1}=2^{d-1}-2 .
$$
Indeed the leading images on different layers are independent.
Thus equality holds at the lower bound. Moreover
$\mathcal Q(\partial_a w)=\beta(w,T_a w)=0$ since $T_a$ preserves
$\mathcal Q$.

## A10. Contradiction by adding commuting transformations

Let $u\in A$ independent of $t$, also denoting its image in $V$ by
$u$. Then
$$
         W(u)=C_{E_t}(u)/X_t
$$
has dimension $2^{d-1}-1$. In fact $\ker\partial_u$ has dimension
$2^{d-1}$, and the condition on a lift that its commutator with $u$
in $X_t$ be the identity removes one dimension by the members of
$B_t$. Also $\operatorname{im}\partial_u\subseteq W(u)$. Indeed a
commutator with the involution $u$ is inverted by it, and the
vanishing of $\mathcal Q$ on the image gives square one for the
commutator itself. Since $\ker\partial_u=(\operatorname{im}\partial_u)^\perp$
and $W(u)$ extends this image by just one dimension, $W(u)$ is a
maximal totally isotropic subspace for $\beta$.

By (5), $C_{E_u}(t)$ acts pointwise trivially on $W(u)$ and acts
faithfully on $W$ since its intersection with $R_t$ is trivial.
The pointwise stabilizer of a maximal totally isotropic half in
the symplectic group acts trivially on the quotient by the half,
by duality. It is an elementary shear group. Thus $C_{E_u}(t)$
is elementary, and exchanging $u,t$ gives the same for $C_{E_t}(u)$.
In particular $W(u)$ is totally singular for $\mathcal Q$ as well.
For every transformation $r$ from $C_{E_u}(t)$ we conclude
$$
                     \beta(w,r w)=\mathcal Q((r-1)w)=0                \tag{8}
$$
since the image of $r-1$ lies in $W(u)$.

Use a fixed complement in $A$ to the line of $t$ to realize $V$ and
$L$ inside $P$. Take $u$ in this complement. Let $0\ne\alpha\in V^*$
annihilate $u$ and extend it by zero on $t$. Set $r=h(u,\alpha)$.
Then $r\in C_{B_u}(t)$, so (8) holds. For each
$a\in\ker\alpha$ independent of $u$, the product $a r$ is conjugate
to $a$ in $H_t$. To see this choose a linear form $\gamma$ killing
$u,t$ with $\gamma(a)=1$. At $u$ use (6) with polynomial
$p=\gamma\alpha$ on $A/X_u$. The corresponding element of $F_u$
centralizes $t$ and sends the translation $a$ to $a h(u,\alpha)$
since $p(a)=0$ and $f(a,-)=\alpha$. Hence (7) also holds for
$T_a r$ acting on $W$.

Choose $a_1,\ldots,a_{d-2}$ a basis of a complement to $u$ in
$\ker\alpha$. All nonempty subset sums are independent of $u$.
Adding the resulting identities and (8) yields
$$
                    \beta(w,\partial_{a_1}\cdots
                               \partial_{a_{d-2}} r w)=0 .
$$
Take $w$ with top coordinate $z$ satisfying $\alpha(z)=1$.
The left side is exactly
$\operatorname{vol}(z+u,a_1,\ldots,a_{d-2},z)$ by A9, since $r$
acts on the top layer as on $V$. This volume is one, a contradiction.
Thus only the elementary case in A8 can occur. All spaces here are
bounded by dimension 30, and the filtration and commutator operations
are finite table tests.

## A11. The nonbinary shear cannot lift

It remains to examine the reducible case $D>L$ of A6 for $d=2$
and $q=2^f\ge4$. We show it is impossible already at $M=N_H(Q)$.

The action on $Q/X$ of any member of $M$ is semilinear. Indeed it
transports the commutator pairing $\beta$ by the additive bijection
$\delta$ induced on $X=k$, with $\delta(1)=1$ since $t$ is fixed.
For each nonzero $v\in Q/X$ the double perpendicular of its
perpendicular hyperplane gives the line $kv$ by nondegeneracy.
Consequently the images of $v$ and $cv$ are proportional.
Pairing with the image of any $w$ with $\beta(v,w)=1$ shows the
coefficient is $\delta(c)$. Iteration gives multiplicativity of
$\delta$, which is thus a field automorphism. This action factors
through $D$.

By A6 we have $[D:L]=q$, and the kernel on the field contains $L$.
The field automorphism group has size at most $f<q$, so the kernel
strictly contains $L$. The kernel acts by linear isometries preserving
$V^*$. Such an element is a product of a member of $L$ and a shear
$$
                          (a,b)\mapsto(a,b+F(a))
$$
for an alternating linear map $F:V\to V^*$, by preserving the square
and polar forms. Thus a nonzero shear has a lift $g\in M$ fixing $X$
pointwise. Its image commutes with the subgroup $L_1=\mathrm{SL}_2(k)$
in $D$, since alternating forms in dimension two are multiples of
the determinant form. In particular the commutator with each element
of the block copy of $L_1$ lies in $Q$.

We can arrange that $g$ centralizes $B$. It acts there by
$(b,c)\mapsto(b,c+\ell(b))$ with $\ell:V^*\to k$ additive, using
the triple coordinates of (6), now over $k$. Comparing $g$ with its
conjugate by a diagonal $\operatorname{diag}(s,s^{-1})\in L_1$,
$s\ne1$, shows $\ell\circ(h-1)$ is $k$-linear for the corresponding
dual diagonal action $h$ or its inverse. Indeed the discrepancy is
induced by conjugation by a member of $Q$, which changes $c$ on $B$
by a $k$-linear form. Since $h-1$ is invertible, $\ell$ is linear.
Remove it by multiplying $g$ by a member of $Q$.

Now (6) applies to this lift, with $F(a)(a')$ the alternating pairing
on $V$. For each $h\in L_1$ the function
$$
                             p(ha)+p(a)
$$
is $k$-linear. Indeed both shear lifts being compared centralize $B$,
so their discrepancy in $Q$ belongs to $C_Q(B)=B$ and acts on the
first summand by a linear form. Apply this to the same diagonal as
above on each axis separately. The restrictions of $p$ to the axes
are additive by (6). The differences are their composites with the
invertible scalars $s-1,s^{-1}-1$, so both restrictions are linear.
As $F$ is nonzero, (6) gives
$$
                        p(x,y)=c_1 x+c_2 y+c_3 xy,\qquad c_3\ne0.
$$
The change $x\mapsto x+y$ produces the difference $c_1 y+c_3 y^2$,
which is not $k$-linear since $q>2$. This is the required contradiction.
The calculation uses only the commutator and square maps in $Q$, and
in particular allows arbitrary additive changes in lifting the binary
group coordinates over $k$.

## A12. Full affine recognition

Assume $G$ simple nonabelian of characteristic two type with connected
involution graph and $e(G)\le3$. Suppose one full 2-local in $G$ is
isomorphic to the natural affine group
$$
                         \mathbf F_q^m\rtimes\mathrm{GL}_m(q)
$$
for $m=3$, $q=2^f\ge4$, or $m=5,6$, $q=2$. Then
$G\cong\mathrm{PSL}_{m+1}(q)$, with the tag-2 witness at $(0,m,2,f)$.
The bound on $e(G)$ is needed here only for the binary cases.

Indeed if the action in A6 reduces to $L$, the Sylow argument there
gives A2–A4. The irreducible case is excluded by
[Interchange, I1–I5](Interchange.md). For every other case the
alternating graph analysis applies. A11 excludes it for $m=3$.
For the binary cases A7–A10 leave just the elementary module,
excluded by [Boolean, D1–D5](Boolean.md). Thus we obtain the original
centralizer test of [L1](Linear.md) and its proof gives the actual
model map and measured parameters. All auxiliary groups in A5–A11
are subgroups or sections of the input table. Word, involution and
normalizer choices use bounded finite searches, linear calculations
use the indicated spaces over fields bounded by $|A|$, and the extra
binary spaces have fixed bounds. Together with the cited chart
proofs this gives an $I\Sigma_1$ implication. Existence of this affine
local on an arbitrary input remains a separate structural condition.
