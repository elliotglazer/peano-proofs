# Independent regular fours through an odd kernel

## 1. Setting

Use [LSg §1](LargeSingleton.md) for $G,H_t,B_t,X_t$
and (M). Assume $m=4k+r\ge8$, $0\le r\le3$ and
$$
                 X_t=\langle\bar t\rangle\times T_m
$$
where $T$ denotes the alternating or the symmetric family.
For the symmetric family assume $r\le1$. Write
$\ell=m-4$ and call members of $t^G$ red. Put
$$
 V=V_1\times\cdots\times V_k,\qquad
 E=\langle t\rangle\times V,\qquad E_i=\langle t\rangle\times V_i
$$
by lifting disjoint pure regular fours in $X_t$ through
the odd kernel as in [Roots §1](../../HighRank/standard/Roots.md).

**Theorem RP.** Without (M), there are actual abelian
groups $R_i$ of order sixteen containing $V_i$, all
elementary or all of type $C_4^2$, such that
$$
 R=R_1\times\cdots\times R_k,\qquad [R_i,t]=C_{R_i}(t)=V_i .
                                                                  \tag{1}
$$
The action on $V$ of $N_{H_t}(E)$ is
$$
 W_*=
 \begin{cases}
 W_0& T=A,\ r\le1,\\
 W  &\text{otherwise},
 \end{cases}
 \quad W=S_3\wr S_k,\quad
 W_0=\ker\left(W\to C_2\text{ by total internal sign}\right).
                                                                  \tag{2}
$$
It is realized by elements normalizing $R$ and moving
the $R_i$ as the $V_i$. A rotation of $V_j$ with all
other coordinates fixed has an odd-order lift $a_j$
centralizing $t$ and all $R_i$ for $i\ne j$, with
$[R_j,a_j]=R_j$.

Assume (M) for the last assertion. For $\ell\ge5$
consider
$$
        K_i=C_G(R_i),\qquad
        Y_i=K_i/(R_i O(K_i)).
$$
There is a component $A_\ell$ of
$C_{Y_i}(t)/O(C_{Y_i}(t))$ with support in $Y_i$
on either a single component or two interchanged
components. For $\ell\ge12$ the single component
is impossible. If the pair occurs, $R$ is elementary,
$Y_i$ has unique minimal $t$-invariant normal group $A_\ell^2$
with $t$ swapping its factors, and $R_j$ for $j\ne i$
projects onto two independent regular fours there.
The two copies of the spare $A_\ell$ may be identified
using the diagonal fixed subgroup. This last assertion
about regular fours uses this identification also at
$\ell=6$.

## 2. Local translations

For each $i$ all of $tV_i$ is red. At $m\ge12$ this
is [Fusion](../../HighRank/standard/Fusion.md) and
[SplitFusion](../../HighRank/standard/SplitFusion.md).
For $m=8,9$ use [SmallFusion](../../HighRank/standard/SmallFusion.md)
for $T=A$ and
[DihedralAxes](../../HighRank/standard/DihedralAxes.md)
for $T=S$. At ten and eleven with $T=A$ use DihedralAxes
case 3 and [AS §2](Simple.md). These uses require no lift.
Pure even involutions are excluded by the derived-group
test in [Outer §1](../../HighRank/standard/Outer.md).

If two red elements differ by a pure double at one
endpoint, they do so at the other. Indeed their
product belongs to the derived group times the odd
core of the common centralizer, by
[SplitFusion §1](../../HighRank/standard/SplitFusion.md)
or [Fusion §2](../../HighRank/standard/Fusion.md).
At the other endpoint it too is pure even.
For $m\ge9$ the common centralizer has an $A_\ell$
section. With $s\ge4$ transpositions, even $s$, the
permutation factors would be $S_s,S_{m-2s}$ up to
parity, too small for this section. For $m=9$
both are solvable and for $m\ge10$ use
$s\le m/2<\ell$ and $m-2s<\ell$. The remaining kernels
are solvable by odd solvability and the flip group.
For $m=8$ use the different 2-parts
$|8\cdot4!|_2,|16\cdot4!|_2$ in the symmetric groups,
both halved at $T=A$, as in
[SmallInterchanges §2](../../HighRank/standard/SmallInterchanges.md).
We claim that $N_G(E_i)$ induces $S_4$ on $tV_i$.
Its action is faithful modulo $F_i=C_G(E_i)$, because
$tV_i$ spans $E_i$ and is precisely its red set.
At $t$ the stabilizer gives the full $S_3$ by lifting
the letter action with parity correction on spare
letters. Thus it suffices to move $t$ to one of the
other members. For $m\ge12$ we have the simultaneous
translations on $E$ from Fusion, or from SplitFusion
§3, since its mixed case requires $r\ge2$.

