# Rank-two alternating calls in the embedding argument

## 1. The two domains

Write P for `CFSG/CGT/PushingUpLit/` and use the source paths of
[T13](../T13.md). In P `CGT6K1/Contract` 25–42 the argument
`hK3` of type CC `RankTwoStandardDefs` 51–57 is used twice.

* P `CGT6K1/Rank2` 61–84 specializes to simple $D$, with
  $\mathrm{PSL}_2(4)$ at line 79. T13 §2 supplies exactly the
  two alternatives there, transported to $D$ along the top
  subgroup isomorphism.
* In P `CGT6K1/ContractCore` 72, `CGT6/EmbAltFinal` 12–15
  and `CGT6/EmbCbFinal` 25–36 it passes through
  `CGT6/EmbAltM4` 40–42 to `CGT6/EmbAltK3` 270–317.
  Here $G$ is a finite subgroup of $\operatorname{Aut}(V)$,
  possibly **nonsimple**, with an actual standard nonnormal
  $A=Y\simeq A_m$ of odd degree $m\ge7$, $O(G)=1$ and
  $r_2(C_G(A))\ge2$. These are precisely the hypotheses established
  at 274–316, the last using the marked commuting involutions.
  The required conclusion is
  $X=\langle A^G\rangle\simeq A_{m+4}$.

This accounts also for P `ThmOne/SectionThreeInputs` 23–40,
`HardMathSupport/Foote/Coordinator/Downstream` 16–29,
`LocalAnalysis/AGLEmbeddingD2/LeavesTwoK` 823–836 and
`RankThree/PartOne/S12/FinalRemaining` 1014–1028, all under
`CFSG/`. See [T22](../T22/Pushing.md).

## 2. The permutation test at odd degree

We explain why the changing-group induction of CC `RankTwoAltOpen`
208–243, 292–305 is still unnecessary. For a four $U$ acting
faithfully by automorphisms on $A=A_m$, use the permutation model
in T13 §3. Set
$$
 \Gamma=\langle C_A(a)':a\in U^\#\rangle,\qquad D=[U,\Gamma]
$$
in the semidirect product. These are the operations of CC
`RankTwoSporadicDefs` 14–21. If $U$ has a two-point orbit,
$D$ contains a perfect even group. This is CC `RankTwoAltHypIIShape`
315–476, with the degree alternative $7\le m$. Here is the
finite specialization.

* If there is a regular orbit too, restrict to its union with
  the pair. Choose a basis of $U$ with the second member fixing
  the pair. Up to relabeling this is
  $(01)(23)(45), (24)(35)$.
* Otherwise there are two pairs with distinct kernels by
  faithfulness. There is a common fixed point since the degree is
  odd. On these five letters the model is $(12),(34)$.

The calculations of CC `RankTwoAltHypIILocal` 37–137, 227–294
put the indicated alternating group of degree six or five inside
$D$ on this small set. They take commutators in the three
centralizers, generate $\Gamma$ and then take commutators with
the four. The common-pair triples generate by elementary
permutation multiplication. Only tables of at most $6!$ rows are
needed at this step. Extend permutations on the small set by the
identity. They stay even, and centralizing or taking a commutator
with a member of $U$ is computed on the small set since it is
$U$-invariant. This is `RankTwoAltHypIITransport` 15–121, 130–145.

Suppose $U$ lies in a group $T$ as in CC `AS76bDefs` 19–30
with a tightly embedded witness $W\le AT$, $T\in\mathrm{Syl}_2(W)$,
and $W$ has a normal odd complement. Then $C_A(a)$ normalizes
$W$ for every $a\in U^\#$ by the common involution $a$.
Consequently $D\le W\cap A$. Its elements are computed in $A$
by the same commutators even if $T\cap A\ne1$. The indicated
perfect even subgroup would map trivially to the two-group
quotient of $W$ and lie in its odd kernel. Thus no such $U$
has a two-point orbit.

In particular the condition `HypII` holds uniformly. Indeed a
faithful elementary two-group $T$ of order at least four acting
on $A$ with some odd permutation contains a four through that
permutation. Regular orbits of a four contribute only even
permutations, so a pair occurs, impossible. The resulting
innerness gives precisely $T\le A C_H(A)$ in any ambient $H$.
This is `RankTwoAltHypII` 16–73 and `RankTwoHypIIYCriterion`
108–115, 201–206 on this domain.

