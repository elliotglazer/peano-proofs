# B1. Centralizer packets for a nilpotent-core maximal subgroup

We work in a hypothetical minimal nonabelian simple group \(G\) of
odd order. Write \(g=|G|\), and \(H^\#=H\setminus\{1\}\). All
proper subgroups are solvable. In this paper a maximal subgroup
\[
                  T=Y\rtimes A,\qquad A\cong C_n,\quad n>1
\]
has a nilpotent normal Hall subgroup \(Y\), with
\[
             C_Y(a)=B\le Y'\quad(1\ne a\in A),\qquad
                    B\text{ cyclic of order }m>1 .
\]
Thus \(W=AB\) is a direct product. Assume \(W_0=A^\#B^\#\)
has trivial intersections outside \(W\). For prime \(B\) this follows when
\(A\le F\) in a reciprocal maximal \(S\), \(F^\#\) has trivial
intersections outside \(S\), and \(N_S(B)=W\). Indeed, a
returning conjugator takes the nonidentity \(A\)-part into
\(A\) and so lies in \(S\). When \(B\) is prime it then
normalizes \(B\). For composite \(B\) the same argument uses
\(N_S(B_1)=W\) for all \(1\ne B_1\le B\).

Fix a prime \(q\mid m\), let \(Q=Y_q\), \(B_q=B\cap Q\),
and \(T_1=Q\rtimes A\). The subgroup \(Q\) is Sylow in \(G\)
with \(N_G(Q)=T\), by normalizer growth, maximality and
simplicity. In particular \(Q\) is nonabelian and
\(1\ne B_q\le Q'\).

## 1. Centralizers modulo the normal \(q'\)-subgroup

The [local fusion theorem](../B4/LocalFusion.md) gives control by
\(T\) of all \(G\)-fusion of subgroups of \(Q\). Indeed its
characteristic nontrivial subgroup of \(Q\) has normalizer
containing \(T\), hence equal to \(T\). Conjugation by \(T\)
on \(Q\) is already induced by \(T_1\).

For \(x\in Q^\#\) write
\[
     C=C_G(x),\quad P=C_Q(x),\quad J_x=O_{q'}(C),\qquad
                        \pi=\{q\}\cup\pi(n) .
\]
Here \(\pi(n)\) denotes the primes dividing \(n\).
We claim
\[
          C=J_x\rtimes C_{T_1}(x),\qquad
          (|J_x|,n)=1\quad\text{if }x\text{ is }Q\text{-conjugate
          into }B_q.                                                \tag{1}
\]
For every prime \(r\mid n\) and every \(b\in B_q^\#\), the
Sylow \(r\)-subgroup \(A_r\) of \(A\) is Sylow in \(C_G(b)\).
Indeed any element of \(C_G(b)\) normalizing \(A_r\) conjugates
\(ab\) into \(W_0\) for \(1\ne a\in A_r\), hence belongs to
\(W\). The assertion follows by normalizer growth. Likewise
\(B_q\) is Sylow in \(C_G(a)\) for every \(a\in A^\#\).

To prove (1), first \(P\) is Sylow in \(C\). A Sylow subgroup
of \(C\) containing \(P\) can be conjugated into \(Q\),
taking \(x\) to \(x'\). Then \(x,x'\) are \(T_1\)-conjugate,
so \(|C_Q(x')|=|P|\), proving the assertion by order.
Further \(C_{T_1}(x)\) controls all \(C\)-fusion on \(P\).
For a conjugation from a subgroup of \(P\) into \(P\), adjoin
\(x\) to the domain and use control by \(T_1\).

For clarity, in any solvable \(C\) this control implies
\(C=J_x C_{T_1}(x)\). Indeed modulo \(J_x\) the Fitting
subgroup is the \(q\)-core, by taking preimages of normal
\(q'\)-subgroups. If \(H\) is its preimage, \(L=P\cap H\)
is Sylow in \(H\) and maps onto the Fitting subgroup.
Consequently
\[
            C=H N_C(L),\qquad C_C(L)\le H=J_x L .
\]
The first statement is Sylow conjugacy in \(H\), and the second
uses self-centralization of the Fitting subgroup as proved in
[the nilpotent-core reduction, §3](core-reduction.md).
Each normalizer action on \(L\) comes from \(C_{T_1}(x)\),
proving the equality.

If \(x\) is not \(Q\)-conjugate into \(B_q\), then
\(C_{T_1}(x)=P\). Otherwise a commuting element with nontrivial
\(A\)-part could have that part conjugated into \(A^\#\) by
\(Q\), putting \(x\) into \(B_q\), as in
[the fixed-row proof, §2](fixed-row.md). In the other case we
can assume \(x\in B_q\), and \(C_{T_1}(x)=P\rtimes A\).
No \(1\ne a\in A\) centralizes \(P\), since \(P\) contains
\(C_Q(B_q)\) properly larger than \(B_q\). For this strict
inequality take the normalizer of \(B_q\) in \(Q\). It is
larger than \(B_q\) by normalizer growth. The commutator with
\(A\) of any element in it centralizes \(B_q\), as \(A\) acts
trivially on \(B_q\). If the centralizer were \(B_q\), then
\(A\) would act trivially on the nontrivial quotient of this
normalizer by \(B_q\), contradicting fixed-point lifting.
Thus \(J_x\cap A=1\), since a member of the intersection
centralizes \(P\) by taking commutators in \(P\cap J_x\).
The Sylow assertion for \(C_G(b)\) and normality now give
\((|J_x|,n)=1\) and prove (1).

## 2. An integral extension and its support

For \(x\in Q^\#\) call \(xJ_x\) its packet, and let \(\Omega_q\)
be the union of their \(G\)-conjugates. Distinct \(T_1\)-classes
in \(Q^\#\) give disjoint unions by fusion and the \(q\)-part
of each element. Each class representative contributes
\([G:C_G(x)]\) disjoint translates of its packet. Indeed
\(J_x\) is normal in \(C_G(x)\), and different \(q\)-parts
separate the translates. Thus
\[
                      \frac{|\Omega_q|}{g}
                         =\frac{|Q|-1}{n|Q|}.                       \tag{2}
\]
The support avoids the union \(\mathcal W\) of the conjugates
of \(W_0\). Otherwise the \(q\)-part would be conjugate into
\(B_q^\#\) and the \(q'\)-part would have order divisible by
a prime dividing \(n\), contrary to (1).

For \(B=B_q\) there is an isometry \(\tau\) on the \(T_1\)-class functions
supported on \(Q^\#\) and the \(T_1\)-conjugates of
\(A^\# B_q^\#\). On the packets and their translates it extends
the value at the \(q\)-part, and on \(G\)-translates of
\(A^\# B_q^\#\) it extends the value on that set. Elsewhere it
is zero. This is well defined and preserves inner products by
(1), the packet counts and trivial intersections on \(W_0\).
For the second set note also that conjugation of two of its
members by \(G\) forces that conjugator into \(W\), so the
members coincide. The centralizer in both \(G\) and \(T_1\) is \(W\).
The map preserves the principal coefficient
by the same counts. It sends virtual characters to virtual
characters. As in [the Type I packet proof, §2](../B4/TypeISupport.md),
test on each elementary subgroup \(V\) using elementary-subgroup
induction in [Peano Proofs §27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4704-L4785).
If \(q\nmid |V|\) the extension vanishes there. Otherwise write
the nilpotent \(V\) as the product of \(V_q\) and its \(q'\)-factor.
If \(V_q\) has no element conjugate into \(B_q^\#\), conjugate
\(V_q\) into \(Q\). For every \(1\ne v\in V_q\) all commuting
\(q'\)-elements lie in \(J_v\) since \(C_{T_1}(v)=C_Q(v)\)
by Section 1 and fusion. Thus the restriction is the original
function on \(V_q\) inflated along the product projection.
The same conclusion holds if \((|V|,n)=1\), since then the
commuting \(q'\)-factor lies in \(J_v\) by (1) even when \(v\)
is conjugate into \(B_q^\#\).

In the remaining case conjugate a nonidentity member of \(V_q\)
into \(B_q\), say \(b\). The nontrivial \(\pi(n)\)-factor of
\(V\) lies in \(C_G(b)\). It can be conjugated into \(A\) inside
this centralizer, using (1) and coprime complement conjugacy
first across \(J_b\) and then across \(C_Q(b)\). Choose a
nonidentity member \(a\) of this factor. Now \(V_q\le C_G(a)\)
and \(B_q\) is Sylow there. Moreover \(C_G(a)\) conjugates
no member of \(B_q^\#\) to another by a conjugator outside
\(W\), by the intersections of \(W_0\). Conjugating \(V_q\)
into \(B_q\) inside \(C_G(a)\) therefore already uses an element
of \(W\), since \(b\in V_q\). So \(V_q\le B_q\).
The remaining \(\pi'\)-factor centralizes \(ab\), hence is trivial.
Thus \(V\) lies in \(W\), and the restriction is just that of
the original function on \(T_1\). This proves integrality.

For arbitrary cyclic \(B\), order its primes
\(q_1,\ldots,q_d\). For each \(i\) retain only members of
\(\Omega_{q_i}\) whose orders avoid all earlier primes.
These retained sets are disjoint, and their combined density
is at least
\[
            \frac1n\left(1-\frac1{\prod_i|Y_{q_i}|}\right).         \tag{3}
\]
Indeed inside each solvable \(J_x\) at \(q_i\), take a Hall
subgroup avoiding the earlier primes. Its relative size is at
least \(1/\prod_{j<i}|Y_{q_j}|\) since these are global Sylow
orders. Apply (2) and telescope the lower bounds. This proof
does not require any disjointness assumption on the original
packets at different primes.

## 3. When the Sylow subgroup must have trivial intersections

Suppose
\[
                             n\nmid q^2-1                            \tag{4}
\]
and that every maximal subgroup containing the normalizer of
a largest nontrivial intersection of distinct Sylow \(q\)-subgroups
is either conjugate to \(T\), or has abelian Sylow \(q\)-subgroups
of rank at most two. In fact it suffices that at least one such
maximal is available at each intersection. Then **distinct Sylow
\(q\)-subgroups of \(G\) intersect trivially**.

We give the details, allowing composite \(n\) and cyclic \(B_q\)
of arbitrary nontrivial \(q\)-power order. A nonzero elementary
abelian section on which \(A\) acts freely off zero has dimension
at least three by (4). Indeed the eigenvalues of a generator
must have order \(n\), and in dimensions one and two they
would lie in the field of order \(q^2\).

Write \(Z=Z(Q)\). If \(A\) acts nontrivially on \(Z\), the
commutator summand \([Z,A]\) has a nonzero elementary abelian
subgroup on which \(A\) acts freely off zero, by averaging
on \(Z\). In fact every nonidentity element of \(A\) has fixed
subgroup \(Z\cap B_q\), disjoint from that summand. Hence \(Z\)
already has rank at least three. Otherwise \(Z\le B_q\) is
cyclic. In this case, putting \(Z_2/Z=Z(Q/Z)\), the \(A\)-action
on \(Z_2/Z\) is free off the identity. To see this, first
\([Q,A]=Q\), since \(B_q\le Q'\) and fixed-point lifting gives
no nonzero fixed points on \(Q/Q'\). If a coset in \(Z_2/Z\)
is fixed by some nonidentity member of \(A\), it lifts to a
member \(b\in B_q\cap Z_2\). Then commutation with \(b\) gives
an \(A\)-invariant homomorphism \(Q\to Z\). This vanishes on
\([Q,A]=Q\), so \(b\in Z\), as claimed.
In particular the subgroup \(V\) killed by \(q\) in \(Z_2/Z\)
has dimension at least three.

No nontrivial proper subgroup \(D_1\) of \(Q\) can have abelian
normalizer in \(Q\) of rank at most two. Otherwise that normalizer
contains \(Z\), so \(Z\) must be cyclic by the preceding argument.
If \(Z\le D_1\), then \(Z_2\) normalizes \(D_1\), impossible
since it has a section of rank at least three. If \(Z\nleq D_1\)
we need a little more care because \(Z\) may have order greater
than \(q\). Let \(Z[q]\) be its subgroup of order \(q\).
If \(Z[q]\le D_1\), the preimage of \(V\) in \(Z_2\) normalizes
\(D_1\), since its commutators with \(Q\) have order dividing
\(q\). Otherwise \(Z\cap D_1=1\). Then \(D_1\) is cyclic since
\(ZD_1\) is abelian of rank at most two. For a generator \(x\)
of \(D_1\), commutation with \(x\) defines a homomorphism
\(V\to Z[q]\) with kernel of dimension at least two. The
preimage of this kernel centralizes \(x\), contains \(Z\)
and lies in \(N_Q(D_1)\). Its image modulo \(Z\) contains that two-dimensional
kernel. If the preimage is abelian of rank at most two, this
alone need not contradict the rank bound, since \(Z\) could
consist of powers. Here the preimage of \(V\) admits an
\(A\)-equivariant power map
\[
                         V\longrightarrow Z/Z^q,\qquad
                          yZ\longmapsto y^q Z^q .
\]
It is a homomorphism by the class-two power formula, as \(q\)
is odd and the commutators are killed by \(q\). It is zero since
\(V\) has no fixed summand and \(A\) centralizes \(Z\).
Thus each vector in the kernel of commutation with \(x\) lifts
to an element of order dividing \(q\), adjusting by \(Z\).
Two independent such lifts and \(Z[q]\) now contradict the rank
bound in the abelian normalizer.

If \(D_1=Q\cap Q^z\ne1\) were of largest order among intersections
of distinct Sylows, both \(N_Q(D_1)\) and \(N_{Q^z}(D_1)\) would
strictly contain \(D_1\). The abelian alternatives for a maximal
over \(N_G(D_1)\) have just been excluded. A conjugate of \(T\)
has a unique Sylow at \(q\), itself Sylow in \(G\). It would
have to equal both \(Q\) and \(Q^z\) by the largest-intersection
choice. This proves the claim.

It follows also that \(Y^\#\) has trivial intersections outside
\(T\). Indeed a noncyclic Sylow subgroup of odd prime order
power contains an elementary abelian plane by
[the noncovering proof, Lemma 2.3](odd-order.md).
Hence \(Q\) is normal in every proper overgroup by the
coprime-generation and Fitting argument in
[the core reduction, §3](core-reduction.md), using that plane.
An intersection of \(Y\) and \(Y^z\) containing a nonidentity
\(q\)-element forces \(Q=Q^z\) directly. For another prime order
the centralizer of a common element contains \(Q,Q^z\) by
nilpotence, forcing equality again by the overgroup assertion.

## 4. Fixed rows when \(B\) has prime order and \(n\mid q^2-1\)

Now assume \(B=B_q\) has order \(q\) and \(n\mid q^2-1\). The
[fixed-row theorem](fixed-row.md) holds with the following
changes, **without assuming trivial intersections of \(Y\)**.

* In the local calculations replace \(Y,T\) by \(Q,T_1\).
* In the ambient group replace induction from \(T_1\) of the
  supported class functions by \(\tau\) of Section 2, and
  replace \(\mathcal Y\) by \(\Omega_q\). In particular
  \(Y_i=\tau\operatorname{Ind}_Q^{T_1}(\theta_i-D)\).
* Keep the array and \(D,k,R_i\) as constructed there. The
  identities \(Y_i=R_i-D R_0\) and the projection estimate (3)
  of that proof hold with these changes.

Here is a verification of all the required modifications.
The array argument uses only \(W_0\) and its trivial intersections.
The construction of \(\psi_i,\theta_i\) uses the group
\(T_1\) and its quotient alone. In Section 3 of that proof
replace \(I_i\) by
\[
                   \tau\left(\psi_i-1-k\sum_j\beta_j\right).
\]
The local character is supported in the stated domain since it
vanishes at 1 and at elements conjugate into \(A^\#\). On
\(\Omega_q\) it equals \(Y_i/n\) and on \(W_0\) it equals
\(\alpha_i(b)-1\), just as required. By Section 2 the integrality,
inner products and principal coefficients in Sections 3–4 of
that proof are therefore unchanged, using also
\(H_a=\tau\operatorname{Ind}_Q^{T_1}(\gamma_a-d_a)\).
In particular the bounds (5) and relations (6)–(11) of the
fixed-row proof hold up to the outstanding assertion (10).

To prove (10), set \(H=Q/\langle B^Q\rangle\), where the
denominator denotes the normal closure. The \(A\)-action is free
on \(H^\#\) by fixed-point lifting. We have
\[
           |H/H'|=|Q/Q'|\ge q^2,\qquad |H|\ge D^2 .
\]
The first follows from \(B\le Q'\) and noncyclicity of \(Q\).
The second follows because \(H\) maps onto \(Q_0/B\), the
central quotient of the minimal image in Section 2 of the
fixed-row proof. If \(|H/H'|>4n^2\), use the first consequence
of [the supporting bounds, Lemma 3.2](support-characters.md)
on the free family inflated from \(H\). Its weight
\((|H|-1)/n\) suffices by (11) and (5) of the fixed-row proof.
All linear characters inflate from \(H\).

In the remaining case \(n\nmid q-1\) since otherwise
\(2n\le q-1\). Every elementary abelian section of \(H\) invariant
under \(A\) is a sum of irreducible modules of dimension two.
Indeed every eigenvalue of a generator has order \(n\) by
freeness on the nonzero vectors, and the splitting field is
the quadratic field with no such root in the base field.
Thus \(|H/H'|\) is an even power of \(q\), and it is \(q^2\)
since \(2n\le q^2-1\) and \(|H/H'|\le4n^2\).
The abelianization is elementary abelian and irreducible.
If \(H'\ne1\), commutation gives a nonzero quotient of the
exterior square of this plane on \(H'/[H',H](H')^q\).
A one-dimensional section is impossible, so \(H\) is abelian.
Its linear family alone now has the required weight
\((|H|-1)/n\), and (10) follows directly from (5) and (9) of
the fixed-row proof. In neither case is the central-subgroup
congruence for a non-TI group needed.

Section 8 of the fixed-row proof now gives the signed rows and
the desired projection estimate. The hypotheses used in
[the one-inner-complement proof](one-inner.md) on that side
are exactly these identities, disjointness from
\(\mathcal F\) and \(\mathcal W\), and density less than \(1/n\).
The last two follow because all packets contain a nonidentity
\(q\)-part, \(q\nmid |F|\), and (2) holds. Thus that contradiction
also follows with these packet hypotheses.

## 5. Arithmetic costs and scope

Solvable Hall existence and the coprime conjugations in Section 2
can be performed on finite tables. For Hall existence induct
modulo a minimal normal elementary abelian subgroup \(V\), and
take the inverse image of a Hall subgroup in the quotient.
If the prime of \(V\) is to be excluded, split this last extension.
For a set section over the quotient \(E\) let \(c(x,y)\) be its
multiplication defect on the left in additive \(V\). Associativity
gives
\[
       c(x,y)+c(xy,z)=x c(y,z)+c(x,yz).
\]
Averaging over \(z\in E\) gives
\(c(x,y)=b(x)+x b(y)-b(xy)\) for
\(b(x)=|E|^{-1}\sum_z c(x,z)\). Subtract \(b\) from the section.
The coprime conjugacy in (1) uses elementary affine averaging
along a characteristic elementary abelian series as in
[the Type I argument, §9](../B4/TypeISupport.md).

The choices of normal subgroups, fixed spaces and relative
ranks in Sections 1–3 are searches over masks in the original
table and linear algebra on its elementary abelian sections.
The packet values and virtuality tests use the same group
lists and finite character operations as the fixed-row argument.
Section 4 involves at most \(g\) degree comparisons in the local
character list, with the verified initial segment recorded as a
trace for existential induction in \(I\Sigma_1\).

The relevant source distinctions are the alternatives in
[LocalTypesIIThroughV](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/LocalTypesIIThroughV.lean).
Here the centralizer packets are derived from the local fusion
formula, and (4) is tested on the entire cyclic outer order.
No general theorem that all nilpotent Hall cores have trivial
intersections is assumed.
