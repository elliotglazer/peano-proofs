# The second quaternion subgroup

Assume the single-factor hypotheses of [01-crossings](01-crossings.md), now with \(r_2(G)\ge3\). In particular \(H_z=N_G(J_z)\), \(C_z=C_G(J_z)\) has unique involution \(z\), \(J_z/O(J_z)\simeq{\rm SL}_2(q)\) and \(S\in{\rm Syl}_2(H_z)\) is Sylow in \(G\). Put \(m=(q-\epsilon)_2\ge4\), \(\epsilon=\pm1\), \(q\equiv\epsilon\bmod4\). We call a pair of distinct commuting members \(z,x\in\mathcal Z=z^G\) a crossing. Its type is inner or diagonal according to the action of \(x\) on \(J_z\). The type is constant on the entire four-group of a crossing by §3 of that note.

Here are the conclusions of this note.

* The action of \(H_z\) on \(J_z/Z(J_z)\) has odd field projection and contains \({\rm PGL}_2(q)\).
* There is at least one inner crossing.
* \(Q=S\cap C_z\) is generalized quaternion of order \(2m\), just like \(P=S\cap J_z\). The central product \(P Q\) has index two in \(S\), and \(S\) contains an elementary abelian subgroup of order eight consisting of products of matched quaternion axes.
* The group \(C_z/O(C_z)\) cannot itself be a \(2\)-group.

## 1. Comparing a linear character at different letters

Given any homomorphism \(\lambda_z:H_z\to C_2\), transport it to each \(i\in\mathcal Z\) by conjugating \(z\) to \(i\). This is unambiguous since inner automorphisms preserve a homomorphism with abelian target.

