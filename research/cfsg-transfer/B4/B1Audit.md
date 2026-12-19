# Audit of the odd-order proof and its use in B4

**Scope.** I checked the paper argument for excluding a finite nonabelian
simple group \(G\) of odd order all of whose proper subgroups are
solvable. My review covers the mathematics and the interfaces between
the B1 and B4 papers. I contributed several of the B4 papers in this
chain. The B1 author checked those separately. My checks of the B1
arguments were independent of their author. I found one additional
missing hypothesis at the split diagonal case in the final assembly.
The correction below is now in the B1 file. I found no unresolved
mathematical gap in the reviewed chain.

The result remains a **candidate paper proof**. It uses the finite
group, field and character foundations of the
[v2 arithmetic manuscript](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex).
This review does not verify an MM0 derivation, rebuild Lean or prove
the baseline character theory again. See [Review](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Review.md) §§1–2,
7, 11–14 for earlier reviews and revisions.

## 1. Where solvability enters

Take one such \(G\) throughout. A section \(H/N\) of \(G\) with
\(H<G\) is solvable by hypothesis. A proper quotient of \(G\)
is trivial. Any proper normalizer of a nonidentity subgroup and any
centralizer of a nonidentity element are solvable here. Solvability
of an arbitrary odd-order group of size \(\le |G|\) is **not**
available at this stage.

