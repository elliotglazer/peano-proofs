# A reciprocal grid or an interchange of two elementary groups

## K1. Statement and the selection

Assume [T08 C](../T08/04-Singleton.md) in the singleton case
$M=\operatorname{PSL}_2(q)$, $q\ge5$ odd, $q\equiv3,5\bmod8$.
Use full preimages $K_i,R_i$ as in
[T12 07 §1](../T12/07-ReciprocalGrid.md). In particular $G$ is
nonabelian simple, $\Delta$ is nonempty and conjugation-invariant,
every involution in $R_i$ belongs to $\Delta$ and is matched
with $i$, and the common-centralizer comparison (C1) of T08 C
holds. Each $Q_i=R_i/B_i$ has elementary rank at least two.
All odd kernels $B_i$ are unrestricted.

**Theorem.** Either there is a reciprocal internal grid as in
T12 07 (4), or the Sylow and fusion configuration of K10 holds.
In the grid case [J1–J6](TwoGrid.md) and
[T12 09](../T12/09-GridCompletion.md) supply odd completion on
that grid. For $q\ge11$ this is impossible by
[T08 G](../T08/05-Reciprocal.md) and [H](../T08/06-Pairs.md)
with generation as in [LineFour §2](../../HighRank/standard/LineFour.md).
For $q\ge11$ [M1–M3](TwoTori.md) also exclude the second
alternative directly at K3. At $q=5$ use [T12 13](../T12/13-FiveGrid.md)
on the grid, and [L1–L4](TwoCentralizer.md) followed by
[T12 14](../T12/14-SharedFive.md) on K10.

Consider the subset
$$
          \Delta_0=\{i\in\Delta: K_i\cap\Delta=\varnothing\}.
$$
It is conjugation-invariant and closed under matching. Indeed if
$i,j$ are matched, $C_{K_i}(j)$ maps onto $M_i$ by odd fixed
lifting. All involutions of $K_i$ are conjugate in $K_i$ by the
single involution class in $M_i$ and Sylow conjugacy over its
odd kernel. Thus the presence of such an involution in $\Delta$
is detected in the common centralizer, where (C1) identifies
membership in $K_i$ and $K_j$ for two-elements. This proves
closure. We first deduce the theorem from $\Delta_0=\varnothing$,
then analyze a nonempty $\Delta_0$.

## K2. A grid from internal involutions

Suppose $\Delta_0=\varnothing$. Every involution of every $K_b$,
$b\in\Delta$, belongs to $\Delta$. Let $A$ be any Sylow two-subgroup
of $K_b$, thus an inner four. In a Sylow subgroup of $H_b$ through
$A$ choose a four $E\le R_b$ through $b$. This is possible by the
rank assumption and centrality of $b$, and $[E,A]=1$ since the
commutator lies in the odd kernel. Set $V=E\times A$.

The matched class of $b$ in $V$ is exactly $E^\#$ by the inner
action of $A$. For $y\in A^\#$, $V\cap R_y$ meets $E$ trivially,
since otherwise (C1) gives a match of $y$ with $b$. It has
dimension at least two since $\alpha_y(V)$ is projective of
elementary rank at most two. Thus $V\cap R_y$ is the graph of
a linear map $A\to E$ killing $y$. The three-cycle on $A$
induced by its inner normalizer fixes $E$ pointwise, by lifting
over $B_b$ as in J2. If the map has rank one, its three translates
have distinct kernels and the same image line. The difference
of any two maps has nonzero kernel, so their graphs intersect
nontrivially, contradicting the matching partition by (C1).
We have proved that **every such $A$ is matched**.

