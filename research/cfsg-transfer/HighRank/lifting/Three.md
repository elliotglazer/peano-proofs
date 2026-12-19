# The soluble second factor and the odd core

## 1. Result

Start from the centralizer description in [Quaternion](Quaternion.md)
or [03-local](../quaternion/03-local.md). Assume $r=3$ and that
the first component has an actual lift $J_i$ at each involution
$i$, transported equivariantly. Thus
$$
 X_i=H_i/O_i\ \text{has a normal }\
             {\rm SL}_2(q)*{\rm SL}_2(3)
$$
with common involution $iO_i$, simultaneous outer determinant
and odd field group as there. Here $q>3$ and
$(q-\epsilon)_2=4$ for $\epsilon\equiv q\bmod4$,
$\epsilon=\pm1$. Put $n=(q-\epsilon)/4$, an odd integer.
The group $J_i$ is $\mathrm{SL}_2(q)$, since $q\ne9$ and the
odd-centre calculation of [Quaternion §2](../../B5/Quaternion.md)
applies. In particular $J_i$ centralizes $O_i$ and their
intersection is trivial.

**Theorem.** If $q\ge5$, then $O_i=1$.

Sections 2–4 remove normal prime-power subgroups for primes
outside $n$. Section 5 gives an elementary proof of triviality
of the centre without using any odd-characteristic module lemma.
Sections 6–7 handle an arbitrary soluble odd core, independently
of §5. For $q=5$ the odd inner torus generation used there
is unavailable. Section 8 treats this case using diagonal
lines.

The proof uses both kinds of eights from
[04-planes §§1–2](../quaternion/04-planes.md). A line is a
four-group, and a point is an involution. A line is inner or
diagonal according to how two of its points act at each other.
An all-inner eight has all lines inner. A mixed eight has three
inner lines through one point, called its distinguished point,
and its other four lines diagonal.

## 2. Two projections at a line

Write $E=\langle i,j\rangle$, $k=ij$, $D=C_G(E)$, and
$$
    T_i=C_{J_i}(E),\qquad R_i=C_{O_i}(E)=C_{O_i}(j),
$$
with similar notation for the other two letters. These are normal
in $D$. The tori $T_i$ are cyclic of order $q-\epsilon$ on an
inner line and $q+\epsilon$ on a diagonal line. In fact both
actions are induced by trace-zero projective matrices, and
the **actual** fixed group on the cover is the preserving
determinant-one torus. At either kind of line, an element
$s_i\in J_i$ transposes $j,k$ by [01-crossings §2](../quaternion/01-crossings.md).
It centralizes $O_i$.

We have
$$
                         R_i\le O_j T_j .               \tag{1}
$$
First $R_i\cap T_j=1$. The intersection lies in $T_j\cap T_k$
since $s_i$ fixes it and sends $T_j$ to $T_k$. The latter
intersection is preserved by $s_j$, being a subgroup of the
cyclic $T_j$ normalized by $s_j$. Thus it lies in $T_i$ as
well. Now $O_i\cap T_i=1$ proves the assertion. By normality
in $D$, $R_i$ centralizes $T_j$.

An odd-order element acting on $J_j$ and centralizing $T_j$
acts by a preserving projective torus element. Indeed a
field exponent $d$ for $q=p_0^f$ would require
$p_0^d\equiv\pm1\bmod |T_j|$ on the eigenvalues of a
generator on the cover. For $0<d<f$ we have
$p_0^d+1\le q/p_0+1<q-1$. A linear representative fixing
the generator preserves both eigenlines. The projection on
the second projective factor is trivial. It has odd order
and centralizes the action of $i$ on $\mathrm{PSL}_2(3)$.
That action is a double transposition or a transposition
in $S_4$, whose centralizers have 2-power order. The outer
description now puts the original image in the central
product. Since it centralizes the second factor, it belongs
to the first. There it must lie in the preserving torus.
This proves (1).

