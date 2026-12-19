# Short torus primes with trivial field stabilizer

## 1. The result

Assume [01](01-eight.md) with \(q=3^f>5\), allowing arbitrary odd \(g\mid f\). Use \(V,F,P,u,\mu,W\) as in [10](10-hall.md), with inversion under \(s\in F-\langle t\rangle\) on \(V\). Call a prime \(\ell\mid n\) eligible here if it satisfies the precise hypothesis of [03 §1](03-short.md). Thus \(\ell\nmid g\), and an automorphism of \(L_t\) from \(H_t\) centralizing an order-\(\ell\) element of \(V\) has trivial field part. This last statement follows by comparing eigenvalue ratios after taking a power whose field part has prime order. It holds for every conjugate torus at every letter. In particular if \(g>1\), then \(\ell>5\) since \(3\nmid n\) and \(5\nmid 3^f-1\) for odd \(f\). The same lower bound holds for \(g=1\).

We prove for each eligible prime
\[
      \ell\nmid r,\qquad C_G(A_t)=\langle t\rangle V,\qquad
         N_G(A_t)=N_G(V),\qquad |N_G(V)|=4ng,                   \tag{1}
\]
where \(A_t\) has order \(\ell\) in \(V\). In particular the order-\(\ell\) subgroup and the whole torus determine each other by centralizers. It is helpful that (1) requires no order hypothesis on the outer groups of smaller sections.

