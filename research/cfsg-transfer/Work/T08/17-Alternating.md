# Alternating components at projected rank at least two

## 1. The resulting local model

Assume the normal singleton and (C1) hypotheses of
[G §1](05-Reciprocal.md) with $M=A_m$, $m\ge8$, and all
$r_2(Q_i)\ge2$. Write $\rho_i$ for the action of $H_i$
on the letters of $M_i$, with kernel $R_i$, using
[alternating automorphisms](../../HighRank/balance/Alternating.md).
A double is a double transposition. A regular four
on a four-set is its identity and the three doubles.
A double at $i$ will mean an involution in $K_i$ projecting
to a double. In particular a member of $H_i$ acting by
an inner automorphism need not be a double at $i$.

**Theorem AR.** There exist reciprocal doubles $a,b$,
that is, $a$ a double at $b$ and $b$ a double at $a$.
At either endpoint, and at every point reached
successively by taking doubles, all the following hold.

1. Every double $x$ at $b$ is in $\Delta$, and $b$ is
   a double at $x$. In particular the image of $b$ at
   $x$ is internal, not just a permutation action.
2. $Q_b$ is elementary of order four. There is an
   isomorphism
   $$
              X_b\simeq (D_8\times S_m)^+
                         = C_{A_{m+4}}((1\,2)(3\,4)),       \tag{A1}
   $$
   with $D_8=C_{S_4}((1\,2)(3\,4))$, the plus denoting
   even total sign. The first four letters are additional
   ones. The central involution $b$ goes to the indicated
   double, and $M_b$ is the pure alternating group on
   the $m$ letters.
3. Every large crossing four on any $M_i$ acts as
   one regular four, fixing all other letters.

The proof adapts the support tests of
[standard alternating recognition §§2–3](../../HighRank/standard/Alternating.md)
to the actual subgroups in (C1). The passage from (A1)
to global recognition is separate. The existence of a
large crossing follows from [C](04-Singleton.md) since
$M$ is simple.

## 2. Three possible internal configurations

Use a large crossing four $F\le C_{R_a}(b)$ through $a$.
Each $f\in F^\#$ is matched with $a$, and
$V=\rho_b(F)$ is a faithful four. For $v=\rho_b(f)$
we have as in [D §1](15-Displacements.md)
$$
              [C_{M_b}(v),V]\le
                        D_f:=\pi_b(R_f\cap K_b).             \tag{A2}
$$
This subgroup of displacements is normal in $C_{M_b}(v)$.
If $D_f$ contains a double $d$ and $v$ moves some
letter off its support, lift $d$ to an involution $x$
in $R_f\cap K_b$. Thus $f\in R_x$ and $x$ is a
double at $b$, unmatched with $b$. Apply the same
calculation at $x$ with $f$ acting. On the $m-4$
spare letters of $d$ the action of $v$ is nontrivial.
Consequently $D_x$ contains the alternating group on
the spare letters when there are at least five, and
contains its regular four at four letters. Indeed the
centralizer of that alternating group on its letters
is trivial, and a nontrivial normal subgroup contains
all doubles there by simplicity or by conjugacy of the
three doubles in $A_4$ and its normal subgroup list.
Also $D_x$ contains $d$.

Hence in this case there is an elementary group of
rank three through $x$ in $R_x\cap K_b$ projecting to
$d$ and a regular four on a disjoint four-set. We use
Sylow lifting through the odd kernel with $x$ central.
Call this configuration **I**. Its fixed groups generate
$M_b$. For two disjoint doubles, their centralizers
contain alternating groups on the respective complements.
At $m\ge9$ these overlap and generate the full alternating
group by the intersecting-set argument of the cited §2.
At eight they contain the alternating groups on the
two four-sets. The centralizer of the product of the
two doubles also interchanges one pair from each set
by an even permutation. Conjugate the first alternating
group by this interchange and apply the same
intersecting-set argument twice.

We show that every large crossing yields I or one of
the following, with the new elementary group internal
in $K_b$, **matched throughout**, and in the last two
cases containing the original $F$.

* **II.** A regular four on one four-set.
* **III.** An elementary eight acting regularly on eight
  letters, with $m=8,9$.

For this assertion note that if $v\in D_f$ then
$f\in K_b$. An involution lift of $v$ in $R_f\cap K_b$
commutes with $f$ and differs from it by an element of
$R_f\cap R_b$, odd at the crossing. Thus the lift is
$f$ itself.

