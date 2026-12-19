# Alternating double covers modulo an arbitrary odd kernel

## 1. The quotient theorem

**Theorem DQ.** Let $G$ be finite nonabelian simple, let $t$ be
an involution and put

$$
 H_i=C_G(i),\qquad B_i=O(H_i),\qquad X_i=H_i/B_i .
$$

Here $O$ denotes the largest normal subgroup of odd order.
Suppose $X_t$ has a component $M$ with
$M/Z(M)\simeq A_m$, $m\ge8$, $Z(M)\ne1$ and
$r_2(C_{X_t}(M))=1$. Then $B_t=1$ and $H_t=M$ under the
quotient identification. All involutions of $G$ are conjugate.
The following are the only possibilities, with accepting
catalogue witnesses on the input table.

| $m$ | $\lvert G\rvert$ | Tag | Zero-based index |
| --- | ---: | ---: | ---: |
| 8 | 898128000 | 3 | 10 |
| 11 | 51765179004000000 | 3 | 22 |

The theorem holds in $I\Sigma_1$ without a selection maximum,
$K_C(G)$, or any prior lifting assumption. The centralizer rank
in this statement is taken **in the quotient**. We use the
results of Parts I–III and V at the [project baseline](PROJECT.md).
The proof first obtains exact quotient centralizers, then removes
the odd kernels to reach the input of
[Part V, Definition 1.1](../../Double/01-transfer.tex).
In particular no ordinary bounded-centralizer argument will be
applied with only a bound on $|X_t|$.

## 2. Commuting pairs before lifting a component

Write $\Omega=t^G$ and transport all data to $i\in\Omega$.
By [V.2](../../Double/02-covers.tex), $M=2.A_m$, the
perfect double cover. It contains a four consisting of the center
and the two involution lifts of a product of four disjoint
transpositions, called a quadruple. Distinct components commute
by [the component lemma](../../B5/Components.md). Hence a distinct
$X_t$-conjugate of $M$ would put a four in $C_{X_t}(M)$.
Thus $M$ is normal. Set $M_t=M$, $Q_t=C_{X_t}(M_t)$.
The central involution $\bar t$ of $X_t$ belongs to $Q_t$
and is its unique involution, so $Z(M_t)=\langle\bar t\rangle$.
These assignments transport unambiguously. The action on the
alternating quotient induces

$$
 \pi_i:X_i\longrightarrow S_m,\qquad
 \ker\pi_i=Q_i,\qquad \pi_i^{-1}(A_m)=M_i Q_i .
$$

Indeed [V.2](../../Double/02-covers.tex) recovers the letters
and an automorphism inducing the identity modulo the center has
central displacement, a homomorphism on a perfect group. We also
use $\pi_i$ on $H_i$ by projection. A bar will mean reduction at
the indicated endpoint.

For any odd kernel, centralizers of an acting 2-group lift by
counting fixed representatives in each odd fiber. Preimages of
2-subgroups admit Sylow lifts, conjugate by the kernel by Sylow
conjugacy. In particular if an element in $X_i$ sends $\bar j$
to $\overline{ij}$ for an involution $j\in H_i$ distinct from $i$,
a representative can be corrected by $B_i$ to send $j$ to $ij$.
Two commuting involutions with the same image modulo an odd
kernel are equal. These facts will keep the two endpoint
quotients separate.

Take distinct commuting $i,j\in\Omega$, possible by
[III.1, movement](../../RankTwo/01-isolation.tex).
Put $V=\langle i,j\rangle$, $F=C_G(V)$. The permutation
$\pi_i(j)$ is nonidentity by the unique involution of $Q_i$.
The image of $F$ at $i$ is $C_{X_i}(\bar j)$. The following
version of [V.3, the pair calculation](../../Double/03-centralizers.tex)
will be useful.

* $N_G(V)$ acts as $S_3$ on $V^\#$.
* $\pi_i(j)$ is even.

