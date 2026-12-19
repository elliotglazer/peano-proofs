# In the second case every crossing is an interchange

## 1. Assumptions and claim

Use [CommonCentre, §§1–2,6](../lifting/CommonCentre.md), **including** its two maxima and the outer section bound A. The proof is in the odd-core quotients. Put \(H_i=C_G(i),\ O_i=O_{2'}(H_i),\ X_i=H_i/O_i\). For each \(i\) conjugate to \(z\) the two marked components \(A_i,B_i\) in \(X_i\) share the central involution \(iO_i\) and are interchanged by \(H_i\). Put \(D_i=A_i B_i\) and \(C_i=C_{X_i}(D_i)\). The factors are \({\rm SL}_2(q)\) for odd \(q\ge5\) or \(2.A_7\). We use the term *center* for a member of \(\mathcal Z=z^G\), precisely as in [17-pair](17-pair.md). Letters in a quotient will be written without bars where the quotient has been specified.

Our second-case premise is that involutions of \(H_z\) whose image belongs to \(D_z-\langle z\rangle\) are outside \(\mathcal Z\). There is just one such \(H_z\)-class by the opening of [SwapFusion](../lifting/SwapFusion.md). We prove
\[
 C_z=\langle z\rangle,\qquad
 \text{all distinct commuting centers interchange the factors at one another}.
                                                                  \tag{1}
\]
Moreover the product of two such centers is always outside \(\mathcal Z\).

The proof first works at the centers, then transfers a simple diagonal to the centralizer of an involution **outside** \(\mathcal Z\). The maximality of the simple quotient order is essential to this transfer. Universality alone in 17-pair is not used in its place.

## 2. Interchanges and the action kernel

A commuting pair of distinct centers will be called a crossing. A crossing is swapping or stable according as the two factors are interchanged or preserved, with the same answer at either end by CommonCentre. At least one swapping crossing exists. Take any such pair \(z,x\). In \(X_z\) choose \(a\) in its first factor with \(a^2=z\), and set \(v=a a^x\). The two axes and the interchange generate a 2-group, so lift through \(x\) to a 2-subgroup of \(H_z\). The displayed equations then hold literally and
\[
                        x^a=xzv,\qquad (xz)^a=xv.
\]
The involution \(v\) is in the simple diagonal of the common centralizer modulo odd order. By CommonCentre, §2 item 2 it belongs to both \(D_z\) and \(D_x\) in the respective quotients, and has nontrivial simple projections in both. Thus \(xv\) is a noncenter and
\[
                                 xz\notin\mathcal Z .            \tag{2}
\]

Let \(\Delta\cong A_z/Z(A_z)\) be this simple diagonal. In \(X_x\) the centralizer of the diagonal is \(C_x\langle z\rangle\). Indeed \(z\) interchanges its two coordinates and centralizes it. After a possible multiplication by \(z\), a centralizing element preserves each factor, inducing an automorphism trivial on the full inner group of the simple quotient. It therefore centralizes both actual factors by perfectness.

We claim \(C_{C_z}(x)\) has Sylow two-subgroup \(\langle z\rangle\). Take an involution there and lift it through \(x\) to an involution \(w\) of \(H_z\cap H_x\). It centralizes the diagonal in the quotient at \(z\), hence also at \(x\) by CommonCentre, §2 item 2. Thus it belongs to \(C_x\langle z\rangle\) at \(x\). Two distinct centers cannot have a common involution acting trivially on marked factors at both, by CommonCentre, §2 item 4. Applying this first to \(w\) and then to \(wz\) gives \(w=z\). Nor is there a square root of \(z\) of order four in \(C_{C_z}(x)\). Lift it in the same way. Its image in \(C_x\langle z\rangle\) would have square \(z\), impossible since all squares there belong to \(C_x\). This proves the claim.

Choose an \(x\)-invariant Sylow two-subgroup \(Q\) of \(C_z\) by parity of their number. If it is larger than \(\langle z\rangle\), a nonidentity coset of \(\langle z\rangle\) in \(Q\) is fixed by \(x\). Its representative \(c\) satisfies \(c^x=cz\), by the claim. Then \(x\) and \(xz\) are conjugate in \(X_z\), hence also in \(H_z\) by odd lifting, contrary to (2). Consequently the central involution generates a Sylow two-subgroup of \(C_z\). Its normal odd complement by transfer is characteristic in \(C_z\) and therefore normal in \(X_z\). Since \(O_{2'}(X_z)=1\), we obtain the first assertion of (1).

## 3. The only possible stable crossing

Suppose \(z,y\) are stable. At each end the other center induces nontrivial involution automorphisms on both factors by CommonCentre. Their two exchanges as in 17-pair, §1 lift through the odd kernels and give all permutations of \(z,y,zy\). In particular \(zy\) is a center. This also proves, together with (2), the following useful criterion on any crossing.
\[
       \text{The crossing is stable if and only if its product is a center.}    \tag{3}
\]

Suppose a field involution or an outer alternating action occurs at a factor at \(z\). Then \(z\) lies in the second derived group of its fixed subgroup. Here are details. For the field action the fixed special linear group over the subfield of order at least three contains a quaternion eight rotated by an element of order three. In fact for field order greater than three it is perfect by the elementary diagonal commutator, and for order three the quaternion eight projects to the four in \(A_4\), cyclically permuted by the three-cycle. The same derived-group conclusion follows in the latter case because the commutators cover that four and thus generate the entire eight, whose commutator contains \(z\). For an alternating transposition the fixed group contains the double cover on five remaining letters. Concretely take the four on four of them and a three-cycle rotating its axes. For three transpositions \((12)(34)(56)\) take the fixed lifts of the three even pairs as in [01-crossings, §2](01-crossings.md). The unique order-three lift of \((135)(246)\) is fixed, and rotates these axes. This proves the assertion in every case.

The fixed subgroup in \(X_z\) is covered by the common centralizer by odd fibers. Thus \(z\in H_y''\). More explicitly the second derived group of the common centralizer has an element mapping to \(zO_z\), and taking its 2-part gives \(z\) itself since \(z\) is central in \(H_z\). The outer action of \(H_y\) on the two factors modulo their inner groups is metabelian, being an abelian pair of outer groups extended by interchange. Hence \(z\) acts by inner automorphisms on both at \(y\). This puts \(z\) in \(D_y\) by §2, contrary to the premise.

This also excludes alternating covers on a stable crossing. After the outer permutations have been excluded, inner actions on both factors force the acting involution into \(D_z\) since the action kernel is \(\langle z\rangle\). In the special linear case only linear projective actions remain. If either action at \(z\) were inner, its representing order-four root in that factor would centralize \(y\). The root lifts through \(y\) in the common centralizer with square \(z\). At \(y\) this square has matching determinant signs on the two factors. Indeed the square of a preserving action has two trivial signs, and the two compositions for an interchanging action have equal signs. Here we use the determinant square-class homomorphism on projective semilinear transformations, which is unchanged by field powers. The full permutations on the three points transport this equality to \(z\), so both actions there are inner. Again §2 would put \(y\) in \(D_z\).

Thus on every stable crossing the two actions at each end are **projective linear involutions of nonsquare determinant**.

## 4. A noncenter and two ways of producing its component

Work at \(y\) in the supposed stable pair. Choose the two elements \(s\in A_y,\ t\in B_y\) of [17-pair, §1](17-pair.md) for \(z\). Lift the 2-group that they generate with \(z\) through \(z\). Thus in the actual group
\[
           s^2=t^2=y,\qquad [s,t]=1,\qquad s^z=s^{-1},\quad t^z=t^{-1}.
\]
Set
\[
                    u=st,\qquad x=zu,\qquad b=zs.
\]
The element \(u\) is a noncenter involution. Both \(z\) and \(b\) commute with \(u\). The elements \(b,x,bu\) are centers. Indeed in the quotient at \(y\), conjugation of \(z\) in a single factor permits multiplication by its chosen correction or its inverse, by 17-pair, §1. The two choices can also be made simultaneously by the commuting factors. The assertions follow from these corrections and odd lifting, using \(bu=zyt\). Each of \(z,x,b,bu\) is stable with \(y\), since at \(y\) the factor actions preserve both coordinates and have the same outer signs as \(z\). In particular \(y\) commutes with all four.

By (3), \(z,x\) are swapping and \(b,bu\) are swapping. In the remainder work in \(X_u\), where \(u\) itself is central. Use \(h=z\) or \(b\). Then
\[
 C_G(h,u)=C_G(h,hu)
\]
maps onto \(C_{X_u}(h)\) and \(C_{X_h}(u)\) with odd kernels. Consequently the two fixed groups modulo their odd cores are identified. At \(h\), \(u\) interchanges the factors, so \(C_{X_h}(u)\) contains their normal simple diagonal \(\Delta_h\). It has soluble quotient over the diagonal, since in \(D_h\) the fixed group is the diagonal times \(\langle h\rangle\), the outer action is soluble, and \(C_h=\langle h\rangle\). Its centralizer of the diagonal is exactly \(\langle h,u\rangle\) by the calculation of §2. Its odd core is trivial since a normal odd group would centralize this diagonal.

By [CommonCentre, §2 items 1–2](../lifting/CommonCentre.md), in \(C_{X_u}(h)\) there is an actual simple component, also denoted by \(\Delta_h\), with this common image. Its simple order is maximal. In particular the quotient of \(C_{X_u}(h)\) by \(\Delta_h\) is soluble, and
\[
           C_{C_{X_u}(h)}(\Delta_h)
                      =\langle h,u\rangle\,O_{2'}(C_{X_u}(h)).        \tag{4}
\]
Indeed the odd core centralizes the component, and its image in the common quotient gives exactly the quotient just computed. The action of \(y\) on \(\Delta_h\) has nonsquare determinant and trivial field part. This can be read at \(h\) on either coordinate by §3 and the full projections of the diagonal.

The same transfer gives a set of supporting components of \(X_u\) for \(\Delta_h\). There is either one component centralized by \(h\), equal to \(\Delta_h\), or a pair interchanged by \(h\), with their diagonal equal to \(\Delta_h\). They have simple quotient \({\rm PSL}_2(q)\), and each is either simple or its special linear double cover by the two maxima and the cover comparison of [Quaternion](../../B5/Quaternion.md). The support is intrinsic, those components not commuting with \(\Delta_h\).

## 5. A diagonal cannot be interchanged a second time

We give the following argument for **any** swapping crossing \(h,hu\) of centers, with \(u\) their noncenter product. It is the short observation from the separate alternating-cover calculation. All of §4 from the common-centralizer identity through (4) applies here, without \(y\). For the alternating possibility replace the simple and double covers by \(A_7,2.A_7\), respectively. The claim about \(y\) in §4 will only be used for the supposed stable crossing.

Suppose \(h\) interchanges \(L,L^h\) in \(X_u\) with the displayed diagonal. Choose \(d\in L\) over a simple involution, of order two or four. Write \(c=d^2\), so \(c\) is central in \(L\). Since the diagonal is simple, the map \(e\mapsto ee^h\) on \(L\) kills its center. Thus \(c^h=c\), \(c\) centralizes the diagonal, and
\[
                          w=d d^h\in\Delta_h
\]
is an involution. By (4) we have \(c\in\langle h,u\rangle\). For precision, if \(c\ne1\) its image modulo the odd core there is one of the three nonidentity members. The member itself is central in \(C_{X_u}(h)\), so is the unique involution of its odd coset. Since \(h,hu\) interchange the two components and \(c\) preserves them, \(c\in\langle u\rangle\).

The identity \(h^d=h c w\) in \(X_u\) is now impossible. Lift \(w\) to an involution of \(C_G(h,u)\) using a Sylow subgroup over its order-two subgroup, possible by odd fibers. By CommonCentre, §2 item 2, this lift has nontrivial projections in the actual diagonals at **both** \(h\) and \(hu\). Thus both \(hw\) and \((hu)w\), written with the lift, are noncenters by the second-case premise. On the other hand one of these is conjugate to \(h\) modulo \(O_u\) by the displayed equation, hence actually conjugate to \(h\) by Sylow conjugacy in the odd fiber. This contradiction proves
\[
                \Delta_h\ \text{is a simple component of }X_u
                       \text{ centralized by }h.                   \tag{5}
\]

## 6. No stable crossing

Return to the stable pair \(z,y\) of §4. By (5) the simple group \(L=\Delta_z\cong{\rm PSL}_2(q)\) is a component of \(X_u\), centralized by \(z\). The element \(y\in C_{X_u}(z)\) normalizes \(L\), acting with nonsquare determinant by §4. As \(s^2=y\), the element \(s\) cannot normalize \(L\), since the determinant sign on the full automorphism group vanishes on squares. So \(L^s\ne L\). This second component commutes with \(L\) and is normalized by \(z\), since \(z^{s^{-1}}=zy\) normalizes \(L\). The fixed subgroup of \(z\) in \(L^s\) has even order by parity. Take an involution in it. By (4) and the same central coset argument it belongs to \(\langle z,u\rangle\). The element \(u\) cannot belong to the centerless component \(L^s\), and \(z,zu\) cannot belong to it either. Indeed on \(L^s\) they act as the transport of \(zy\) on \(L\), which has nonsquare determinant. This contradiction proves (1).

We have also obtained (5) for all swapping pairs. Although only \(h=z\) is needed in this last argument, the other choices will matter when comparing several products of centers. The proof does not require the odd cores to have been centralized or even to be nilpotent. Each use of a comparison of 2-elements across the quotients takes place either in a lifted 2-subgroup or via conjugacy in a single odd fiber.
