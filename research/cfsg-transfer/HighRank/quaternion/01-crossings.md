# Central involutions of a maximal quaternion component

## 1. Which problem is being solved

Use \(x^g=g^{-1}xg\), \(H_x=C_G(x)\), \(O(Y)=O_{2'}(Y)\), and \(G\) finite nonabelian simple. The ambient application has \(r_2(G)\ge3\). The source theorem [ct_quaternion_component_recognition_frontier, lines 1408–1415](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Milestones/CT_quaternion_component_recognition_frontier.lean#L1408-L1415) assumes a component \(J\) of \(H_z\), \(z\in J\) of order two, generalized quaternion Sylow subgroups of \(J\) of order at least eight, and the source proper-subgroup catalogue condition. It concludes odd Lie type or the native \(M_{11}\). The proof below takes the more specific exit of [Components, §§3–4.1](../../B5/Components.md). It is a partial replacement at that exit. The full bare source theorem is not inferred.

Here is a useful extra consequence of the selection in that paper. Assume the centralizer transfer for maximal
\(\mu(J)=(|J/Z(J)|,|J|)\)
in Components §3, including its hypotheses on actual lifting and outer actions. The quaternion exit in §4.1 has **the same maximum** even after passing from a diagonal to one of its supporting factors, because the diagonal map there is an isomorphism. For every involution \(u\in C_G(J)\), the group \(J\) is a component of \(H_u\). Indeed \(u\) commutes with \(z\). If \(u\ne z\) the only other transfer outcome requires \(z\) to interchange two components of \(H_u\) whose product contains \(J\). Each is normal in their product, which contains \(z\). This is impossible.

I use this last property, called universality, as an explicit input below. For arguments involving several commuting factors I specify separately any use of the stronger common-centralizer transfer of [Blocks, §1](../../B5/Blocks.md). The single-factor arguments need universality alone. An odd-core quotient component in place of a true component does not by itself supply either premise.

A conjugate of \(J\) has a unique involution, its central involution. Indeed each Sylow contains it and has no other involution. The image of a quaternion Sylow in \(L=J/Z(J)\) is dihedral, including the four-group. Thus Part III, r14:dihedral, gives exactly
\[
 L\simeq{\rm PSL}_2(q)\quad(q\ge5\text{ odd}),\qquad\text{or}\qquad L\simeq A_7 .
\]
This use of Part III avoids all catalogue tests for the possible local simple quotient. By [Quaternion, §§1–3](../../B5/Quaternion.md), \(J/O(J)\) is \({\rm SL}_2(q)\) or the double cover of \(A_7\) there. Only the transfer comparison of Sylow preimages and the elementary constructions of the comparison covers are needed here. In particular the argument permits a nontrivial odd central kernel in \(J\). Automorphisms of \(J\) inject into \({\rm Aut}(L)\) by perfectness, since the correction for an automorphism trivial on \(L\) is a homomorphism to the center. The same argument applies to automorphisms of \(J/O(J)\). We use r08:automorphisms and r10:seven for \({\rm Aut}(L)\). In particular its quotient by the inner group is abelian for both types.

Write \(\mathcal Z=z^G\). On the conjugates of \(J\), equality or commutation is an equivalence relation. Two conjugates commuting with a third are components of the centralizer of its involution, hence coincide or commute. Call each class a block. An involution centralizing any member belongs to just one block in the sense of attachment in Blocks §1, since all conjugates it centralizes are components of its own centralizer. Its full centralizer preserves that block. These arguments also hold for block size one. There are at least two blocks, since otherwise their product is a normal central product in \(G\), impossible by simplicity and the properness of \(H_z\).

## 2. Local automorphisms and an exchange

Let \(d\) be an involution acting nontrivially on \(J\) by conjugation. Define \(m=(q-\epsilon)_2\), where \(\epsilon=\pm1\), \(q\equiv\epsilon\bmod 4\), in the projective-line case. I use the following facts.

1. There is an \(s\in J\) such that \(s^2=z\) and \(s^d=s^{-1}\), so \(d^s=dz\).
2. If the action on \(L\) is inner, a Sylow \(2\)-subgroup of \(C_J(d)\) is cyclic of order \(m\) in the projective-line case and cyclic of order eight in the alternating case.
3. A noninner projective linear involution on \({\rm PSL}_2(q)\) has fixed Sylow order two on \(J\). An involution with nontrivial field action, or an outer involution for \(A_7\), has a quaternion eight in \(C_J(d)\).

For the odd kernel reduction, fixed elements lift from \(J/O(J)\) by odd fibers. A lift of an element of order four has a unique lift of order four in that coset, since the kernel is central of odd order and the fourth-power map on it is bijective. Thus the equation with \(s\) lifts exactly. A subgroup of order eight in a fixed group lifts isomorphically on a Sylow subgroup of its preimage when that subgroup has \(2\)-power order.

For the linear case a projective involution is represented by a nonscalar two by two matrix with scalar square and trace zero. In split coordinates a matrix of determinant one exchanging the two lines and squaring to \(-I\) is
\(\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\).
It conjugates the acting matrix to its negative. In nonsplit coordinates on \(\mathbb F_{q^2}\) compose the \(q\)-power map with multiplication by an element of norm \(-1\). The determinant is one, the square is \(-I\), and the element inducing the nonsplit involution acts by multiplication by a trace-zero scalar. This gives the same anticommutation. In \({\rm SL}_2(q)\) the actual fixed group is the determinant-one torus, cyclic of order \(q-1\) or \(q+1\). For a trace-zero representative with square \(bI\) the determinant is \(-b\), so the splitting type of the inner involution gives order \(q-\epsilon\) and the other order \(q+\epsilon\), with \(2\)-part two in the latter case. Here we are always taking actual fixed elements, since commuting only projectively admits the interchange as well.

For a field involution write \(q=b^2\). Any semilinear representative with field action of order two has square a scalar in \(\mathbb F_b\) if it induces an involution. Rescale by a norm to make its square one. For \(\alpha^b=-\alpha\ne0\), the vectors \(v+Tv,\alpha(v-Tv)\) fixed by this representative \(T\) span each \(v\) over \(\mathbb F_q\), so a basis of fixed vectors makes the action pure field. Choose a matrix \(B\) over \(\mathbb F_b\) of trace zero and determinant \(\alpha^{-2}\), for example with rows \((0,-\alpha^{-2}),(1,0)\). Then \(s=\alpha B\) has determinant one and square \(-I\), and the field action takes it to \(-s\). The fixed group contains \({\rm SL}_2(b)\), which contains a quaternion eight even at \(b=3\). For example take the split exchange matrix above and the trace-zero symmetric matrix with rows \((a,c),(c,-a)\) where \(a^2+c^2=-1\). The equation has a solution by comparing two sets of size \((b+1)/2\) in \(\mathbb F_b\).

For \(A_7\) use the normalized vectors \(v_{ij}\) of Quaternion §3. Conjugation by their products realizes all permutations as automorphisms of the double cover. On an even product of vectors the sign from the number of reflections disappears. A double transposition is inner. It lies in a four-group, and two different nonidentity lifts from that four-group anticommute because both and their product have square \(-1\). This gives \(s\). For the fixed Sylow calculation the involution in \(A_7\) is central in a dihedral Sylow of order eight. Indeed it is conjugate to the central involution of any one such Sylow. Its lift is in the rotations of the quaternion group of order sixteen and has centralizer the rotations of order eight there. The whole Sylow group cannot centralize the lift since it has center of order two. More explicitly a Sylow group of the centralizer containing the lift sits in a quaternion Sylow where its centralizer has order at most eight.

For a transposition take \(d=(12)\) and \(s\) a lift of \((12)(34)\). Its signed product is negated by \(d\). The even products of vectors on the five spare letters give a lift of a four-group fixed elementwise, hence a quaternion eight. For three transpositions take \(d=(12)(34)(56)\), with \(s\) above \((13)(24)\). The two vector factors are interchanged and anticommute. The even products of the three disjoint transpositions give a four-group with fixed lifts since both vectors in each such pair change sign. This proves all assertions, including the order-six center cases.

## 3. The single-factor case

Suppose first that no distinct conjugate of \(J\) commutes with it. For each \(i\in\mathcal Z\) there is a **unique** such conjugate \(J_i\) with involution \(i\). Put \(C_i=C_G(J_i)\). Universality gives
\[
 H_i=N_G(J_i),\quad
 C_i\lhd H_i,\quad
 H_u\le H_i\quad (u\in C_i\text{ an involution}),\quad
 |C_i\cap C_j|\ \text{odd}\quad(i\ne j).
\]
Also \(C_i\cap\mathcal Z=\{i\}\), since \(j\) in that intersection would give two of the conjugate components in \(H_j\).

By r01:movement there is a distinct \(x\in\mathcal Z\) commuting with \(z\). For **every** such \(x\) we have a four-group \(E=\langle z,x\rangle\) with \(E^\#\subset\mathcal Z\) and \(N_G(E)\) inducing all six permutations. Indeed the action of \(x\) on \(J_z\) is nontrivial, and §2 gives a transposition fixing \(z\). Apply the same proof with \(z,x\) exchanged. In particular the type of the automorphism induced on \(J_i\) by either other letter is the same up to transport for all \(i\in E^\#\).

Neither outer action with quaternion fixed subgroup in §2 can occur. If \(C_{J_z}(x)\) contains a quaternion eight then its central involution is \(z\). Consequently \(z\in H_x'\), acting by an inner automorphism on \(J_x\) by the abelian outer quotient. By exchange \(x\) acts by an inner automorphism on \(J_z\), which has cyclic fixed Sylow subgroup, a contradiction. In the remaining alternating case a cyclic group of order eight in \(C_{J_z}(x)\) must act faithfully on \(J_x\), since its involution \(z\) acts nontrivially. But \(S_7\) has no permutation of order eight. This rules out both covers of \(A_7\) in this case.

Write \(D=C_G(E)\), choose \(P\in{\rm Syl}_2(D)\), and put
\[
 T_i=P\cap J_i,\qquad Q_i=P\cap C_i\qquad (i\in E^\#).
\]
All these subgroups are normal in \(P\). Each \(T_i\) is cyclic of order \(m\) in the inner case and two in the diagonal case by §2 and Sylow intersection with normal subgroups of \(D\). Here \(J_i\cap D=C_{J_i}(x)\) for \(i=z\), and the analogous description uses another letter at the other choices of \(i\). Distinct \(T_i,T_j\) commute since their intersection is trivial, as they have different involutions. The same applies to \(Q_i,Q_j\), and \(Q_i,T_j\) with \(i\ne j\). Also \(Q_i\) centralizes \(T_i\) by definition.

**The commutator injection.** Let \(s\in J_z\) be as in §2 interchanging \(x,xz\). We may choose \(P\) invariant under \(s\) since its \(2\)-group of automorphisms acts on an odd Sylow set. The map
\[
 Q_x\longrightarrow T_z,\qquad y\longmapsto [y,s]=y^{-1}y^s
\]
is defined because \(s\) normalizes \(P\) and \(y\) normalizes \(J_z\). It is a homomorphism because the values in \(T_z\) commute with \(Q_x\). Its kernel is trivial since \(Q_x^s=Q_{xz}\) has trivial intersection with \(Q_x\). This proves for any Sylow choice, by conjugation inside \(D\), that the \(Q_i\) are cyclic of order at most \(|T_i|\). In particular \(C_i\cap D\) has a unique involution, namely \(i\). This last step uses **centrality** of \(i\) in \(C_i\cap D\), so its presence in every Sylow is assured.

**Unique involution theorem.** Each \(C_i\) has a unique involution.

Suppose \(u\in C_z\) is an involution other than \(z\). Only \(z\) among \(\mathcal Z\) commutes with \(u\). Indeed any other such \(x\) belongs to \(H_u\le H_z\), contradicting the last paragraph. Furthermore every conjugate \(u^g\) in \(H_z\) is \(H_z\)-conjugate to \(u\). For \(z^{g^{-1}}\) would commute with \(u\), forcing \(g\in H_z\). The same facts hold for every involution in \(C_z-\{z\}\).

Choose \(b\in\mathcal Z\) not commuting with \(z\). Such \(b\) exists since \(\mathcal Z\) generates \(G\). The elements \(u,b\) are not conjugate, so \(|ub|=2d\). Its involution power \(w=(ub)^d\) centralizes \(u,b\). The element \(uw\) is conjugate to \(b\) if \(d\) is odd, to \(u\) if \(d\) is even, by the dihedral calculation in r01:products. In the odd case \(uw=z\) by uniqueness among \(\mathcal Z\). In the even case \(uw\in H_z\) because \(w\in H_u\le H_z\), so \(uw\in C_z\) by the conjugation assertion. Either way \(w\in C_z\). If \(w=z\) this contradicts the choice of \(b\), and if \(w\ne z\) the only member of \(\mathcal Z\) commuting with \(w\) would be \(z\). This contradiction proves the theorem.

Consequently the Sylow \(2\)-subgroups of \(C_z\) are cyclic or generalized quaternion. A Sylow subgroup \(S\) of \(H_z\) is Sylow in \(G\). To see this, \(S\cap J_z\) is quaternion and \(z\) is its sole involution. If an involution of \(Z(S)\) acts nontrivially on \(J_z\), its fixed group in \(J_z\) contains a full Sylow subgroup. This is impossible by §2. For a field involution specifically, the \(2\)-part of \(|{\rm SL}_2(b)|\) is half that of \(|{\rm SL}_2(b^2)|\) since \(b^2+1\equiv2\bmod8\). Thus \(z\) is the only involution of \(Z(S)\) by the unique involution theorem. Hence \(N_G(S)\le H_z\), and normalizer growth proves the assertion.
