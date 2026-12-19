# The even centralizer and its lift

Use [the project hypotheses](PROJECT.md), with $\Sigma$ abelian and
$C=C_D(R)$ even. This note uses the following **conditional**
recognition input for a nonabelian simple section $S$ of $H$ whose
Sylow 2-subgroup is abelian.

* Use [VI, Proposition 1.3](../../Abelian/01-reduction.tex) through
  the reduction to the last case of a local eight. For that last
  case require either the order, identification and Sylow normalizer
  in the index-five case of [VI, Theorem 16.4](../../Abelian/16-janko.tex),
  or the subgroup $M=X\times Z$ and action of $T$ in
  [R1](../../HighRank/projective/ree/01-action.md) with $q=3^f$,
  $f\ge3$ odd.

In particular the needed input in the last family is weaker than
identification with a Ree group. The reduction to the hypotheses
of R1 in this branch remains a separate dependency. The statement
of VI, Theorem 1.1 is a target in the baseline.

**Theorem E.** With these inputs one has
$$
 D=(R\rtimes\Sigma_0)\times D_*,\qquad
 L=L_1\times\cdots\times L_k\le D_*\le\prod_i\operatorname{Aut}(L_i),
 \qquad k+r_3(R)=3,\quad 1\le k\le3.
$$
Each $L_i$ is one of
$$
 \operatorname{PSL}_2(p)\ (p\ge5\text{ prime},\ p\equiv3,5\bmod8),
 \qquad \operatorname{SL}_2(2^d)\ (d\ge3),\qquad J_1.
$$
The quotient $D_*/L$ is an abelian field group of order prime to six.
At most one $L_i$ is other than $\operatorname{SL}_2(2^d)$ for $d$
odd. Each $L_i$ has nontrivial cyclic Sylow 3-subgroups.
$\Sigma_0$ acts faithfully on $R$. Up to conjugation
$\Sigma=\Sigma_0\times\prod_i\Sigma_i$ with $\Sigma_i$ Sylow in
$L_i$.

Let $U$ be Sylow at two in $K$. Then $N_H(U)/U$ contains an **actual**
copy of
$$
                  (R\rtimes\Sigma_0)\times L
$$
over its displayed image in $D$. Its preimage has Sylow 2-subgroups
of $H$ and Sylow 3-subgroups of $G$. For each $i$ a plane at three
normalizes the entire preimage over $\Sigma_i$ in this copy.
In particular the full normalizers in $G$ of its nontrivial
characteristic subgroups are in $H$. Such a plane need not stabilize
a given lift of a nonidentity element of $\Sigma_i$.

## 1. The perfect lifts

