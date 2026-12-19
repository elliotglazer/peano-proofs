# The two systems of tori and rank-two sections

Use the conclusion of [04-planes, §3](04-planes.md) with actual lifts and \(q\ge r\ge5\). Thus \(G\) is nonabelian simple with one class of involutions and, for every involution \(i\),
\[
           J_i K_i \lhd H_i=C_G(i),\qquad
    J_i\simeq{\rm SL}_2(q),\qquad K_i\simeq{\rm SL}_2(r).
\]
The factors commute and meet in \(\langle i\rangle\). Each family is preserved by transport. On the two projective simple quotients the image modulo inner automorphisms consists of simultaneous determinant signs and an odd group of field pairs, with both determinant signs realized. The kernel on the two projective groups is \(\langle i\rangle\). The signs \(\epsilon,\eta=\pm1\) satisfy
\[
          q\equiv\epsilon,\quad r\equiv\eta\pmod4,\qquad
                  (q-\epsilon)_2=(r-\eta)_2=m\ge4.
\]
Here \(s_2\) denotes the largest power of two dividing a nonzero integer \(s\).

Both types of four-group occur. For one of them write \(E=\{1,i,j,k\}\) and set
\[
  \begin{array}{c|cc|c}
              &\alpha&\delta&n\\ \hline
      \text{inner}&\epsilon&\eta&m\\
      \text{diagonal}&-\epsilon&-\eta&2
  \end{array}
  \qquad
      a=q-\alpha,\quad b=r-\delta,\quad a_2=b_2=n.
\]
For each \(h\in E^\#\) put \(R_h=C_{J_h}(E)\) and \(V_h=C_{K_h}(E)\). They are cyclic of orders \(a,b\), respectively, with unique involution \(h\), by [01-crossings, §2](01-crossings.md). In particular both orders exceed two.

## 1. The torus at a four-group

**Proposition 1.** The six cyclic groups commute and generate an abelian subgroup \(T\) of order \(ab\). In the automorphism action at \(i\) the projection of \(R_j\) onto the projective torus of \(J_i\) is an isomorphism, and likewise for \(V_j\) at \(K_i\). We have
\[
 \begin{split}
             T\cap C_G(J_i)&=V_i,\qquad
             T\cap C_G(K_i)=R_i,\\
          R_i\cap R_j&=\bigcap_{h\in E^\#}R_h=:W,\qquad
          V_i\cap V_j=\bigcap_{h\in E^\#}V_h=:W'.
 \end{split}                                                     \tag{1}
\]
Writing \(w=|W|,\ w'=|W'|\), both odd, gives
\[
  \left|{\rm image}(R_i\text{ on }K_j)\right|=a/w\mid b,\qquad
  \left|{\rm image}(V_i\text{ on }J_j)\right|=b/w'\mid a.          \tag{2}
\]

**Proof.** Each of the six groups is normal in \(D=C_G(E)\). An involution \(v\in D\) inverts all six. For inner \(E\) use 04-planes, §1. There it inverts their cyclic Sylow \(2\)-subgroups of order \(m\), so on both sides it interchanges the two eigenlines of the tori and inverts all their elements, since there are no even field projections. For diagonal \(E\) take the distinguished point outside \(E\) of an elementary abelian eight containing it, as in 04-planes, §2. At each \(i\) this involution acts by a nontrivial inner automorphism on both factors. Indeed the inner class in \(H_i\) is represented by a product of two order-four roots by [03-local, §4](03-local.md). The projective involution from \(j\) is outer on both factors, so the commuting inner involution cannot be in the preserving cyclic torus, whose only involution is that from \(j\). It interchanges the eigenlines and gives inversion again.

For two different labels, the commutator of elements of the two indicated cyclic groups lies in their intersection, hence commutes with both elements. Simultaneous inversion of the two elements therefore fixes the commutator. But \(v\) inverts it, and the intersection has odd order by the different central involutions. This proves commutativity for different labels, and at a common label it was already known.

The action of \(T\) on \(J_i\) fixes a generator of the full torus \(R_i\) and so belongs to the preserving projective torus of order \(a\). Indeed a field power \(p^e\) with \(q=p^f,\ 0<e<f\) would require \(a\mid p^e\pm1\), impossible by \(q/p+1<q-1\) when \(f>1\). With trivial field part, actual commutation fixes the two distinct eigenlines individually. The same holds at \(K_i\). It follows that
\[
         T\cap J_iK_i=R_iV_i,\qquad
         T\cap C_G(J_i)=V_i,\qquad T\cap C_G(K_i)=R_i.
\]
For example a member of \(T\) acting trivially on \(J_i\) has both determinant signs trivial and acts inner on \(K_i\), so belongs to \(K_i\) by the kernel calculation. The quotient of \(T\) by \(R_iV_i\) has order at most two.

There is an element of \(J_i\) interchanging \(j,k\), by 01-crossings, §2. If \(x\in R_j\) centralizes \(J_i\) then this interchange puts \(x\) in \(R_j\cap R_k\). A similar interchange in \(J_j\) normalizes the cyclic \(R_j\), preserving each subgroup of it. Thus \(R_j\cap R_k\le R_i\). In particular \(x\in R_i\cap C_G(J_i)=\langle i\rangle\), whence \(x=1\) since \(i\ne j\). This proves the faithful projection and the common intersection. The proof for \(V_j\) uses the interchanges from \(K_i,K_j\). The projective preserving torus at \(J_i\) contains nonsquare determinants, by the split diagonal formula or the norm in the nonsplit case. Hence \(T/R_iV_i\) has order two, giving \(|T|=ab\). Its two centralizer kernels now give (2). \(\square\)

## 2. A quasisimple group centralizing the intersection

**Proposition 2.** Suppose \(W\ne1\), as holds in particular if \(a>b\). Set
\[
                  M=C_G(W),\qquad L=\langle K_i,K_j,K_k\rangle.
\]
Then \(L\le M\) is quasisimple with odd center, and
\[
       L/Z(L)\cong
       \begin{cases}
             {\rm PSL}_3(r)&\delta=1,\\
             {\rm PSU}_3(r)&\delta=-1.
       \end{cases}                                                \tag{3}
\]
The three \(K_h\) map isomorphically onto the determinant-one groups of the three coordinate planes in this description. The images of \(E^\#\) are the three diagonal involutions. In particular
\[
                  w'\mid (3,b).
                                                                    \tag{4}
\]
The same assertions apply interchanging the two families and their parameters if \(W'\ne1\).

**Proof.** Since \(W\le R_h\) for all three labels, the inclusion holds. The kernel of the action of \(M\cap H_i\) on \(J_i\) modulo \(K_i\) has odd order as a subgroup of the second field group. On the first side preserving a nonidentity element of \(W\) forces preservation of its pair of eigenlines, allowing field automorphisms. In particular the projective linear part fixing this element is the preserving torus and the total quotient by \(K_i\) is solvable. As the field projections are odd,
\[
                         |M\cap H_i|_2\le 2mn .
\]
The action of \(K_i\) is of course trivial on \(J_i\), and \(K_i\) has order with \(2\)-part \(2m\).

For inner \(E\), take the Sylow \(2\)-groups of \(V_j,V_k\). They have order \(m\), commute and meet trivially, and their product \(B\) contains \(E\). A root \(s\in K_i\) with \(s^2=i\) interchanging \(j,k\) exchanges these two cyclic groups. Thus \(B\langle s\rangle\) has order \(2m^2\) and is wreathed. Explicitly take a generator \(c\) of the first cyclic factor, and \(d=c^s\) of the second. Then \(d^s=c,\ i=(cd)^{m/2}\), and \(sc^{m/2}\) is an involution inducing the swap. The center is the cyclic diagonal with unique involution \(i\).

For diagonal \(E\), take a Sylow \(2\)-subgroup of \(K_i\) invariant under \(j\) by parity. Its extension by \(j\) lies in \(L\cap H_i\) and has order \(4m\). It is semidihedral. Here are details for all \(m\), including four. On \(K_i\), \(j\) acts as an outer projective involution, and all such involutions are conjugate by the inner group, by the determinant adjustment of 03-local, §4. Thus we may realize \(j\) in the projective normalizer of a cyclic torus of order \(r-\eta\), in the interchanging coset. Take a lift \(u\) to \(K_i\) of the usual interchange with \(u^2=i\), inverting the cyclic Sylow subgroup \(\langle c\rangle\) of order \(m\) in the special linear torus. For the projective action of \(j\) use the product of the image of \(u\) and a generator of the order-\(m\) part of the projective torus. This is an outer involution. Its action sends \(c\) to \(c^{-1}\) and \(u\) to \(c^d u\) with \(d\) odd. Indeed conjugating the interchange by the projective torus changes it by twice the torus exponent, a generator of the inner torus of order \(m/2\). Lifting the generator through the center changes the exponent by a multiple of \(m/2\), preserving oddness. Thus \((uj)^2\) generates \(\langle c\rangle\), so \(g=uj\) has order \(2m\) with \(g^m=i\) and
\[
                         g^j=g^{m-1}.
\]
This presentation gives a semidihedral group with unique central involution \(i\). These constructions can be conjugated back to the original \(j\), or one may identify \(K_i\langle j\rangle\) with the semidirect product via its given action.

In both cases the displayed subgroup \(S\) lies in \(L\cap H_i\) and is Sylow in \(M\cap H_i\) by the order bound. Its normalizer in \(M\) fixes \(i\). The normalizer condition in a larger \(2\)-subgroup would contradict this Sylow property. Hence \(S\) is Sylow in \(M\) and \(L\).

Write \(O=O(L)\). For each \(h\in E^\#\) the subgroup \(C_O(h)\) centralizes \(K_h\). Indeed these two groups are normal in \(C_L(h)\), and their intersection is an odd normal subgroup of \(K_h\), hence trivial. I claim \(C_O(i)\le C_G(E)\). Its action on \(J_i\) fixes the nontrivial odd torus subgroup \(W\), hence normalizes the preserving projective torus there. For example that torus is the centralizer of the nontrivial odd image of any generator of \(W\) in the normal projective linear subgroup. The image of \(j\) acting on \(J_i\) is the unique involution in this torus. Thus \(C_O(i)\) fixes its action. The action at \(K_i\) is fixed as well, so the only remaining change of \(j\) could be multiplication by \(i\), impossible for a group of odd order. This proves the claim. The same holds at each letter, and coprime generation for the action of \(E\) on \(O\) gives \(O=C_O(E)\). Consequently \(O\) centralizes all three generators of \(L\), so \(O\le Z(L)\).

Now \(X=L/O\) has trivial odd core. A nontrivial normal subgroup has nontrivial intersection with the center of a Sylow subgroup by the normal-subgroup fixed-point count there. In particular it contains the image of \(i\), the unique central involution of the image of \(S\). Conjugating by interchanges in the \(K_h\) gives all of \(E\). Its intersection with each image of \(K_h\) contains commutators of that group with either other involution of \(E\). These are not all central since the induced automorphism on the projective simple group is nontrivial. A normal subgroup of a perfect central cover whose image in the simple quotient is nontrivial is the full group. Thus the normal subgroup contains all three generators and \(X\) is simple. Also \(L\) is perfect, being generated by the three perfect groups, so \(Z(L)=O\).

By [Part IV, f22:identify](../../FinalRank/22-catalogue.tex) the simple group \(X\) has the stated projected plane type or the exceptional permutation alternative. The odd-kernel adjustment by Sylow conjugacy gives \(C_X(iO)=C_L(i)O/O\). Its last derived term is the image of \(K_i\), isomorphic to \(K_i\) since \(O\) is odd and central. Indeed we proved that the quotient of \(M\cap H_i\) by \(K_i\) is solvable. This excludes the exceptional \({\rm GL}_2(3)\) centralizer and field parameter three. For either other type with field size \(s\ge5\), the determinant-one plane group \({\rm SL}_2(s)\) is the perfect last derived term of the given centralizer. The scalar kernel in f22:identify is odd and meets it trivially. Comparing the orders \(s(s^2-1)=r(r^2-1)\) gives \(s=r\). The Sylow congruence in that theorem now determines the sign as \(\delta\), proving (3).

Finally the three nonidentity elements of the four-group in this matrix model have unique involutory lifts through the odd scalar kernel. They commute since the conjugate of a lift must again be the unique such lift. Diagonalize simultaneously. In the unitary case the distinct sign spaces are perpendicular and nondegenerate so one may normalize their bases by the field norm. There are three one-dimensional spaces, with involutions acting by the three sign patterns of determinant one, as follows also from the full diagonal sign group of order four. Thus the three centralizer last derived terms are precisely the three determinant-one coordinate plane groups. The images of \(V_i,V_j\) are the diagonal tori of these two groups, each of order \(b\). They span the projective diagonal torus of order \(b^2/(3,b)\), since their determinant-one lifts can prescribe two entries. In particular their image intersection has order \((3,b)\), giving (4) by injectivity on \(V_i\). \(\square\)

## 3. Consequences for parameters and the split case

If \(q>r\) and we take the type with \(\delta=1\), then
\[
                 a=q-\epsilon\eta,\qquad b=r-1,\qquad a>b.
\]
Thus \(W\ne1\) by (2), and the split group in (3) always occurs. In particular
\[
                            \frac{r-1}{(3,r-1)}\mid q-\epsilon\eta.
\]
When \(q>r\), in the other type \(a=q+\epsilon\eta\ge r+1=b\), so the analogous divisibility \((r+1)/(3,r+1)\mid q+\epsilon\eta\) also holds, trivially at equality.

There is a more direct consequence of the split construction. Fix the three coordinate axes in (3), labeling each by the involution acting as \(+1\) on it. In the corresponding plane subgroups take the three root groups
\[
 U_0\le K_i,\quad U_1\le K_j,\quad U_2\le K_k
\]
that project to the elementary matrices in positions \((j,k),(i,k),(j,i)\), respectively, with labels permuted as necessary. They each have order \(r\). Each is centralized by its own letter and inverted by both other letters. The lift statement is exact since the projection is injective on the indicated \(K_h\). Moreover
\[
                         [U_0,U_1]=[U_0,U_2]=1.                   \tag{5}
\]
Indeed these groups commute in the projective model, so the commutators lie in \(Z(L)\). Conjugation by \(i\) fixes them but inverts the second argument and fixes the first, forcing each central commutator to have square one. The kernel has odd order. This proves (5) without a multiplier computation.

## 4. Boundaries

Proposition 2 uses the perfectness of \({\rm SL}_2(r)\), and its application to either of the two families presupposes both lifts as specified at the start. The argument leaves open \(r=3\) with a soluble second group. If \(a=b\), neither torus intersection is forced nontrivial by (2). Even when (3) holds, the order of the odd center of \(L\) need not be known for (5). All section and matrix choices are bounded by the original group table and the constructions of Parts I–IV. The only induction on simple sections here is the proved one inside f22:identify.
