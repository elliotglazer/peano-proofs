# Ten edge involutions recover the standard six-letter subgroup

## N5. The orientation of the field action

Retain [11 (10)](11-NineGrid.md), in particular
$$
 S=A\times B,\quad |A|=|B|=8,\quad
 f\in F\le A,\quad b\in E\le B,\quad
 P=E,\quad P'=F .
$$
Here $A,B$ are dihedral with central involutions $f,b$.
Select reflections $x\in B-E$, $z\in A-F$.
Then $x$ has field action on $M_b$, $z$ on $M_f$.
The actions of $A,B$ at $b,f$ respectively give the
inner dihedral eights. Define
$$
                T=\langle b,f,x,z\rangle .
$$
This is elementary of order sixteen, since $b,x$ form
a four in $B$, and $f,z$ one in $A$.

We claim $h=\alpha_b(x)$ centralizes $N_{M_b}(\bar F)$,
writing bars for images in $X_b$. This claim distinguishes
two possible actions on six letters. Every element of the
normalizer lifts to a member $d$ of $N_{K_b}(F)$ by
Sylow conjugacy over $B_b$. We have
$$
                   x^d\in K_{f^d}\cap H_b .
$$
In fact $x^d$ also commutes with $f$, since $x$ centralizes
all of $F$. The match of $f^d$ with $f$ therefore gives
$x^d\in K_f$ by (C1). Now
$$
                  \alpha_b(K_f\cap H_b)=\alpha_b(B)
                                         =\langle h\rangle .
$$
Indeed $\alpha_b(D)$ with $D=H_b\cap H_f$ lies in a
two-group, the full automorphism centralizer of the inner
involution $f$ at $b$. Hence its subgroup from
$K_f\cap H_b$ is the image of its Sylow subgroup $B$.
The kernel on $B$ is $E$ by (10). It follows that
$h^{\alpha_b(d)}=h$, proving the claim.

Label $M_b$ as $A_6$ so that $\bar F$ is regular on
letters $1,2,3,4$. By N1 and this claim, after a
permutation of those four letters we have
$$
   \bar f=(1\,2)(3\,4),\qquad
   \bar z=(1\,2)(5\,6),\qquad h=(5\,6).                        \tag{11}
$$
Here the first two are read as members of $M_b$ and the
last as an automorphism. The second formula follows from
the description of the other four through $\bar f$ in
N1. In particular $h\bar z$ is a single transposition,
as is $h\bar z\bar f$. The reversed argument interchanges
$b,f$ and $x,z$. This proof of orientation avoids assuming
that any two field involutions are conjugate by the inner
group, which is false at nine.

## N6. The ten labels

Identify $T$ with the even subsets of five symbols under
symmetric difference. Write $ij$ for $\{i,j\}$ in this
paragraph and take the following basis of pairs.
$$
                  b=12,\qquad f=34,\qquad x=15,\qquad z=35 .
$$
These four vectors are independent by examining symbols
$2,4,1,3$ successively. All permutations of the five
symbols are induced by $N_G(T)$.

To see this first use the chart at $b$. The conjugation
map on $M_b$ together with the coset modulo $M_b$ embeds
$X_b$ into $\operatorname{Aut}(M_b)\times X_b/M_b$
since $Q_b\cap M_b=1$. Conjugation by $M_b$ fixes the
second coordinate. In (11), the three pairs of letters
$(5\,6),(1\,2),(3\,4)$ correspond to the three
automorphisms induced by $x,xz,xzf$ respectively. Each
of these elements has the same second coordinate. All
permutations of the three letter pairs are realized by
even permutations, by exchanging two pairs with two
transpositions. They permute the three elements
$\bar x,\overline{xz},\overline{xzf}$ as indicated,
and the products of two of them accordingly, while
fixing $\bar b$. Thus they normalize the image of $T$.
Lift them to $N_{H_b}(T)$ by Sylow adjustment through
$B_b$. The resulting actions give every permutation on
symbols $3,4,5$ fixing $1,2$. At $f$ obtain in the
same way all permutations on symbols $1,2,5$ fixing
$3,4$. The transpositions in the two triples generate
the full symmetric group, proving the assertion.