For the first assertion, if the permutation has at least two
pairs, its action on the covered alternating group on two of
them agrees with conjugation by a double lift there. The
difference is trivial on that group by the small-set lemma
of V.2. A different double on the same four letters has a lift
anticommuting with that one. This sends $\bar j$ to
$\bar i\bar j$. For a single pair adjoin two fixed letters.
The transposition exchanges two doubles of the regular four.
It sends their lifts $e,f$ to $f\bar i^\delta,e\bar i^\delta$
with the same exponent since the action squares to one. Thus
$ef$ goes to $fe=ef\bar i$. In either case lift the resulting
transposition of $V^\#$ with the correction just given. Reversing
endpoints gives $S_3$.

For at most two pairs a commutator of two double lifts on
four spare letters gives $\bar i$ in $C_{X_i}(\bar j)'$.
With at least three pairs $a_1,a_2,a_3$, take lifts of
$a_1a_2,a_1a_3$. Both centralize $\bar j$ by restricting to
their four letters. Their commutator is again $\bar i$.
It follows that $i\in F'$ since $F'$ maps onto the derived
group of the image, an involution lifts there, and $i$ is
central in $F$. Thus also $j\in F'$ and the sign at $i$
vanishes on $j$.

We can arrange $\bar j\in M_i$ over a quadruple.
Indeed write $\bar j=ac$ with $a\in M_i$, $c\in Q_i$.
For $l$ pairs we have $a^2=c^2=\bar i^{l/2}$.
When $l=2$, conjugate $a$ to a double lift with disjoint
support. When $l\ge4$, split four of the pairs into two
doubles and conjugate each by a three-cycle on its four
letters. Each contributes the central commutator and the two
cancel. In both constructions the resulting conjugate of
$\bar j$ commutes with it and their product belongs to $M_i$
over a quadruple. Lift the conjugate into $C_{H_i}(j)$,
taking an involution by odd lifting. It is still in $\Omega$
by kernel conjugacy. Its product with $j$ is in $\Omega$ by
the first assertion above applied to that pair. This gives
the desired new $j$. All quadruple lifts in $M_i$ are
conjugate since a pair corrects permutation parity and the
two lifts interchange as above. Thus all involution lifts of
these elements into $H_i$ belong to $\Omega$. By $S_3$
symmetry of the new pair, $\bar i\in M_j$ over a quadruple.

## 3. Removing the extra rank-one subgroup and the outer coset

Fix the last pair and identify

$$
 D=F/O(F)\ \simeq\
 C_{X_i}(\bar j)/O(C_{X_i}(\bar j))
 \ \simeq\ C_{X_j}(\bar i)/O(C_{X_j}(\bar i)).
 \tag{1}
$$

Both descriptions follow from the centralizer maps with odd
kernels. The images of $i,j$ are distinct. $Q_i$ embeds
normally in $D$ since it is normal in $X_i$, centralizes
$\bar j$, and $O(Q_i)=1$ by $O(X_i)=1$. The corresponding
statement holds for $Q_j$. We use the permutation argument
of [V.3, §4](../../Double/03-centralizers.tex) **in (1)**.

In the action at $j$ restrict the centralizer of $\bar i$
to its eight moved letters. The group of permutations obtained
lies in $\mathbf F_2^4\rtimes S_4$ on the four pairs and
contains the even flips $D_0$ and the parallel $A_4$ on
the pairs. Indeed the even flips come from double lifts as
in §2, and an order-three lift of a three-cycle of pairs
preserves $\bar i$, since it cannot swap two lifts.
Any odd normal subgroup centralizes $D_0$, so acts trivially.
The permutation action on the two-subsets of four pairs
is faithful and the flip kernel is a 2-group. Consequently
the action factors through $D$.

The image $R$ of $Q_i$ in this action is faithful. Its
kernel has odd order since the unique involution $i$ has
nontrivial image, and $O(Q_i)=1$. Thus $R$ is normal with
unique involution the full flip. It meets the flips in this
line, so $[D_0,R]$ is in the line. The projection of $R$ on
the four pairs preserves each partition into two pairs,
hence lies in the normal Klein four. In particular $Q_i$
is a 2-group, of order at most eight. Now $X_i/M_i$ is a
2-group, so every odd-order element of $D$ centralizes $Q_i$
in (1). To see this, take an odd-order preimage in
$C_{X_i}(\bar j)$, necessarily in $M_i$. The three-cycles
on the pairs at $j$ therefore centralize $R$. They rotate
the three nonidentity members of the Klein four, so $R$
projects trivially on the pairs. We have proved
$Q_i=\langle\bar i\rangle$.