For any subgroup $P_i$ characteristic in $O_i$ by the same
rule at all points, an element of $C_{P_i}(j)$ belonging to
$O_j$ belongs to all three $P_i,P_j,P_k$. Indeed $s_i$
puts it in $O_k$, and then $s_j,s_k$ fix it as well. The
permutations these elements induce transport the three
$P$'s. In particular if $P_i$ is a $p$-group for an odd
prime $p$ coprime to $|T_j|$, (1) gives
$$
              C_{P_i}(j)=C_{P_j}(i)=P_i\cap P_j\cap P_k.
                                                        \tag{2}
$$

On an inner line we also have, for $T_i^o$ the odd part
of $T_i$,
$$
                       T_i^o\le O_j T_j.                \tag{3}
$$
Indeed there is an element of $D$ inverting $T_i$ by
the matched inverter of [04-planes §1](../quaternion/04-planes.md).
It inverts a generator of the order-four subgroup there,
and thus acts as inversion on $T_i$ since its field action
is trivial. Conjugation by $D$ on the normal cyclic $T_j$
factors through an abelian group. Hence the odd $T_i^o$
acts trivially on $T_j$, because each element and its
inverse give the same action. The projection argument for
(1) applies again.

## 3. Generation at an all-inner eight

Fix an all-inner eight $A$ and $i\in A^\#$. In $J_i/\langle i\rangle
\simeq\mathrm{PSL}_2(q)$ the actions of $A/\langle i\rangle$
are the inner group of a four $V$. Indeed no point of $A$
other than $i$ acts trivially there. This is a Sylow
2-subgroup by $(q-\epsilon)_2=4$. The three inner tori
$T_i(E)$ as $E$ ranges over lines of $A$ through $i$
project to the preserving tori for its three involutions.
If $q>5$ their **odd parts alone generate $J_i$**.

To see this set $L=\mathrm{PSL}_2(q)$ and let $T$ be the
group generated by the three odd images. It is nontrivial
since $n>1$ and is normalized by $N_L(V)$. The product
$T N_L(V)$ contains the full centralizer of every involution
of $V$. Indeed those centralizers are dihedral of order
$4n$, with odd torus part and a Sylow four $V$. Their
normalizer $N_L(V)$ acts transitively on $V^\#$ by III,
Chapter 5, since $L$ has one involution class. Thus the
product has a single involution class and cannot be proper
by [III, the overgroup corollary](../../RankTwo/05-four.tex).
The hypotheses there hold because $L$ is simple, the
centralizer has odd torus index parameter $n>1$, and $L$
has no strongly embedded subgroup. For the last fact II
would otherwise give one of its three models with Klein
Sylow, forcing $L\simeq A_5$. Consequently $T$ is normal
and nontrivial in $L$, hence all of $L$. A subgroup covering
$L$ in $J_i$ contains the derived group of $J_i$ since the
kernel is central. This proves the asserted generation.

The same generation conclusion holds at the distinguished
point $i$ of a mixed eight. Its three lines through $i$
are all inner, and their images still give the Sylow four.

For an all-inner eight one has
$$
                    H_i=O_i J_i N_{H_i}(A).              \tag{4}
$$
Here are details to account for the soluble second factor.
Modulo $O_i$, the projection of $A/\langle i\rangle$ to
each of the two inner projective groups is a four, since
an involution in the central product outside the common
centre projects nontrivially to each. Thus $A O_i/O_i$ is
the full preimage in the central product of the graph of
an isomorphism between these two fours. In
$\mathrm{PSL}_2(3)=A_4$ the four is normal and the actions
on it by the inner group form a cyclic group of order three.
The first projective normalizer of its four realizes every
such order-three permutation. Hence each element of the
second inner group, lifted to its special linear cover,
can be multiplied by a member of the first factor to
normalize the graph and therefore its full preimage.
This gives the whole central product in the image of the
right side of (4), lifting any normalizer through the odd
kernel by Sylow conjugacy. For a general element of $H_i$,
first adjust the first image four by a member of $J_i$
using Sylow conjugacy. The permuted graph can be restored
by a further inner adjustment if the two induced
permutations have the same sign. Equivalently, for this
last step one can use the all-inner orbit from 04-planes
§2. After adjustment of the first four, the group $A$
and its conjugate need not have a common line, so the
sign check is worth making explicitly.