Set $Z=Z(R)$. Apply the first two paragraphs of
[NoReal, §2](../../HighRank/three/NoReal.md), without its assumption
on real threes. Namely $O_{3'}(D)=1$ implies $F(C)=Z$.
The preimage of an abelian normal subgroup of $C/Z$ would be
nilpotent, so $C/Z$ has trivial soluble radical. Its socle is a
nonempty product of nonabelian simple factors $S_i$, with trivial
centralizer there. The last derived groups $L_i$ of the preimages
are commuting perfect lifts with kernels in $Z$. A factor of
order prime to three would split off from its central extension by
$Z$ by coprime splitting. Its perfect lift and its $D$-conjugates
would generate a nonidentity normal $3'$-subgroup of $D$.
Thus $3\mid|S_i|$ for every $i$. The $S_i$ are sections of $H<G$
covered by $K_C(G)$, with abelian Sylow 2-subgroups by projection
from those of subgroups of $D$.

In the R1 alternative $M$ is elementary of order $3^{2f}$.
The cyclic $T$ acts irreducibly on $X$ and on $Z$ of R1,
each of dimension $f$. Here $Z$ of R1 is the second axis of $M$.
Indeed the square multipliers on the first have order
$(3^f-1)/2>3^{f-1}-1$, and the action on the second is regular
off zero. The involution in $T$ fixes one axis and inverts the other.
In a perfect lift with central 3-kernel the preimage of $M$ has
alternating commutator into the elements killed by three in the
kernel, since cubes of lifts are central. The form is invariant
under $T$. Its cross terms vanish by the involution. On either axis
a nonzero scalar component would have zero radical by irreducibility,
impossible in odd dimension. Thus the preimage of $M$ is abelian.
Its elementary rank is at least $2f$ by the cyclic decomposition of
abelian groups, contradicting $r_3(D)=3$. This excludes the R1 case
even with a central kernel.

For $\operatorname{PSL}_2(3^f)$ the field condition forces $f$ odd,
at least three. The same alternating argument on the additive Sylow
subgroup using square multipliers gives an abelian Sylow preimage.
The central kernel is trivial by transfer to this abelian subgroup,
since a central three would map to its power by an index prime to three
and the lift is perfect. Therefore $f=3$, $R=1$ and there is only one
factor, by the rank of three translations and commutation of the lifts.
In fact $D=\operatorname{PSL}_2(27)$. To see this use the automorphism
calculation of [OddLinear, §1](../../B6/OddLinear.md).
Any outer 2-part would put $\operatorname{PGL}_2(27)$ in the image
and this has nonabelian Sylow 2-subgroups. The nonsplit torus of
order $28$ contains a four inverted by the field involution of the
quadratic extension, acting linearly on that extension over the base.
The residual field quotient of order three is impossible by
[Three, §1](../../HighRank/three/Three.md), the transfer from $G$.
Apply [LargeCenter](../../HighRank/three/LargeCenter.md) to exclude
this case.

For $S_i=\operatorname{PSL}_2(p^f)$ with $p\ge5$ odd, $f$ is odd.
The rank at $p$ of $H$ is at most two, since $H$ is a 2-local.
The sectional bound [B6, Lemma 2](../../B6/B6.md) gives $f\le3$ by
taking a Sylow $p$-subgroup of a preimage of $S_i$ in $H$.
For $f=3$ its Frattini quotient is exactly the translation group,
on which the normalizer induces the irreducible square multipliers
by Sylow conjugacy inside the preimage of the translation group.
The descent of [Socle, §2](../../B6/Socle.md) excludes this.
Specifically the Frattini subgroup is nontrivial and the next
lower exponent-$p$ layer is a nonzero quotient of the three-space
plus its exterior square. Both are irreducible three-spaces, so
the sectional bound forces a three-dimensional irreducible quotient,
equal to the Frattini quotient of the smaller group. Descent is
strict. This proves $f=1$.

The remaining linear groups have cyclic Sylow subgroups at every
odd prime. In the odd group parameter the defining Sylow is cyclic
by $f=1$, and otherwise the two tori of orders
$(q\pm1)/(2,q-1)$ account for the odd parts away from the defining
prime. For the index-five table the odd part of the order
$175560=8\cdot3\cdot5\cdot7\cdot11\cdot19$ is squarefree.
In each case the Sylow 3-subgroup in the perfect lift is abelian
since it is cyclic modulo a central subgroup. Transfer as above
removes the entire central kernel. Thus $L$ is an actual direct
product commuting with $R$ and disjoint from it, and
$k+r_3(R)\le3$.

## 2. Separating the outer actions

No involution or other 2-element of $D$ permutes the factors
nontrivially. A Sylow at two containing that element also contains
a Sylow at two of $L$, with nonidentity elements supported in each
single factor, and is abelian. The remaining permutation image is
odd of degree at most three and trivial by the transfer excluding
a three-quotient. Write $B=C_D(L)$. Then
$$
                      C\cap B=Z,\qquad R\le B .
$$
Indeed the socle of $C/Z$ is self-centralizing in the sense of
having trivial centralizer there.

The image of $D$ on each factor has odd order modulo inner
automorphisms. For odd prime parameter the diagonal extension
would give a dihedral subgroup with a rotation of order four,
using the split or nonsplit torus as appropriate. For even parameter
the centralizer of a translation Sylow group in the automorphism
group consists of the translations themselves by
[Socle, §4](../../B6/Socle.md), so every 2-element in the image is
inner. At $J_1$ use the indexed pair count in
[SmallActors, §2](../../B6/SmallActors.md) identifying all
automorphisms as inner. Hence $D/(BL)$ is a subgroup of a product
of cyclic odd field groups. Its order is prime to three by transfer.

Take the action of $D$ on $R$. By
[Abelian, §1](../../HighRank/three/Abelian.md) the image $D/C$ has
a normal odd complement. No odd prime other than three occurs there
since $r_3(R)\le2$. Indeed a minimal moved subgroup for a prime
order action as in [Three, §2](../../HighRank/three/Three.md)
already has rank at least three. Now $B/Z$ embeds in $D/C$
and has index prime to six there only if this image is everything.
It is everything since $D/(BL)$ has order prime to six and
$L\le C$. The preimage in $B$ of the normal odd complement is
a normal 3-subgroup of $D$, hence is contained in $R$. Conversely
$R$ maps into that complement. Consequently
$$
                   B=R\rtimes\Sigma_0,\qquad
                   \Sigma_0\in\operatorname{Syl}_2(B)
$$
with faithful action, and $D=BC$. Since $[B,C]\le Z$ and $C$
centralizes $R$, the map $b\mapsto[b,c]$ for $c\in C$ need
not be a homomorphism into $Z$ with trivial action. Instead
adjust $c$ by $Z$ to normalize $\Sigma_0$ using Sylow conjugacy
in $Z\Sigma_0$. It now centralizes $\Sigma_0$ by the trivial
intersection with $Z$, hence centralizes $B$.

More precisely put $C_0=C_C(\Sigma_0)$. Then $C_0$ maps onto
$D/B$ with kernel $Z_0=C_Z(\Sigma_0)$ central in $C_0$.
The product $L$ lies in $C_0$ and $C_0/L$ is a central extension
of $D/(BL)$ by $Z_0L/L$. The latter is a central Sylow
3-subgroup and has a normal complement by transfer. The inverse
image $D_*$ of that complement gives $D=B\times D_*$ with
$D_*$ embedded in $\prod\operatorname{Aut}(L_i)$ as asserted.
This proves $r_3(R)+k=3$.

By [OddNormalizer](../../HighRank/three/OddNormalizer.md) the
normalizer $N_D(\Sigma)$ has 3-rank at most one. In the odd linear
case the normalizer of a Sylow four induces a three-cycle by
[Four, §2](../../HighRank/three/Four.md). For even field
degree $d$ the split torus contains a three. At index five use
the order-$21$ action of VI, Proposition 1.3. Each such normalizer
contains a three in an independent direct factor, proving the
restriction on the list. If $r_3(R)=1$, $R$ is cyclic and
$\Sigma_0$ is precisely the inversion group by faithfulness and
the absence of a three-quotient.

## 3. Working above the odd kernel

Put $Y=N_H(U)/U$ and $W=\ker(Y\to D)$. The map is onto by Sylow
conjugacy in $K$, and $W$ has order prime to six. For every odd
$p\ne3$, $r_p(Y)\le2$ since the projection by $U$ preserves odd
Sylow subgroups. Select in $Y$ a subgroup $F$ minimal projecting
onto $L$. Its kernel $W_1$ lies in $\Phi(F)$, and $F$ is perfect
since $L$ is. Every Sylow subgroup of $W_1$ is normal in $F$ by
the Frattini argument. The proof of [Socle, §§2–3](../../B6/Socle.md)
applies to $F$ with kernel $W_1$ and quotient the simple product
$L$. On a Frattini quotient the action factors through $L$ since
$W_1$ is a direct product of its Sylows. A nontrivial action of
a simple factor in dimension at most two is impossible since
the determinant is trivial and $\operatorname{SL}_2(p)$ has only
a central involution. An irreducible action of dimension three
is excluded by the same descent as in §1. The Frattini kernel
test and perfection give centrality of $W_1$, and transfer on
each perfect factor at each odd prime now gives $W_1=1$.

In fact $F$ centralizes $W$. Use a characteristic series of
the soluble group $W$ with elementary abelian factors, obtained
by derived subgroups and power layers of the abelian quotients.
For any such section at $p$, choose a Sylow $p$-subgroup of the
numerator. The Frattini quotient of this Sylow subgroup maps
onto the section and has dimension at most three. A nontrivial
$F$-action on the section would be irreducible in dimension
three as in the previous paragraph. To apply the descent with
the action present one may instead take a series of $WF$-chief
sections inside $W$. The numerator now need not have a
Sylow subgroup normalized by $F$, but its product with $F$
induces all of $F$'s action on the section from the Sylow
normalizer. Indeed the numerator acts trivially on its own
abelian section, and Sylow conjugacy adjusts each $F$-element
by a member of that numerator. Thus the irreducible case gives
an irreducible three-dimensional action on the Frattini quotient
itself, contrary to descent. This argument works also on the
characteristic series originally chosen. Finally an action
trivial on every factor of a normal series with abelian factors
has soluble image. Induct on the series, observing that the
automorphisms trivial on an abelian normal subgroup and on the
quotient embed by their differences into a product of copies
of that abelian subgroup. Perfection gives the assertion.

Thus $WF=W\times F$, and $F$ is characteristic there as its last
derived subgroup. In particular $F\triangleleft Y$. The preimage
$Y_B$ of $B$ centralizes $F$, since their commutators project to
one and lie in $F$. Lift $R$ to a Sylow 3-subgroup $\widehat R$
of $Y_B$. Its normalizer maps onto $B$ by Sylow conjugacy in the
preimage of $R$. A Sylow 2-subgroup there maps isomorphically
to a Sylow 2-subgroup of $B$. The product with $\widehat R$
maps isomorphically to $B$. Together with $F$ this gives the
claimed subgroup in $Y$. Its index is odd and prime to three.

In particular for $\Sigma_i$ take the preimage in $N_H(U)$
of its subgroup in this copy. The commuting product of the other
$L_j$ and the copy of $R$ has 3-rank two and normalizes this
preimage. Lifting its Sylow 3-subgroup through the 2-group $U$
preserves that rank. This proves the last assertions of E by
the local containment assumption. It also gives $C_G(U)\le U$
since $O_2(H)\le U$ and $H$ is of characteristic two.
No lift of an abstract involution into an involution of $H$ has
been used.

## 4. Bounds

The subgroup, quotient and characteristic series arguments take
place on tables or sections of the input, with each strict descent
having at most $|G|$ steps. The lifts compare finite lists of
subgroups and maps. The automorphism calculations can use all
permutations of a factor table. All field sizes in the linear
and R1 cases are bounded by the given tables under the stated
inputs. Cyclic multipliers, alternating pairings and actions use
finite table arithmetic as in [I, Chapter 1](../../OddOrder/01-arithmetic.tex).
This is a uniform conditional argument. No new indexed witness
for $G$ is inferred from a witness for a proper section.