If $V$ has an orbit of length two, take $v$ in its
kernel and $w$ the other generator. When $v$ has at
least four fixed letters, displacement by $w$ in their
alternating group gives a double there by (A2), as
above. This gives I. Otherwise suppose every such
kernel fixes at most three letters. There is at most
one singleton and at most three two-orbits, since two
with the same kernel would give four fixed letters.
Thus there is also a regular orbit. The element $v$
has at least three transpositions. On the regular orbit
$w$ exchanges two of the pairs. Flip one of these pairs
and the original two-orbit. This even permutation
centralizes $v$ and its displacement by $w$ is the double
on the regular orbit. This again gives I.

There remain $s\ge1$ regular orbits and singleton letters.
Take any independent $v,w$. If there are at least two
singleton letters, correct a flip of one pair in a
regular orbit by the transposition on two singleton
letters. The displacement by $w$ gives the double on
the regular orbit. For $s>1$ this gives I, and for
$s=1$ it proves $f\in K_b$ for every $f$ by the preceding
observation, giving II.

For $s\ge3$ the action of $w$ on the $2s$ pairs of $v$
is noncentral in their full symmetric group. Every
permutation of these pairs is realized in $C_{M_b}(v)$
by using the same permutation on the two positions of
the pairs. The displacements in (A2) thus project to
a nontrivial normal subgroup on pairs, containing the
alternating group. Choose a member inducing $(1\,2\,3)$
and commute it with the even flip of pairs $1,4$.
This gives a double by normality, hence I.

Finally if $s=2$ with at most one singleton, identify the
eight moving letters with a binary three-space so $V$
acts by translations in a plane. All eight translations
and all linear changes belong to $A_m$: a transvection
is a double and row reduction generates the linear group.
The linear stabilizer of $v$ acts transitively on vectors
outside its line, so the differences of $w$ with its
transforms generate the full translation space. Thus
(A2) puts this space in $D_f$ for every $f$. We have
$F\le K_b$ and can lift the translation group through
$F$ inside one $R_f\cap K_b$, giving III.

## 3. Taking the opposite side

For any one of the three configurations write $x$ for
its base point and $F_1\le R_x\cap K_b$ for its elementary
group through $x$. By parity $C_{R_b}(F_1)$ projects
onto $Q_b$ since $F_1\le K_b$. Take a four there through
$b$ and apply §2 at $x$. As in D §1 we may retain
commutation with $F_1$ and membership of $F_1$ in
$K_y$ for every new opposite point $y$. Indeed, for a
current $e$ on that side $F_1$ normalizes $R_e\cap K_x$
and acts trivially on the image in $M_x$. Hence fixed
lifts are available by parity at each step. The inclusion
$F_1\le K_e$ is retained by (C1) along matched steps.
For III one can lift through the initial four inside
that fixed group. We obtain a reciprocal pair as in
(G1), keeping the same types on each side by (C1).
Write $x,b$ again for the resulting base points.

Two configurations I are impossible by [G](05-Reciprocal.md)
and [H](06-Pairs.md): we have both generation conditions
and elementary rank at least three. We next show that I
or III on either side always leads to this contradiction.

At the reciprocal pair put $J=H_x\cap H_b$. We have
$$
          U_x\cap J=O(J)=U_b\cap J.                          \tag{A3}
$$
In fact $C_{X_b}(\pi_b(x))$ has trivial odd core.
Its image in $S_m$ contains the alternating centralizer,
whose odd core is trivial by
[the fixed-letter count](../../HighRank/balance/Alternating.md):
a double has at least four spare letters and III has
zero or one. The index of that alternating centralizer
in the image is at most two, so the odd core is in
$Q_b$, where it is normal and hence trivial. We used
$O(Q_b)=1$ and $Q_b\le C_{X_b}(\pi_b(x))$. Projection
of $J$ onto this centralizer is onto by odd lifting.
Interchanging $x,b$ gives (A3).

Suppose the side through $x$ has type I or III.
Then $C_{S_m}(D_x)$ is a 2-group. For I it centralizes
the double $d$ and the alternating group on the spare
letters, or the regular four there at $m=8$. Thus
it lies in $D_8$ times at most a regular four. For III
it centralizes a regular translation group on eight
letters with at most one spare, so lies in that group.
Now
$$
                 \rho_b(C_{K_x}(b))\le C_{S_m}(D_x)
