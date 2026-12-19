# B1. A reciprocal pair from the cyclic exterior primes with fixed points

**Theorem.** Let \(G\) be finite nonabelian simple of odd
order, with every proper subgroup solvable. Among the maximal
subgroups \(M\) with \(\kappa(M)\ne\varnothing\) there are
either none or exactly two conjugacy classes. In the latter
case there are representatives
\[
      S=D_S\rtimes(U\rtimes B),\qquad
      T=D_T\rtimes(V_0\rtimes A)
\]
with the following properties.

* The groups \(A,B\) are nontrivial cyclic of relatively prime
  orders, and \(B\) has prime order. They centralize each other.
* For every \(1\ne b\in B\) and \(1\ne a\in A\),
  \[
       C_{D_S}(b)=A\le S'',\quad C_U(b)=1,\qquad
       C_{D_T}(a)=B\le T'',\quad C_{V_0}(a)=1 .
  \]
* The group \(U\ne1\) is abelian, \(D_S\) is nilpotent and
  \(U\) acts nontrivially on \(D_S\). If \(V_0\ne1\), the
  same conclusions hold with \(T,V_0\), and \(A\) has prime
  order as well.

The subgroups \(D_S,D_T\) are the normal Hall subgroups at
the respective sets \(\sigma_S,\sigma_T\). The case \(V_0=1\)
will be dealt with in [the prime fixed subgroup lemma](prime-core.md).
All the arguments here use the local results independently
of the character arguments excluding the pair.

## 1. Setup and normalizers

Use [the complement theorem](../B4/KappaComplement.md) to write
each maximal \(M\) with \(\kappa(M)\ne\varnothing\) as
\[
          M=D_M\rtimes E_M,\qquad E_M=U_M\rtimes K_M,
          \qquad A_M=C_{D_M}(K_M),\qquad Z_M=A_M\times K_M .
\]
Here \(K_M\) denotes a Hall \(\kappa(M)\)-subgroup. The
letters \(D_M,K_M\) distinguish the two Hall subgroups in
this proof. The primes outside \(\sigma_M\) dividing \(|M|\)
are called external in \(M\). The Sylow subgroups of \(K_M\)
are cyclic, and every prime-order subgroup of \(K_M\) is
normal in \(K_M\). For any \(1\ne k\in K_M\) one has
\(C_{D_M}(k)=A_M\ne1\) and \(C_{U_M}(k)=1\).

For each prime-order \(X\le K_M\),
\[
                            N_M(X)=Z_M.                            \tag{1}
\]
Indeed \(K_M\) normalizes \(X\), while any element of \(D_M U_M\)
normalizing \(X\) centralizes it, by projection onto \(K_M\).
Its projection onto \(U_M\) must then be trivial, giving (1).
For each prime-order \(Y\le A_M\),
\[
      M\text{ is unique maximal over }C_G(Y),
                    \qquad N_G(Y)\le M .                           \tag{2}
\]
The first part is assertion 3 of the complement theorem.
The second follows by conjugacy and \(N_G(M)=M\), which
uses maximality and simplicity.

## 2. Reflection at a prime-order subgroup of the complement

Fix \(X\le K_M\) of prime order \(q\), and let \(T\) be
any maximal over \(N_G(X)\). We claim
\[
                          q\in\sigma_T.                            \tag{3}
\]
By [cyclic transfer, §3](../B4/CyclicTransfer.md), \(T\) is
not conjugate to \(M\). If (3) fails, \(T\) has a noncyclic
external Sylow at \(q\). Take \(Y\le A_M\) of prime order
\(r\). By (1), \(Y\le T\), and by
[separation](sigma-separation.md), \(r\) is external in \(T\).
Put \(XY\) in a complement \(E\) to \(D_T\) in \(T\) by
solvable Hall containment. In \(E\) take a Sylow at \(q\)
through \(X\) and its order-\(q^2\) plane \(L\). This Sylow
is abelian and \(L\triangleleft E\) by
[the plane theorem](../B4/Planes.md). We have
\[
                             C_L(Y)=X ,
\]
since \(C_G(Y)\le M\) by (2) and the Sylows at \(q\) in
\(M\) are cyclic.

Put \(J=N_G(L)/C_G(L)\), acting on the plane over
\(\mathbb F_q\). If \(J\) were abelian, then \(N_G(L)\)
would preserve \(C_L(Y)=X\) and thus lie in \(T\). But the
normalizer of our Sylow at \(q\) normalizes \(L\), contradicting
externality. Hence \(J\) is nonabelian. Its order is divisible
by \(q\). To see this, otherwise the last nonidentity term
of its derived series is an abelian normal subgroup of
determinant one, since \(J\) is solvable and nonabelian. It
contains a nonscalar, since scalars of determinant one have
order dividing two. The nonscalar is semisimple with two
distinct eigenlines over an extension of degree at most two.
The abelian normal subgroup has these same two common
eigenlines, so \(J\) permutes them. Its odd order forces it
to fix both, contradicting noncommutativity.