The intersection $V\cap K_y$ is independent of $y\in A^\#$
by (C1). It is nontrivial by the lifting argument of J2.
Indeed $V$ is the unique Sylow group at two of $C_G(V)$, by
joint injection at $b,y$ and the projective centralizers of
the two faithful fours. Each of those centralizers is exactly
the four, also for a projective four with exterior sign, by
the rotation and reflection calculation at its inner point.
A nonidentity inner involution in $\alpha_y(V)$ lifts to a
$V$-fixed involution of $K_y$ by parity on its odd fibre.
The space $V\cap K_y$ is disjoint from $A$ by odd intersection
of $R_y,K_y$. It is invariant under the three-cycle on $A$
fixing $E$. Hence it lies in $E$, since otherwise subtracting
the transform of a vector gives a nonzero vector of $A$.

Take $1\ne r\in V\cap K_y$. Then $A\le K_r$ by (C1) at $b,r$,
including the case $b=r$. In a Sylow subgroup $S$ of
$H_r\cap H_y$ through $V$, $B=S\cap K_y$ is an inner Sylow
four through $r$, by [T12 07 §3](../T12/07-ReciprocalGrid.md).
By the assertion just proved at $y$, this four is matched.
Thus $B\le R_r\cap K_y$ and $A\le R_y\cap K_r$. They commute
in $S$, since $[K_y,R_y]\le B_y$. This is the required grid.

## K3. The remaining selection forces four matched planes

Suppose from now on that $\Delta_0\ne\varnothing$. Call a point
marked if it belongs to $\Delta_0$. At any marked point $i$,
no involution of $K_i$ is marked. The restricted version of
T08 C supplies a large crossing at marked points, with a
matched four $F$ of marked points centralizing a crossed
marked point $b$. Its action on $M_b$ is faithful. No such
four can have exterior sign at the other point. Otherwise the
inner generator lies in $K_b$ by [T12 07 §2](../T12/07-ReciprocalGrid.md),
impossible. No field part occurs since the degree is odd.

Choose a Sylow subgroup of $H_b$ through $F$ and put $A$ equal
to its intersection with $K_b$. This is a four. The inner image
of $F$ is precisely the full projected inner Sylow four, so
$F$ centralizes $A$ by injectivity of the projection on $A$.
Write $\chi:F\to A$ for the isomorphism giving that action
on $M_b$. The map
$$
               f\longmapsto f\chi(f)\in R_b
$$
is injective since $F\cap A=1$. Its image $E$ is a four of
matched points. In fact $b\in E$. Otherwise $\langle E,b\rangle$
is a matched eight acting faithfully on $M_f$ for any $f\in F^\#$,
by the odd intersection of $R_b,R_f$, impossible.

Put $V=E\times A=E\times F$. The inner normalizer of $A$ supplies
a three-cycle fixing $E$ pointwise. Thus $F$ and its two images
are disjoint planes apart from zero and, with $E$, cover exactly
$V-A$. All these twelve points are marked, while $A^\#$ has none.
These four planes are exactly the matched classes on the marked
points of $V$. Indeed they are matched planes and distinct such
planes cannot be included in a single class, since that would
put all of $V$ into the corresponding kernel, including $A^\#$.

For each marked point $i$ in $V$ we have
$$
             V\cap K_i=A,\qquad V\cap R_i=T_i,                 \tag{2}
$$
where $T_i$ is its matched plane. Indeed each other plane acts
faithfully, and by the preceding exterior exclusion its action
is inner. Thus $\alpha_i(V)$ is an inner four. The Sylow group
at two of $C_G(V)$ is $V$ by the same joint injection used in
K2. Lift the inner four point by point into $C_{K_i}(V)$ by
parity on the odd fibres. The lifts of its three involutions
belong to $V$ and are unmarked, proving (2). In particular the
inner normalizer of $A$ at $i$ induces a three-cycle on $A$
fixing $T_i$ pointwise.

## K4. The action on the four-space

