# B4 supporting B1. The complement when a cyclic external prime has fixed points

Use [Planes](Planes.md), [CyclicTransfer](CyclicTransfer.md)
and [ThirdFactor](ThirdFactor.md) under their standing
assumptions. Thus \(G\) is finite nonabelian simple of odd
order with all proper subgroups solvable. Write
\(M=D_M\rtimes E\) for any maximal subgroup and complement
to its normal Hall subgroup at \(\sigma_M\). Write
\(F_M=O_{\beta_M}(M)\), with \(\beta_M\) the primes whose
Sylows are not narrow. Let
\[
 \kappa(M)=\{p\in\tau_1(M)\cup\tau_3(M):
          C_{D_M}(X)\ne1 \text{ for some }X\le E
          \text{ of order }p\}.
\]
This is exactly the
[pinned definition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/KappaPrimes.lean)
by Sylow conjugacy and taking prime-order powers. The ordinary
case \(\kappa(M)=\varnothing\) is treated in
[B1, ordinary](../B1/ordinary.md).

**Theorem.** If \(\kappa(M)\ne\varnothing\), take any Hall
\(\kappa(M)\)-subgroup \(K\) of \(E\). Then
\[
                   M=D_M\rtimes (U\rtimes K)
\]
where \(U\) is the normal abelian Hall subgroup of \(E\) for
the primes outside \(\kappa(M)\). We have the following facts.