1. [Normalizer](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Normalizer.md) is a theorem for solvable groups at
   primes at least five. [LocalFusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/LocalFusion.md) applies this,
   the [prime-three proof](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Three.md) or [B2's equivalent proof](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/odd-normalizer.md) for solvable
   groups of odd order, and the elementary
   [transfer calculation](../B2/transfer.md). The targets for the
   normalizer formula are always proper subgroups. Transfer itself
   applies to \(G\). There is no appeal here to recognition of a
   simple group or to an induction hypothesis on the catalogue.
2. [OddPrimeSignalizer §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddPrimeSignalizer.md) adapts the **proof**
   of [OddSpan §§2–7](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddSpan.md) within the list of sections of this
   one \(G\). It does not invoke the stated implication
   \(\mathrm{B1}\Rightarrow\mathrm{OS}\). In each section containing
   the acting elementary abelian \(p^3\), every compatible \(p'\)-group
   is proper. Products which have been shown to be subgroups still
   have \(p'\)-order by the product formula. The list is closed under
   normalizers and quotients, using preimages for the latter. Thus the
   required solvability holds in every induction instance. When the
   values involve two or more primes, one is at least five since
   \(|G|\) is odd. With only one prime the transitivity argument
   already suffices.
3. All fixed-point-free applications in the local proof, including
   the one in the correction below, act on solvable subgroups or
   sections. [Thompson §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/thompson.md) suffices, as does
   [odd-order Lemma 2.2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/odd-order.md) for an odd split
   extension. No general solvability assertion about odd-order groups
   is a prerequisite. Auxiliary linear groups are solvable images
   where solvability is used.
4. The character arguments use ordinary characters also on \(G\).
   They require the baseline finite ordinary character arithmetic
   and, for the packet maps, elementary-subgroup induction
   ([v2 §27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4704-L4785)).
   The latter tests integrality by restriction to groups of the form
   \(C\times P\) with \(C\) cyclic of order prime to the prime of
   the \(p\)-group \(P\). These are nilpotent. Hall conjugacy inside
   the ambient centralizers uses their properness. The character
   list and induction statements are before the odd-order input
   in the manuscript. I did not find a use of B1 in their relevant
   finite-character or Brauer-induction arguments.

## 2. Order of the local deductions

Several introductions and source comparisons link later papers.
The following is the order of the implications I used to check for
cycles.

| Stage | Input actually used and output |
| --- | --- |
| Elementary lemmas | The coprime lifting and Fitting calculations in [core-reduction §§2–3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/core-reduction.md) and the action lemmas in [odd-order §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/odd-order.md) are standalone. They need neither a pair nor the normalizer-cover hypothesis. |
| Rank and Hall subgroups | [rank-three](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/rank-three.md) uses odd-prime completion and local fusion. [sigma-core](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/sigma-core.md) then supplies normal Hall cores, extendable planes and the cyclic centralizer test. Its reference to [length-one](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/length-one.md) in the comparison is a later application. |
| Sylow structure | Length one gives normalizer control of fusion and \(P\le N_G(P)'\) for a global Sylow \(P\). [RankTwoSylow](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/RankTwoSylow.md) and [plane-action](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/plane-action.md) feed into [Planes](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Planes.md). This is where exterior Sylows become abelian of rank at most two and where the exterior plane becomes normal in a chosen complement. |
| Cyclic exterior primes | [CyclicTransfer](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/CyclicTransfer.md) precedes [sigma-separation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/sigma-separation.md), which proves disjointness of the core prime sets for nonconjugate maximals. [ThirdFactor](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/ThirdFactor.md) uses that disjointness. The converse dependence would be circular. |
| Local alternative | [KappaComplement](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/KappaComplement.md) treats \(\kappa\ne\varnothing\) by descent on the exterior plane prime. Its reference to [ordinary](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/ordinary.md) names the complementary case. Neither the ordinary splitting conclusion nor a pre-existing pair is used. |

Two particular points in the last two rows deserve care. A cyclic
external line having fixed points on a core centralizes the same
subgroup there as every nonidentity element of a Hall
\(\kappa\)-subgroup chosen to contain the line.
Indeed KappaComplement §1 rules out even one fixed line on such a
plane by descent, with §2 handling the endpoint inside a narrow
Sylow. Also the counting packet in sigma-separation §4 has a kernel
chosen for one representative of a conjugacy class. Its normality in
that centralizer suffices to count the transported packets. No choice
of a canonical projection or virtual character on these packets is
needed.

## 3. From fixed points to the two maximal subgroups

I checked [kappa-pair](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/kappa-pair.md) with the complement and
Hall subgroup notation there. Its \(K_M\) is a Hall subgroup of the
complement, while the \(K_M\) of [configuration](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/configuration.md)
is the core denoted \(D_M\) in kappa-pair.

* In §2 take a prime-order \(X\le K_M\) and \(T\ge N_G(X)\) maximal.
  If \(q=|X|\) were external in \(T\), it must have a noncyclic Sylow
  there by CyclicTransfer §3. For \(Y\le A_M\) of prime order,
  separation makes \(Y\) external as well. Hence both fit in the
  chosen complement of \(T\). On the normal \(q\)-plane \(L\) one
  has \(C_L(Y)=X\), since \(C_G(Y)\le M\) and \(M\) has cyclic
  Sylows at \(q\). If the induced automorphism group of \(L\) were
  abelian it would preserve \(X\), putting the full plane normalizer
  in \(T\), impossible. The odd solvable two-dimensional argument
  therefore supplies a unipotent of order \(q\). No power with
  nonidentity image is realized by \(T\), whose Sylow through \(L\)
  centralizes \(L\). The orbit through \(X\) consists of all the
  moved lines. Uniqueness of the maximal over the centralizer of a
  nonfree line forces that line to be \(X\), if one exists. The
  resulting free line \([L,Y]\) and the solvable fixed-point-free
  argument put \(Y\) at a nonfree cyclic exterior prime, contrary
  to KappaComplement assertion 4. Thus \(q\in\sigma_T\).
* In §3 every prime of \(A_M\) is now external and nonfree in \(T\).
  A noncyclic Sylow there would give a plane in \(C_G(Y)\le M\)
  with \(1\ne X\le D_T\cap M\), contradicting Planes (10).
  Hall containment therefore allows \(A_M\le K_T\), even before
  cyclicity of \(A_M\) has been proved. The reverse containment in
  (6) uses a Hall subgroup of \(M\) containing \(A_T\), whose
  prime-order subgroups are normal in it. This gives
  \(Z_M=A_M\times K_M=A_T\times K_T\).
* In §§4–5 the subgroups \(A_i=D_i\cap Z\) are normal Hall subgroups
  of \(Z\). Two conjugate maxima on the list have the same such
  subgroup and hence coincide by uniqueness at a prime-order line.
  The product in (7) now follows by separation and the construction
  of the list. The mixed subset \(Z_0\) has returning conjugators
  only in \(Z\), using two different prime parts and uniqueness of
  the prime-order subgroup of each order in a \(K_i\). If all inner
  subgroups vanish, the disjoint packets and mixed elements would
  have total density at least
  \(1+(n-1-n/3)/|Z|>1\), including at \(n=2\).
  Otherwise a nontrivial weight of \(U_i\) on a Sylow Frattini
  quotient has \(|K_i|\) distinct translates. A subgroup of prime
  order \(q\) of \(K_i\) has \(|K_i|/q\) disjoint cycles there,
  each supplying a fixed vector. The cyclic fixed subgroup permits
  at most one dimension. Thus \(|K_i|=q\), forcing two factors.
  Any other list has mixed density at least \(8/15\) as well, so
  the two conjugacy classes agree by the prime partition.

In [prime-core](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/prime-core.md), the case \(V_0=1\) has
\(H=D_T=[D_T,A]\) by the Hall theorem, and \(p\)-length one by
the theorem on proper subgroups. In the notation of that paper
choose the \(A\)-stable \(P,V\) by Hall containment. With
\(N=O_{p'}(H)\), a prime-order \(x\in A\) acts freely on \(N^\#\).
The image \(\rho(P)\) on its Sylow Frattini quotients is centralized
by \(x\) by the nilpotent fixed-vector lemma. Lifting gives
\(\rho(P)=\rho(B)\), centralized by all of \(A\).
For \(h=uv,\ u\in P,\ v\in V\), one then has
\(\rho(h^{-1}h^a)=\rho(v^{-1}v^a)\). Since \(H=[H,A]\) this
forces \(\rho(P)=1\). The product \(PV\) is a set product here.
It does not require the normality of \(P\) that this argument is
about to prove. The central weight and its disjoint translates
in §2 likewise force the image of \(V\) on \(P/\Phi(P)\) to be
abelian. If \([P,V]\ne1\), choosing \(Y=P\) therefore meets the
configuration hypotheses. Otherwise \(P\times V\) is nilpotent
and \(Y=H\) works. If \(V_0\ne1\) then \(D_T\) already works.

These steps give **every** maximal subgroup as ordinary or in one
of the two specified classes. In particular a normalizer of any
nontrivial proper subgroup is proper by simplicity and lies in an
allowed maximal. This applies even to a Sylow subgroup of an inner
complement that has not been shown to be Sylow in \(G\).

## 4. Checking the configuration theorem

In [configuration §§2–3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/configuration.md) a moving inner
complement may still have a composite opposite fixed subgroup.
For a Sylow factor \(X_r\) on which it acts nontrivially, a moving
weight orbit in the top layer forces \(|B|\) prime by comparing
the fixed spaces of a generator and a proper nonidentity subgroup.
The conclusion that all moving weights in all lower \(r\)-central
layers belong to that same orbit uses **cyclicity** of
\(A\cap X_r\). Consecutive layers with moving summands have fixed
orders \(r,r\) on those layers, so the power map is nonzero between
the fixed lines and identifies the two irreducible summands.
After a layer with trivial action the commutator map from the top
layer supplies the only possible nontrivial weights. The absence
of inverse pairs now passes to invariant elementary sections by
intersecting the series. On the lower central quotients of
\([X_r,U]\), induction then excludes trivial weights as well.
Intersection with the center gives a full orbit there and hence
rank at least three. This proves the input to the largest-intersection
argument. Its overgroup consequence in core-reduction §3 uses just
trivial intersections and an elementary plane, and hence applies
before ordinary maximals have been shown to split.

**One nontrivial inner complement.** The hypotheses of
[centralizer-packets](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/centralizer-packets.md) follow since
\(B\) has order \(q\), \(N_S(B)=AB\), the \(X\)-part has trivial
intersections and \(B\le T''\le Y'\). At \(n=|A|\nmid q^2-1\),
§3 gives trivial intersections of \(Y^\#\) using the exterior rank
bound at \(q\). Here \(q\) cannot lie in the core of an ordinary
maximal since its Sylow normalizer is \(T\). The two punctured
normal subgroups then have disjoint conjugate unions by centralizing
a noncyclic Sylow of \(Y\). At \(n\mid q^2-1\), §§1–2 and 4 instead
supply the packet extension. The restriction to an elementary group
whose \(q\)-part has no member conjugate into \(B^\#\) needs only
the \(q\)-projection. Coprimality of the packet kernel to \(n\)
in (1) is only needed at the \(B\)-elements, where the mixed
intersection hypothesis gives the Sylow assertion. The quotient
\(H=Q/\langle B^Q\rangle\) maps onto \(Q_0/B\), so
\(|H|\ge D^2\). This supplies the weight bound for the signed row
without the central congruence for a subgroup having overlapping
conjugates.

I checked [one-inner](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/one-inner.md) against the outputs of
[fixed-row](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/fixed-row.md) in both cases. Only the signed
identities, the bound on row zero off the support, disjointness
from the other two supports and density \(<1/n\) are used on this
side. The other side uses the separate trivial intersections of
\(F^\#\). In §§2–3, a product of dual fixed vectors is nonprincipal
on \(A\) by the perfect pairing of fixed lines and has stabilizer
\(B\) by faithfulness on all moving factors together. A regular
character would contribute one unit outside the array and a full
column inside it, contradicting the signed-row identity.
In §§4–5 absence of regular characters forces independent full
scalar groups by the product count. Every lift in the abelian
exponent argument has stabilizer inside \(B\), so every lift must
be fixed. Taking ratios contradicts the action on the dual of the
top quotient. The exterior-square weights are disjoint from that
quotient's weights by the base-\(r\) expansions. Thus the class-two
quotient has exponent \(r\), incompatible with two independent
fixed contributions and a cyclic fixed subgroup. In §6 the sum of
the reciprocal scalar orders is \(<1/4\) by telescoping. The
remaining density exceeds \(5/(12q)\) while the projected norm
is \(<9/(50q)\).

With both inner complements trivial the packet count of configuration
§4 only needs the rank argument of centralizer-packets §3 on the first
side. Its use precedes the mixed trivial intersections. In the actual
assembly this subcase is already ruled out by kappa-pair §5.

**Two nontrivial inner complements.** Configuration §§2–3 supply
trivial intersections for the two punctured normal subgroups and
disjointness of their conjugate unions. In [core-reduction](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/core-reduction.md)
the regrouping in §2 preserves these very subgroups, since
\(P\times N=X\) and \(C=N\times C_U(X)\). Thus the split
normalizer hypothesis in §3 can be bypassed entirely. In §§4–5
the possible nonabelian kernel affects only the restrictions to
irreducibles of \(F\) and the variance estimate, as treated there.
The calculation gives abelian inner complements, with the only
nonidentity residual kernel of order seven. The numerical action
list of [ordered-pair §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/ordered-pair.md) now uses the
elementary pair and trivial intersections only. This is distinct
from using the full final theorem with its normalizer test.
In particular the full diagonal model has trivial action kernel,
so the regrouping added no factor to that inner complement.

## 5. A corrected interface in the split diagonal case

**Finding and repair.** The earlier [split-packets](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/split-packets.md)
§1 required a free subgroup of full exponent in an ordinary
complement. [Ordinary](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/ordinary.md) deliberately avoids that
construction. Hence configuration §5 could not invoke the earlier
version with its stated assumptions. I sent the following repair to
the B1 author and checked the revised §§1–2, SHA-256 prefix
05F710085543.

For the candidate \(UB\le M=K\rtimes E\) in split-packets, one
only needs commuting elements of orders \(3,s\) in \(E\) if both
primes divide \(|E|\). If either Sylow is noncyclic, its plane
\(L\) is normal in \(E\) and contains a line free on \(K^\#\).
An element \(y\) of the other prime order free on \(K^\#\) exists
by ordinary §1. If \(C_L(y)=1\), projection to \(L\) makes \(y\)
free on \((KL)^\#\), so \(KL\) is nilpotent. Its disjoint Sylow
factors would force \([K,L]=1\), impossible. Thus a nonidentity
fixed member of \(L\) gives the commuting pair. If both Sylows
are cyclic, a Hall subgroup at those two primes acts freely by
taking prime-order powers. A minimal normal subgroup in that Hall
subgroup has prime order by solvability and cyclic Sylows. An
element of the other prime order centralizes it by odd-order
Lemma 2.3.

The remainder of split-packets uses the contradiction at this pair
to establish every inner Sylow normalizer \(N_G(L_s)=UB\).
Burnside transfer first gives a normal complement to \(U\) in
the centralizer of \(x\in U^\#\) by intersecting the normal
complements at the primes of \(|U|\). Fusion of one primary part
then reduces full fusion to projection in such a centralizer.
If the characteristic prime \(p\) of the diagonal module occurs
in that centralizer, its fixed coordinate is Sylow by normalizer
growth and a second transfer removes \(p\). For mixed elements
with nontrivial \(p\)-part, trivial intersections of \(P\)
give the whole centralizer in \(S\). These conclusions give the
decomposition (2) throughout the claimed domain. The integral
extension there uses the \(\pi(S)\)-factor of each elementary
subgroup. The resulting functions have the Gram relations of
[support-characters](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/support-characters.md) (3), miss all
three indicated supports and have density \((1-1/u)/3\). These
are precisely the uses of the construction in Proposition 5.2.

This supplies the last exceptional normalizer exclusion **before**
the ordinary splitting conclusion.

## 6. The ordinary case and the final alternatives

The weaker assumptions in ordinary §§1–5 need several replacements
in the older B4 proofs. I checked the following.

1. [LocalPackets §§1–2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/LocalPackets.md) derive (3) there for
   a split maximal using local fusion. Only then are
   [OddPrimeSignalizer §§2–3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddPrimeSignalizer.md) used to lift
   smaller primes in LocalPackets §3. The order comparison is for
   the particular primes \(t<r\) throughout the normalizer climb.
   If the initial centralizer is already in \(M\) there is no climb.
   Otherwise ordinary (3)–(4) give exactly this comparison. The
   assumptions on all pairs of primes in the older statement are
   unnecessary. Ordinary §4 proves the composite-element step
   separately. No invocation of LocalPackets §4 is required.
2. In [TypeISupport §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/TypeISupport.md), use the projection sets
   \(\pi(M)\) and \(\pi(L)\) on the two sides, which contain the
   prime sets of the respective local centralizers. The packet
   kernels are coprime to these sets. The proof uses the full
   projection factor of each elementary subgroup, after conjugating
   it inside the proper centralizer of a central prime-order member.
   The two packet unions are disjoint by ordinary (5), (7) and (8).
   The extra hypothesis TypeISupport (2) used for separation in
   that older paper is unnecessary here.
3. For TypeISupport §5 the required large-abelianization argument
   in support-characters §§2–3 uses only the Gram relations,
   antisymmetric pairs and nilpotent degree count. If \(2e=p+1\),
   ordinary §3 gives **either** \(|L/L'|>4e^2\) **or** abelian
   \(L\), since additional Sylow factors in \(L\) multiply the
   abelianization order by at least three. One need not claim that
   \(L\) is always abelian in that case. When \(L\) is abelian
   the number of linear orbits is at least \(4e-4>e+1\).
4. In TypeISupport §6, the \(p-1\) packets through the powers of
   \(x\) have kernels \(C_K(x)\) by \(C_G(x)\le M\) and
   \(\pi(D)=\pi(L)\). Their representatives are pairwise nonconjugate
   by fusion and the line normalizer in \(L\). A nonconstant
   multiplicity list on the cyclic group costs at least
   \((p-1)/|L|>e/|L|\). In §§7–8 only one free line of order \(p\)
   is needed for the stabilizer and abelianization bounds. In the
   congruence modulo \(p\), a kernel element fixed by \(x\) lies in
   \(M\) and in the packet kernel, giving the identity. This yields
   \(c\equiv e\bmod p\) and the stated contradiction.

With no exceptional pair the noncovering theorem applies. With two
nontrivial inner complements the final ordered-pair proof applies
after ordinary splitting. The earlier checks in [Review §§1–2, 7](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Review.md)
cover the numerical inequalities, field obstruction, character
estimates and supporting subgroup arguments. The dependencies in the
field and character papers are ordered by first deriving the linear
dichotomy and witness count of [paired-field §§2–3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/paired-field.md),
then [paired-characters](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/paired-characters.md), and only later
the field contradiction with an additional normalizing action.
The action is obtained in the application of ordered-pair Corollary
3.3. The [maximal-intersection argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/MaximalIntersections.md)
extends the **conditional** configuration proof from its shorter
normalizer test. In the assembled argument every maximal subgroup has
already been accounted for, so the full normalizer test follows
directly by simplicity. This optional strengthening is unnecessary
to close B1.

## 7. Consequence for B4 and status

Only **after** the preceding contradiction may one apply the bounded
smallest-counterexample argument of [OddSpan §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddSpan.md) to all
odd groups up to a given input order. It gives the solvability used
in the involution case, [OddSpan §§2–7](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddSpan.md). The seven odd
values therefore generate an odd group. [OddCores](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddCores.md)
then proves the original B4 without any catalogue or proper-section
hypothesis. Thus, subject to acceptance of the candidate B1 proof
and the underlying arithmetic framework, this supplies a paper route
to B4 in its original domain. The independent
[catalogue variant](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/CatalogueParity.md) still proves the assembly
step under \(K_C\) if B1 is kept separate. The checked
[B1 reduction](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/arithmetic.md) covers part of this argument.
[Editorial note. A reference to a later, separate check of the
B4 final step has been omitted from this paper extract.] The paper proof of nonexistence of
the minimal odd counterexample, construction of the two B4 masks
and the characteristic-two criterion remain outside those proofs.

I reran the six B1 scripts with Node. Each exited successfully
and reproduced its corresponding text record line for line.

| Script | Record |
| --- | --- |
| [check.mjs](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/check.mjs) | [check-results](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/check-results.txt) |
| [field-check.mjs](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/field-check.mjs) | [field-results](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/field-results.txt) |
| [configuration-check.mjs](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/configuration-check.mjs) | [configuration-results](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/configuration-results.txt) |
| [pair-check.mjs](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/pair-check.mjs) | [pair-results](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/pair-results.txt) |
| [core-check.mjs](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/core-check.mjs) | [core-results](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/core-results.txt) |
| [local-check.mjs](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/local-check.mjs) | [local-results](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/local-results.txt) |

These computations concern finite examples, orbit calculations and
inequalities. The universal implications in this audit were reviewed
as paper mathematics. Key additional B1 SHA-256 prefixes at review
time were 40E01BD0D014 (kappa-pair), 3F5F753FE724 (prime-core),
976CDBFEE144 (configuration), 204D4BBD5888 (centralizer-packets),
D2B57B79364D (fixed-row), 2ECBCDA42652 (one-inner),
61D4955F59E5 (ordered-pair), 98E05F61D622 (paired-characters)
and D5C19061B5F8 (odd-order). Supporting B4 versions included
3DE28308AB5F (CyclicTransfer), B70FA3324AB5 (ThirdFactor),
2E7F0CECF1F0 (KappaComplement) and B62CC42C8706 (Planes).

## 8. Rechecking the B1 to B4 implication

[Foundations](../B1/foundations.md), at SHA-256 prefix 8F5C08A92F1F,
matches the use of complements, invariant Sylows and characters in
the paper. For the prime-power version of the invariant Sylow assertion,
start at the prescribed invariant subgroup and take an invariant Sylow
of its normalizer by orbit counting. The original subgroup is normal
there, so remains included. Repeat until attaining full Sylow order.
In the character imports CL-F1–3 and CL-F6 I checked that the use of
arbitrary finite field extensions ends before induction over ordinary
characters. Reduction by a maximal ideal of the coefficient algebra
retains the sizes of all flag blocks. The class-sum and norm tests then
recognize the ordinary characters in the power basis. CL-R1 uses the
finite quotient modulo the group order and projects integral
coordinates on the irreducible basis. It does not need that projection
to respect products. The current configuration paper at 79FFF837703D
also makes explicit that all maximal types are already known in the
application of §6. The separate maximal-intersection argument there
is optional.

Here is a smaller domain of solvability sufficient for
[OddSpan](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddSpan.md). Fix a single group \(G\) in B4. It suffices
that every **odd section of this group** is solvable. Indeed, for any
nonsolvable odd section choose a smallest nonsolvable section of that
section. Every proper subgroup and proper quotient of the latter is
solvable by minimality. Extension of the derived series then proves
simplicity and a solvable cyclic group is excluded. This contradicts
exactly the B1 conclusion. The preimages of the two subgroup masks
giving each successive section are nested subgroup masks of \(G\).
Thus this implication also works if B1 is supplied just for the
candidate minimal odd simple sections of \(G\).

For this smaller domain restrict the minimization in OddSpan §3 to
sections of \(G\) containing an eight and seven compatible values.
Closure under passing to a normalizer and quotienting a normal odd
subgroup is enough. The projected eight remains embedded and the
fibers used in the balance proof have odd order. Every compatible
group, including the products in §7 once they are subgroups, is an
odd section. Solvability is therefore available for the sign-space
formula, prime deletion, the solvable normalizer theorem at \(q\ge5\)
and the minimal normal subgroup in §6. In particular it is never
required for the uncompleted span. The two delicate passages from
a normal subgroup of a supplement to a normal subgroup of a quotient
in §§5–6 use surjectivity of the supplement. No premise that a normal
subgroup of the supplement be normal in the larger group is needed.

In the reverse dependency inside B1, [OddPrimeSignalizer §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddPrimeSignalizer.md)
only calls the same argument in sections of one putative minimal
simple counterexample. In that application a compatible subgroup
has order prime to the acting prime \(p\). It is proper in an
ambient section containing a \(p^3\) subgroup. That supplies its
solvability before B1 has been proved. It is essential to keep that
argument separate from applying B1 at the acting prime 2.

Finally, balance of the actual odd cores comes from
[OddCores §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddCores.md), using the characteristic-two criterion
and inheritance on the quotients. For distinct commuting involutions
\(a,b\), the image of \(a\) modulo the odd core of \(C_G(b)\)
still has order two, and each fixed coset contains a fixed
representative. This gives the necessary normality in the full
centralizer of the image. The product identity in OddSpan §7 now
gives oddness on each eight. The subsequent four generation,
Sylow fusion, and strong embedding arguments of OddCores use no
global odd-order hypothesis. The outstanding issue is acceptance
of the candidate B1 argument itself and the finite character inputs
identified above. No further solvability assertion is needed at
the interface.
