# B1. Reduction to a family of ordinary maximals and at most one pair

This is a conditional exclusion in first-order \(I\Sigma_1\).
It assembles the two character arguments and the local calculations.
The [reciprocal pair theorem](kappa-pair.md) and
[prime fixed subgroup lemma, §3](prime-core.md) supply the
local inputs of Section 1 without assuming the odd-order theorem.

## 1. Precise local input

Let \(G\) be a finite nonabelian simple group of odd order, all
of whose proper subgroups are solvable. Use the lists
\(\mathcal D_r\) of [the noncovering theorem](odd-order.md),
consisting of the Sylow \(r\)-subgroups of \(G\) and their
nontrivial intersections of largest order among distinct pairs
at that prime.

Use the family \(\mathcal I\) of all
[ordinary maximal subgroups](ordinary.md). Explicitly, for a
maximal \(M\) write \(\sigma(M)\) for the primes \(p\) at
which the normalizer of a Sylow \(p\)-subgroup of \(M\) in
\(G\) lies in \(M\). Write \(K_M=O_{\sigma(M)}(M)\).
Membership in \(\mathcal I\) means every cyclic Sylow subgroup
at a prime outside \(\sigma(M)\) acts freely on \(K_M^\#\).
Equivalently \(\kappa(M)=\varnothing\). For any such maximal,
\(K_M\) is the product of its normal Sylow subgroups, and
every external Sylow subgroup is abelian of rank at most two
by [the ordinary argument, §1](ordinary.md).

Allow either no pair, or a single pair of maximal subgroups
\(S,T\) outside \(\mathcal I\) with
\[
                S=X\rtimes(U\rtimes B),\qquad
                T=Y\rtimes(V\rtimes A).
\]
Require the following when the pair is present.

1. \(A,B\) are nontrivial cyclic subgroups. \(X,Y\) are
   nilpotent normal Hall subgroups of \(S,T\), respectively.
2. For every \(1\ne b\in B\), \(C_X(b)=A\le S''\) and
   \(C_U(b)=1\). Reciprocally for every \(1\ne a\in A\),
   \(C_Y(a)=B\le T''\) and \(C_V(a)=1\).
3. The inner complements \(U,V\) are nilpotent and their
   induced automorphism groups on \(X,Y\) are abelian.
   Each nontrivial inner complement acts nontrivially.
   Either or both may be trivial.

Call a maximal subgroup allowed if it belongs to \(\mathcal I\)
or is a conjugate of a member of the pair. Require two tests.

* For each \(D\in\mathcal D_r\) some allowed maximal contains
  \(N_G(D)\).
* In the paired case, for each nontrivial Sylow subgroup of
  \(U\) or \(V\), some allowed maximal contains its normalizer
  in \(G\). This second test is used only when the corresponding
  inner complement is the full diagonal group on three lines
  in [the ordered-pair proof, §2](ordered-pair.md).

Both tests hold in particular when all maximal subgroups are
allowed.

**Theorem.** These data cannot occur.

## 2. A nontrivial inner complement forces a large center

Suppose \(U\ne1\). Write \(D=U/C_U(X)\) and \(q=|B|\).
The nontrivial abelian group \(D\) admits the free action of
\(B\) on \(D^\#\) by the commutator bijection. Some Sylow
factor \(H=X_r\) has a nontrivial \(D\)-action on
\(H/(H'H^r)\), by fixed-point lifting and the maximal subgroup
argument of [the nilpotent-core proof, §2](core-reduction.md).
Consider the lower \(r\)-central series
\[
            H_1=H,\qquad H_{j+1}=H_j^r[H_j,H],\qquad
                      M_j=H_j/H_{j+1}.
\]
It terminates since for a nontrivial term \(H_j\) the commutator
subgroup \([H_j,H]\) is strictly smaller by nilpotence, leaving
a nontrivial abelian \(r\)-quotient before reducing modulo \(r\).

For each \(b\in B^\#\), the fixed space on a layer \(M_j\)
is the image of \(A\cap H_j\), by coprime fixed-point lifting.
In particular it is the same space for all those \(b\) and has
dimension at most one. Split the commuting operators of \(D\)
over a finite splitting field. For every \(b\ne1\) we have
\([D,b]=D\), so each nontrivial weight has orbit length \(q\)
under \(B\). On one such orbit, a generator of \(B\) fixes a
space of dimension equal to the weight multiplicity. A proper
nontrivial subgroup of \(B\) would fix a strictly larger space
by its several orbits on these weights. Since \(M_1\) has
nontrivial weights, \(q\) is prime. Moreover \(r\mid |A|\).
In every layer with nontrivial weights they form a single
\(B\)-orbit of \(q\) distinct lines with multiplicity one.
Call this the moving summand of that layer. It is irreducible
for \(D\rtimes B\) by the weight projections and transitivity.

**Claim.** All nontrivial weights on all layers belong to the
same orbit as on \(M_1\).

Indeed suppose \(M_{j+1}\) has a moving summand. If \(M_j\) does
as well, the \(r\)-power map \(M_j\to M_{j+1}\) is nonzero on
its fixed line for \(B\). To see this, \(A_j=A\cap H_j\)
is cyclic and both \([A_j:A_{j+1}]\) and
\([A_{j+1}:A_{j+2}]\) equal \(r\). Therefore \(A_j^r=A_{j+1}\).
The power map is an equivariant homomorphism, since modulo
\(H_{j+2}\) the commutators of \(H_j\) are central of exponent
dividing \(r\), and \(r\) is odd. The fixed line is in the
moving summand, so its image identifies the two irreducible
moving summands. If \(M_j\) has trivial \(D\)-action, then
powers supply only trivial weights. The rest of \(M_{j+1}\)
comes from commutation
\[
                            M_j\times M_1\to M_{j+1}.
\]
This is biadditive since \([H_j,H]\) is central modulo
\(H_{j+2}\) and killed by \(r\) there. The only nontrivial
weights it can supply are those on \(M_1\). This proves the
claim by induction.

No two nontrivial weights on these layers are inverse, since
one orbit under the odd group \(B\) cannot contain both a
nontrivial odd-order weight and its inverse. The same restriction
holds on every \(U\)-invariant elementary abelian section
of \(H\), by intersecting with the series and taking the images
of the intersections. Each successive section so obtained is
a subquotient of a layer \(M_j\).

Put \(P=[H,U]\). It is normal in \(H\), and \(H=P C_H(U)\)
by fixed-point lifting. Hence \(P=[P,U]\), since \(C_H(U)\)
normalizes \([P,U]\). Thus \(P/P'\) has no \(U\)-fixed points
by averaging over \(U\). The same holds for each lower central
quotient \(\gamma_i(P)/\gamma_{i+1}(P)\). In fact, modulo
\(r\)-th powers each next quotient is generated by the
commutator map from the preceding quotient and \(P/P'\),
also reduced modulo \(r\). This follows by centrality of the
values modulo \(\gamma_{i+2}(P)\), which makes the map additive
in each variable. The source weights on both factors are
nontrivial by induction, and no pair is inverse. Thus no
trivial weight occurs in the image. For an abelian \(r\)-group
\(L\) this conclusion modulo \(rL\) implies \([L,U]=L\),
by the maximal subgroup test, and \(C_L(U)=1\) by averaging.
This proves the induction and hence \(C_P(U)=1\).

The nontrivial normal subgroup \(P\) of \(H\) meets \(Z(H)\)
nontrivially, by considering the last nontrivial term of iterated
commutation with \(H\). In \(P\cap Z(H)\) the subgroup killed by
\(r\) is \(U\rtimes B\)-invariant, with only nontrivial weights.
Therefore
\[
                            \operatorname{rank} Z(X_r)\ge q\ge3.    \tag{1}
\]

## 3. Consequences for intersections

Every Sylow factor \(X_r\) of \(X\) is Sylow in \(G\) and has
normalizer \(S\), by maximality and normalizer growth. Likewise
for \(Y,T\). No member of \(\mathcal I\) has \(r\) in its
normal Hall core when \(r\mid |X|\). Otherwise its corresponding
Sylow subgroup would have that member as normalizer, forcing it
to be conjugate to \(S\). The same exclusion applies to \(Y\).

With \(U\ne1\), choose \(r\) as in (1). Distinct Sylow
\(r\)-subgroups intersect trivially. For a largest nontrivial
intersection \(J\) of two distinct such Sylows, the allowed
maximal over \(N_G(J)\) must contain the normalizer of \(J\)
in each Sylow, and hence their centers of rank at least three.
Members of \(\mathcal I\) have abelian Sylow subgroups of rank
at most two at \(r\), and \(T\) has cyclic Sylow subgroups there
since \(r\mid |A|\). A conjugate of \(S\) has a unique global
Sylow at \(r\). Both normalizers in the two Sylows strictly
contain \(J\), so the unique Sylow must equal both of them
by the choice of largest intersection. This is impossible.

Consequently \(X_r\) is normal in every proper overgroup,
by the argument in [the core reduction, §3](core-reduction.md)
with the central plane from (1). The group
\[
                       F=X\times C_U(X)
\]
is nilpotent normal in \(S\) and \(F^\#\) has trivial
intersections outside \(S\). Indeed an order-\(r\) element in
an intersection with \(F^z\) belongs to \(X_r\cap X_r^z\).
For any other prime order the centralizer contains \(X_r\)
and \(X_r^z\), forcing equality by the overgroup assertion.
All these conclusions apply reciprocally when \(V\ne1\).

## 4. At least one trivial inner complement

First let \(V=1,\ U\ne1\). We have \(q=|B|\) prime by
Section 2 and \(B\le T''\le Y'\). Write \(n=|A|\).
The normalizer of \(B\) inside \(S\) is \(W=AB\), since the
quotient \(B\) forces a normalizer to centralize \(B\), and
the only fixed points on \(XU\) are \(A\) by projection to
\(U\). The hypotheses in [the centralizer-packet argument](centralizer-packets.md)
therefore hold by trivial intersections of \(X\) from Section 3
above.

If \(n\nmid q^2-1\), Section 3 of that argument gives trivial
intersections for \(Y^\#\) outside \(T\). The required rank
condition there holds since the \(q\)-part of \(S\) is just
\(q\), and a member of \(\mathcal I\) cannot have \(q\) in its
core. The conjugate unions of \(F^\#,Y^\#\) are disjoint.
Indeed a common prime-order element could not have order \(q\),
and would centralize a conjugate of the noncyclic Sylow
\(Y_q\) by nilpotence. Its centralizer would lie in a conjugate
of \(S\) by trivial intersections of \(F\), impossible.
The [one-inner-complement theorem](one-inner.md) now applies.
If \(n\mid q^2-1\), Section 4 of the packet argument gives
the same contradiction without requiring trivial intersections
of \(Y\). This excludes both orientations of this case.

Next let \(U=V=1\), and put \(n=|A|,\ m=|B|\). Then
\(A\le X'\) and \(B\le Y'\). Interchange the groups if necessary
so the smallest prime \(r\) dividing \(nm\) divides \(n\).
The orders \(m,n\) are coprime. All primes of \(m\) exceed \(r\),
whereas odd primes dividing \(r^2-1\) are smaller than \(r\).
Hence \(m\nmid r^2-1\). Apply the rank argument in Section 3
of [the centralizer packets](centralizer-packets.md) on the
\(S\)-side with \(X_r\), using the rank condition on
\(\mathcal I\) and the cyclic Sylow at \(r\) in \(T\).
This part of the argument uses neither its Sylow assumption on
centralizers nor the intersection condition for \(W_0\).
It gives trivial intersections of \(X^\#\) outside \(S\).

The group \(S=X\rtimes B\) has \(N_S(B_1)=AB\) for every
\(1\ne B_1\le B\) by the same projection argument as above.
Thus \(W_0=A^\#B^\#\) has trivial intersections outside \(AB\),
and the packet hypotheses hold on the \(T\)-side at every
\(q\mid m\). The retained packets in (3) of the packet proof
miss all conjugates of \(X^\#\) by the presence of a prime
of \(m\), and miss all conjugates of \(W_0\) as proved there.
The unions of the conjugates of \(X^\#,W_0\) are also disjoint
by element orders. Their combined density with those packets
is at least
\[
 \frac{1-1/|X|}{m}+\frac{(m-1)(n-1)}{mn}
      +\frac{1-1/\prod_{q\mid m}|Y_q|}{n}
       =1+\frac{1-n/|X|-m/\prod_{q\mid m}|Y_q|}{mn},
\]
with products over the primes of \(m\). This exceeds 1,
since \(A\le X'\) gives \(|X|\ge3n\), and \(B\le Y'\)
gives \(\prod_{q\mid m}|Y_q|\ge3m\) by nilpotence. This
contradiction handles the case with both inner complements
trivial.

## 5. Two nontrivial inner complements

Now suppose \(U,V\ne1\). Sections 2–3 give distinct primes
\(n=p,\ m=q\) for the orders of \(A,B\), and trivial intersections
for \(F^\#,K^\#\) with \(K=Y\times C_V(Y)\). Orient so that
\(p>q\). Their conjugate unions are disjoint, since a common
prime-order element could have neither order \(p\) nor \(q\)
and its centralizer would contain the noncyclic Sylow at \(q\)
while lying in a conjugate of \(S\).

Section 2 of [the core reduction](core-reduction.md) splits
off the elementary moving modules. Its \(F,K\) after regrouping
are exactly the \(F,K\) above. Thus Section 3 there, which
used a split Frobenius normalizer test, is already supplied by
the preceding paragraphs. Sections 4–5 there apply without
any additional normalizer tests and give the elementary pair
of [the ordered-pair theorem](ordered-pair.md). We now use its
notation \(P,Q,U,V,A,B\) after regrouping. By Section 2 of
that proof the inner groups \(U,V\) are cyclic except possibly
for the full split group \(U=C_a^2\) where \(q=3\) and
\(a=(p-1)/2\). In this latter case \(C_U(P)=1\), so the
regrouping from the original decomposition added no factors
to \(U\) and the second normalizer test of Section 1 applies
to its Sylow subgroups.

Consider a noncyclic global Sylow \(R\) with \(N_G(R)\le S\)
or \(N_G(R)\le T\), allowing conjugation first. For \(R=P\)
or \(R=Q\) the centralizer of any nonidentity member of \(R\)
lies in the indicated maximal by trivial intersections.
At any other prime the only possibility is the split group,
with \(R\) conjugate in \(S\) to the Sylow subgroup of \(U\)
at that prime. This is impossible by the
[split diagonal packet theorem](split-packets.md).
Thus the additional local assertion needed for the Type I
supporting proof holds for both members of the pair.

## 6. Closing the conditional proof

In the case of Section 5, or with no pair at all, the first
test places every global Sylow normalizer in an ordinary
maximal or a conjugate of a member of the pair. In the latter
case, Section 5 gives containment of the centralizers of all
nonidentity elements of that Sylow subgroup whenever the
Sylow subgroup is noncyclic. Thus
[the ordinary theorem](ordinary.md) makes every member of
\(\mathcal I\) split Frobenius.

Without a pair, the first test now contradicts
[the noncovering theorem](odd-order.md). With the elementary
pair of Section 5, if every maximal is allowed, each nontrivial
elementary abelian normalizer lies in an allowed maximal by
simplicity. This is the case supplied by
[the reciprocal pair theorem](kappa-pair.md). For the more
general test restricted to \(\mathcal D_r\), the same conclusion
follows by [the maximal-intersection theorem](../B4/MaximalIntersections.md).
The [ordered-pair contradiction](ordered-pair.md) completes
the proof. \(\square\)

## 7. Arithmetic cost and comparison

Section 2 uses fewer than \(|G|\) strictly descending terms,
each formed by commutation, powers and generated subgroup
closure in the original group table. The module operations
are on quotients of its subgroups, with finite splitting fields
as in [the core reduction](core-reduction.md). The common
orbit property can be verified in order of the layers by a
computation trace recording the weight list and the power
or commutator images. The subsequent induction records the
same finite tests on the lower central quotients of \(P\).
These are existential trace inductions in \(I\Sigma_1\).
The packet and ordinary character calculations have their
finite costs given in the linked proofs.

In the pinned development the pair data in Section 1 follow
from compatible instances of
[TheWitnessedPConfiguration](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/TheWitnessedPConfiguration.lean),
using \(S'=XU,\ T'=YV\). The argument that \(U'\) centralizes
\(X\) and a nontrivial \(U\) acts nontrivially is detailed in
[the nilpotent-core comparison, §6](core-reduction.md), and
works equally when the outer group is composite. No extra
II–V alternative from
[LocalTypesIIThroughV](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/LocalTypesIIThroughV.lean)
is required in the pair.

For the family \(\mathcal I\), the proofs of
[rank-three uniqueness](rank-three.md),
[normal Hall subgroups](sigma-core.md),
[length one](length-one.md),
[plane action](plane-action.md),
[plane centralizers](../B4/Planes.md) and
[the ordinary theorem](ordinary.md) derive all the properties
used here from the definition. For the remaining maximals the
[reciprocal pair theorem](kappa-pair.md) and
[prime fixed subgroup lemma](prime-core.md) give the stated
semidirect products. Thus all maximal subgroups are allowed
and both normalizer tests follow by simplicity.

## 8. Exact finite checks

Run **node configuration-check.mjs** in this directory for the
[recorded results](configuration-results.txt). The tests use
only integer arithmetic and include the following.

* 6,721 coprime \(q,n\) pairs, 135,558 exterior weight pairs,
  7,826,000 correction norms, 1,956,500 linear arrays and
  126,175 orientation and congruence tests.
* Five semidirect products of exponent-\(q\) Heisenberg groups
  by cyclic groups of order 3 or 9. The local signed irreducible
  on each is tested by every class-sum multiplication equation
  using integral cyclotomic coefficients. The signed degrees
  are \(-5,7,-11,-17,19\), so both signs and the composite
  outer case are represented.
* The unitriangular group of order \(7^6\) with an order-three
  automorphism having noncentral fixed subgroup of order seven.
  The fixed elements and center are enumerated independently.
* A nonabelian group of order \(11^8\) with two moving lower
  11-central layers. Its abelian normal subgroup of index
  \(11^2\) is enumerated for the powers and fixed line. The
  order-25 diagonal group is checked for the absence of inverse
  weights in Section 2.

These are checks of local mechanisms and the numerical comparisons.
They neither construct the proposed ambient simple group nor
replace the universal proof.
