# Forcing a commuting pair at the defining prime

Use [12-three](12-three.md) with \(q=r=3^f\ge9\). This note proves that the required commuting pair exists when \(q\ge27\). The separate argument in [15-nine](15-nine.md) treats \(q=9\).

The idea of a three-cycle acting on characters of the smaller torus, and of comparing three local columns by an involution product formula, is due to [Fong and Wong, §5, especially (5A)](https://doi.org/10.1017/S0027763000013180). Here we prove a different finite calculation with induced ordinary characters, including the odd field factors. It avoids assuming a defect-group correspondence, a decomposition matrix or an equality of all values on the odd columns.

## 1. Centralizers, field factors and the Sylow order in the absence of a pair

Write \(\epsilon=\pm1,\ q\equiv\epsilon\bmod4\), \(m=(q-\epsilon)_2\),
\[
           v=(q+\epsilon)/2,\qquad
           H=H_i,\qquad H_0=H_{i,0}
\]
where \(H_{i,0}\) is the kernel of the two field projections of \(H_i\). Thus \(v\) is odd and prime to three. By 03-local, §3 and 04-planes, §3 the two true factors \(J_i,K_i\) have their common central involution \(i\) and
\[
             H_0=J_iK_i\rtimes\langle j\rangle,\qquad
                        |H_0|=q^2(q^2-1)^2
\]
for \(j\) on a diagonal four-group with \(i\). Put \(g=[H:H_0]\), odd. Use \(H_{l,0}\) and the same notation after transport to any involution \(l\).

For either type of four-group \(E\) use \(D=C_G(E)\), \(T\) as in 07-tori and \(a=q-\epsilon\) for the inner type or \(a=q+\epsilon\) for the diagonal type. We have
\[
  D_0:=D\cap H_{l,0}=T\rtimes\langle w\rangle\quad (l\in E^\#),
   \qquad |T|=a^2,\qquad w\text{ inverts }T,\qquad [D:D_0]=g .    \tag{1}
\]
Indeed use the involution in 07-tori, §1 for \(w\), which inverts the six cyclic subgroups. It belongs to every \(H_{l,0}\) by oddness of the field projections, and \(T\) belongs to all by the torus calculation there. To see the order bound on \(D\cap H_{i,0}\), an element centralizes the other involution projectively on both factors. Hence there it preserves or swaps the corresponding two eigenlines. Only the simultaneous swap in both factors can centralize the actual involution when either pair is swapped. More explicitly use an interchange in a factor of \(J_i,K_i\) to correct each swap. A single interchange sends \(j\) to \(ij\), whereas a product of the preserving groups centralizes \(j\). The full preserving preimage with matching determinants has order \(a^2\), already accounted for by \(T\). The last index follows because \(H_0\) acts transitively on each of the two noncentral involution classes of \(H\), by 03-local, §4.

We record two facts about the field action. Both intersections \(W,W'\) in 07-tori for either sign are trivial. If one is nontrivial, say \(W\), then (4) there gives \(w'=|W'|=1\), since \(3\nmid q^2-1\). To see directly that \(W\) is trivial as well, use the three-cycle \(\rho\) of the \(J\)-interchanges in 09-triality, §1 on the odd part \(T_o\) of \(T\). A member of \(W\) is inverted by every \(J\)-interchange and hence fixed by \(\rho\). Any prime \(\ell\) dividing its order is odd and different from three. On the order-\(\ell\) plane of \(T_o\) the action of \(\rho\) has determinant one, as a product of two interchanges each acting by \(-1,+1\) on the corresponding \(R,V\) axes. Having a fixed vector it acts trivially, since it has order dividing three in characteristic \(\ell\ne3\). It then identifies all three \(V\)-axes too, contradicting \(w'=1\). The other case follows by symmetry. Thus at different letters the projection of *either* torus to *either* projective torus is an isomorphism by 07-tori, (1)–(2).

Take now the diagonal type, so \(a=2v\) and
\[
              D_0=(E\times T_o)\rtimes\langle w\rangle,\qquad
                   T_o=R_{i,o}\times V_{i,o}\simeq C_v^2 .
\]
A subscript \(o\) denotes the odd part. Each element of \(D\) acts on \(T_o\) by a common scalar power on these two cyclic coordinates. Indeed it preserves each of \(R_{i,o},V_{i,o},R_{j,o}\), and the last projects isomorphically onto both first coordinates by the preceding paragraph. On the first coordinate the power has the form \(\pm3^e\) for its first field exponent, and analogously on the second. This follows by acting on the eigenvalues of a generator in a special linear torus. For \(0\le e<f\) we have \(3^e+1<v\) since \(q\ge9\) in this range. In particular the order of three modulo \(v\), up to sign, is exactly \(f\), using \(3^f\equiv-\epsilon\bmod v\). It follows that the two field exponents agree and
\[
                      D/D_0\simeq H/H_0
                \ \text{is cyclic of order }g\mid f.              \tag{2}
\]
In particular each separate field projection distinguishes the field quotient.

Suppose now there is **no** commuting pair of roots at different letters in a split four-group. Choose a split \(E\), a root \(U\le K_i\) and a root \(X\le J_i\) relative to it. By 11-equal, §1,
\[
                        O(C_G(U))=U,\qquad C_G(U)=U J_i.
\]
For the second assertion use (2), since a projective semilinear map fixing all translations has trivial field projection. Thus \(C_G(UX)=UX\times\langle i\rangle\), and \(N_G(UX)\le H\) by its unique involution.

The elementary abelian group \(P_0=UX\) is Sylow at three in \(H_0\). Choose a Sylow \(P\) of \(H\) containing it. Then \(P_0=P\cap H_0\) is normal and characteristic in \(P\). In fact an elementary abelian subgroup outside \(P_0\) projects to the cyclic field group with rank one. An order-three element giving this projection acts on each of \(U,X\) by a field automorphism of order three followed by a scalar. The normalizer of the translations in the projective semilinear group has this form. Its fixed space on each has at most \(3^{f/3}\) members by comparing any two nonzero fixed elements. Thus such an elementary abelian subgroup has rank at most \(1+2f/3<2f\). If there is no field projection the characteristicity is immediate. Now \(N_G(P)\le N_G(P_0)\le H\). By normalizer growth \(P\) is Sylow in \(G\), so
\[
                                3\nmid [G:H].                     \tag{3}
\]

## 2. A free character orbit for \(q\ge27\)

Return to diagonal \(E=\{1,i,j,k\}\). Set \(A=T_o\), and let \(\widehat A\) denote its linear character group. The group induced on \(A\) by the interchanges is generated by the \(J\)-interchanges acting as \(S_3\) and by simultaneous inversion. Call the abstract group of these operations \(W_0=S_3\times C_2\). At \(i\) its stabilizer \(W_i\) acts by independent inversions on \(R_{i,o},V_{i,o}\). A three-cycle, or its inverse, carries each of the coordinate subgroups onto a cyclic subgroup projecting isomorphically onto both. These assertions follow from (1), 09-triality, §1 and triviality of the intersections proved above. The scalar group induced by \(D\) has order \(2g\), including inversion. The full normalizer of \(E\) acts by the composites, since the interchanges already induce all six permutations.

There is a character \(\lambda\in\widehat A\) whose orbit under these operations has size \(12g\). To prove this, use additive exponents in \((\mathbb Z/v)^2\) and test \((1,t)\) for \(t\bmod v\). A scalar fixing it is one. For a transposition times a scalar the scalar must square to one on this character, so is \(1\) or \(-1\) in the cyclic group of order \(2g\). The two eigenspaces at each of three transpositions are the two coordinate character lines at that label. This holds over \(\mathbb Z/v\) since two is a unit. Each excludes at most one \(t\), since at \(i\) these are coordinate lines, and at either other label their projections onto the first coordinate are injective. For this last claim use the two cyclic groups at the other letter, each a graph of an isomorphism on the two factors, and take annihilators.

For a three-cycle the scalar must cube to one. Scalar one gives no nonzero fixed character. Indeed a nonzero fixed group on \(A\) would contain a nonzero vector of some prime order \(\ell\). By the determinant-one argument of §1 the three-cycle would then fix the entire order-\(\ell\) plane, impossible by the projections. Thus \(\rho-1\) is bijective on \(A\), and likewise on \(\widehat A\). The remaining at most two possible scalars each exclude at most one \(t\). The first coordinate of the transformed character is a linear expression in \(t\) with unit coefficient on \(t\), again by the graph property of the transported first cyclic subgroup. The inverse cycle excludes no further characters. Since \(v\ge13\), at most eight exclusions leave a free orbit, as claimed.

It splits into three orbits under the subgroup generated by \(W_i\) and the scalars. Choose representatives \(\lambda_1,\lambda_2,\lambda_3\) on these three orbits. Each has both coordinates nonprincipal, as does every character in the large orbit.

## 3. Four ordinary characters at one label

Fix one of the representatives \(\lambda=(\lambda_1',\lambda_2')\), using primes for its two coordinates to avoid confusion with the three representatives. The following construction is in \(H_0\). Put
\[
                          d_0=q-\epsilon,\qquad D_0^*=d_0^2 .
\]
In each factor of the central product take the two irreducible characters of degree \(d_0\) with the prescribed odd torus character \(\lambda_e'\) and either central sign \(\delta=+1,-1\). We specify the construction and evaluations.

For either factor \(L={\rm SL}_2(q)\), its small torus \(A_*=C_{2v}\) is split when \(\epsilon=-1\) and nonsplit when \(\epsilon=1\). Use the general linear plane table of Part IV, f03:table, on \({\rm GL}_2(q)\) modulo the odd scalars. Extend the desired character of \(A_*\) to the corresponding eigenvalue torus of this quotient. The special linear group embeds since it has no odd scalar. The extension of a character of a subgroup of a finite abelian group exists by adjoining generators one at a time, taking the required roots in the cyclotomic field of the group order. Take \(P_\theta\) for the split case and \(C_\theta\) for the nonsplit case. The restriction to \(L\) is irreducible. Indeed by reciprocity its norm squared is the number of determinant twists preserving the row. Equality of the torus label without interchange forces trivial twist since determinant is onto. Equality after interchange would give a self-inverse restriction to the odd torus, impossible. The same test distinguishes any two labels not inverse on \(A_*\).

The character is zero on the other regular torus. It has value \(-\epsilon\) on a nonidentity unipotent, and the value on \(z\) times that element is multiplied by the central sign at the central involution \(z\). For a nonidentity odd torus element \(u\) its value is
\[
                         -\epsilon(\lambda_e'(u)+\lambda_e'(u)^{-1}).
\]
These values follow from the stated table and in particular are independent of \(\delta\) on all odd elements.

Each row extends to the indicated action of \(j\) on \(L\). In the linear representative of the torus action take a matrix \(A_j\) inducing \(j\), so \(A_j^2\) is scalar and the eigenline interchange sends \(A_j\) to \(-A_j\). In the general linear representation take as operator for \(j\) the matrix of \(A_j\) divided by the extending label's value at \(A_j\). Its square is one by the central action on scalars. At \(ju\) for an odd torus member \(u\), including \(u=1\), the extension has value
\[
                      -\epsilon(\lambda_e'(u)+\delta\lambda_e'(u)^{-1}).
\]
The two eigenvalues stay distinct here since the projective image retains its involution part. On the remainder of this outer coset the extension is zero unless the projective representative is regular of the small torus type. Indeed the determinant is nonsquare, excluding scalars and scalar-unipotents. This proves the extension formula using only ordinary representations.

For \(\delta=+1,-1\) take the tensor with that same sign in both factors. It descends through the diagonal central relation and extends over \(j\) by the tensor operator. Write \(\chi_{\delta,+}\) for this extension and \(\chi_{\delta,-}\) for its other determinant twist. These four distinct irreducibles have degree \(D_0^*\). Define the virtual characters
\[
 \begin{split}
 A_\lambda&=\chi_{+,+}+\chi_{+,-}-\chi_{-,+}-\chi_{-,-},\\
 B_\lambda&=\chi_{+,+}-\chi_{+,-}+\chi_{-,+}-\chi_{-,-}.
 \end{split}
\]
For \(A_\lambda\) the three facts needed are the following.

* It is supported on the elements with \(2\)-part \(i\). Indeed the outer coset cancels. In \(J_iK_i\) a nonzero term requires both special linear components to be central signs times odd elements, since a small torus has \(2\)-part two. The two parities cancel at an odd element.
* At \(iu\), \(u\in A\), the value is
\[
   A_\lambda(iu)=4\prod_{e=1,2}
         \left(\lambda_e'(u_e)+\lambda_e'(u_e)^{-1}
                                 -2\epsilon v [u_e=1]\right).     \tag{4}
\]
Here \(u_e\) denotes its odd coordinates. This uses \(2-2\epsilon v=-\epsilon d_0\).
* At \(iu\) for \(u\) in the odd torus of an inner four-group through \(i\), the value vanishes unless \(u=1\), when it is \(4D_0^*\). Each nonidentity coordinate there is regular of the other type.

For \(B_\lambda\) the support lies in the \(H_0\)-class section with \(2\)-part conjugate to \(j\). Indeed a nonzero term requires two small-torus projective images in the coset of nonsquare determinant. Each has \(2\)-part an involution. Their pair lifts to an involution in \(H_0\), since the projective involutions are conjugate by the inner groups to the two images of \(j\), whose two lifts are \(j,ij\). All such involutions are conjugate in \(H_0\). In that section the representatives are \(ju,\ u\in A\), since \(A\) contains every odd element of \(D_0\). On them
\[
                        B_\lambda(ju)=4(\lambda+\lambda^{-1})(u). \tag{5}
\]
Changing the sign of the last two terms in \(B_\lambda\) gives the analogous representative with one coordinate inverted. Both have the same parity as \(A_\lambda\) in the character lattice of \(H_0\). By parity we mean equality of all integral irreducible coefficients modulo two.

## 4. Three global rows and their parity

For the three orbit representatives let
\[
               Y_s={\rm Ind}_{H_0}^G A_{\lambda_s}\quad(s=1,2,3),
                    \qquad D^*=gD_0^* .
\]
Each has degree zero, is supported on elements with involution \(2\)-part, and has value \(4D^*\) at \(i\). They are orthogonal of squared norm four. Indeed on the \(i\)-section the only conjugators into the support lie in \(H=C_G(i)\). Thus
\[
                 Y_s(iu)=\sum_{\gamma\in H/H_0}
                            A_{\lambda_s}^{\gamma}(iu)
                 \quad(iu\in H_0,\ u\text{ odd}),                 \tag{6}
\]
with zero if \(iu\in H-H_0\). Use reciprocity and the disjoint local rows of §3 under the field quotient. For this disjointness it suffices to distinguish their restrictions to \(J_iK_i\), since a transporter in \(D\) changes the two torus labels by the common scalar action and a transporter in \(H_0\) changes none up to inverse. The free orbit and (2) supply exactly this distinction.

We claim that \(Y_1,Y_2,Y_3\) have the same parity in the character lattice of \(G\). First test against \(\chi\in{\rm Irr}(H_0)\) after restriction to \(H_0\). We compute separately the contributions from the sections of the central, inner and diagonal involutions of \(H_0\). They exhaust the support. All congruences below can be taken in the ring of cyclotomic integers with odd rational denominators allowed. Its intersection with \(\mathbb Q\) consists of rationals with odd denominator by Part I, c03:integer.

The central section gives, by (6), the sum over the \(g\) scalar translates of
\[
                               [A_{\lambda_s},\chi]_{H_0}.
\]
A scalar translate on a label always means application of the corresponding power to the character of \(A\). Representatives modulo simultaneous inversion suffice.

For the inner section at an involution \(l\), its centralizer in \(H_0\) has order \(2(q-\epsilon)^2\) and all its odd elements lie in the inner torus by (1). Transporting to \(i\), the third evaluation in §3 leaves only \(u=1\). The contribution is
\[
             \frac{4D^*}{2(q-\epsilon)^2}\overline{\chi(l)}
                            =2g\overline{\chi(l)} ,
\]
which vanishes modulo two.

For the diagonal section use the representatives \(ju\). Choose a transporter interchanging \(i,j\) in the normalizer of \(E\). Apply (4) and (6), transporting \(u\) along this interchange. In calculating the parity we may drop every correction \(-2\epsilon v[u_e=1]\) in (4). Indeed the contribution uses denominator \(|D_0|=8v^2\). Two corrections give a multiple of two. For one correction the residual coefficient is \(-\epsilon/v\) times a sum over an odd cyclic subgroup of \(A\) of expressions
\[
                    (\mu(u)+\mu(u)^{-1})\overline{\chi(ju)} .
\]
The two sums agree under inversion, since \(w\) in (1) centralizes \(j\). Hence this contribution too is even in the indicated ring.

The leading term of (4) is the sum of \(4(\nu+\nu^{-1})\) for the two inverse pairs of labels in the independent-inversion orbit. After the transporter interchanging \(i,j\), each pair therefore contributes \([B_\nu,\chi]_{H_0}\) by (5), equal modulo two to \([A_\nu,\chi]_{H_0}\). The two resulting labels represent precisely the *other two* of the three orbits used for \(Y_s\), with the scalar translates traversed once each as \(\gamma\) varies. To verify this, factor out scalar powers and inversion from the free orbit. One has the regular six-point action of \(S_3\). The two inverse pairs at label \(i\) correspond to multiplication by the identity and its point stabilizer transposition. Multiplication on the left by the interchange of \(i,j\) carries them to the two different cosets of the stabilizer at \(i\) outside their original coset. Equivalently, in the model of right cosets \(S_i x\), they are \(S_i \tau x,\ S_i\tau s_i x\) where \(s_i\) fixes \(i\) and \(\tau\) interchanges \(i,j\). These are distinct because \(\tau s_i\tau^{-1}\notin S_i\). Scalar powers commute with these operations. Thus the parity after summing all three sections is the same sum over all three orbits, independently of \(s\).

The restrictions to \(H\) have the same parity as well. In fact \(Y_s|_H\) vanishes outside \(H_0\). If an element in \(H\) has involution \(2\)-part \(l\ne i\) and nonzero value, it belongs to \(H_{l,0}\) by (6) at \(l\). By (1) it therefore belongs to \(H_0\). The assertion at \(l=i\) is already in (6). The inner product on \(H\) against any irreducible is thus the corresponding product on \(H_0\) against its restriction divided by the odd \(g\).

Finally every elementary subgroup of \(G\) of even order has a central involution, since it is a direct product of a prime-power group and a cyclic group of order prime to that prime. Hence it is conjugate into \(H\). On odd-order subgroups all the \(Y_s\) vanish. The elementary restriction test of Part I, c03:brauer applied to \((Y_s-Y_t)/2\) proves the claimed parity in \(G\).

## 5. The class product and the numerical contradiction

A virtual row of squared norm four and degree zero must have four different irreducible coordinates with coefficients \(1\) or \(-1\). A single coefficient of absolute value two cannot have degree zero. By parity the four positions for the three \(Y_s\) are identical. Write their signs as \(a_{sl}\), \(1\le l\le4\). The three sign vectors are orthogonal. Their perpendicular line is spanned by a vector with entries \(\pm1\). Indeed the coordinatewise product of the three vectors is perpendicular to each. Their degree-zero equations put the four positive degrees on that line. Hence all four are equal, say \(d\), and
\[
               a_{1l}a_{2l}a_{3l}=\delta\qquad(\delta=\pm1)
\]
independently of \(l\). With \(t_l\) the values at \(i\) of these irreducibles, orthogonality and \(Y_s(i)=4D^*\) give
\[
              t_l=\rho+D^*\sum_{s=1}^3 a_{sl},\qquad
              \rho=\tfrac14\sum_l t_l\in\mathbb Z .
\]
Integrality follows also from any one of the equations, since involution traces are integers. Thus
\[
                       \sum_l a_{sl} t_l^2=8D^*(\rho+\delta D^*).
                                                                    \tag{7}
\]

Let \(\mathcal I\) be the involution class, \(n=[G:H]=|\mathcal I|\). The trace of the square of its class sum on a degree-\(d\) row with value \(t\) is \(n^2 t^2/d\), by ordinary class-sum centrality. Consequently
\[
              \sum_{a,b\in\mathcal I}Y_s(ab)
                        =\frac{n^2}d\,8D^*(\rho+\delta D^*).       \tag{8}
\]
On the other hand evaluate the induced character directly. If the product of two involutions has \(2\)-part \(i\), then both centralize \(i\) since they invert the product. Thus in any nonzero contribution to the local sum the two involutions lie in \(H\), hence in \(H_0\) by the odd index. The induction formula gives
\[
              \sum_{a,b\in\mathcal I}Y_s(ab)
                   =ng\!\sum_{a,b\in\mathcal I\cap H_0}A_{\lambda_s}(ab).
\]
The local involution sum is central in the group algebra of \(H_0\). On the four irreducibles of §3 its scalar is
\[
                       1+2q^2,\quad 1-2q^2,\quad -1,\quad -1
\]
in their displayed order in \(A_\lambda\). Indeed the central involution contributes its sign. Each inner involution contributes zero since its two components are regular on the other tori. The diagonal class has size \(|H_0|/(8v^2)=q^2 D_0^*/2\), with values \(4,-4,0,0\) by the normalized extension formulas at \(j\). Squaring the scalars, taking signed traces and multiplying by \(ng\) gives \(8nD^*q^4\). Comparison with (8) yields the exact equation
\[
                              n(\rho+\delta D^*)=d q^4 .           \tag{9}
\]

By ordinary column orthogonality and the inequality for four real numbers,
\[
       |\rho|\le\sqrt{|H|}/2,\qquad
       |\rho+\delta D^*|\le \tfrac12\sqrt g\,q(q^2-1)
                                           +g(q-\epsilon)^2<q^4 .
\]
For the final strict inequality use \(g\le f<q\) and \(q\ge27\). For example the first term is less than \(q^4/2\) and \(q(q+1)^2<q^4/2\) here. All square-root comparisons can be squared between positive integers. Equation (9) shows the left scalar is nonzero. But \(q\) is a power of three, so (3) makes that scalar divisible by \(q^4\), a contradiction.

This proves occurrence of a commuting pair when \(q\ge27\). The [construction in 12-three](12-three.md) and [native identification in 13-cubic](13-cubic.md) then apply.

## 6. Limits and uniformity

The orbit step is used only in §2 and in the corresponding parity argument. For \(q=9\), \(v=5\) and there are not twelve generic labels in one free orbit. Indeed the six reflection lines in the order-five plane cover all projective directions. The Sylow argument of §1 still applies, and (2) forces \(g=1\). [15-nine](15-nine.md) supplies the direct proof in this case. A comparison with the published result is in [QuaternionNine](../outer/QuaternionNine.md).

Only ordinary character operations, the integral elementary restriction test, field powers and the finite orbits of the group tables enter the unbounded argument. All the class values lie in a common cyclotomic field after enlarging the modulus as in Part I, c03:enlarge, to include the two plane group orders. The character test in §4 uses odd denominators explicitly, with no passage to an infinite completion. For an input group of order \(N\), the component parameters and the field orders are at most \(N\). Tables, point orbits and induced lists have the same finite bounds as Parts I and IV, with three chosen labels among at most \(N^2\) possibilities. All order comparisons and induction cycles are finite calculations in those lists.
