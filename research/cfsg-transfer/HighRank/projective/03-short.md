# Primes of the odd torus of order \(n\)

## 1. The three lists for a four

Keep [01](01-eight.md), [02](02-columns.md). Let \(\ell\) be a prime with
\[
                  \ell^a\parallel n,\qquad
          p^{f/b}\not\equiv \pm1\bmod\ell
                         \quad\text{for every prime } b\mid g.
\]
The exponent \(a\) is positive, and the second condition is empty when \(g=1\). In particular \(\ell\ne p\). We also have \(\ell\nmid g\), since otherwise \(p^f\equiv\pm1\bmod\ell\) gives \(p^{f/\ell}\equiv\pm1\bmod\ell\) by Fermat. The two alternative conclusions below apply to each such prime independently of the shape of the character columns.

Fix \(F=\{1,t,s,u\}\) a four in \(P\), and let \(D=C_G(F)\). For \(i\in F^\#\), consider the list \(\mathcal A_i\) of order-\(\ell\) subgroups of \(L_i\) inverted by the other two members of \(F^\#\). Inversion by one implies inversion by the other since \(i\) centralizes \(L_i\). Every such line \(A_i\) determines uniquely a torus \(V_i=C_{L_i}(A_i)\) of odd order \(n\). The projective calculation is recalled here to distinguish this torus from the torus of order \(2d\) centralizing an involution. A generator has two eigenlines over \(\mathbb F_{q^2}\), and its projective ratio has order \(\ell\). Split and nonsplit tori have coprime orders \((q-1)/2,(q+1)/2\) in \({\rm PSL}_2(q)\). Thus the eigenline stabilizer acting without interchange is the cyclic torus of order \(n\). Its normalizer has index two over it, and the other coset consists of involutions inverting it. These statements follow either from the diagonal matrices or, in the nonsplit case, from norm-one multiplication and the field involution times a scalar multiplication of norm minus one. The nonidentity involutions of \(L_i\) are conjugate.

For example the action of \(s\) on \(L_t\) is that of an inner involution \(s_0\) since \(s\in\langle t\rangle L_t\). First transport any torus of order \(n\) by \(L_t\) so that a chosen inverting involution becomes \(s_0\). Furthermore any two choices of such tori are conjugate under \(C_{L_t}(s_0)\). Indeed adjust a torus transporter by the target torus, transitive by squaring on its inverting involutions. The stabilizer in \(C_{L_t}(s_0)\) of one such torus is \(\langle s_0\rangle\), again by odd order. Thus
\[
           |\mathcal A_i|=2d,\qquad D\text{ is transitive on each list}.
                                                               \tag{1}
\]
The three lists are cycled by \(N_G(F)\). In fact \(N_G(P)\) induces the group of order 21 of 01 (4), whose subgroup of order seven acts regularly on the seven planes, since it fixes no plane. A subgroup of order three stabilizing \(F\) must act nontrivially on it by the order of the pointwise plane stabilizer in \({\rm GL}_3(2)\).

## 2. Uniqueness of an invariant Sylow group

For \(A_t\in\mathcal A_t\), put \(C=C_G(A_t)\). Its centralizer of \(t\), computed inside \(H_t\), has Sylow subgroup \(\langle t\rangle\), since the inner centralizer is \(V_t\) and the field order is odd. Consequently \(\langle t\rangle\) is Sylow in \(C\) by the normalizer condition in a two-group. Write \(W=O_{2'}(C)\), so \(C=W\rtimes\langle t\rangle\) by the normal complement theorem.

The group \(W\) has a unique \(F\)-invariant Sylow \(\ell\)-subgroup \(R_t\). To see this, \(J=C_W(F)\) embeds into the field quotient of \(H_t\), since inside \(\langle t\rangle L_t\) an odd element centralizing \(A_t\) belongs to \(V_t\) and \(s\) inverts \(V_t\). In fact \(J=1\). Any prime field component of order \(b\) centralizing \(A_t\), after taking a suitable power, acts on eigenvalue ratios by \(p^{f/b}\) up to inversion, contrary to the hypothesis. By odd order \(W\) is solvable. The invariant Sylow theorem of Part I, c02:invariant, now gives existence and conjugacy under \(J\), hence uniqueness, and every \(F\)-invariant \(\ell\)-subgroup of \(C\) is contained in \(R_t\).

This last uniqueness needs a check on field components. It is not enough to have \(\ell\nmid g\) and a group \(J\) prime to \(\ell\). Such a subgroup internal to \(W\) need not normalize any Sylow \(\ell\)-subgroup. We use only the displayed hypothesis of §1.

For each letter \(i\) the group \(C_{R_t}(i)\) is cyclic of order at most \(\ell^a\), being contained in \(L_i\). At \(i=t\) it has order \(\ell^a\), since the Sylow subgroup of \(V_t\) is \(F\)-invariant. The other two letters act by inversion on each nonidentity such group, by \(C_{R_t}(F)=1\).

## 3. Commuting lines

Join two lines from different lists if they commute elementwise. Any neighbor of \(A_t\) lies in \(R_t\), since it is an \(F\)-invariant subgroup of \(C\). Thus there is at most one neighbor in each other list, by cyclicity. Equation (1) and the cyclic transport on the three lists give the alternatives of no edges or a perfect matching between every pair of lists.

Suppose there are edges, and that \(A_t,A_s\) are matched. We claim they have the same neighbor in the \(u\) list. Suppose otherwise. Put \(B=A_t A_s\), elementary abelian of order \(\ell^2\). It lies in \(R_t\). The centralizer \(M=C_{R_t}(B)\) has \(C_M(u)=1\), since any line there would be a common neighbor. Thus \(u\) acts fixed-point-freely on \(M\) and inverts it, making \(M\) abelian. Its elements killed by the \(\ell\)-th power are exactly \(B\). Indeed this elementary abelian group splits under \(F\) into the two available sign spaces, each of dimension at most one by cyclicity. In particular \(B\) is characteristic in \(M\).

The neighbor of \(A_t\) in the \(u\) list lies in \(R_t-M\). Hence \(N_{R_t}(M)>M\). An element in the difference acts nontrivially on \(B\) and fixes \(A_t\) pointwise. It is an \(\ell\)-element, so in a basis on \(A_t,A_s\) it induces a nonidentity upper unitriangular matrix. Using \(R_s\) in its place gives a nonidentity lower unitriangular matrix. Their powers contain both elementary subgroups over \(\mathbb F_\ell\). In particular the image of \(N_G(B)\) contains
\[
       \begin{pmatrix}1&1\\0&1\end{pmatrix}
       \begin{pmatrix}1&0\\-1&1\end{pmatrix}
       \begin{pmatrix}1&1\\0&1\end{pmatrix}
                 =\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
This has order four, impossible since every two-subgroup in a section of \(G\) has exponent at most two. This proves the claim. All matching components are commuting triangles.

## 4. Their centralizers

For a triangle set \(E=A_t A_s A_u\), elementary abelian of order \(\ell^3\) by its three different signs. It lies in each of \(R_t,R_s,R_u\). We prove
\[
    R_t=R_s=R_u\le C_G(E),\qquad |R_t|=\ell^{3a}.                \tag{2}
\]
Write \(J=N_G(E),\ K=C_G(E),\ \bar J=J/K\), acting on the three-dimensional space \(E\). We have \(F\le J\), and the action of \(F\) is the full diagonal sign four of determinant one. Furthermore \(J\cap N_G(F)\) induces a three-cycle on the three axes, by (1) after adjusting a transporter to return the image of \(A_t\) to the chosen triangle. The other two axes then align by matching.

The group \(K\) has odd order. Otherwise an involution \(i\) centralizing \(E\) would have \(E\le H_i\), impossible since the Sylow \(\ell\)-subgroups of \(H_i\) are cyclic. Thus
\[
                 C_{\bar J}(t)=\overline{C_J(t)}
\]
by Sylow conjugacy over \(K\). The latter centralizer has a normal cyclic Sylow \(\ell\)-subgroup. Indeed \(C_J(t)\) normalizes the fixed line \(A_t\) in \(E\), and in \(N_{H_t}(A_t)\) the characteristic Sylow \(\ell\)-subgroup of \(V_t\) is normal and Sylow. Its intersection with \(C_J(t)\) has the same property there.

If this cyclic subgroup has nontrivial image, its subgroup of order \(\ell\) is normalized by \(F\), acts trivially on the fixed line \(A_t\), and preserves the inverted two-space \(A_s A_u\) of \(t\). On the two-space a nontrivial element is unipotent with a unique fixed line, necessarily \(A_s\) or \(A_u\) by normalization under \(F\). We obtain a whole elementary subgroup \(1+c e_{jk}\) on two distinct coordinate axes, by powers over the prime field. The three-cycle in \(J\) supplies the corresponding elementary subgroups on the cyclically permuted ordered pairs. Commuting two successive ones gives the subgroup for the opposite of the third ordered pair, by
\[
      [1+b e_{ij},1+c e_{jk}]=1+bc e_{ik}
      \qquad(i,j,k\text{ distinct})
\]
with commutator convention \(v^{-1}w^{-1}vw\). This gives an element of order four as in §3. Consequently \(C_{\bar J}(i)\) is prime to \(\ell\) for every \(i\in F^\#\).

Now \(M=C_{R_t}(E)\) has \(\Omega_1 Z(M)=E\), since it contains \(E\) centrally and the elementary abelian group on the left has at most one dimension of each nontrivial sign and no trivial sign. Thus \(N_{R_t}(M)\le J\). Its image in \(\bar J\) is an \(F\)-invariant \(\ell\)-group, generated by the fixed subgroups of the three involutions by Part I, c02:hyperplanes. They are all trivial by the preceding paragraph. It follows that \(N_{R_t}(M)=M\), hence \(R_t=M\). In particular this is an \(F\)-invariant \(\ell\)-group in \(C_G(A_s)\) and in \(C_G(A_u)\), so it lies in both associated Sylow groups. Cyclic transport proves equality. Each fixed subgroup therefore has order \(\ell^a\). The product of the three fixed subgroup orders is \(|R_t|\) by taking successive elementary abelian characteristic factors in \(R_t\), lifting fixed points coprimely and counting dimensions of the three nontrivial signs on each factor. This proves (2).

## 5. Consequences for the index

If the matching is empty, then \(C_{R_t}(s)=C_{R_t}(u)=1\), so \(R_t=C_{R_t}(t)\) is the cyclic group of order \(\ell^a\). It is Sylow in \(G\). Otherwise a larger \(\ell\)-group normalizes \(R_t\) by the normalizer condition. Such a group normalizes \(A_t\), hence centralizes it by \(|{\rm Aut}(A_t)|=\ell-1\). This contradicts the Sylow property of \(R_t\) in \(C_G(A_t)\).

If there is a triangle, (2) gives \(v_\ell(|G|)\ge3a\). For \(\ell=3\) the lower bound becomes \(3a+1\), since the normalizer of \(E\) has image divisible by three and its kernel contains \(R_t\). As \(v_\ell(|H|)=a\), we have proved
\[
  v_\ell(r)=0\quad\text{or}\quad v_\ell(r)\ge2a+[\ell=3].
                                                               \tag{3}
\]
**Correction for Part VI.** In the seven-row principal calculation, [02 (13)–(14)](02-columns.md) and (3) give
\[
       (v_\ell(r),v_\ell(Z))=(0,a)\quad\text{or}\quad
       v_\ell(r)\ge 2a+[\ell=3],\quad v_\ell(Z)=0 .
\]
Indeed if \(\ell\mid Z\) the valuation in (14) is strictly below \(2a\) and so zero by (3). Otherwise (13) supplies the lower bound \(2a\). The [earlier equality in the second alternative and exclusion at three](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R091/research/cfsg-transfer/HighRank/projective/03-short.md) are withdrawn. At every prime satisfying the hypothesis, the argument is independent of any classification of strongly closed subgroups.

All the subgroups are found inside \(G\) or induced on the three elementary abelian axes. The \(\ell\)-elementary matrix comparison uses a three-dimensional action over the prime field and a word of bounded length apart from powers of exponent at most \(\ell\). Coprime invariant Sylow conjugacy is used only on the solvable odd complement \(W\), and the normalizer growth steps compare subgroups of the input table.
