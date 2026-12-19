# Components seen by an abelian Sylow subgroup

## 1. The induction and its first cases

We prove the following reduction, completed in
[AbelianSylow](AbelianSylow.md). Let $G$ be finite nonabelian
simple with abelian Sylow 2-subgroup $P$. Then $P$ is
elementary abelian. According to its rank the alternatives
are as follows.

* Rank two gives the projective groups of the Sylow four
  theorem of III.8.
* In rank at least three, if the involution centralizers
  are soluble, then $G=\operatorname{PSL}_2(|P|)$.
* The only other possibility has rank three. There is one
  involution class, the automizer of $P$ has order 21,
  and each involution centralizer has the form
  $$
        \langle t\rangle\times
         (\operatorname{PSL}_2(q)\rtimes\Gamma),\qquad
          q\ge5,\qquad q\equiv3,5\bmod8,                    \tag{1}
  $$
  with $\Gamma$ odd field automorphisms.

The identification of the ambient group in the last case
is separate. We use no such identification. We induct on
simple section order for precisely the assertions just
stated. Use $O$ for the odd core,
$$
       A=\Omega_1(P),\qquad H_x=C_G(x),\quad U_x=O(H_x),
       \quad X_x=H_x/U_x,\quad \pi_x:H_x\to X_x
                   \qquad(x\in A^\#).
$$
Thus $A$ consists of the elements of $P$ killed by two,
and $A^\#=A-\{1\}$. We usually name $P,A$ and their
members the same way in an odd quotient. The automizer
$L=N_G(P)/C_G(P)$ is odd, controls fusion in $P$ by
matching Sylow subgroups in centralizers, and acts
faithfully on $A$ by [III.2](../../RankTwo/02-shapes.tex).
It has no common nonzero fixed vector by the movement
corollary of [III.1](../../RankTwo/01-isolation.tex).
The rank is at least two by I and II.1. The rank-two case
is [III.2 and III.8](../../RankTwo/08-four-recognition.tex).

Suppose first that the rank is at least three and all
$H_x$ are soluble. In $X_x$ the Fitting subgroup is
$O_2(X_x)$ and is self-centralizing by I.2. Thus it
contains the abelian Sylow subgroup $P$, so equals $P$.
In particular $P$ is normal in $X_x$. For $y\in A^\#$
we have
$$
                         C_{U_y}(x)\le U_x .                 \tag{2}
$$
Indeed $H_x\cap H_y$ maps onto $C_{X_x}(y)$ by conjugacy
of involution lifts through $U_x$. The indicated image
of $C_{U_y}(x)$ is odd normal there, so centralizes the
normal 2-subgroup $P$, forcing triviality.

We record the use of [OddSpan](../../B4/OddSpan.md) at
arbitrary rank. For odd $A$-invariant $Y_x\le H_x$
satisfying (2) in place of $U_x$, put
$$
                  W=\langle Y_x:x\in A^\#\rangle .
$$
The seven groups on a single eight already generate $W$.
Indeed four-group generation of each $Y_x$ under any
four in that eight gives this assertion by (2).
OddSpan makes $W$ odd and gives $C_W(x)=Y_x$ for any
$x$ by using an eight through that point. The same
generation argument gives $W=\langle Y_x:x\in B^\#\rangle$
for every four $B\le A$.

Apply this to $U_x$. The normalizer of $P$ normalizes
$W$, and $H_x=U_x N_{H_x}(P)$ by the normality of the
projected Sylow subgroup. Hence all $H_x$ are in
$N_G(W)$ if $W\ne1$, and in $N_G(P)$ if $W=1$.
Either subgroup is proper in the indicated case.
If a proper subgroup $M\ge P$ contains all $H_x$ then
it contains the centralizers of all its involutions by
Sylow conjugacy in $M$. The commuting involution graph
is disconnected since a component in $M$ cannot contain
the entire conjugacy class of a vertex. Apply
[II.12](../../Embedding/12-recognition.tex).
The only row with abelian Sylow 2-subgroup is the
projective line, with elementary Sylow group of order
the field size. The other two rows have nonabelian
root groups by the coordinate products in II.2.
This proves the soluble-centralizer assertion.

## 2. Automorphisms on the proper simple sections

We list facts about a smaller simple section $J$ with
abelian Sylow 2-subgroup $V$, using only the induction
conclusions of §1. Then $V$ is elementary of dimension
$s\ge2$, and $N_J(V)$ contains an operator transitive
on $V^\#$. In addition,
$$
          |C_{\operatorname{Aut}(J)}(V)|_2=|V|,
          \qquad V\triangleleft C_{\operatorname{Aut}(J)}(V)
                    \quad\text{as inner automorphisms}.      \tag{3}
$$
When $s\ge3$ and $u\in V^\#$, we have
$$
   O(C_J(u))=1,\qquad
   C_{\operatorname{Aut}(J)}(C_J(u))\text{ is a 2-group}.
                                                               \tag{4}
$$
For $s=2$, $J=\operatorname{PSL}_2(q)$ with the range
in (1). In this case $C_J(u)$ is soluble. There is a
rotation in the four's normalizer by abelian Sylow fusion,
and (3) follows from III.8. In detail the field group
has odd order, and in $\operatorname{PGL}_2(q)$ the
centralizer of the four is the four itself. Centralizing
one involution preserves its eigenline pair. The other
involution interchanges the pair, so the commuting
diagonals have ratios of square one, and multiplying
by the interchange gives the remaining possibilities.

For $J=\operatorname{PSL}_2(2^s)$ the involution
centralizer is $V$, and the multiplicative scalars give
the transitive operator. Every automorphism is a projective
semilinear map by the proof of III.8 on the projective
line. Explicitly the Sylow subgroups are the point
translation groups and are permuted faithfully. After
a projectivity fix $\infty,0,1$. Conjugation on translations
and diagonal scalings gives additivity and multiplicativity
of the resulting permutation. Centralizing the full
translation group fixes $\infty$ and leaves only translations,
giving (3)–(4).

It remains to check the rank-three case (1). Here the
automizer of order 21 supplies the rotation of order
seven, and $C_J(u)$ has trivial odd core by (1).
We prove
$$
           C_{\operatorname{Aut}(J)}(C_J(u))=\langle u\rangle.
                                                               \tag{5}
$$
Write $D=C_J(V)$ and $N=N_J(V)$. Choose the four
$V\cap\operatorname{PSL}_2(q)$ in (1) over the prime
field as in [EightBalance §2](EightBalance.md). Then
$D=V\times\Gamma$. The action of $N$ on the odd cyclic
factor is trivial. Indeed it factors through the
automizer of order 21, whose commutator subgroup has
order seven, and a three-cycle can be chosen over the
prime field in (1). For the latter assertion the
prime-field four is Sylow even there and its normalizer
induces a three-cycle by fusion, also for the prime
three by the tetrahedral group on four points.

An automorphism fixing $C_J(u)$ pointwise fixes $D$
pointwise and sends each $n\in N$ to $n d_n$ with
$d_n\in D$, by its action on $V$. The odd coordinate
of $d_n$ is a homomorphism on $N/D$ trivial on the
three-cycle, hence zero. The other coordinates are
a cocycle in $V$ for the odd group $N/D$. Averaging
shows that it is a coboundary. Equivalently the
corresponding affine action has a fixed point, the
average of any orbit. The correcting element of $V$
is fixed by the three-cycle, so belongs to $\langle u\rangle$.
After this adjustment the automorphism fixes $N$ and
$C_J(u)$ pointwise. These generate $J$, since they
contain all centralizers at $V^\#$ and the graph
argument of §1 would otherwise give a soluble point
stabilizer containing $C_J(u)$ by II.12. This proves
(5).

Finally take a 2-element of $\operatorname{Aut}(J)$
centralizing $V$. It preserves the terminal derived
subgroup $S=\operatorname{PSL}_2(q)$ of $C_J(u)$.
On $S$ it agrees with a member of $V\cap S$ by the
rank-two calculation. Adjust by that member, leaving
an automorphism fixing $S$ and $u$. The image of a
field element in (1) then differs from it by a member
of $C_{C_J(u)}(S)=\langle u\rangle$, which is impossible
for an element of odd order unless it is unchanged.
Now (5) proves (3).

## 3. The product in one centralizer

Consider $X=X_x$ with $O(X)=1$ and abelian Sylow
subgroup $P$. Put $D=O_2(X)$ and $Y=C_X(D)$, so
$P\le Y$ and $X/Y$ is odd. The quotient $Y/D$ has
no nonidentity normal 2-subgroup since $O_2(Y)=D$.
It has no nonidentity normal odd subgroup either.
The preimage of such a subgroup has central Sylow
subgroup $D$, so has a characteristic normal odd
complement by transfer, contradicting $O(Y)=1$.

Thus the product of the minimal normal subgroups of
$Y/D$ is a direct product of nonabelian simple groups
and has trivial centralizer there. For clarity, each
minimal normal subgroup is characteristically simple.
Taking the images of a minimal normal subgroup of it
under automorphisms gives a product of simple factors
by mutual commutation of distinct minimal normal
subgroups and characteristic simplicity. Distinct
nonabelian minimal normal subgroups commute and are
centerless, and a nonidentity centralizer would contain
another minimal normal subgroup. This includes the
trivial quotient with an empty product.

Transfer from $Y$ into the abelian $P$ is injective on
the central $D$, acting there by an odd power. Thus
$Y'\cap D=1$. Each simple factor just obtained has a
unique perfect lift in $Y$: the derived subgroup of its
preimage maps onto the factor and intersects $D$ trivially.
The lifts $J$ are simple, mutually commuting and permuted
by $X$. They are strictly smaller simple sections since
$H_x<G$. Their Sylow subgroups $V_J=P\cap J$ are Sylow
by normality of the product and its direct factors.
Every member of $P$ preserves each $J$, since it fixes
the nonidentity members of $V_J$.

By (3) the action of $P$ on each $J$ is inner by $V_J$.
Correcting by those members puts any element of $P$
in the common centralizer, which in $Y$ is $D$.
Consequently
$$
   P=D\times\prod_J V_J,\qquad
   X=\left(D\times\prod_J J\right)N_X(P),\qquad
   X/\prod_J J\ \text{soluble}.                             \tag{6}
$$
The second assertion is the Sylow conjugacy argument
in the normal product containing $P$. For the third,
the subgroup in parentheses has odd index. In
particular $\prod J$ is exactly the terminal derived
subgroup. Its simple direct factors are intrinsically
specified, since these are its minimal normal subgroups.
We call them the components at $x$.

If $P$ has rank three and $H_x$ is nonsoluble, then
there is one such factor with a Sylow four. The central
$x$ belongs to $D$, which has rank one. If $P$ were
not elementary then $(2P)\cap A$ in additive notation
would consist of a single nonzero vector and zero,
by (6). This contradicts the fixed-vector test of §1.
Thus $P$ is an elementary eight. [EightBalance §§1,7](EightBalance.md)
gives (1), transitivity and the order-21 action. This
completes rank three in the induction.

## 4. Transport between two points

Assume now $r=\dim A\ge4$. For each component $J$ at
$x$ record the pair of binary subspaces
$$
                (V,B)=(A\cap J,C_A(J)),\qquad A=V\oplus B .
                                                               \tag{7}
$$
In particular $x\in B$. A rotation on $V$ fixing $B$
is induced in $L$. Indeed a corresponding element of
$J$ normalizes $P$ by (6). Lift to $H_x$ and adjust
through $U_x$ by Sylow conjugacy to normalize the
actual $P$. This gives the indicated action on $A$.

For distinct $x,y\in A^\#$ the common centralizer
$H_x\cap H_y$ maps onto $C_{X_x}(y)$ and $C_{X_y}(x)$
with odd kernels. After dividing each by its odd core
these are canonically isomorphic, with their copies of
$P$ identified. This follows since the preimage of
each odd core is the odd core of the common source.

Here are the simple factors of the terminal derived
subgroup of $C_{X_x}(y)$, unchanged after its odd
core is removed. For each $J$ as in (7) take the
projection $u$ of $y$ on $V$ along $B$.

* If $u=1$, retain $J$.
* If $u\ne1$ and $J$ has type (1) in rank three,
  retain the simple factor of $C_J(u)$ in (1).
  Its Sylow four is the plane in $V$ complementary to
  $\langle u\rangle$, and its fixed summand in $A$ is
  $B\oplus\langle u\rangle$.
* Otherwise retain nothing from $J$.

Indeed $C_{X_x}(y)$ intersects the product in (6)
in the product of the $C_J(u)$, and has soluble
quotient over this intersection. Their terminal derived
groups are exactly the listed factors by §2. Their
product is perfect and intersects the odd core trivially
since it has no nonidentity normal odd subgroup.
The centralizer in $A$ of each retained factor is
unchanged by this odd quotient since $A$ normalizes
the factor. Its intersection with $A$ is unchanged
as well. Indeed if $a=jw\in A$ with $j$ in the factor
and $w$ in the odd core, then $[j,w]=1$ by normality
and trivial intersection of the two products. Thus
$1=a^2=j^2w^2$ gives $w=1$. Hence both the moving and the fixed
summands of the retained factors agree under the
canonical isomorphism.

Call a pair in (7) maximal if no other such pair
simultaneously enlarges $V$ strictly and shrinks $B$.
For a maximal pair $(V,B)$ the component occurs at
**every** $y\in B^\#$ with this same pair. Indeed the
comparison just made retains it at $x$ when intersecting
with $H_y$. The opposite list must give a full component
since the second option would strictly enlarge $V$ and
shrink $B$. The component at each point is unique there
by the direct decomposition. The comparisons canonically
identify these simple groups with one another. They are
consistent around triples of points in $B$. To see this,
take the common centralizer of all the indicated points.
It maps onto the simultaneous centralizer of their images
in each $X_x$, by conjugating the elementary subgroup
through the odd kernel. More explicitly two conjugate
elementary subgroups with the same given images are
Sylow subgroups in the inverse image of that elementary
group. Conjugation by the odd kernel matches them
pointwise because projection is injective on either.
The same retained-factor calculation applies there
to the full component fixed by all the points. In
another rank-three component two independent nontrivial
projections cut the retained projective factor down to
a soluble subgroup. Indeed the second acts there by a
nonidentity inner involution after removal of the first
central axis. Thus
each identification is induced by the common source.

## 5. Disjoint maximal moving spaces

Apply [AbelianFusion](AbelianFusion.md) to the chosen
rotations for two maximal pairs. If they fail to commute,
their common fixed space has codimension three. A
nonzero $y$ there then gives both full components in
$X_y$. At that point the two pairs are identical or
have disjoint moving spaces each in the other's fixed
summand, by (6). In the identical case the two rotations
are full Singer cycles on the same space in an odd
transitive linear group. They commute by §§2,4 of
AbelianFusion. In the disjoint case they commute directly.
This contradiction proves commutation throughout.

Consequently distinct maximal pairs have disjoint
moving spaces $V$ each contained in the other's $B$.
Taking the indicated projections gives the direct sum
$$
      A=A_0\oplus\bigoplus_{V\in\mathcal V} V,\qquad
      A_0=\bigcap_{V\in\mathcal V}B_V,\qquad
      B_V=A_0\oplus\bigoplus_{W\ne V}W,                       \tag{8}
$$
where $\mathcal V$ indexes these maximal pairs.
The automizer $L$ permutes the pairs. Each $B_V$
has rank at least two. Indeed it contains its defining
point, and if it were a line there could be no other
maximal pair by their moving dimensions. It would then
be fixed globally, contrary to §1.

At an arbitrary $x$, the components with pairs maximal
are precisely those $V$ for which the coordinate $x_V$
in (8) is trivial. A nonmaximal pair must lie under a
maximal $(V,B_V)$, with $x_V\ne1$ by (6). Compare with
any $y\in B_V^\#$, which lies also in the fixed summand
of the nonmaximal pair. The retained list at $y$ can
only supply this pair from the full component on $V$,
since all other local moving spaces at $y$ are disjoint
from $V$. Thus $V$ has dimension three, its component
has type (1), and the nonmaximal pair is the internal
Sylow four of the centralizer of $x_V$ in this component.
Conversely every such internal factor occurs. Indeed
compare with $y\in B_V^\#$ and retain this simple factor
at $y$. A factor of a larger component on the $x$ side
could only have a maximal ancestor on the same $V$ by
(8). It cannot be the full component on $V$ since
$x_V\ne1$. The only proper pairs below $V$ have
dimension two by (7), so the retained factor must
itself be a component at $x$. This proves the whole
incidence description.

In this discussion the solvable alternative has already
been handled, so $\mathcal V\ne\varnothing$. We have
only transported simple subgroups in odd quotients.
No lifting of a component through an odd kernel has
been assumed. The final reduction in
[AbelianSylow](AbelianSylow.md) uses (8) to isolate the
odd images that can persist in an intersection.