In the remaining inner cases take $x=ta$ with
$a\in V_i^\#$. At $x$ each other red element in $E_i$
has central coordinate one since it is red. Thus
$V_i$ projects into the pure alternating factor.
Its three nonidentity elements must be doubles.
For $m\ge9$ a quadruple would have solvable
centralizer at $x$ despite $F_i$ having an $A_\ell$
section. For $m=8$ just use the simultaneous
translations of SmallFusion. For $m\ge9$
a four consisting of doubles is regular on four
letters or the even flips on three pairs, by counting
orbits. The latter has a centralizer preserving each
pair since the three nonidentity point stabilizers
are distinct. Its remaining $m-6$ letters cannot
supply the $A_\ell$ section. Consequently $V_i$
is again pure regular at $x$, giving the desired
transporter by conjugacy of regular fours and odd lifting.

Finally suppose $T=S$ and $m=8,9$. For $x=ta$ as
above the common centralizer of $t,x$ modulo its
odd core is
$$
              \langle t\rangle\times D_8\times S_\ell
$$
in the letters at $t$, with the analogous description
at $x$. The spare $A_\ell$ is characteristic in both
descriptions, generated by the odd-order elements.
Its automorphisms all come from letters, including
$\ell=4$ by the action on its four Sylow threes.
Thus $V_i$ at $x$ acts trivially on the spare letters.
It projects injectively on the moved four, since its
nonidentity elements are nonred. If regular, its
central coordinates at $x$ vanish, since a shifted
double is red, so again we have a transporter.

Suppose instead it projects to the two independent
flips at $x$. We apply the rotation count of
[FiveAmbient §§3,12](../../HighRank/outer/FiveAmbient.md),
checking the quotient version here. Write $p_1,p_2$
for the two flips in $V_i$, so $a=p_1p_2$. They
have the same central coordinate at $x$. Complete them
to four independent disjoint flips $p_1,\ldots,p_4$
of that orientation at $x$, by Sylow lifting in $H_x$
over the specified elementary subgroup and through
$\langle x,V_i\rangle$. Now $E^*=\langle x,p_1,\ldots,p_4\rangle$
lies in the common centralizer of $t,x$. In its
odd-core quotient $b=p_3p_4$ belongs to the spare
$A_\ell$, a pure spare double also at $t$. And
$p_3,p_4$ at $t$ induce the two spare transpositions
on this $A_\ell$ by the faithful letter action.
Their restrictions on the original four letters at
$t$ lie in $V_i$ since they commute with it. Thus
a rotation at $t$ normalizes the image of $E^*$ and
fixes $b$, and can be lifted to normalize $E^*$.
No identification of involutions across odd kernels
was made here. All the calculations of images in the
common quotient are valid because the two permutation
centralizers with the central line have trivial odd core.

The rotation moves $x=ta$ to $xp_1$ or $xp_2$
and fixes $w=tb=xp_1p_2p_3p_4$. The $S_4$ permuting
the four flips at $x$ fixes $w$ too. Thus the induced
stabilizer of $w$ on $E^*$ has order at least
$5\cdot24$. Yet $w$ is red by the spare double at $t$.
At $w$ the elementary permutation projection of rank
four is a product of four pairs, two pairs and a regular
four, or two regular fours, by the bound of half an
orbit's size on the rank it contributes. Their induced
normalizers have orders $24,12,72$, and the central
line gives no extra action in the split quotient.
This contradiction proves the claim.

## 3. The group over the translations

Work first modulo $O(F_i)$. There
$$
             F_i/O(F_i)= E_i\times T_\ell
