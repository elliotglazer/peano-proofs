# Local groups, signalizers and uniqueness

This paper proves transfer theorems for finite local arguments in
\(I\Sigma_1\). A local argument passes among subgroups, their
normalizers, quotients and conjugates in a finite group. The central
issues are the choice of a common domain for induction, the passage
of hypotheses to smaller groups, and the group-theoretic steps that
reassemble local facts. Each theorem below specifies which finite
data suffice. None asserts that a bounded property holds merely
because the property can be tested.

The main applications are the rank-three step in
[Feit–Thompson local analysis](../FT/local-analysis/README.md) and
[elimination of odd cores](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddCores.md) in the even-order
case. The latter needs extra work on four-groups which have no
elementary abelian extension inside a given Sylow subgroup.
We use \(x^g=g^{-1}xg\), \(X^\#=X\setminus\{1\}\), and call a
subgroup of type \(C_p^2\) a plane and one of type \(C_p\) a
line. Rank at \(p\) is maximum elementary abelian dimension.

## 1. LG-01. Finite local calculations and induction

**Transfer theorem.** Fix a finite list of input group tables,
with their labelled subgroups, maps and actions. Arguments using
the following operations have a uniform finite interpretation in
\(I\Sigma_1\).

1. Pass to subgroups, quotients, sections, normalizers, centralizers,
   cores, commutators, characteristic subgroups specified by bounded
   tests, intersections and generated subgroups. Form transporter
   sets, fixed points, orbit and coset counts, actions by conjugation,
   and images of restrictions of the supplied maps.
2. Quantify over the subgroups and sections of one of the given
   groups, their elements, maps between the resulting finite sets,
   and fixed finite levels of families of such objects. Choose a
   least witness or an extremizer of a bounded numerical statistic.
   A family indexed by group elements or by all subgroups can have
   variable size.
3. Apply induction over any of these finite domains when the
   conclusion at a point is a finite test and the dependencies
   strictly decrease an explicitly ordered finite rank. Each
   local implication, including preservation of the hypotheses
   and the rank change, must be proved. A bounded cover of the
   next objects before making the inductive appeal also suffices,
   as in [Induction, I1–I4](Induction.md).

**Proof.** For a table of order \(n\) use \(2^n\) masks for subsets
and \(3^n\) pairs for nested subsets \(V\subseteq U\). Test group
closure and \(V\triangleleft U\) on the original table. Label each
coset by its least element and multiply representatives, then take
the least representative of their product coset. Conjugation, coset
sizes and the quotient map have explicit tables. A section of
\(U/V\) lifts by preimage to another such pair in the original
group. The identification sends the image of each \(u\) to its new
coset. Thus even an induction of variable depth through sections
does not enlarge the original list. Intersections and inverse images
commute with this identification. Forward images of intersections
need not do so unless the kernel is handled. In particular a fixed
coset need not have a fixed representative without an extra argument
such as LG-02.

Adjoin products and inverses until stable, with at most \(n\)
strict increases, to compute a generated subgroup. A descending
core or series likewise has at most \(n\) strict decreases.
Solvability is tested by iterating derived subgroups to \(1\) or
stability. A prime-power or Hall condition uses integer division
at the primes through \(n\). In particular the \(p\)-core is the
join of the normal \(p\)-subgroups. Successive products of normal
\(p\)-subgroups are normal \(p\)-subgroups by the product formula,
so this join has the defining property. The same proof applies at
a set of primes. A specified \(p\)-rank is tested by commuting
order-\(p\) elements and their generated orders. For actions on
an \(m\)-element set use at most \(m^m\) maps per group element
and check the action equations. Restriction, preimage, composition
and the kernel have finite tables. A fixed number of passages to
permutation groups, automorphism groups and spaces of masks gives
a fixed composition of primitive recursive bounds.

For induction, scan the rank list in order. The invariant records
a finite list of verified conclusions through the current rank and
the computation traces for the tests, including negative results.
All quantifiers on entries in a completed trace are bounded. A
single existential code for the list and traces therefore suffices
for induction. Ties require either simultaneous proof or a specified
secondary order. This proves the theorem. In particular a minimal
counterexample **among sections of one group** requires only the
displayed list. To use all groups up to \(n\) instead, the separate
list of \(\sum_{j=1}^n j^{j^2}\) binary operations suffices. Neither
rule licenses minimization over an unbounded classification
predicate.

The elementary group facts below use the finite Sylow and orbit
arguments. For example if \(|H|=q^a m\) with \(q\nmid m\), let
\(H\) act by left translations on subsets of size \(q^a\).
Their number is \(m\bmod q\) by comparing the coefficient of
\(X^{q^a}\) in \((1+X)^{q^a m}\) over \(\mathbb F_q\).
A stabilizer of index prime to \(q\) acts freely on the elements
of its subset, so has order exactly \(q^a\). Acting on its cosets
then gives containment and conjugacy of \(q\)-subgroups.
A proper subgroup \(U\) of a \(q\)-group \(P\) has
\(N_P(U)>U\), by counting the \(U\)-fixed cosets in \(P/U\).
For solvable Hall subgroups see the finite proof in
[Hall](../FT/finite-reasoning/Hall.md).

## 2. LG-02. Coprime fixed groups and factorization

Let a \(p\)-group \(A\) act on a \(p'\)-group \(H\).
Every invariant coset of an invariant subgroup has a fixed
representative by its cardinality modulo \(p\). For \(A\)-invariant
subgroups \(K,L\), a fixed element of \(KL\) has an invariant set
of \(|K\cap L|\) factorizations, and hence a fixed factorization.
Thus \(C_{KL}(A)=C_K(A)C_L(A)\) even for a product of sets.

At any prime \(s\mid |H|\) there are \(A\)-invariant Sylows,
since their number divides \(|H|\). Between two of them the
transporter is an invariant coset of a normalizer. Thus they are
conjugate by \(C_H(A)\). Every invariant \(s\)-subgroup is in an
invariant Sylow. Otherwise a maximal invariant \(s\)-subgroup
through it grows in its normalizer by taking an invariant Sylow
there, using the normalizer condition in an ordinary Sylow.

**Order and generation.** Let \(A\) be elementary abelian of
dimension \(d\ge2\), and let \(\mathcal F\) be its hyperplanes.
Then
\[
  |H|\,|C_H(A)|^{|\mathcal F|-1}
      =\prod_{F\in\mathcal F}|C_H(F)|,\qquad
  H=\langle C_H(F):F\in\mathcal F\rangle .                    \tag{1}
\]
There is no solvability hypothesis here.

To prove this, first take an elementary abelian \(s\)-group,
written additively. The averaging operators
\(e_D=|D|^{-1}\sum_{a\in D}a\) are projections onto the fixed
spaces. For distinct hyperplanes \(F,T\) we have
\(e_F e_T=e_A\). Thus \(e_A\) and all \(e_F-e_A\) are pairwise
orthogonal idempotents. They sum to the identity. Indeed there
are \(m=(p^d-1)/(p-1)\) hyperplanes, and each nonidentity
\(a\in A\) belongs to \(l=(p^{d-1}-1)/(p-1)\) of them, by
counting nonzero linear forms up to scalar. In
\(\sum_F e_F-(m-1)e_A\) the coefficient of such \(a\) is zero
by \(m-1=pl\), and that of the identity is one.
Dimensions give (1), with a direct-sum proof of generation.
No splitting field is needed.

For a nontrivial \(s\)-group use the characteristic subgroup
of its center killed by \(s\) and then the smaller quotient.
Fixed cosets lift, so each fixed subgroup order multiplies and
generation lifts from kernel and quotient. For general \(H\)
choose an \(A\)-invariant Sylow \(S\) at \(s\). For **every**
\(D\le A\), \(C_S(D)\) is Sylow in \(C_H(D)\). Indeed a Sylow
of the latter extends to a \(D\)-invariant Sylow of \(H\), which
can then be conjugated to \(S\) by \(C_H(D)\). Formula (1)
at \(S\) proves equality of the \(s\)-parts of the two sides
at \(H\). Generation at \(S\) puts a full Sylow at each prime
in the generated group, proving (1) at \(H\).

**Factorization test.** If \(K,L\le H\) are \(A\)-invariant and
\(C_H(F)=C_K(F)C_L(F)\) for each hyperplane, then \(H=KL\).
Multiply the equalities of cardinalities and apply (1) to
\(H,K,L,K\cap L\). The result is
\[
  |H|\,|C_H(A)|^{m-1}
       = |KL|\,|C_K(A)C_L(A)|^{m-1}.
\]
Each right-hand factor is at most its counterpart, so both are
equal. In dimension two the exponent is \(p\), and the
hyperplanes are the \(p+1\) lines. In dimension three generation
uses the planes, and any one plane also gives generation by
centralizers of its lines.

## 3. LG-03. Balance from a self-centralizing core

Call \(H\) constrained at \(p\) here if for
\(U=O_{p'}(H)\), \(\bar H=H/U\),
\(Q=O_p(\bar H)\), we have \(C_{\bar H}(Q)\le Q\).
The condition holds for solvable \(H\). Indeed in a solvable
group the product \(D\) of the normal prime-power cores contains
its centralizer. Otherwise take a minimal nonidentity normal
subgroup inside \(C(D)/Z(D)\) of the group modulo \(Z(D)\).
It is elementary abelian at some prime \(r\), by solvability and
minimality. Its preimage is a Sylow \(r\)-subgroup times the
central \(Z(D)\), so its Sylow is unique and normal in the whole
group. This forces the preimage into \(D\cap C(D)=Z(D)\).
In \(\bar H\) the product \(D\) is \(Q\).

**Lemma.** In a constrained group, for every \(p\)-subgroup \(B\),
\[
                       O_{p'}(C_H(B))=C_U(B).                  \tag{2}
\]
Hence if \(C_G(a)\) is constrained at \(p\) for each element of
order \(p\), the groups \(Y_a=O_{p'}(C_G(a))\) satisfy
\(C_{Y_a}(b)=C_{Y_b}(a)\) for commuting elements of order \(p\).

**Proof.** For commuting actions of a \(p\)-group \(B\) and a
\(p'\)-group \(J\) on a \(p\)-group \(R\), suppose \(J\) fixes
\(C_R(B)\) pointwise. Then \(J\) fixes \(R\) pointwise. In
the abelian case the kernel of the \(J\)-average has no nonzero
\(J\)-fixed element. It is \(B\)-stable, so if nonzero it would
have a nonzero \(B\)-fixed element, impossible. For general \(R\)
first apply this argument to its center. If \(xZ(R)\) is
\(B\)-fixed, then \(x^{-1}x^j\) is \(B\)-fixed, since each
difference for \(B\) lies in the center fixed by \(J\).
Consequently \(j\) fixes its own difference. Iterating through
its order gives \(x^{-1}x^j=1\) by coprimality. This shows the
hypothesis in \(R/Z(R)\), so induction gives trivial action
on that quotient and the same difference argument finishes.

By LG-02 the map \(C_H(B)\to C_{\bar H}(\bar B)\) is onto.
The image \(J\) of the left side of (2) is normal there and
centralizes the normal \(p\)-subgroup \(C_Q(\bar B)\) by coprime
orders. The preceding argument on \(Q\) now gives
\(J\le C_{\bar H}(Q)\le Q\), hence \(J=1\). The reverse inclusion
is immediate. Finally \(C_{Y_a}(b)\) is normal of order prime
to \(p\) in \(C_G(a)\cap C_G(b)\). Apply (2) in \(C_G(b)\)
and then exchange \(a,b\).

This supplies the balance calculation for both the odd and the
even application. In the latter one needs the local implication
from absence of components to the displayed constraint, or the
constraint itself. Solvability of the entire involution centralizer
is unnecessary.

## 4. LG-04. The odd-prime normalizer and its obstruction

For a nontrivial \(q\)-group \(T\) put
\[
 D(T)=\bigcap\{L\le T:L\text{ abelian of maximum order}\}.
\]
It is characteristic and contains \(Z(T)\). Write \(J_{24}\)
for the semidirect product of the quaternion group of order eight
by an element of order three cycling three suitable generators
\(i,j,k=ij\). Equivalently this is \(\mathrm{SL}_2(3)\).
For example on the plane over \(\mathbb F_3\) take
\[
 i=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
 j=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
\]
Their squares are \(-I\) and they anticommute. Conjugation by
the upper unitriangular matrix of entry \(1\) permutes the
three pairs \(\{\pm i\},\{\pm j\},\{\pm ij\}\) in a 3-cycle,
as direct multiplication shows. Changing the signs and the
order of the generators identifies this action with the one
above. These matrices generate a subgroup of order \(24\),
the order of \(\mathrm{SL}_2(3)\).

**Normalizer theorem.** If \(H\) is solvable, \(q\) is odd
and \(T\in\operatorname{Syl}_q(H)\) is nontrivial, then
\[
             H=O_{q'}(H)N_H(D(T))                              \tag{3}
\]
provided \(q\ge5\) or \(H\) has no section isomorphic to
\(J_{24}\).

Here is the proof, specifying the precise scope of the linear
step and using the finite [replacement and lifting argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Normalizer.md)
for the rest. In any linear image of a section over \(\mathbb F_q\)
a quadratic element \(x=1+N,\ N^2=0\), centralizes each
\(r\)-subgroup it normalizes at \(r\ne q\). At \(q\ge5\)
this is [Normalizer, §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Normalizer.md). The three operators
there isolate four terms indexed by distinct residues \(0,1,2,3\).
At \(q=3,\ r\) odd the prime-field proof is
[Three, §§1–2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Three.md). Both arguments allow abelian
\(r\)-subgroups, including \(r=2\).

**The exceptional linear calculation.** Let \(q=3,\ r=2\)
and choose a minimal \(x\)-invariant 2-subgroup \(L\) moved by
\(x\). By the abelian calculation \(L\) is nonabelian.
The element \(x\) fixes \(Z(L)\), \(L'\) and \(L^2\) pointwise,
since these are proper characteristic subgroups, with \(L^2\)
denoting the subgroup of squares. Also \([L,x]=L\), since
otherwise the differences would be fixed by \(x\) and have
cube one. On each fixed normal subgroup the conjugations by
\(t,t^x\) agree for \(t\in L\), so the subgroup is central.
Consequently \(L/Z(L)\) is elementary abelian, and \(x-1\)
is onto on it. Every proper invariant subspace is fixed by
minimality, hence zero. Since \(x^2+x+1=0\) on this space,
it has dimension exactly two. Dimension one would make \(L\)
abelian.

Choose \(y=t^{-1}t^x\notin Z(L)\) and put \(z=y^x\). Their
images form a basis. Thus \(c=[y,z]\) is central nontrivial
of order two. The three members \(y,z,z^x\) have the same
central square \(d\). Telescoping gives \(yzz^x=1\), so
\(d^{-1}=(yz)^2=d^2 c\). As \(d\) has 2-power order,
\(d=c\). It follows that \(y,z\) generate a quaternion subgroup
of order eight and \(x\) cycles \(y,z,(yz)^{-1}\).
Replacing both \(y,z\) by their negatives, meaning multiplication
by \(c\), gives the cycle \(cy,cz,yz\). Together with \(x\)
this is \(J_{24}\), a subgroup of a section of \(H\), contrary
to the hypothesis. This is the only extension needed to pass
from abelian Sylow 2-subgroups to the stated section exclusion.

For clarity, the remaining steps of the argument are as follows.

* In a solvable linear group, pass to the direct sum of its
  irreducible factors. The kernel is its \(q\)-core, by fixed
  vectors for a normal \(q\)-group and unitriangularity of
  the kernel. A quadratic element centralizes every other
  normal prime-power subgroup in the image. Self-centralization
  of their product from LG-03 makes the image of the element
  trivial.
* For \(B\triangleleft H\) a \(q\)-group put
  \(K_B/C_H(B)=O_q(H/C_H(B))\). Any abelian \(A\le H\)
  normalized by \(B\) lies in \(K_B\). Indeed
  \([[B,a],a]=1\) for \(a\in A\). Apply the linear result on
  \(B/\Phi(B)\), where \(\Phi(B)=B^q B'\). The kernel in
  \(\operatorname{Aut}(B)\) acts freely on lifts of a fixed
  basis and has \(q\)-power order. Every lift generates since
  every maximal proper subgroup has index \(q\) and contains
  \(\Phi(B)\).
* Assume \(O_{q'}(H)=1\), so \(Q=O_q(H)\) is self-centralizing.
  If \(D=D(T)\) is not normal, put \(K=\bigcap_{h\in H}D^h\)
  and choose \(K<X\le D\) with \([X,T]\le K\), by the center
  of \(T/K\). Then \(X\le K_Q=Q\). Its normal closure \(B\)
  satisfies \([B,Q]\le K,\ [K,B]=1\) and \(B\nleq D\).
  The [replacement lemma, §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/Normalizer.md) gives a
  maximum abelian \(A\le T\) normalized by \(B\) and missing
  \(B\). Its hypotheses are \(q\) odd and
  \(B'\le Z(B)\cap D\), just proved. Then \(A\le K_B\).
  Put \(T_0=T\cap K_B\). It contains \(A\), so
  \(X\le D(T)\le D(T_0)\le A\). Sylow conjugacy on the normal
  subgroup \(K_B=C_H(B)T_0\) gives
  \(H=C_H(B)N_H(T_0)\). Every conjugate of \(X\) therefore
  lies in \(D(T_0)\), contradicting \(B\nleq A\).
* In general, quotient by \(O_{q'}(H)\). Its intersection with
  \(T\) is trivial, so \(D(T)\) maps isomorphically to the
  normal subgroup just proved. Sylow conjugacy in the preimage
  gives (3).

All the linear images are quotients of subgroups, so the
section exclusion persists. Searches for invariant subgroups and
maximizers use LG-01. The spaces in the proof have dimension at
most \(|H|\) and their endomorphism algebras dimension at most
\(|H|^2\).

**Boundary case.** At three the unrestricted (3) is false.
Take \(H=\mathbb F_3^2\rtimes\mathrm{SL}_2(3)\). This group
is solvable by the quaternion description. Any normal \(3'\)-group
centralizes the vectors, so is trivial by faithfulness.
A Sylow \(T\) is the vectors extended by an upper unitriangular
group of order three. Its center is the fixed line, and the
vectors and the center times the unitriangular group are two
abelian subgroups of order nine with that intersection.
As \(T\) is nonabelian, \(D(T)\) is exactly this line. It is
moved by \(\mathrm{SL}_2(3)\), contradicting (3). This gives
a concrete reason to separate the residue \(3\) from \(q\ge5\).

## 5. LG-05. Two sufficient criteria for fusion

Let \(P\in\operatorname{Syl}_p(G)\) be nontrivial, \(P\le M\le G\).
Fusion control here means that every \(g\) with \(X,X^g\le P\)
acts on \(X\) as some \(m\in M\) does. The following are two
independent sufficient conditions.

* For every \(1\ne D\le P\) satisfying \(C_P(D)\le D\), the
  automorphisms on \(D\) induced by \(N_G(D)\) are induced by
  \(M\).
* There is an isomorphism-invariant choice of a nontrivial
  characteristic subgroup \(d(T)\) in each nontrivial \(p\)-group
  in question. We have \(N_G(d(P))\le M\), and for
  \(H=N_G(B)\), \(1\ne B\le P\), \(T\in\operatorname{Syl}_p(H)\),
  \[
                    H=O_{p'}(H)N_H(d(T)).                     \tag{4}
  \]
  It suffices to check (4) when \(T=P\cap H\) is Sylow.

**Proof of the first criterion.** Induct downwards on the order
of \(X\), the trivial subgroup being immediate. Choose a conjugate
\(D\le P\) with \(N_P(D)\) Sylow in \(N_G(D)\), by moving a
Sylow of the normalizer into \(P\). For either endpoint
\(U=X,X^g\), a transporter to \(D\) can be adjusted on the
right by \(N_G(D)\) to send \(N_P(U)\) into \(N_P(D)\).
When \(U<P\), induction realizes this adjusted transporter on
the larger \(N_P(U)\) inside \(M\). When \(U=P\), the desired
result follows from the hypothesis at \(P\).
It remains to realize an automorphism from \(N_G(D)\).
If \(C_P(D)\nleq D\), then \(C_P(D)\) is Sylow in \(C_G(D)\)
by normality inside \(N_G(D)\). Adjust the representative by
\(C_G(D)\) to normalize \(C_P(D)\). It now normalizes the larger
group \(D C_P(D)\), so induction applies. Otherwise use the
hypothesis. Composing the two transporters and the intervening
automorphism proves fusion control.

**Proof of the second criterion.** First, for \(H=VY\),
\(V\triangleleft H\) a \(p'\)-group, all conjugations in \(H\)
between \(p\)-subgroups of \(Y\) can be realized in \(Y\).
Indeed for \(X,X^h\le Y\) choose \(y\in Y\) with \(hV=yV\).
Then \(X^y,X^h\) are Sylows of \((V\cap Y)X^h\), so can be
conjugated by \(v\in V\cap Y\), deleting a final \(X^h\)-factor
of any conjugator. Projection is injective on \(X^h\), hence
\(yv\) acts as \(h\) on \(X\).

Prove two statements in descending order of \(m\).

1. For \(H=N_G(B)\) as above, \(T=P\cap H\) Sylow of order
   \(m\), **all** conjugations in \(H\) between subgroups of
   \(T\) are realized in \(M\).
2. Fusion in \(G\) between subgroups of \(P\) of order \(m\)
   is realized in \(M\).

For the first, (4) and the preceding paragraph reduce to
\(N_H(d(T))\le K=N_G(d(T))\). If \(T=P\), use \(K\le M\).
Otherwise \(W=P\cap K\ge N_P(T)>T\). Send a Sylow of \(K\)
through \(W\) into \(P\) by \(v\in G\). The new normalizer
\(K^v=N_G(d(T)^v)\) meets \(P\) in a Sylow of larger order,
so the first statement applies there. By the second at
\(|W|>m\), \(v\) acts on \(W\) as a member of \(M\).
Conjugate the desired map into \(K^v\), realize it there
between subgroups of \(P\cap K^v\), and undo the map on \(W\).
For the second statement choose \(D\) and the two adjusted
transporters as in the first criterion. The larger normalizers
are covered by the second statement at larger orders, and the
remaining automorphism of \(D\) by the first statement at
\(|N_P(D)|\ge m\). At \(P\) use \(N_G(P)\le N_G(d(P))\).
This order of proof avoids circularity. Both inductions are
over the masks of one table as in LG-01.

**Transfer consequence.** If \(G\) is perfect, fusion control
gives \(P\le M'\). Indeed first move the two endpoints inside
\(M\) into \(P\) by Sylow conjugacy. Thus fusion control holds
for any two \(p\)-subgroups of \(M\). Take the transfer to the
\(p\)-part of \(M/M'\). For clarity, let \(s(c)\) represent
the right coset \(c\) of \(M\), and take the product of the
images of \(s(c)g s(cg)^{-1}\) over the cosets. Cancelling
intermediate representatives and reindexing proves this is a
homomorphism, hence trivial. For \(g\in P\), each length-\(l\)
orbit contributes the image of \(s(c)g^ls(c)^{-1}\), equal to
the image of \(g^l\) by fusion control. Thus the image of
\(g^{[G:M]}\) is trivial. The exponent is prime to \(p\),
giving \(g\in M'\). This argument works also for any perfect
\(G\) with any prescribed control subgroup \(M\) containing \(P\).

## 6. LG-06. Completing a balanced family

Let \(A\le G\) be elementary abelian at \(p\) of rank at least
three. For each line \(a\) of \(A\) let \(Y_a\le C_G(a)\) be
solvable of order prime to \(p\), normalized by \(A\), with
\[
                    C_{Y_a}(b)\le Y_b
                    \quad(a,b\text{ lines of }A).            \tag{5}
\]
If values are initially given on elements, the two inclusions
for generators of a line show the value is constant there.
Let \(\pi\) be the set of primes occurring in the values.

We state the exact local control hypothesis used in this proof.
For every subset \(\rho\subseteq\pi\) with at least two members,
choose a prime \(q\in\rho\). In each section \(J\) of \(G\)
with an embedded copy \(A_0\) of \(A\), take a nontrivial
\(A_0\)-invariant \(q\)-subgroup \(X\) with \(N_J(X)<J\).
For every \(A_0\)-invariant \(\rho\)-subgroup \(U\) satisfying
\[
                        X\le U\le N_J(X),
\]
require (3) for \(U\) at \(q\). Here a \(\rho\)-subgroup has
all its prime divisors in \(\rho\). All choices and requirements
are tests on the finite lists of LG-01.

For example, if those local \(U\) are solvable and all value
orders are odd, choose \(q\ge5\) in each such \(\rho\).
The same suffices for even value orders when \(2,3\) do not
both occur. For \(\rho=\{2,3\}\), the choice \(q=3\) works
if the indicated groups are solvable and have no \(J_{24}\)
section. With a direct proof of (3) no solvability assumption
on \(U\) is needed. The hypothesis is empty in the one-prime
case.

**Completion theorem.** Under these assumptions
\[
 W=\langle Y_a:a\text{ a line of }A\rangle
 \text{ is a }\pi\text{-group},\qquad C_W(a)=Y_a.            \tag{6}
\]
In particular \(W\) is a \(p'\)-group. The statement makes
no additional assertion about solvability of \(W\). This
distinction matters in the final product below. For the FT
application \(W\) is proper in \(G\) by its order, and hence
solvable by the hypothesis on proper subgroups.

**Proof.** In a section with actor \(A_0\), again denoted by
\(A\), call a subgroup compatible if it is \(A\)-invariant,
has primes among the current value primes and satisfies
\(C_X(a)\le Y_a\) for every line. Invariant subgroups of such
groups are compatible. If two compatible groups have product
a subgroup then it too is compatible by LG-02. Each \(Y_a\)
is compatible, and \(C=C_{Y_a}(A)\) is independent of \(a\)
by (5). It is the intersection of the values. It normalizes
each value and conjugation by it preserves compatibility.

Suppose (6) fails. Among sections with a copy of \(A\) and
families as above with primes in \(\pi\), minimize first the
ambient order and then the sum of the value orders. Denote
the minimal ambient group again by \(G\) and the current
prime set by \(\rho\). The original normalizer condition
persists in this finite list since a section of a section
is a section.

**Normalizer step.** For \(1\ne X\) compatible put
\[
                    L(X)=\langle Y_a\cap N_G(X):a\rangle .
\]
It is compatible by minimality if \(N_G(X)<G\). The restricted
family satisfies (5), with solvable values and \(A\le N_G(X)\).
If \(X\triangleleft G\), pass to \(G/X\). The actor embeds,
and the images of the values satisfy (5) by lifting along
the \(p'\)-fibers in each value. Minimality puts the generated
image in a \(\rho\)-group. Its preimage is a \(\rho\)-group
too. If an element there is fixed by \(a\), write it as \(yx\)
with \(y\in Y_a,\ x\in X\) by the quotient conclusion.
Then \(x\) is fixed by \(a\), so \(x\in Y_a\). This proves
compatibility of \(W\), impossible. Thus all these normalizers
are proper. Generation by line centralizers gives
\[
       X\triangleleft L(X),\qquad
       L(X)\cap H=N_H(X)\quad(H\text{ compatible}).          \tag{7}
\]
Indeed the right side is an invariant subgroup of \(H\),
and any compatible group inside \(N_G(X)\) lies in \(L(X)\)
by the same generation.

**Transitivity.** For \(q\in\rho\), maximal compatible
\(q\)-subgroups form one \(C\)-orbit. Otherwise choose a
nonconjugate pair \(P,Q\) with \(|I|=|P\cap Q|\) maximal.
If \(I\ne1\), \(L(I)\) contains \(N_P(I),N_Q(I)\), each
larger than \(I\). Extend these to invariant Sylows there
and conjugate the first to the second by \(c\in C_{L(I)}(A)\le C\).
A maximal compatible \(q\)-subgroup through the second Sylow
has intersection larger than \(I\) with both \(P^c\) and \(Q\),
contradicting the extremum. If \(I=1\), both groups are
nontrivial, since some value has a nontrivial invariant Sylow
at \(q\). By (1), some hyperplane of \(A\) centralizes a
nontrivial part of \(P\), and some hyperplane centralizes a
nontrivial part of \(Q\). These hyperplanes share a line \(a\).
Extend the indicated parts to invariant Sylows of \(Y_a\).
Conjugate one to the other by \(C\) and repeat the intersection
argument. This proves transitivity.

If only one prime occurs, \(C\) is a compatible \(q\)-subgroup.
A maximal such subgroup containing \(C\) is fixed by conjugation
by \(C\), hence unique and contains every value. The empty case
is immediate. We may therefore choose \(q\) for the current
\(\rho\) by the local hypothesis.

**Deleting \(q\).** In each \(Y_a\) generate \(B_a\) from the
\(q'\)-subgroups normalized by both \(A,C\). It has order prime
to \(q\). Here are details since arbitrary joins of \(q'\)-groups
need not have this property.

Let \(J\) be a solvable \(p'\)-group acted on by \(A\), generated
by invariant \(q'\)-subgroups each normalized by \(C_J(A)\).
Choose a minimal nontrivial \(A\)-invariant normal subgroup \(V\)
of \(J\) if \(J\ne1\). It is elementary abelian, and \(J/V\)
is \(q'\) by induction using fixed-point lifting. If \(V\)
is a \(q\)-group, complements exist and are conjugate by \(V\).
Indeed a normalized section of \(J/V=D\) has additive factor
set satisfying
\[
 f(d,e)+f(de,t)=d f(e,t)+f(d,et).
\]
Averaging over \(t\) expresses \(f\) as
\(h(d)+d h(e)-h(de)\) for \(h(d)=|D|^{-1}\sum_t f(d,t)\).
Subtract \(h\) from the section. Two homomorphic sections differ
by \(u(de)=u(d)+d u(e)\), so averaging gives \(u(d)=v-dv\)
for their mean difference \(v\). This proves conjugacy.
Choose an \(A\)-invariant complement \(T\) by the orbit count
on the \(V\)-orbit of complements. For each generating group
\(R\), \(R\) and \(T\cap VR\) are complements in \(VR\),
conjugate by a member of \(C_V(A)\) by lifting a fixed
transporter. This member already normalizes \(R\).
Thus every \(R\le T\), impossible. This proves the claim
for \(J\), and applies to \(J=B_a\le Y_a\) because
\(C_{B_a}(A)\le C\).

Now \(C_{B_a}(b)\) is eligible in \(Y_b\), so the family
\(B_a\) is balanced. Its total order strictly decreases since
\(q\) occurs. By minimality \(B=\langle B_a:a\rangle\) is
compatible and \(q'\), and contains each \(K(Y_a)\), where
\(K(H)=O_{q'}(H)\).

**A single normalizer.** Fix a maximal compatible \(q\)-subgroup
\(S\). Put \(Z=D(S)\), \(M=L(Z)\). For \(1\ne X\) a compatible
\(q\)-subgroup and \(U=L(X)\), there is \(c\in C\) with
\[
                            U=K(U)(U\cap M^c).                 \tag{8}
\]
Take an invariant Sylow \(T\) of \(U\) at \(q\). Then \(X\le T\)
and, for \(L=L(D(T))\), the normalizer hypothesis and (7) give
\(U=K(U)(U\cap L)\). If \(T\) is maximal compatible at \(q\),
transitivity gives \(L=M^c\). Otherwise a larger compatible
\(q\)-group through \(T\) contains \(N_{S_*}(T)>T\), where
\(S_*\) denotes that larger group. This normalizer lies in \(L\)
by (7). Thus \(L\) has strictly larger Sylow order than \(U\).
Descending induction on this order gives \(L=K(L)Y\),
\(Y=L\cap M^c\), by applying (8) to \(D(T)\).

An invariant Sylow of \(Y\) at \(q\) is Sylow in \(L\). Conjugate
it to an invariant Sylow through \(X\) by \(C_L(A)\le C\),
adjusting \(c\) accordingly. Thus \(X\le Y\). Then
\[
 U\cap L=N_L(X)=N_{K(L)}(X)N_Y(X).
\]
For this last equality a member of \(N_L(X)\) can be matched
on \(X\) by one of \(Y\) using the coprime-kernel argument of
LG-05. The matching member can also be chosen in the same
\(K(L)\)-coset, as proved there. The first normalizer factor
is normal \(q'\) in \(U\cap L\), hence maps to a normal
\(q'\)-subgroup of \(U/K(U)\) since \(U=K(U)(U\cap L)\).
This image is trivial. Formula (8) follows.

For each value \(Y=Y_a\) we now have
\[
                              Y=K(Y)(Y\cap M).                 \tag{9}
\]
If \(q\mid |Y|\), solvability gives \(O_q(Y/K(Y))\ne1\)
by a minimal normal subgroup. Choose an invariant Sylow
\(X\) at \(q\) in the preimage \(V\) of that core. Since
\(V=K(Y)X\), Sylow conjugacy in \(V\) and (7) give
\(Y=K(Y)(Y\cap U)\) for \(U=L(X)\). Now \(Y\cap U=C_U(a)\).
Apply fixed factorization in (8). The factor \(C_{K(U)}(a)\)
is normal \(q'\) in \(Y\cap U\), hence lies in \(K(Y)\)
by the same normal-image argument. This gives (9) first
with \(M^c\), and then with \(M\) since \(c\in C\le Y\).
The other case \(q\nmid|Y|\) is immediate.

**Reassembly.** Put \(H=B\cap M\). For every plane \(F\le A\)
let \(K_F=\langle K(Y_a):a\le F\rangle\le B\). For a line
\(a\le F\), (9) gives
\[
 C_B(a)=B\cap Y_a=K(Y_a)(B\cap Y_a\cap M)
                     =C_{K_F}(a)C_H(a).
\]
Thus \(B=K_F H=H K_F\) by LG-02 applied to \(F\).
Both \(C_Z(F)\) and \(C_M(F)\) normalize \(K_F\) since
they lie in every indicated value. Also \(H\) normalizes
\(Z\). For \(z\in C_Z(F)\) this gives
\(zB=K_F zH\subseteq BZ\). The subgroups \(C_Z(F)\)
generate \(Z\) by (1), since each hyperplane contains
a plane. Hence \(ZB=BZ\), a compatible subgroup by LG-02.

The nontrivial \(R=\langle Z^b:b\in B\rangle\) is invariant
and compatible in \(BZ\). For each \(F\) it equals
\(\langle Z^k:k\in K_F\rangle\) by \(B=H K_F\).
Therefore \(C_M(F)\) normalizes \(R\), and generation gives
\(M\le N_G(R)\). Also \(B\le N_G(R)\). Thus \(B,M\le L(R)\)
by (7), and (9) puts every value in this compatible group.
This contradiction proves (6).

The proof uses the normalizer hypothesis only at (8).
In particular solvability of the product \(BZ\) was never
inferred from the orders or from its factors. The finite
extrema use at most \(3^n\) section masks, \(2^n\) choices
for the actor and \(2^{n^2}\) value families per section.
Each sum of value sizes is at most \(n^2\). Smaller actors
are unnecessary. Comparisons with the preliminary proofs
are [OddSpan](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddSpan.md) and
[OddPrimeSignalizer](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddPrimeSignalizer.md).

## 7. LG-07. From rank three to a unique maximal subgroup

Let \(P\in\operatorname{Syl}_p(G)\) have rank at least three.
Suppose \(Y_a\le C_G(a)\) are assigned equivariantly under
\(G\)-conjugation to the order-\(p\) subgroups \(a\). Assume the
balance (5) on commuting lines. For each elementary abelian
\(E\) of order \(p^3\) assume the span \(W(E)=\langle Y_a:a\le E\rangle\)
has order prime to \(p\). This last assertion follows from
LG-06 under its hypotheses. Only the order condition is needed
below, with all \(Y_a\) consequently of order prime to \(p\)
on the lines in question.

**Connectivity.** Every plane \(F\le E\) gives the same span
as \(E\). Indeed each \(Y_a\) for \(a\le E\) is invariant
under \(F\), and generation by line centralizers in LG-02 and
balance put it in \(W(F)\). This observation already works if
only the individual values are known to have order prime to \(p\).
Any two such \(E\) inside \(P\) give the same \(W(P)\).
As a consequence \(N_G(D)\le N_G(W(P))\) for every subgroup
\(D\le P\) of rank at least three and every plane \(D\)
extending to such an \(E\) in \(P\).

For the proof choose a normal plane \(U\) in \(P\). Its existence
is proved below. Since \(p\) occurs just once in
\(|\mathrm{GL}_2(p)|\), \(E_0=C_E(U)\) has rank at least two.
The elementary abelian group \(E_0U\) has rank at least three.
Otherwise \(E_0=U\le E\), forcing \(E_0=E\). It contains a
rank-three subgroup sharing a plane with \(E\), and one through
\(U\). Inside any elementary abelian group the rank-three
subgroups are joined by moves that keep a plane. Extend a basis
of the intersection and exchange one vector outside it with a
vector of the target outside the current group. This increases
the intersection dimension until equality. Connectivity and
the normalizer conclusion follow by equivariance.

**Normal plane lemma.** For odd \(p\) and noncyclic \(P\),
choose a cyclic normal subgroup \(D\) of largest order, say
\(p^k\), with \(k\ge1\) by the center. Lift a central line
of \(P/D\) to \(J=D\langle x\rangle\). On \(D\) conjugation
by \(x\) has order dividing \(p\), so fixes \(D^p\). Indeed
the unit is \(1\bmod p\) and if it is \(1+p^i u\), \(p\nmid u\),
then its \(p\)-th power differs from \(1\) by a number of
valuation \(i+1\). Thus commutators in \(J\) are central and
killed by \(p\), so the \(p\)-power map is a homomorphism.
We have \(x^p\in D^p\), for otherwise \(x^p\) generates \(D\)
and \(J\) is a larger cyclic normal subgroup. Consequently
the kernel of the power map has order \(p^2\), an elementary
abelian characteristic subgroup of \(J\), as needed.

At \(p=2\) take a largest abelian normal subgroup \(D\).
It contains its centralizer, since otherwise a central line of
\(P/D\) inside \(C_P(D)/D\) lifts to a larger abelian normal
subgroup. If \(D\) is noncyclic, its elements killed by \(2\)
give an invariant plane by a fixed line and then a fixed line
modulo it. If \(D=\langle d\rangle\) has order \(2^k\), the
quotient \(P/D\) embeds in the unit group modulo \(2^k\).
An elementary subgroup of order eight has image of order at
least four and exponent at most two. Thus \(k\ge3\) and the
image contains \(1+2^{k-1}\), since the four solutions to
\(u^2=1\) are \(\pm1,\pm1+2^{k-1}\), by factoring
\((u-1)(u+1)\). Lift that unit to an involution \(x\) in the
eight. For \(g\in P\), \(x^g=xd^j\) since \(P/D\) is abelian.
Squaring gives \(2^k\mid(2+2^{k-1})j\), hence \(2^{k-1}\mid j\).
Thus \(\langle x,d^{2^{k-1}}\rangle\) is normal.

**Uniqueness theorem.** Suppose \(G\) is simple nonabelian.
For any \(E\le P\) of order \(p^3\) elementary abelian, all
proper overgroups of \(E\) lie in the same proper subgroup of
\(G\) under the applicable one of the following conditions.

* If \(W(P)\ne1\), require that for every proper \(H\) of
  rank at least three at \(p\) the group \(O_p(H/O_{p'}(H))\)
  also has rank at least three.
* If \(W(P)=1\), require \(Y_a=O_{p'}(C_G(a))\) for lines
  in these \(E\), and for every proper \(H\) with nontrivial
  Sylow \(T\) at \(p\) require \(H=O_{p'}(H)N_H(d(T))\)
  with the characteristic choice of LG-05 containing \(Z(T)\).

In particular \(E\) lies in exactly one maximal subgroup, the
same one for all such \(E\) in \(P\).

To prove the first case put \(M=N_G(W(P))\), proper by
simplicity and the prime-to-\(p\) order. For \(E\le H<G\)
take \(E\le S\in\operatorname{Syl}_p(H)\) and a global Sylow
\(P_1\ge S\). Connectivity gives \(W(P_1)=W(P)\).
The group \(U=O_{p'}(H)\) is generated by its plane centralizers
for \(E\). Each normalizes \(W(P)\) since each plane gives the
same span. Lift the \(p\)-core of \(H/U\) to \(J\), and put
\(R=S\cap J\). Then \(J=UR\), and \(R\) has rank at least
three by hypothesis, so \(N_H(R)\le M\) by connectivity.
Sylow conjugacy in \(J\) gives \(H=U N_H(R)\le M\).

For the second case take \(M=N_G(d(P))\), proper by simplicity.
It controls fusion by LG-05 since all normalizers of nontrivial
subgroups of \(P\) are proper. First \(C_G(z)\le M\) for each
order-\(p\) element \(z\in Z(P)\). Indeed \(z\) lies in an
elementary rank-three subgroup of \(P\), by adjoining it to
\(E\) and taking a suitable subspace. Thus the \(p'\)-core of
its centralizer is trivial and the assumed normalizer equality
applies with \(T=P\).

For any order-\(p\) element \(a\) lying in such an \(E\), send
a Sylow of \(C_G(a)\) into \(P\). At the new position \(a_1\),
\(C_P(a_1)\) is Sylow in \(C_G(a_1)\). The \(p'\)-core is
still trivial, so \(d(C_P(a_1))\) is normal in \(C_G(a_1)\).
It contains \(Z(P)\). Each \(g\in C_G(a_1)\) therefore sends
\(z\) into \(P\). Matching its effect on \(z\) by fusion
control leaves an element of \(C_G(z)\le M\), hence \(g\in M\).
Fusion control also sends \(a\) to \(a_1\) inside \(M\),
proving \(C_G(a)\le M\).

For \(H,S,P_1\) as in the first case, take \(w\in Z(P_1)\)
of order \(p\). Then \(w\in C_G(E)\le M\). Conjugate
\(E\langle w\rangle\) into \(P\) inside \(M\), apply the last
paragraph to the image of \(w\), and conjugate back. Thus
\(P_1\le C_G(w)\le M\). We may move everything by a member
of \(M\) to make \(P_1=P\). The group \(U=O_{p'}(H)\)
lies in \(M\) by LG-02 on \(E\). Choose \(v\in Z(S)\) of
order \(p\), which lies in an elementary rank-three subgroup
of \(E\langle v\rangle\). Every \(g\in N_H(d(S))\) sends \(v\)
into \(P\), so \(g\in M\) by fusion and \(C_G(v)\le M\).
The assumed equality gives \(H=U N_H(d(S))\le M\).
Both cases give the asserted unique maximal.

**Application to Feit–Thompson.** Assume \(G\) simple nonabelian
odd with all proper subgroups solvable and choose
\(Y_a=O_{p'}(C_G(a))\). LG-03 gives balance. Every proper
section is solvable by simplicity and the hypothesis on
subgroups. In the full section every \(p'\)-subgroup is
proper since the actor embeds. Thus the local groups of LG-06
are solvable, and a spectrum of at least two odd primes
contains one at least five. This proves the required span
condition without assuming the odd-order theorem.
The normalizer equality with \(d=D\) follows from LG-04
at every odd prime, since no section has even order.
The rank implication for the first case is the separate
[small-rank lemma, §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/rank-three.md), which uses the
two characteristic elementary sections at an odd prime.
This proves the rank-three input of the FT local argument.
Moreover \(N_G(D(P))\) controls fusion and \(P\le N_G(D(P))'\)
by LG-05, independently of which span case occurs.

## 8. LG-08. Odd cores in involution centralizers

Here is a non-FT test with an exceptional step. Let \(G\)
be nonabelian simple of 2-rank at least three, with no strongly
embedded subgroup. A proper subgroup is strongly embedded if
it has even order and its intersections with its conjugates by
elements outside it have odd order. For each involution \(t\) put
\[
 D_t=C_G(t),\quad Y_t=O_{2'}(D_t),\quad
 \pi_t:D_t\longrightarrow H_t=D_t/Y_t,\quad Q_t=O_2(H_t).
\]
Assume \(C_{H_t}(Q_t)\le Q_t\). This is the local condition used
from the component-free hypothesis of the
[odd-core assertion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddCores.md). Suppose also that for
each elementary abelian eight the values satisfy the solvability
and local control hypotheses of LG-06. For instance solvability
of all odd-order groups through \(|G|\) supplies them, by LG-04.
A bounded least nonsolvable odd-order table would be simple
nonabelian with all proper subgroups solvable, by lifting the
derived series through a normal subgroup. Thus the absence of
such a table through that bound suffices.

**Conclusion.** Every \(Y_t\) is trivial.

LG-03 gives balance, and LG-06 gives odd order of the span for
each eight. Fix a Sylow 2-subgroup \(P\). Write \(W\) for the
common span of its eights, \(M=N_G(W)\). By LG-07, \(P\le M\)
and \(M\) contains normalizers of subgroups of \(P\) of rank
at least three and of all planes extending to an eight in \(P\).
Here a plane is a four-group. This leaves three issues. Some
fours may fail to extend inside \(P\). Proper subgroups need
not be solvable. Also LG-04 gives no formula at two.
We resolve these issues directly.

**Coverage.** Take a normal four \(U\le P\) by LG-07, central
if possible, a central involution \(z\in U\), and \(T=C_P(U)\).
Then \([P:T]\le2\). Any eight \(E\le P\) meets \(T\) in
rank at least two. As in LG-07, \(U C_E(U)\) is elementary
abelian of rank at least three. Thus \(U\) extends, and every
involution in \(T\) lies in an eight by adjoining it to \(U\)
if necessary. Every involution in \(G\) is conjugate into \(T\).
If \(T<P\), a fixed-point-free involution on the cosets of \(T\)
would be a product of \([G:P]\) transpositions, an odd number.
The sign is a homomorphism and \(G\) is perfect, so this is
impossible. If \(T=P\), use Sylow conjugacy.

**The central involution.** We prove \(D_z\le M\).
For \(u\in U^\#\), take \(T\le R\in\operatorname{Syl}_2(D_u)\).
Then \([R,U]\le\langle u\rangle\). Indeed if \(R>T\), \(R\)
is Sylow in \(G\), both \(R,P\) have \(T\) of index two,
and neither has a central four by the choice of \(U\).
For \(x\in R\setminus T\), \(a,a^x\) with \(a\in U\) are
central in \(T\), and are interchanged by \(x\). Their product
is central in \(R\) and killed by two, hence is \(1\) or \(u\).

It follows that \(\pi_u(U)\le Q_u\). Indeed \(Q_u\le\pi_u(R)\),
and the kernel of the action of \(H_u\) on
\(Q_u/\langle\pi_u(u)\rangle\) is a normal 2-group.
An odd-order member of the kernel changes each element of
\(Q_u\) by a central fixed factor of order at most two.
Iteration kills the factor and the constraint kills the
odd-order member. Cauchy's theorem proves the assertion.
Consequently if an odd subgroup \(Y\) is normalized by \(U\),
\[
                      [C_Y(u),U]\le Y\cap Y_u.                \tag{10}
\]
The commutators lie in \(Y\) and have image in \(Q_u\),
so their images are trivial.

Let \(F=\pi_z^{-1}(Q_z)\) and \(R=P\cap F\). Then \(U\le R\),
\(F=Y_zR\le M\) and \(D_z=F N_{D_z}(R)\) by Sylow conjugacy.
For \(g\in N_{D_z}(R)\), put \(Y=W^g\), odd and normalized
by \(R\). For \(y\in C_Y(z)\), the commutators with \(R\)
lie in \(Y\) and have image in \(Q_z\), hence trivial image.
As \(\pi_z(R)=Q_z\), the constraint gives \(y\in Y_z\le W\).
For \(u\in U^\#\), \(y\in C_Y(u)\), the coset \(y(Y\cap Y_u)\)
is \(z\)-invariant by (10). It has odd size and a fixed
representative in \(C_Y(z)\le W\). Thus \(y\in W\) since
\(Y_u\le W\). LG-02 applied to \(U\) now gives \(Y\le W\),
so \(W^g=W\). This proves \(D_z\le M\).

**Exceptional fours.** Let \(V\le P\) be a four not extending
to an eight inside \(P\). It contains \(z\), and is not in
\(T\), since \(U\) extends and commutes with \(T\). Thus
\(V=\langle z,v\rangle\), \(v\notin T\), and
\[
 C_P(V)=C_P(v)=\langle v\rangle\times R_v,\qquad R_v=C_T(v).
\]
The only involution of \(R_v\) is \(z\), by nonextension.
Moreover \(|R_v|\ge4\). Indeed \(T>U\), and \(v\) has a
nonidentity fixed coset \(xU\) in \(T/U\) by counting modulo
two. If \(x^v=xa\) then \(a\in U\) is fixed by \(v\), so is
\(1\) or \(z\). Since \(v\) acts nontrivially on \(U\),
multiplication of \(x\) by a member of \(U\) gives a fixed
member outside \(U\). Taking powers in \(R_v\) now gives
\(r^2=z\) for some \(r\in R_v\). In \(C_P(v)\) the unique
involution which is a square there is \(z\).

We can now apply the first fusion criterion of LG-05.
If \(1\ne D\le P\) and \(C_P(D)\le D\), the elements of
\(Z(D)\) killed by two form a characteristic subgroup
containing \(z\). At rank at least three, or for an extendible
four, LG-07 suffices. For a line, use \(D_z\le M\).
For a nonextendible four \(V\), \(D\le C_P(V)\). If \(D\)
has exponent two, \(D=V\) by nonextension, contradicting
\(C_P(V)>V\). Otherwise an element of order four in \(D\)
exhibits \(z\) as its unique involution square. Thus
\(N_G(D)\le D_z\le M\) again. Fusion is controlled by \(M\).

Each such exceptional \(V\) has an extendible conjugate inside
\(P\). Send a Sylow subgroup of \(D_v\) containing \(C_P(v)\)
into \(P\) by \(g\). Now \(C_P(v^g)\) has rank at least three
by coverage. But \(z^g=(r^g)^2\in T\), since \([P:T]=2\).
If \(V^g\) failed to extend, \(v^g\) would be outside \(T\)
and the preceding direct product description would give
\(C_P(v^g)\) rank two. Thus \(V^g\) extends. Realize the
conjugation on \(V\) inside \(M\) by fusion control.
Equivariance now gives \(W(V)=W\) for **every** four in \(P\).

**Final containment.** For \(t\) with
\(S\in\operatorname{Syl}_2(D_t)\) inside \(P\), \(t\in S\)
and \(Y_t\le W\) by any four in \(P\) through \(t\).
Such a four exists by adjoining \(z\) when \(t\ne z\).
The rank of \(H_t\) is at least three by coverage and the
odd kernel. We claim \(Q_t\) has rank at least two.

For completeness a finite 2-group \(Q\) of rank one is
generated by at most two elements. It has a unique involution,
since each involution commutes with a central one. A largest
abelian normal subgroup \(D=\langle d\rangle\) is cyclic and
self-centralizing by the proof in LG-07. If \(|Q:D|>2\),
then \(|D|=2^k\), \(k\ge3\), and the unit group image of
\(Q/D\) contains \(1+2^{k-1}\). For exponent two this follows
from the four roots of unity above. Otherwise an element of
order at least four has a power which is a nontrivial involution
and a square, leaving only that root modulo four. Lift to \(x\)
with \(x^2=d^m\). This square is fixed by \(x\), so \(m\) is
even. Solve \(m+(2+2^{k-1})j=0\bmod 2^k\) to give an involution
\(xd^j\) outside \(D\), impossible.

If \(Q_t\) is trivial the constraint is impossible. At rank
one the action of \(H_t\) on \(Q_t/\Phi(Q_t)\) has normal
2-group kernel by the basis-lift argument of LG-04 and
self-centralization. It is therefore \(Q_t\). The quotient
has dimension at most two. An eight in \(H_t\) would have kernel
of order at most two and image of order at most two in the
linear group, impossible. This proves the claimed rank.

Put \(F=\pi_t^{-1}(Q_t)\), \(R=S\cap F\). Then \(R\) maps
isomorphically onto \(Q_t\) and contains a four. Its normalizer
in \(D_t\) sends that four to a four inside \(P\), hence
normalizes \(W\). Again \(D_t=F N_{D_t}(R)\le M\)
as \(F=Y_tR\). For an arbitrary involution of \(M\), move
a Sylow of its centralizer into \(P\) and use fusion control
to make the same move on the involution inside \(M\).
Thus \(D_t\le M\) for every involution \(t\in M\).
If \(t,t^g\in M\), match \(g\) by a member of \(M\) on \(t\).
The remaining centralizer element is in \(M\), so \(g\in M\).
A proper \(M\) would be strongly embedded. Consequently \(M=G\),
and \(W=1\) by simplicity and odd order. Coverage proves the
conclusion for all involutions.

The reusable portions are LG-01–03, the first part of LG-05,
LG-06 and connectivity in LG-07. The square argument for
nonextendible fours and the central-involution argument are
individual steps. They use only conjugators and subgroups of
the given table. An earlier version appears in
[OddCores, §§2–6](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B4/OddCores.md).

## 9. LG-09. A defining-prime exception for semidihedral Sylows

In this section \(G\) is a nonabelian simple group with semidihedral
Sylow 2-subgroups, in the setting of
[the centralizer calculation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md).
Let \(i\) be an involution, \(H=C_G(i)\), \(O=O_{2'}(H)\).
For now suppose that the field order is **prime** \(q=p\ge7\).
Write
\[
 \pi:H\longrightarrow Y=H/O,\qquad
 L=\mathrm{SL}_2(p)\triangleleft Y,\qquad |Y:L|=2,\qquad
 Y/\langle\pi(i)\rangle=\mathrm{PGL}_2(p),\quad \pi(i)=-I.
\]
There is no field factor at prime field order.

**Theorem.** If \(r\ge p\) is a prime and \(P\) is any Sylow
\(r\)-subgroup of \(O\), then
\[
                             L\le\pi(C_H(P)).                  \tag{11}
\]
In particular this treats the defining prime, which divides the
centralizer quotient and is outside the coprime hypothesis of
[the earlier local prime result](../B3/SemidihedralLocalPrimes.md).
The calculation below uses the preliminary ordinary character
columns. It does not assume the desired normal component
condition \(L\le\pi(C_H(O))\) or a smaller semidihedral
identification.

### 9.1. The small faithful character

We specify the character input so that the local argument can
also be used with other sources of the same three facts.
There is a faithful ordinary character \(\chi\) of \(G\) such that
\[
 \begin{split}
  &d=\chi(1)<2p^2,\qquad \chi(ix)=\chi(i)=\pm p
                      \quad(x\in O),\\
  &\chi\text{ is fixed by the cyclotomic substitutions which
                 change only the }r\text{-power roots}.       \tag{12}
 \end{split}
\]
For the proof take the signed rows \(\widehat B_0,\widehat B_1\)
in [the global columns, (1)–(2)](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-columns.md).
Their degrees are \(X\) and
\[
                X+Y_1-1=\frac{p^2(X-1)}{p^2-X}.
\]
Take the smaller absolute degree and undo its sign. Both
underlying irreducibles are nonprincipal, so faithful by
simplicity. If \(|X|\ge2p^2\), the displayed fraction has
absolute value less than \(2p^2\). For \(X\ge2p^2\) this follows
from \(X-1<2(X-p^2)\), and for \(X\le-2p^2\) the fraction has
absolute value less than \(p^2\). The values on \(iO\) follow
from [the untwisted calculation, §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-twist.md).
Indeed \(ix\) has involution power \(i\), and the corresponding
local row kills \(O\) after removing its sign.

For the final condition of (12), the selected local rows in
[the local table, §§2–3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md) have all
values in the field of \(2m\)-th roots of unity, \(m=(p+\delta)_2\),
because the two torus labels are trivial on the odd parts.
Thus the images of \(F_j,F'_j,D,D'\) from the global columns
are fixed under every change of odd roots fixing the 2-power
roots. Inflation and induction commute with these substitutions.
The signed global labels are determined individually by these
images. In detail the common nonprincipal term in the \(I F_j\)
is \(-\widehat B_0\), so it is fixed. The common term of
\(I D,I D'\) is \(-\widehat P\), so it is fixed. The remaining
term in \(I D\) besides \(1_G,-\widehat P\) is \(\widehat B_1\).
This proves (12) even if absolute degrees repeat.

### 9.2. Orbits of constituents and the projective quotient

Let \(J=N_H(P)\). Then \(\pi(J)=Y\) by Sylow conjugacy in \(O\).
Split the character on \(P\) according to the two eigenspaces
of \(i\). Their difference is the constant \(\chi(i)\) by
(12), since at \(x\in P\) the difference of traces equals
\(\chi(ix)\). Thus every nonprincipal constituent occurs with
the same multiplicity in both spaces. On either side the sum
of their degrees with multiplicity is at most
\[
                              (d-p)/2.                         \tag{13}
\]
The set of these constituents is invariant under \(J\) and
under the group of substitutions in (12), which commute.

Every nonprincipal \(\lambda\in\operatorname{Irr}(P)\) has at
least \(r-1\) images under these substitutions. In the faithful
quotient \(P/\ker\lambda\), a central element of order \(r\)
acts as a primitive scalar of order \(r\). Its trace distinguishes
the \(r-1\) images, realized by the Chinese remainder theorem.
Thus the number of substitution orbits and each individual
degree \(\lambda(1)\) are both bounded by
\[
                 \frac{d-p}{2(r-1)}
                  < \frac{2p^2-p}{2(r-1)}.
\]
For \(r=p\) this is less than \(p+1\), and for \(r>p\)
it is less than \(p\) since \(r\ge p+2\).

We claim that every \(J\)-orbit on the substitution orbits
has size **strictly less than \(p\)**, including when \(r=p\).
It remains to exclude a transitive orbit of size \(p\).
Let \(K\) be the kernel of \(J\to\mathrm{PGL}_2(p)\) and
\(B\) a point stabilizer in such an orbit. We have
\(K=(J\cap O)\langle i\rangle\). When \(r=p\), \(P\) is
Sylow in \(K\) and belongs to \(B\), by inner conjugation on
its own characters. Thus \([K:K\cap B]\) is prime to \(p\).
From \([J:B]=p\) it follows that the image of \(B\) has index
\(p\) in \(\mathrm{PGL}_2(p)\).

Here is the required index obstruction. Such an image would
be a \(p'\)-group of order \(n=p^2-1\). In its action on the
projective line over \(\mathbb F_{p^2}\) each nonidentity
element has exactly two fixed points, since the matrix is
semisimple and nonscalar. A point stabilizer is cyclic, by
triangularization and the \(p\)-group kernel of the ratio
of the diagonal entries. Its order divides \(p-1\) or \(p+1\)
by the rational or conjugate eigenline alternatives for a
generator. If the orbits with nontrivial stabilizers have
stabilizer orders \(b_j\), counting fixed pairs gives
\[
                    \sum_j (1-1/b_j)=2-2/n .
\]
There are two or three such orbits. With two, both \(b_j=n\),
impossible. With three, order the \(b_j\) increasingly and
use \(\sum 1/b_j>1\). The possibilities are
\((2,2,b),(2,3,3),(2,3,4),(2,3,5)\), with
\(n=2b,12,24,60\) respectively. None gives \(p^2-1\) at
\(p\ge7\). At \(p=7\) it is \(48\), and at \(p\ge11\)
it is greater than \(60\). This proves the claim.

Let \(J_0\) be the kernel of all these permutations. It contains
every \(p\)-element of \(J\), because each orbit is smaller
than \(p\). Thus \(\pi(J_0)\) contains \(L\). Indeed lifts of
the two elementary unipotents can be replaced by their
\(p\)-parts, and upper and lower elementary groups generate
\(\mathrm{SL}_2(p)\) by row reduction. Take the stable term
\(D\) of the derived series of \(J_0\cap\pi^{-1}(L)\).
Then \(D\) is perfect and \(\pi(D)=L\) by perfectness of \(L\).
For example the elementary matrices are commutators with a
diagonal matrix having square parameter different from one.
Also \(i\in D\), since an element mapping to \(-I\) is \(io\)
with \(o\in O\), whose \(|o|\)-th power is \(i\).

On each substitution orbit the action of \(J_0\) commutes with
a transitive abelian permutation group. Its centralizer on that
orbit is abelian, since the faithful transitive abelian action
is regular and its centralizer consists of the reverse regular
translations. Hence \(D\) fixes each \(\lambda\) individually.

### 9.3. The one possible nonlinear degree

An irreducible of an \(r\)-group has degree a power of \(r\)
by ordinary degree divisibility. The preceding bounds therefore
leave linear characters except possibly degree \(p\) at \(r=p\).
For a linear \(\lambda\), \(D\) acts trivially on \(P/\ker\lambda\).
Suppose \(\lambda(1)=p\) and write \(R=P/\ker\lambda\).
The induced character is faithful, irreducible and \(D\)-invariant.

The nonabelian \(p\)-group \(R\) has a noncentral abelian
normal subgroup, generated by the center and a lift of a
nonidentity central coset modulo the center. Its weights in
the representation form one orbit. There must be more than
one weight since otherwise this subgroup acts by scalars
and is central by faithfulness. Thus there are exactly \(p\)
distinct weight lines. The permutation action of \(R\) is
a transitive \(p\)-subgroup of the symmetric group of degree
\(p\), hence cyclic regular. Its kernel is diagonal, abelian
of index \(p\).

If \(R\) has just one abelian subgroup of index \(p\), this
subgroup \(A\) is characteristic. Its weights are still
distinct on these lines, since it contains the original
abelian subgroup. The permutation action of \(D\) on its
weights normalizes the regular cyclic action, so lies in the
solvable affine group of the prime field. Perfectness forces
it to be trivial. The weights separate \(A\), so \(D\)
centralizes \(A\) and also the cyclic quotient of order \(p\).
An automorphism fixing a normal subgroup and its quotient
pointwise changes each group element by an element of the center
of the normal subgroup. The differences for each fixed argument
multiply under composition, giving an embedding in a product
of abelian groups. Thus \(D\) centralizes \(R\).

If there are two such abelian subgroups, they generate \(R\),
so their intersection is central of index \(p^2\). A group
cyclic over its center is abelian, hence \(R/Z(R)\) is a
plane. The action of \(D\) fixes \(Z(R)\) pointwise by
faithfulness of the scalar character. It preserves the
nonzero alternating commutator form of the plane and so has
image \(V\le\mathrm{SL}_2(p)\). Indeed the value on a basis
has order \(p\) and is raised to the determinant under a
basis change.

Put \(V_0\) equal to the image of \(D\cap O\). It is odd.
Since \(i\in D\) centralizes \(P\), \(V/V_0\) is a quotient
of \(\mathrm{PSL}_2(p)\). The latter is simple for \(p\ge5\),
by the projective-line action with the normal abelian translation
group of a point stabilizer. Explicitly the action is faithful
and doubly transitive, so a nontrivial normal subgroup is
transitive. Modulo it, all conjugates of the translation group
have the same image, since the whole group is the product of
the normal subgroup and a point stabilizer. The conjugates
generate and their common image is abelian, so perfectness
gives simplicity.

If \(V/V_0=\mathrm{PSL}_2(p)\) up to isomorphism, the order
bound in \(\mathrm{SL}_2(p)\) forces \(|V_0|=1\) and index
two for \(V\), contradicting perfectness of \(\mathrm{SL}_2(p)\).
Otherwise \(V\) is odd and perfect. It must be trivial. Indeed
an odd subgroup of \(\mathrm{SL}_2(p)\) maps injectively into
\(\mathrm{PGL}_2(p)\). If it has order prime to \(p\) it is
cyclic by the fixed-pair count of §9.2. If it has order
divisible by \(p\), two distinct Sylows at \(p\) would fix
different points and give the two full elementary groups in
the corresponding basis, impossible at odd order. A unique
Sylow puts it in a point stabilizer, which is solvable.
This proves \(V=1\) without a general odd-order theorem.
The same automorphism argument for a subgroup and quotient
now gives trivial action on \(R\).

Thus \(D\) centralizes every \(P/\ker\lambda\) occurring in the
restriction. The kernels intersect trivially by faithfulness of
\(\chi\), proving (11).

### 9.4. Scope

The argument is finite at all steps. The character lists and
substitutions use [ordinary character transfer](Characters.md).
The constituent kernels, orbit stabilizers, derived terms and
automorphism actions are bounded by LG-01. The fixed-pair test
uses a quadratic field, and its small-index conclusion is
checked at \(p=7\) separately. The projective quotient is
essential at index \(p\). Replacing it throughout by the
special projective group would leave exceptional subgroups.
The divisibility of a nonlinear degree by \(p\) is used only
after the numerical bound, with the defining field **prime**
in this application. Formula (11) is a prime-by-prime conclusion.
For the full normal component condition one still needs the
remaining primes of \(O\) and a passage from Sylows to \(O\).

## 10. A further bound for extension fields

The following extra observation also handles (11) for \(q=p^f\)
and \(r>q\) in the setting of the same column calculation.
It does not handle the defining prime for \(f>1\).

**Permutation lemma.** If a subgroup of the symmetric group on
\(m\) letters has a quotient isomorphic to
\(\mathrm{PGL}_2(q)\), then \(m\ge q\). The same lower bound
holds with the affine group of the line of order \(q(q-1)\)
in place of the projective group.

Indeed if a permutation \(x\) normalizes a \(p\)-subgroup \(P\),
each eigenvalue of \(x\) on any \(x\)-invariant elementary
abelian section of \(P\) has multiplicative order at most
\(m-1\). To see this, filter the section along any invariant
normal subgroup \(K\) of \(P\). For \(V\triangleleft U\le P\)
the two resulting sections are
\((U\cap K)/(V\cap K)\) and \(UK/VK\).
Thus it suffices to treat the kernel and quotient at each step.
If \(P\) is intransitive, take a cycle of \(l\) orbits of size
\(b\) under \(x\). The power \(x^l\) preserves each orbit there,
and successive kernels of restriction to them reduce the
eigenvalue test for the induced group on this cycle to groups
on \(b\) letters. Induction gives order at most \(b-1\)
for the \(l\)-th power of the eigenvalue, hence at most
\(l(b-1)<m\) for the eigenvalue itself. Filter first by
kernels on the entire cycles to cover all cycles.
The trivial group has no eigenvalues to test.

If \(P\) is transitive and nontrivial, the central subgroup
\(Z\) killed by \(p\) in \(Z(P)\) acts freely. Use its orbits
as blocks. Induct on the smaller block action. The kernel on
blocks acts by translations of \(Z\) on each block because it
centralizes the regular action there. It embeds in the product
of these additive groups, with \(x\) permuting the factors and
applying its automorphism of \(Z\). On a cycle of \(l\) blocks
the \(l\)-th power acts on each coordinate by a linear map
on \(Z\). Its eigenvalues have orders at most \(|Z|-1\) by
their degrees over \(\mathbb F_p\). Thus every eigenvalue
on the kernel has order at most \(l(|Z|-1)<m\). This proves
the bound.

In the preimage of the affine group take a Sylow \(p\)-subgroup
of the preimage of the translations. It maps onto the translations.
By Sylow conjugacy in this normal preimage its normalizer maps
onto the affine group. Lift a multiplicative generator to that
normalizer. On the translation quotient each eigenvalue has
order \(q-1\), proving the lemma.

For \(r>q\), use (12)–(13) with \(q\) in place of \(p\).
The selected local extensions in
[the local table, §4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md) are unique
and the selection test in [Sections](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md)
is rational, so the substitutions fixing 2-power roots still
fix the selected rows. Every constituent in question is linear
and the number of substitution orbits is less than \(q\).
Restrict \(J\) to the preimage of \(Y\). Its permutation kernel
on the orbits has nontrivial image in \(\mathrm{PGL}_2(q)\),
by the permutation lemma. That normal image contains
\(\mathrm{PSL}_2(q)\), by simplicity and trivial centralizer.
The latter follows by commuting with the translations and
their opposites. Taking the derived subgroup thus covers
\(\mathrm{SL}_2(q)\), since its central quotient is simple
and \(\mathrm{SL}_2(q)\) is perfect. The perfect residual
still covers it and fixes the linear constituents individually
as in §9.2. This proves (11) at these primes.