Write $N=N_G(V)$ and $U=N/C_G(V)$. Identify $V$ additively with
$\mathbb F_4^2$ so that $A$ is the second coordinate, $E$ the
first and $F$ the graph of the identity, using the three-cycle
of $A$ to define multiplication by $\omega$ of order three.
Then the four marked planes are precisely the graphs
$a=t e$ for $t\in\mathbb F_4$, on vectors $(e,a)$. We have
$$
 \begin{gathered}
 U\ \le\
 \{(e,a)\mapsto (u e^\sigma,\ w a^\sigma+t u e^\sigma):
     u,w\in\mathbb F_4^\times,\ \sigma\in\{1,2\},\
     t\in\mathbb F_4\},\\
 T=\{(e,a)\mapsto(e,a+t e)\}\ \le U,\qquad
 \gamma:(e,a)\mapsto(e,\omega a)\ \in U .                     \tag{3}
 \end{gathered}
$$
Indeed $U$ preserves $A$ and the four graphs. Correcting the
image of $E$ by a graph addition in the displayed ambient group
leaves two binary linear bijections. Each has the form scalar
times a field power by counting six possibilities, and the
exponents coincide by the image of the identity graph. For
the lower bound take the three-cycles on $A$ fixing $E$ and
$F$ pointwise, using (2). Taking powers to equalize their actions
on $A$ and dividing gives a nonidentity graph addition, and
$\gamma$ gives them all. Thus $T$ is a normal four, and $U/T$
has Sylow order at most two.

For a marked $r\in V$, let $S_r$ be Sylow at two in $H_r$
through $V$. We have
$$
       S_r\cap K_r=A,\qquad S_r\cap R_r=T_r,\qquad
       S_r\le N,\qquad |S_r|\in\{16,32\}.                       \tag{4}
$$
The first equality follows from (2). For the second, the
normalizer of $T_r$ in $S_r\cap R_r$ centralizes $A$ and
normalizes $V$. By (3) a two-element fixing $A$ pointwise
and preserving one marked plane acts trivially on $V$.
Since $V$ is Sylow in $C_G(V)$, this normalizer is just $T_r$.
Normalizer growth proves the second equality. The two normal
subgroups generate $V$, proving the third assertion. Finally
the action on $M_r$ has Sylow order at most eight by odd field
degree. This gives the stated orders.

We will need one consequence concerning a marked involution
$z$ centralizing a marked $r\in V$ and acting by exterior sign
at $r$. Then
$$
                             z\sim_G r .                       \tag{5}
$$
In fact $C_{R_z}(r)$ cannot contain a four, since one through
$z$ would violate the exterior exclusion of K3. Also $C_{R_r}(z)$
has only the involution $r$. To see this take $S_r$ through
$r,z$ for this argument, conjugating the whole configuration
at $r$ inside $H_r$ so that $V$ lies in it. In (3) the element
$z$ induces a nontrivial action on the inner four $A$, since
an exterior reflection in the dihedral eight fixes there only
the half-turn. It consequently acts nontrivially on $T_r$,
as the exponents on $A$ and $V/A$ coincide. This gives the
assertion inside $S_r$, and on the full centralizer by choosing
$S_r$ through any proposed four and $z$.
At either end $i$ of the crossing with opposite point $j$,
take a $j$-invariant Sylow subgroup of $R_i$ by intersection
with a Sylow subgroup of $R_i\langle j\rangle$ through $j$.
The fixed group has only the involution $i$ and is proper by
rank. Parity on its cosets supplies a second fixed coset. Its
representative has nonidentity displacement fixed and inverted
by $j$, hence equal to $i$. Thus $j\sim_G ij$ on both sides,
proving (5) as in [T08 (C3)](../T08/04-Singleton.md).

## K5. The Sylow extension of the graph additions

Write $O=O(C_G(V))$. Since $V$ is central Sylow in $C_G(V)$,
transfer gives $C_G(V)=V\times O$. The preimage of $T$ in
$N/O$ is a normal two-group of order $64$. Choose $P$ Sylow
at two in $N$ through $V$, and use its isomorphism to its image
in $N/O$ to represent this normal subgroup by $P_0\le P$.
Then $[P:P_0]\le2$. Throughout K5 the actions of $N/O$ on
$P_0$ are taken in that quotient. The elements of $P$ and
their multiplication are unchanged.

