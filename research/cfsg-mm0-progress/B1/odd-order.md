# B1. A local obstruction to odd simple groups

**Paper argument in first-order \(I\Sigma_1\).**
The theorem below eliminates the Frobenius alternative in the odd-order
branch. See [the B1 overview](README.md) for the full argument
and the distinction between a paper proof and an MM0 derivation.

Throughout, a **split Frobenius group** means a product \(M=H\rtimes E\)
with \(H,E\ne1\) and \(C_H(u)=1\) for each \(1\ne u\in E\).
This explicit definition avoids using a theorem on the existence of
Frobenius kernels. Write \(H^\#=H\setminus\{1\}\).

## 1. Result and role in the proof

Let \(G\) be a finite nonabelian simple group of odd order in which
every proper subgroup is solvable. This is the minimal counterexample
in [§29 of the arithmetic manuscript](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/29-sharing.tex).
For every prime \(p\mid |G|\) use the following list \(\mathcal D_p\).

1. Include all Sylow \(p\)-subgroups of \(G\).
2. If distinct Sylow \(p\)-subgroups have nontrivial intersection,
   include their intersections of **largest order among distinct pairs**
   at that prime.

**Theorem 1.** For some \(p\mid |G|\) and \(D\in\mathcal D_p\), every
maximal subgroup containing \(N_G(D)\) fails to be a split Frobenius
group. In particular \(G\) has a maximal subgroup that fails this test.

The normalizer in this conclusion is proper. There is always a maximal
overgroup, allowing equality with the normalizer. The conclusion
requires no typing of maximal subgroups. Only two kinds of local
subgroups need inspection.

**Covering hypothesis R.** Under the stated minimal counterexample
hypotheses, for each \(p\mid |G|\) and \(D\in\mathcal D_p\), there is a
split Frobenius maximal subgroup containing \(N_G(D)\).

The [configuration theorem](configuration.md) obtains R from
the [ordinary theorem](ordinary.md) when all maximal subgroups
are ordinary. The other case has a [reciprocal pair](kappa-pair.md).
In that case the terminal argument uses the
[ordered-pair theorem](ordered-pair.md) after reducing to
elementary cores.

Two ingredients prove Theorem 1. Sections 2–3 would produce a cover of
\(G^\#\) by conjugates of Frobenius kernels if its conclusion failed.
Sections 4–7 prove that such a cover is impossible. The second result
also applies to groups with no simplicity hypothesis.

## 2. Finite facts about split Frobenius groups

Assume throughout this section that \(M=H\rtimes E\) is a split
Frobenius group of odd order with \(H\) solvable. Put \(e=|E|\).

**Lemma 2.1.** Every element outside \(H\) lies in an \(H\)-conjugate
of \(E\) and centralizes no element of \(H^\#\). The orders \(e,|H|\)
are coprime. For \(1\ne B\le E\), \(N_M(B)\le E\).

*Proof.* Each \(1\ne u\in E\) has exactly \(|H|\) conjugates by \(H\),
all in \(Hu\). Freeness on \(H^\#\) gives \(e\mid |H|-1\).
An element \(h\in H\) normalizing \(B\) acts trivially on \(B\), by
the injection of \(B\) into \(M/H\), so \(h=1\).
For the last assertion, if \(hu\) normalizes \(B\), the projection
to \(E\) gives \(u\in N_E(B)\), whence \(h\in N_H(B)\). \(\square\)

**Lemma 2.2.** \(H\) is the direct product of its Sylow subgroups.

*Proof.* Choose a prime-order element of \(E\) and denote its action
by \(\sigma\). The fixed-point-free property passes to invariant
subgroups and their invariant quotients. Indeed
\(x\mapsto x^{-1}\sigma(x)\) is a bijection on every invariant
subgroup, by cancellation and finiteness. If \(x^{-1}\sigma(x)\) lies
in an invariant subgroup \(V\), the unique preimage already lies in
\(V\). This proves the assertion on quotients.

Use induction on the order of the solvable group with this action.
Choose a nonzero characteristic elementary abelian \(s\)-subgroup
\(V\) in its last nontrivial derived group, by taking the elements
killed by a prime \(s\) dividing the order of that abelian group.
The quotient \(H/V\) has normal Sylow subgroups by induction.
Its Sylow \(s\)-subgroup pulls back to a normal Sylow subgroup of \(H\).

For \(r\ne s\), the unique Sylow \(r\)-subgroup \(R\) of \(H/V\)
acts by conjugation on the vector space \(V\) over \(\mathbb F_s\).
This action is well-defined since \(V\) is abelian. It is compatible
with \(\sigma\). We show it is trivial. If \(R\ne1\), diagonalize
its center \(Z\) simultaneously after splitting \(X^{|Z|}-1\).
Each matrix is diagonalizable by separability and successive
eigenspaces are preserved by the other matrices. The center is
nontrivial by the conjugation orbit count. No nontrivial weight
\(\lambda\) on \(Z\) is fixed by \(\sigma\), since
\(z\mapsto z^{-1}\sigma(z)\) is onto \(Z\). A nontrivial weight space
would therefore occur in a cycle of length the prime order of
\(\sigma\). Summing the translates of one nonzero vector in it would
give a nonzero fixed vector, since the summands are in distinct weight
spaces. The kernel of \(\sigma-1\) stays zero after field extension
by row reduction. This contradiction makes the action trivial on
\(Z\). Repeat with \(R/Z\), which again has fixed-point-free action.

The preimage of \(R\) is now a product of \(V\) and a Sylow
\(r\)-subgroup commuting with it, by the order formula. This Sylow
subgroup is unique in the preimage and consequently normal in \(H\).
Distinct normal Sylow subgroups commute by taking commutators in
their intersection. Their product has the full order. \(\square\)

**Lemma 2.3.** All Sylow subgroups of \(E\) are cyclic. If \(P\le E\)
is a cyclic \(p\)-group, then any element of prime order \(q\ne p\)
in \(N_E(P)\) centralizes \(P\).

*Proof.* Use the characteristic space \(V\ne0\) of Lemma 2.2. Every
nonidentity element of \(E\) acts without fixed vectors, also after
extension. For an abelian subgroup \(A\) of \(E\), choose a common
eigenvector over a splitting field. Its weight is faithful, hence
\(A\) is cyclic. A finite subgroup of field units is cyclic by taking
the largest prime-power parts of the element orders and applying the
polynomial root bound to their product.

In a Sylow \(p\)-subgroup take a cyclic subgroup \(C=\langle a\rangle\)
of maximum order \(p^m\). If proper, its normalizer is larger. Choose
\(x\) there with coset of order \(p\) modulo \(C\). Then
\(xax^{-1}=a^t\) with \(t\equiv1\bmod p\), and \(x^p=a^{pb}\) since
otherwise \(x^p\) generates \(C\). For odd \(p\),
\(\sum_{j=0}^{p-1}t^j\equiv p\bmod p^2\) by binomial expansion.
Consequently one can solve
\(h\sum_{j=0}^{p-1}t^j+pb\equiv0\bmod p^m\). The element \(a^h x\)
of order \(p\) centralizes \(a^{p^{m-1}}\) and is outside \(C\).
This gives a noncyclic abelian subgroup, impossible.

For the second assertion assume \(P\ne1\). An automorphism of order
\(q\) acting nontrivially on \(P\) acts nontrivially on its subgroup
of order \(p\), as the kernel of restriction has \(p\)-power order.
The element of order \(q\) would cycle the nontrivial weights of that
subgroup on \(V\) in orbits of length \(q\). There is no trivial
weight. Summing a vector round a cycle gives the same contradiction
as in Lemma 2.2. \(\square\)

## 3. The two normalizer tests force a cover

Assume R for the proposed \(G\). Call a prime \(p\mid |G|\) *covered*
if it divides the order of a kernel of some split Frobenius maximal
subgroup. Use all such maximal subgroups. A kernel is intrinsic to
its maximal subgroup. Indeed every prime dividing a kernel gives a
normal Sylow subgroup there by Lemmas 2.1–2.2. A nontrivial normal
Sylow subgroup for a prime in the complement would centralize the
kernel, since both groups are normal and disjoint. This contradicts
Lemma 2.1. Hence the kernel equals the product of the normal Sylow
subgroups. In particular conjugating a maximal subgroup transports
its kernel.

**Lemma 3.1.** If \(p\) divides the order of the kernel \(H\) in a
split Frobenius maximal subgroup \(M\), its Sylow \(p\)-subgroup \(P\)
is Sylow in \(G\) and \(N_G(P)=M\).

*Proof.* \(P\) is characteristic in \(H\), so \(M\le N_G(P)\). The
normalizer is proper by simplicity, hence equal to \(M\). A strictly
larger \(p\)-group containing \(P\) would give a larger \(p\)-subgroup
of \(N_G(P)\) by normalizer growth. This contradicts the Sylow
property in \(M\). \(\square\)

Thus two nonconjugate split Frobenius maximal subgroups have kernels
of coprime order, by Sylow conjugacy. For any covered \(p\), every
Sylow \(p\)-subgroup is normal in one of those maximal subgroups.

**Lemma 3.2.** For a covered prime \(p\), any two distinct Sylow
\(p\)-subgroups intersect trivially.

*Proof.* Suppose \(D=P\cap Q\ne1\) is of largest order for distinct
Sylow subgroups at that prime. By R, \(N_G(D)\le M=H\rtimes E\) for
a split Frobenius maximal subgroup. Both \(N_P(D)\) and \(N_Q(D)\)
are larger than \(D\). If \(p\mid |H|\), the two normalizers lie in
the unique Sylow \(p\)-subgroup \(T\) of \(M\), which is Sylow in
\(G\). Maximality of the intersection forces \(P=T=Q\).

Otherwise \(N_P(D)\) is cyclic by Lemma 2.3 and Sylow conjugacy in
\(M\). Since \(D\) is characteristic in \(N_P(D)\), its normalizer
in \(P\) is self-normalizing in \(P\), hence equals \(P\).
Thus \(P\) is cyclic and \(D\) characteristic in \(P\).
Lemma 3.1 and coverage show that \(N_G(P)\) is a maximal subgroup
with \(P\) in its kernel. But \(N_G(P)\le N_G(D)\le M\), contrary
to \(p\nmid |H|\). \(\square\)

If \(H\) is such a kernel and \(1\ne x\in H\), take a prime-order
power of \(x\). This power lies in a unique Sylow subgroup \(P\) of
\(G\) by Lemma 3.2. Thus \(C_G(x)\le N_G(P)=M\), and Lemma 2.1 gives
\(C_G(x)\le H\). Similarly, if \(H\cap H^g\ne1\), the common
prime-order power gives the same \(P\) in both kernels, whence
\(M=M^g=N_G(P)\). Maximality and simplicity give \(N_G(M)=M\).
We have proved
\[
  N_G(H)=M,\qquad H\cap H^g=1\quad(g\notin M),\qquad
  C_G(x)\le H\quad(x\in H^\#).
\]

**Lemma 3.3.** Every prime dividing \(|G|\) is covered.

*Proof.* Suppose \(p\) is the least uncovered prime. For \(P\) Sylow
at \(p\), R puts \(N_G(P)\) in a split Frobenius maximal \(M=H\rtimes E\).
After conjugating the complement inside \(M\), we have \(P\le E\).
By Lemmas 2.1 and 2.3 the normalizer lies in \(E\) and \(P\) is cyclic.
Its normalizer does not centralize it, by Burnside transfer
([manuscript §4](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/04-finite.tex)).
Otherwise the normal complement contradicts simplicity.

The nontrivial image on \(P\) has order prime to \(p\), since \(P\)
is Sylow and abelian, and its order divides \(p^{m-1}(p-1)\) for
\(|P|=p^m\). Choose a prime divisor \(q\) of the image order.
Then \(q<p\) and Cauchy's theorem supplies an
element \(u\) of order \(q\) in \(N_G(P)\). Lemma 2.3 gives
\(P\le C_G(u)\). The prime \(q\) is covered by minimality, so Sylow
conjugacy puts \(u\) in a kernel. Its centralizer lies in that kernel
by the preceding paragraph. This covers \(p\) as well. \(\square\)

For each \(x\ne1\) some prime-order power belongs to a kernel by
Lemma 3.3. Its centralizer contains \(x\), so \(x\) belongs to that
kernel. Taking one maximal subgroup per conjugacy class of split
Frobenius maximals therefore gives a cover as in the next theorem.

## 4. An independent noncovering theorem

**Theorem 2.** Let \(G\) have odd order \(n\). Suppose a nonempty
finite family of nontrivial solvable subgroups \(H_j\) satisfies

- \(N_G(H_j)=H_j\rtimes E_j\) is split Frobenius with kernel \(H_j\),
- \(H_j\cap H_j^g=1\) whenever \(g\notin N_G(H_j)\),
- the orders \(h_j=|H_j|\) are pairwise coprime.

Then the union of all conjugates of the \(H_j^\#\) misses a point of
\(G^\#\).

This is the needed interface of
[SolvableFrobeniusTIKernelsUncovered](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/SolvableFrobeniusTIKernelsUncovered.lean).
The proof below uses the linear characters of the kernels and at
most one additional pair of local characters in one case.

Write \(P_j\) for the union of the conjugates of \(H_j^\#\), and
\[
 e_j=|E_j|,\quad A_j=|H_j/H_j'|,\quad
 r_j=(A_j-1)/e_j,\quad
 \mu_j=|P_j|/n=(h_j-1)/(e_jh_j).
\]
The formula for \(\mu_j\) follows by counting distinct conjugates.
The \(P_j\) are pairwise disjoint by coprimality. Each \(A_j>1\)
by solvability, and the \(A_j\) are distinct odd integers. Freeness
passes to the abelianization by Lemma 2.2's first paragraph. Thus
\(e_j\ge3\) is odd and \(r_j\) is positive and even.

### Character arithmetic

Use the ordinary irreducible character list and orthogonality proved
in [§27 of the manuscript](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4704-L4785).
One can avoid choosing an order on an algebraic field. For scalars in
\(\mathbb Q[\zeta_{4n}]\) take the mean of the conjugates over all
primitive powers after computing the usual Hermitian sum. The
resulting inner product is rational and positive definite. Indeed,
for a polynomial \(f\) over \(\mathbb Q\) the sum of
\(f(\omega)\overline{f(\omega)}\) over *all* \(m\)-th roots is
\(m\sum a_j^2\), where the \(a_j\) are its coefficients reduced
modulo \(X^m-1\), by the geometric sum. To isolate the primitive
roots for \(m=4n\), first multiply \(f\) by the rational polynomial
idempotent that is 1 modulo \(\Phi_m\) and 0 modulo
\((X^m-1)/\Phi_m\). This idempotent comes from Bézout. The formula
proves positivity and definiteness on primitive-root values.
Rational inner products, in particular character multiplicities, are
unchanged. Write \([f,g]\) for this normalized rational pairing.

Here are the character facts used beyond orthogonality. The
irreducibles form a basis of class functions over the cyclotomic
field. A permutation of the classes induced by an automorphism and
its permutation of the irreducibles have the same number of fixed
points, by computing the trace in the two bases **before** averaging
scalars. Inversion likewise permutes the classes and sends
\(\chi\) to \(\bar\chi\). In a group of odd order only the identity
class is inversion-invariant, since an element of odd order cannot
induce the nontrivial inversion automorphism on a cyclic subgroup.
Hence only the principal irreducible is self-dual.

Every \(1\ne u\in E_j\) fixes only the identity class of \(H_j\)
by Lemma 2.1. Therefore \(E_j\) acts freely on the nonprincipal
irreducibles. No orbit is its own dual. Otherwise some \(u\) would
exchange a character and its dual, and \(u^2\) would fix the
character. The \(A_j\) linear characters are precisely the
irreducibles of the abelianization inflated to \(H_j\). Indeed an
abelian group's simple blocks are one-dimensional by scalarity.
So there are \(r_j\) orbits of nonprincipal linear characters.

Choose a representative \(\theta_a\) for each orbit used, with degree
\(d_a\), and denote the dual orbit by \(a^*\). For a fixed \(j\) put
\[
    \alpha_{j,a}=\operatorname{Ind}_{H_j}^G(\theta_a-d_a1_{H_j}).
\]
This is an integral linear combination of irreducibles. Explicitly
the induction formula sums over cosets on which the conjugate belongs
to \(H_j\). Pairing with a character of \(G\) and changing variables
gives its restriction pairing on \(H_j\), an integer by splitting the
restricted matrix module. The principal coefficient is \(-d_a\).
The function vanishes off \(P_j\), including at the identity. On
\(H_j^\#\) it equals \(\sum_{u\in E_j}\theta_a^u-e_j d_a\), since
all returning conjugators normalize \(H_j\). This expression also
vanishes at 1. Summing on \(H_j\), with factor \(1/e_j\) for the
normalizer, gives
\[
 [\alpha_{j,a},\alpha_{j,b}]=[a=b]+e_j d_a d_b,\qquad
 \bar\alpha_{j,a}=\alpha_{j,a^*}.                                      \tag{1}
\]
Distinct supports give zero cross terms.

## 5. Parity and the cost of missing a linear character

By (1) the difference \(\alpha_{j,a}-\alpha_{j,a^*}\) has norm
squared 2. Its integral coefficients are antisymmetric under
duality, so it is \(\chi_{j,a}-\bar\chi_{j,a}\) for a nonprincipal
irreducible of \(G\). The assigned unordered pairs are distinct for
distinct unordered pairs of local orbits, by orthogonality of the
differences. This argument needs no assertion that every irreducible
of \(G\) occurs.

Choose \(i\) minimizing **abelianization order** \(A=A_i\). Write
\(e=e_i\), choose one nonprincipal linear orbit \(a\) there and put
\(\alpha=\alpha_{i,a}\), \(\chi=\chi_{i,a}\), \(f=\chi(1)\).
For an orbit \(b\) of \(H_j\) let \(y_{j,b}=[\alpha_{j,b},\chi]\).
The two entries at \(i,a\) and \(i,a^*\) differ by 1. Every other
dual pair has equal entries by orthogonality with
\(\chi-\bar\chi\).

Let \(Z\) consist of all \(j\ne i\) where the \(y_{j,b}\) vanish for
**all** nonprincipal linear orbits of \(H_j\). Then
\[
                   \sum_{j\in Z} r_j\le e-1 .                         \tag{2}
\]
Indeed fix \(j\in Z\) and a linear orbit \(b\) there, put
\(\beta=\alpha_{j,b}\), \(\psi=\chi_{j,b}\). In
\([\alpha,\beta]=0\) the principal term is 1. The pair
\(\chi,\bar\chi\) contributes 0 by the definition of \(Z\).
On \(\psi,\bar\psi\) the coefficients of \(\alpha\) coincide, say
they are \(z,z\), and those of \(\beta\) differ by 1. All other
nonprincipal pairs contribute even integers since both coefficient
lists coincide with their dual there. Thus \(z\) is odd. These
distinct pairs cost at least \(r_j\) in the norm squared of
\(\alpha\). Its own pair costs at least 1 and the principal entry
costs 1. Equation (1) gives the budget \(e+1\), proving (2).

## 6. The projection estimate

Set \(m_j=[1_{P_j}\chi,1_{P_j}\chi]\). The disjoint supports and the
identity give
\[
                      \sum_j m_j\le 1-f^2/n.                           \tag{3}
\]
For any sublist of the orbits at \(j\), let \(d,y\) be the columns
of their degrees and \(y_{j,b}\) entries. Project \(1_{P_j}\chi\)
onto the rational span of their \(\alpha_{j,b}\). Its squared norm
is at least that of its projection, so (1) yields
\[
 m_j\ \ge\ y^t(I+e_j dd^t)^{-1}y
   =\min_{t\in\mathbb Q}\left(\sum_b(y_b-t d_b)^2+t^2/e_j\right).       \tag{4}
\]
The minimum denotes substitution of
\(t=e_j(d^ty)/(1+e_j d^td)\), obtained by completing the square.
Equivalently multiply the Gram matrix by
\(I-e_j dd^t/(1+e_j d^td)\) to check the inverse.

For \(j\ne i\) outside \(Z\), take all the nonprincipal linear orbits.
If the entries are equal to a common nonzero integer, (4) gives at
least \(r_j/A_j\). If two differ, each occurs at least twice by
duality. Their four terms alone give at least 1 for any \(t\), since
\(2(u-t)^2+2(v-t)^2\ge(u-v)^2\). Therefore
\[
 m_j\ge r_j/A_j,\qquad
 \mu_j\le\frac{A_j}{A_j-1}m_j\quad(j\ne i,\ j\notin Z).               \tag{5}
\]
For \(i\), use the pair of entries \(k+1,k\). The minimum in (4)
is \(1/2+(2k+1)^2/(2(2e+1))\), so
\[
                            m_i\ge(e+1)/(2e+1).                        \tag{6}
\]

**A small extra term.** Suppose \(A=2e+1\) and \(H_i\) is nonabelian.
Then
\[
                   e\ge7,\qquad m_i\ge(e+1)/A+2/(9A).                 \tag{7}
\]
To see this, take a nonabelian Sylow factor \(S\) of \(H_i\) from
Lemma 2.2. There is a nonabelian quotient \(Q\) of \(S\) with
\(Q'\) central of prime order. Indeed the nontrivial normal subgroup
\(S'\) has \([S',S]<S'\). For example the upper central series
reaches \(S\) since nontrivial \(p\)-groups have nontrivial center.
If \(S'\le Z_j(S)\) for the first time at \(j\), then
\([S',S]\le Z_{j-1}(S)\cap S'<S'\). Kill \([S',S]\), then
factor the central derived group down to prime order.

Some irreducible of \(Q\) is nontrivial on \(Q'\) by faithfulness of
the regular representation. Its degree \(d\) satisfies
\(d^2=[Q:Z(Q)]\mid A\). Indeed \(Q'\) acts by faithful scalars, so
at a noncentral element conjugation by a suitable element multiplies
the trace by a nontrivial scalar. Thus the trace vanishes there.
On the center the trace times its conjugate equals \(d^2\).
Orthogonality proves the formula, and \(Q/Z(Q)\) is an abelian
quotient of \(H_i\). In particular \(d\ge3\) is odd and \(d^2\le A\).
This excludes \(e=3,5\) as neither 7 nor 11 has such a square divisor.

Inflate this character and use its orbit and the dual in (4) along
with the original pair. Their two new entries are equal, say \(c,c\).
The minimum becomes
\[
 \frac12+\frac{(2k+1)^2}{2A}
 +\frac{2A}{A+2ed^2}
   \left(c-\frac{de(2k+1)}A\right)^2 .
\]
If \(|2k+1|\ge3\), the first terms give an extra \(4/A\).
Otherwise \(de/A=d/2-d/(2A)\) is at distance at least \(1/3\)
from the integers since \(d\) is odd and \(d^2\le A\), \(A\ge9\).
The coefficient of the square is at least \(2/A\), proving (7).

## 7. Closing the inequalities

Suppose the union covers \(G^\#\). Then
\(\sum_j\mu_j=1-1/n\). Put \(R_0=(A+2)/(A+1)\).
For \(j\ne i\) we have \(A_j\ge A+2\). By (2) and (5),
\[
 \sum_{j\in Z}\mu_j\le\sum_{j\in Z}\frac{r_j}{A_j-1}
       \le \frac{e-1}{A+1},\qquad
 \sum_{j\ne i,\ j\notin Z}\mu_j\le R_0(1-m_i-f^2/n).
\]
More generally one may use any upper bound \(B\) for the first sum
and any \(R>1\) bounding \(A_j/(A_j-1)\) on the second index set.
Since \(f\ge1\), the cover forces
\[
                           1<\mu_i+B+R(1-m_i).                          \tag{8}
\]
The strict sign follows from \(Rf^2>1\).

If \(A\ge4e+1\), (6) bounds the right hand side of (8) by
\[
 \frac1e+\frac{e-1}{4e+2}
      +\frac{4e+3}{4e+2}\frac e{2e+1}<1.
\]
After clearing the positive denominator \(e(4e+2)(2e+1)\), the
gap is \(2e^3-2e^2-5e-2>0\) for \(e\ge3\).

The only other possibility is \(A=2e+1\), because \(r_i\) is even.
The baseline estimate with \(\mu_i\) replaced by \(2/A\) gives
\[
              2/A+(e-1)/(A+1)+R_0 e/A
                     =1+1/(A(A+1)).                                  \tag{9}
\]
For \(H_i\) nonabelian we must allow
\(\mu_i\le1/e=2/A+1/(eA)\), but (7) subtracts \(2R_0/(9A)\).
The resulting excess over 1, multiplied by \(A(A+1)\), is at most
\(3+2/e-2(2e+3)/9<0\) for \(e\ge7\).

It remains that \(H_i\) is abelian, so \(\mu_i=2/A\) exactly.
If \(\sum_{j\in Z}r_j<e-1\), subtract \(1/(A+1)\) in (9).
If some \(j\in Z\) has \(A_j\ge A+4\), subtract at least
\(4/((A+1)(A+3))\), since \(r_j\ge2\). Either saving exceeds
\(1/(A(A+1))\).

Otherwise \(Z\) is a singleton with \(A_j=A+2,\ r_j=e-1\).
Thus \(e_j=(A+1)/(e-1)=2+4/(e-1)\) is odd integral. The only
possibility is \(e=5\) and \(A=11,\ A_j=13\). No abelianization in
the family can have order 15. Its characteristic subgroup of order
3 would admit a free action of a nontrivial odd-order complement,
which is impossible. Hence on the remaining indices \(A_k\ge17\).
Taking \(R=17/16\) gives
\[
                  2/11+4/12+(17/16)(5/11)=527/528<1.
\]
Every case contradicts (8). This proves Theorem 2, and Section 3
then proves Theorem 1. \(\square\)

## 8. Arithmetic cost and interface

All group operations in Sections 1–3 use masks and quotient tables
of subgroups of \(G\). With \(n=|G|\) there are at most \(n\) Sylow
subgroups per prime by conjugacy, hence at most \(n+n^2\) entries in
each of the lists \(\mathcal D_p\) before removing duplicates. One
can enumerate all \(2^n\) masks and test maximality and the split
Frobenius condition by nested mask searches. In Lemma 2.2 use the
order of the current quotient as the decreasing parameter. The
assertion at each bound is the conjunction of the finite tests on
the invariant sections of the fixed kernel. For the action on \(V\)
the second descent uses the quotients by successive centers. Each
descent has at most \(n\) strict steps. All primes are obtained by
trial division within the current group order.

The finite-field arguments only need to split \(X^m-1\) for
\(m\le n\) prime to the characteristic. Repeatedly find an
irreducible factor of the remaining monic polynomial by finite
division tests, adjoin a root by the polynomial quotient, then strip
one linear factor. The total degree is at most \(m!\), so field
tables, eigenspaces and matrix products have primitive recursive
bounds. The characteristic-zero lists in Sections 4–6 are those of
the manuscript's §27. Use a common cyclotomic exponent \(4n\) since
all subgroup and quotient orders divide \(n\). Once the recognition
lemma supplies the lists, inductions, restrictions, traces,
orthogonality and the rational norm tests are finite sums. The
projection calculation uses only rational arithmetic on integer
coefficient lists. The arguments involving angles or distances reduce
to the displayed squares of rational numbers.

In the base language each primitive recursive test has a computation
trace. Bounded traversals can accumulate their traces and the current
list as a single existential invariant, using the manuscript's §2
convention. The proofs of the Sylow, transfer and ordinary character
lemmas are imported at the level of the arithmetic paper. No soundness
claim about Lean, MM0 or arbitrary induction is used.

### Comparison with the pinned Axiom proof

- [OddOrder/NoMinimalSimpleGroupOddOrder](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/NoMinimalSimpleGroupOddOrder.lean)
  calls the non-Type-I maximum lemma before constructing and orienting
  a Type P pair.
- [Representations/TypeIMaximalSubgroupFrobenius](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIMaximalSubgroupFrobenius.lean)
  supplies a nontrivial fixed-point-free complement for Type I.
  The [ordinary theorem](ordinary.md) uses the local test
  \(\kappa(M)=\varnothing\) with a Sylow normalizer hypothesis
  supplied in [the configuration argument](configuration.md).
  Theorem 1 then replaces the final call to
  [Representations/NotAllMaximalSubgroupsTypeI](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/NotAllMaximalSubgroupsTypeI.lean)
  in the case of no pair.
- Section 3 bypasses
  [Local/AllTypeIKernelPartition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/AllTypeIKernelPartition.lean)
  for this use. Theorem 2 supplies the concluding contradiction without
  an extension of the isometry to full coherent families.
- [Local/MaximalSubgroupTypeDichotomy](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/MaximalSubgroupTypeDichotomy.lean)
  can be replaced here by the [complement theorem](../B4/KappaComplement.md),
  the [reciprocal pair theorem](kappa-pair.md) and the
  [prime fixed subgroup lemma](prime-core.md).

## 9. Reproduction and related papers

Run `node check.mjs` from this directory with a recent Node.js runtime.
The script needs no packages or network. The saved run is in
[check-results.txt](check-results.txt).

- Nine exact polynomial checks include the signs in §7, proved for
  the indicated rays by expanding in a nonnegative variable. BigInt
  coefficients are compared directly.
- The script compares the two rational forms of the nonlinear
  projection on 128,250 inputs by cross multiplication. It checks
  14,641 parity cases separately.
- Five cyclic kernels and two nonabelian kernels of orders 343 and
  729 test the character calculation in (1). Cyclotomic sums use
  integer coefficient vectors modulo the prime-order cyclotomic
  polynomial. The order-729 example has \(A=27,\ e=13,\ d=3\), so
  it exercises the nonlinear boundary case of (7). The supplied
  character rows are checked for orthogonality and compatibility
  with the action. These tests do not construct every matrix module.
- An ambient group of order 15,309 gives a proper TI normalizer of
  order 21. Enumerating the conjugators gives 729 conjugates of the
  order-seven kernel with support size 4,374. The induced row has
  squared norm 4 and principal coefficient \(-1\).

The tests check finite instances. The related arguments are as follows.

1. [Paired character estimate](paired-characters.md) derives the
   character ratio from two reciprocal elementary cores with trivial
   intersections for their abelian Fitting subgroups.
2. [Field obstruction](paired-field.md) excludes the normalizing
   action of a conjugate generator on the smaller side, using the
   ratio when a regular character exists.
3. [Supporting character bounds](support-characters.md) derive two
   integral characters, a bound on the abelianization of a nilpotent
   kernel with a cyclic invariant subgroup, and the norm and parity
   arguments for the two supporting subgroups.
4. [Ordered-pair theorem](ordered-pair.md) combines the preceding
   results and derives the necessary action or a contradiction from
   the elementary semidirect products and a normalizer condition.

5. [Nilpotent-core reduction](core-reduction.md) and the
   [maximal-intersection theorem](../B4/MaximalIntersections.md)
   allow nilpotent normal Hall cores in the pair and only the
   original tests on \(\mathcal D_r\).

6. [The fixed row](fixed-row.md), [centralizer packets](centralizer-packets.md)
   and [one inner complement](one-inner.md) treat the possibility
   of a trivial inner complement. The [configuration theorem](configuration.md)
   assembles these results and handles two trivial inner complements.
7. [Rank-three uniqueness](rank-three.md), [normal Hall subgroups](sigma-core.md),
   [length one](length-one.md), [plane action](plane-action.md) and
   [plane centralizers](../B4/Planes.md) are unconditional local results
   for the proposed minimal simple counterexample.
8. [The ordinary theorem](ordinary.md) derives the requisite split
   Frobenius property from the cyclic external Sylow test and placement
   of noncyclic Sylow normalizers.

9. [Separation](sigma-separation.md), the
   [complement theorem](../B4/KappaComplement.md),
   the [reciprocal pair theorem](kappa-pair.md) and
   the [prime fixed subgroup lemma](prime-core.md)
   supply the structural input to the configuration theorem.