In particular the ten pairs are conjugate to $b$. The
five four-subsets are conjugate to $v=bf$. The latter
is not in $\Delta$ by [11 (8)](11-NineGrid.md), since
$b,f$ are members of the original matched grid $EF$.
Thus exactly the ten pairs belong to $\Delta$.
Two disjoint pairs are reciprocal internal as for
$b,f$. Two intersecting pairs act by field involutions
at each other as for $b,x$. For the latter assertion
one direction follows from N5 and the other from the
permutation interchanging the two given pairs.
All these assertions now use conjugation in $N_G(T)$.

## N7. Completing and normalizing the ten odd cores

Write $R$ for these ten pairs and put
$$
             U=\langle B_e:e\in R\rangle,\qquad N=N_G(U).
$$
For distinct $e,g\in R$ we have $C_{B_e}(g)\le B_g$.
Indeed the image of this odd group in $X_g$ is normal
in $C_{X_g}(\bar e)$ by odd lifting. At disjoint pairs
the latter is a two-group by (10) and the projective
inner centralizer. At intersecting pairs its image on
$M_g$ is $S_4\times C_2$ as in N2, with kernel a
two-group. Again it has trivial odd core. This proves
the inclusion in both cases. The ten values are
$T$-invariant, so [01 §1](01-SparseSignalizer.md) gives
$$
   |U|\text{ odd},\qquad
        U=\langle B_e:e\in D^\#\rangle
         \quad\text{for each four }D\le T
                    \text{ with }D^\#\subset R.               \tag{12}
$$
Consequently $N$ contains $N_G(T)$, since $R=T\cap\Delta$,
and $N_G(D)$ for each such four.

In fact $H_e\le N$ for every $e\in R$. It suffices by
transitivity to prove this at $b$. Use the two fours
$\langle b,x\rangle,\langle b,xz\rangle$. Their nonzero
members are pairs, so their centralizers belong to $N$.
The images of their centralizers inside $K_b$ contain
the full fixed groups in $M_b$ of $(5\,6)$ and $(1\,2)$
respectively by odd lifting. These are distinct maximal
$S_4$ subgroups by N1 and [Six §2](../../HighRank/standard/Six.md).
They generate $M_b$. Since $B_b\le U$ this gives $K_b\le N$.
The four $E$ normalizes $\langle b,x\rangle$, because
it lies in the dihedral eight $B$ in which that four
has index two. Hence $E\le N$, and $x$ itself lies in
$N$. Now $E$ projects onto $Q_b$ and $x$ represents the
remaining outer coset by N4. This proves $H_b\le N$.

## N8. The other involution centralizer

Take $v=bf$ and
$$
                      W=\langle b,f,y\rangle,\qquad y=xz .
$$
Here $W$ is the eight of even subsets on symbols $1,2,3,4$.
Its six pairs are transitive under the permutations fixing
the fifth symbol. In particular $y\in b^{H_v}\cap S$
differs from $b,f$. Thus we are in the nonisolated case
of [T09 H3–H5](../T09/FourGrid.md), applicable by N3.
We have $W B_v/B_v\triangleleft X_v$ and a Sylow subgroup
of $H_v$ of the form
$$
      P_0=(A\times B)\rtimes\langle g\rangle,\qquad
             g^2=1,\quad A^g=B,\quad y^g=y,\quad
             Z(P_0)=\langle v\rangle .                         \tag{13}
$$
In particular $P_0$ is Sylow in $G$, since its normalizer
lies in $H_v$ and any proper inclusion in a larger two-group
would give a larger normalizer there.

For each $e\in W-\langle v\rangle$ we have
$C_{B_v}(e)\le B_e$. Indeed $v$ is the product of $e$
and its opposite disjoint edge. Hence in $X_e$ its
centralizer is that of an inner involution of $M_e$,
a two-group since $Q_e$ is a two-group. Coprime generation
on $B_v$ by the three edges of any triangle on the four
symbols gives $B_v\le U$. The group $N_{H_v}(W)$
permutes the six edges and normalizes $U$ by (12),
since the six odd cores together already generate $U$.
As $H_v=B_v N_{H_v}(W)$ by normality modulo $B_v$ and
Sylow conjugacy over it, this proves $H_v\le N$.

## N9. Fusion in the Sylow subgroup