In $\mathrm{PGL}_2(q)$ a normalizer of the first four acts
by an odd permutation precisely for nonsquare determinant.
Its centralizer is the four itself. In fact commuting with
one involution preserves or exchanges its eigenlines, and
commuting with a second involution exchanging the lines
then leaves only the two ratios of square one on the
preserving side, and their coset on the exchanging side.
The inner normalizer has image of order three since its
Sylow group is the four. A nonsquare normalizer is obtained
by adjusting any nonsquare element by inner Sylow conjugacy.
Thus the assertion follows. More generally in the subgroup
with odd field projection, the sign character agrees with
the determinant on the linear normalizer and therefore on
the whole normalizer since the quotient is odd. In
$\mathrm{PGL}_2(3)=S_4$ it is the same determinant sign
on the three doubles. The simultaneous determinant condition
now supplies equality of signs, and hence (4).

Finally, if one subgroup of $G$ contains $H_i$ for all
points $i$ of an all-inner eight, it equals $G$. Indeed
each $H_i$ is transitive on the inner neighbors of $i$ by
03-local §4. Starting from the given inner edges, membership
of both endpoint centralizers propagates through the entire
inner graph, connected by 04-planes §2. Then every involution
belongs to the subgroup and they generate $G$ by simplicity.

## 4. Inner balance for a transported family

In §§4–7 take $q>5$.

Let $P_i\le O_i$ be transported by conjugacy at all points.
This requires only invariance under $H_i$ at a chosen point,
since there is one conjugacy class. The transpositions of §2
apply to such a family just as to characteristic subgroups.
Suppose
$$
                  C_{P_i}(j)\le O_j
            \quad\text{on all inner lines}.                 \tag{5}
$$
Then $P_i=1$ for every $i$.

Indeed take an all-inner eight $A$. The seven odd subgroups
$P_i$, $i\in A^\#$, are $A$-invariant. By the transposition
argument each $C_{P_i}(j)$ lies in $P_j$. The odd-span theorem
of [OddSpan §§1–7](../../B4/OddSpan.md), using Part I, gives
an odd group
$$
                  W=\langle P_i:i\in A^\#\rangle .
$$
For every line $E$ in $A$ one already has
$W=\langle P_i:i\in E^\#\rangle$. For any other point $h$,
the four-group $E$ acts on the odd group $P_h$, which is
generated by its three fixed groups by Part I, Chapter 2.
Those groups are contained in the three indicated $P_i$.
Consequently $W$ is normalized by $N_G(A)$ and by every
$N_G(E)$ for a line of $A$. In particular its normalizer
contains $R_i(E)$ and $T_i^o(E)$ for every $i\in E^\#$.
For a fixed $i$, the three groups $R_i(E)$ generate $O_i$
by four generation under $A/\langle i\rangle$. The three
$T_i^o(E)$ generate $J_i$ by §3. Thus (4) puts each $H_i$
in the normalizer, which by §3 is all of $G$. Simplicity
gives $W=1$, proving the assertion.

In particular, for $p\nmid n$ an odd prime, take
$P_i=O_p(O_i)$. Equation (1) gives (5), so $O_p(O_i)=1$.

## 5. Comparison with a mixed eight