$$
since the commutators of $K_x\cap J$ with $R_x\cap J$
are in $U_x\cap J$, hence in $U_b$ by (A3). Consequently
$D_b$ contains every odd-order element of
$C_{M_x}(\pi_x(b))$. Indeed lift it with odd order in
$C_{K_x}(b)$, using the odd kernel. Such a lift acts
trivially at $b$.

If $b$ is a double at $x$, the spare alternating group
is now in $D_b$ by three-cycle generation. Together
with $b$ this gives I at $b$. If $b$ is from III,
$D_b$ contains the three-cycles permuting three of
the four pairs of $b$. Normality in the fixed group
and commutation with the flip of two pairs as in §2
give a double. The permutation of $b$ moves letters off
its support, giving I through a new point matched to
$b$. We can make all these lifts centralize the side
through $x$ as above. If that side was III, repeat with
the sides reversed. This gives two configurations I
in all cases, a contradiction.

We have proved that every large crossing four is II,
is actually internal, and on taking an opposite four
we obtain reciprocal regular fours. In particular the
reciprocal doubles in the statement exist.

## 4. The centralizer factor at a reciprocal double

Take such a pair $x,b$, with $F\le R_x\cap K_b$
and $E\le R_b\cap K_x$ the two commuting regular fours
through $x,b$. Write $B$ for the support of $F$ on
the letters at $b$, and $D$ for the spare letters.
We first note that whenever a double $x$ at $b$ is
matched with a disjoint double in $K_b$, the argument
giving I in §2 applies with one of the doubles acting
on the spare letters of the other. This is now impossible.
Thus
$$
                   D_x=V_B,                                  \tag{A4}
$$
the regular four on $B$. Indeed $D_x\le C_{M_b}(\pi_b(x))$
and contains $V_B$. Any nontrivial action on $D$ gives
a double there by commutation with $A_D$ and normality
of $D_x$ in the fixed group. This would lift to the
forbidden disjoint matched double. So $D_x$ fixes $D$
pointwise, proving (A4).

The projection of $R_x\cap J$ at $x$ is all of $Q_x$
by parity since $b\in K_x$. Its kernel is $O(J)$
by (A3). Its action at $b$ also has kernel $O(J)$:
$R_x\cap R_b$ is odd and normal in $J$, and contains
$O(J)$. Thus we see $Q_x$ faithfully as a subgroup
of $C_{S_m}(\pi_b(x))$ containing $V_B$. It fixes $D$
pointwise, since commutation with $C_{K_b}(x)$ lands
in $R_x\cap K_b$ and (A4) applies. Hence
$V_B\le Q_x\le D_8$ in this action. Equality to the
dihedral group is impossible: a second four through
$\pi_b(x)$ with transpositions would lift through $x$
to a large crossing four violating §3. We obtain
$Q_x=V_B$, and the reverse result at $b$.

Choose in $C_{K_b}(x)$ an involution $z$ projecting to
one transposition of $\pi_b(x)$ on $B$ times a spare
transposition on $D$, by odd lifting. It acts
nontrivially on $Q_x$ by the preceding identification.
In $X_x$ the subgroup $Q_x\times M_x$ has index at most
two by the action on $M_x$, and centralizes $Q_x$.
Thus the image of $z$ has odd sign in its action at
$x$, and with $M_x$ gives a complement isomorphic to
$S_m$ to $Q_x$. The action on $Q_x$ factors through
sign and its nontrivial element interchanges the two
nonidentity elements other than $\pi_x(x)$. Identifying
$Q_x$ with the regular four on four new letters gives
(A1) at $x$: use a transposition commuting with its
distinguished double to realize the action of sign.
The same proof gives (A1) at $b$.

All doubles at $b$ are conjugate by $K_b$, since the
same holds for their images and the kernel is odd.
This conjugation fixes $b$, so every double at $b$ is
reciprocal, with the stated pair of regular fours by
conjugation. The same argument holds in reverse, and
along any path of successive doubles. This proves AR.

The displacement tests and the two applications of (C1)
use only the input tables and the elementary permutation
tests in [D §5](15-Displacements.md). Successive doubles
can equivalently be taken in the connected component of
the reciprocal-double graph on at most $|G|$ vertices.
All letter permutations and triples are bounded by
$(|G|+4)!$ and $(|G|+4)^3$ respectively. No assumption
about an actual alternating group in $H_b$ was made.
