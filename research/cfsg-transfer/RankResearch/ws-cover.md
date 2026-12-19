# Two local layers for a wreathed Sylow subgroup

We use the wreathed case of [fusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md) and the quotient identified in [the common centralizer argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md) from the simple dihedral and four-group identifications. The group \(G\) is nonabelian simple. Write
\[
 S=B\rtimes\langle t\rangle,\quad B=C_m\times C_m,\quad
 m=2^a\ge4,\quad d\text{ a generator of }Z(S),\quad z=d^{m/2},
 \qquad E=\Omega_1(B)=\langle z,y\rangle ,
\]
where \(t\) exchanges the two cyclic factors and \(y\) is one of the other two involutions of \(B\). For each involution \(i\), write \(H_i=C_G(i)\), \(O_i=O_{2'}(H_i)\) and \(\pi_i:H_i\longrightarrow H_i/O_i\). With \(q\ge3\) an odd prime power, choose \(\delta\in\{1,-1\}\) so that \(h=\delta q\equiv1\bmod4\), and put \(k=(q-\delta)/m\) with \(m=(q-\delta)_2\). The quotient is
\[
 H_i/O_i=Y_i\rtimes\Gamma,\qquad
 Y_i=J/C_k,\qquad L_i\cong {\rm SL}_2(q)\ \triangleleft\ Y_i,
\]
where \(J={\rm GL}_2(q)\) for \(\delta=1\) and the full isometry group \({\rm GU}_2(q)\) for \(\delta=-1\). The subgroup \(C_k\) consists of the odd scalars, \(L_i\) is the image of the determinant-one subgroup and \(\Gamma\) is cyclic of odd order acting by field automorphisms in rational projective coordinates. These data and the notation for the signed local characters are those of [the wreathed local calculation](w-local.md).

Say that \(M\le G\) **covers the layer at \(i\)** when \(i\in M\) and \(\pi_i(C_M(i))\ge L_i\). This terminology includes the solvable group at \(q=3\). We require no section of \(\pi_i\) on \(L_i\).

**Theorem.** Suppose \(M<G\) contains two distinct commuting involutions and covers the layers at both. Under the two inputs below,
\[
                            O_{2'}(M)=1.                     \tag{1}
\]
In particular a normalizer of a nontrivial subgroup of odd order cannot do this.

The induction input is identification of one smaller simple wreathed section, of order at most \(|G|/2\), as \({\rm PSL}_3(u)\) for odd \(u\equiv1\bmod4\) or \({\rm PSU}_3(u)\) for odd \(u\equiv-1\bmod4\). The character input from [the degree calculation](wc-degrees.md) and the wreathed even-column calculation is the following, for \(G\) and for the smaller section. Write \(b_0,c_j\) for the signed irreducibles of [the Gram calculation](w-gram.md), with \(j\) odd modulo \(m\).

* Their signed degrees are \(h^3,h^3-1\), respectively. The virtual character \(1-b_0+c_j\) vanishes on odd-order elements.
* On an element of involution power \(z\) in \(H_z\) with image in \(Y_z\), the two values are the corresponding signed local \(B_0,C_j\) at its image. This assertion is needed only on the indicated inverse image, even when \(\Gamma\ne1\).

The vanishing also follows directly by applying the selected extension and induction to \(\Delta_{0j}\) in [the Fourier calculation](w-fourier.md), using the unreflected configuration. The theorem uses neither centralization of the odd core by a lift of \(L_i\) nor the elimination of the field factor in \(H_i/O_i\).

## 1. Recovering a full base from two layers

All involutions are conjugate. In \(Y_i\), a noncentral involution lifts to an involution of the plane group, since the scalar kernel has odd order. Its eigenspaces are distinct lines of opposite signs, orthogonal and nondegenerate in the unitary case. Such involutions form one class. In \(H_i\) two involutions with the same image are conjugate by the odd kernel, by Sylow conjugacy in the preimage of their common subgroup of order two. The central involution of \(Y_i\) lifts uniquely to \(i\), since \(iO_i\) is a coset with \(i\) central. This proves transitivity on ordered commuting pairs, so we can take the two letters as \(z,y\). In particular the pair can always be placed in \(E\) in the full base.

Put \(C=C_G(E)\). We first need a fact valid without any covering hypothesis. For \(i\in E^\#\) and \(j\ne i\) in \(E^\#\), the map \(C\to C_{H_i/O_i}(\pi_i(j))\) is onto. Given a lift of a centralizing element, correct the conjugate of \(j\) by an element of \(O_i\) using the preceding conjugacy of involution lifts. The kernel is \(A_i=C_{O_i}(E)\). The intersection of this image with \(Y_i\) is the diagonal torus
\[
       U_i\cong (C_{mk}\times C_{mk})/C_k,\qquad
       (U_i)_2\cong C_m^2,\qquad (U_i)_{2'}\cong C_k .
\]
Indeed a matrix centralizing the involution modulo scalars of odd order actually centralizes the unique involution lift. Its centralizer preserves the two eigenlines. The field quotient has odd order, so \(B\) is Sylow in \(C\) and maps isomorphically onto \((U_i)_2\) for every \(i\).

The full image has a normal odd complement to \((U_i)_2\). To see this without choosing a simultaneous field basis, the latter is characteristic in the abelian normal torus and the action on it by the full image has odd order. It fixes all elements of order dividing two since the preimage \(C\) centralizes \(E\). The kernel of reduction of \({\rm GL}_2(\mathbf Z/m)\) modulo two is a 2-group by counting its matrices, so the action is trivial. Transfer to this central Sylow subgroup gives a normal odd complement. Consequently
\[
       C=K\rtimes B,\qquad K=O_{2'}(C),\qquad
       A_i\le K,\quad [K,B]\le A_i,\quad |K:A_i|=k|\Gamma| .
                                                               \tag{2}
\]
For the order in (2), the centralizer projects onto the field quotient since \(Y_i\) is transitive on noncentral involutions. The normal odd complement contains \(A_i\), and its quotient by \(A_i\) has the stated order. In particular \(C/K\) is canonically identified with the base \(B\) by projection. No assertion that \(K\) centralizes \(B\) is needed here.

If \(M\) covers the layer at \(i\), any member of \(C_{L_i}(\pi_i(j))\) lifts to \(C_M(i)\). The correction to centralize \(j\) can now be made inside \(M\cap O_i\), again by conjugacy of involution lifts. Thus \(C_M(E)\) maps onto a subgroup containing the 2-part of the determinant-one diagonal torus. This is a cyclic group of order \(m\) with unique involution \(\pi_i(i)\), given in coordinates by the pairs \((s,s^{-1})\) for \(s\) a 2-power root of unity. Its preimage in \(C/K=B\) is the corresponding order-\(m\) cyclic subgroup with involution \(i\). Two such subgroups for distinct \(i\) meet trivially and have product of order \(m^2\). Hence \(C_M(E)\) projects onto \(B\). By conjugating \(M\) in \(C\) we can and do take \(B\le M\).

For each covered \(i\), the image of \(C_M(i)\) now contains \(Y_i\). The determinant modulo its odd part maps \(B\) onto \(Y_i/L_i\cong C_m\). This follows either from the two coordinates or from its order and the determinant-one intersection just computed. In \(Y_i\) an eigenline swap carries \(\pi_i(j)\) to \(\pi_i(ij)\). Lift it in \(C_M(i)\) and correct over \(M\cap O_i\) as before. This gives a member of \(N_M(E)\) inducing the transposition fixing \(i\). The two transpositions generate the full symmetric group. By adjusting in \(C_M(E)\) they can also be made to normalize \(B\), since \(B\) is Sylow in \(C_M(E)\). Taking the 2-part of each adjusted member preserves its transposition.

Write \(D\) for the subgroup of \(M\) generated by all its 2-elements. We have \(D\triangleleft M\). It contains \(B\) and the two adjusted 2-elements. The action of \(N_D(B)\) on \(B\) is the full \(S_3\) by the wreathed fusion calculation. Also \(D\) contains a full Sylow subgroup of \(G\), since adjoining one of those 2-elements to \(B\) gives a 2-group properly containing a subgroup of half the global Sylow order. In particular \(C_D(z)\) contains such a Sylow using the transposition fixing \(z\).

For \(i=z,y\) the image of \(C_D(i)\) contains \(Y_i\). Every 2-element in the image of \(C_M(i)\) has a 2-element lift there, and \(Y_i\) is generated by its 2-elements. Here a verification valid also at \(q=3\) is useful. In rational projective coordinates the involution represented by \({\rm diag}(-1,1)\) has a 2-element lift to \(Y_i\), since the projective kernel is a 2-group. It inverts the upper unipotent subgroup of \(L_i\), by the action on the parameters and the uniqueness of odd-order lifts modulo the central 2-group. Commuting it with that subgroup generates the latter by odd order. The normal closure thus contains both opposite translation groups, generating \(L_i\), and the Sylow image supplies the full determinant quotient. This argument does not assume perfection at \(q=3\).

## 2. Simplicity and comparison of the two local quotients

All involutions of \(D\) are conjugate there. In a Sylow subgroup of \(D\) contained in \(C_D(z)\), the involutions other than \(z\) form a single class under \(C_D(z)\) by the plane calculation and lifting over its odd kernel. The transpositions already obtained in \(D\) fuse \(z\) to one of them.

Set \(R=O_{2'}(D)\) and \(Q=D/R\). A nontrivial normal subgroup of \(Q\) has even order by the defining maximality of the odd core. Its intersection with a Sylow subgroup is a nontrivial normal subgroup of that Sylow subgroup, so contains its unique central involution. It follows that it contains all involutions of \(Q\), since every involution of \(Q\) lifts to an involution of \(D\). For clarity, containing the involutions alone in a wreathed Sylow need not give its whole base. Here is the extra argument. Use a Sylow subgroup containing \(B\) in \(D\), identified with its image in \(Q\). Its outside involution acts on \(B\) by the interchange of the two cyclic coordinates, using a conjugation taking this Sylow into \(S\) and the characteristic base. For the latter observation the base is the only abelian subgroup of order \(m^2\), since the centralizer of any element outside has order \(2m<m^2\). Commuting this involution with \(B\) puts the full antidiagonal of order \(m\) in the normal subgroup. Its involution is the central involution of the Sylow. The \(S_3\)-action of \(N_D(B)\) takes it to another cyclic group of order \(m\) with a different involution. Their product gives all of \(B\), hence the normal subgroup contains a Sylow subgroup. Since \(Q\) is generated by its 2-elements it is simple, and its nonabelian Sylow precludes an abelian group.

The map \(C_D(z)\to C_Q(\bar z)\) is onto by conjugacy of the involution lifts over \(R\). We have
\[
       C_Q(\bar z)/O_{2'}(C_Q(\bar z))\ \cong\
       C_D(z)/(D\cap O_z)\ =\ Y_z\rtimes\Gamma',
       \qquad \Gamma'\le\Gamma,                                \tag{3}
\]
where the equality uses \(\pi_z\) to identify the quotient with its image. Indeed the right side has trivial odd core. Modulo its central scalar 2-subgroup it is projective semilinear containing the full projective linear group. For \(q\ge5\) a normal odd subgroup centralizes the normal simple \({\rm PSL}_2(q)\), by taking the commutator in their intersection. A permutation commuting with this projective simple group fixes each point by the unique fixed point of its stabilizer. For \(q=3\) the projective quotient is \(S_4\), with trivial odd core. It follows that \(D\cap O_z\) is the whole odd core of \(C_D(z)\), containing \(C_R(z)\), and the odd kernel of the map onto \(C_Q(\bar z)\) leaves the same odd-core quotient. This proves (3).

Apply the induction input to \(Q\). Its Sylow shape is the given wreathed shape and \(|Q|\le |M|\le|G|/2\). In either model a projective involution has a unique involution lift to the special group, since the kernel consists of scalars of order dividing three. The eigenspaces of signs \(-1,1\) have respective dimensions two and one and are orthogonal nondegenerate summands for the unitary sign. The centralizer in the special group is the full plane group with the determinant inverted on the last line. The projective centralizer is its quotient by scalars of order dividing three. Its odd core is precisely its odd scalar subgroup by projecting to \({\rm PGL}_2(u)\) and using triviality of the odd core there. The unitary projective identification and the determinant-one identification follow by using a trace-zero multiple of the alternating form as in [the model calculations, §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-models.md). Those two arguments use odd characteristic only. Thus its odd-core quotient is \(Y(u)\), the same construction with \(q\) replaced by \(u\).

For \(q\ge5\) the perfect residual on the right of (3) is \({\rm SL}_2(q)\), since the quotient by this subgroup is solvable and opposite shears generate the perfect subgroup. At \(q=3\) the group is solvable. The same assertions hold for \(Y(u)\). Therefore either \(u=q=3\), or
\[
                         u(u^2-1)=q(q^2-1)
\]
and \(u=q\) by strict monotonicity. The sign is determined by the congruence modulo four. Comparing the full orders in (3) gives \(\Gamma'=1\). This does not yet eliminate \(\Gamma\) itself.

## 3. Restriction of one character

Use (3) to identify the local quotient for \(Q\) with the very same \(Y_z\) used for \(G\). Choose the same torus coordinates and root choices for its local characters. In particular the signed rows \(B_0\) and \(C_j\) match exactly. The \(C_j\) depend on the exponent on the cyclic torus of 2-order \(2m\), up to the swap and with trivial odd-part character. They need no choice of labels on the repeated Fourier orbits of the base. Label the global signed rows in \(Q\) by a prime and inflate them to \(D\). For any \(s\in D\) of even order, conjugate its involution power to \(z\) in \(D\). The image in \(Q\) has involution power \(\bar z\) since \(R\) is odd. The images of the resulting element under the two projections to \(Y_z\) coincide by (3). The even-column input gives
\[
                    b_0(s)=b'_0(s),\qquad c_j(s)=c'_j(s).        \tag{4}
\]
One must conjugate the involution power first. Evaluating directly on a noncentral involution of \(H_z\) by the local formula at \(z\) would generally give the wrong answer.

Fix one \(j\). The virtual character \(F=1_D-b'_0+c'_j\) vanishes at every odd-order element of \(D\) since it is inflated from such a virtual character in \(Q\). Pairing (4) with \(F\) gives
\[
       [b_0|_D,F]=-1,\qquad [c_j|_D,F]=1 .                         \tag{5}
\]
These are signed scalar products of ordinary virtual characters.

If \(h>0\), all four signed characters are positive irreducibles, and the only negative coefficient in \(F\) is at \(b'_0\). The first equality of (5) forces \(b'_0\) to occur in the restriction of \(b_0\). Equality of degrees \(h^3\) forces equality of the two characters. If \(h<0\), all four signed characters are negatives of irreducibles. Now \(F\) has its only negative coefficient at the ordinary irreducible \(-c'_j\). The second equality gives \([(-c_j)|_D,F]=-1\), forcing this constituent. Equality of the degrees \(1-h^3\) again leaves nothing else. These arguments also allow \(h=-3\).

Thus an ordinary irreducible of \(G\) of degree greater than one restricts irreducibly to \(D\) through \(Q\). Its kernel in \(G\) is trivial by simplicity, so \(R=1\). The normal subgroups \(D\) and \(O_{2'}(M)\) of \(M\) now commute, since their intersection is contained in \(R\). The latter acts by scalars by irreducibility on \(D\). Faithfulness places it in \(Z(G)=1\), proving (1).

## Scope and finite choices

The only invocation of smaller wreathed recognition is the actual simple quotient \(D/R\) of the proper subgroup specified above. The common local calculation uses the earlier dihedral recognition at smaller order. The signed degree and even-row inputs must be proved independently of (1). No parity conclusion about an odd core is inferred from an abstract catalogue membership witness. All subgroups, lifts, Sylow choices and correction elements in the argument are finite searches on the original group table or a section represented by preimages. The character calculations use the common ordinary list and restriction rules of Volume I, Chapter 3, with the two orders dividing \(|G|\). Descending on the order of a section and recording these choices permits the finite induction used there.