Take an element of order \(q\) in \(J\), represented by
\(g\in N_G(L)\). No nonidentity power of its image can come
from \(N_T(L)\). Indeed a Sylow at \(q\) of \(T\) containing
\(L\) centralizes \(L\), so the image of \(N_T(L)\) has
order prime to \(q\). This unipotent fixes one line and is
transitive on all other lines, by its Jordan matrix. It moves
\(X\), since \(N_G(X)\le T\).

We claim that any line \(W\le L\) with \(C_{D_T}(W)\ne1\)
equals \(X\). For such \(W\), \(T\) is unique maximal over
\(C_G(W)\), since this centralizer contains \(L\) and a
nontrivial part of \(D_T\), by (10) of
[the plane theorem](../B4/Planes.md). In particular
\(N_G(W)\le T\) and \(g\) moves \(W\). If \(W\ne X\) then
some \(g^i,\ 0<i<q\), takes \(W\) to \(X\). Uniqueness and
\(C_G(X)\le T\) give \(T^{g^i}=T\), impossible. This proves
the claim.

Consequently \(W_0=[L,Y]\), the complementary line to \(X\)
by coprime averaging, acts freely on \(D_T^\#\). Also \(Y\)
acts freely on \(W_0^\#\). If \(C_{D_T}(Y)=1\), the action
of \(Y\) on \(D_T W_0\) is fixed-point-free, by projection
to \(W_0\). The [solvable fixed-point-free theorem](../B2/thompson.md)
makes this product nilpotent, forcing \(W_0\) to centralize
the nontrivial \(D_T\), a contradiction. Thus \(C_{D_T}(Y)\ne1\).

The Sylows at \(r\) in \(T\) must be cyclic. Otherwise \(Y\)
lies in a plane in \(E\) which is normal in \(E\), again by
the plane theorem. It would centralize the disjoint normal
plane \(L\), contrary to \(C_L(Y)=X\). We now have a cyclic
external Sylow with an order-\(r\) subgroup \(Y\) fixing
nontrivial points of both \(D_T\) and \(L\). This contradicts
assertion 4 of the complement theorem. This proves (3).

## 3. The same direct product on both sides

With \(M,X,T\) as in §2 we have \(X\le D_T\cap M\).
For each prime-order \(Y\le A_M\), its prime is external
in \(T\), by separation. If the corresponding Sylow in \(T\)
is noncyclic, a plane through \(Y\) in that abelian Sylow
lies in \(C_G(Y)\le M\). Equation (10) of the plane theorem
then contradicts \(1\ne X\le D_T\cap M\). Thus the Sylow is
cyclic, and \(Y\) centralizes \(X\le D_T\), so
\[
                         \pi(A_M)\subseteq\kappa(T).               \tag{4}
\]
Choose a Hall \(\kappa(T)\)-subgroup \(K_T\) containing
\(A_M\) and extend it into a complement to \(D_T\), by
Hall containment. Then \(X\le C_{D_T}(Y)=A_T\).
Every prime-order \(Y\le A_M\) is normal in \(K_T\).
By (1)–(2),
\[
                Z_M\le N_T(Y)=Z_T\le N_G(Y)\le M .                \tag{5}
\]
Here \(Z_M\le T\) by (1), \(A_M\le K_T\) normalizes \(Y\),
and \(K_M\) centralizes \(Y\).

Apply (4) in the opposite direction, starting at \(T\)
and using \(Y\) and \(M\ge N_G(Y)\). It gives
\(\pi(A_T)\subseteq\kappa(M)\). Hence \(A_T\) lies in a
Hall \(\kappa(M)\)-subgroup of \(M\). Every prime-order
subgroup of that Hall subgroup is normal in it by conjugacy.
In particular \(A_T\) normalizes \(X\le A_T\). Also \(K_T\)
centralizes \(A_T\). Thus \(Z_T\le N_M(X)=Z_M\). By (5),
\[
                     Z_T=Z_M,\qquad A_T\le K_M.                   \tag{6}
\]
The last inclusion follows by projecting the direct product
\(Z_M\) to \(A_M\), since the prime sets are disjoint. Also
\(T\) is unique over \(C_G(X)\), by \(X\le A_T\) and (2).
In particular the choice of \(T\) over \(N_G(X)\) was unique.

## 4. A partition of the direct product

Start with one \(M\), set \(Z=Z_M\), and take the list of
distinct groups \(M_i\) consisting of \(M\) and the maximals
over \(N_G(X)\) for all prime-order subgroups \(X\le K_M\).
Write \(D_i,K_i,U_i,A_i,\sigma_i\) for their data with the
choices in §3. We have \(n\ge2\) groups on the list, each
with \(Z=A_i\times K_i\). Moreover
\[
                    A_i=D_i\cap Z\quad\text{is Hall at }
                    \sigma_i\text{ in }Z .
\]
If two of the groups were conjugate they would have the same
\(\sigma_i\), hence the same \(A_i\) by normal Hall uniqueness
in \(Z\). Taking a prime-order subgroup of \(A_i\) in (2)
shows the groups are equal. Thus distinct groups on the list
are nonconjugate, and the sets \(\sigma_i\) are pairwise
disjoint by separation.

Every prime of \(Z\) occurs in one of the \(A_i\) by
construction and (3). These normal subgroups of coprime
orders commute, so
\[
                 Z=\prod_i A_i,\qquad K_i=\prod_{j\ne i} A_j .     \tag{7}
\]
For the second assertion project \(Z\) to \(A_i\) along
\(K_i\). This kills every \(A_j\) with \(j\ne i\), and
orders give equality. In particular for any \(i\ne j\),
each prime-order subgroup of \(A_j\) is the unique subgroup
of its order in \(K_i\), by normality and cyclic Sylows.

Let \(Z_0=Z\setminus\bigcup_i A_i\). If \(z,z^g\in Z_0\),
their components at each \(\sigma_i\) are corresponding
powers of these elements. There are at least two nontrivial
components, say at \(i,j\). Taking prime-order powers in
each, (2) gives \(M_i^g=M_i\) and \(M_j^g=M_j\), in particular
\(g\in M_i\). A prime-order subgroup from the \(j\)-component
is taken to a subgroup of \(A_j\) of the same order, hence
to itself by (7). By (1), \(g\in Z\). Thus distinct conjugates
of \(Z_0\) are disjoint and its union of conjugates has
density
\[
            \frac{|Z_0|}{|Z|}
             =1+\frac{n-1}{|Z|}-\sum_i\frac1{|K_i|}.                \tag{8}
\]

## 5. Counting and a moving weight

Assume first that every \(U_i=1\). All external Sylows of
each \(M_i\) are then cyclic. The packet unions \(\Delta_{M_i}\)
of [separation, §4](sigma-separation.md) are pairwise disjoint
and disjoint from all conjugates of \(Z_0\), since each element
of \(Z_0\) has prime divisors from at least two of the sets
\(\sigma_i\). Their densities are
\[
                    \frac{|D_i|-1}{|M_i|}
                         =\frac1{|K_i|}-\frac1{|M_i|}.
\]
We have \(A_i<D_i\) since \(D_i=[D_i,K_i]\ne1\) by
[the Hall theorem, §3](sigma-core.md). Hence \(|M_i|\ge3|Z|\).
Adding the densities to (8) gives at least
\(1+(n-1-n/3)/|Z|>1\), impossible.

Take \(i\) with \(U_i\ne1\). By the complement theorem,
\(K_i\) is cyclic, \(D_i\) nilpotent, \(A_i\) cyclic, and
the abelian group \(U_i\) acts nontrivially on \(D_i\).
On the Frattini quotient of some Sylow factor of \(D_i\)
there is a nontrivial \(U_i\)-weight over a finite splitting
field. Indeed trivial action on each such quotient implies
trivial action on the factors, by coprime lifting and the
maximal subgroup argument. Each nonidentity \(k\in K_i\)
acts freely on \(U_i^\#\), so \([U_i,k]=U_i\) and the orbit
of that weight has length \(|K_i|\). An element \(b\in K_i\)
of prime order \(q\) has \(|K_i|/q\) cycles on this orbit,
each supplying a nonzero fixed vector on summing a weight
vector around the cycle. But the fixed space has dimension
at most one, by \(C_{D_i}(b)=A_i\) cyclic and coprime lifting.
Hence \(|K_i|=q\).

It follows from (7) that \(n=2\), and the other fixed subgroup
\(A_j=K_i\) has prime order. The other complement \(K_j=A_i\)
is cyclic. Set \(S=M_i,\ T=M_j,\ A=A_i,\ B=A_j\). This
gives the stated local conclusions for this list. If the
other inner subgroup is nontrivial too, the same weight
argument applies to it.

Finally (8) for any such list equals
\[
                      (1-1/|A|)(1-1/|B|)\ge8/15>1/2 ,
\]
since the two orders are odd, coprime and greater than one.
Two lists therefore have intersecting unions of conjugates
of their mixed sets. The prime divisors of the order of any
element in the intersection specify the same two conjugacy
classes in both lists, by the partition of the primes into
the sets \(\sigma_M\). This accounts for every maximal with
\(\kappa(M)\ne\varnothing\), proving the theorem. \(\square\)

## 6. Arithmetic cost and source comparison

All subgroups, lists of distinct maximal subgroups, packet
unions, powers selecting components and conjugations above
can be searched in masks of the original table. The linear
calculations in §2 take place over \(\mathbb F_q\) and at
most its quadratic extension. Section 5 uses the splitting
field of a polynomial \(X^m-1\) for \(m\) prime to the
characteristic, with the same finite construction as in
[the nilpotent-core proof](core-reduction.md). The orbit
calculations and inequalities are finite sums and products
with denominators bounded by group orders. This adds only
bounded searches and finite trace inductions in \(I\Sigma_1\)
to the linked local arguments.

Compare the pinned
[Tau13NonregularLineNormalizerSigma](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/Tau13NonregularLineNormalizerSigma.lean)
and [KappaCandidateStatements](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/KappaCandidateStatements.lean).
Here the unipotent orbit in §2 forces every line other than
\(X\) to act freely. The subsequent direct product count
uses packets only in the case in which every \(U_i\) is trivial.
