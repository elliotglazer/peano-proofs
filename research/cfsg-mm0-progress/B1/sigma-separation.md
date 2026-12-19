# B1. Separation of the normal Hall prime sets and a packet count

Let \(G\) be finite nonabelian simple of odd order and assume
all its proper subgroups are solvable. Use the notation of
[cyclic transfer](../B4/CyclicTransfer.md). Thus \(D_M\) is
the normal Hall subgroup of a maximal \(M\) at
\(\sigma_M=\sigma(M)\), and \(F_M\) is its normal Hall subgroup
at the primes \(\beta_M\) where a Sylow subgroup has rank at
least three and every elementary abelian plane extends. In
particular \(F_M\le D_M\le M'\), and \(M'/F_M\) is nilpotent.
The notation \(F_M\) here is for this Hall subgroup, which
need not be the Fitting subgroup.

**Theorem.** The sets \(\sigma_M\), one per conjugacy class
of maximal subgroups, partition \(\pi(G)\). Every subgroup
of \(G\) whose prime divisors belong to \(\sigma_M\) is
conjugate into \(D_M\), and every conjugation between such
subgroups inside \(D_M\) is induced by \(M\). The packets
constructed in Section 4 have union of size
\[
                         [G:M](|D_M|-1).                           \tag{1}
\]

## 1. When two maximal subgroups share a Sylow normalizer

Every prime dividing \(|G|\) belongs to at least one
\(\sigma_M\), by taking a maximal over a Sylow normalizer.
Suppose \(M,T\) are nonconjugate maximal subgroups sharing
a prime \(p\in\sigma_M\cap\sigma_T\). Conjugating one first,
we have \(N_G(P)\le M\cap T\) for a global Sylow \(P\) at
\(p\). The group \(P\) is abelian of rank at most two by
[the plane theorem](../B4/Planes.md) and
[rank-three uniqueness](rank-three.md). In particular
\(p\notin\beta_M\cup\beta_T\). Since \(F_M P\triangleleft M\),
Sylow conjugacy gives
\[
                 M=F_M N_G(P),\qquad T=F_T N_G(P).                   \tag{2}
\]
Neither \(D_M\) nor \(D_T\) is nilpotent, since otherwise
the corresponding maximal would equal \(N_G(P)\). Thus
every external Sylow on either side is cyclic by the plane
theorem.