We show that every involution of $P_0$ is conjugate
in $N$ to $b$ or $v$. All involutions of $A$ are
conjugate to $f$ in $H_b$, all those of $B$ to $b$
in $H_f$, and $f,b$ are conjugate in $N_G(T)$.
These groups all lie in $N$.

Consider a product $ac$ of involutions $a\in A,c\in B$.
If $c\in E$, it is matched with $b$ and all of $A$
lies in $K_c$ by (C1) since $A$ commutes with $E$.
Thus $ac$ is conjugate to $fc$ by $H_c$, which lies in
$N$ by the conjugacy of $c$ to $b$ there. Then $fc$
is conjugate to $fb$ by $H_f$. The case $a\in F$ is
symmetric. In the remaining case $a$ is $z$ or $zf$
and $c$ is $x$ or $xb$. Their product is an edge in
$T$, hence conjugate to $b$ in $N$.

In the other coset of (13) all involutions are conjugate
to $g$ by the base. Indeed after identifying the factors
by $g$, their forms are $(u,u^{-1})g$. Now $g$ centralizes
$y$ by (13), so belongs to $H_y$. Conjugate $y$ to $b$
in $N_G(T)$ and then carry the transported involution
into $S$ by Sylow conjugacy in $H_b$ using N4. This
finishes the fusion assertion.

The two representatives cannot fuse in $G$ by (8).
We have $P_0,H_b,H_v\le N$. Hence $N$ contains the
centralizer of each of its involutions and controls their
fusion. If proper it would be strongly embedded, by
adjusting any transporter between its involutions to fix
its source. This contradicts [II.1](../../Embedding/01-reduction.tex)
since there are two involution classes. Therefore $N=G$
and the normal odd group $U$ is trivial. In particular
$B_b=B_f=1$ and all their conjugates vanish.

## N10. Actual standardness and the ten letters

Now $L=K_b=M_b\simeq A_6$ is an actual subgroup, normal
in $H_b$. Write $C=C_G(L)$. It contains $E$, and for
every $e\in E^\#$ the comparison (C1) gives $K_e=L$.
Indeed the odd kernels vanish at these conjugates of $b$,
so the two matched components are already equal to their
common perfect restriction. Hence
$$
                     C_C(e)=R_e=E\qquad(e\in E^\#),            \tag{14}
$$
using the order four from (10).

Also $C\le H_f$, since $f\in L$, and $C$ centralizes the
whole $A$ there. Its action on $M_f$ is faithful since the
kernel lies in $C\cap R_f=C\cap F\le C\cap L=1$.
It centralizes the field involution induced by $z\in A$.
Moreover it is inner on $M_f$ since it centralizes $F$ and
the outer coset in $H_f$ acts nontrivially on $F$ by the
last assertion of N4 with the roles reversed. Thus it
embeds in the $S_4$ fixed by that field involution.
A Sylow subgroup of $C$ through $E$ cannot have order
eight. If it did, the normal four $E$ of that Sylow
group would contain a central involution of it by
parity, contradicting (14). Hence $|C|=4$ or $12$.
In $S_4$ the only subgroup of index two is $A_4$
since transpositions are conjugate and generate.
In either event the only involutions of $C$ are $E^\#$.

It follows that $C$ is tightly embedded, with
$N_G(C)=N_G(L)$. In detail, an involution of $C\cap C^d$
uniquely determines $L$ as its selected component, by (14)
and the vanishing of the odd kernel there. The conjugate
description gives $L=L^d$. The same argument gives
$N_G(C)\le N_G(L)$ and the reverse is automatic.
No conjugate of $L$ can be contained in $C$ by order.
Thus the hypotheses of [S6](../../HighRank/standard/Six.md)
are verified, including $r_2(C)\ge2$. It follows that
$$
                   G\simeq A_{10},\qquad C=A_4 .
$$
Use [06 W2](06-Witness.md) for the actual tag-one list
at index ten on the original table.

The new operations in N1–N10 use subgroup masks and
quotient maps on the original group and the explicit
actions on six or five letters. All vector calculations
take place in a four-space. The orbit restriction of N1
is a minimum over at most $2^{|G|}$ masks. The completion
uses the bounds in 01 §6. No bound just on a quotient
is used as a bound on an involution centralizer before
the corresponding odd kernel has been removed. Together
with the stated inputs these arguments give a uniform
$I\Sigma_1$ proof.
