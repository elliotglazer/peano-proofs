# Comparing normalizations and prescribed lifts

Working mathematics, 18 December 2026 UTC. First assembly D0, SHA-256 `839a8908ac36723dcc8e23fe04173bbc98fc259847b0660dc5050eb0ffb16f22`. These are author calculations during the review of §§5, 7 and 9. See also [the determinant review](../../contact/review/jacobian-and-volume.md) and [the proper-pair review](../../bridge/review/README.md).

## A prime missing from the test set

Take $F(T)=T-1/p$ and $x$ integral at $p$. The monic polynomial gives $-\log|F(x)|_p=-\log p$. Thus outside $S$ in (5.1) the nonnegativity of the local potential cannot be asserted for monic $F$, even with no contact. Clearing denominators *in the potential* (one reading of D0, v:ed:switch) would work, if the degree factor is unchanged and all coefficient errors of the scaled polynomials are re-estimated.

Here is the more local correction. Keep each monic polynomial. For finite $p$ and integral $x$, divide by any coefficient of largest norm $C$. Coefficients are now integral with at least one unit. Because of monicity $C\ge1$. Evaluate the normalized homogeneous polynomial at $(x:1)$. Infinity has value one, and a finite contact occurs exactly when the value reduces to zero. Thus
$$
-\log|F(x)|_p+\log C\ \ge\ \mathbf1_{\rm contact}\log p .
$$
The price of the correction, even for the whole complement of $S$, is at most the sum of the logarithmic heights of all coefficients. The number of coefficients is in $M$ and their heights are all $o_M(H)$. A maximum is attained at an old index. This gives $o_M(H)$ in total.

This correction comes before interpolation. The induction on the number of generators still starts with precisely the same inequality and error class. In the higher dimensional passage the extra-prime repair still needs the factor $\gamma$ and the extra $u'$ slots, independently of this correction.

## The diagonal is too small

If two modifications are copies of the same blow-up at a smooth point of a surface, simultaneous pairs of lifts over that point range over $\mathbb P^1\times\mathbb P^1$. The closure of the graph from their common inverse open contains only the diagonal in that fibre. Using that graph for *prescribed* lifts in D0 §9 is invalid, even though it suffices for a pair arising from a single point of the graph.

Take the whole fibre product with reduced structure. For two given lifts over different fields, pass first to a common extension. Their pair gives a point of this reduced projective scheme by the universal property and the fact that the field is reduced. Each pullback presentation still generates and the two pulled-back bundles agree. The proof of the frame comparison needs principal covers of projective pieces, the unit-ideal identities for both generating lists, and the bounded transition units. None of these use integrality of the source. Alternatively apply the comparison on each of the finitely many reduced irreducible components and take the largest constant. The same comparison is local with constants one at all but finitely many rational primes.

## A projective support test on a proper variety

The search needs only $f^{-1}(U)\simeq U$ for evaluation, with $Y$ projective. Use equations of the inverse image of $D$ on $Y$. They exist by clearing local homogeneous coordinates or by taking homogeneous equations of the closed support, using the ideal argument of §7. Equality of supports, without equality of schemes, gives the two power identities in v:ge:support. After omitting coefficient or denominator primes all the evaluations on the bounded chart are integral and each inverted element is a unit. Thus reduction commutes with the two set inclusions. This avoids needing a supplied proper integral model of the nonprojective variety in the ordinary corollary.

## The sign of the height and the truncation

If $\omega=s\xi$ is one vector in the fibre of a presented line bundle, its local height contribution differs from $-\log|s|_w$ by a bounded frame error. For $L$ take $s=\omega(v_1,\ldots,v_n)/a_w$ in v:ge:descent. The numerator is global and nonzero, giving the **positive** log of $|a_w|_w$ after summation. For $\mathcal O(D)$ take the canonical section, so $s$ is the local equation of $D$. Away from bad primes this gives the **negative** log of its absolute value. The absolute weight $e_w f_w/[F:\mathbb Q]$ then changes the integer order into that order times $\log q_w/[F:\mathbb Q]$. These two uses of the sign are compatible.

At good primes one has $N\ge N^{(1)}$ term by term. At an omitted finite place the local order can grow, even on $\mathbb P^1$ at a single mark with successive inputs $p^j$. This rules out changing the exclusions for the multiplicity count at uniformly bounded cost. The one-sided lower bound on the other terms comes from regularity of the section, and the truncated weight is bounded by $\log p$ above each fixed $p$. These suffice when subtracting $N$ in the proximity inequality for each fixed $S$. Changing $S$ in the *truncated* theorem, before this subtraction, keeps a common exceptional set.

Over a tower, dividing the term $\operatorname{ord}_w\det G$ by the total degree and multiplying by $\log q_w$ gives the required weight, since $\log q_u=f_{u/w}\log q_w$. For $F=\mathbb Q$, $J=\mathbb Q(\sqrt5)$, the prime $5$ has one extension with $e=2,f=1$. A contact loses $(\log 5)/2$ on extension, exactly paid by $\log|\operatorname{Disc} J|/2$. This is a useful sharp case for both coefficients.