$$
by the permutation centralizer, with trivial odd core.
The subgroup $A_\ell$ in this product is characteristic,
generated by the odd-order elements. Use $I_i$ for the
preimage of the four translations in the induced $S_4$
of §2, so it centralizes $V_i$. The action of $I_i$ on
$A_\ell$ modulo the letter actions of $T_\ell$ is
trivial. Indeed it factors through $I_i/F_i$, the binary
plane of translations. A rotation on the four letters
of $V_i$ centralizes $A_\ell$ and acts without fixed
points on this plane. Here $T_\ell$ acts faithfully,
and its image is normal in the image of $I_i$ by
normality of $F_i$. No automorphism description at
six is required for this argument.

Let $U_i=C_{I_i/O(F_i)}(A_\ell)$. Then
$$
       |U_i|=32,\qquad U_i\cap (F_i/O(F_i))=E_i,\qquad
       I_i/O(F_i)=U_i\rtimes T_\ell.
$$
Here $V_i$ is central in $U_i$. Each square is in $V_i$,
since a nontrivial translation does not fix any
element of $tV_i$. Thus $U_i/V_i$ is elementary of
order eight. The rotation of §3 induces on this quotient
a fixed line $E_i/V_i$ and a complementary plane given
by the image of rotation minus identity. Write $R_i^*$
for the preimage of this plane. The alternating
commutator on the plane has values in $V_i$ and
vanishes because rotation fixes the exterior square
pointwise and no nonzero member of $V_i$. Thus $R_i^*$
is abelian. The displacement by $t$ maps $R_i^*/V_i$
isomorphically onto $V_i$ by the translation action.
Any abelian subgroup of $U_i$ containing an element
outside $R_i^*$ meets $R_i^*$ in at most $V_i$ and
so has order at most eight. This makes $R_i^*$
characteristic. Its square map to $V_i$ is zero or
invertible by rotation, giving the two types of (1).

The action of the spare $T_\ell$ on $R_i^*$ is trivial
on $A_\ell$ and factors through sign. On $V_i$ and
$R_i^*/V_i$ it is the identity. If present, the
displacement for odd sign is a linear map from the
latter plane to the former. It commutes with every
element of $S_3$ on the plane by using permutations
on the four letters of $V_i$ alone when $T=S$.
Thus it is zero or the map given by $t$, since a
linear endomorphism commuting with all of $S_3$
is zero or the identity. Consequently the centralizer
of $R_i^*$ in $F_i/O(F_i)$ is $V_i$ times a copy
of $T_\ell$, the latter possibly corrected by $t$
on odd permutations.

## 4. Simultaneous lifts

For each $i$ the other planes $V_j$ map into $A_\ell$
in $F_i/O(F_i)$. Lift $U_i\times\prod_{j\ne i}V_j$
through $O(F_i)$ by a Sylow group containing $E$.
This lift normalizes $E$, and its lift of $R_i^*$
centralizes $V$. In fact
$$
               C_G(E)=E\times B_0,\qquad B_0=O(C_G(E)).
$$
The spare letters are at most one, or at most three
with alternating action. Thus $E$ is a central Sylow
group and the display follows by transfer. Modulo
$B_0$ the lifts just made are unique. Indeed any two
are conjugate by a member of $O(F_i)$ which necessarily
fixes $E$ pointwise by injectivity on the second lift.
It belongs to $B_0$ since $E$ is a central Sylow
subgroup of $C_G(E)$.

The action of $N_{H_t}(E)$ on $V$ is exactly (2)
by lifting the letter action. Exchanging blocks of
size four is even, and two spare letters permit
parity correction. By the characteristic description
in §3 and uniqueness just proved, this group permutes
the lifts of $R_i^*$ modulo $B_0$ as it permutes the
$V_i$. Still modulo $B_0$, write $R_i$ for a lift.
Commutators between different $R_i,R_j$ lie in $E$
by their translation actions. Modulo $V$ they give
a bilinear pairing with values in $E/V$, central
in the group generated by the lifts modulo $V$.
It factors through the two planes $R_i/V_i,R_j/V_j$.
An independent rotation on $V_i$ kills it, by the
displacement identification with $V_i,V_j$.
Now the commutators lie in $V$ itself, central in
the group generated by the lifts. Hence this second
pairing too is bilinear on the two planes. Its
projection on $V_i$ vanishes by rotating $V_j$,
and all its other projections vanish by rotating $V_i$.
So the lifts commute. Independence follows by mapping
to their translations and then using independence of
the $V_i$.

