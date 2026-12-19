# B1. Ordinary maximal subgroups from one local test

Work in a finite nonabelian simple group \(G\) of odd order
whose proper subgroups are solvable. Use
\(\sigma(M)\) and \(K_M=O_{\sigma(M)}(M)\) as in
[the normal Hall theorem](sigma-core.md). A prime dividing
\(|M|\) outside \(\sigma(M)\) is called external in \(M\).

Call a maximal subgroup \(M\) **ordinary** if every cyclic
Sylow subgroup of \(M\) at an external prime acts freely
on \(K_M^\#=K_M\setminus\{1\}\). Equivalently
\(\kappa(M)=\varnothing\) in the
[pinned definition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/KappaPrimes.lean).

We prove a local implication that can be applied before
classifying the exceptional maximal subgroups.

**Theorem.** If some ordinary maximal has a noncyclic external
Sylow subgroup, take the smallest prime \(p\) for which this
occurs, any such maximal \(M\), such a Sylow subgroup \(P\)
of \(M\), and any global Sylow \(R\ge P\) at \(p\).
Then **no ordinary maximal contains \(N_G(R)\)**.
For any maximal \(N\) containing \(N_G(R)\) there exists
an element \(x\in P\) of order \(p\) with
\(C_G(x)\nleq N\), and \(M\) is the unique maximal over
\(C_G(x)\).

In particular if every global noncyclic Sylow normalizer
lies in an ordinary maximal or in one containing the
centralizers of all nonidentity elements of that Sylow
subgroup, then every ordinary maximal is split Frobenius.

## 1. The ordinary input

For each maximal \(M\), \(K=K_M\) is a nontrivial normal
Hall subgroup in \(M'\) by [the Hall theorem](sigma-core.md).
A complement \(D\) exists by solvability, and is nontrivial
since \(M\) is nontrivial solvable. We use
[the plane theorems](../B4/Planes.md), in particular their
equations (6) and (10). If \(p\) is external and a Sylow
\(P\) at \(p\) in \(M\) is noncyclic, then it is abelian of
rank two, \(A=\Omega_1(P)\) is a maximal elementary abelian
plane in \(G\), and two lines of \(A\) act freely on \(K^\#\).
For a complement \(D\) containing \(P\) we have
\[
     A\triangleleft D,\quad C_G(A)\le M,\quad
     K\cap T=1\quad\text{for every maximal } T\ne M,\ T\ge A.       \tag{1}
\]
These facts apply regardless of the ordinary test.

Now suppose \(M\) ordinary. Each prime \(s\mid |D|\) has
an order-\(s\) element in \(D\) acting freely on \(K^\#\).
Thus \(K\) is nilpotent by
[the solvable fixed-point-free theorem, §3](../B2/thompson.md).
Each Sylow factor \(K_r\) is global with \(N_G(K_r)=M\) by
simplicity, maximality and normalizer growth. Conversely
every nontrivial normal Sylow subgroup of \(M\) has normalizer
\(M\), so is a factor of \(K\). If all external Sylow groups
are cyclic then every nonidentity element of \(D\) acts
freely on \(K^\#\), by considering a power of prime order.
This is the split Frobenius conclusion.

For any external prime \(s\), a nonidentity \(s\)-element
\(y\) of \(M\) fixing \(1\ne b\in K\) lies in a noncyclic
external Sylow subgroup. Its plane centralizes \(y\) by
abelianness. Every maximal over \(C_G(y)\) therefore contains
both that plane and \(b\), so equals \(M\) by (1). In
particular
\[
        C_G(y)\le M,\qquad N_G(\langle y\rangle)\le M.              \tag{2}
\]
The second containment uses uniqueness for the centralizer
and self-normalization of \(M\).

We record a prime bound. Call a nontrivial \(r\)-group
*narrow* if it has rank at most two or has an elementary
abelian plane maximal inside it. If \(K_r\) is narrow,
\[
                         s<r\quad(s\mid |D|\text{ prime}).          \tag{3}
\]
Indeed each such \(s\) acts nontrivially by the free element
above. For rank at most two the actions on two elementary
sections of dimension at most two have \(r\)-group kernel,
by [the rank test, §1](rank-three.md). The odd primes other
than \(r\) in those linear group orders divide \(r^2-1\).
For larger rank the automorphism theorem in
[plane action, §4](plane-action.md) gives \(s\mid r-1\).

Also, for any nonidentity \(b\in K_r\),
\[
                    C_G(b)\nleq M\ \Longrightarrow\
                    K_r\text{ is narrow}.                           \tag{4}
\]
Otherwise a power of \(b\) of order \(r\) lies in an elementary
abelian subgroup of order \(r^3\) in \(K_r\). Indeed it lies
in a plane by adjoining a central line, or adjoining another
element of order \(r\) when the power is itself central.
Every such plane extends by the negation of narrowness.
The centralizer of that power then lies in \(M\) by
[rank-three uniqueness](rank-three.md), a contradiction.

## 2. The two maximal subgroups

Choose \(p,M,P,R\) as in the theorem, and write
\(M=K\rtimes D\) with \(P\le D\). The action of the plane
\(A\) on \(K/K'\ne1\) has nontrivial fixed points for some
line \(\langle x\rangle\). For instance on a nonzero
characteristic elementary abelian subgroup of that quotient,
any weight of \(A\) over a splitting field has a kernel
containing a line. Nonzero fixed dimension descends by row
reduction and a fixed coset lifts through \(K'\) by counting
the orbits of \(x\). We get
\[
                    x\in A^\#,\qquad g\in K\setminus K',
                    \qquad [x,g]=1 .
\]
Equation (2) gives uniqueness of \(M\) over \(C_G(x)\).
For every maximal \(N\ge N_G(R)\), \(p\in\sigma(N)\);
thus \(N\ne M\) and \(C_G(x)\nleq N\).

Suppose \(N\) ordinary and write \(N=L\rtimes E\) as in
Section 1. Then \(R=L_p\) and \(N=N_G(R)\). The plane \(A\)
is maximal in \(G\), so \(R\) is narrow. Equation (3) applied
in \(N\) shows every prime of \(E\) is smaller than \(p\).
By minimality at \(p\) each Sylow subgroup of \(E\) is cyclic.
Thus \(N\) is split Frobenius by Section 1.

The groups \(M,N\) cannot be conjugate, since \(p\) is in
only one of their \(\sigma\)-sets. Consequently
\(\pi(K)\cap\pi(L)=\varnothing\), since a common prime would
make both maximals normalizers of conjugate Sylows.
By [the plane theorem, assertion 2](../B4/Planes.md),
\(N_G(A)\le N\) since \(p\in\sigma(N)\). Thus
\(D\le M\cap N\) by (1), and \(M\cap N=D\) by the last
part of (1).

In fact
\[
             M\cap N=D\le L,\qquad \pi(D)=\pi(L).                    \tag{5}
\]
If the projection of \(D\) to \(N/L\) is nontrivial, take
a prime \(s\) in its order and a member \(d\in D\) of order
\(s\). Since \(s\mid|E|\), \(d\notin L\) and \(s<p\).
Thus \(d\) acts freely on \(L^\#\) by the split Frobenius
property, and freely on \(K^\#\) since the Sylows at \(s\)
in \(D\) are cyclic by minimality. It normalizes \(KA\)
and acts freely on its punctured set, by projecting to
\(A\) first. Thus \(KA\) is nilpotent by the solvable
fixed-point-free theorem. This contradicts the free line of
\(A\) on \(K^\#\). Hence \(D\le L\). The factors of \(L\)
other than \(R\) centralize \(A\), so lie in \(M\cap N=D\)
by (1), and \(p\mid|D|\). This proves (5).

## 3. Bounds for the character calculation

Put \(d=|D|,\ h=|L|,\ e=|E|\). Then
\[
         d\le h,\quad e\ge3,\quad 2e\le p+1,\quad
         |L/L'|\ge p^2,\quad h\ge p^2,                              \tag{6}
\]
and either \(|L/L'|>4e^2\) or \(L\) is abelian.

For nonabelian \(R\), \(\Omega_1 Z(R)\) is a line.
In rank two this follows from
[the rank-two Sylow theorem](../B4/RankTwoSylow.md),
and in higher rank from maximality of \(A\), since a central
plane in \(A\) could be extended. Thus \(E\) acts freely on
the punctured line and \(e\mid p-1\).

For abelian \(R\) the action on the plane \(A=\Omega_1(R)\)
is free off zero. The image of \(E\) is abelian by
[the two-dimensional argument, §2](sigma-core.md), since
\(p\nmid e\). Any weight over the quadratic extension is
faithful by freeness, so \(E\) is cyclic. Also
\(N_G(\langle x\rangle)\cap E=1\) by (2) and (5).
If the eigenvalues of a generator on the plane lie in
\(\mathbb F_p\), then \(e\mid p-1\). Otherwise they are
interchanged by raising to the \(p\)-th power and
\(e\mid p^2-1\). Any prime dividing both \(e\) and \(p-1\)
would give a scalar element of that order, impossible by
the stabilizer of \(\langle x\rangle\). Thus \(e\mid p+1\).
Oddness gives the inequality in (6) in both cases.

A noncyclic \(p\)-group has abelianization of order at least
\(p^2\) by lifting generators modulo the derived subgroup
using the maximal subgroup test. This applies to \(R\),
and gives the last bounds since \(L\) is nilpotent. When
\(2e\le p-1\) it yields the strict \(4e^2\) bound. Otherwise
\(2e=p+1\) and \(R\) is abelian. If any further Sylow factor
occurs in \(L\), it contributes at least three to the
abelianization order, giving \(3p^2>(p+1)^2\). If none
occurs then \(L=R\) is abelian. This proves all the claims
and also \(p\ge5\) since \(e\ge3\).

## 4. The centralizer packets

We spell out why the packet result of
[LocalPackets](../B4/LocalPackets.md) applies under the
single ordinary test. Fusion on \(K^\#,L^\#\) is controlled
by \(M,N\) respectively by §1 there. Sections 1–2 there give
\[
 C_G(b)=O_{\pi(L)'}(C_G(b))\rtimes C_L(b)\qquad (1\ne b\in L).     \tag{7}
\]
For the other group we need
\[
 C_G(a)=O_{\pi(M)'}(C_G(a))\rtimes C_M(a)\qquad (1\ne a\in K).     \tag{8}
\]

For \(1\ne b\in K_r\) and \(t\in\pi(D)=\pi(L)\), we claim
that if \(t\mid|C_G(b)|\) then \(t\mid|C_M(b)|\).
This holds immediately if \(C_G(b)\le M\). Otherwise (4)
and (3) give \(t<r\). Apply the proof in
[LocalPackets, §3](../B4/LocalPackets.md) with these
particular \(t,r\) as its smaller and larger primes.
That proof uses the order comparison only on this pair of
primes, throughout the climb from \(C_{K_r}(b)\) to \(K_r\).
It uses (7), solvable completion and the normalizers of
the \(K_r\). This establishes the claim.

For any \(1\ne a\in K\), if a nonidentity \(t\)-element
of \(M\) centralizes \(a\), (2) gives its unique maximal
over the centralizer. Hence every transporter between two
such elements belongs to \(M\), by self-normalization of
\(M\). A nontrivial Sylow \(t\)-subgroup of \(C_M(a)\)
is thus Sylow in \(C_G(a)\) by normalizer growth, with
fusion there controlled by \(C_M(a)\).

Suppose \(t\mid|C_G(a)|\) and take an order-\(t\) element
\(y\) there. Choose any nontrivial primary component \(b\)
of \(a\). By the claim and the preceding paragraph,
\(C_M(b)\) contains a Sylow at \(t\) of \(C_G(b)\).
Conjugate \(y\) into this Sylow by some \(u\in C_G(b)\).
Then \(a^u\in C_G(y^u)\le M\) by (2), hence \(a^u\in K\)
by its order. Fusion on \(K\) gives \(m\in M\) carrying
\(a^u\) back to \(a\), placing \(y^{um}\) in \(C_M(a)\).
This proves the Sylow and fusion conditions also for
composite \(a\). For primes of \(K\) these hold by
[LocalPackets, §1](../B4/LocalPackets.md). Combining the
prime projections in §2 there gives (8).

The conjugate unions of the packets from (7) and (8) are
disjoint. The former have nontrivial \(\pi(L)\)-part,
and the latter have order prime to \(\pi(L)\) by (5) and
the disjointness of the core prime sets.

## 5. The contradiction

Apply [TypeISupport, §§2, 5–8](../B4/TypeISupport.md),
using \(\pi(M)\) for the projection set on \(K^\#\) and
\(\pi(L)\) on \(L^\#\). Here are the specific inputs for
that argument.

* The isometry and integral extensions in §2 use the packet
  equalities (7)–(8) and fusion. The projection sets contain
  all primes of the corresponding local centralizers,
  and are disjoint from those of the packet kernels.
* The coherent family in §5 uses (6) and the alternative
  immediately following it. In the abelian case with
  \(2e=p+1\), the number of nonprincipal linear orbits is
  at least \((p^2-1)/e=4e-4>e+1\), as required. Packet
  separation gives the strict variance bound there.
* The representatives \(x^j\) for \(1\le j<p\) have packets
  \(x^j C_K(x)\) by (2), (5) and (7), since elements of
  order prime to \(|L|\) in \(M\) lie in \(K\).
  Any fusion between them is realized in \(N\), hence in
  \(N_G(\langle x\rangle)\cap N\le D\le L\), where the
  normalizer centralizes the line by nilpotence. Thus the
  variance argument of §6 applies to \(p-1\) distinct
  representatives.
* In §§7–8 every use of the auxiliary free complement
  requires only one order-\(p\) element acting freely on
  \(K^\#\), available in \(A\). The linear-character
  stabilizers have order at most \(d/p\) by its free
  action, and \(|K/K'|\ge2p+1\) by fixed-coset lifting
  and oddness. The element \(g\notin K'\) fixed by \(x\)
  and (2) give the integer congruence there. Consequently
  their final inequality reads
  \[
        e>\bigl(1-|K/K'|^{-1}\bigr)(e-1)^2
           >\tfrac34(e-1)^2\ge e,
  \]
  since \(d\le h\) and \(e\ge3\).

This contradiction excludes an ordinary \(N\). Together
with the initial choice of \(x\), it proves the theorem.
\(\square\)

## 6. Arithmetic cost and comparison

The additional arguments use the plane construction, testing
fixed elements and primary powers in finite group tables,
the quadratic extension in Section 3, and the normalizer
climb of the linked packet proof. These have finite searches
or bounded chains of length at most \(|G|\), and the
character calculations use the finite traces of the linked
proofs. This gives the same paper interpretation in
\(I\Sigma_1\).

Compare [LocalTypeIAlternative](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/LocalTypeIAlternative.lean)
and [TypeIComplementStructure](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/TypeIComplementStructure.lean).
Here it suffices to test the cyclic external Sylows. In
particular (1) supplies the whole intersection with the
supporting maximal, and the narrowness test is made only
where the relevant centralizer extends outside its maximal.
Construction of a free subgroup of full complement exponent
and a description of all exterior stabilizers are unnecessary
for this implication.
