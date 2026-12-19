# B1. A coprime cyclic action with a common fixed subgroup of prime order

**Lemma.** Suppose \(T=H\rtimes A\) is solvable of odd
order, with \(A\ne1\) cyclic of order relatively prime to
\(|H|\), \(H=[H,A]\), and
\[
             C_H(a)=B\quad (1\ne a\in A),\qquad |B|=p
             \text{ prime}.
\]
Suppose \(H\) has \(p\)-length one, in the form
\(H=O_{p'}(H)N_H(P)\) for a Sylow \(p\)-subgroup \(P\).
Then \(P\triangleleft T\) and
\[
                    T=P\rtimes(V\rtimes A),
\]
where \(V\) is nilpotent, every nonidentity element of \(A\)
acts freely on \(V^\#\), and \(V'\) centralizes \(P\).

## 1. Normality of the Sylow subgroup

Let \(N=O_{p'}(H)\). Choose a Sylow \(p\)-subgroup \(P\le H\)
normalized by \(A\) and containing \(B\). Indeed \(A\times B\)
lies in a Hall subgroup of \(T\) at \(\pi(A)\cup\{p\}\),
and its intersection with \(H\) gives such \(P\).
By the length assumption, \(PN\triangleleft H\).

Choose \(x\in A\) of prime order \(q\). The action of \(x\)
on \(N^\#\) has no fixed points. Thus \(N\) is nilpotent by
[the solvable fixed-point-free theorem](../B2/thompson.md).
Let \(\rho\) be the action of \(T\) on the product of the
elementary abelian Frattini quotients \(N_s/\Phi(N_s)\) of
the Sylow factors \(N_s\) of \(N\). We have \(\rho(N)=1\).
On each quotient \(x\) has zero fixed space by coprime
lifting. By [the fixed-vector lemma](length-one.md#1-a-fixed-vector-lemma)
applied to the image of \(P\) on this quotient, \(x\)
centralizes that image. The acting group there is nilpotent
of \(p\)-power order prime to \(s\), and \(q\) is distinct
from \(p,s\). It follows that \(x\) centralizes \(\rho(P)\).
Again by coprime lifting,
\[
                   Z=\rho(P)=\rho(C_P(x))=\rho(B).                 \tag{1}
\]
In particular \(A\) centralizes \(Z\).

Choose a Hall \(p'\)-subgroup of \(T\) containing \(A\),
and let \(V\) be its intersection with \(H\). Then \(H=PV\)
as a product of sets, by the orders, and \(A\) normalizes
both factors. For \(u\in P,v\in V,a\in A\), equation (1) gives
\[
                \rho((uv)^{-1}(uv)^a)=\rho(v^{-1}v^a).
\]
Since \(H=[H,A]\), this proves \(\rho(H)=\rho(V)\), a
\(p'\)-group. Thus \(Z=1\).

A coprime action on a finite \(s\)-group that is trivial
on the Frattini quotient is trivial. Indeed the centralizer
of the acting group maps onto the quotient by coprime
lifting, and a proper subgroup is contained in a maximal
one containing the Frattini subgroup. Applying this to
each \(N_s\) gives \([P,N]=1\). Hence \(P\) is characteristic
as the unique Sylow at \(p\) in \(PN\), which is normal
in \(T\), proving normality.

## 2. The action of the remaining Hall subgroup

Normality gives the asserted decomposition with the
subgroup \(V\) above. Since \(C_H(a)=B\) for
\(a\in A^\#\), every such \(a\) acts freely on \(V^\#\).
In particular \(V\) is nilpotent by the same solvable
fixed-point-free theorem.

Let \(I\) be the image of \(V\) on \(P/\Phi(P)\).
The action of \(A\) is free on \(I^\#\) by coprime lifting.
If \(I\) is nonabelian, let \(L=I'\cap Z(I)\ne1\), as
\(I\) is nilpotent. Over a finite splitting field choose
a nontrivial \(L\)-weight on \(P/\Phi(P)\), possible since
\(L\) is abelian of order prime to \(p\) acting faithfully.
Its orbit under \(A\) has size \(|A|\), since
\([L,a]=L\) for every \(a\in A^\#\).

The weight space maps injectively into the \(A\)-fixed space
by summing translates over \(A\), since the translates lie
in distinct weight spaces and projection onto the original
one recovers the vector. But the \(A\)-fixed space has
dimension at most one by \(C_P(A)=B\), coprime lifting and
invariance of dimension on extension of scalars. Hence the
chosen weight space is a line. It is \(I\)-invariant because
\(L\) is central in \(I\). Therefore \(I'\) acts trivially
on it, contradicting the nontrivial \(L\)-weight.

This gives \(I'=1\), so \(V'\) acts trivially on the
Frattini quotient of \(P\), hence on \(P\) as in §1.
\(\square\)

## 3. Application to the reciprocal pair

In [the reciprocal pair theorem](kappa-pair.md), suppose
\(V_0=1\), so \(T=D_T\rtimes A\) with \(B\) of prime order.
The lemma applies with \(H=D_T\) by
[the Hall theorem, §3](sigma-core.md) and
[length one](length-one.md). If \([P,V]\ne1\), take the
normal Hall subgroup \(Y=P\) and the inner group \(V\).
Otherwise \(D_T=P\times V\) is nilpotent. Take \(Y=D_T\)
and the inner group trivial in that case. Either choice
has
\[
                C_Y(a)=B\le T''\qquad (a\in A^\#)
\]
by the reciprocal pair theorem.

Thus the pair, whenever present, satisfies all the data of
[the configuration theorem, §1](configuration.md). When
\(V_0\ne1\), simply use \(Y=D_T,\ V=V_0\). In both cases
\(X=D_S\) on the first side. Every maximal subgroup is
ordinary or conjugate to \(S,T\), by the definition of
\(\kappa\) and the two-class assertion. The normalizer tests
hold since each tested subgroup is nontrivial and proper,
so its normalizer is proper by simplicity. If no pair occurs,
all maximal subgroups are ordinary and the same argument
applies. The configuration theorem therefore excludes a
minimal simple group of odd order.

## 4. Arithmetic cost and source comparison

The representation \(\rho\) uses only characteristic
subgroups and Frattini quotients of an explicit finite
table. Its action image has size bounded by \(|T|\).
The commutator calculation in §1 runs over triples in
the original table. In §2 only the central abelian group
\(L\) is diagonalized, over a finite field splitting
\(X^{|L|}-1\) as in [the nilpotent-core proof](core-reduction.md).
These are finite table and linear algebra constructions
in \(I\Sigma_1\). In comparison with
[the pinned witnessed configuration](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/TheWitnessedPConfiguration.lean),
the normal Hall subgroup here is chosen after locating a
common fixed subgroup of prime order. Only the action of
the inner complement on the nilpotent subgroup is required
to be abelian.
