# When noncentral involutions in the product are centers

Continue [17-pair](17-pair.md). The involutions of \(D_z\) outside \(\langle z\rangle\) form one \(D_z\)-class. Indeed they are the products of square roots of \(z\) of order four in the two factors, by taking the two-parts of two commuting representatives. These roots are conjugate within one factor. For the special linear groups use their characteristic polynomial. For the alternating covers use the double transpositions and conjugation to the opposite lift by another quaternion axis. Removing any central odd kernel does not affect the claim since an order-four element has a unique order-four lift.

Suppose this class lies in \(\mathcal Z\). Call this the **first case**. The [linear and unitary examples](18-models.md) show it is real. The symplectic example is outside it. We prove the following restrictions.
\[
 \begin{gathered}
   A_z/O(A_z)\simeq B_z/O(B_z)\simeq {\rm SL}_2(q),
       \qquad q\equiv3,5\bmod8,\\
   |C_z|_2=2,\qquad [H_z:D_z]_2=4 .
 \end{gathered}                                                     \tag{1}
\]
Here \(C_z=C_G(D_z)\) and \(D_z=A_z B_z\). The sign condition will distinguish the determinant quotient from the permutation quotient. We retain all odd field possibilities until they have been treated.

## 1. A four-dimensional space of centers

Choose a swapping pair \(z,x\) and its diagonal \(\Delta\) by 17-pair. Set \(E=\langle z,x\rangle\). For \(v=a a^x\in\Delta\), \(a^2=z\) with \(a\in A_z\), the involution \(v\) lies in \(D_z\) and also in \(D_x\) since the two diagonals agree. By hypothesis \(v\in\mathcal Z\). The pair \(z,v\) is a nonswapping crossing by reciprocity. The exchanges (1) of 17-pair at both ends generate the six permutations of the three letters. Since \(v\in D_z\) this gives \(z\in D_v\). The same argument gives \(x\in D_v\).