We have $Z(P_0)=A$, since the centralizer of $V$ in $P_0$ is
$V$ and the common fixed space of the additions is $A$.
Moreover $P_0/A$ is elementary. Indeed each $x\in P_0-V$
has $x^2\in V$ fixed by its nonidentity addition, hence in $A$.
Identify $V/A$ with $E$ and $P_0/V$ with the parameter group $T$
of (3). On $P_0/A$ the action of $\gamma$ is well-defined since
$V$ acts trivially. Its fixed space is $E$ and the image of
$\gamma-1$ is an invariant complement identified with $T$ by
projection. This decomposition is invariant under $N/O$.
Indeed the conjugates of $\gamma$ in (3) are $\gamma^{\pm1}$
times additions, and $P_0$ acts trivially on $P_0/A$.

With these coordinates the square of a lift to $P_0$ is
$$
                   Q(e,t)=et+\beta t\in A
                         \qquad(\beta\in\mathbb F_4).            \tag{6}
$$
It is well-defined since $A$ is central elementary. Its polar
form is the commutator since $P_0$ has class two. The form
vanishes on $E$ and on $T$, the latter because an alternating
binary pairing on a two-space is fixed on arguments by the
three-cycle, while $A$ has no nonzero invariant vector. The
mixed commutator is $et$ by (3). The restriction of $Q$ to $T$
is therefore linear and commutes with multiplication by $\omega$,
so is multiplication by $\beta$. For the first coordinate of
$V$ the restriction is zero.

If $P>P_0$, every element of $P-P_0$ acts by nonidentity
involutions on the three binary planes $E,T,A$. In fact (3)
requires the common exponent $2$, and on $T$ the action is
$t\mapsto(w/u)t^2$. Each of these actions has fixed line equal
to the image of the action minus one. The same fixed-space
identity holds on $P_0/A=E\oplus T$. It follows that
$P-P_0$ has involutions and they form one $P$-class.
For existence take any representative $x$. Its square modulo
$A$ is fixed, so multiply $x$ by a member of $P_0$ to move its
square into $A$. Correct there by the same identity. For
conjugacy match two involutions first modulo $A$ by conjugating
with $P_0$, using that their difference modulo $A$ is fixed,
then match them exactly by conjugation with $A$.

For any such involution $d$, $C_{P_0}(d)$ has order eight and
is nonabelian. Indeed each fixed coset in $P_0/A$ has fixed
lifts since its displacement in $A$ is fixed by $d$ and removable
by $A$. There are two lifts per coset. The two independent fixed
lines of $E,T$ give a nonzero commutator by (6). In particular
$d$ centralizes a marked $r\in V-A$, lifting the fixed nonzero
point of $E$. It acts by exterior sign at $r$ since its action
on $A=S_r\cap K_r$ is nontrivial and $V\langle d\rangle$ is a
two-group in $H_r$. The field part is trivial, and an inner
two-group would centralize the inner four.

No elementary group of order sixteen in $P$ can meet $P-P_0$.
Otherwise its intersection with $P_0$ would be an abelian eight
in $C_{P_0}(d)$ for such a $d$. In $P_0$ all elementary groups
of order sixteen contain $A$, since a totally commuting space
in $P_0/A$ has binary dimension at most two. Indeed for a
nonzero $(e,t)$ the equation $e t'+e't=0$ defines its
$\mathbb F_4$-line. By (6) the only possible groups are $V$
and, when $\beta=0$, the preimage $V'$ of $T$.

## K6. One elementary group of order sixteen

