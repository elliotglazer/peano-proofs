# Alternating components at the two centralizer ranks

## 1. The simple rank-one case with an actual lift

Use $H_t=C_G(t)$, $B_t=O(H_t)$ and $X_t=H_t/B_t$ in
a finite nonabelian simple $G$. Let $X_t$ have a
component $M\simeq A_m$ for $m\ge8$ with
$r_2(C_{X_t}(M))=1$. Assume $K_C(G)$.

**Theorem AS.** If $m=10,11$ and
$X_t=\langle\bar t\rangle\times S_m$, assume also
the bound
$$
             |D/Z(D)|\le |A_m|
$$
for components $D$ of every $X_i$. In all other
cases assume there is a perfect actual normal lift
$L\triangleleft H_t$ mapping onto $M$ and centralizing
$B_t$. Then this case is impossible.

In fact $M$ is normal in $X_t$ even before assuming
the lift. A distinct conjugate commutes with it by
[the component lemma](../../B5/Components.md) and
contains a four. By [Roots](../../HighRank/standard/Roots.md)
the centralizer has 2-part two and so is
$\langle\bar t\rangle$ by the normal odd complement
and $O(X_t)=1$. Hence by
[NonSplit §§1–3](../../HighRank/standard/NonSplit.md)
and [SmallFusion §1](../../HighRank/standard/SmallFusion.md),
$$
                X_t=\langle\bar t\rangle\times T_m,
                \qquad A_m\le T_m\le S_m .                 \tag{1}
$$
The subgroup $M$ is the pure alternating group by
perfectness. With the lift, $L\cap B_t$ is central
of odd order, hence trivial by
[Covers §2](../../HighRank/standard/Covers.md).
Thus $L=A_m$.

At $m=10,11$ with $T_m=S_m$ apply
[SC](Singleton.md) directly without any lift, including the pure singleton
orientation test and the separate two-factor transfer.
In all remaining cases it suffices by [ND](Natural.md)
to obtain the natural double interchanges. These
interchange $t,ta$ for any double $a$ and fix the
alternating group on its spare letters pointwise.

* For $m=8,9$ and for $m=10$ with $T_m=A_m$ use
  [SmallInterchanges §§1–4](../../HighRank/standard/SmallInterchanges.md).
  This includes the correction on four spare letters
  through the odd kernel and on six via the two
  classes of fours.
* For $m\ge12$ use the translation or interchange of
  [Fusion](../../HighRank/standard/Fusion.md) and
  [SplitFusion](../../HighRank/standard/SplitFusion.md).
  The first paragraphs of
  [Nine §2](../../HighRank/standard/Nine.md) correct
  its action on the spare letters. The actual spare
  alternating subgroup is the terminal derived group
  of $C_G(t,a)$ since its inverse image in the common
  centralizer is its direct product with $B_t$, and
  $B_t$ is solvable. This use of Nine needs only (1)
  and the lift.
* For $m=11$ with $T_m=A_m$ the next argument
  gives a shifted double. Correct to the natural
  interchange by [Eleven §2](../../HighRank/standard/Eleven.md).
  Its last argument uses only (1) and the lift.

## 2. Eleven inner letters

**Lemma.** If $X_t=\langle\bar t\rangle\times A_{11}$,
then $\bar t$ times a double occurs in the image
of $H_t\cap t^G$. No lift is required.

Apply the proof of case 3 of
[DihedralAxes §§2–7](../../HighRank/standard/DihedralAxes.md).
We check all changes from ten to eleven. Suppose the
claim fails. Pure alternating involutions are excluded
by the derived centralizer calculation. Isolation
[III.1](../../RankTwo/01-isolation.tex) therefore gives
a shifted full flip, meaning four transpositions.
Every such shifted full flip occurs, by conjugacy and
odd lifting.

Take $E=\langle t\rangle\times V_1\times V_2$ on two
independent regular fours. There are exactly ten red
vectors as there, meaning the elements conjugate to $t$.
The spare three letters permit parity correction, so
the stabilizer of $t$ has order $72$. The centralizer
of $E$ is $E\times O(C_G(E))$ because $E$ is central in
it and its quotient by $E$ has odd order. The spare
rotations are included in this odd order. In particular
the parameter $b$ of that proof is still zero and
$|H_t|_2=256$. At any red vector the rank-four alternating
projection has the three possible orbit types of
Eleven §2. An orbit of eight consumes three ranks
with no parity-allowed extra rank. Otherwise one
has two regular fours, a regular four and even flips
on three pairs, or even flips on five pairs. The actions
on the rank-four groups have orders $72,36,120$
respectively. The extra fixed point changes none of
them, and none fixes a nonzero vector. This gives
the move of $t$ and the full six-label group in
DihedralAxes §2.