If $m\ge13$, in $C_{X_i}(\bar j)$ the full alternating
preimage $T$ on the spare $m-8$ letters is normal, fixed
pointwise by $\bar j$ and perfect. Its derived group projects
onto the alternating group and contains $\bar i$ by a
double-lift commutator. The quotient by $T$ is solvable by
the signed permutation group on four pairs and the remaining
sign on the spare letters. Since $O(T)=1$, the image of $T$
in (1) is faithful and is the terminal derived subgroup of
$D$. Its center is precisely the image of $\langle i\rangle$.
The interchange in $N_G(V)$ contradicts characteristicity.
Thus $m\le12$.

All noncentral involutions of $M_i$ now lie over quadruples
by the square rule. By §2 the involutions of $H_i$ in
$\Omega$ are precisely those mapping into $M_i$.
Take a Sylow 2-subgroup $P$ of $H_i$, with $P_0$ its
intersection with the preimage of $M_i$. The noncentral
quadruple lifts in $M_i$ have even class size because the
two lifts are exchanged over every matching. None centralizes
a Sylow subgroup of $M_i$. As $P_0$ maps onto such a
Sylow subgroup, $Z(P)\cap\Omega=\{i\}$. Consequently
$N_G(P)\le H_i$, so $P$ is Sylow in $G$ by normalizer growth.

If $X_i\ne M_i$, the letter action is onto $S_m$ with central
kernel $\langle\bar i\rangle$. Some transposition lifts to
an involution, or three disjoint transpositions have lifts
all squaring to $\bar i$. In the latter case their pair
products square to $\bar i$ and thus their pair commutators
equal $\bar i$. The triple product squares to
$\bar i^{3+3}=1$. Either way lift an outer involution into
$H_i$ and conjugate it into $P$. Every conjugate in $P$
is outside $P_0$, since every involution of $P_0$ is in
$\Omega$. By the [I.2 transfer formula](../../OddOrder/02-solvable.tex)
the transfer to $P/P_0$ is nontrivial on it. The two-cycles
of cosets contribute zero and the odd number of fixed cosets
all contribute one. This contradicts perfectness.

We have obtained

$$
 8\le m\le12,\qquad X_i=M_i=2.A_m,\qquad
 \Omega=\{\text{all involutions of }G\}.
 \tag{2}
$$

Indeed all involutions are conjugate into $P=P_0$. Also
$H_i$ is transitive on the other involutions commuting
with $i$, by the quadruple conjugacy and odd lifting.
In particular ordered commuting pairs of distinct involutions
are transitive in $G$.

## 4. Balance by comparing two configurations on eleven letters

We prove for all distinct commuting involutions $i,j$ that

$$
                    C_{B_i}(j)=C_{B_j}(i).                    \tag{3}
$$

At $i$, $C_{X_i}(\bar j)$ has trivial odd core unless $m=11$.
Indeed the action on the eight moved letters kills the odd
core as in §3. On the at most four spare letters its image
is odd and normalized by the entire alternating group there,
which has lifts centralizing $\bar j$. This image is trivial
except possibly at three spare letters, by the elementary
normal subgroups of $A_4$. The kernel on all the letters
has order two. For three spare letters the preimage of
the spare alternating group is cyclic of order six, with
a characteristic group of order three, normal in the
centralizer. This supplies its entire odd core. Thus outside
degree eleven both groups in (3) equal $O(C_G(i,j))$ by
odd lifting. At eleven, the image of $C_{B_i}(j)$ at $j$
is at most the group of order three on the spare letters
of $i$ there.

Here is the geometry needed in degree eleven. Take an
elementary abelian eight $E$ through $i$. On the letters
at $i$, $E/\langle i\rangle$ acts faithfully as a four
whose three involutions are quadruples. If there are $r$
regular orbits and $d_a$ two-orbits with kernel the line
of $a$ for each nonidentity element of this four, counting
the eight letters moved by each gives all $d_a=d$ and
$r+d=2$. For $d=2$ twelve letters would be required.
The two possibilities are as follows.