Suppose that for every crossing with \(E=\langle z,x\rangle\) and \(D=C_G(E)\), each of the three transported characters kills \(J_i\cap D\) for **all** \(i\in E^\#\). Then \(\lambda_z\) is trivial. In fact a transposition of the other two letters can be chosen in \(J_i\). Its commutators with \(D\) lie in \(J_i\cap D\). Hence each of the three characters on \(D\) is invariant under the transpositions, so all three agree on \(D\).

For any \(i,j\in\mathcal Z\) and \(g\in H_i\cap H_j\) the two values at \(g\) now agree. For \(|ij|\) odd use a transporter in \(\langle ij\rangle\) centralizing \(g\). When \(|ij|=2d\), the involution \(w=(ij)^d\) centralizes \(i,j,g\) and \(iw\) is conjugate to \(i\) by the dihedral calculation. Since \(iw\ne i\), the four-group property in 01-crossings §3 puts \(w\) in \(\mathcal Z\) too. Here \(w\) cannot equal \(i\) or \(j\) since then both would commute and their product would have order two. Compare the two crossings with \(w\). Thus the character is constant on every intersection of a \(G\)-class with \(H_z\). Transfer from \(H_z\) restricts on \(H_z\) to its odd index power, by the cycles of any \(g\in H_z\) on the cosets. As \(G\) is perfect, the transfer is trivial, proving the assertion.

## 2. The torus of an inner crossing

Use the notation of 01-crossings §3 with \(R\in{\rm Syl}_2(D)\), \(T_i=R\cap J_i\), \(Q_i=R\cap C_i\) to avoid a conflict with \(P,Q\). For an inner crossing the \(T_i\) have order \(m\). For \(i\ne j\) the action of \(T_i\) on \(J_j\) is faithful, since its sole involution \(i\) acts nontrivially. It centralizes \(T_j\) pointwise.

I check that its action lies in the projective linear torus of order \(q-\epsilon\). On \({\rm SL}_2(q)\) a semilinear automorphism is an entrywise field power followed by a matrix conjugation, by r08:automorphisms and perfectness. If \(q=p^f\) and a generator of \(T_j\) has eigenvalues \(\alpha,\alpha^{-1}\) of order \(m\), fixing this generator requires
\[
                           p^d\equiv\pm1\pmod m
\]
for its field power \(d\). The field projection has \(2\)-power order. If nontrivial its subgroup contains the power \(d=f/2\), where this congruence is false. Indeed \(q=b^2\), \(m=(b-1)_2(b+1)_2\), and neither \(b-1\) nor \(b+1\) is divisible by that product. Thus the action is linear projective. The linear representative centralizes the generator on \({\rm SL}_2(q)\) itself. Its eigenvalues are distinct, so the image lies in the projective torus and has its full Sylow order \(m\).

On \(J_j\) the image of \(T_j\) is the subgroup of order \(m/2\) in that same torus. Hence \(T_j\le T_iQ_j\). Since \(T_i,T_j\) intersect trivially, and \(|Q_j|\le m\) by the commutator injection,
\[
                  B=T_i T_j=T_iQ_j,\qquad |Q_j|=m.
\]
The third group \(T_k\) also centralizes \(T_j\), so its image is in the same cyclic group, giving \(T_k\le B\). Any two of the three \(T\)'s span the same group \(B\simeq C_m^2\), and all \(Q_j\) belong to it. The projective torus of order \(q-\epsilon\) is not contained in the determinant-square subgroup. In the split case vary the ratio of diagonal entries, and in the nonsplit case take multiplication by a field unit of nonsquare norm. Since \(T_i\) maps onto its full \(2\)-part, \(H_j\) induces a nonsquare determinant.

**Field projection.** If the field image of \(H_z\) has even order, take its quotient of order two. In any inner crossing its three transported characters kill all \(T_i\) by the preceding proof. In any diagonal crossing each \(T_i=\langle i\rangle\), also killed since the actions are projective linear. Since \(T_i\) is Sylow in \(D\cap J_i\), this gives precisely the test in §1, a contradiction. Thus the field image has odd order. This argument takes the order-two quotient of the actual image, even if that image lies in the subgroup of squares of the full field group.

There is a crossing by r01:movement. In either type the induced group on \(J_z/Z(J_z)\) now contains \({\rm PGL}_2(q)\). For an inner crossing use the \(2\)-group just constructed, and for a diagonal crossing use \(x\) itself. The image of \(J_z\) already contains \({\rm PSL}_2(q)\). Therefore
\[
       P=S\cap J_z,\quad Q=S\cap C_z,\quad
       P\cap Q=\langle z\rangle,\quad [S:P Q]=2,\quad |P|=2m.
\]
Indeed \(J_z C_z\) is the preimage of the inner group, and \(P Q\) reaches its full Sylow order by the order formula.

## 3. A diagonal crossing with and without inner crossings

Suppose \(x\) is diagonal at \(z\). Choose \(S\) containing \(x\), so \(x\) normalizes \(Q\) and \(C_Q(x)=\langle z\rangle\). This last assertion uses the diagonal bound of 01-crossings §3. We record a useful observation for \(|Q|\ge4\).

There is an element \(t\in Q\) of order four inverted by \(x\). If \(|Q|=4\), this follows from its cyclicity and the prescribed fixed points. If \(|Q|\ge8\), we can in addition require \(xt\sim x\) by conjugacy in \(Q\). Indeed \(|x^Q|=|Q|/2>2\), so choose \(v\in Q\) such that \(c=xx^v\notin\langle z\rangle\). Then \(c\in Q\) has order at least four and is inverted by \(x\). Take a power \(t\) of order four. If this is an even power the dihedral conjugation is by a power of \(c\), and if odd one can take \(t=c\).

Take \(s\in J_z\) of order four inverted by \(x\) as in 01-crossings §2. Set \(y=st\). Then \(y\) is an involution centralizing \(E=\langle z,x\rangle\), outside \(E\) by the nontrivial inner action of \(y\) on \(J_z\). Moreover
\[
                        A=\langle E,y\rangle\in{\rm Syl}_2(D).
\]
In fact the kernel on \(J_z\) in \(D\) has Sylow order two. The image in the projective linear subgroup centralizes the outer diagonal involution induced by \(x\), so has \(2\)-part at most four. Its linear centralizer preserves or interchanges the eigenlines, and the preserving torus has \(2\)-part two by 01-crossings §2. The field projection has odd order. This proves the Sylow assertion. It implies that \(N_G(A)\cap N_G(E)\) induces all six permutations on \(E^\#\) by adjustment inside \(D\).

We also have \(yx\sim tx\) in \(H_z\). To prove it, \(sx\) and \(x\) induce projective linear involutions of the same determinant class on \(J_z\). They are conjugate in \({\rm PGL}_2(q)\) by rescaling the trace-zero representatives to equal determinant and using their common characteristic polynomial. The centralizer of the acting involution contains a nonsquare determinant in the preserving torus, so the conjugator can be taken in the inner group. Lift it to \(J_z\). The residual difference between the transported \(sx\) and \(x\) belongs to \(Z(J_z)\) because \(sx\in J_zx\). Its odd part can be removed by conjugation in the odd center. Indeed the difference \(c\) satisfies \(c^x=c^{-1}\) by the involution equation, and squaring is bijective on the odd center. Any remaining \(z\) is removed by \(s\). These corrections all centralize \(t\). Finally \(yx\) and \(yzx\) are conjugate by \(s\).

Now suppose **all** crossings are diagonal. The involutions \(y,yz\) cannot belong to \(\mathcal Z\), since their action at \(z\) is inner. Neither can \(yx,yzx\). Otherwise both belong to \(\mathcal Z\), and \(z\) is intrinsically the product of the only two involutions in \(A\) outside \(\mathcal Z\), contrary to the six permutations above. Thus \(tx\notin\mathcal Z\), impossible if \(|Q|\ge8\).

When \(|Q|=2\), every elementary abelian subgroup of \(S\) meets \(P=P Q\) in rank at most one and has rank at most two by the index, impossible. In the remaining case \(|Q|=4\), the statement \(tx\notin\mathcal Z\) still holds. I give the transfer details at this boundary.

Put \(\bar H=H_z/J_z\) and \(\bar C=J_z C_z/J_z\). The latter has Sylow group of order two and hence a characteristic normal odd complement by central Sylow transfer. Quotient out this odd complement. The resulting group \(M\) has central kernel of order two over a product of the diagonal group of order two and the odd cyclic field image. Here the product follows since the image has full determinant subgroup. The image of \(\bar x\) is an involution outside the central kernel. The preimage of the odd field subgroup has central Sylow of order two, thus has characteristic odd complement again. Dividing by it leaves a four-group, generated by the images of \(x,t\) acting independently, with \(t\) representing the kernel. We obtain \(\lambda_z:H_z\to C_2\) killing \(J_z,x\) and nontrivial on \(t\).

Every member of \(\mathcal Z\) in \(H_z\) is killed by this character. For a distinct member reduce to \(S\) by Sylow conjugation in \(H_z\). By diagonal action it belongs to \(P Q x\). Its action can be conjugated to that of \(x\) by a member of \(J_z\), as above. The resulting element is \(c x\) with \(c\in C_z\). In \(C_z\langle x\rangle\) the subgroup \(Q\langle x\rangle\) is Sylow, so conjugate the resulting involution by \(C_z\) into it. Dropping the \(x\)-factor of a conjugator is legitimate since \(x\) normalizes that Sylow group. The only possibilities are \(x,zx,tx,ztx\), and the latter two are excluded by \(tx\notin\mathcal Z\) and conjugation by \(s\). Thus the character vanishes there. By transport every character in §1 kills the three order-two Sylow groups \(T_i\), so §1 contradicts its construction. This finishes the proof that an inner crossing exists.

## 4. The order of the second quaternion group

Take an inner crossing and the subgroup \(B\) of §2, and put \(R\) inside \(S\). Write \(x=au\) in \(P Q\). Both \(a^2=u^2=z\), since the action of \(x\) on \(J_z\) is nontrivial and the only involution in either factor is \(z\). We have \(C_Q(u)=Q_z\) of order \(m\). Indeed \(C_Q(u)=C_Q(x)\) contains \(Q_z\), which is Sylow in \(C_z\cap D\).

If \(Q\) is cyclic then \(|Q|=m\). Now \(B\) has index two in \(S\) and has involution subgroup \(E\). A member of \(P\) inverting \(a\) exists by the quaternion presentation, centralizes \(u\) and thus interchanges \(x,xz\). It is outside \(B\). Every member outside \(B\) acts in the same nontrivial way on \(E\), so an elementary abelian subgroup meeting that coset meets \(B\) in rank at most one. The whole rank is then at most two, excluded.

Write \(|Q|=2n\) for the remaining quaternion case. The centralizer in \(Q\) of an element of order four has order \(n\) in the rotations and four outside the rotations, by its presentation. Thus \(n=m\) except possibly if \(m=4<n\) and \(u\) is outside the rotations. In that case the generator of \(T_x\le S\) has square \(x\), normalizes \(Q\) and preserves its characteristic rotation subgroup. On those rotations its square acts by inversion since \(u\) inverts them. Inversion of a cyclic group of order divisible by four is not a square of an automorphism, as any odd square is \(1\bmod4\). Thus \(n=m\) always.

To see the asserted elementary abelian subgroup, choose quaternion eights in \(P,Q\) with generators \(a,b\) and \(c,d\) respectively, each generator squaring to \(z\). Then \(ac,bd\) commute since the two commutators are both \(z\), and \(z,ac,bd\) generate a group of order eight by projection onto \(P/\langle z\rangle\).

## 5. A seven-point test and the second Sylow subgroup

Suppose first a diagonal crossing occurs, and use \(A\) in §3. Since \(|Q|=2m\ge8\), we have \(yx,yzx\in\mathcal Z\). Also \(y,yz\) are conjugate by a member of \(J_z\) inverting \(s\), so either both or neither belong. In the latter case the two elements outside \(\mathcal Z\) again determine their product \(z\) intrinsically, contrary to the transpositions. Thus
\[
                              A^\#\subset\mathcal Z.
\]
Color each four-group in \(A\) by its crossing type. At a point \(i\in A^\#\) the other points joined to it by an inner line are exactly the other nonzero elements of the kernel of the determinant-square map \(A\to C_2\) in \(H_i\). Hence either one or three of the lines through \(i\) are inner. There must be a point on three inner lines. Otherwise the inner triples would partition seven points. If two points had that property, every point outside their line would be on two distinct inner lines and hence on three. This forces the same for the remaining point on their line, impossible since \(E\) is diagonal. Thus there is a unique point \(w\) having all its lines inner. It lies outside \(E\). The group \(N_G(A)\cap N_G(E)\) fixes \(w\) and induces all six permutations of the three lines through \(w\), by their intersections with \(E\).

Now suppose \(C_z/O(C_z)\) equals its Sylow \(2\)-subgroup \(\bar Q\). It is isomorphic to \(Q\). Consider the action of \(H_z\) on it by conjugation. On the set of cyclic subgroups of \(\bar Q\) of order \(m\) there is a distinguished invariant subgroup \(W\) described as follows.

* If \(m>4\), take the characteristic rotation subgroup. The automorphism group of \(\bar Q\) is a \(2\)-group, since an automorphism is determined by an odd power of its generator and a choice of a reflection lift among the \(m\) elements outside.
* If \(m=4\), \(\bar Q\) is quaternion of order eight. Conjugation permutes its three order-four subgroups. The kernel of the permutation action on automorphisms consists of sign changes of the two generators and is the inner group. The permutation image of \(H_z\) is abelian since \(J_z C_z\) acts trivially there. Choose a generator \(d\in T_x\) for an inner crossing. Its square is \(x=au\) as in §4, acting on \(\bar Q\) by the inner automorphism of order two induced by \(u\). Thus \(d\) acts by an automorphism of order four, and its permutation is a transposition. The abelian permutation image is exactly this order-two group. Its fixed axis \(W\) is the image of \(Q_z=\langle u\rangle\), which \(d\) centralizes by §2.

In both cases the entire automorphism image has \(2\)-power order, and in **every** inner crossing \(Q_z\) projects onto \(W\). For \(m>4\) this is cyclicity and size from §2. For \(m=4\) the transposition for each crossing has the same fixed axis by the abelian image argument. The descriptions are unchanged by transporting the letter.

A diagonal crossing would now give the subgroup \(A\) and point \(w\) above. In \(H_w\) we have \(A\le J_w C_w\), since all its actions there are inner. Project this central product to \(C_w/Z(J_w)\), then modulo its odd core by using
\[
                        C_w\longrightarrow
               (C_w/O(C_w))/\langle\bar w\rangle .
\]
Here \(O(C_w)\) contains the odd part of \(Z(J_w)\), so the projection is well-defined on \(J_w C_w\) with \(J_w\) killed. The group \(A/\langle w\rangle\) injects into \(\bar Q/\langle\bar w\rangle\). Indeed the intersection of \(A\) with \(J_w O(C_w)\) has order at most two, since that product has quaternion Sylow \(2\)-subgroups, and the target has normal Sylow \(2\)-subgroup. This injection is equivariant under \(N_G(A)\cap N_G(E)\le H_w\). The permutation image of order divisible by three on the three nonzero elements is impossible inside the \(2\)-group of automorphisms just obtained.

So all crossings are inner. Use the homomorphism \(H_z\to C_2\) given by the action on \(W\) reduced to odd exponents modulo four. It is nontrivial since any member of \(\bar Q-W\) inverts the cyclic subgroup \(W\). At a crossing every \(T_i\) centralizes every \(Q_j\) by 01-crossings §3, hence every transported character kills every \(T_i\). Since these are Sylow in the required intersections, §1 gives a contradiction. This proves that \(C_z/O(C_z)\) cannot be a \(2\)-group. The distinction between equality and normality of the Sylow group matters at \(m=4\). A normal \(Q_8\) in \({\rm SL}_2(3)\) has its three axes permuted by the larger centralizer, so the abelian permutation-image argument does not apply there.

## Checks at small parameters

For \(q=5\), \(m=4\) and there is no field factor. The possible exceptional normal Sylow group in the last step is \(Q_8\), whose three axes must be treated separately. For \(q=7,9\), \(m=8\), and the visible field involution at nine fixes only a proper \(2\)-part on \({\rm SL}_2(9)\). For \(|Q|=4\) in §3 the set \(x^Q\) can consist only of \(x,xz\), so the larger-orbit proof there genuinely needs its separate endpoint. For \(m=4<n\) in §4 the contradiction uses a square acting on a cyclic group, not a count of noncentral involutions in a quaternion group. All Sylow, normalizer and transfer choices are searches within a single finite table. The line-color argument is the seven-point incidence calculation on an elementary abelian group of order eight.