The involution \(zx\) is consequently in \(D_v\). It differs from \(v\), because \(zx\) swaps factors at \(z\) and \(v\) does not. Thus \(zx\in\mathcal Z\). The three members of \(E^\#\) are pairwise swapping since \(\sigma_z(xz)=\sigma_x(xz)=1\). Their common diagonal is \(\Delta\) by reciprocity and the equality of the actions of \(x,xz\) on \(A_z\).

Take a four-group \(W=\langle v,t\rangle\) in \(\Delta\), by mapping a quaternion eight in \(A_z\). The diagonal has odd center and centralizes \(E\), so \(W\cap E=1\). Every \(w\in W^\#\) belongs to \(D_e\) for \(e\in E^\#\), and every \(e\) belongs to \(D_w\) by the preceding argument. In particular
\[
                         U=E\times W,\qquad U^\#\subseteq\mathcal Z.
\]
For example \(ew\in D_e-\langle e\rangle\). On this space set \(b(u,h)=\sigma_u(h)\) for \(u\ne1\) and \(b(1,h)=0\). Reciprocity and vanishing on the diagonal give an alternating bilinear form. Indeed it is linear in the second variable by definition and symmetric, including the identity.

The restriction to \(W\) is nonzero. Choose lifts \(a,c\in A_z\) of the two quaternion axes giving \(v,t\), so \(a^2=c^2=z,\ [a,c]=z\). Conjugation by \(a\) fixes \(z,v\) and sends \(x\) to \(xzv\) and \(t\) to \(tz\). Since \(E,W\) are perpendicular and \(b(x,z)=1\), the equality \(b(x,t)=b(xzv,tz)\) forces \(b(v,t)=1\). Thus \(W^\#\) too consists of three pairwise swapping letters, and \(b\) is nondegenerate. In particular \(x\) swaps the factors at \(z\) and \(t\) swaps the factors at \(v\), while \(x\in D_v,\ t\in D_z\).

## 2. Attached involutions

Let \(z,v\) be the nonswapping pair of §1. If an involution \(u\) attached to the block of \(z\) centralizes \(v\), then
\[
                                  u=z .                            \tag{2}
\]
Indeed \(H_u\le H_z\) by attachment. If \(u\) swapped the factors at \(v\), their fixed diagonal would be centralized by \(z\). But \(z\in D_v\) is noncentral on both its factors, and the diagonal has full projections. Thus \(u\) fixes the factors at \(v\), and on each such factor \(F\)
\[
                         C_F(u)\le C_F(z).
\]
Here \(z\) induces conjugation by a root of \(v\) of order four. Its fixed group has cyclic Sylow two-subgroups. The action of \(u\) cannot be trivial. Field involutions and outer alternating actions are excluded by the fixed quaternion eight of [01-crossings, §2](01-crossings.md). In the linear case the outer diagonal action would have cyclic fixed group modulo the odd central kernel of order \(q+\epsilon\), inside one of order \(q-\epsilon\) with \(q\equiv\epsilon\bmod4\), impossible since their gcd is two. Fixed groups lift across the central odd kernel by odd fibers. It follows that \(u\) also induces an inner involution. Its fixed group has the same order as that of \(z\), by conjugacy of the root actions. The two fixed groups coincide. The two acting order-four roots are central in that fixed group, thus in the same cyclic Sylow two-subgroup and equal up to inversion. They give the same inner action. Hence \(uz\) centralizes both factors at \(v\). It also centralizes a factor at \(z\) by attachment of \(u\). Uniqueness of attachment forces \(uz=1\).

In particular \(C_z\) has unique involution \(z\), since its involutions centralize \(v\). It has no element \(c\) with \(c^2=z\). Otherwise \(ca\) for the root of §1 is an involution centralizing \(B_z\) and \(v=a a^x\), but different from \(z\) since it acts nontrivially on \(A_z\). This proves \(|C_z|_2=2\). Also \(C_z=O(C_z)\times\langle z\rangle\) by central Sylow transfer.

## 3. Exclusion of the larger quaternion groups

Let \(m=(q-\epsilon)_2\) in the special linear case and \(m=8\) in the alternating case. In either case the Sylow two-subgroup of one factor is quaternion of order \(2m\). We claim that \(m=4\).

Suppose \(m\ge8\). Choose \(R\) Sylow at two in \(C_G(z,v)\) containing \(U\). In \(R\cap D_z\) write \(T_{z,1}=R\cap A_z,\ T_{z,2}=R\cap B_z,\ T_z=T_{z,1}T_{z,2}\). The groups \(T_{z,i}\) are cyclic of order \(m\) by the fixed-group calculation for the inner action of \(v\). The intersections are Sylow since the factors are subnormal in \(H_z\) and we intersect their chains with \(C_G(z,v)\). The centralizer \(C_{D_z}(v)\) consists of the product of the two fixed groups and one further coset interchanging both signs. Indeed in each simple projection a member fixes the corresponding involution, so it sends its order-four lift to itself or its inverse. The two signs have to agree, and \(t\) supplies the inverting coset. Thus
\[
             R\cap D_z=T_z\rtimes\langle t\rangle
             \quad\text{with }t\text{ inverting }T_z .
\]
To justify inversion even in the alternating case, the two quaternion representatives for \(t\) invert the two roots for \(v\). Each representative lies with the corresponding cyclic group in a Sylow two-subgroup of the factor. Indeed \(t\) normalizes that cyclic group by the intersection definition and its action equals that of its coordinate. The resulting quaternion presentation gives inversion. Interchanging \(E\) and \(W\) gives \(R\cap D_v=T_v\rtimes\langle x\rangle\) with inversion as well. Equivalently, the two distinct noncentral commuting involutions \(z,x\) in \(D_v\) with \(zx\ne v\) project to distinct commuting involutions in each of its two simple coordinates. If one projection were equal, its lifted roots would commute. Then the roots in the other would commute too, so both pairs would be equal up to sign by the unique order-four subgroup of the cyclic fixed Sylow, contrary to \(zx\ne v\).

Take a generator \(d\) of \(T_{z,1}\). Since \(x\) swaps the two factors at \(z\), \(d^x\) generates \(T_{z,2}\). Consequently
\[
                          d^{-1}d^x\in R\cap D_v
\]
has order \(m/2\), the inclusion following from \(x\in D_v\) and \(d\in H_v\). As \(m/2\ge4\), this element belongs to \(T_v\), every member outside that subgroup in \(R\cap D_v\) being an involution. It follows that \(T_v\) centralizes \(d^{-1}d^x\).

Choose \(b\) a root of order four in \(T_{v,1}\), so \(b^2=v\). It is a square in that cyclic group since \(m\ge8\), hence preserves both factors at \(z\). By the preceding paragraph it fixes the simple projections of \(d,d^x\) individually. In fact it fixes the actual generators as well. To see this first use a generator \(e\) of \(T_{v,1}\). Its action on \(T_z\) either preserves the axes or swaps them, since \(e\in R\) and the axes are the two factor intersections. Its restriction to the two cyclic axes at the level of the simple quotients must act as the identity on both or as interchange and inversion, respectively, by the displayed centralization. The signs on the lifts require care. If \(e\) preserves both, its exponent on either generator is \(1\bmod m/2\), so its square centralizes them. If it exchanges them, write \(d^e=(d^x)^u,\ (d^x)^e=d^{u'}\). Centralization of \(d^{-1}d^x\) gives \(u\equiv u'\equiv-1\bmod m/2\), and the two residual central signs agree by the equality in the actual product. Hence \(u=u'\bmod m\) and \(u u'\equiv1\bmod m\). Again \(e^2\) centralizes both generators. This proves the assertion for \(b\).

The action of \(b\) on each factor at \(z\) is inner. For a special linear factor the pointwise cyclic-torus argument of [02-singleton, §2](02-singleton.md) excludes a field action. In detail, if a field projection of two-power order were nontrivial, its order-two power would give \(q=c^2\) and \(c\equiv\pm1\bmod m\), impossible since \(m=(c-1)_2(c+1)_2\). Linear projective centralization of the actual generator then puts the image in a cyclic torus with two-part \(m\). The image of \(b\) has order four since its square is \(v\), so it is in the squares of this torus when \(m\ge8\), giving the inner action.

For the alternating factor a generator of order eight projects to a four-cycle times a transposition in \(A_7\). Its centralizer in \(S_7\) is the direct product of those two cyclic permutation groups. The odd coset reverses the sign of the lifted generator in the double cover. Indeed use the product of three transposition vectors for the four-cycle and the orthogonal vector for the disjoint transposition in [Quaternion, §3](../../B5/Quaternion.md). Moving this last vector past the first three changes the sign. Conjugation by its transposition therefore negates the lift. All other odd centralizing permutations differ from it by a power of the projected generator. This leaves only inner actions for \(b\).

Thus \(b\in D_z C_z\), and in fact \(b\in D_z\) since \(D_z C_z/D_z\) has odd order by §2. As \(x\) inverts \(T_v\), \(x^b=xv\). As \(a\) in §1 gives \(x^a=xzv\), the two elements \(x\) and \(xz\) would be conjugate by \(D_z\). This is impossible. Modulo the odd center of the product, identify the two factors by \(x\). Then the resulting central product is \((L\times L)/\langle(z,z)\rangle\) for a group \(L\) with center of order two. A pair \((p,q)\) whose class is carried to its product with \(z\) by coordinate interchange would have \((q,p)=(pz,q)\) or \((p,qz)\), neither possible. This contradiction proves \(m=4\), including exclusion of the alternating covers.

## 4. Only the simultaneous determinant sign occurs

Now \(q=p^f\equiv3,5\bmod8\), so \(f\) is odd since an odd square is one modulo eight. At each \(z\) identify its two projective quotients by the interchange \(x\). For any element of \(H_z\) each induced map from one factor to its image is therefore an automorphism in \({\rm P\Gamma L}_2(q)\) in these identifications. Define \(\lambda_z\) to be the sum of the two determinant signs in \(\mathbb F_2\). Field powers preserve squares. The sum is a homomorphism also for elements interchanging the factors, and is independent of both coordinate identifications because the input and output changes cancel in the sum. This gives a conjugacy-transported family as for \(\sigma_z\).

For any swapping crossing \(z,h\), \(\lambda_z\) vanishes on \(H_z\cap H_h\). Use \(h\) for the identification, so a member of the intersection gives the same automorphism on both sides. Reciprocity gives the same conclusion at \(h\). In particular the sign is zero on every swapping center in \(H_z\).

At a nonswapping crossing \(z,h\), the two actions of \(h\) on the factors at \(z\) have the same determinant sign. Indeed suppose one is inner. Its fixed subgroup gives a root \(c\) of \(z\) of order four centralizing \(h\). At \(h\) the square of \(c\) induces either two square automorphisms if \(c\) preserves factors, or two matched outer classes if \(c\) interchanges them, by multiplying the two automorphism labels in the two orders. Thus \(z=c^2\) has equal signs at \(h\). Since the crossing generates all permutations of the three letters, the assertion follows at \(z\) too. If neither action is inner then both have nonsquare determinant since the field order is odd. This proves
\[
                       \lambda_z(h)=0
                 \quad(h\in\mathcal Z\cap H_z).                    \tag{3}
\]

We check agreement on the whole common centralizer of a nonswapping crossing. Put \(E_0=\{1,z,h,hz\}\), \(M=C_G(E_0)\). For an individual exchange \(s\in A_z\) as in 17-pair, the commutator \(s^{-1}s^g\) for \(g\in M\) lies in \(D_z\cap M\). If \(g\) swaps factors at \(z\), the commutator is a full-support involution at \(z\), so belongs to \(\mathcal Z\). Its sign at every letter of \(E_0\) vanishes by (3). Otherwise the commutator is in \(A_z\cap M\). Its two-part has order at most four by the two fixed-group cases. If of order at most two it has zero signs. If of order four, call this two-part \(c\). Then \(c^2=z\), and \(h\) acts inner at \(A_z\) since a diagonal action has fixed two-part only two. Thus the crossing is inner at both factors and both ends. If \(c\) preserves the factors at \(h\), its two projected automorphisms have order four since their squares give the nontrivial actions of \(z\). Such projective elements have nonsquare determinant because the Sylow group of the inner projective group is a four-group. If \(c\) swaps them, the determinant sum equals the determinant of its square on one factor, which is zero as a sign. These give \(\lambda_h(c)=0\) and also \(\lambda_{hz}(c)=0\) by the same reasoning. The sign at \(z\) is already zero on \(D_z\). Thus all three transported signs kill the commutator for every exchange. They agree on \(M\), since conjugations by the exchanges act as the full permutation group on the letters.

This proves agreement on the common centralizer for every crossing. To pass to transfer here we use a version which needs no assumption on the third letter in the swapping case. For a two-element \(g\), take \(P\) Sylow at two in \(C_G(g)\), and enlarge \(P\) to \(S\) Sylow in \(G\). There is a center \(z_0\in Z(S)\cap\mathcal Z\) by conjugacy and the Sylow argument in 17-pair. Since \(g\in P\) and \(z_0\) centralizes \(P\), also \(z_0\in P\). Every center commuting with \(g\) is conjugate in \(C_G(g)\) into \(P\), where it commutes with \(z_0\). The common-centralizer equality shows that all the transported signs evaluated on \(g\) agree. Hence for a two-element of \(H_z\) each coset cycle in the transfer to \(G\) contributes the length multiple of its sign, and \([G:H_z]\) is odd. Perfectness gives \(\lambda_z=0\) on a Sylow two-subgroup, hence everywhere.

In particular \(H_z^+=\ker\sigma_z\) has at most one additional two-part quotient of order two over \(D_z C_z\). That quotient occurs. Take \(b\) a root of \(v\) in \(A_v\) representing one of the two coordinates of \(z\in D_v\), choosing the labels of §1. Then \(b^2=v\), \(b\in H_z\), and \(x\) inverts \(b\) since the lifts of the distinct projective involutions \(x,z\) anticommute in both factors at \(v\). Thus \(x^b=xv\). The last argument of §3 shows \(b\notin D_z\). As \(b\) is a two-element and \([D_z C_z:D_z]\) is odd, it does not belong to \(D_z C_z\). If \(b\) swaps at \(z\), use \(b x\) in its place to get an element of \(H_z^+\) outside \(D_z C_z\). It is a two-element too since \(x\) inverts \(b\). Thus \([H_z:D_z]_2=4\), proving (1).

Finally every involution attached to the block of \(z\) equals \(z\). It preserves the two factors, and its trivial action on one implies inner action on the other by the determinant equality and the odd field order. Hence it lies in \(D_z C_z\), and in \(D_z\) by its order. The only involution of \(D_z\) centralizing one of its factors is \(z\).