| Shape | Orbits | $\lvert C_{A_{11}}(E/\langle i\rangle)\rvert$ | $\lvert C_G(E)\rvert_2$ |
| --- | --- | ---: | ---: |
| R | $4,4,1,1,1$ | 96 | 16 |
| M | $4,2,2,2,1$ | 16 | 8 |

In R the regular orbit centralizer has order $4^2\cdot2$,
all even, and the spares supply $A_3$. In M the two-orbits
are inequivalent, so there are four regular translations and
four even choices of flips. To pass from either permutation
centralizer to $C_{X_i}(\bar E)$ take its double preimage
and impose the vanishing of the displacement in
$\operatorname{Hom}(E/\langle i\rangle,\langle\bar i\rangle)$.
This map onto a group of order four is surjective. The three
nonidentity translations supported on just one regular
orbit are doubles. The commutator pairing of their lifts
with the simultaneous translations on $E/\langle i\rangle$
is nondegenerate, by V.2 on that orbit and commutation with
the disjoint remaining doubles. This proves the last column
by odd lifting. In particular **the shape is the same at
every point of the eight**.

Both shapes can be obtained through any given four
$V=\langle i,j\rangle$. Choose at $i$ a four of the
specified permutation type containing the quadruple of $j$.
For R use two regular fours with simultaneous translations.
For M take one regular four, one two-orbit for each of the
three kernels and a spare point. All quadruples are conjugate
under $A_{11}$. In either configuration the full preimage
in $X_i$ has exponent two by the square rule, thus is an
eight. Lift it through $B_i$ by a Sylow subgroup containing
$V$.

Choose R through $V$. At each $h\in E^\#$, the other
involutions in $E$ act at $h$ with the **same** spare
triple. Let $Y_h$ be the full preimage in $H_h$ of its
odd rotation subgroup of order three in $X_h$.
Then $Y_h$ is odd, contains $B_h$, and is $E$-invariant.
For distinct $h,k\in E^\#$ we have

$$
             C_{Y_h}(k)=O(C_G(h,k))=C_{Y_k}(h).
$$

Indeed at $h$ the middle group maps onto the spare
rotation subgroup, with kernel $C_{B_h}(k)$, and the
fixed subgroup on the left is exactly this preimage in
$C_G(h,k)$. The same reasoning applies at $k$.
[Part I, Corollary 11.3](../../OddOrder/11-conclusion.tex)
gives an odd completion. In particular

$$
                  \langle B_h:h\in V^\#\rangle
                    \quad\text{has odd order}.                 \tag{4}
$$

Next choose M through this same $V$ and take $v\in E-V$
in the new eight. At $v$ the three members of $V^\#$
act as the three distinct nonidentity members of
$E/\langle v\rangle$. Their spare triples consist of the
common fixed point and their respective two-orbits. If
(3) fails, transitivity on ordered pairs implies that
**every** $C_{B_h}(v)$ for $h\in V^\#$ projects onto the
corresponding order-three group in $X_v$. Indeed trivial
projection for one ordered pair implies containment for
every pair and then equality. The image at $v$ of the
group generated by these three fixed groups is odd by (4).
Yet two of the projected rotations generate an $A_5$ on
their union. For triples $(123),(145)$ their conjugates
give $(i45)$ for $i=1,2,3$, the common-pair generators of
[V.2](../../Double/02-covers.tex). This is impossible.
Thus (3) holds also at eleven.

This use of two eights avoids assuming that the odd kernel
centralizes the covering group. With just one pair the odd
core of its centralizer can have an extra factor of three
in the quotient.

## 5. Completing the odd cores and changing support

For each four $V$ put $W(V)=\langle B_i:i\in V^\#\rangle$.
Every four is in an eight. The two regular fours in R on
the same eight letters work for all $m$ in (2), with $m-8$
spares. By (3) the $E$-invariant groups $B_i\le H_i$ on
any eight $E$ satisfy
[Part I, Corollary 11.3](../../OddOrder/11-conclusion.tex).
Consequently the groups $W(V)$ on its fours all agree,
are odd and satisfy $C_{W(V)}(i)=B_i$ for $i\in E^\#$.

