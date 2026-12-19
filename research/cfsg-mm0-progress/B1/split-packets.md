# B1. The split diagonal normalizer via packets

This paper removes the extra non-Type-I normalizer hypothesis of
[the Type I supporting argument](../B4/TypeISupport.md) in the
split diagonal case. Its hypotheses concern the elementary pair
and some maximal overgroups. We give the calculation before
assuming that every Type I maximal is split Frobenius.

## 1. Setup

Use hypotheses 1–2 and the notation of
[the ordered-pair theorem](ordered-pair.md) with \(q=3\),
\(p\equiv11\bmod12\),
\[
   a=(p-1)/2,\qquad U\cong C_a^2,\qquad |V|=(3^p-1)/2 .
\]
Here \(U\) is the full group of diagonal matrices of determinant
1 with square entries on the three coordinates of \(P\), cycled
by \(B\). Assume \(P^\#,Q^\#\) have trivial intersections outside
\(S,T\) respectively. These are Sylow subgroups of \(G\) as
before. The ambient \(G\) is minimal nonabelian simple of odd
order. In particular all its proper subgroups are solvable.

For each prime \(s\mid a\) write \(L_s\) for the Sylow
\(s\)-subgroup of \(U\). Suppose \(N_G(L_s)\) lies in a
conjugate of \(S\) or \(T\), or an [ordinary maximal](ordinary.md)
\(M=K\rtimes E\) where \(K=O_{\sigma(M)}(M)\). We only
use the facts established in §1 of that paper, independently
of its later supporting character argument.

**Theorem.** There is no \(r\mid a\) for which \(L_r\) is Sylow
in \(G\) and \(N_G(L_r)\le S\).

## 2. The inner Sylow normalizers

Suppose such an \(r\) exists. Then \(N_G(L_r)=UB\) by the
triviality of \(C_P(L_r)\). Suppose an ordinary maximal
\(M=K\rtimes E\) contains \(UB\). Then \(3\nmid |K|\),
since otherwise the normalizer of its normal Sylow at 3 would
be \(M\), a conjugate of \(T\). Such a conjugate cannot contain
\(UB\), as the image of \(B\) would be trivial modulo the
corresponding \(Q\) and \(U=[U,B]\) would lie in that
\(3\)-group. This also excludes the conjugates of \(T\)
directly.

No prime \(s\mid a\) can divide \(|E|\). Otherwise \(E\)
has commuting elements of orders \(3,s\). To see this, if
one of the two Sylows is noncyclic, choose its plane \(L\),
normal in \(E\) by [the ordinary input, (1)](ordinary.md).
At the other prime choose an element \(y\in E\) of prime
order acting freely on \(K^\#\), also by that input.
If \(C_L(y)=1\), then \(y\) acts freely on \((KL)^\#\)
by projection to \(L\), forcing \(KL\) nilpotent by the
[solvable fixed-point-free theorem](../B2/thompson.md).
This contradicts a free line of \(L\) on \(K^\#\), so
\(C_L(y)\ne1\) gives the desired elements. If both Sylows
are cyclic, any Hall \(\{3,s\}\)-subgroup of \(E\) acts
freely on \(K^\#\) by taking prime-order powers. A minimal
nontrivial normal subgroup of this solvable Hall subgroup
is elementary abelian, hence cyclic of prime order. An element
of the other prime order centralizes it by
[the noncovering proof, Lemma 2.3](odd-order.md).
But centralizers of nonidentity 3-elements are in conjugates of
\(T\) by trivial intersections of \(Q\), and \(s\nmid |T|\).
Indeed any prime of \((3^p-1)/2\) exceeds \(2p\), by the
multiplicative order of 3 and oddness. Thus \(U\le K\).
The global Sylow \(L_r\) would then be normal in \(M\), forcing
\(M\le N_G(L_r)=UB<S\), impossible for a maximal.

Each \(N_G(L_s)\) contains \(UB\). It therefore lies in a
conjugate of \(S\), so [the ordered-pair proof, Lemma 3.1](ordered-pair.md)
gives
\[
                       N_G(L_s)=UB\quad(s\mid a).                    \tag{1}
\]
Normalizer growth makes every \(L_s\) Sylow in \(G\).

## 3. Centralizer projections and fusion

Take \(1\ne x\in U\), \(C=C_G(x)\).
We have \(3\nmid |C|\), by the same 3-centralizer argument.
For every \(s\mid a\), \(N_C(L_s)=U\) by (1).
Consequently \(C\) has a normal \(s\)-complement at each
such prime, by transfer for a central Sylow in its normalizer.
For the finite argument, if an abelian Sylow subgroup \(L\)
is central in its normalizer, any fusion in \(L\) is trivial.
A conjugator taking one member of \(L\) to another can be
adjusted by the centralizer of the latter to normalize \(L\),
by Sylow conjugacy there. The transfer to \(L\) on an element
\(v\in L\) is then \(v^{[C:L]}\) by decomposing the action on
the cosets into cycles. This is an automorphism of \(L\) and
the kernel of transfer is the required complement.

Intersecting the normal complements gives \(C=H\rtimes U\)
with \((|H|,a)=1\). It follows that fusion on \(U\) is
controlled by \(UB\). In fact if \(x,y\in U^\#\) are conjugate,
their nontrivial parts at any one prime divisor \(s\) of
\(|x|\) are conjugate by \(UB\), since \(L_s\) is abelian and
(1) holds. After such a conjugation the parts agree. A
remaining conjugator lies in the centralizer of this common
part. Projecting that centralizer onto \(U\) as just proved
now shows \(x=y\) in this position.

If \(p\mid |C|\), then \(C_P(x)\) is a coordinate line.
Indeed take a commuting order-\(p\) element. Its centralizer
is in a conjugate of \(S\), so after conjugation \(x\) lies
in \(S\) and centralizes a nonidentity member of \(P\).
It can then be conjugated into \(U\) by \(P\), by averaging
over its cyclic group on the affine space \(P\). The new
element of \(U\) fixes a nonzero vector and is \(UB\)-conjugate
to \(x\) by the preceding paragraph. A nonidentity diagonal
element of determinant 1 with a fixed vector fixes just one
coordinate line. This proves the assertion.

Put \(P_i=C_P(x)\) in this case. It is Sylow in \(C\) since
\(N_C(P_i)\le C_S(x)=P_iU\) by trivial intersections, and
normalizer growth applies. Thus it is Sylow in \(H\) too, and
\(N_H(P_i)=P_i\). Transfer again gives a normal \(p\)-complement
in \(H\), characteristic there because it consists of all
elements of order prime to \(p\). Denote it by \(J_x\), taking
\(J_x=H\) if \(p\nmid |C|\). We have proved
\[
           C_G(x)=J_x\rtimes C_S(x),\qquad
                              (|J_x|,|S|)=1 .                      \tag{2}
\]

Write \(D=PU\setminus P\). For \(x\in D\) with nontrivial
\(p\)-part, \(C_G(x)\le S\) by trivial intersections of \(P\);
take \(J_x=1\). Every other element of \(D\) is conjugate into
\(U\) by \(P\), as above. Thus (2) holds on \(D\), taking the
corresponding conjugate of the uniquely determined \(J_x\).
Fusion on \(D\) is controlled by \(S\), by the result on \(U\)
and trivial intersections for elements with nontrivial \(p\)-part.

## 4. The contradiction

Let \(\Omega\) be the union of the conjugates of \(xJ_x\)
for \(x\in D\). It has density
\[
                     |D|/|S|=(1-1/|U|)/3.
\]
Extend an \(S\)-class function supported on \(D\) to this
union by its value at the \(\pi(|S|)\)-part, and put zero
elsewhere. By (2) this extension \(\tau\) preserves inner
products and principal coefficients. Indeed each \(S\)-class
representative contributes \([G:C_G(x)]\) disjoint packets
of size \(|J_x|\), as in
[the centralizer-packet calculation](centralizer-packets.md).

The extension is integral on virtual characters. In an elementary
subgroup containing a prime divisor \(s\) of \(a\), conjugate
a central order-\(s\) element into \(L_s\) and then conjugate
the \(\pi(|S|)\)-factor into \(S\) inside the centralizer, by
(2) and coprime complement conjugacy. The restricted extension
is just inflation from this factor. Indeed its elements involving
a prime of \(a\) are in \(D\), since every element of \(S\)
outside \(PU\) is conjugate into \(AB^\#\). For any such element
the commuting \(\pi(|S|)'\)-factor lies in its \(J_x\).
Elements with no prime of \(a\) have value zero. If the
elementary subgroup has no prime divisor of \(a\), the restriction
vanishes. This proves integrality by elementary-subgroup induction
as in [the Type I proof, §2](../B4/TypeISupport.md).

Inflate the nonprincipal linear characters \(\lambda\) of \(U\)
to \(PU\), taking one per \(B\)-orbit. Then the virtual characters
\[
             \tau\operatorname{Ind}_{PU}^{S}(\lambda-1)
\]
satisfy the Gram relations (3) of
[the supporting bounds](support-characters.md) with
\(h=u=|U|,\ e=q=3\). Their support \(\Omega\) misses the
conjugates of \(P^\#,Q^\#,W_0\) by the presence of primes of
\(a\). The same density bound \(<1/q\) holds as for ordinary
induction with trivial intersections. Thus Proposition 5.2
there excludes this family, the required contradiction.
\(\square\)

The subgroups in (1)–(2) are obtained by finite normalizer tests,
coset transfer and intersections. The packet and character
calculations have the same finite table bounds as
[the centralizer packets](centralizer-packets.md) and
[the supporting bounds](support-characters.md). This paper proof
in \(I\Sigma_1\) supplies an alternative to assuming a separate
non-Type-I supporting maximum exclusion in the split case.
It uses the indicated local overgroups of \(N_G(L_s)\).