First suppose $\beta\ne0$. By K5, $V$ is characteristic in $P$,
so $N_G(P)\le N$. Thus $P$ is Sylow at two in $G$ by normalizer
growth. Fusion within $V$ is controlled by $N$. Indeed for
$x\in V$ choose $y\in x^G\cap P$ with largest centralizer in $P$.
Then $C_P(y)$ is Sylow in $C_G(y)$ by Sylow conjugacy. A conjugation
taking $x$ to $y$ may be adjusted in $C_G(y)$ to carry $V$ into
$P$. It must carry $V$ onto $V$ by uniqueness. The same choice
of $y$ works for any other conjugate in $V$.

No involution $z\in P_0-V$ is marked. Otherwise $A$ acts faithfully
at $z$, since all involutions of $R_z$ are marked. In the
coordinates of (6) the image of $z$ is $(\beta,t)$ with $t\ne0$.
Choose $h\in P_0$ with image $(\omega\beta,\omega t)$. It commutes
with $z$ and $h^2=(\omega^2+\omega)\beta t\in A^\#$.
Yet at $z$ the action of $h$ centralizes the projective four
of $A$, so has order at most two, contradicting faithfulness
on $A$.

The point $\beta\in E$ is invariant under $N$. It is the
unique first coordinate of square-zero vectors $(e,t)$ with
$t\ne0$, and the decomposition in K5 is invariant. On $P_0$
take the homomorphism to $\mathbb F_2$ given by the first
coordinate modulo $\langle\beta\rangle$. It extends to $P$
since a representative $d$ of the remaining coset can be
taken involutory and its action preserves this homomorphism.
Call the extension $\lambda$. If an involution outside $P_0$
is marked, (5) and K5 make it conjugate to a point of $V$
over $\beta$, the fixed nonzero vector of its action on $E$.

Take any $x\in V$ with first coordinate outside
$\langle\beta\rangle$. It is marked. All conjugates in $P$
therefore belong to $V$ and have $\lambda$-value one by the
fusion control and the preceding paragraph. This contradicts
simplicity by transfer. Explicitly, for right coset representatives
$p_i$ of $P$ in $G$ use the homomorphism
$$
      g\longmapsto \sum_i \lambda(u_i(g)),\qquad
      p_i g=u_i(g)p_{i^g},\quad u_i(g)\in P.
$$
Multiplying the equations gives additivity. At $x$ the two-cycles
contribute zero and the odd number of fixed cosets each contribute
one. The same test will be used below.

## K7. The second elementary group

