# One orbit at a center, and global connectivity

## 1. Input and notation

Continue [25-second](25-second.md). The alternating possibility is excluded by [PairedAlternating](../outer/PairedAlternating.md), which needs only 25, §§2 and 5. Thus the factors are \({\rm SL}_2(q)\), \(q=p^f\ge5\) odd. Put
\[
            q\equiv\epsilon\bmod4,\qquad \epsilon=\pm1,\qquad
            q-\epsilon=m d,\quad m=(q-\epsilon)_2,\quad d\text{ odd}.
\]
In particular \(m\ge4\). We will use [Ovoid, §§2–4](../lifting/Ovoid.md) before its connectivity application. Recall the following consequences, with \(H_a,O_a,X_a\) as in 25.

* For a crossing \(a,x\) the diagonal fixed by \(x\) in \(D_a\) is simple. Its image in the common centralizer modulo odd order is the diagonal also at \(x\). A four \(W\) in this diagonal lifts to a four in \(H_a\cap H_x\). Together with \(a,x\) it gives five centers
\[
                      a,\quad x,\quad axw\quad(w\in W^\#).
\]
Every product of two different centers in this set is a noncenter. The same description holds starting at any ordered pair of these points.
* For such a product \(v\), the group \(X_v\) has a unique component \(\Delta_v\cong{\rm PSL}_2(q)\). Its two endpoints centralize \(\Delta_v\). Each of the remaining three centers has image \(v s\) in \(X_v\), with \(s\) a nonidentity involution in \(\Delta_v\), and these three involutions form the nonidentity part of a four. At each remaining center \(a\), \(v\) has image in \(D_a-\langle a\rangle\).
* Conversely, if \(v\) is any involution from the lifted four \(W\) of the first bullet, it is such a product, with \(a,x\) among the remaining three centers. Indeed \(v=(axw)(axwv)\) for \(w\in W^\#-\{v\}\).

In the rest of the proof images of involutions in the quotients are again denoted by the same letters.

## 2. A homomorphism between two centralizers

Fix a product \(v=ij\) in such a five, and one of the remaining centers \(a\). Then \(i,j\) both interchange the two factors at \(a\). In \(X_a\) the two simple coordinates of \(v\) are nontrivial inner involutions, identified by \(i\). The centralizer of the actual order-four root in the first special linear factor is a cyclic torus \(T_1\) of order \(q-\epsilon\). Set \(T_2=T_1^i\). They intersect in \(\langle a\rangle\). The group \(T_1T_2\) is normal in
\[
                              J=C_{X_a}(v).
\]
Indeed a normalizing action on either factor sends a root to the corresponding root up to sign if its product with the other coordinate is fixed. This assertion also holds with the factors interchanged. In particular \(T_o=(T_1T_2)_{2'}\), the subgroup of odd-order elements, is normal in \(J\).

By (3)–(7) of Ovoid we have an epimorphism
\[
        \pi:J\longrightarrow C_{X_v}(a),\qquad
        \ker\pi=\Gamma_a\le D_a,\qquad \Gamma_a\cap T_1=1.       \tag{1}
\]
Indeed \(H_a\cap H_v\) maps to the two fixed groups and \(C_{O_a}(v)\le C_{O_v}(a)\). The kernel in (1) is odd. Let \(\varphi\) be the composite of \(\pi\) with the action on \(\Delta_v\). Write \(Q=C_{X_v}(\Delta_v)\). As \(a=v s\) for \(s\) an involution of \(\Delta_v\), \(Q\le C_{X_v}(a)\). Also \(O_{2'}(Q)=1\) since \(Q\triangleleft X_v\).

It follows that \(\varphi\) is injective on \((T_1)_{2'}\). In fact \(\pi(T_o)\cap Q\) is a normal odd subgroup of \(Q\), so is trivial. Now apply (1). Take \(\alpha\) a generator of the subgroup of order \(m\) in \(T_1\). Since \(\alpha^{m/2}=a\) acts on \(\Delta_v\) as the nonidentity inner element \(s\), \(\varphi(\alpha)\) has order \(m\). Thus
\[
                     \varphi(T_1)\text{ is cyclic of order }md .
                                                                    \tag{2}
\]
No bound on the two-part of the field image of \(X_a\) has yet been assumed.

## 3. The two reflection classes

The group in (2) centralizes \(s\) in \({\rm Aut}(\Delta_v)={\rm P\Gamma L}_2(q)\). We need its action on the involutions in \(C_{\Delta_v}(s)\) other than \(s\). This latter centralizer is dihedral of order \(md\), with cyclic rotations \(R\) of order \(md/2\). These assertions use the two eigenlines of a lift of \(s\), and the simultaneous sign correction on the two lifts of a simple involution, as in Part III. More explicitly a projective centralizer preserves the two lines as an unordered pair. Its preserving torus has order \(md\) in the linear projective group and \(md/2\) in the inner group. An interchange from the inner group comes from an inverting root. The only rotation of order two is \(s\).

Choose a generator \(b\) of \(T_1\). There is a member of \(J\) inverting it. Namely take a product of two elements of order four interchanging the eigenlines of the roots in the two factors. Their simultaneous inversion fixes \(v\). Since the outer automorphism group of \(\Delta_v\) is abelian, the square of \(\gamma=\varphi(b)\) belongs to the inner group. It has order \(md/2\) by (2). When \(md>4\) it must therefore be a generator of \(R\), since all elements outside \(R\) have order two. Conjugation by \(\gamma\) fixes this generator and sends any given reflection \(r\) to
\[
                    (\gamma^2)^k r,\qquad
                    2k\equiv\pm2\pmod{md/2}.
\]
The congruence is obtained by conjugating twice, using the inversion of \(\gamma^2\) by \(r\). Thus \(k\) is prime to \(d\), and is odd if \(m\ge8\). In this range the cyclic action is transitive on the full reflection set.

When \(m=4\), the field degree \(f\) is odd, since an odd square is one modulo eight. The order-four image of \(\alpha\) is therefore linear projective and belongs to the preserving torus of order \(4d\). It is a nonsquare in that torus. Conjugation by it interchanges the two classes of inner reflections. Explicitly, with a generator \(\delta\) of the full preserving torus, the rotations in \(R\) are the powers of \(\delta^2\). A given inner reflection times all these rotations gives every inner reflection. Conjugation by \(\delta^j\) adds \(\pm j\) to the rotation exponent in this parametrization. The order-four element has \(j\) odd, so interchanges the two parities. For \(d>1\), conjugation by \(\gamma^2\) is transitive within each parity, and for \(d=1\) each parity is a singleton. This proves transitivity in every case, with no assumption on field powers in (2).

## 4. The orbit and the odd field image

Let \(\widehat D_a\) denote the full preimage of \(D_a\) in \(H_a\). We claim that \(\widehat D_a\) is transitive on \((H_a\cap\mathcal Z)-\{a\}\). Take two crossing partners \(x,x'\) of \(a\), and choose a five as in §1 for each pair. In the respective lifted fours choose one involution. After conjugating the second configuration by \(\widehat D_a\), these involutions can be made equal to the same \(v\). Indeed they are both over the one class of \(D_a-\langle a\rangle\) involutions, and conjugacy of involutions in a single odd fiber completes the adjustment.

The two configurations give the same \(\Delta_v\) by uniqueness. In \(X_v\) we have
\[
                  a=v s,\qquad x=v r,\qquad x'=v r'
\]
with \(r,r'\) reflections in \(C_{\Delta_v}(s)\), by §1. By §3 choose \(b\in T_1\) taking \(r\) to \(r'\), using the first configuration to define (1). Lift \(b\) in \(C_G(a,v)\). This is a member of \(\widehat D_a\), and takes \(x\) to \(x'\) modulo \(O_v\). In \(C_G(a,v)\) these involutions are now conjugate by \(C_{O_v}(a)\) by the odd kernel test. That subgroup too is in \(\widehat D_a\), by (1). This proves the claim.

Use \(x\) to identify the two simple coordinates at \(a\). The action of \(X_a\) on the two factors, modulo the individual inner groups, gives a homomorphism
\[
       X_a\longrightarrow
       (\mathcal A\times\mathcal A)\rtimes\langle\mathrm{swap}\rangle,
       \qquad \mathcal A=\operatorname{Out}({\rm PSL}_2(q))
                        \cong C_2\times C_f .
\]
Its kernel is \(D_a\) by 25, §2. The image of \(x\) is the pure interchange. By the transitivity just proved all its conjugates under \(H_a\) have the same image. Therefore that interchange is central in the image. This means the two outer coordinates always agree. Write \(\kappa_a:H_a\to\mathcal A\) for their common value. It is a homomorphism, and
\[
                   X_a/D_a\cong \langle\mathrm{swap}\rangle
                                            \times B,\qquad
                     B=\kappa_a(H_a).                            \tag{3}
\]
The labeling is intrinsic. A different crossing partner changes the identification of factors only by inner coordinates by transitivity. Simultaneous change of coordinates conjugates in the abelian group \(\mathcal A\). Thus the maps at all centers can be transported by conjugation.

For every crossing \(a,x\), the maps \(\kappa_a,\kappa_x\) agree on \(H_a\cap H_x\). In fact their common value is read on the simple diagonal in the common quotient, as an outer automorphism of that simple group. At \(a\) an element preserving the two factors acts on the diagonal as its action on the first coordinate by the full projection. A swapping element can first be multiplied by \(x\), which centralizes the diagonal and has trivial \(\kappa_a\). The same reading at \(x\) agrees since the two diagonals are identified up to isomorphism, and the outer group is abelian.

It follows that \(B\) has odd order. Otherwise choose a nonzero homomorphism from \(B\) to \(\mathbf F_2\), using the same choice at all centers, and compose with each \(\kappa_a\). Here is the transfer argument. By CommonCentre, §6, \(H_a\) has odd index, and a Sylow two-subgroup of \(G\) has a center from \(\mathcal Z\) in its group-theoretic center. For a 2-element \(g\) take a Sylow two-subgroup \(P\) of \(C_G(g)\) and enlarge it to a Sylow two-subgroup \(S\) of \(G\). A member \(a_0\) of \(\mathcal Z\cap Z(S)\) centralizes \(g\) since \(g\in P\), hence belongs to \(P\) by maximality. Each center commuting with \(g\) is conjugate under \(C_G(g)\) into \(P\), where it commutes with \(a_0\). Thus all the transported characters have equal value at \(g\) whenever defined. For \(g\in H_a\) of 2-power order, each coset cycle in transfer from \(H_a\) to \(G\) contributes its length times this value, by applying equality to the corresponding power. The sum is the original value because the index is odd. This contradicts perfectness of \(G\) since the homomorphism on \(H_a\) is nonzero on some 2-element.

Consequently \(B\) is a simultaneous cyclic **odd field group**, possibly trivial. In particular
\[
                  [X_a:D_a]=2|B|,\quad |B|\mid f,\qquad
                                   |G|_2=4m^2 .                     \tag{4}
\]

## 5. The involution classes and connectivity

Every involution of \(G\) is either a center or the product of two commuting distinct centers. Indeed take it into \(H_a\) by the Sylow assertion. In the quotient \(X_a\) a preserving involution is in \(D_a\) by (3)–(4), so is \(a\) or is conjugate to a noncentral member of a four as in §1. For a swapping involution the odd field image is again trivial. The automorphisms from one simple coordinate to the other are inverse and inner under the identification by \(x\). Conjugation by a member of the first factor adjusts them to the pure interchange. The kernel of the factor action is \(\langle a\rangle\), so the possibilities after conjugacy are \(x,ax\). This proves the assertion by lifting through the odd kernel. There are exactly two involution classes, since the noncentral involutions of \(D_a\) form one class there, and §1 puts every crossing product in such a class at one of the remaining centers.

Consider the graph of centers with edges given by commuting distinct pairs. For every involution \(v\), all centers in \(H_v\) are in one connected component. This is immediate for \(v\) a center. Otherwise use a five through \(v\) as in §1. Write \(\mathcal U_v\) for all involutions in \(H_v\) whose image in \(X_v\) belongs to \(v\Delta_v-\{v\}\). All are centers, and they form one \(H_v\)-class since \(\Delta_v\) has one involution class and the kernel is odd.

All of \(\mathcal U_v\) lies in the same connected component. To check this, choose an endpoint \(i\) in \(v=ij\). For every involution \(s\in\Delta_v\), the coset over \(v s\) has a representative centralized by \(i\), by odd fibers. Such a representative may be chosen an involution by taking its 2-part. Thus there is a representative in the component of \(i\). Moreover the odd group \(O_v\) preserves this component. Indeed the three other centers in the chosen five all belong to it and act on \(O_v\) as the three involutions of a four, since \(v\) is central in \(H_v\). More explicitly their products with \(v\) constitute an actual four in the lifted elementary abelian subgroup, and have the same centralizers in \(O_v\). By coprime four generation these three centralizers generate \(O_v\), and each preserves the component since it fixes one of its vertices. Now all involutions over each \(v s\) are conjugate by \(O_v\), proving the assertion.

Any center \(h\) in \(H_v\) fixes some involution \(s\in\Delta_v\) by parity, since \(\Delta_v\) is normal and the number of its involutions is odd. Lift \(v s\) through \(h\) in the same manner. This gives a member of \(\mathcal U_v\) commuting with \(h\), proving the claim for every center in \(H_v\).

Finally suppose a connected component through \(a\) is proper and put \(M\) equal to its setwise stabilizer. This is a proper subgroup by transitivity of \(G\) on the centers. It contains \(H_a\), hence a Sylow two-subgroup of \(G\) centralized by \(a\). Every involution of \(M\) centralizes some vertex in this component by Sylow conjugacy inside \(M\). Thus an involution in \(M\cap M^g\) would centralize centers from the component and from its translate. The preceding claim forces those components to coincide. This proves \(M\) strongly embedded, impossible by Part II, e12:strong, since \(M\) contains the nonsoluble \(H_a\). The graph is connected.

## 6. The resulting input for recognition

[Ovoid, §§5–7](../lifting/Ovoid.md) now applies. In (3)–(4) we have \(X_a=H_a\), and every noncenter \(v\) has cyclic odd core \(O_v\) of order dividing \(d\). We have consequently proved
\[
 H_a\supset D_a={\rm SL}_2(q)*{\rm SL}_2(q),\quad
 C_G(D_a)=\langle a\rangle,\quad
 H_a/D_a=\langle x D_a\rangle\times B,
\]
with \(x\) an interchanging involution and \(B\) as in (4). The two ends of every crossing have equal simple diagonals inside the actual group by 17-pair, §3, or by the common quotient with both center kernels trivial. The argument has used no transitivity or graph connectivity on centers from Ovoid. The five-point action and fixed-group kernels of its early sections supply the first input. Only after the separate proof of connectivity do we use its completion argument.

All field actions here can be read by the finite automorphism description of Part III. Conjugation, the choices of fours, product representatives and the character of order two are bounded table tests. The commuting component is obtained with paths of length less than the number of vertices. No bound on the number of possible fields has been used.
