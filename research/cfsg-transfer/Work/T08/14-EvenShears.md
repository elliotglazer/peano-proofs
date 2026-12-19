# A common translation subgroup in projection

## 1. Result

**Theorem L$^+$.** Let $G$ be finite nonabelian simple.
Assume the equivariant normal components and matching
comparison of [L §1](12-EvenLine.md), with
$M=\operatorname{PSL}_2(q)$, $q=2^f\ge8$.
Then the condition $r_2(Q_b)\ge2$ at all labels of the
nonempty set $\Delta$ is impossible. The strong closure
input used below is the elementary abelian case of
[T05, Theorem S](../T05/01-statements.tex#L26), specifically
that a nontrivial elementary strongly closed subgroup of
a Sylow 2-subgroup of $G$ contains all its involutions.

We derive the finite configurations of
[EvenSylow](../../HighRank/standard/EvenSylow.md),
[EvenClosed](../../HighRank/standard/EvenClosed.md) and
[EvenExchange](../../HighRank/standard/EvenExchange.md).
The original arguments start from an actual standard component.
Here the relevant centralizer and normalizer actions will be
obtained from (C1) and the absence of an internal label.
We give the comparison and the exact remaining uses
of the three calculations.

By [L](12-EvenLine.md) and [its conclusion](13-Axes.md)
we have
$$
                     \Delta\cap K_b=\varnothing
                              \quad(b\in\Delta).               \tag{L9a}
$$
By [C](04-Singleton.md) there is a large crossing. Here
one may use C directly from its proof after (C1) with
the stated normality and matching, since it uses no
cover maximum after deriving (C1) and $M$ is simple.

## 2. A common translation group

At **every** large crossing $a,b$ with
$F\le C_{R_a}(b)$ a four through $a$, the action of $F$
on $M_b$ is by translations. Indeed it is faithful and
$F\le R_c$ for each $c\in F^\#$ by C §2. If a point
$c$ induces a field involution, a second nonzero point
$g$ in its field kernel induces a nontrivial inner
automorphism in the subfield centralizer of §1 of L.
In $H_c\cap H_b$, $C_{R_c}(b)$ is normal and contains $g$.
The projection of $C_{K_b}(c)$ onto $M_b$ is the whole
subfield group by parity. Thus the commutator of these
two fixed groups projects onto that simple group since
its image contains the commutators with $g$ and is
normal under the subfield group. The commutator lies
in $R_c\cap K_b$, contradicting (L9a).

At $b$ write the image of this $F$ as a graph over
a four in $Q_b$ with translations as its other
coordinates. Both coordinate maps are injective by
(L9a) and the crossing. Lift the direct product of
the full translation group $P$ and this four $D$
through $F$. Write $a=p d$ with $p\in P^\#$ and
$d\in D^\#$. Replace $b$ by $d$. This is still a
crossing with $a$, or the original $b$ would be
matched to $a$ by (C1) since all three commute.
We still have $P\le K_d$, $D\le R_d$ by (C1), so
after the replacement we have
$$
          b\in D,\qquad ab=p\in P,\quad
          F\le P D,\quad [P,D]=1 .
$$
Both fours at this pair act faithfully by translations
on the opposite components by the first paragraph.

The action of $P$ at $a$ is faithful by (L9a), so
its image is the full translation group $P_a$ by
the elementary rank bound in L §1. The image of $D$
acts by translations there as well, since it commutes
with $P$ and the centralizer of a full translation
group in the automorphism group consists of translations.
Consequently $\pi_a(PD)\le P_a\times Q_a$. Lift $P_a$
to a group $P'$ commuting with $PD$, by extending the
elementary group $\pi_a(PD)$ by $P_a$ and retaining
$PD$ in the lift. Thus $P'\le K_a$ and $P'$ centralizes
$b$. Its action at $b$ is faithful by (L9a), hence by
the full translations, the ones coming from $P$ since
it commutes with $P$.

We have $P'=P$. Otherwise take $x\in P'-P$ and choose
$z\in P$ inducing the same translation as $x$ at $b$.
Thus $y=xz\in R_b$ is a nonidentity involution and
$y\in\Delta$. It centralizes $a$, and acts at $a$
by a nonidentity translation, since $R_b\cap R_a$
is odd. In $X_a$ write $\pi_a(y)=u v$ in $P_a\times Q_a$.
Then $\pi_a(z)=\pi_a(x)u v$. If the translation
coordinate is trivial, $z\in R_a$ contradicts (L9a).
Otherwise a scalar at $a$ takes $u$ to $\pi_a(x)u$
while fixing $v$. Hence $z$ is conjugate to $y$ by
lifting and odd adjustment, again contrary to (L9a).
Write $V=P=P'$ for this common group of order $q$.

## 3. The elementary group and its marked subgroups

The element $b=ap$ acts in $X_a$ as the product of
a central involution and a translation in $M_a$.
Therefore $C_{X_a}(\pi_a(b))$ has trivial odd core
by (J10) in [09 §3](09-Generation.md). Similarly at
$b$. We can work in their common quotient
$(H_a\cap H_b)/O(H_a\cap H_b)$ as in L §4.
It contains $V\times Q_a$ and $V\times Q_b$.
The factors $Q_a,Q_b$ intersect trivially and commute
by normality and odd intersection. The action of $Q_a$
on $M_b$ is faithful and centralizes the whole of $V$,
so is by translations. Likewise on the other side.
Thus
$$
      V\times Q_a=V\times Q_b
$$
is elementary. Lift it simultaneously through the old
$P D$. Retain $V$ for the common translation group
and write $U,U'$ for the lifted $Q_a,Q_b$. Thus
$$
         E=V\times U=V\times U',\quad U\cap U'=1,\quad
                     |U|=|U'|=h=2^d,\quad 2\le d\le f .       \tag{L10}
$$
For consistency with EvenSylow this section uses $f$ for
the field exponent and $h$ for the size of $U$.

For each $u\in U^\#$ we have $V\le K_u$ by (C1).
The opposite point $u'\in U'$ in the same coset modulo
$V$ has $V\le K_{u'}$ likewise. Thus $u u'$ is a
nonidentity translation in both groups. In particular
$u,u'$ are a crossing, since $u u'\notin R_u$.
The common-quotient argument just given applies again,
yielding elementary $Q_u,Q_{u'}$. Now
$C_{R_u}(a)=C_{R_a}(u)$ by matching with $a$ in $U$.
These project onto the whole of $Q_u,Q_a$ respectively
since both are elementary. The kernels are odd, so
$|Q_u|=h$. Likewise $|Q_{u'}|=h$.

Identify $V$ with $K=\mathbf F_q$ via the translations
at $a$. The coordinate of $U'$ in $V$ identifies $U$
with an additive subgroup $A$ of $K$, with $1\in A$
after scaling. In coordinates $(u,v)\in A\times K$
the subgroups
$$
                    U_c=\{(u,cu):u\in A\},\qquad c\in K        \tag{L11}
$$
are obtained from $U=U_0$ and $U'=U_1$ by the lifted
multipliers at $a$. For every $y\in U_c^\#$ we have
$$
  y\in\Delta,\quad E\cap R_y=U_c,\quad
  V\le K_y,\quad Q_y\text{ elementary of order }h .           \tag{L12}
$$
Indeed this was just shown for the first two graphs,
using their orders and (C1) for the intersection, and
the multipliers are realized by actual conjugation.
Thus the nonzero points of the graphs partition $E-V$.
No point of $V^\#$ belongs to $\Delta$ by (L9a).

For the remainder call the members of
$\mathcal D=\bigcup_{u\in U^\#}u^G$ selected. The selected
points in $E$ are exactly $E-V$: to see the inclusion
of the other graphs we verify the shears next, initially
using just $\Delta$ as the marking inside $E$.

## 4. Normalizer and Sylow comparison

Put $B=N_G(E)$. It preserves $V$ by (L9a), (L12)
and permutes the graphs by the $R_y$ description.
It induces all shears
$$
                          (u,v)\mapsto (u,v+c u).              \tag{L13}
$$
For clarity the argument of EvenSylow §2 works as follows.
A normalizer action trivial on $E/V$ has the form
$(u,v)\mapsto(u,\tau(v)+a u)$ by its action on $U_0$.
Graph preservation forces $\tau(cu)=\tau(c)u$ by using
$1\in A$. The two full scalar groups provided at $a,b$
act trivially on $E/V$ and fix $U_0,U_1$ pointwise
respectively, by simultaneous odd lifting. For any
$c\in A-\{0,1\}$, multiplication by $c$ on $V$ commutes
with both scalar groups. A regular cyclic group on $V^\#$
is its own permutation centralizer. Hence the two groups
supply operations with this same action on $V$ fixing
$U_0$ and $U_1$ respectively. Their ratio is a nonzero
shear. Conjugate by the first scalar group to get (L13).
In particular all of $E-V$ is selected as claimed.

After removing a shear a member of $B$ preserves $U$.
Its action on $V$ is semilinear in the coordinates at
$a$, since $a$ goes to a matched point and the actual
elements of $V$ are identified by (C1) there. The image
of $U_1$ is a graph from the same list, so the entire
action is in
$$
             (u,v)\mapsto(\alpha u^\sigma,
                              \beta v^\sigma+c u^\sigma),
 \qquad \alpha A^\sigma=A,\quad \alpha,\beta\in K^\times.     \tag{L14}
$$
Moreover $C_G(E)$ has Sylow group $E$. A 2-element
centralizing $E$ acts at $a$ by a translation on $M_a$,
hence projects into $\pi_a(V)\times Q_a$. This bounds
the Sylow order by $qh$ through the odd kernel. By
central Sylow transfer $C_G(E)=E\times T$ with $T$ odd.

These are precisely the inputs of
[EvenSylow §§3–4](../../HighRank/standard/EvenSylow.md).
Take $Q$ Sylow in the inverse image of (L13).
It has order $q^2h$ and $B=T N_B(Q)$, $N_T(Q)=C_T(Q)$.
The latter equality follows because $T\triangleleft B$
is odd, so an element of $T$ normalizing $Q$ centralizes
it. Those sections calculate $Q'=Z(Q)=V$ and
$Q/V=A\oplus K$ with
$$
          (u,x)^2=(u+\gamma)x,\qquad
          [(u,x),(u',x')]=u x'+u' x                           \tag{L15}
$$
in $V$, for some $\gamma\in K$. Specifically the polar
pairing between $E/V$ and $Q/E$ comes from (L13);
the complementary $K$ is the displacement space of
a generator of the first scalar group lifted to $N_B(Q)$.
The polar form on this complement vanishes by the
linearized-polynomial calculation in EvenSylow §3
and the remaining additive square map commutes with
all multipliers. The computation uses only the stated
normalizer actions and $C_G(E)$, with no component
hypothesis.

By EvenSylow §4, $S$ Sylow in $N_G(Q)$ through $Q$ is
Sylow in $G$, and $S/Q$ embeds in the product of the
cyclic field group and the order-two exchange group.
Here $N_G(Q)$ preserves $E$ except possibly when
$\gamma=0$, $h=q$ and the two maximal elementary
groups $E$ and $E'$ over the axes of $Q/V$ are exchanged.
The kernel on $Q/V$ is $Q C_T(Q)$ and the actions
when preserving the axes are
$$
     (u,x)\mapsto(\alpha u^\sigma,(\beta/\alpha)x^\sigma),
                       \qquad v\mapsto\beta v^\sigma .         \tag{L16}
$$
The Sylow assertion there uses the elementary-rank
bounds on the three coordinates and normalizer growth.

## 5. Selected involutions in $C_G(V)$

For any selected $y$ centralizing $V$, the action of
$V$ on $M_y$ is faithful by (L9a), so gives its full
translation group. We have in fact $V\le K_y$.
For each $z\in V^\#$, if its projection at $y$ had
nontrivial $Q_y$ coordinate, it would be selected:
every involution lifting a product of a translation
and a nonzero $Q_y$ coordinate is selected. To check the
claim, transport $y$ to its representative in $U^\#$,
conjugate the translation group at that point into
the image of $V$ by the component fixing $Q_y$, and
use (L12), (L13) and odd lifting. This would contradict
(L9a). Thus $V\le K_y$ by odd index. Also $y$ is
conjugate into $U$ by $N_G(V)$, since after bringing
$y$ into $U^\#$ one can restore $V$ by Sylow conjugacy
in the canonical lift at the target.

This proves the required replacement for EvenSylow §5.
When there is no exchange, the selected involutions
of $Q$ are exactly $E-V$. Indeed $S\le N_G(V)$ and
$S\cap C_G(V)=Q$ by (L16), so $Q/V$ is abelian Sylow
in $C_G(V)/V$. Fusion on it by $N_G(V)/V$ is controlled
by $N_G(Q)/V$ by matching the two Sylow groups inside
the target centralizer of $C_G(V)/V$. The latter
normalizer preserves $E$, proving the assertion by
the preceding paragraph. In the exchange case both
$E-V$ and $E'-V$ are selected by exchange and these
are all the involutions of $Q$ outside $V$ by (L15).
The common $V$ lies in each corresponding $K_y$.

## 6. Exact use of the two exclusions

The following checks allow the remainder of
[EvenClosed](../../HighRank/standard/EvenClosed.md) and
[EvenExchange](../../HighRank/standard/EvenExchange.md)
to be read with *selected* for attached.

First, a selected involution $y$ acting by a field
involution on $V$ and preserving $E$ can be adjusted
by a shear to preserve $U$, as in EvenClosed §1.
Indeed its affine action on the graph indices has
linear part $z\mapsto c z^{\sqrt q}$, with the same
fixed and displacement space, so has a fixed index.
If a four $D\le U$ centralizes this $y$, then at
$u\in D^\#$ the action on $M_u$ by $y$ has field part,
since it acts nontrivially on its translation group
$V$. Thus $y,u$ are a crossing and $D$ acts by
translations at $y$ by §2. On $Q_y$ the action of $D$
is trivial since these translations are inner and
$Q_y$ is elementary. Thus $C_{R_y}(D)$ projects onto
$Q_y$ by parity on fibres. A Sylow group there is
elementary of rank $d\ge2$ through $y$. Its four
through $y$ must act by translations at $u$ by §2,
a contradiction. Consequently $|C_U(y)|=2$ and $d=2$
by the dimension of fixed points of an involution.

Also, whenever a field involution preserving one such
graph is unselected and is tested for fusion into $V$,
one uses a nonzero selected $u$ fixed in the graph.
At $u$ it acts by a field part on $M_u$. A hypothetical
fusion adjusted inside the centralizer of a central
target sends $u$ to another selected element of $S$.
In each use below the latter lies in $E-V$ or $E'-V$,
where the whole of $V$ belongs to the corresponding
canonical lift by §5. Thus the field involution would
act by an inner automorphism at the target label,
impossible by equivariance.

In the absence of exchange, $S/Q$ is cyclic of order
at most $f$ by (L16). If there is any selected involution
in $S-Q$, then $d=2$ by the first check and all involutions
outside $Q$ are conjugate under $Q$ by the successive
fixed-space adjustment on $Q/E,E/V,V$ in EvenClosed §1.
Otherwise the second check excludes fusion of any of
them into $V$. These are the inputs of EvenClosed §§2–3.
When $\gamma=0$ the elementary group $E'$ is strongly
closed: a field involution fusing into it could be
transported with a fixed selected $u$, using the bound
$f q^{3/2}\le q^2$ on its centralizer in $S$ there.
The image of $u$ lies in $E-V$, forcing the target
into $V$ by (L15). When $\gamma\ne0$, $V$ is strongly
closed by the argument on the $2q$-element groups
$V\langle y\rangle$ in EvenClosed §3. The rank test
there uses only (L15), (L16) and the marks on $Q$.
The two-hyperplane contradiction compares the subgroup
of order $q^2/2$ with the bound $qf$ on the normalizer
action, as in [13 §4](13-Axes.md). Each strong closure
contradicts the stated input of T05 since the subgroup
misses $U^\#$.

In the exchange case use EvenExchange §1 with (L15)–(L16),
$A=K$ and $\gamma=0$. Its splitting over the odd
centralizer uses (L13), the independent multipliers
obtained by exchange and $C_G(E)=E\times T$, all
available here. In the resulting coordinates the pure
field involution $\alpha$, if present, cannot be selected
by the first check, since $d=f\ge4$ when $f$ is even.
For the combined field and exchange involution
$\alpha\beta$, the fixed group in $Q$ has order
$q^{3/2}$ and elementary subgroups of order at most
$\sqrt q$ by EvenExchange (2). If it were selected,
this fixed 2-group would inject into $X_{\alpha\beta}$;
its intersection with the preimage of
$M_{\alpha\beta}\times Q_{\alpha\beta}$ would be elementary
by (L12), since the two projected Sylow groups are
elementary and the kernel is odd. That intersection
has index at most $f$, contradicting $q>f$. This
replaces the only use there of an actual product of
component and centralizer. A pure exchange $\beta$
centralizes $V$, so if selected it would be conjugate
into $U$ by $N_G(V)$ by §5. The diagonal and involution
lift count in $C_G(V)/V$ in EvenExchange §2 then
applies unchanged and excludes it.

Thus no involution outside $Q$ is selected. The
second check excludes fusion of $\alpha$ into $V$.
EvenExchange §§3–4 now use only the coset counts of
(2) there, the marks on $Q$, and coset transfer.
Specifically a field projection of order at least
four has a generator with middle power over $\alpha$,
so its field sign transfers nontrivially. For the
four projection, the field and combined involutions
cannot fuse by their equal Sylow centralizer orders
and the presence of a selected point only in the
former centralizer. The sign negative on field and
exchange then transfers at the field involution.
For just one exchange operation $\sigma$, with or
without field, the elementary group
$C_V(\sigma)\langle\sigma\rangle$ has the full shears
of order $q$ or $\sqrt q$ and the two-hyperplane
argument of EvenExchange §4 applies, since the smaller
size when present is at least four. Thus $\sigma$
does not fuse into $Q$ and its sign transfers.
All cases contradict perfection. This finishes
Theorem L$^+$.

The field computations, section quotients, choices of
simultaneous lifts and transfer signs use the listed
tables and the bounds in [03-Transfer](03-Transfer.md)
and [13 §5](13-Axes.md). The marked sets used for
normalizer actions are conjugacy-invariant subsets
of the original involutions. Neither an overgroup of
$G$ nor an isomorphism of two ambient groups has
been assumed.