Choose a complement \(E\) to \(D_M\) in \(M\) with
\(E\le N_G(P)\), possible by (2) and solvable Hall existence.
Let \(E_1\) denote a Hall subgroup in \(E\) at the primes
\(\tau_1(M)\) of cyclic external Sylows absent from \(M'\).
By [cyclic transfer, §§1 and 5](../B4/CyclicTransfer.md),
\(E_1\) is cyclic, \(M=M'E_1\), \(E_1\cap M'=1\), and
every nonidentity member of \(E_1\) has the same fixed
subgroup on \(D_M\) as \(E_1\) does. Here the equality
\(M=M'E_1\) uses the absence of external planes and the
dichotomy that a cyclic external Sylow is either contained
in \(M'\) or disjoint from it.

Then \(P=[P,E_1]\). Indeed in \(M/F_M\) the derived group
is nilpotent and the image of \(P\) is its full Sylow
subgroup at \(p\). Quotient further by the product of its
other Sylow factors, characteristic there and normal in
\(M/F_M\). The resulting group is \(P\rtimes E_1\) with
derived subgroup \(P\). As \(P,E_1\) are abelian, this
proves the assertion. In particular \(E_1\ne1\), and
\(C_P(E_1)=1\) by coprime averaging.

Take a subgroup \(Q\le E_1\) of prime order \(q\). Thus
\(C_P(Q)=1\) by the common fixed subgroup assertion.
As \(Q\le M\cap T\) and it moves \(P\le D_M\cap T\),
equation (7) of [cyclic transfer](../B4/CyclicTransfer.md)
gives
\[
                  q\in\tau_1(M)\cap\tau_1(T).
\]
We claim that
\[
 X=C_{F_M}(Q)\ne1,\qquad C_X(P)=1,\qquad
 Y=C_{F_T}(Q)\ne1,\qquad C_Y(P)=1.                                  \tag{3}
\]
If \(X=1\), then \(Q\) acts freely on \((F_M P)^\#\)
by projection to \(P\). The
[solvable fixed-point-free theorem](../B2/thompson.md)
gives nilpotence of \(F_M P\), so \(P\) is normal in \(M\),
impossible. If \(C_X(P)\ne1\), apply equation (8) of
[cyclic transfer](../B4/CyclicTransfer.md) with the moving
abelian group \(P\) and the acting subgroup \(Q\).
Here \(p\notin\alpha_M\), since \(P\) has rank at most two,
and \(F_M\) is contained in the normal Hall subgroup at
\(\alpha_M\). This would make \(M\) the unique maximal over
\(N_G(P)\), again impossible. Both arguments apply on the
\(T\) side with the same \(P,Q\). This proves (3).

## 2. The Hall comparison

We use a property of a prime \(r\in\beta_M\). Every subgroup
\(1\ne U\le M\) at \(r\) satisfies
\[
                       N_G(U)\le M.                                \tag{4}
\]
Indeed a central element of order \(r\) in \(U\) lies in a
plane inside a Sylow subgroup in \(M\), by adjoining a central
line or, if itself central there, any independent line. This
plane extends to rank three. Hence the centralizer of this
element is contained in \(M\) by rank-three uniqueness, giving
\(C_G(U)\le M\). Fusion control at primes in \(\sigma_M\)
now gives (4). Also every \(r\)-subgroup of \(G\) meeting
\(M\) nontrivially lies in \(M\), by applying (4) to the
intersection and using normalizer growth.

Choose \(r\mid|X|,\ s\mid|Y|\) prime. These are distinct,
since \(\beta_M\cap\sigma_T=\beta_T\cap\sigma_M=\varnothing\)
by rank-three uniqueness and nonconjugacy. Take a Hall
\(\{r,s\}\)-subgroup of the proper solvable group \(C_G(Q)\).
It has a nontrivial normal subgroup of order a power of
one of the two primes, by solvability. Interchange \(M,T\)
and \(r,s\) if necessary so that this is \(r\), retaining
the symmetric conclusions (2)–(3). By Hall conjugacy we can
choose a Hall subgroup \(H\) there containing a specified
order-\(r\) element of \(X\), and it still has
\(O_r(H)\ne1\). Its Sylow \(r\)-subgroup containing that
element lies in \(M\) by (4) and normalizer growth.
Consequently \(O_r(H)\le M\) and (4) gives \(H\le M\).
Thus
\[
                          s\mid |C_M(Q)|.
\]

Choose a complement \(E_0\) of \(D_M\) contained in
\(N_G(P)\) and containing \(Q\). This is possible by (2)
and solvable Hall containment, since \(q\) is external in
\(M\) in either orientation. Also \(s\) is external in
\(M\), since \(s\in\beta_T\). Project an order-\(s\)
element of \(C_M(Q)\) to \(E_0\) along \(D_M\). This gives
a subgroup \(S\) of order \(s\) in \(C_{E_0}(Q)\).
The fixed subgroup inclusion (1) of
[cyclic transfer](../B4/CyclicTransfer.md) gives
\(X\le C_{D_M}(Q)\le C_{D_M}(S)\).
Since \(S\le N_G(P)\le T\) and \(s\in\beta_T\), (4) in
\(T\) now forces \(X\le T\).

But \(P\) centralizes \(F_M\cap T\). In fact this intersection
is normalized by \(P\), is a \(p'\)-group and meets \(F_T\)
trivially. Its commutator with \(P\) lies in \(F_T P\)
by normality and also in \(F_M\cap T\), so vanishes by
projection to \((F_T P)/F_T\). Thus \(X\le C_X(P)\),
contradicting (3). This proves separation.

## 3. Fusion of subgroups of the core

Fix a maximal \(M\), put \(\sigma=\sigma_M,\ D=D_M\),
and take any nontrivial \(p\)-subgroup \(U\le D\).
If \(H=N_G(U)\nleq M\), choose a maximal \(T\ge H\).
By [cyclic transfer, §2](../B4/CyclicTransfer.md), \(T\)
is not conjugate to \(M\), and now \(p\notin\sigma_T\)
by separation. Equation (4) there gives
\[
     p\in\tau_2(T),\qquad
     T=D_T\rtimes(M\cap T),\qquad \sigma_T\cap\sigma=\varnothing.    \tag{5}
\]
In particular
\[
        H=J\rtimes(H\cap M),\qquad J=H\cap D_T
\]
with \(J\) a \(\sigma'\)-group. When \(H\le M\) take
\(J=1\) for the same formula.

If \(W\le G\) is a nontrivial \(\sigma\)-group, it is proper
since \(D\le M'\) and \(\sigma\) consists of the primes
of \(D\), which is Hall also in \(G\). Indeed \(D\) contains
a global Sylow for each of its primes. Thus \(W\) is solvable
and has a nontrivial normal subgroup of prime-power order.
Conjugate \(W\) to put this subgroup in \(D\), say as \(U\).
Then \(W\le H\). The decomposition above puts a Hall
\(\sigma\)-subgroup of \(H\) inside \(H\cap M\), by taking
a Hall subgroup there. By Hall conjugacy and containment
in \(H\), \(W\) can be conjugated into \(M\), hence into \(D\).

Suppose \(W,W^g\le D\) with \(W\ne1\). Choose a nontrivial
normal \(p\)-subgroup \(U\) of \(W\). By global Sylow fusion
at \(p\in\sigma\), adjust \(g\) on the right by a member
of \(M\) to centralize \(U\). Thus \(g\in H\) and
\(W,W^g\le H\cap M\). The projection from \(H\) to \(H\cap M\)
along \(J\) fixes both subgroups pointwise, so the projection
of \(g\) realizes this conjugation. Undoing the adjustment
proves fusion on the whole core.

## 4. Counting packets

For \(1\ne a\in D\), choose a subgroup \(U\le\langle a\rangle\)
of prime order. In Section 3, \(a\in H\cap M\) and
\(C_G(a)\le H\). Thus
\[
      C_G(a)=J_a\rtimes C_M(a),\qquad J_a=C_J(a).                    \tag{6}
\]
Indeed projection to \(H\cap M\) fixes \(a\) and sends
\(C_G(a)\) into \(C_M(a)\). Here every \(J_a\) has order prime
to \(\sigma\), and if nontrivial it is contained in \(D_T\)
for a maximal \(T\) with an external plane as in (5).

Choose these data for one representative \(a\) of each
\(M\)-class in \(D^\#\). Let \(\Delta_M\) be the union of
the \(G\)-conjugates of all the sets \(aJ_a\). In each such
set the \(\sigma\)-part of the element is exactly \(a\), by
commutativity with \(a\) and the orders. Here the \(\sigma\)-part
is taken inside the cyclic group generated by the element.
For each conjugate of \(a\) there is exactly one transported
packet, since \(J_a\) is normal in \(C_G(a)\). Distinct
representatives have disjoint conjugacy classes by Section 3.
It follows from (6) that
\[
 \frac{|\Delta_M|}{|G|}
       =\sum_a\frac{|J_a|}{|C_G(a)|}
       =\sum_a\frac1{|C_M(a)|}
       =\frac{|D|-1}{|M|}.
\]
This is (1). No independence of the kernel from the initial
choices in (6) is needed for this count.

**Disjointness for the cyclic case.** If a maximal \(N\)
has only cyclic external Sylow subgroups and is not conjugate
to \(M\), no member of \(\Delta_M\) has order divisible by
a prime of \(\sigma_N\). Indeed such a prime would belong
to \(\sigma\) or, by (6), to \(\sigma_T\) for a maximal \(T\)
with an external plane. Both are impossible by separation.
In particular \(\Delta_M,\Delta_N\) are disjoint. More
generally, an element whose order has primes from two
different \(\sigma\)-sets of maximal subgroups with only
cyclic external Sylows cannot lie in any packet union.
\(\square\)

## 5. Arithmetic cost and source comparison

All the Hall subgroups and adjustments are selected from
subgroup masks of the original group table. The fixed
subgroups in (3) require only finite conjugation checks.
Section 4 uses a list of at most \(|G|\) representatives,
and all packet unions and disjointness tests are bounded
table operations. The only inductive inputs are the linked
solvable Hall, fusion and plane arguments. Their arithmetic
interpretation therefore gives the same paper proof in
\(I\Sigma_1\).

Compare [SigmaPrimeSeparation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/SigmaPrimeSeparation.lean),
[SigmaSubgroupConjugateCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/SigmaSubgroupConjugateCore.lean)
and [SignalizerPacketCardinality](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/SignalizerPacketCardinality.lean).
The separation proof uses a Hall subgroup at just two primes
in \(C_G(Q)\). The packet construction gives the precise
disjointness needed when the external Sylows are cyclic.
