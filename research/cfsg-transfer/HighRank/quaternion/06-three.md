# The three different central involutions cannot occur

Assume the hypotheses of [05-blocks, §4](05-blocks.md). I prove that its last case is impossible. In particular the several-factor branch of that note now leaves just **two factors with the same central involution**. The argument below uses the selected characters at two and the Sylow classification in Part III. No theorem on arbitrary strongly closed abelian subgroups is assumed.

## 1. The setting and a restriction on field actions

Write \(I\) for the block with commuting factors \(J_1,J_2,J_3\), involutions \(z_i\in J_i\) and \(A=\{1,z_1,z_2,z_3\}\) of order four. Put
\[
  H=C_G(A)=C_G(z_i),\quad N=N_G(A),\quad
  D_I=J_1J_2J_3,\quad C=C_G(D_I).
\]
By 05-blocks, \(H\) fixes the three factors individually, \(N/H\) cycles them, \(C\) has central Sylow subgroup \(A\), and
\[
   \mathcal Z=z_1^G,\qquad N\cap\mathcal Z=A^\#.
\]
Every involution centralizing one factor of \(I\) belongs to \(A\). Distinct conjugates of \(A\) have their nonidentity elements in different blocks, and any two such elements from different blocks have odd-order product. The subgroup \(N\) contains a Sylow subgroup of \(G\) and controls fusion of its \(2\)-elements by the transporter argument in 05-blocks, §4.

The action of \(H/D_I C\) embeds in the three outer automorphism groups of the simple quotients, with the product of the three coordinates trivial on its Sylow \(2\)-subgroup. Use the outer coordinates of [01-crossings, §1](01-crossings.md). In the projective-line case the three determinant square classes alone distinguish all members of this Sylow subgroup. In the alternating case the Sylow subgroup is trivial.

To prove this, suppose a nontrivial kernel at two in the first case or a nontrivial Sylow subgroup in the second. Take an order-two tuple in it. In each coordinate the possibilities are the identity and the unique field involution, or for \(A_7\) the identity and the odd coset. Hence exactly two coordinates act nontrivially. Multiply a lift by members of the three factors to make these two automorphisms pure field involutions or single transpositions, making the third action trivial. We can then take the \(2\)-part of this product, which has the same actions. The automorphisms on the simple quotients determine the actions on the perfect factors.

Call the resulting element \(b\). Its square lies in \(C\), hence in \(A\). In each of the two moved coordinates its action fixes a square root of \(z_i\). For a field involution use the matrix with rows \((0,1),(-1,0)\) over the fixed field. For a transposition use the double transposition on four unused letters, with its lift as in 01-crossings, §2. A root of order four lifts uniquely through any further odd central kernel. Multiplying \(b\) by the appropriate subset of these two commuting roots makes its square one, since their squares generate \(A\). Its third action is still trivial and its outer tuple nontrivial. This gives an involution centralizing one factor and outside \(A\), a contradiction.

In particular each field projection of a \(2\)-element in \(H\) has order at most two.

## 2. A second involution and a sign

Choose elements \(t_i\in J_i\) of order four with \(t_i^2=z_i\), and put
\[
                         t=t_1t_2t_3,\qquad D=C_G(t).
\]
This is an involution outside \(\mathcal Z\), by the nontrivial simple projections. Each \(ta\) for \(a\in A\) is conjugate to \(t\) by elements of \(D_I\), using an element inverting \(t_i\) in a quaternion Sylow subgroup. Choose a Sylow subgroup \(S_t\) of \(D\) containing all three roots and extend it to a Sylow subgroup \(S\) of \(G\). The only members of \(\mathcal Z\) in any such Sylow subgroup are the three nonidentity members of one conjugate of \(A\). Here that conjugate is \(A\) itself. Thus \(S\le H,\ A\le Z(S)\) and \(S_t=C_S(t)\).

