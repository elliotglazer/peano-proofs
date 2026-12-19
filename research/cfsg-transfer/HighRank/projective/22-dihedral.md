# A direct exclusion for the larger dihedral Sylow subgroup

**Theorem.** Let \(G\) be finite nonabelian simple, \(t\) an involution, \(H=C_G(t)\), \(O=O_{2'}(H)\). Suppose \(H/O\) has a normal subgroup of odd index of the form
\[
               \langle\bar t\rangle\times L,\qquad
               L\simeq{\rm PSL}_2(q),\quad q\equiv\pm1\bmod8,\quad
               q\ge7 .
\]
This is impossible. In particular an actual normal \(L\) of this type, with \(|C_H(L)|_2=2\) and odd image of \(H\) in \({\rm Out}(L)\), is excluded. In the latter setting \(C_H(L)=\langle t\rangle\times O\) by the central Sylow complement theorem and normality, and the image of \(\langle t\rangle L\) is the indicated normal subgroup.

The comparison is [V. D. Mazurov, *On centralizers of involutions in simple groups*, §2, pp. 542–546](https://www.mathnet.ru/eng/sm3474). We use the idea of a normal four in a Sylow group, and give an argument from the elementary-eight ascent of [01 §1](01-eight.md) and fusion. The two cases below avoid a classification of groups by the derived subgroup or normal elementary abelian subgroups of their Sylow two-subgroups.

## 1. Two types of involution

Write \(\mathcal T=t^G\). A Sylow two-subgroup \(S\) of \(H\) maps isomorphically to a Sylow subgroup of the normal product in the hypothesis. Thus
\[
     S=\langle t\rangle\times D,\qquad
     D=\langle r,s\mid r^m=s^2=1,\ r^s=r^{-1}\rangle,\quad
     m\ge4\text{ a power of two},\qquad z=r^{m/2}.
                                                               \tag{1}
\]
Here \(D\) is the preimage in \(S\) of its intersection, after projection, with \(L\). For this dihedral calculation the split and nonsplit tori of the projective group have orders \((q-1)/2,(q+1)/2\). The even one has two-part \(m\), and its inverting reflection supplies the full Sylow order \(2m\). This follows by diagonal matrices in the split case and norm-one multiplication with a norm-minus-one multiple of field conjugation in the nonsplit case.

Every involution of \(D\) is a square in \(G\). In fact they are all conjugate in \(H\) to \(z\) by the projective involution class and odd kernel lifting. The latter lifting follows by applying Sylow conjugacy in the preimage of a cyclic subgroup of order two. The element \(z\) is already a square in \(D\). On the other hand \(t\) is not a square in \(G\), since a square root would belong to \(H\) and be conjugate into \(S\). By [III.1, isolated involutions](../../RankTwo/01-isolation.tex#L795) some other element of \(\mathcal T\) centralizes \(t\). Conjugating into \(S\) and using the preceding conjugacy in \(H\), all involutions of \(tD\) belong to \(\mathcal T\). Thus the classification inside \(H\) is exact. Each involution there is either a square or belongs to \(\mathcal T\). In particular, at every \(a\in\mathcal T\) we have
\[
 \begin{array}{ll}
 b\in\mathcal T-\{a\},\ [a,b]=1 &\Longrightarrow ab\text{ is a square},\\
 b\text{ a square involution},\ [a,b]=1 &\Longrightarrow ab\in\mathcal T .
 \end{array}                                                     \tag{2}
\]
These follow by taking the commuting pair into a Sylow subgroup of \(C_G(a)\). The first rule concerns distinct elements.

The subgroup \(S\) cannot be Sylow in \(G\). Otherwise the fusion \(t\sim tz\) of central elements of \(S\) would be realized by \(N_G(S)\), by Sylow conjugacy in the target centralizer. This normalizer fixes \(z\), the unique involution in \(S'\). On \(Z(S)=\langle t,z\rangle\) its action has odd order since \(S\) is Sylow. An odd action fixing \(z\) must be trivial, a contradiction.

For later use, if a four \(V\) of square involutions centralizes \(a\in\mathcal T\), then
\[
 \begin{gathered}
       |C_{C_G(a)}(V)|_2=8,\qquad
       |N_{C_G(a)}(V)|_2=16,\qquad
       {\rm Aut}_{C_G(a)}(V)={\rm GL}_2(2).                       \tag{3}
 \end{gathered}
\]
Indeed in the displayed odd-index product at \(a\) the image of \(V\) lies in the projective factor. Its centralizer in that factor is itself. To see this, take one involution as the central half-turn of its dihedral projective centralizer. Centralizing a second, which is a reflection, leaves just the given four. A square root of the first involution in the rotation group interchanges the two reflections of the four. A three-cycle is obtained as follows. Lift two generators to determinant-one matrices \(i,j\) with \(i^2=j^2=-I,\ ij=-ji\). They anticommute since otherwise both would belong to the cyclic determinant-one torus of the first. The matrix
\[
                         (I+i+j+ij)/2
\]
has determinant one and cycles the three projective axes, by multiplying with the quaternion relations. For the determinant, its adjugate is \((I-i-j-ij)/2\), as \(i,j,ij\) all have trace zero. Thus the indicated normalizer acts as the full symmetric group. Passing from the normal product to an odd-index overgroup cannot enlarge the two-parts of the centralizer and normalizer. The lifts of normalizing elements can be corrected by \(O_{2'}(C_G(a))\) to normalize \(V\) by Sylow conjugacy over its image. Lifts inducing the identity then centralize \(V\) by injectivity. This proves (3). In particular in a Sylow subgroup of this normalizer containing \(\langle a\rangle V\) one can choose an involution inducing a transposition and projecting into the projective factor. Indeed its two-part there is the dihedral eight extending the four, with an inverting reflection outside the four. Such an involution is a square by the preceding fusion calculation.

## 2. A normal four and the case that it contains a conjugate of \(t\)

Let \(T\) be Sylow at two in \(G\). It contains an elementary abelian eight by (1), and it has a normal four \(V\). For a proof, choose a maximal normal abelian subgroup \(A\) of \(T\). It contains its centralizer, since otherwise \(C_T(A)/A\) would give a central subgroup of order two of \(T/A\), lifting to a larger normal abelian subgroup. If \(A\) is noncyclic use a \(T\)-invariant plane in \(A[2]\), found by taking fixed lines successively. Otherwise write \(|A|=l\). The eight has image containing a four in \({\rm Aut}(A)\), hence \(l\ge8\) and that image contains the action \(1+l/2\), by the four solutions of \(x^2=1\bmod l\). Choose an involution \(b\) of the eight inducing it. Every \(T\)-conjugate of \(b\) has the form \(bc\), \(c\in A\), by abelianness of \({\rm Aut}(A)\). Since \((bc)^2=c^{2+l/2}\), necessarily \(c^2=1\). This gives the normal four \(\langle b,A[2]\rangle\).

Suppose first \(V\cap\mathcal T\ne\varnothing\), and choose \(t\) from that intersection by conjugacy. Its centralizer in \(T\) has index at most two. By §1 its index is two and the centralizer is already a Sylow subgroup \(S\) of \(H\). Thus \(S\triangleleft T,\ [T:S]=2\). Its subgroup \(D\) in (1) is normal in \(T\), being generated by all the involutions of \(S\) which are squares in \(G\). Every member of \(T-S\) interchanges \(t,tz\), since it normalizes \(Z(S)\) and fixes \(z\).

We will use transfer in the following form. For every index-two subgroup \(J\) of \(T\), some member of \(\mathcal T\) lies in \(J\). Otherwise transferring \(T\to T/J\) to \(G\) at \(t\) gives the nontrivial element, since the number of fixed cosets is odd and every cycle of length two contributes the identity. This contradicts perfectness. If \(T/D\) were cyclic of order four, all involutions would lie in \(S\) and all conjugates of \(t\) there would have the single image \(tD\). Transfer to this cyclic quotient gives the same contradiction. Thus \(T/D\) is a four. For any \(y\in T-S\), transfer to the quotients with kernels \(\langle y,D\rangle,\langle yt,D\rangle\) requires
\[
                \mathcal T\cap yD\ne\varnothing,\qquad
                \mathcal T\cap ytD\ne\varnothing                 \tag{4}
\]
since \(D\) has no involution of this type.

We give the calculation for these two cosets. Conjugation by \(y\) on \(D\) has the form
\[
        r^y=r^a,\qquad s^y=sr^e,\qquad y^2=r^b .
\]
Indeed the rotation group is characteristic in \(D\); and \(y^2\in D\) cannot be a reflection since that would give \(a^2=-1\bmod m\). Thus \(a^2=1\bmod m\). After multiplying \(y\) by \(s\) if necessary we may take \(a=1\) or \(a=1+m/2\), using just \(a=1\) for \(m=4\). Commuting with its own square and applying its action twice to \(s\) give
\[
         (a-1)b=0,\qquad e(1+a)=2b\pmod m .                     \tag{5}
\]
If \(e\) is odd then \(b\) is odd by (5), so \(a=1\). Adjust \(y\) by a rotation to take \(e=1\); its square exponent \(b\) is then \(1\bmod m/2\). Multiplication by \(t\) toggles the square by \(z\) without changing the action on \(D\), so take \(y^2=r\). Here \(s\) inverts \(y\) and \(y\) centralizes \(r\). No member of \(ytD\) is an involution. Indeed \((yt r^j)^2=z r^{1+2j}\ne1\) and \((yt s r^j)^2=z\), contradicting (4).

If \(e\) is even, adjust by a rotation to make \(e=0\), and by \(t\) to make \(y^2=1\) using (5). Thus \(y\) centralizes \(s\). The rotations \(yr^j\) which are involutions are just \(y,yz\), since \((1+a,m)=2\). A reflection \(ysr^j\) is an involution just when \(y\) centralizes \(sr^j\). Therefore the first assertion in (4) forces \(y\in\mathcal T\), by (2) applied to the respective commuting square involution in \(D\). It then gives \(ys\in\mathcal T\) as well.

A reflection \(yt sr^j\) of order two commutes with \(y\), because \(y\) and \(t sr^j\) are involutions with involutory product. This cannot belong to \(\mathcal T\) by (2), since its product with \(y\) is \(t sr^j\in\mathcal T\). For a rotation \(yt r^j\) of order two we have \(r^{(1+a)j}=z\). Therefore \(j=m/4\bmod m/2\), \(r^{2j}=z\), and \(y\) centralizes \(r^j\). In the second possibility for \(a\) this uses \(m\ge8\), so \(j\) is even. It follows that \(yt r^j\) commutes with \(ys\), their product being an involution of \(tD\). This again precludes membership in \(\mathcal T\) by (2). The second assertion of (4) has now failed in all cases.

## 3. Ascent when the four misses the class

Now assume \(V\cap\mathcal T=\varnothing\). Since \([T:C_T(V)]\le2\), transfer as above gives a member of \(\mathcal T\) centralizing \(V\). Relabel it \(t\). All nonidentity elements of \(V\) are squares by §1. Put
\[
   N=N_G(V),\qquad N_0=\{h\in N:h\text{ acts evenly on }V^\#\}.
\]
By (3), \(N/N_0\) has order two. Also \(T\) is Sylow in \(N\), by its original choice. In \(N_0\) the centralizer of \(t\) has a Sylow subgroup
\[
                      E=\langle t\rangle V
\]
of order eight by (3), and its normalizer there induces an element of order three on \(E\).

We use only the ascent (2)–(3) of [01 §1](01-eight.md) through the construction of its last Sylow group. That argument uses just these two local conditions until it reaches the final transfer, which is **not** applied to \(N_0\). For clarity, start at \(E\), and at each stage take a Sylow two-subgroup in the normalizer of the current group. The Frattini quotient has dimension three with the image of \(t\) fixed by the indicated three-cycle. At a strict step the stabilizer of that image has order three and the orbit has size four, so the next quotient over the old group gives the four translations along the complementary plane. The preimage of that plane becomes the next Frattini subgroup since a square in the other coset would give a square root of a conjugate of \(t\). This is precisely the part of 01 preceding the appeal to perfectness.

Write \(A\) for the Sylow subgroup of \(N_0\) thus obtained, and \(\Phi=\Phi(A)\). We have \(|A|=|T|/2>8\), since \(|T|>|S|\ge16\). Every two-element of \(N_0\) centralizes \(V\). Thus \(V\le Z(A)\). The ascent gives
\[
    A/\Phi\simeq C_2^3,\qquad t^A=t\Phi,\qquad V\le\Phi ,
                                                               \tag{6}
\]
and an element \(y\in N_{N_0}(A)\cap C_G(t)\) inducing a transformation of order three on \(A/\Phi\). Here \(V\le\Phi\) follows already at the first strict step since \(V\) is the invariant complement at \(E\), and Frattini subgroups are increasing under two-group inclusions. As every element of \(t\Phi\) is an involution, \(t\) inverts \(\Phi\), which is abelian. Therefore \(\Phi[2]\le C_A(t)=E\), so
\[
                            \Phi[2]=V.                            \tag{7}
\]
Let \(B/\Phi\) be the invariant complementary plane of \(y\) in \(A/\Phi\).

There is no element of \(\mathcal T\) in \(B\). Suppose otherwise, with \(a\in\mathcal T\cap B\). Then \(a\notin\Phi\) by (7). Since \(V\le Z(A)\), (3) gives \(|C_A(a)|=8\). Thus \(a^A=a\Phi\) by counting, and \(a\) inverts \(\Phi\). The same holds for the other two cosets of \(\Phi\) in \(B-\Phi\), by the three-cycle. A product of two representatives of different cosets belongs to the third, so inversion on \(\Phi\) must be trivial. Now \(\Phi=V\). All nonidentity elements of \(B\) are involutions, and \(B\) has order sixteen. This contradicts \(|C_A(a)|=8\).

## 4. A transposition and the last transfer

The group \(N_N(A)\) maps onto the symmetric group on \(V^\#\) by adjusting with \(C_G(V)\), in which \(A\) is Sylow. The image of \(N_{N_0}(A)\) on \(A/\Phi\) is odd and divisible by three, and thus has order three or 21. Order 21 is impossible. It would give an order-seven element acting transitively on the nonzero vectors, taking the image of \(t\) into \(B/\Phi\) contrary to §3. Hence the image has order three and is generated by the action of \(y\).

This image identifies naturally with the order-three action on \(V\). Indeed an automorphism of \(A\) trivial on \(A/\Phi\) belongs to a two-group by the Frattini kernel lemma. Thus elements of \(N_{N_0}(A)\) in that kernel act trivially also on \(V\), as they act there with odd order. Now use surjectivity onto the alternating action on \(V^\#\). In particular a lift in \(N_N(A)\) of a transposition inverts the order-three action on \(A/\Phi\). It preserves the plane \(B/\Phi\) and the unique nonzero fixed vector \(t\Phi\). Its action on that plane is itself a transposition, since it inverts the order-three action and \({\rm GL}_2(2)\) has order six.

By \(t^A=t\Phi\) we may adjust such a lift by \(A\) to fix \(t\). In fact \(N_N(A)\cap C_G(t)\) maps onto the full action on \(V\) by this argument and the action of \(y\). Its kernel contains \(E\). A Sylow two-subgroup of this intersection containing \(E\) therefore has order sixteen by (3), so is Sylow also in \(N_{C_G(t)}(V)\). As at the end of §1 it contains a transposition lift \(d\) which is an involution and a square in \(G\). The subgroup \(A\langle d\rangle\) is a Sylow two-subgroup of \(G\), since its order is \(2|A|\). We have
\[
       B\triangleleft A\langle d\rangle,\qquad
       [A\langle d\rangle:B\langle d\rangle]=2 .
\]

Every involution in \(dB\) is conjugate to \(d\) by \(B\). To verify this, take the series of \(B\) beginning with \(B,\Phi\) and continuing with successive squares of the abelian group \(\Phi\) down to one. Every layer is a plane on which \(d\) induces a transposition. We proved this already for \(B/\Phi\). For \(\Phi\), the elementary subgroup (7) is irreducible under the three-cycle \(y\). Hence the two cyclic factors of \(\Phi\) have equal order, since unequal exponents give a characteristic line in \(V\) by taking the highest nontrivial power. Equivalently, in the successive square layers of \(\Phi\) the kernels of doubling are \(V\) while the groups are nontrivial. Indeed their intersections with \(V\) are nonzero and \(y\)-invariant. Thus each layer has order four, and the appropriate power map identifies each with \(V\) equivariantly.

On a plane with a transposition action the kernel and image of \(d-1\) coincide. If an involution has been put in \(dB_i\) at a step of the series, its difference from \(d\) in \(B_i/B_{i+1}\) is fixed by \(d\) since it squares to one. Conjugating by a member of \(B_i\) kills this difference. Iteration gives the claimed conjugacy, including the case \(\Phi=V\). Thus every involution in \(dB\) is a square. Together with §3 this says \(B\langle d\rangle\) misses \(\mathcal T\), contrary to the transfer test of §2 now applied in \(A\langle d\rangle\). This proves the theorem.

## 5. Dependencies and checks

The normal four in §2 is chosen before transporting any conjugate of \(t\). In §3 we do not require it to be normal in any Sylow group of \(C_G(t)\). This point prevents inferring that the dihedral group in (1) has order eight merely from the existence of the normal four. The new Sylow subgroup of §4 lies in \(N_G(V)\), which already contains a Sylow subgroup of \(G\). Neither the earlier choice of Sylow subgroup of \(C_G(t)\) nor the earlier choice of \(T\) needs to be retained.

All conjugacies over odd kernels are Sylow conjugacies over cyclic involutions or fours. The two odd-index assertions in (3) use intersections with the indicated normal product. The local calculation in (5) uses \(a^2=1\bmod m\) with \(m\ge4\); the two extra square roots of unity appear only at \(m\ge8\). The small value \(m=4\), including the field parameters seven and nine, is explicitly covered. All selection, transfer and extension steps are finite-table operations from Part I. The ascent and square series have length at most the input order, and the only unbounded matrices specific to the parameter here are the two-dimensional projective representatives over the given field. Neither the descent on fields of 06–19 nor a recognition result for Sylow groups of sectional rank four is required.


