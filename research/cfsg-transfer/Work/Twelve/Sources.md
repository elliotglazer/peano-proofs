# Scope and comparison with published results

## The exact published characterization

Michael Aschbacher, [*A 2-local characterization of $M_{12}$*](https://doi.org/10.1215/ijm/1258488136),
*Illinois Journal of Mathematics* **47** (2003), nos. 1–2, 31–47.
I compared the journal text of
[Theorem 1, p. 31](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-47/issue-1-2/A-2-local-characterization-of-M_12/10.1215/ijm/1258488136.pdf#page=1),
[§4, pp. 38–40](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-47/issue-1-2/A-2-local-characterization-of-M_12/10.1215/ijm/1258488136.pdf#page=8)
and [Lemma 5.5, p. 44](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-47/issue-1-2/A-2-local-characterization-of-M_12/10.1215/ijm/1258488136.pdf#page=14).
The following is an ordinary mathematical check independent of
the proof obligation in [Exclusion](Exclusion.md). The local
case divisions and count using unlike involutions in that paper
suggested looking at the two involution classes. Our proof uses
a further count on equal classes and avoids identifying the group.

Under [T19 (66)](../T19/13-neighbor.md#L102-L111), the $H$
of the published theorem is $C=C_G(z)$, and the $Q$ there is
$O_2(C)$. Its hypotheses are met.

* $Q$ is extraspecial of order $32$.
* The quotient $C/Q$ acts as $S_3$ on $A/Z$. For
  $X\in\operatorname{Syl}_3(C)$ the action on this binary
  plane fixes no nonzero vector. The equivariant duality in
  [Exclusion §2](Exclusion.md#2-involutions-in-the-two-local-groups)
  gives the same on $Q/A$. A fixed element of $Q$ must
  therefore be in $A$ and then in $Z$, which is fixed
  pointwise. Thus $C_Q(X)=Z$.
* The involution $z$ has a distinct conjugate in $V\le Q$,
  by the action of $M$. This is the failure of weak closure
  required in that theorem.

The theorem gives three alternatives. The normal eight with
linear quotient contradicts simplicity. For either alternating
group of degree eight or nine the two disjoint four-letter
sets give a product of the two fours of double transpositions,
an elementary abelian group of order 16. This contradicts the
rank three in (66), which follows directly from the square
function in $N/V$. Indeed any subspace on which the square
vanishes has dimension at most one since every nonzero member
has odd weight. So a rank-three elementary group in $N$
contains $V$, and a rank-four one in $T$ would have to
centralize $V$ by its intersection with $N$, forcing it
inside $N$. The distinction in Theorem 1 according to
normality of the quaternion subgroups is unnecessary here.

For the remaining $M_{12}$ alternative, Lemma 5.5(2) gives
a whole involution centralizer $C_2\times S_5$, of order
$240$. Its 2-core is just the central $C_2$. In fact a
normal 2-group of $S_5$ has equal-size orbits dividing five,
so acts trivially. Thus this centralizer fails characteristic
two. Under the full T19 hypotheses even its order alone
suffices. In a characteristic two centralizer of order
$240$ a five-element would act nontrivially on the 2-core.
This core has order at most $16$ and contains the fixed
central involution. Its fixed subgroup under the five-element
would have order a power of two at least $2$, congruent to
the core order modulo five. The four possibilities
$2,4,8,16$ are distinct modulo five, forcing pointwise
centralization, a contradiction.

## Other small parameters

* The projective group $L_3(4)$ contains the matrices
  $1+aE_{12}+bE_{13}$ for $a,b\in\mathbf F_4$. They add
  as a binary four-space, and no two become equal modulo
  scalars. Thus it fails the same rank test as the alternating
  groups, irrespective of the matching Sylow order.
  See the [ATLAS order entry](https://brauer.maths.qmul.ac.uk/Atlas/v3/lin/L34/).
* The [ATLAS entry for $G_2(2)'$](https://brauer.maths.qmul.ac.uk/Atlas/v3/group/G22/)
  identifies the simple group with $U_3(3)$, of order
  $6048=2^5\cdot3^3\cdot7$. Its Sylow order is too small
  for either exit. The full $G_2(2)$ has this proper normal
  subgroup of index two.
* The [ATLAS entry for $M_{22}$](https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/M22/)
  has 2-part $128$. The $128$ case of T19 has $|Q|=64$
  and $Q'=A$ of order eight, so does not meet the first
  hypothesis of the published Theorem 1. The
  [separate proof in T19](../T19/13-neighbor.md#L87-L100)
  excludes that case by its exact commutator and fusion data,
  without identifying a completion. It uses no exclusion
  from a centralizer order alone. In particular the existence
  of an elementary 16 would be consistent with (65).

The ATLAS entries are comparisons only. Neither the published
characterization nor any list of possible simple groups is a
premise of [Exclusion](Exclusion.md).

## Arithmetic

The [Part V bounded-centralizer argument](../../Double/01-transfer.tex#L121-L184)
would apply to the ordinary comparison on **simple** tables
with all the T19 marks and characteristic two tests. These
are finite subgroup and action tests. The bound on the full
centralizer would be $b=192$, giving order bound $(192^2)!$.
For an exclusion the output test is constantly false and
unchanged by relabelling. One must include simplicity for
that route, to discard the normal-eight alternative, and
characteristic two for the whole second centralizer. The
[internal pair-count proof](Exclusion.md#5-counting-products)
already works by elementary list operations without a
bounded-centralizer transfer or an ordinary classification
input.