At a fixed $i$, the fours through it project on the letters
to quadruples. Two lifts of the same quadruple give the
same $W(V)$. Indeed they project to the same four in $X_i$,
so are conjugate by $B_i\le W(V)$. Two distinct quadruples
whose product is a quadruple give the same $W(V)$ as well.
They commute, their full four lifts to an eight of exponent
two in $X_i$, and the latter admits a simultaneous Sylow
lift through $B_i$.

On a given eight letters the quadruples are connected by
these steps. All pairings are related by switches of two
pairs, since transpositions generate the symmetric group.
For one switch use an intermediate pairing with the third
possible matching on the four letters switched and a
different matching on the four untouched letters. The
product with each endpoint is a quadruple.

For $m\ge10$ two supports meeting in six letters are
connected too. On four of the common six use different
matchings, on the other two use the same pair, and pair
each of the disjoint remainders. The product is a
quadruple. To connect supports differing in just one
letter, write them $I+x,I+y$ with $|I|=7$. Take five
letters of $I$ and $x,y,z$ with $z$ outside both
supports. The new support meets each in six. Since
single replacements connect all supports, the result is
proved. At eight there is just one support.

Thus except at nine all fours through $i$ give a common
$W_i$. It agrees along commuting edges since one four
contains the two endpoints. The commuting graph is
connected, for otherwise its component stabilizer at $i$
is strongly embedded by
[II.12, Lemma 12.3](../../Embedding/12-recognition.tex)
and solvable by Theorem 12.1 there, whereas it contains
$H_i$ with quotient $2.A_m$. Hence $W_i$ is independent
of $i$ and normal by transport. Simplicity and oddness
give $W_i=1$, in particular $B_i=1$.

At nine the graph on quadruples really does separate by
support. An eight at $i$ could only have the two regular
four-orbits, since M uses ten letters. We give a separate
argument, so no assertion of connectivity across the
nine possible spare points is needed.

## 6. The spare point in degree nine

Suppose some finite simple nonabelian $G$ has $X_t=2.A_9$
and choose one of least order. By (2) all involutions
are conjugate and every ordered pair of distinct commuting
involutions is conjugate to every other. Also $B_t\ne1$,
since otherwise $H_t=2.A_9$ gives the excluded line in
[Part V, Theorem 1.2](../../Double/01-transfer.tex).
We use precisely the exclusion for the **actual**
centralizer here, with $C_G(H_t)=Z(H_t)=\langle t\rangle$.
The transfer of that exclusion to arithmetic is part of
[V.22](../../Double/22-witnesses.tex).

First, every $H_t\le L<G$ satisfies

$$
                L=O(L)H_t,\qquad C_{O(L)}(t)=B_t.             \tag{5}
$$

Suppose $t$ has a different commuting conjugate in $L$.
By transitivity under $H_t$ and the Sylow conclusion in §3,
all involutions in $L$ are $L$-conjugate. This passes to
$Y=L/O(L)$ by odd lifting. There $O(Y)=1$ and

$$
           C_Y(\bar t)/O(C_Y(\bar t))\simeq 2.A_9,
$$

by odd lifting again. There is no nonidentity normal
2-subgroup in $Y$. Its center would contain an involution
and hence all involutions of $Y$, although some do not
commute. Indeed the quadruples in $2.A_9$ have involution
lifts and generate $A_9$ on the letters by simplicity.