Suppose $V_i=\{x\in Z(O_i):x^p=1\}\ne1$ at an odd prime
$p$. By §4, $p\mid n$. On each inner line $E$ put
$$
           W_E=\bigcap_{i\in E^\#} V_i
               = C_{V_i}(j)\cap O_j
                 \quad (E=\langle i,j\rangle).
$$
The equality is the transposition argument of §2. On an
all-inner eight $A$ set $W=\langle W_E:E\le A,\ |E|=4\rangle$.
The group $W$ is elementary abelian, as two lines meet at
a point $h$ and both corresponding subgroups lie in $V_h$.
For each $i\in E^\#$ and every other line $F$ in $A$ take
$h\in E^\#\cap F^\#$. Both $R_i(E)$ and $T_i^o(E)$ lie in
$O_h T_h(E)$ by (1) and (3), trivially also when $h=i$.
They therefore centralize $W_F\le V_h$. The same conclusion
for $F=E$ follows with $h=i$. By the two generation results,
$O_i J_i$ centralizes $W$ for all $i\in A^\#$. Also $N_G(A)$
normalizes $W$. As before (4) and §3 force $W=1$. Every
inner line lies in an all-inner eight by 04-planes §2, so
$W_E=1$ on every inner line.

For $E=\langle i,j\rangle$ inner the projection
$C_{V_i}(j)\to T_j(E)$ of (1) is now injective. Thus
$\dim C_{V_i}(j)\le1$. For an all-inner $A$ we also have
$C_{V_i}(A)=1$. Indeed if $v\in A\setminus E$, the inner
four of projective transformations induced by $A$ at $j$
contains the image of $i$ and the distinct image of $v$.
The latter inverts the preserving torus for the former,
since that projective torus is cyclic with a unique
involution. Equivalently it interchanges the two eigenlines,
so inverts $T_j(E)$ on the cover. Any $v$-fixed odd image
there is trivial. The three fixed spaces of the nonidentity
elements of $A/\langle i\rangle$ are therefore its three
nontrivial sign spaces on $V_i$, of equal dimension by
transitivity on inner neighbors. Their sum is all of $V_i$
by simultaneous diagonalization in odd characteristic.
Each has dimension one.

Since $O_iJ_i$ centralizes $V_i$, the action factors through
$X_i/({\rm SL}_2(q))$. The second projective action maps this
quotient to $S_4={\rm PGL}_2(3)$ with odd kernel by the field
description. Its inner subgroup $A_4$ comes from the second
special linear factor modulo the common centre and is
normal. In particular the normal four $B$ of double
transpositions in that $A_4$ acts on $V_i$ as just computed.
The image of $A/\langle i\rangle$ is precisely $B$, since
$A$ is inner and has four distinct images in that factor.

Now take a mixed eight $A'$ with distinguished point $w$
and a diagonal line $E'=\langle j,k\rangle$ in it. At $j$
the element $w$ acts through a double transposition in $B$,
while $k$ projects to a transposition centralizing that
double. Conjugation by $k$ on $B$ therefore fixes that
double and interchanges the other two. On $V_j$ it
interchanges the two sign lines inverted by $w$. For any
nonzero vector $x$ in one of them, the vector
$$
                        y=x+x^k
$$
is nonzero, fixed by $k$, and inverted by $w$. Since
$p\mid q-\epsilon$ and $p\nmid q+\epsilon$, equation (2)
on this diagonal line puts $y$ in $V_h$ for every
$h\in(E')^\#$. Every line $F$ of $A'$ through $w$ is
inner and meets $E'$ at some such $h$. By (3),
$T_w^o(F)\le O_h T_h(F)$ centralizes $y$. The three
odd tori generate $J_w$ by §3. Thus $w\in J_w$ centralizes
$y$, contradicting inversion. This proves $Z(O_i)=1$.

## 6. A smaller torus suffices for the involution

Let $V_i$ now be a minimal nontrivial $H_i$-normal subgroup
contained in $O_i$, assuming $O_i\ne1$. By Part I it is
elementary abelian at an odd prime $p$, and $p\mid n$ by §4.
Transport this choice to every point. The image of $O_i$ on
$V_i$ has trivial $p$-core. Indeed the fixed space of that
normal $p$-subgroup is nonzero by orbit counting and invariant
under $H_i$, hence all of $V_i$.

For an inner line $F=\langle w,h\rangle$ write $T_w[p](F)$
for the subgroup of order $p$ in $T_w(F)$. We claim that
$$
                      [T_w[p](F),V_h]=1.                \tag{6}
$$
For $t$ in this subgroup, write $t=c d$ by (3) with
$c\in O_h$, $d\in T_h(F)$. This is a direct product
factorization, so $c$ is a $p$-element, and centralizing
$w$ gives $c\in R_h(F)$. By (1) and its proof, $T_w(F)$
centralizes $R_h(F)$. The element $d$ centralizes $O_h$,
so $c\in Z(R_h(F))$. In particular it centralizes
$C_{V_h}(w)\le R_h(F)$. Apply
[the odd-characteristic lemma](OddAxis.md) to $O_h$ on
$V_h$ with the involution $w$. It gives $[c,V_h]=1$,
proving (6).

At the distinguished point $w$ of a mixed eight, the three
subgroups $T_w[p](F)$ over the lines through $w$ generate
a subgroup containing $w$. Here only this last containment
is needed. Indeed project to $L={\rm PSL}_2(q)$ as in §3.
The three projected subgroups are nontrivial and generate
a group $U$ normalized by $N_L(B)$, where $B$ is the
projective four of that eight. This normalizer contains
$B$ and permutes its three involutions transitively. If
$U$ had odd order, choose a minimal nontrivial subgroup of
$U$ normal in $U N_L(B)$. It is elementary abelian by
Part I. If its prime is the field characteristic, it fixes
a unique point of the projective line, since a nonidentity
unipotent fixes just one point and the subgroup is abelian.
The stabilizer of a point has odd unipotent kernel and
cyclic quotient, so cannot contain $B$. At any other odd
prime the subgroup lies in a preserving torus. Indeed it
centralizes a nonidentity semisimple element of odd order,
so preserves its two eigenlines individually. All its
nonidentity elements have the same two eigenlines. The
action of $N_L(B)$ on this pair has kernel containing $B$,
since its three nonidentity elements are conjugate and
no nonzero character of a four is constant on those three.
This again puts $B$ in a cyclic group. Both contradictions
show $U$ even. Thus the generated subgroup on the special
linear cover is even and contains its unique involution $w$.

## 7. Applying the mixed eight to an arbitrary minimal subgroup

Some inner neighbor acts nontrivially on $V_i$. Otherwise,
for every inner $E=\langle i,j\rangle$ choose an all-inner
eight $A$ through $E$. The element $v\in A\setminus E$
inverts $T_j(E)$ as in §5 and centralizes $V_i$. By (1)
this would give $V_i\le O_j$ for every such $j$, contrary
to §4. By inner transitivity each inner neighbor acts
nontrivially.

Take a mixed eight $A'$ with distinguished point $w$, and
a diagonal line $E'=\langle j,k\rangle$ inside it.
The image of a Sylow 2-subgroup $S$ of $H_j$ containing
$A'$ in the second projective factor is a Sylow group
of $S_4$. Its kernel on $S$ is exactly $S\cap J_j$.
Indeed the full image is $S_4$ by the simultaneous
determinant and the second inner factor, with kernel modulo
$O_jJ_j$ of odd order. Therefore the action of $S$ on
$V_j$ factors through that dihedral group of order eight,
even though $O_j$ need not centralize $V_j$.

The image of $w$ is a double transposition. The normal
four of doubles lies in this Sylow group. The image of
$k$ is a transposition commuting with the image of $w$,
so it interchanges the other two nonidentity members of
that four. On $V_j$ the negative eigenspace of $w$ is
nonzero. It is the sum of the two sign spaces of the
four on which $w$ acts negatively, and $k$ interchanges
these spaces. Thus $y=x+x^k$ for nonzero $x$ in one of
them is nonzero, fixed by $k$ and inverted by $w$.
As $p\nmid q+\epsilon$, (2) puts $y$ in $V_h$ for every
$h\in(E')^\#$. Each line $F$ through $w$ in $A'$ meets
$E'$ at such an $h$. By (6) the subgroup $T_w[p](F)$
centralizes $y$. By §6 these three subgroups generate
a subgroup containing $w$, contradicting inversion.
Hence $O_i=1$.

## 8. The pair of field sizes five and three

Here $q=5$ and $n=1$. The projection (1) gives inner balance
for every transported family, since the inner tori have
order four. At a diagonal line $F$ in a mixed eight the
argument for (3) gives
$$
                 T_i^o(F)\le O_j T_j(F)
                 \quad (F=\langle i,j\rangle).           \tag{7}
$$
Indeed the distinguished point $w$ of the eight centralizes
$F$. At $i$ the elements $w,j$ have distinct nontrivial
projective actions, one inner and one outer. Both commute.
Thus $w$ interchanges the two eigenlines of the action of
$j$, since the preserving projective torus is cyclic.
Consequently $w$ inverts $T_i(F)$. This gives the required
inverter in $C_G(F)$, so $T_i^o(F)$ centralizes $T_j(F)$
and the projection argument of §2 applies. The odd torus
$T_i^o(F)$ now has order three.

Suppose $O_i\ne1$ and take a transported family of minimal
nontrivial $H_i$-normal subgroups $V_i\le O_i$, elementary
abelian at the same odd prime $p$. First assume $p\ne3$.
By (1) and (2) there is balance on **both** kinds of line.
Take an all-inner eight $A$ and the odd subgroup $W$ generated
by its seven $V_i$, using OddSpan as in §4. For any mixed
eight $A'$ sharing a line $E$ with $A$, the group generated
by its own seven values is again $W$. Indeed in each case
any single line generates the same group by four generation
and balance, so both groups are generated by the values on
$E$. In particular $N_G(F)$ normalizes $W$ for every line
of either eight.

Fix $i\in A^\#$ and an inner $E$ through $i$ in $A$.
Take $A'$ through $E$ with its distinguished point $w$
different from $i$, by 04-planes §2. In $J_i$ the normalizer
of $W$ contains the three $T_i$ on the lines of $A$ through
$i$. Their projective images contain the four induced by
$A/\langle i\rangle$, since each inner action has an
order-four representative in its torus. Further it contains
the order-three torus on a diagonal line through $i$ in
$A'$. The image of $w$ in that four inverts this odd torus.
Thus the projective subgroup has order divisible by twelve
in $\mathrm{PSL}_2(5)$ of order sixty. It cannot have order
twelve. Its Sylow 3-normalizer has order at least six, so
the number of Sylow 3-subgroups in order twelve would be
one. But the full projective normalizer inside $\mathrm{PSL}_2(5)$
has order at most six, by preservation or interchange of the
eigenlines and the order-three preserving torus. Hence the
projective image is full, giving $J_i\le N_G(W)$ by perfectness.
Now $O_i$ normalizes $W$ by four generation as in §4, and
(4) and connectedness give $W=1$, a contradiction.

It remains to treat $p=3$. For each diagonal $F=\langle i,j\rangle$
of a mixed eight, (7) and the proof of (6) give
$$
                       [T_i^o(F),V_j]=1.               \tag{8}
$$
Indeed the displacement of a generator in $O_j$ has
3-power order, belongs to $Z(C_{O_j}(i))$ by (1), and
centralizes $C_{V_j}(i)$. The image of $O_j$ on $V_j$
has trivial 3-core by minimality. Thus OddAxis applies.

Fix a mixed eight $A'$ with distinguished point $w$ and
one of its inner lines $E=\langle w,h\rangle$. Inner balance
gives
$$
          C_{V_w}(h)=V_w\cap V_h\cap V_{wh}.
$$
Take $y$ in this group and any $j\in A'\setminus E$.
The two diagonal lines through $j$ in $A'$ meet $E$ at
$h$ and $wh$ respectively. By (8) both their odd tori
at $j$ centralize $y$. These are distinct groups of order
three in $J_j$, with distinct projective images. Otherwise
the two different projective involutions from $h,wh$ would
both centralize the same order-three subgroup and therefore
lie in its cyclic preserving torus in $\mathrm{PGL}_2(5)$.
Their projected actions are distinct because their product
is the nontrivial inner action of $w$ at $j$.

Two distinct groups of order three in $\mathrm{PSL}_2(5)$
generate an even subgroup. In an odd subgroup of order
dividing sixty the number of Sylow 3-subgroups would divide
five and be one modulo three, hence would equal one. The
generated subgroup on the special linear cover therefore
contains its unique involution $j$. Thus $y$ is fixed by
$j$. Since this holds for every $j$ outside $E$ and $E$
already fixes $y$, we have $C_{V_w}(h)=C_{V_w}(A')$.
The same holds for each line of $A'$ through $w$. By four
generation under $A'/\langle w\rangle$ this common fixed
group is all of $V_w$. Hence $V_w\le V_h$ by inner balance,
with equality by conjugacy. All inner pairs are conjugate
and their graph is connected. The common nontrivial odd
group would be normal in $G$, which is impossible.

The only completion input in this argument is at the seven
points of a single all-inner eight in §4 or §8. The remaining
choices involve subgroups, conjugators and sign spaces in
the groups or linear actions indicated. The bounded-table
interpretation is that of Parts I–III and OddSpan §8.