We may choose coordinates for \(L_t\) so that the projective line has its standard zero and infinity at the two fixed points of \(V\), and \(s\) induces the map \(x\mapsto-1/x\). Indeed the projective involution inverting \(V\) has the form \(x\mapsto c/x\) with \(-c\) square, and a coordinate scaling suffices. We can use a pure field complement fixing that pair and \(s\). Also, because \(F\) extends to \(P\), one may instead at a chosen \(i\in P^\#\) use the prime-field four coordinates of 06 §1 giving the pure complement \(R\). We do not require these two choices of coordinates to be simultaneous.

## 2. The normalizer of a hypothetical triangle

Suppose a triangle exists in 03, and put \(E=A_t A_s A_{ts}\), \(J=N_G(E)\), \(K=C_G(E)\), \(O=O_{2'}(J)\), with \(R_*\) the common \(\ell\)-group in 03 (2). As in 03, \(K\) is odd. Write \(D=C_G(F)\). We have
\[
 \begin{gathered}
 C_J(F)=F\times R',\qquad |R'|=g,\qquad
 N_J(F)=(F\rtimes\langle c\rangle)\times R',\\
                |c|=3,\qquad c\sim_G\mu^{\pm1}.                \tag{2}
 \end{gathered}
\]
Indeed \(D\cap J\) is the stabilizer in \(D\) of \(A_t\), since the two matched neighbors are unique. The stabilizer in \(WP\) is \(F\) by the computation in 03, with \(WP\) already transitive. Thus \(D\cap J\) has order \(4g\) and \(J\cap W=1\). Also \(N_J(F)\) contains a three-cycle on \(F^\#\), by adjusting \(\mu\) in \(WP\). Consequently \(N_J(F)\) maps injectively into
\[
          N_G(F)/W=(P\rtimes\langle\mu\rangle)\times R
\]
with image \((F\rtimes\langle\mu\rangle)\times R\). Here the image of the stabilizer in \(P\) is exactly \(F\), so the odd group over it cannot have a nontrivial extra \(P/F\)-projection. One can also see this from the direct factor \(\langle u\rangle\) in \(P=F\times\langle u\rangle\). Taking the preimages of the indicated two odd factors proves (2), the conjugacy of \(c\) following by Sylow conjugacy over \(W\) since \(3\nmid d\). In particular \(F\) is Sylow in \(J\), since an abelian overgroup would centralize \(F\).

The action of \(R'\) on the three axes is by the same scalar, since \(R'\) centralizes both \(F\) and the permuter \(c\). Thus \(R'\le O\). In fact the scalar subgroup in \(J/K\) is central, and the preimage of its odd part is normal of odd order. Furthermore
\[
       |C_J(i)|\mid4ng,\quad
       |C_{J/O}(\bar i)|\mid4n,\quad
       |O|_3=|R'|_3,\qquad i\in F^\# .                          \tag{3}
\]
For the first assertion \(C_J(i)\) normalizes \(A_i=C_E(i)\) in \(H_i\), and the field quotient has order \(g\). Its intersection with \(O\) contains \(R'\), so odd lifting proves the second. For the last assertion take an \(F\)-invariant Sylow three-subgroup of \(O\) through the Sylow three-subgroup of \(R'\), possible by Part I, c02:invariant. Each letter centralizes that latter subgroup. The fixed subgroup of each letter has order at most \(|g|_3\) by the first assertion. Generation by the three fixed subgroups proves equality.

## 3. Preserving nonreality under the odd quotient

The element \(c\) is nonreal in \(G\). In fact inversion of \(\mu\) would be realized by an involution commuting with \(u\), as in 10 §2, and every such involution in \(H_u\) has trivial field component, making inversion of an inner translation impossible.

We claim that \(\bar c\) is still nonreal modulo \(O\). Its order is three, since the action on \(F\) is nontrivial also in the quotient. If an inverting conjugation existed, take a lift. The Sylow three-subgroup of \(O\langle c\rangle\) given by (3) and (2) is \(\langle c\rangle\times R'_3\), writing \(R'_3\) for the Sylow three-subgroup of \(R'\). Thus after Sylow conjugation in \(O\langle c\rangle\) we would have
\[
                             c\sim_G c^{-1}\gamma
\]
for some \(\gamma\in R'\) of order three, the trivial factor being excluded by nonreality in \(G\).

The commuting pair \(c,\gamma\) may be conjugated simultaneously to \(\mu^{\pm1},\gamma_0\) where \(\gamma_0\in R\) has order three. Indeed take Sylow conjugacy over \(W\) in the preimage of \(\langle\mu\rangle\times\langle\gamma_0\rangle\) under \(N_G(F)\to N_G(F)/W\), using the images in (2). The quotient there is abelian, so the specified images do not change. In \(H_u\) take coordinates with \(R\) pure field as in 06. The group \(L_u\cap C_G(\gamma_0)\) is the subfield group. The order-three element \(\mu\) is a translation by a nonzero subfield element in suitable subfield coordinates. Consequently \(\mu^{\mp1}\gamma_0\) is conjugate to \(\gamma_0\) by a translation: the image of \(x\mapsto x^{\gamma_0}-x\) on \(\mathbb F_q\) is the kernel of the relative trace, which contains the subfield since the characteristic is three. For this image assertion, both spaces have codimension one over the subfield. The trace is nonzero by the ordinary polynomial root bound applied to \(X+X^{q^{1/3}}+X^{q^{2/3}}\).

This gives a contradiction. The group \(C_G(\gamma_0)\) contains \(P\), whereas \(C_G(\mu)\) has Sylow two-subgroup \(\langle u\rangle\), by the calculation in 07 §3. Thus no such inversion lifts. This comparison is needed because an odd kernel alone does not preserve nonreality of elements of odd order.

## 4. Excluding triangles and obtaining the Hall property

Now \(J/O\simeq A_4\) by exactly the simple-section test of 10 §3, with (2)–(3) in place of the corresponding untwisted formulas. To spell out the inputs, the normalizer of the image of \(F\) has order 12, by lifting its normalizer over \(O\) and \(R'\le O\). A nonabelian simple minimal normal subgroup would contain that four and its entire normalizer, hence the nonreal order-three element. By Part III, r08:recognition, such a simple subgroup would have to be projective of characteristic three, and its involution centralizer would have odd part dividing \(n\), impossible as in 10. Thus the four is normal and the quotient equals its normalizer.

As \(\ell\nmid 6g\), the argument of 10 §3 shows that \(R_*\) is Sylow in \(J\) and in \(G\), and an order-\(\ell\) element in \(C_E(c)\) cannot be real, using its fusion in \(N_G(R_*)\le J\). On the other hand the argument of 10 §2 applies to every order-\(\ell\) element centralizing \(\mu\), since \(\ell\nmid qg=|C_{O_{2'}(C_G(\mu))}(u)|\). Such elements are real. This contradiction rules out a triangle. By 03 §5, \(\ell\nmid r\).

## 5. Centralizers of eligible lines

Put \(C=C_G(A_t)\), \(D_0=O_{2'}(C)\). We know \(C=D_0\rtimes\langle t\rangle\), \(C_{D_0}(t)=V\) by eligibility, and \(C_{D_0}(F)=1\). For either other letter \(j\), \(C_{D_0}(j)\) is inverted by \(t\), so lies in \(L_j\) since its odd field image would be both inverted and fixed. We show that this subgroup is trivial. If not, take a prime-order member \(x\). Order three is impossible by the nonreality argument in §3.

If the order divides \(d\), transport \(x\) to \(W^\#\). Its centralizer has Sylow four, with centralizer of each letter equal to the product of that four and an odd subgroup of order dividing \(dg\). Indeed a field representative in \(R\) can centralize the chosen torus element only up to the inner inversion or identity, and its odd action precludes inversion. Thus the odd subgroup consists of the torus and the field stabilizer, both centralizing the four. In this situation the full centralizer has order prime to \(\ell\). To see this, its odd core is an \(\ell'\)-group by invariant Sylow subgroups and generation by fixed points. If the three involutions of the Sylow four are not fused, there is a normal odd complement. Otherwise, in the quotient by the odd core, either the four is normal, giving \(A_4\), or a simple normal subgroup contains the four, as in 07 §1. In the simple subgroup the centralizer of a letter is the product of the four and its odd part with trivial action of the four, so III, r05:overgroup gives \(A_5\). There is no odd outer extension. In the normal-four case the odd part of the centralizer of the four is characteristic, so vanishes in the quotient. This proves the \(\ell'\)-assertion since \(\ell>5\), contradicting \(A_t\le C_G(x)\).

It remains that the order of \(x\) divides \(n\). In this case \(C_G(x)\) has Sylow subgroup \(\langle j\rangle\) by calculation in \(H_j\), and a normal odd complement \(D_x\). The centralizer of \(x\) in \(L_j\) is a torus of order \(n\). Its Sylow \(\ell\)-subgroup already has the full \(\ell\)-part of \(G\) by the preceding section and \(\ell\nmid g\). Thus \(D_x\) has a Sylow \(\ell\)-subgroup centralized by \(j\). But \(A_t\le D_x\) is inverted by \(j\). It extends to a \(j\)-invariant Sylow \(\ell\)-subgroup there, conjugate by \(C_{D_x}(j)\) to the one just found, a contradiction.

The only remaining fixed group in \(D_0\) is \(V\), so \(D_0=V\). Since \(t\) is the unique involution in \(C\), its normalizer is computed in \(H_t\). Preserving the torus is equivalent to normalizing its unique order-\(\ell\) subgroup. This gives (1).

All arguments use the three-dimensional axis space in 03, finite-field linear systems of dimension at most the parameter \(q\), and Sylow comparisons in the given table and its quotients. The restriction to eligible primes is essential at the odd-kernel lift and in the last Sylow comparison.