A minimal normal subgroup $J$ of $Y$ is therefore a
direct product of nonabelian simple groups. To see this,
an abelian minimal subgroup is excluded by the two core
conditions. Multiply the $Y$-conjugates of a minimal
normal subgroup of $J$. Distinct such conjugates commute,
their product is $J$, their centers are trivial since
$Z(J)=1$, and a proper nontrivial normal subgroup of one
would be normal in $J$. Each simple factor has even
order by Part I. Two factors would give nonconjugate
involutions in $Y$ by comparing one coordinate with a
product in two, since $Y$ permutes the factors. Thus
$J$ is simple and contains all involutions of $Y$.
Consequently $C_J(\bar t)$ maps onto $2.A_9$ above.
The lifts of the quadruples and the central involution
already suffice. The kernel is odd and is precisely
$O(C_J(\bar t))$ by triviality of the odd core of
$2.A_9$. This contradicts minimality since $|J|<|G|$.
We have proved isolation in $L$, so
[III.1, simultaneous centralization](../../RankTwo/01-isolation.tex)
gives $L=O(L)H_t$. Then the image of $B_t$ in $L/O(L)$
is normal odd, hence trivial. The reverse inclusion
$C_{O(L)}(t)\le B_t$ is immediate, proving (5).

Fix a four $V$ through $t$ and write $W=W(V)$. For
every proper $L$ as in (5) we claim $O=O(L)\le W$.
At $e\in V^\#-\{t\}$ the image $A$ of $C_O(e)$ in
$X_e$ is odd and normalized by $C_{X_e}(\bar t)$.
Indeed $H_t\cap H_e\le L$ normalizes $C_O(e)$ and
maps onto that centralizer. The fixed subgroup of
$\bar t$ on $A$ is trivial, by odd lifting and

$$
            C_{C_O(e)}(t)=C_{B_t}(e)\le B_e.
$$

Therefore $\bar t$ inverts $A$ and $A$ is abelian.
The map $x\mapsto x^{-1}x^{\bar t}$ is injective by
triviality of the fixed group and every value is inverted.

On the nine letters at $e$ this $A$ acts faithfully.
Its normalizer contains the group of the even flips on
four pairs and parallel even permutations of the pairs,
by §3. That group has order $8\cdot12=96$ and is
transitive on eight letters, fixing the ninth. If $A$
fixes the ninth, all its orbits on the other eight
have the same odd size dividing eight, hence are trivial.
If it moves the ninth, that orbit is invariant under
the normalizing group and so is the entire nine.
In this case $A$ is regular since it is abelian and
faithful. But a regular abelian group of order nine
has permutation normalizer of 2-part at most sixteen.
Its centralizer is the regular group, as a commuting
permutation is determined by one image, and its
automorphisms have order six or
$|\mathrm{GL}_2(3)|=48$. This contradicts $32\mid96$.
Hence $A=1$. For every $e\in V^\#$ we now have
$C_O(e)\le B_e$, including $e=t$ by (5).
Four generation in
[I.2, hyperplane centralizers](../../OddOrder/02-solvable.tex)
proves $O\le W$.

We include the normalizer argument used to finish, following
[EightBalancedCorrected §2](../../HighRank/outer/EightBalancedCorrected.md).
For an odd group $W$ and $R<W$ meeting each nontrivial
characteristic primary subgroup of $W$ nontrivially, there
exists $1\ne T$ characteristic in $R$ with $R<N_W(T)$.
In fact take $D$ minimal among characteristic subgroups
of $W$ not contained in $R$. By odd solvability $D'$ is
proper, so $D'\le K=D\cap R$. The abelian group $D/D'$
is primary of some prime $p$, else its proper characteristic
primary preimages generate $D$ and lie in $R$. Thus $D/K$
is a nontrivial $p$-group. If $D$ is primary, $K$ is a
nontrivial normal $p$-subgroup of $R$. Take $T=O_p(R)$.
The $p$-group $DT$ properly contains $T$ and $R\cap DT=T$,
so normalizer growth proves the claim.