In §3 there, correct parity of the two internal
transpositions by the **same** spare transposition.
This produces the commuting lifts required before
adjusting in the three planes. The Sylow group $R$
and its three pairs in (1) there are unchanged.
In §4 the replacements of one or two planes require
the spare pair by dimension and parity and leave a
single fixed letter, so the same stabilizer orders
$36,120$ contradict $72$. Sections 5–6 are intrinsic
in $R$, its normalizer and the matching of the two
four-sets, which fixes all three spare letters.
Finally in §7 the matching exchanging the two
four-sets at a triple partition must act trivially
on the three spare letters. Its action has order
dividing two and a spare transposition would have
odd sign. Thus the product in (4) there still has
pure alternating image and is excluded. All the
remaining transfer coefficients depend only on
$|H_t|_2$ and the indicated 2-group normalizer.
This gives the same nonzero transfer contradiction,
proving the lemma and finishing AS.

## 3. Assembly for actual standard components

Use the exact definition of standardness in
[Guide §1](../../HighRank/standard/Guide.md). For an
actual standard component $L$ with $L/Z(L)=A_m$,
$m\ge7$, let $C=C_G(L)$.

* If $r_2(C)\ge2$, then $G=A_{m+4}$, $C=A_4$
  and $L=A_m$ on the complementary letters. For
  $m\ge8$ this is
  [Covers §§2–3](../../HighRank/standard/Covers.md),
  [Alternating §§1–6](../../HighRank/standard/Alternating.md)
  and [Overgroup](../../HighRank/standard/Overgroup.md).
  At seven use
  [QuaternionFour](../../HighRank/standard/QuaternionFour.md)
  to exclude even center and
  [Seven](../../HighRank/standard/Seven.md) including
  [ShortOvergroup](../../HighRank/standard/ShortOvergroup.md)
  for odd center.
* If $r_2(C)=1$, take any involution $t\in C$.
  Standardness gives $H_t\le N_G(L)$. The image
  $M$ of $L$ in $X_t$ has centralizer of rank one
  since $L\cap B_t$ is the odd part of $Z(L)$,
  $[B_t,L]=1$ by perfect central displacement and
  that centralizer is the image of $C_C(t)$ by the
  same argument. Precisely, a 2-subgroup downstairs
  lifts isomorphically on a Sylow group of its preimage.
  At seven [SQ7](SevenQuotient.md) excludes this case.
  For $m\ge8$ the nontrivial center case is exactly
  [DQ](DoubleQuotient.md). The simple case is AS
  under the additional hypotheses of §1.

For degrees five and six use the projective-line
identifications in [III.15](../../RankTwo/15-indices.tex)
and the corresponding inputs of [T12](../T12/PROJECT.md).
In particular this assignment does not apply AS to
the exceptional automorphisms of $A_6$.

## 4. Output and bounds

The larger-rank answer uses tag $1$, index $m+4$.
In the paired group construction of Alternating §§5–6
the projection to the given table is an isomorphism
after the exhaustion step. Its inverse followed by
the permutation coordinate yields the required list.
Equivalently enumerate the even permutations on
$m+4$ letters with identity first, then the bijections
from the original table, retaining the first preserving
every product for composition $(uv)(x)=u(v(x))$.
Existence follows from the displayed group isomorphism,
including Seven §§6–7 for degree eleven. This latter
procedure also avoids any choice of convention on
right actions. The equality $n=|G|=(m+4)!/2$ gives
$m+4\le n$, and the search uses at most $n!$ bijections.
The output format is the
[fixed specification](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L472).
The other two outputs are the signed witnesses of DQ §7.

All remaining steps use the subgroup, normalizer and
transport bounds in the cited proofs. In §2 here the
additional permutation degree is eleven and the
three-pair group has order $256$. There is no
classification induction over arbitrary simple groups
in these applications. The proofs are uniform in
$I\Sigma_1$ with the hypotheses retained above.