It remains that $\beta=0$, with two elementary groups $V,V'$.
In $P_0$ the involutions are exactly the nonidentity points of
their union by (6). Choosing elementary complements to $A$
in $V,V'$ and multiplying them in this order gives coordinates
on $P_0$. By the mixed commutator they satisfy
$$
   (e,t,a)(e',t',a')=(e+e',t+t',a+a'+te').
$$
This is the upper unitriangular group of degree three over
$\mathbb F_4$. All twelve points of $V'-A$ are conjugate
in $G$. The action of $\gamma$ permutes the three nonzero
parameters $t$ transitively, and $V$ acts transitively on each
fibre by the mixed commutator. These actions in $N/O$ give
actual fusion preserving $A$ by Sylow conjugacy over $O$.
Indeed $P_0 O$ is normal in $N$ and the lift of $\gamma$
may be adjusted by $O$ to normalize $P_0$. This correction
centralizes $V$, and $P_0$ maps isomorphically to its image.
In particular either
every point of $V'-A$ is marked or none is.

Take $\widehat P$ Sylow at two in the setwise stabilizer in $G$
of $\{V,V'\}$, through $P$. The latter stabilizes $V'$ by K5.
The stabilizer of $V$ in $\widehat P$ is exactly $P$ by its Sylow
choice. Thus $[\widehat P:P]\le2$, with the other coset, if
present, interchanging $V,V'$. In that event all points of
$V'-A$ are marked. The group $P_0$ is normal in $\widehat P$.
Indeed $P$ is normal there, $A=V\cap V'$ is invariant, and
$P_0=C_P(A)$. The quotient $\widehat P/P_0$ embeds into the
product of the action on the two groups and the action on $A$.
The latter has order at most two. Thus the quotient is elementary
of rank at most two.

There are no further elementary groups of order sixteen in
$\widehat P$. For an involution interchanging the two groups
the fixed space on $P_0/A$ is a graph identifying $E$ with $T$.
Every nonzero vector on that graph has nonzero square by (6).
So an elementary group containing the involution meets $P_0$
only inside $A$. To reach order sixteen would require containing
$A$ and mapping onto an order-four quotient acting nontrivially
on $A$, impossible. Thus $N_G(\widehat P)$ preserves the pair,
and $\widehat P$ is Sylow in $G$ by normalizer growth.

For every marked $r\in P_0$ we have
$$
                             A\le K_r .                         \tag{7}
$$
This was proved in (2) on $V$. If $V'-A$ is marked, each
$R_r\cap V'$ there is a plane by the projective rank bound and
its trivial intersection with $A$. These four matched planes
partition $V'-A$, and act faithfully and by inner elements
at points in the other planes by K3. The same proof as (2)
gives (7), now with $V'$ in place of $V$. In particular this
argument does not require an interchange when $V'-A$ is marked.

## K8. The two kinds of interchange

For brevity call a coset of $P_0$ in $\widehat P$ an interchange
if its elements interchange $V,V'$. Call it linear if it fixes
$A$ pointwise and semilinear otherwise. Write $a_0$ for a nonzero
fixed point of $\widehat P$ on $A$. If $P>P_0$ call $P-P_0$
the determinant coset, by K5.

The involutions in any one nonidentity coset of $P_0$ form at
most one $P_0$-class. For the determinant coset this was proved
in K5. For the semilinear interchange repeat the proof using
the sum of the two exchanged planes in place of $E\oplus T$.
On that sum the image of the action minus one is its fixed
graph, by dimension. On $A$ use the fixed line. This proves
existence too, and gives a centralizer of order eight in $P_0$,
with all its noncentral elements of order four by (6). It is
quaternion since all nonzero fixed vectors in $P_0/A$ have
the same nonzero square $a_0$.

Suppose a linear interchange contains an involution $w$. Its
fixed graph on $P_0/A$ is given by $t=\lambda e$ for some
$\lambda\ne0$. In fact write its action as $(e,t)\mapsto
(j^{-1}t,je)$ for a binary linear isomorphism $j$. Preservation
of $Q$ gives $(j^{-1}t)(je)=et$ for all $e,t$, so $j$ is
scalar. Each point of this graph has a lift $u=x x^w$ with
$x\in V$, inverted by $w$. Thus the displacements on its full
preimage are the squares $u^2=\lambda e^2$, filling $A$.
Consequently
$$
 C_{P_0}(w)=A,\qquad w^{{P_0}}\supseteq wA .                   \tag{8}
$$
Conjugating modulo $A$ using the same fixed graph as above
puts any other involution of the coset into $wA$. This proves
the assertion. We need no existence claim for this coset.

Since $\widehat P/P_0$ is abelian, for any of these involutions
its centralizer in $\widehat P$ maps onto $\widehat P/P_0$, by
adjusting a conjugator in $P_0$. In particular, if both a
determinant and an interchange occur, an involution $d$ in the
determinant coset is unmarked. Otherwise $d$ is conjugate by (5)
to a marked $r$ of $V$ as in K5. Hence $|H_d|_2\le32$ by (4),
and $C_{\widehat P}(d)$ of order $8\cdot4=32$ would be Sylow
in $H_d$. It would contain an elementary sixteen, which must
be $V$ or $V'$ by K7, yet $|C_{P_0}(d)|=8$.

In all cases **a determinant involution $d$ is not conjugate
to $a_0$**. Suppose the contrary. Choose such a conjugation
carrying $C_{\widehat P}(d)$ into $\widehat P$, by adjustment
in $C_G(a_0)$. A marked $r$ of $V$ fixed by $d$ exists by K5,
and $d$ acts with exterior sign at $r$. If its transported
point $r'$ belongs to $P_0$ this contradicts (7). If there
is no interchange this finishes the proof, since $d$ is now
unmarked and all determinant involutions are conjugate.

Otherwise $r'$ can only be an interchange. The point $a_0$ of
the original configuration is the commutator of two elements
of $C_{P_0}(d)$, one from each side, by K5. Its image belongs
to $P_0$ and is unmarked. Thus the image belongs to $A$, since
both $V-A$ and $V'-A$ are marked here. It differs from $a_0$,
the image of $d$. As $r$ centralizes both, $r'$ centralizes
$A$, so $r'$ is a linear interchange. But some member of the
determinant coset centralizes $r'$ by (8) and the centralizer
surjection. On $A$ it acts as a transposition fixing $a_0$.
The group $A$ acts faithfully at the marked $r'$, since all
its nonzero elements are unmarked. Its unique nonidentity
inner point under the proposed exterior action of $a_0$ must
be fixed by the transposition, because inner membership is
invariant. This point can only be $a_0$, a contradiction.

If there is no interchange we are done. Indeed if $V'-A$
is marked, $A$ is now strongly closed in $\widehat P=P$.
If $V'-A$ is unmarked, then $V'$ is strongly closed. To check
the latter assertion, a determinant involution cannot fuse
to a member of $V'-A$. Otherwise it is unmarked, and we may
take a conjugate in $V'-A$ having Sylow centralizer at two
in $P$. To see this maximize the centralizer there in its
class. All members of $V'-A$ have centralizer of order at
least sixteen from $V'$, while a determinant involution has
centralizer of order sixteen in $P$. No point in $A$ is in
this class by the previous paragraph. Now adjust a conjugation
to carry the marked $r$ centralized by $d$ into $P$, as above.
It would give a point in $V-A$ centralizing a point in $V'-A$,
impossible by (6). In both cases the elementary strong-closure
theorem [T05 S](../T05/01-statements.tex) in the simple $G$
would require all involutions of $P$ to belong to this strongly
closed group, impossible since $V-A$ is missed.

## K9. Fusion of a linear interchange

Suppose a linear interchange involution $w$ is conjugate to $a_0$.
Then $W=\langle w,A\rangle$ is an elementary eight with all
nonidentity points conjugate to $a_0$, by (8). Every conjugate
of $W$ in $\widehat P$ is $\widehat P$-conjugate to $W$.
Indeed its intersection with $P_0$ lies in $A$, and its image
modulo $P_0$ has order at most two by absence of determinant
involutions in the class. Thus it contains $A$ and must use
a linear interchange, which gives the assertion by (8).
In particular $N_{\widehat P}(W)$ is Sylow in $N_G(W)$.
One also has a member of $N_G(W)$ moving $A$. Take a conjugator
sending $w$ to $a_0$, place the transported eight in $\widehat P$
by adjustment inside $C_G(a_0)$ and apply the assertion.

On $W$ the group induced by $N_{P_0}(W)$ is the full four $B$
of additions $w\mapsto w c$, $c\in A$, fixing $A$ pointwise.
The preimage of $B$ here is the full preimage of the fixed graph
in (8). In the induced group of $N_G(W)$ take the conjugate
$B'$ corresponding to another plane $A'$ in the orbit of $A$.
The member of $B'$ adding the common point of $A,A'$ is a
transvection preserving $A$ and acting on it nontrivially.
Together with $B$ it generates a two-group of order eight.
Hence a determinant coset must exist. In fact the action of
the Sylow group $N_{\widehat P}(W)$ has order at most four
without it, since $w$ acts trivially on $W$.

There is a determinant involution $d$ centralizing $w$.
Take a representative of that coset fixing $w$, as in K8.
Its square belongs to $C_{P_0}(w)=A$ and is fixed by its
transposition on $A$. Correct by $A$ to obtain $d$. On $W$
this element is a transvection acting nontrivially on $A$.
It is conjugate **as an action** to a member of $B'$ inside
the induced group. Indeed the two transpositions on $A$ can
be matched by their generated subgroup of
$\operatorname{GL}_2(2)$, using lifts preserving $A$. Once the
actions on $A$ coincide, the images of $w$ differ by at most
the nonzero fixed point of the transposition, since both
actions square to one and are trivial modulo $A$. Conjugation
by $B$ supplies this last adjustment.

Conjugate $d$ in $N_G(W)$ to induce a nonidentity element
of $B$, and then into $N_{\widehat P}(W)$ without changing
the action. For the last adjustment use Sylow conjugacy in
the preimage of $B$, as $B$ is contained in the induced
Sylow group. The resulting involution centralizes $A$ and
cannot lie in $P_0$, since all representatives there of
nonidentity additions have nonzero square by (8). Thus it
is a linear interchange involution, contradicting K8 since
$w\sim_G a_0$. This excludes the proposed fusion.

## K10. The remaining configuration

Both $V-A$ and $V'-A$ are marked by K8. The three points of
$A^\#$ are conjugate. Some point of their class lies outside
$A$ in $\widehat P$, since otherwise $A$ would be strongly
closed, contrary to T05 S. By K8 and K9 the only possibility
is a semilinear interchange. All its involutions are therefore
conjugate to $a_0$. If a determinant coset also occurs,
its involutions are unmarked by K8 and are not conjugate to
$a_0$. Consequently the homomorphism $\widehat P\to\mathbb F_2$
trivial on $P_0$ and on the semilinear interchange, taking the
value one on the other two cosets, has value one on **all**
conjugates of a determinant involution in $\widehat P$.
The transfer of K6 contradicts simplicity.

We conclude that
$$
        P=P_0,\qquad |\widehat P|=128,\qquad
        \widehat P=P_0\rtimes\langle v\rangle
$$
with $v$ a semilinear interchange. Here $P_0$ has order $64$,
centre $A$ elementary of order four, the square map (6) with
$\beta=0$, and elementary groups $V,V'$ of order sixteen meeting
in $A$. The eight involutions in $\widehat P-P_0$ have
$C_{P_0}(v)$ quaternion of order eight and are conjugate in
$G$ to the three points of $A^\#$. The other twenty-four
involutions are all marked and conjugate, since the twelve of
$V'-A$ are conjugate by K7 and $v$ interchanges the two groups.
For a marked point $r\in V-A$, $V$ is Sylow in $H_r$ by (4)
and the choice of $P$ inside $N$. More explicitly, $S_r$ in (4)
lies in $N$ and may be placed in $P=P_0$ by conjugation in
$N$. No marked point of $V$ has centralizer in $P_0$ larger
than $V$ by (6). In $X_r$ the group $Q_r$ has Sylow four
given by the image of $T_r$, and $M_r$ has Sylow four given
by $A$. In fact $Q_r$ is exactly this four. The automizer
of its Sylow four is odd and fixes $r$, hence trivial. Thus
central Sylow transfer supplies a normal odd complement, trivial
by $O(Q_r)=1$ since $Q_r\triangleleft X_r$. The four is even
central in $X_r$, since the action fixes $r$ and a Sylow
subgroup of $X_r$ centralizes the four. Finally
$X_r/(Q_r\times M_r)$ is cyclic odd by the odd field projection
and the absence of even index over that product.

The calculations through the Sylow and fusion assertions use
subgroup choices and quotients in the given finite table, the
fifteen vectors of $V^\#$, the four-element field and Sylow
groups of order at most $256$. The transfer sum has at most
$|G|$ terms. The T05 invocations here use its simple case at
the ambient $G$ itself. Together with the bounded proofs there
and in T08 and T12 these constructions are uniform in $I\Sigma_1$.

