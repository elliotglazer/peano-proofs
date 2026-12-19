# Elimination of the alternating active component

Use all hypotheses of [Cross](Cross.md), and suppose $Z(K_i)$
has odd order. We prove that **no active component of $X$ has
alternating simple quotient**. The last step uses the actual
centralizers on both sides of the crossing. The local permutation
constraints by themselves admit examples.

Fix an active component $L$, with $S=L/Z(L)$ alternating. The
actions, the odd element $y$ and the subgroups below are those
in [Cross §§4–6](Cross.md#4-locating-a-nontrivial-odd-element).
Take a four $V\le U$ through $u$. Every member of $V^\#$
acts nontrivially on $L$. By Cross (4) its faithful action on
$S$ has the nontrivial odd intersection described in
[Alternating, Theorem A](../balance/Alternating.md#1-the-full-intersection).
In particular all the letters except a common fixed triple
fall into regular four-orbits.

If there is more than one active component, the relation
$[C_L(f),V]\le O(C_L(f))$ of Cross §5 contradicts
[Alternating §3, assertion 2](../balance/Alternating.md#3-the-local-normality-version-and-the-obstruction-on-two-components).
Hence just $L$ is active. In particular $U,t,b$ normalize $L$.
The kernel on $U$ has odd order since every involution of $U$
acts nontrivially. The image of $C_U(u)$ is normalized by
the image of $C_L(u)$ by Cross §4. For each involution in
the image of $C_U(u)$, take an involution lift in $C_U(u)$
and use Cross (2) and Alternating §2. Thus assertion 1 of
Alternating §3 applies to the image of $C_U(u)$, giving
$S=A_7$.

## 1. Removal of the central cover

Take $g\in V-\langle u\rangle$. Both $u,g$ act on $S$ by
inner automorphisms, and hence on $L$ by conjugation with
arbitrary lifts $P,Q$ of their induced double transpositions.
This follows since an automorphism of $L$ inducing the identity
on $S$ is the identity on the perfect $L$. Now $P\in C_L(u)$,
and $[P,g]=[P,Q]$ belongs to $C_U(u)$ by normality of
$C_U(u)$ in $C_X(u)$. It also lies in $Z(L)$ since the two
permutations commute. The latter group is a 2-group. A nonidentity
intersection would give an involution of $U$ acting trivially
on $L$. Thus $[P,Q]=1$.

By [the commuting-lift calculation](../balance/Alternating.md#a-stronger-consequence-when-the-lifts-commute)
we have $Z(L)=1$. In brief a transvection on the regular four
gives an involution lift of a double transposition. In any
quotient retaining just a central kernel of order two, all
lifts of all double transpositions then have order two. The
two generating reflections of a dihedral Sylow subgroup of
$A_7$ therefore lift with the product of order four. The full
Sylow splits off the central kernel, contradicting transfer
from the perfect group. In particular from now on an equality
of elements of $L$ may be checked in its faithful permutation
representation.

## 2. The two possible actions of $b$

Use a star for the induced permutation on the seven letters.
The group $U^*$ centralizes the three-cycle $y^*$. Every
involution of $U^*$ lifts to one of $U$, so is a double
transposition on the other four letters by the odd-core test
in Alternating §1. The four $V^*$ acts regularly on those
letters. Thus $V^*\le U^*\le A_4\times A_3$ as in
[Alternating §4](../balance/Alternating.md#4-tight-embedding-and-extra-involutions-in-a-single-almost-simple-group).
For this inclusion only the involution test and commutation
with $y^*$ are used. In particular every 2-element of $U^*$
belongs to $V^*$.

Write $u^*=AB$ with $A,B$ disjoint transpositions on the four
letters. The 2-element $x$ provided by Cross has $x^*$ in the
four, and $t^*$ acts nontrivially on it by $t^x=tu$. Hence
$t^*$ acts by a transposition on these four letters since all
double transpositions centralize the regular four. It commutes
with $u^*$. Also both $t^*,b^*$ invert $y^*$ and commute, so
on the last three letters both are the same transposition $C$.
Interchanging $A,B$ if needed gives
$$
             u^*=AB,\qquad t^*=AC,\qquad
             b^*=C\ \text{or}\ ABC.                    \tag{1}
$$
For the last assertion use the centralizer of a regular four
on four letters, which is the four itself, and commutation
with the transposition $A$.

**The case $b^*=C$.** Use the element $r$ of Cross §6. If it
normalizes $L$, then $r^*$ centralizes $C$ and conjugates $AB$
to $BC$. This is impossible since $AB$ fixes the two letters
of $C$ pointwise while $BC$ exchanges them. If it moves $L$,
Cross (11) gives $[b,C_L(t)]=1$. A double transposition exchanging
the two pairs $A,C$ of $AC$ lies in $C_L(t)$ and conjugates
$C$ to $A$. This is again impossible.

**The case $b^*=ABC$.** Choose $g\in V-\langle u\rangle$ and
let $h\in L$ be the permutation flipping one of the two pairs
of $g^*$ and multiplying by $C$ on the last three letters.
It is even, centralizes $g^*$, and conjugates $u^*$ to
$u^*g^*$. It commutes with $C$. Thus $h\in C_L(g)$ and
$$
                 [u,h]=[b,h]\ne1                       \tag{2}
$$
is the double transposition $g^*$ inside $L$. Here (2) is
an equality inside $L$ because $u,b$ normalize $L$ and its
centre is trivial. It does not identify the element $g$ of
$U$ with its permutation on $L$.

The first commutator belongs to $U$ since $u\in C_U(g)$ and
$C_U(g)\triangleleft C_X(g)$. The second belongs to $B_j$,
the image of $C_{K_j}(a)$, by Cross (9) and $b\in B_j$.
This contradicts the odd intersection in Cross (10), proving
the claim.

The computations in the last two cases concern only seven
letters. No table lookup, enumeration of central extensions
or assumption on a Schur multiplier enters the proof.