## 3. Rank in the simple normal closure

By [A5 §2](A5.md) we have $X=F^*(G)$ simple. Apply
[T09 §3](../T09.md) to CC `AS76bSec3Config` 86–112, 183–185,
`RankTwoAltFiveLocal` 32–54 with `HypII` just proved. This
gives a $g\notin N_G(A)$ and $T\in\mathrm{Syl}_2(C_G(A)^g)$
normalizing $A$. It is elementary abelian of rank at least two
and acts faithfully by the odd intersection condition. Lines
95–102 of `AS76bSec3Config` give exactly the witness $W$
of §2 at $T,A$.

Choose a four $U\le T$. Its orbits on $m$ letters consist of
singletons and regular orbits, with at least one regular orbit.
For $a\in U^\#$,
$$
 C_A(a)\le N_G(C_G(A)^g),\qquad
 [U,C_A(a)]\le A\cap C_G(A)^g .
$$
The first assertion uses the common involution $a$, and the
second also uses that $U$ normalizes $A$. We need just a four in
this intersection, in place of the full `NormPair.le_B` of CC
`RankTwoAltNormal` 159–168, 190–223.

With one regular orbit choose a flip of one of the two pairs of
$a$ on it, corrected by a transposition on singleton letters.
This even permutation centralizes $a$. Its commutator with either
independent $b\in U$ is the double flip on the regular orbit.
Varying $a$ produces the whole four there. With at least two
regular orbits, take two and label their four $a$-pairs so that
$b$ permutes pairs by $(12)(34)$ preserving the endpoint labels.
Permuting the four pairs with endpoint labels preserved gives
an $S_4$ inside $C_A(a)$. Commutators with $b$ give the three
double flips of **pairs** together with the identity, since the
conjugacy class of $(12)(34)$ in $S_4$ consists of the three
double transpositions. Again there is a four. These operations
on the chosen orbits have trivial displacement elsewhere.

As $A\le X$ and $X\triangleleft G$, conjugating back by $g^{-1}$
gives $r_2(C_X(A))\ge2$. Standardness restricts to $X$. Indeed a
normalizer of $C_X(A)$ in $X$ gives even intersection in the
original $G$ and therefore normalizes $A$. The reverse inclusion,
odd intersection outside and noncommutation follow by restriction.

T13 §2 applied to the simple $X$ now gives an isomorphism
$X\to A_{m+4}$. If needed, $KProper$ for $X$ follows by
inclusion into $G$. The original $A$ goes onto the alternating
group on $m$ letters fixing the other four pointwise. Indeed each
nontrivial orbit of $A$ has size at least $m$ by simplicity and
the order bound $(m-1)!<m!/2$. There is exactly one. A centralizing
involution moving any point of it would be fixed-point-free there
by transitivity and would give a partition into pairs. The action
of $A$ on the pairs is trivial by simplicity and the same order
bound, leaving an impossible embedding in the abelian flip group.
Thus the four of $C_X(A)$ acts faithfully on the remaining letters,
which must number at least four. Order now forces the asserted
image.

The normal closure formed within $G$ and the conjugate closure in
the module automorphism table agree by the inclusion on their
generators, as in P `CGT6/EmbAltK3` 322–327. The map just obtained
therefore supplies directly the mark at lines 398–401 for
`EmbAltM4` 27–38. All actions, maps and orbit tests are tabulated
on subgroups of the input automorphism table, with auxiliary
permutation degrees at most $m+4$, and $m!/2\le |G|$.

## 4. Small permutation replay

Run `python -B pairs.py` in this directory using Python 3.
[The check](pairs.py) enumerates the even permutations by inversion
parity, then computes both groups of §2 by closure under right
multiplication. Finiteness ensures closure under inverses as well.
Each row shows the degree, then $(|\Gamma|,|D|,D=A_n)$ for the
specified pair of generators and for the negative test retaining
just the first generator. The observed rows were

    6 (360, 360, True) (12, 1, False)
    5 (60, 60, True) (3, 1, False)

The second test in each degree checks that the commutator output
changes to the trivial group when only a cyclic action is used.