Take a Sylow lift through $B_0$ of the product together
with $t$, containing $E$. This gives the actual (1).
Each of its subgroups $R_i\langle t\rangle\prod_{j\ne i}V_j$
still lies above the indicated subgroup in §3.
To check this point, $B_0$ centralizes $E_i$ but at
$r=3$ may map to spare rotations in $F_i/O(F_i)$.
Its image lies in the alternating group on the last
three letters, which centralizes the indicated
subgroup. A 2-subgroup in their product therefore has
trivial extra projection. In fact $B_0$ has precisely
that image when $r=3$, by lifting the permutation
centralizer of $E$. At smaller $r$ the image is trivial.

Adjust each transporter from $N_{H_t}(E)$ by $B_0$
to preserve this Sylow lift. This gives the claimed
actions on $R_i$ and $E$, still fixing $t$. Take
the odd part of a lift of an independent rotation,
choosing its power to preserve the prescribed rotation.
It acts trivially on every other $R_i$ since it acts
trivially on $V_i$ and $R_i/V_i$, and the kernel
of these two actions is a 2-group. On $R_j$ at
the rotated position it is fixed-point free by
these same layers, proving the claim about $a_j$.

## 5. The proper section at a plane

Suppose $\ell\ge5$, put $K=K_i$ and $Y=Y_i$.
The inverse image of $O(K/R_i)$ is
$R_i\times O(K)$ by transfer at its central Sylow
subgroup. Thus $O(Y)=1$. Every component of $Y$
is covered by one of $K/O(K)$, by taking the terminal
derived subgroup in its preimage through the central
2-kernel. This gives a perfect subnormal group with
the same simple quotient since any lift of a central
element is central by perfectness. Consequently the
simple quotients here have order at most $|A_m|$
under (M), by
[LocalTransfer §4, (7)](../../HighRank/outer/LocalTransfer.md)
for the nontrivial 2-subgroup $R_i$ of $G$.

The group $C_K(t)$ lies in $F_i$ and maps onto
$V_i\times T_\ell$ with odd kernel, allowing the
sign correction of §3. For surjectivity, lift an
element centralizing $R_i^*$ and adjust by $O(F_i)$
to normalize the actual Sylow lift of $U_i$,
namely $R_i\langle t\rangle$. The action is trivial
on $R_i$ by injectivity and the adjustment fixes
$t$. Conversely the claim follows by projection.
The image of $C_K(t)$ in $C_{K/R_i}(t)$ is normal
with abelian quotient of order at most four, by
the displacement homomorphism into
$R_i/[R_i,t]$. For elementary $R_i$ it is the
whole group, since a displacement inverted by $t$
then belongs to $V_i=[R_i,t]$. The map on fixed
groups from $K/R_i$ to $Y$ is onto with odd kernel
by odd parity in each invariant fiber.

It follows that $C_Y(t)/O(C_Y(t))$ has a normal
subgroup $T_\ell$ with abelian quotient of order at
most four, with equality to $T_\ell$ in the elementary
case. Here the image of $C_K(t)$ loses $V_i$ and
an odd kernel in passage to $Y$, and its odd core
is its intersection with the odd core of the fixed
group by normality. Its alternating factor is the
unique component by solvability of the quotient.
Let $A$ be the canonical lift in $C_Y(t)$. The images
of the planes $V_j$ for $j\ne i$ belong to $A$
because their projections are pure and the inverse
image of the alternating factor modulo $A$ is odd.
In particular these planes project faithfully onto
their product in the spare letters.

By [LSg §1](LargeSingleton.md) the support of $A$
consists of a single component or a pair interchanged
by $t$. If $\ell\ge12$, take $v$ with nonzero entries
on exactly two of the other planes. Choose $y$ in
the image of $\prod_{j\ne i}R_j$ with $t^y=tv$
in the extension by $t$, possible by (1).
In $A$ lift simultaneous rotations on the two planes,
preserving the entire product of spare planes by
adjustment through $O(A)$. For such a lift $g$,
$vv^g$ is a quadruple in projection, and $y$ centralizes
$v,v^g$. Thus the count (2) of LSg excludes single
support. For any $\ell\ge5$ we obtain similarly at
least the count of the doubles in the single case,
and for $\ell\ge8$ the full count of even involutions
of every type by using any nonempty set of spare
planes. In particular, with $J$ the supporting simple
quotient and $I(\ell)$ the number of elements of order
at most two in $A_\ell$, single support gives
$$
       |A| I(\ell)\le |J|\le |A_{\ell+4}|.                    \tag{3}