Set \(M=N_D(A)\). Every member of \(M\) permutes the three \(t_i\) up to a *common* inversion. Indeed it permutes the factors and fixes their product \(t\). Projecting onto the three simple quotients determines the corresponding images of the \(t_i\) up to their central factors. Two order-four lifts of a common simple projection differ by a central element of order dividing four, thus by \(1\) or \(z_i\). The only relation among the three \(z_i\) is their full product. The common sign gives a homomorphism \(\sigma:M\to C_2\).

If \(g,g^h\in S_t\) for \(h\in D\), both \(A\) and \(A^h\) are centralized by \(g^h\) and \(t\). If different, take a nonidentity element from each. Their odd-order product gives a transporter taking the first element to the second inside the common centralizer of \(g^h,t\). This transports the whole four-group since a center determines its block. Thus the conjugacy can be realized in \(M\). Transfer of \(\sigma\) to \(D\) restricts to \(\sigma\) on \(S_t\). Indeed the coset cycles for \(g\in S_t\) give \(M\)-elements conjugate in \(D\) to \(g^d\) for the respective lengths \(d\). Conjugate these inside \(M\) into \(S_t\), apply the transporter assertion and use the odd index.

## 3. A simple section if the four-group moves modulo odd order

Put \(X=D/O(D)\), with bars for images. Its odd core is trivial. We claim
\[
                             \bar A\triangleleft X.                 \tag{1}
\]
Suppose otherwise, and let \(L=\langle\bar A^X\rangle\). Elements from different image fours still have odd-order products. A conjugate of \(\bar a\in\bar A^\#\) centralizing \(\bar a\) must lie in \(\bar A\), since commuting involutions with odd-order product coincide. Also all three elements of \(\bar A^\#\) are conjugate inside \(L\), using an element of another image four and odd products. This applies to every image four and between different fours. Their images in the abelianization are equal, so the product relation on a four makes them trivial. Thus \(L\) is perfect.

For \(U\lhd L\) proper, \(U\cap\bar A=1\) by this conjugacy and generation. Each \(\bar a\in\bar A^\#\) is isolated in \(U\langle\bar a\rangle\). In fact any conjugate centralizing it belongs to \(\bar A\) and agrees with it modulo \(U\). By r01:isolated this gives
\[
                [U,\bar a]\le O(U\langle\bar a\rangle)
                         \le O(U)=1.
\]
Here \(O(U)\le O(L)\le O(X)=1\) by characteristicity, and the odd subgroup maps trivially modulo \(U\). The same argument holds for the other image fours. Consequently \(U\le Z(L)\) and \(L\) is quasisimple.

Use the isomorphic projection of \(S_t\) onto its image to identify the Sylow subgroup \(P=L\cap\bar S_t\) with its lift in \(S_t\). Under this convention we omit bars on elements of \(S_t\) when working in the quotient. The transfer homomorphism of §2 factors through \(X\) and vanishes on \(L\). Thus every member of \(P\) centralizes each \(t_i\) individually, since it fixes the factors and has positive sign.

## 4. Elements of small order in \(P\)

We need three facts.

1. Every involution of \(P\) lies in \(A\langle t\rangle\).
2. If \(g\in P\) has order four, then \(g^2\in A\).
3. Every element of \(P\) squaring into \(A\) lies in \(\langle t_1,t_2,t_3\rangle\).

For the third assertion take an element squaring into \(A\). Its action on each factor has order dividing two and fixes \(t_i\). In the projective-line case a projective linear action fixing the actual lift \(t_i\) belongs to the cyclic projective torus of order \(q-\epsilon\) with \(q\equiv\epsilon\bmod4\), by 01-crossings, §2. Its only involution is inner, induced by \(t_i\). A semilinear involution with nontrivial field part is conjugate to a pure field involution by the explicit descent there, and has square determinant class as well. Thus §1 forces the entire tuple to be inner. For \(A_7\) the inner conclusion already follows from §1. The group of inner automorphisms fixing the lift of the double transposition has cyclic Sylow subgroup of order four, by 01-crossings, §2, after dividing out the center of \(J_i\). The image of \(t_i\) is central there and is the only possible involution. In both cases our element therefore acts as a product of some \(t_i\). The remaining factor belongs to \(C\) and commutes with these roots. It is a \(2\)-element and hence belongs to \(A\). This proves assertion 3. Squaring such a product now proves assertion 1 by the relation among the three \(z_i\).

For assertion 2 we construct on \(P\) a cyclic-valued homomorphism that vanishes on its involutions, with the same nontrivial value of order two on any element squaring into \(tA\).

In the alternating case use any one factor. The image of \(P\) lies in a cyclic Sylow subgroup of order four of the inner automorphisms fixing \(t_i\). Map the exponent of a generator modulo two. A square in \(tA\) acts as the unique involution, so a root is detected, as required.

In the projective-line case put \(m=(q-\epsilon)_2\ge4\). On one fixed coordinate first consider the projective linear subgroup preserving the lift \(t_i\). Project its torus onto the cyclic part of order \(m\) and measure the exponent \(n\) of a generator modulo \(m/2\). If the field projection of \(P\) is trivial this is the required map. A square in \(tA\) requires \(2n\equiv m/2\bmod m\), using the original exponent modulo \(m\), so the map gives \(m/4\).

Otherwise \(q=b^2\) by §1, and \(t_i\) may be represented by \({\rm diag}(\alpha,-\alpha)\) with \(\alpha^2=-1\). An involutory semilinear transformation fixing this lift is the \(b\)-power map, followed by the coordinate exchange when \(b\equiv-1\bmod4\). All the actions in question lie in the group of the projective torus extended by this transformation. The latter acts by exponent \(e=b\) or \(-b\), with \(e\equiv1\bmod4\). Since
\[
            m=(b-1)_2(b+1)_2\ge8,\qquad e\equiv1\bmod m/2,
\]
the torus exponent modulo \(m/2\), assigning zero to the chosen semilinear generator, is still a homomorphism. For a semilinear element squaring into \(tA\) the equation becomes
\[
                     (1+e)n\equiv m/2\pmod m.
\]
As \(1+e\) has \(2\)-part two, the value is again \(m/4\). All involutions give zero by assertions 1 and 3.

Write \(\phi\) for the homomorphism thus obtained. Suppose \(g^2\in tA\) for an element \(g\in P\) of order four. Every \(L\)-conjugate of \(g\) in \(P\) has square in \(tA\) as well. In fact \(t\) is central in \(X\). A nonidentity element of \(A\) moving into \(P\) under \(X\)-conjugation must move into \(A\). To see this, lift the conjugator and the resulting involution of \(P\) to \(D\). The two lifts of that involution are conjugate through the odd kernel by Sylow conjugacy in its preimage. The resulting involution in \(S_t\) is therefore in \(\mathcal Z\), hence in \(A\).

Transfer \(\phi\) from \(P\) to \(L\) on \(g\). The coset cycles of length two or four contribute zero, and each fixed coset contributes the same nonidentity element of order two. There are an odd number of fixed cosets since \(P\) is Sylow. This contradicts perfectness of \(L\), establishing assertion 2.

## 5. Excluding the simple section

The center of \(L\) is a \(2\)-group since \(O(L)=1\). None of \(A^\#\) is central in \(L\), and \(t\) is central in \(X\), so assertion 1 allows only \(t\) as a central involution. Assertion 2 excludes a square root of \(t\) in \(P\). Thus
\[
                Z(L)\le\langle t\rangle,\qquad
                Y=L/Z(L)\ \text{is nonabelian simple}.
\]
Every involution of \(P/Z(L)\) belongs to the image of \(A\). Indeed no element of order four can become an involution in this quotient. If \(t\in P\) it is already central in \(L\), and if \(t\notin P\) the coset \(tA\) misses \(P\). These involutions are central in \(P/Z(L)\).

Apply r02:shapes to \(Y\), of \(2\)-rank two. The dihedral groups larger than four, the semidihedral and the wreathed groups have noncentral involutions. There is one additional possibility to check, the Sylow subgroup of \({\rm PSU}_3(4)\). By r02:model and r02:unitary this is **nonabelian of exponent four**, with squares in the four-group of involutions and identity. In that case every element of \(P\) squares into \(A Z(L)\), so has order dividing four. Assertions 2 and 3 give \(P\le\langle t_1,t_2,t_3\rangle\), an abelian group. This excludes that possibility too.

It follows that \(P/Z(L)\) is a four-group. By r08:recognition,
\[
                       Y\simeq{\rm PSL}_2(s),\qquad
                     s\ge5,\quad s\equiv3,5\bmod8 .
\]
The field degree is odd since any odd square is \(1\bmod8\). Thus all \(2\)-elements of its automorphism group lie in the projective linear group by r08:automorphisms. The centralizer there of the four-group is the four-group itself by that same lemma. But the element \(t_i\) in \(D\) induces a \(2\)-element on \(Y\) centralizing that four-group, with square the nontrivial inner automorphism given by \(z_i\). This contradiction proves (1).

## 6. Products and the final contradiction

Fix \(a\in A^\#\) and choose \(u\in t^G\) arbitrarily. They are not conjugate, so \(|au|=2d\) is even. Put \(w=(au)^d\). It centralizes \(a,u\).

If \(d\) is even, then \(aw\in\mathcal Z\) by the dihedral calculation r01:products. Since \(aw\in C_G(a)=H\), it belongs to \(A\). Thus \(w\in A^\#\), and \(u\in C_G(w)=H\) commutes with \(a\), giving \(d=1\), impossible here.

For \(d\) odd, \(aw\in t^G\cap H\). It is \(N\)-conjugate to \(t\) by fusion control. Hence \(w\) is \(N\)-conjugate to some \(ta'\) with \(a'\in A\), and therefore \(G\)-conjugate to \(t\).

In \(D/O(D)\), the normal subgroup \(\bar A\) lies in the center of a Sylow subgroup and hence is centralized by every \(2\)-element. Every member of \(D\cap\mathcal Z\) maps into \(\bar A\), by Sylow conjugacy and normality. Transport these facts to \(D_w=C_G(w)\). Here \(a\) is one of these central images on Sylow subgroups, and \(u\) is an involution, so
\[
              (au)^2=a a^u\in O(D_w),\qquad
              au=w(au)^{d+1}\in wO(D_w).
\]
By r01:constant at \(p=2\), every selected character \(\chi\in\mathcal B_2(G)\) satisfies \(\chi(au)=\chi(w)=\chi(t)\).

The average of the matrices of \(u\) over \(t^G\) is scalar with scalar value \(\chi(t)/\chi(1)\) by class-sum centrality. Multiply by the matrix of \(a\) and take traces to obtain
\[
                      \chi(a)\chi(t)=\chi(1)\chi(t).
\]
In a nonprincipal irreducible the equality \(\chi(a)=\chi(1)\) would make \(a\) act trivially, impossible by simplicity. Thus all nonprincipal selected characters vanish at \(t\). But r01:principal includes the principal character in the selection, contradicting r01:columns at the different \(2\)-parts \(1,t\). This finishes the exclusion.

## 7. Scope and checks

The only input beyond 05-blocks and its dependencies consists of the explicit Part III assertions named here, Sylow conjugacy, transfer and ordinary class-sum centrality. The first transfer in §2 concerns \(M\le D\). The second, in §4, takes place entirely in the quasisimple group \(L\) in the quotient. No one-sign choice on all of \(H\) is needed. The case \(m=4\) uses the map to the group of order two and cannot have a field involution. The other small projective parameter \(q=9\) allows the adjusted map with \(b=3,e=-3,m=8\). The alternating case uses an inner fixed subgroup with cyclic Sylow of order four after its central quotient.

For a fixed table of size \(n\), the normal subgroups, factor lists, cosets, quotient lifts and transfer cycles are sublists or lists of masks of length bounded by a polynomial in \(n\) per object, with at most \(2^{n^2}\) choices for a relation. The action calculations use the Part III matrix and permutation lists and their cyclic generator indices. Each conjugacy and transporter assertion has witnesses in the same finite tables. The selected-character step uses the arithmetic list of Part III, Chapter 1. There is no induction here on simple groups of unbounded size.