1. The Sylows of \(K\) are cyclic and every prime-order subgroup
   of \(K\) is normal in \(K\). For all \(k\in K^\#\),
   \[
            C_U(k)=1,\qquad C_{D_M}(k)=C_{D_M}(K)=A\ne1.
   \]
2. If \(U\ne1\), then \(U=E'\), \(K\) is cyclic, \(U\) acts
   nontrivially on \(D_M\), and \(D_M=F_M\) is nilpotent.
   If \(K\) is noncyclic, then \(U=1\) and \(D_M=F_M\).
3. We always have \(A\le M''\). Every Sylow of \(A\) is
   cyclic, so \(A\) is cyclic if \(D_M\) is nilpotent.
   For each line \(Y\) of prime order \(q\) in \(A\), the
   group \(M\) is the unique maximal subgroup containing
   \(C_G(Y)\), and also the unique maximal subgroup containing
   any given Sylow \(q\)-subgroup of \(M\).
4. Every nonidentity element of a cyclic external Sylow with
   nontrivial fixed points on \(D_M\) acts freely on each
   external plane it normalizes. In particular this applies
   to every nonidentity element of \(K\) and every external
   plane of \(E\).

The noncyclic alternative in assertion 2 does not itself
give nilpotence of the core. No such assumption enters the
proof below.

## 1. Descent on a prime with an external plane

We prove assertion 4 before determining \(U\). We need only
consider a prime-order \(P\le E\) of order \(p\) at a cyclic
external prime with \(C_{D_M}(P)\ne1\), acting on an external
plane \(L\le E\) at \(q\). Indeed for a general normalized
plane, the product with the normalizing cyclic \(p\)-group
is contained in a complement by solvable Hall containment.
Passing to a prime-order power only increases the fixed
subgroups. By [ThirdFactor, §1](ThirdFactor.md) the existence
of \(L\) rules out \(p\in\tau_3(M)\), hence \(p\in\tau_1(M)\).

We first establish a restriction that uses no minimality.
If \(P\) centralizes \(L\), then (1) of
[CyclicTransfer](CyclicTransfer.md) puts \(C_{D_M}(P)\)
inside \(C_{D_M}(Y)\) for every line \(Y\le L\). This
contradicts the free lines of [Planes, assertion 1](Planes.md).
Thus \(P\) moves \(L\). Further, if \(P\) acts freely on
\(L^\#\), then \(L=[L,P]\le M'\). In that event no prime
\(s\in\sigma_M\) can be narrow. Indeed choose an \(L\)-invariant
Sylow at \(s\) in \(D_M\). It is global. At a narrow prime
§1 of [CyclicTransfer](CyclicTransfer.md) gives
\[
                 M'O_{s'}(M)/O_{s'}(M)
                         \text{ an }s\text{-group}.         \tag{1}
\]
Hence \(L\le O_{s'}(M)\) and it centralizes the chosen
Sylow, since the commutator lies in both groups. This again
contradicts the free lines.

Now suppose the free action conclusion fails, taking the
smallest possible plane prime \(q\) over all maximal subgroups
and complements. Then \(Y=C_L(P)\) is a line. By (1) of
[CyclicTransfer](CyclicTransfer.md),
\(C_{D_M}(P)\le C_{D_M}(Y)\). Thus \(M\) is the unique
maximal over \(C_G(Y)\), because that centralizer contains
both \(L\) and a nonidentity member of \(D_M\), and (10)
of [Planes](Planes.md) applies.

Choose a global Sylow \(R\) at \(q\) containing \(L\), and
\(T\) maximal over \(N_G(R)\). Then \(q\in\sigma_T\),
\(T\ne M\), and \(R\) is narrow since \(L\) is maximal
elementary abelian. By [Planes, assertions 1–2](Planes.md),
\[
                 E\le N_G(L)\le T,\qquad D_M\cap T=1.        \tag{2}
\]
In particular \(P\le T\). It cannot lie in \(T'\), since
(1) in \(T\) would put it in \(O_{q'}(T)\), forcing it to
centralize \(L\). Thus \(p\in\tau_1(T)\cup\tau_2(T)\).
In the latter case a Sylow of \(T\) through \(P\) is abelian
and contains a plane \(L_p\). Then \(C_G(P)\) contains
\(L_p\) and \(1\ne Y\le D_T\), so \(C_G(P)\le T\) by (10)
of [Planes](Planes.md). This contradicts (2) since
\(C_{D_M}(P)\ne1\). We have shown
\[
           p\in\tau_1(T),\qquad 1\ne Y\le C_{D_T}(P).       \tag{3}
\]

Take a complement \(E_T\) to \(D_T\) containing \(P\). If
it has an external plane \(L_s\) at \(s\), then
\(L_s\triangleleft E_T\) by [Planes](Planes.md), and
\(s<q\). Indeed an \(L_s\)-invariant Sylow at \(q\) in \(D_T\)
is narrow and admits a nontrivial action of a free line in
\(L_s\), giving the inequality by the prime comparison of
[CyclicTransfer, §1](CyclicTransfer.md). By minimality and
(3), \(P\) acts freely on \(L_s^\#\). This is impossible
by the restriction proved before choosing \(q\), since \(R\)
is narrow. Hence \(\tau_2(T)=\varnothing\).

We give the final step of the descent as a general lemma.

## 2. A fixed line in a narrow core Sylow

Let \(T\) be maximal with \(\tau_2(T)=\varnothing\), take
\(P\) of order \(p\in\tau_1(T)\), and suppose
\(Y\le C_{D_T}(P)\) has prime order \(q\in\sigma_T\)
with global Sylow narrow at \(q\). For **every** Sylow
\(R\) of \(T\) at \(q\) containing \(Y\), we have
\[
                          Y\le R'.                         \tag{4}
\]

Indeed take a complement to \(D_T\) in \(T\) and its Hall
\(\tau_1(T)\)-subgroup \(K_1\) containing \(P\). Since
there are no exterior planes, \(T=T'\rtimes K_1\)
by the cyclic Sylow dichotomy. Modulo \(O_{q'}(T)\), the
image of \(R\) is isomorphic to \(R\) and the image of
\(T'\) equals that of \(R\), by (1) and \(R\le T'\).
Hence modulo the derived subgroup of that image of \(R\)
we have an abelian normal subgroup \(R/R'\) generated by
its commutators with \(K_1\). Its fixed subgroup under
\(K_1\) is trivial by coprime averaging. The common
fixed-subgroup assertion of [CyclicTransfer](CyclicTransfer.md)
puts \(Y\le C_{D_T}(K_1)\), giving (4).

Consequently \(T\) is unique over \(C_G(Y)\). Indeed \(R\)
is nonabelian by (4). In rank at most two,
[RankTwoSylow](RankTwoSylow.md) gives \(R'\le Z(R)\), so
\(R\le C_G(Y)\) and [Planes, assertion 3](Planes.md) gives
uniqueness. In higher rank take a normal plane \(J\) of \(R\).
The image of \(R\) on \(J\) has order at most \(q\), hence
\(Y\le R'\) centralizes \(J\). If \(Y\not\le J\), then
\(YJ\) has rank three. If \(Y\le J\), a rank-three
elementary abelian subgroup of \(R\) has at least a plane
centralizing \(J\), so \(J\) extends to rank three by the
argument of [Planes, §1](Planes.md). Either way \(C_G(Y)\)
contains an elementary abelian subgroup of rank three
inside \(T\), proving uniqueness.

Apply this lemma to (3). Both \(M\) and \(T\) are unique
over \(C_G(Y)\), contradicting \(M\ne T\). This completes
the descent and proves assertion 4 for the cyclic external
Sylows.

## 3. The two possible complements

First suppose \(\kappa(M)\cap\tau_3(M)\ne\varnothing\).
By [ThirdFactor](ThirdFactor.md) we have \(K=E,\ U=1\),
\(D_M=F_M\), and all conclusions of assertions 1 and 2.
There are no external planes in this case, so assertion 4
also holds for \(K\).

Otherwise \(\kappa(M)\) is a nonempty subset of
\(\tau_1(M)\). The common fixed subgroup theorem implies
equality, so \(K\) is cyclic. The Hall subgroup \(U\)
of \(E\) at the remaining primes contains \(E'\) since
the orders outside those primes are absent from \(E'\).
Thus it is normal and \(E=U\rtimes K\).

For a prime-order \(P\le K\), suppose \(1\ne C_U(P)\)
and take \(Y\le C_U(P)\) of prime order \(q\). If
\(q\in\tau_3(M)\), (1) of [CyclicTransfer](CyclicTransfer.md)
gives \(1\ne C_{D_M}(P)\le C_{D_M}(Y)\), contrary to
the choice of case. If \(q\in\tau_2(M)\), then \(Y\)
lies in a plane \(L\) of \(E\) at \(q\), by the abelian
Sylow theorem of [Planes](Planes.md). Moreover
\(L\triangleleft E\) by (6) there. This contradicts §1
since \(P\) centralizes \(Y\). Thus \(K\) acts freely on
\(U^\#\). In particular \(U=[U,P]\le E'\) by the
difference bijection, so \(U=E'\), which is abelian since
it is nilpotent with abelian Sylows.

If \(U\ne1\), at each of its primes some element of prime
order acts freely on \(D_M^\#\), either by absence from
\(\kappa(M)\) for \(\tau_3(M)\), or by the free lines
of [Planes](Planes.md) for \(\tau_2(M)\). Thus \(U\)
acts nontrivially, and \(D_M\) is nilpotent by the
[solvable fixed-point-free theorem](../B2/thompson.md).
At a narrow prime of \(\sigma_M\), \(E'=U\) would
centralize the corresponding characteristic Sylow in
\(D_M\) by [plane action, §4](../B1/plane-action.md).
This is incompatible with a free element. Hence
\(D_M=F_M\), completing assertion 2. Assertion 1 and the
remaining part of assertion 4 now follow from the common
fixed-subgroup theorem and §1.

## 4. Properties of the common fixed subgroup

Set \(D=D_M\), \(A=C_D(K)\). As \(D=[D,E]\), the abelian
quotient
\[
                           D/(D'[D,U])
\]
is generated by its commutators with \(K\). Its fixed
subgroup under \(K\) is trivial by coprime averaging. Here
the denominator is normal and \(K\)-invariant since
\(U\triangleleft E\). It follows that
\[
                      A\le D'[D,U]\le M'',                  \tag{5}
\]
using \(D\le M'\) and \(U\le E'\) in both cases of §3.

Take any line \(Y\le A\) of prime order \(q\). If
\(q\in\beta_M\), then \(Y\) lies in an elementary abelian
group of rank three in a Sylow of \(M\). Indeed it first
lies in a plane by adjoining a central line, or by adjoining
another line if \(Y\) is itself central. Every plane there
extends. Thus \(C_G(Y)\) has unique maximal overgroup \(M\).
Otherwise by assertion 2 we must have \(U=1\), \(K=E\)
cyclic, \(\tau_2(M)=\varnothing\), and a prime-order subgroup
\(P\le K\) at a prime of \(\tau_1(M)\). Apply §2 to give the
same uniqueness. In either case the global Sylow at \(q\)
is nonabelian or has rank at least three. Hence each Sylow
of \(M\) at \(q\) also has \(M\) as its unique maximal
overgroup, by [Planes](Planes.md) or rank-three uniqueness.

Finally fix a prime-order subgroup \(P\) of \(K\). Its
Sylow in \(M\) is cyclic at an external prime, so
\(N_G(P)\nleq M\). It follows from the
[cyclic-centralizer test](../B1/sigma-core.md#4-two-dimensional-subgroups)
that all Sylows of \(C_{B_M}(P)\) are cyclic. This treats
every \(q\in\alpha_M\) dividing \(|A|\), since \(B_M\)
is Hall at those primes. For any remaining \(q\mid |A|\),
the preceding paragraph and (4) give a nonabelian Sylow
\(R\) of rank two. A Sylow of \(A\) at \(q\) contained
in \(R\) has every line inside \(R'\), which has order
\(q\) by [RankTwoSylow](RankTwoSylow.md). Hence that Sylow
is cyclic by the odd normal-plane lemma. This proves
assertion 3. \(\square\)

## 5. Finitary scope and comparison

The descent in §1 chooses the least failing prime divisor
of \(|G|\), testing all eligible maximal subgroups, complements,
cyclic subgroups and planes among subgroup masks of the given
finite table. It requires no induction hypothesis on other
groups. All remaining operations are finite subgroup and
quotient tests and coprime averages in finite abelian groups.
The linked bounds therefore give finite searches and
existential trace inductions in \(I\Sigma_1\).

Compare [Tau12FixedPlaneLineCoreFree](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/Tau12FixedPlaneLineCoreFree.lean),
[TauOneFixedLineCentralizerUnique](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/TauOneFixedLineCentralizerUnique.lean)
and [KappaFirstSupportedComplementAction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/KappaFirstSupportedComplementAction.lean).
The fixed-line step here descends on the exterior plane prime
and treats the terminal narrow Sylow directly. The argument
does not require a previously constructed pair of maximal
subgroups.