$$

## 6. Interchanged components

Suppose $D_1,D_2$ are the support, and put $D=D_1D_2$.
As in [LSg §3](LargeSingleton.md), $A$ is simple
and diagonal in the two simple quotients $A_\ell$.
Every image $y$ of a member of $R_j$, $j\ne i$,
normalizes $D$. This holds for $V_j\le A$ in image.
Otherwise $t^y=t^{y^{-1}}=tv$ with $v\in V_j^\#$,
so $t$ normalizes $D^y$. Using a rotation $g\in A$
of the one plane in (1) of LSg gives
$vv^g\in D^y\cap D$ projecting nontrivially on both
simple coordinates of $D$. Thus both components occur
in $D^y$. Also $a_j$ from §4 normalizes $D$ in image
since it centralizes $t$ and preserves the unique
component of the fixed quotient and hence its support.
It has odd order, so preserves both factors. Thus
$R_j=[R_j,a_j]$ preserves both in image.

Give the two simple factors the coordinates from
the diagonal $A$. The action induced by $a_j$ on
each is read from the spare letters at $t$ by §5,
since $a_j$ centralizes $t$ and normalizes $A$ in
image. It rotates the $j$-th four and centralizes
all other spare regular fours. Every member of $R_j$
centralizes all spare regular fours pointwise.
Its action on each factor is therefore by letters,
including $\ell=6$ by
[TenInner §8](../../HighRank/standard/TenInner.md)
since it preserves the regular class. It preserves
the support of each four and on it belongs to that
four. On a support other than $j$ the image of
$R_j=[R_j,a_j]$ is thus trivial. On the leftover
letters, at most three, the projected 2-subgroup
has order at most two and again has trivial
commutator with the normalizing $a_j$.

Therefore $R_j$ acts within two independent copies
of $V_j$, of total order sixteen. The action is
faithful. Its kernel is $t$-invariant, and a nonzero
kernel would meet $C_{R_j}(t)=V_j$, which acts
faithfully. Thus $R_j$ is elementary and realizes
both copies. By (2) all $R_i$ are elementary. In
particular $C_Y(t)/O(C_Y(t))=T_\ell$ exactly.

We finish by eliminating any additional kernel or
components in $Y$. The product $D$ is normal there.
Indeed another conjugate factor would give a disjoint
$t$-orbit of components. Its product would have
nontrivial even fixed subgroup, by an invariant Sylow
group and parity, centralizing $A$. This is impossible
since $C_{T_\ell}(A_\ell)=1$. The same argument
gives $O_2(Y)=1$ by the normal 2-core in the fixed
quotient, whence $Z(D)=1$. Finally $C_Y(D)$ has odd
order by the identical fixed-subgroup argument, so
is trivial by $O(Y)=1$. Each nontrivial normal subgroup
of $Y$ either contains a factor of $D$ or centralizes
$D$, by the component lemma. The product $D$ is the
unique minimal **$t$-invariant** nontrivial normal
subgroup, which is the uniqueness needed here.
In particular $Y$ embeds in $\operatorname{Aut}(D)$,
and $R_j$ for $j\ne i$ projects onto the indicated
product inside $D$. This proves the assertions on
the interchanged case.

## 7. Bounds

The argument uses the fixed quotient comparison on
finite masks in [LocalTransfer §7](../../HighRank/outer/LocalTransfer.md)
and the counting bounds in [LSg §5](LargeSingleton.md).
The group of translations on one four has size four.
All choices of ordered disjoint four-sets can be made
using at most $m!$ words. Even a simultaneous list of
one subgroup mask for each four has at most $2^{kn}$
choices with $n=|G|$. Every group acted on above is
on a section of this table, or its split extension
by one involution, using at most $2n$ entries.
The count $I(\ell)$ may be obtained by permutation
enumeration, or by the direct sum
$$
          I(\ell)=\sum_{j=0}^{\lfloor\ell/4\rfloor}
             \frac{\ell!}{(\ell-4j)!\,2^{2j}(2j)!}.
$$
These bounds and the cited uniform table arguments
give the proof in $I\Sigma_1$.
