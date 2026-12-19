# B1. Excluding an elementary pair of maximal subgroups

**Theorem.** Let \(G\) be a finite nonabelian simple group of odd
order with all proper subgroups solvable. It cannot satisfy the
following hypotheses.

1. There are distinct odd primes \(p,q\) and maximal subgroups
   \[
        S=P\rtimes(U\rtimes B),\qquad
        T=Q\rtimes(V\rtimes A).
   \]
   The groups \(P,Q\) are elementary abelian of orders \(p^q,q^p\).
   We have \(A=C_P(B)\), \(B=C_Q(A)\), of orders \(p,q\) respectively.
2. The groups \(U,V\) are nontrivial abelian of orders respectively
   prime to \(p,q\). The action of \(B\) on \(U^\#\) is free and
   \(U\rtimes B\) acts irreducibly on \(P\), with \(U\) acting
   nontrivially. Interchanging \(S,P,U,B\) with \(T,Q,V,A\)
   gives the reciprocal assumptions.
3. For each nontrivial elementary abelian subgroup \(D\), the
   normalizer \(N_G(D)\) lies in some conjugate of \(S\) or \(T\),
   or in a split Frobenius maximal subgroup in the sense of
   [the noncovering proof](odd-order.md).

In particular the third condition holds if every other conjugacy
class of maximal subgroups is split Frobenius. The condition also
applies to the normalizer of any nontrivial prime-power subgroup
\(J\). It suffices to take \(D\) to be the characteristic subgroup
of its center killed by the underlying prime. This subgroup is
nontrivial by the class equation, and \(N_G(J)\le N_G(D)\).
We call a maximal in one of the indicated classes an allowed maximal.

The [maximal-intersection theorem](../B4/MaximalIntersections.md)
proves that condition 3 follows from the same test on Sylow subgroups
and their largest nontrivial intersections. The
[nilpotent-core reduction](core-reduction.md) gives a version of
the theorem with weaker initial conditions on the two maximal
subgroups.

This is a conditional structural exclusion with a proof in the
paper framework of first-order \(I\Sigma_1\). The
[configuration theorem](configuration.md) produces the pair
in the case in which the present result is needed. The proof
uses [the reciprocal character estimate](paired-characters.md),
[the supporting character bounds](support-characters.md) and
[the field obstruction](paired-field.md). It derives the supporting
subgroups, their order restrictions and the required normalizing
action. It requires no general character coherence theorem.

## 1. Initial normalizers and trivial intersections

Interchange the two subgroups to arrange \(q<p\). All orders are
odd, and freeness gives \(q\nmid |U|,\ p\nmid |V|\) as well.
Use right conjugation \(X^z=z^{-1}Xz\). Say a subgroup has trivial
intersections outside \(M\) if \(X\cap X^z=1\) whenever \(z\notin M\).
Put
\[
 C=C_U(P),\quad C'=C_V(Q),\quad F=P\times C,\quad K=Q\times C',
 \qquad c=|C|,\quad c'=|C'|,\quad u=|U/C|,\quad v=|V/C'|.
\]

By maximality and simplicity \(N_G(P)=S\), \(N_G(Q)=T\).
Both \(P,Q\) are Sylow subgroups of \(G\). Indeed a strictly larger
prime-power group containing one would enlarge it already in its
normalizer by normalizer growth. We use this observation repeatedly.

For a split Frobenius maximal \(L=H\rtimes E\), the kernel \(H\)
is nilpotent and the Sylow subgroups of \(E\) are cyclic by
[the noncovering proof, Lemmas 2.2–2.3](odd-order.md).
The Sylow subgroups of \(H\) are Sylow in \(G\) and have normalizer
\(L\), by the proof of Lemma 3.1 there, which uses just maximality
and simplicity. Neither \(S\) nor \(T\) can be split Frobenius.
For example \(P\) is a noncyclic Sylow subgroup of \(S\), so would
lie in its kernel. Then \(B\) centralizing \(A\ne1\) would lie in
the kernel as well, and hence centralize \(P\) by nilpotence,
contrary to \(C_P(B)=A<P\). Also \(S,T\) are nonconjugate by their
different \(p\)-parts.

Thus \(p,q\nmid |H|\) for every split Frobenius maximal, by Sylow
conjugacy and the normalizers just determined. No such maximal
contains \(P\) or \(Q\). The only allowed maximal containing \(P\) is \(S\),
since no conjugate of \(T\) has sufficient \(p\)-part, and \(P\)
is the unique Sylow \(p\)-subgroup in \(S\). The reciprocal assertion
holds for \(Q\). For a prime-order \(x\in F^\#\cap F^z\) we have
\(P,P^z\le C_G(x)\le N_G(\langle x\rangle)\) by abelianness of
\(F\). An allowed maximal covering this normalizer must be \(S\),
so \(P^z=P\). Every nontrivial intersection has a prime-order
element. Thus a nontrivial intersection forces
\(z\in S\). This proves trivial intersections for \(F\), and
likewise for \(K\) outside \(T\). In particular these hold for
\(P,Q\) themselves.

## 2. Orders and actions

The hypotheses of [the reciprocal character estimate](paired-characters.md)
now hold, as \(G\) is perfect. We record all the resulting
possibilities for the two actions before constructing any further
subgroups. Put
\[
                m=(p^q-1)/(p-1),\qquad n=(q^p-1)/(q-1).
\]
On the \(T\) side necessarily \(c'=1,\ v=n\), with \(V\) acting by
field scalars. The \(S\) side has just the following possibilities.

* **Field.** \(c=1\), and \(U\) is a scalar group in the field of
  order \(p^q\), disjoint from the prime-field units. Its order is
  \(u=m\) when \(p\not\equiv1\bmod q\), and \(u=m/q\) otherwise.
* **Split.** \(q=3,\ p\equiv11\bmod12,\ c=1\), and \(U\) is the
  full group of diagonal matrices with square entries of determinant
  1 on three lines cycled by \(B\), so \(u=((p-1)/2)^2\).
* **Exceptional kernel.** \(p=5,\ q=3,\ c=7,\ u=31\), with the
  quotient \(U/C\) acting by field scalars.

Here and below a field action is on the additive group of that field.
To prove this list, use the dichotomy and witness argument of
[the field proof, §§2–3](paired-field.md). On either side the absence
of a witness already forces the full scalar order and trivial kernel.
With a witness, apply the reciprocal estimate (1). For \(T\) the
factor
\(\theta'=(p-2)(1-p^{1-q})/(p-1)\) is at least \(18/25\) for \(p=5\),
and at least \(40/49\) for \(p\ge7\). The split option would give
\(p/2^{p-1}>\theta'\), impossible since \(p/2^{p-1}\le5/16\).
In the field case
\[
       c'(n/v)<p\,q/((q-1)\theta')<2p+1.
\]
The last bound is \(125/12<11\) for \(p=5,\ q=3\) on the intermediate
quantity, and for \(p\ge7\) it follows from \(\theta'>3/4\).
Every prime \(r\mid n\) is \(1\bmod 2p\), since the order of \(q\)
modulo \(r\) is \(p\) unless \(r\mid q-1\), in which case \(r\mid p\),
impossible for \(q<p\). Also \(c'\equiv1\bmod 2p\) by freeness.
This gives \(c'=1,\ v=n\).

On the \(S\) side use
\(\theta=(q-2)(1-q^{1-p})/(q-1)\). For \(q\ge5\),
\(\theta>2/3\), excluding the split case by \(q/2^{q-1}\le5/16\).
For \(q=3\), \(\theta\ge40/81\). In the split case
\(u\mid ((p-1)/2)^2\), since odd-order diagonal entries are squares
and the first two coordinates determine the last. The estimate
\(u/c>40p^2/243\) forces \(c=1\) and equality in this divisibility.
Thus we have the entire indicated diagonal group. Since \((p-1)/2\)
is odd and prime to 3, \(p\equiv11\bmod12\).

In the field case write \(d=m/u\). With a witness we have
\[
                     cd<q p/((p-1)\theta).
\]
Every prime dividing \(m\) either equals \(q\) or is \(1\bmod2q\)
by the same order argument. Also \(c\equiv1\bmod2q\). For \(q\ge5\)
the bound is at most \(7q/4\), so \(c=1,\ d\in\{1,q\}\).
For \(q=3,\ p\ge11\) the bound is less than 7, giving the same
conclusion. For \(p=7,\ q=3\) it is less than 8 and \(m=57\), so
\(3\mid d\) by \(3\nmid u\), leaving only \(d=3,\ c=1\).
For \(p=5,\ q=3\) it is less than 8 and \(m=31\), leaving \(d=1\)
and \(c\in\{1,7\}\). Finally, \(q\mid m\) exactly when
\(p\equiv1\bmod q\) by reduction modulo \(q\), and \(q\nmid u\).
This proves the list.

We shall use
\[
              u>p,\qquad v>2p q^2,\qquad qv>pu,
              \qquad v>p^2q^2\quad(p\ge7).                          \tag{1}
\]
The first follows from the list. For \(p\ge7\),
\(q^{p-3}\ge3^{p-3}>p^2\) by induction, proving both size claims
on \(v\). For \(p=5\) use \(v=121\). To see \(qv>pu\), it suffices
that \(q^p/p^q>p/(p-1)\), since \(u\le m\).
For fixed \(q\) the ratio \(q^k/k^q\) increases for \(k\ge q\),
by \((1+1/k)^k<3\le q\). The binomial expansion bounds the left
side of this last elementary inequality by the finite factorial
sum, with \(j!\ge2^{j-1}\) for \(j\ge1\). At \(k=q+2\) the ratio
is \(243/125\) for \(q=3\) and is greater than \(q^2/9\) for
\(q\ge5\), since \((1+2/q)^q<(1+1/q)^{2q}<9\). These lower bounds
exceed \(p/(p-1)\).

## 3. Overgroups containing \(UB\) or \(VA\)

We give a few uniform facts for later use.

**Lemma 3.1.** A maximal subgroup containing \(UB\) cannot be a
conjugate of \(T\). If it is a conjugate of \(S\), then \(U\) can be
carried to the corresponding copy of \(U\) there by conjugation
within the maximal subgroup. The reciprocal assertions hold for \(VA\).

*Proof.* In \(T^z\), \(B\) would belong to \(Q^z\), giving
\(U=[U,B]\le Q^z\), impossible. In \(S^z\), \(U\) maps into \(U^z\)
in the quotient by \(P^z\), since its order is prime to \(p,q\).
It maps onto \(U^z\) by orders. A complement in \(P^z U^z\) to
\(P^z\) is conjugate by \(P^z\) to \(U^z\). For clarity, its action
on the translation space \(P^z\) by affine transformations has a
fixed point, the average of the orbit of 0, since \(p\nmid |U|\).
Conjugate this point to 0. \(\square\)

In particular, let \(R\) be characteristic in \(U\) and satisfy
\(C_P(R)=1\). If \(N_G(R)\) is in a conjugate of \(S\), then
\(N_G(R)=UB\). Indeed by Lemma 3.1 the corresponding translation
space also has no \(R\)-fixed vector. A translation normalizing
\(R\) must centralize it, by taking the commutator in the intersection.
Thus the normalizer injects into the quotient of order \(|UB|\)
and already contains \(UB\). The same holds reciprocally.

**Lemma 3.2.** If \(UB\le L=H\rtimes E\) for a split Frobenius
maximal \(L\), then \(U\le H\), and we can take \(B\le E\). With
this choice
\[
                E=B\quad\text{or}\quad E=B\times A^y
                           \quad\text{for some }y\in Q.              \tag{2}
\]
If \(c=1\), the reciprocal statement holds for \(VA\), with \(A\)
and \(B^y,\ y\in P\).

*Proof.* The image of \(U\) in \(L/H\) is abelian, hence cyclic by
[the noncovering proof, Lemma 2.3](odd-order.md). The image of
\(B\) has order \(q\) since \(q\nmid |H|\). On each Sylow subgroup
of that cyclic image it acts trivially by the same lemma, so
\(U=[U,B]\le H\). Conjugate \(E\) by a member of \(H\) to contain
\(B\), using Lemma 2.1 there.

Every prime-order subgroup of \(E\) is normal in \(E\). Indeed take
a maximal normal cyclic subgroup \(Z\) of the solvable group \(E\).
Its centralizer equals \(Z\). Otherwise take a minimal nontrivial
normal subgroup of \(E/Z\) inside \(C_E(Z)/Z\). It is elementary
abelian by solvability and cyclic since the Sylow subgroups of the
quotient are cyclic. Its preimage is abelian, being cyclic modulo a
central subgroup, and hence cyclic, contradicting maximality.
A prime-order element of \(E\) centralizes every Sylow subgroup
of \(Z\), by Lemma 2.3 for different primes and cyclic Sylows for
the same prime. Thus it belongs to \(Z\), proving normality.

Consequently \(E\le N_G(B)\). The trivial intersections of \(Q\)
give \(N_G(B)\le T\), and the field action of \(V\) gives
\(N_G(B)=QA\), since only a prime-field scalar can preserve the
line \(B\) and \(V\) intersects the prime-field units trivially.
Thus \(B=Q\cap E\) by cyclic Sylows and elementary abelianness of
\(Q\). The image in \(QA/Q\) has order 1 or \(p\), and in the
second case a Sylow \(p\)-subgroup of \(E\) is some \(A^y\), \(y\in Q\).
It commutes with \(B\). This proves (2). For the reciprocal assertion
one uses \(N_G(A)=PB\) when \(c=1\). The line stabilizer in \(U\)
is trivial in the scalar case, and in the split case a \(B\)-fixed
vector has all coordinates nonzero and any diagonal element
preserving its line is a scalar of cube 1 in \(U\), hence trivial.
\(\square\)

**Corollary 3.3.** In Lemma 3.2 the case \(E=B\times A^y\) is
impossible whenever \(U\) is characteristic in \(H\).

*Proof.* Take \(1\ne s\in A\). Then \(t=y^{-1}sy\) normalizes
\(U\) and acts freely on \(U^\#\), and \(s\) normalizes the abelian
\(p'\)-group \(Q\). The estimate (R) is supplied by
[the reciprocal character estimate](paired-characters.md), and
[the field proof, Theorem 1](paired-field.md) gives a contradiction.
\(\square\)

## 4. Eliminating the exceptional and split actions

If \(J=PU\) has trivial intersections outside \(S\), the second
construction in [the character bounds, §2](support-characters.md)
supplies a family with \(H=U/C,\ h=u,\ e=q\). This is impossible
by Proposition 5.2 there. We prove that these trivial intersections
hold in both cases under consideration.

**Exceptional kernel.** The abelian \(U\) has order \(7\cdot31\).
Let \(D_0\) be its subgroup of order 31. Then \(C_P(D_0)=1\).
Take an allowed maximal overgroup of \(N_G(D_0)\), which contains \(UB\).
A split Frobenius overgroup \(L\) would put \(U\) into its kernel
by Lemma 3.2. But \(C\) of order 7 is normal in \(S\), hence has
normalizer \(S\) and is Sylow in \(G\) by normalizer growth.
It would be a Sylow subgroup of that kernel with normalizer \(L\),
impossible. Thus Lemma 3.1 gives \(N_G(D_0)=UB\). A nonidentity
intersection of \(J\) and \(J^z\) contains an element of order
\(5,7\) or 31. In the first two cases the element belongs to both
\(F\) and \(F^z\), so \(z\in S\). In the third, every order 31
subgroup of \(J\) is \(J\)-conjugate to \(D_0\), and
\(N_G(D_0)\le S\) again gives \(z\in S\).

**Split action.** Put \(a=(p-1)/2\) and fix a prime \(r\mid a\).
Let \(R\) be the Sylow \(r\)-subgroup of \(U\). It is a product of
two cyclic groups of order the \(r\)-part of \(a\).
The subgroup of \(R\) killed by \(r\) is a plane over \(\mathbb F_r\).
On that plane there are exactly three order \(r\) subgroups with
nonzero fixed vectors in \(P\), one per diagonal entry that can be 1.
They are distinct since two entries 1 force the third to be 1,
and each such subgroup fixes a full coordinate line. Call these
three subgroups singular. In contrast \(C_P(R)=1\).

For a singular subgroup \(D_0\), the only allowed maximal containing
\(C_G(D_0)\) is \(S\). Such a maximal exists by applying the test
to \(N_G(D_0)\). Indeed this centralizer contains \(U\) and a
nontrivial \(p\)-subgroup of \(P\). No conjugate of \(T\) has order
divisible by \(r\), since \(r<p,\ r\ne q\) and every prime of \(v\)
exceeds \(2p\). If a split Frobenius maximal contained the centralizer,
the noncyclic abelian \(R\) would lie in its kernel. To see this,
an element outside the kernel belongs to a conjugate complement
and its centralizer lies in that complement, by the free action on
the kernel. Every abelian subgroup of the complement is cyclic.
The \(p\)-subgroup centralizing \(D_0\) would now lie in the kernel
as well, contradicting Section 1. Finally a conjugate of \(S\)
meeting \(P\) at a nontrivial \(p\)-element equals \(S\) by the
trivial intersections of \(P\). In particular any element of \(G\)
carrying a singular subgroup to another singular subgroup normalizes
\(S\) and belongs to \(S\).

We claim \(N_G(R)=UB\). By Lemma 3.1 and its consequence it suffices
to rule out a split Frobenius maximal \(L=H\rtimes E\) containing
the normalizer. Suppose there is one. By Lemma 3.2, \(U\le H\).
Write \(R_*\) for the Sylow \(r\)-subgroup of \(H\). If
\(R<R_*\), take \(g\in N_{R_*}(R)\setminus R\) by normalizer
growth. Then \(g\notin S\), since \(R_*\cap S=R\) by the
Sylow order in \(S\). On the \(r+1\) lines of the plane in \(R\)
the cyclic \(r\)-group generated by \(g\) acts either trivially or
with one orbit of length \(r\) and one fixed line. Some power
\(g^i,\ 1\le i<r\), carries a singular line to a singular line.
For a fixed singular line take \(i=1\), and otherwise use two
singular lines in the orbit of length \(r\). This puts \(g^i\)
and hence \(g\) in \(S\), a contradiction.

Thus \(R_*=R\). The remaining Sylow factors of \(H\) centralize
each singular line, so they lie in \(S\). Hence \(H\le S\).
Its order is prime to \(p,q\), and it contains \(U\), forcing
\(H=U\). If \(E=B\) then \(L=UB<S\), contrary to maximality.
The other possibility of Lemma 3.2 contradicts Corollary 3.3.
This proves the claim. It also makes \(R\) Sylow in \(G\), by
normalizer growth.

For every element \(x\) of order \(r\) in \(R\) we have
\(C_G(x)\le S\). Indeed take an allowed maximal containing
\(N_G(\langle x\rangle)\), hence containing \(C_G(x)\) and \(U\).
As above, \(T\) and its conjugates are
excluded. In a split Frobenius maximal the noncyclic abelian \(R\)
would be in the kernel and, being Sylow in \(G\), have that maximal
as normalizer, contrary to \(N_G(R)=UB<S\). In a conjugate of \(S\)
the subgroup \(U\) must be conjugate inside it to the corresponding
copy of \(U\), by the same averaging argument as in Lemma 3.1.
But \(N_G(U)\le N_G(R)\le S\), so that conjugate of \(S\) is \(S\).

If \(x,x^g\in R\) have order \(r\), the groups \(R^g,R\) are
Sylow subgroups in \(C_G(x^g)\) by abelianness. Adjusting \(g\)
on the right by a member of this centralizer gives an element of
\(N_G(R)\). Both the adjustment and the result lie in \(S\),
hence \(g\in S\). This holds for all \(r\mid a\). Every prime-order
element of \(PU\) is in \(P\) or can be conjugated into one of these
\(R\) by \(PU\). Applying this to an intersection with \((PU)^z\)
shows \(z\in S\) whenever the intersection is nontrivial. This
finishes the split case.

## 5. Finding the supporting subgroups in the field case

We now have \(C=C'=1\), and \(U,V\) are cyclic scalar groups.
In this case every split Frobenius maximal \(L=H\rtimes E\)
has kernel with trivial intersections outside \(L\).

To prove it, fix \(r\mid |H|\) and suppose two distinct Sylow
\(r\)-subgroups \(R_1,R_2\) of \(G\) have intersection \(D_0\ne1\)
of largest order for distinct pairs. An allowed maximal \(M\) containing
\(N_G(D_0)\) contains both \(N_{R_i}(D_0)>D_0\).
If \(M\) is split Frobenius with \(r\) in its kernel, both these
normalizers are in its unique Sylow \(r\)-subgroup, which is
Sylow in \(G\). The maximal intersection choice makes both \(R_i\)
equal to that subgroup, a contradiction. Otherwise the Sylow
\(r\)-subgroups of \(M\) are cyclic. For \(S,T\) and their conjugates
this uses \(r\ne p,q\) and the scalar groups. The cyclic
\(N_{R_1}(D_0)\) has \(D_0\) characteristic, so is self-normalizing
in \(R_1\), and thus equals \(R_1\). Now \(D_0\) is characteristic
in \(R_1\), whence \(N_G(R_1)\le M\). By Section 1 that normalizer is
a conjugate of \(L\), a maximal with \(r\) in its kernel. This again
contradicts the choice of case for \(M\).

Thus distinct Sylow subgroups at each prime of \(H\) intersect
trivially. A nontrivial intersection \(H\cap H^z\) would have a
prime-order element in a common Sylow subgroup of the two kernels,
forcing \(L=L^z\) by the normalizer assertion of Section 1.
Hence \(z\in L\). Also \(N_G(H)=L\) by maximality and simplicity.
The union of conjugates of \(H^\#\) is disjoint from
\(\mathcal F,\mathcal K,\mathcal W\) since \(p,q\nmid |H|\).
The first construction in
[the character bounds, §2](support-characters.md) therefore applies.

**On the \(S\) side.** For every prime \(r\mid u\), write \(D_r\)
for the unique subgroup of order \(r\) in \(U\). We have
\(C_P(D_r)=1\) by the scalar action. If every \(N_G(D_r)\le S\),
then \(PU\) has trivial intersections outside \(S\). Indeed each
order \(r\) subgroup of \(PU\) is \(PU\)-conjugate to \(D_r\)
by cyclic Sylows, and the order \(p\) case follows from trivial
intersections for \(P\). This contradicts Proposition 5.2 of
the character bounds by the second construction, as in Section 4.

So take \(r\) with \(N_G(D_r)\nleq S\). An allowed maximal overgroup must be
split Frobenius by Lemma 3.1 and its consequence. Lemma 3.2 puts
\(U\) in its kernel \(H\), with complement \(B\) or \(B\times A^y\).
The first possibility again contradicts Proposition 5.2, this time
by the first construction with \(h=|H|\ge u\). Consequently
\[
         U\le H,\qquad E=B\times A^y,\quad y\in Q,\qquad |E|=pq.
                                                                         \tag{2a}
\]
By Corollary 3.3, \(U\) is not characteristic in \(H\).
In particular \(H\) is noncyclic.

**On the \(T\) side.** Apply the reciprocal normalizer argument
to the order \(r\) subgroups of \(V\) for \(r\mid v\).
If all their normalizers are in \(T\), the subgroup \(QV\)
has trivial intersections outside \(T\). The second construction
then gives \(h=v,\ e=p\), contrary to Proposition 5.1 of
the character bounds. Otherwise a split Frobenius maximal has
kernel \(H_1\) containing \(V\), with complement \(A\) or
\(A\times B^z,\ z\in P\). The case \(e=p\) is again excluded
by Proposition 5.1. If \(H_1>V\), its order \(h_1\) and \(v\) are
both \(1\bmod 2p\) by freeness of \(A\). Hence \(h_1/v\ge2p+1\).
Proposition 5.1 excludes this too, with \(e=pq\). We have proved
\[
                     H_1=V,\qquad E_1=A\times B^z,\quad z\in P.       \tag{2b}
\]

## 6. Two disjoint supporting sets

Write \(e=pq\). The groups \(H,H_1\) of (2a) and (2b) are noncyclic
and cyclic, respectively. Their orders are coprime, since a common
prime would make their normalizers conjugate by Sylow conjugacy
and Section 1, hence their kernels conjugate by uniqueness.
Indeed the Frobenius kernel is the product of the normal Sylow
subgroups, as in [the noncovering proof, §3](odd-order.md).
In particular the two unions of conjugates of their punctured sets
are disjoint.

For \(p=5,\ q=3\), (2b) is already impossible. Its cyclic kernel of
order \(121\) has a characteristic subgroup of order 11, on whose
ten nonidentity elements a group of order 3 cannot act freely.
Thus \(p\ge7\), and \(v>e^2\) by (1).

We prove \(|H/H'|>e^2\). Suppose otherwise. Apply
[Lemma 4.1 of the character bounds](support-characters.md) to (2a)
with \(X=U,\ B_0=B\). Since \(H\) is noncyclic, \(u\) is a prime
and \(|H/H'|\ge u^2\). Moreover the proof of that lemma shows
that \(H\) is a group of prime-power order at the prime \(u\).
For \(q\ge5\), \(u\ge m/q>pq=e\) by \(p>q\). For
\(q=3,\ p\ge11\), \(u\ge(p^2+p+1)/3>3p\). These contradict
\(|H/H'|\le e^2\). The remaining pair \(p=7,\ q=3\) gives \(u=19\)
and \(e=21\). The only possible abelianization order in
\([19^2,21^2]\) is \(19^2\), but \(21\nmid19^2-1\), contrary
to freeness. This proves \(|H/H'|>e^2\).

The two supporting sets now contradict
[Lemma 6.1 of the character bounds](support-characters.md), since
both abelianizations exceed \(e^2\). This proves the theorem.
\(\square\)

## 7. Cost and exact remaining reduction

All arguments concern finite subgroup masks and quotient tables of
\(G\). For \(g=|G|\), the tests for normalizers, trivial intersections,
characteristicity and conjugacy can be run over \(2^g\) masks and at
most \(g^g\) maps on a subgroup. The argument about singular lines
uses \(r+1\) lines and at most \(r\) powers. The lower central series
used in Section 6 has at most \(g\) strict steps. Its scalar tests are
on vector spaces of size at most \(g\). Integers such as \(p^q,q^p\)
are already bounded by \(g\) in the hypotheses. The associated
character list and field computations have the primitive recursive
bounds given in the linked arguments. As in the arithmetic
manuscript, bounded searches and iterations carry the partial list
and a checked computation trace as an existential invariant.
This is an arithmetic paper proof, without an MM0 derivation.

For the pinned Axiom route, the pair and the assertion that all
other maximal subgroups have Type I appear in
[OrderedPairExclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/OrderedPairExclusion.lean).
The semidirect products, elementary orders and action hypotheses are
a subset of the two instances of the elementary core structure
assertion in
[TauThirteenTypeIStatements](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TauThirteenTypeIStatements.lean).
In its notation identify \(W_1=B,\ W_2=A\). Normal minimality
inside the elementary core gives exactly the irreducibility used
here. The source's
[TypeIMaximalSubgroupFrobenius](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIMaximalSubgroupFrobenius.lean)
would supply the split Frobenius assertion. Here that assertion
comes from [the ordinary theorem](ordinary.md) with the local
hypotheses verified in [the configuration theorem](configuration.md).

In particular the argument replaces the terminal uses of
[OrderedPairFullSupportingComplement](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/OrderedPairFullSupportingComplement.lean)
and [OppositeSupportingKernelEquality](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/OppositeSupportingKernelEquality.lean)
at this interface. It bypasses a full supporting-kernel equality on
the \(S\) side using the scalar action on the lower central quotients
and the last linear character parity argument. It does not establish
the general source results in isolation.

## 8. Exact checks

Run `node pair-check.mjs` in this directory. The results are in
[pair-results.txt](pair-results.txt). The script uses only Node.js.

* Integer cross multiplication checks the order and character
  inequalities for all 1,431 ordered odd prime pairs through 257,
  including both orientations of the estimate. It tests 7,899,707
  integral array costs and 214,650 nonlinear inequalities.
* Five matrix actions cover the full field on each side for
  \(p=5,q=3\), the exceptional order-seven kernel, the reduced
  field for \(p=7,q=3\), and the split case \(p=11,q=3\).
  The script enumerates the linear functional stabilizers,
  computes fixed-character inner products by integral cyclotomic
  coefficients, and compares returning cosets with the translation
  component of a group power. The two full fields have no regular
  witnesses. The other three examples have 744, 228 and 1,050.
* The script checks 221,380 multiplicity patterns, 1,008 unipotent
  matrices on six distinct prime characteristics and the two
  scalar weights in a class-two group of order \(7^6\) with an
  order-57 complement. In that group the order-three subgroup
  normalizes 114 nontrivial cyclic subgroups, all of order seven.

These examples are local groups and arithmetic data. The tests
neither construct the proposed ambient simple group nor check a
formal proof.