Otherwise choose a prime $l\ne p$ dividing $|D|$ and
$S\in\operatorname{Syl}_l(R)$. Then $S\cap K$ is
Sylow in $K$ and $D$ at $l$, so $S$ is nontrivial and
Sylow in $DS$. We have
$O_{l'}(DS)\le O_{l'}(D)\le K$ by the $l$-group quotient
and characteristic minimality. With $d(S)$ the intersection
of the abelian subgroups of greatest order in $S$, apply
[I.4, solvable normalizer formula](../../OddOrder/04-uniqueness.tex)
to the odd solvable group $DS$. It gives
$DS=N_{DS}(d(S))O_{l'}(DS)$. Thus each $D$-conjugate
of $d(S)$ is an $R$-conjugate. Taking the subgroup
generated by $d(S)$ for **all** Sylow $l$-subgroups of
$R$ gives the desired characteristic $T$, normalized by
$D$ and nontrivial since $Z(S)\le d(S)$.

Apply this to an $H_t$-invariant subgroup $R$ of $W$
maximal among those containing $B_t$. Such an $R$ exists
since $B_t$ itself qualifies. If $R=W$, the proper
subgroup $N_G(W)$ contains $H_t$ and $N_G(V)$.
The $S_3$ action of §2 contradicts isolation in (5).
If $R<W$, the normalizer lemma applies. Every nontrivial
characteristic primary subgroup of $W$ is generated by
its fixed groups at the three points of $V$ and
$N_G(V)$ normalizes $W$ and permutes those points
transitively. Thus its $t$-fixed group in $B_t$ is
nontrivial. Take the resulting $T$ and $L=N_G(T)$.
Then $H_t\le L<G$ by characteristicity and simplicity.
As the image of $t$ is central in $L/O(L)$ by (5),
the image of $N_W(T)$ there has representatives in
$C_{N_W(T)}(t)$ by odd lifting. Indeed $t$ normalizes
both $W$ and $T$. But $C_W(t)=B_t\le O(L)$, whence

$$
             R<N_W(T)\le O(L)\le W.
$$

This contradicts the choice of $R$ since $H_t$ normalizes
$O(L)$. Degree nine is excluded.

## 7. The original table and arithmetic bounds

Except for the excluded degree nine, §5 gives $H_t=2.A_m$.
In particular $H_t$ itself satisfies the normal subgroup
hypothesis of V.1, and its centralizer in $G$ is
$Z(H_t)=\langle t\rangle$ since it contains $t$.
[Part V, Chapters 1 and 22](../../Double/22-witnesses.tex)
apply on the original table, excluding also ten and twelve,
and giving the two lines in §1. This use is after
elimination of $B_t$, independently of the order of any
proper section.

For specificity, V.1 and V.22 give at index 10 or 22 a
generating tuple for the signed words, a representative for
every element with the empty word at the identity, and for
each element and signed letter a derivation for its
transition using contextual relator and inverse-pair moves.
The word arguments in [V.11](../../Double/11-mcl-words.tex)
and [V.21](../../Double/21-ly-words.tex) give the reverse
presentation bounds in addition to the model assignments.
The fixed-problem transfer in V uses the internal bound
$|H_t|\le11!$ obtained in V.3 and then
$|G|\le ((11!)^2)!$. Thus the ordinary proofs supply a
fixed finite collection of accepting cases. No search for
arbitrarily long derivations on variable groups enters DQ.
Changing labels pulls back the generator images and
reorders the representatives and paths, leaving the
actual words unchanged, as in
[IV.22](../../FinalRank/22-catalogue.tex).

For the new uniform steps use
[I.1](../../OddOrder/01-arithmetic.tex). On a table of size
$n$ there are at most $2^n$ subgroup masks, at most $n^n$
self-maps for checking characteristicity or conjugation
actions, at most $n$ strict steps in a normal series,
generation or graph closure on elements, and $m\le n$
letters. Quotients and their centralizers are represented
by least coset labels. Connectivity of the matchings can
use the permutation list of length at most $n!$.
The eight comparisons enumerate orbit partitions on at
most eleven letters. The group completions are precisely
the rank-three instances of I.11.3 with each of the
seven values supplied by subgroup tests. The minimum in
§6 is over all marked tables of sizes $j\le n$, with
$j^{j^2}$ multiplication lists at size $j$. The only
predicate minimized is existence of the indicated
involution and quotient isomorphism with a perfect
double cover of $A_9$ in a nonabelian simple group.
This is a bounded test using masks and maps, or the
center, perfectness and the quotient isomorphism with
$A_9$. The smaller group $J$ constructed there is in
the same list. Neither negation of a catalogue answer
nor a soundness principle is an induction predicate.
All steps in §§2–6 therefore use the finite table
interpretation uniformly. This finishes DQ.
