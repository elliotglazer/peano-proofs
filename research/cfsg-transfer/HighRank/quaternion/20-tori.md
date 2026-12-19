# The six plane groups in the first fusion case

Assume [19-fusion](19-fusion.md). Put \(a=q-\epsilon=4d\), \(d\) odd, \(q=p^f\). The integer \(f\) is odd. By [Quaternion, §2](../../B5/Quaternion.md) the sixfold kernel on a special linear cover is impossible here since \(q\ne9\). Thus the factors are actual copies of \({\rm SL}_2(q)\). Keep the names of the four involutions \(z,x,v,t\) in §1 of 19-fusion. Write
\[
            E_0=\langle z,v\rangle=\{1,z,v,k\},\qquad
                   U=\langle z,x,v,t\rangle.
\]
A pair of distinct commuting centers is called stable if both preserve each other's factors. This note proves that all involutions are centers, that every stable pair has the form \(v\in D_z\), and that
\[
                 G=\langle D_z,D_v,D_k\rangle,\qquad
                 C_z\simeq C_{2d},\qquad O(H_z)\simeq C_d .         \tag{1}
\]
We give the torus and remaining field information as well.

## 1. The simultaneous determinant class

Take roots \(a_0\in A_z,\ b_0\in A_v\) representing the coordinates of \(v,z\), respectively. Thus \(a_0^2=z,\ b_0^2=v\). We choose \(a_0\) with \(a_0 a_0^x=v\) as in 19-fusion. In the same notation \(t\) inverts \(a_0\), \(x\) inverts \(b_0\), and \(b_0 b_0^t\) is \(z\) or \(zv\). Indeed \(x,z\in D_v\) give distinct commuting projective involutions in both factors at \(v\), and \(t\) interchanges those factors while centralizing \(z\).

If \(b_0\) preserves both factors at \(z\), it centralizes \(a_0\). Its action has order four on each simple coordinate, with square the action of \(v\), so it lies in the preserving projective torus of that root. An eigenline interchange would have order two. The same conclusion with \(a_0,b_0\) exchanged holds if \(a_0\) preserves both factors at \(v\).

In fact they both preserve. Suppose \(b_0\) swaps at \(z\). Then \(b_0 x\) is a preserving involution at \(z\), outside \(D_z C_z\) by the last argument of 19-fusion, §4. It acts by the nonsquare determinant on both sides. Since it centralizes \(v\), it sends \(a_0\) to \(a_0\) or \(a_0^{-1}\), and the first is impossible since the fixed group of an outer projective involution in a special linear factor has two-part two. Thus \(a_0^{b_0}=(a_0^x)^{-1}\), giving \([a_0,b_0]=v\) with the convention \([r,s]=r^{-1}s^{-1}rs\). In particular \(a_0\) also swaps at \(v\).

But \([b_0,a_0]=b_0^{-1} b_0^{a_0}\) now has nontrivial simple projections on both factors at \(v\), whereas \(v\) has none. Thus \(b_0\) preserves at \(z\). It follows that \([a_0,b_0]=1\), making the swap of \(b_0\)'s factor by \(a_0\) impossible too. This argument needs no advance choice between the two values of \(b_0 b_0^t\).

The action of \(b_0\) at \(z\) now has order four on each side, thus nonsquare determinant. Also \(b_0^t b_0\in C_z\), since \(t\) inverts the preserving projective torus on both sides. Of \(z,zv\) only \(z\) belongs to \(C_z\), so
\[
                                (t b_0)^2=z .                     \tag{2}
\]
We use (2) to exclude involutions in this preserving determinant coset. If there were one, its two actions would be projective involutions, since the field groups have odd order. They would be conjugate to the two actions of \(t b_0\) by the inner groups, by determinant adjustment in each projective action. Thus it would be a \(D_z\)-conjugate of a member of \(t b_0 C_z\). But \(C_z=O(C_z)\times\langle z\rangle\), and modulo \(O(C_z)\) every member there has square \(z\). This proves the exclusion. A preserving involution with inner projective actions belongs to \(D_z C_z\), hence belongs to \(D_z\) by odd index. Consequently all preserving involutions at \(z\) lie in \(D_z\).

## 2. All involutions and generation

Every swapping involution at \(z\) is also a center. To see this, conjugate into a Sylow two-subgroup containing \(x,b_0\), which exists since \(x\) inverts \(b_0\). Using \(x\) for the identification of projective factors, every member of this Sylow subgroup induces maps without field powers. Indeed multiplying a swapping member by \(x\) leaves a two-element preserving both factors, and the field degrees are odd. For a swapping involution the two induced maps are inverse isomorphisms. Matching the determinant signs, conjugate by one of the two factors so the action agrees with that of \(x\) or \(b_0 x\). The simultaneous agreement follows from the inverse requirement. The remaining ambiguity belongs to \(C_z\). By Sylow conjugacy through the normal odd kernel \(O(C_z)\), the given involution is conjugate in \(H_z\) to one of
\[
                              x,\quad xz,\quad b_0 x,\quad b_0 xz .
\]
All four belong to \(D_v\) and are centers there by the first-case hypothesis. Together with §1 this proves that the involutions of \(H_z\) are centers, hence all involutions of \(G\) by the Sylow assertion of 17-pair. It also proves that every stable pair is conjugate to \(z,v\), since all noncentral involutions in \(D_z\) form a single class.

The graph on involutions with stable pairs as edges is connected. Every swapping pair has a common diagonal with an involution lying in both products, so it can be replaced by a path of two stable pairs. The full commuting graph is connected by Part II, e12:graph and e12:strong. Otherwise a component stabilizer would be soluble while containing a whole \(H_z\). Put \(Y=\langle D_z,D_v,D_k\rangle\), \(M=N_G(Y)\). The normalizer of \(E_0\) preserves the set of generating products. Every element of \(H_z\) can be adjusted by \(D_z\) to fix \(v\) by the single class there, giving \(H_z\le M\). Likewise \(H_v,H_k\le M\). The exchanges at \(z\) and \(v\) conjugate the three letters within \(M\). Thus the \(M\)-orbit of \(z\) contains all its stable neighbors and hence the stable neighbors of each of its members. Connectivity gives all involutions. Their normal closure is \(G\), proving \(M=G\) and \(Y=G\). In particular
\[
                               C_z\cap C_v=1 .                     \tag{3}
\]
Indeed an element centralizing \(D_z,D_v\) also centralizes \(D_k\), by an exchange in \(D_z\) carrying \(v\) to \(k\).

## 3. The torus orders

For \(h=z,v,k\) set
\[
          R_{h,1}=C_{A_h}(E_0),\qquad R_{h,2}=C_{B_h}(E_0),
             \qquad R_h=R_{h,1}R_{h,2}.
\]
Each individual torus has order \(a\), with central involution \(h\). The calculation of §1 applies to either choice of roots, since changing from \(a_0\) to the root on the other side only multiplies by \(v\) and takes inverses, and likewise for \(b_0\) with \(z\). Thus all order-four generators here preserve each individual factor at the opposite letter, and commute across the pair. The exchanges at the stable line \(E_0\) carry this statement to all three pairs. Odd-order elements automatically preserve the two factors. All these tori therefore normalize one another, since they centralize \(E_0\).

They in fact commute. For the pair \(z,v\) take \(c\) in the odd part of \(R_{v,1}\). Since \(t\in D_z\) interchanges the factors at \(v\), we have
\[
            c^{-1}c^t\in C_{D_z}(v)
                 = R_z\langle t\rangle .
\]
The equality follows from the sign argument for 19-fusion, §3, on the full torus. The element on the left is odd by commutation of its two factors, and thus belongs to \(R_z\). Every element \(e\in R_z\) centralizes it and preserves the two factors at \(v\). Consequently \(e\) fixes \(c\) and \(c^t\) individually, by unique odd representatives in each of the projected cyclic groups. This proves commutation with both odd tori, since \(t\) carries one onto the other. Together with the already proved order-four assertions this gives full commutation. Again the three pairs follow by transport.

Each \(R_{v,j}\) projects faithfully onto the full projective preserving torus of either plane at \(z\). First the projection is into the preserving torus, since it centralizes each actual \(R_{z,i}\) and no nontrivial field power has \(p^l\equiv\pm1\bmod a\), \(0<l<f\). If an element of \(R_{v,1}\) acts trivially on \(A_z\), then it acts trivially on \(B_z\) as well, since \(x\) interchanges those two and inverts \(R_{v,1}\) by its root action at \(v\). Thus the element lies in \(C_z\). But an exchange in \(B_v\) takes \(z\) to \(k\) and fixes this element. It lies in \(C_k\) too and is one by (3). This proves the assertion by the order \(a\) of the projective torus. All other choices follow in the same way.

Every member of \(C_z\) is in \(H_v\), since \(v\in D_z\), and preserves both its factors since \(C_z\) is generated by \(z\) and its odd part. It centralizes both of the full projective tori there, by the faithful images of \(R_{z,1}\). Thus it acts by the preserving linear torus on each side, using again \(p^l\not\equiv\pm1\bmod a\) for \(0<l<f\). The action on one side determines that on the other since \(C_z\) centralizes \(t\), which interchanges them. By (3) this embeds \(C_z\) in a cyclic group of order \(a\), giving \(|C_z|\le2d\) since its two-part is two.

On the other hand the odd part of \(R_v\) has order \(d^2\). Its projection into one projective torus at \(z\) has order \(d\). The kernel there acts trivially on the other side too since \(x\) interchanges those sides and inverts \(R_v\). Thus this kernel belongs to \(C_z\). The lower bound \(2d\) follows, proving
\[
            C_z=\langle z\rangle\times (C_z\cap R_v)_{\rm odd},
            \qquad |C_z|=2d,\qquad C_z\le R_v\cap R_k.            \tag{4}
\]
Every normal odd subgroup of \(H_z\) centralizes \(D_z\) by trivial intersection and normality. Conversely the odd part of \(C_z\) is normal there, proving (1).

Put \(T=\langle R_z,R_v,R_k\rangle\). It is abelian. In \(H_z\) it acts on the two plane groups by preserving projective tori with matching determinant signs, and the kernel is contained in \(C_z\). This gives an upper bound \(a^2|C_z|/2=a^3/4\). Already \(R_z R_v\) attains this bound. Its kernel on the two planes is \(C_z\) by (4), and its image contains the product of the two inner tori of order \(a/2\) each and \(b_0\)'s nonsquare determinant class. Hence
\[
            T=R_z R_v,\quad |T|=a^3/4,\quad
            T_2=\langle a_0,b_0\rangle\simeq C_4^2,\quad
            T_{\rm odd}= (C_z)_{\rm odd}\times(C_v)_{\rm odd}
                                        \times(C_k)_{\rm odd}.     \tag{5}
\]
Indeed the two roots have different squares giving a group of order sixteen. For the odd factors take the two kernels \((C_v)_{\rm odd},(C_k)_{\rm odd}\) inside \(R_z\), disjoint and of product order \(d^2\). The odd part of \(C_z\) is disjoint from \(R_z\) since \(Z(D_z)=\langle z\rangle\). This proves the last assertion. In particular \(C_G(T)=T\). A centralizing member lies in \(H_z\) and preserves its two factors because it fixes \(a_0\) of order four. It centralizes the full \(R_{z,i}\), so its actions belong to the same preserving torus pair and the order bound already reached applies.

## 4. Field automorphisms

The group \(M=C_G(E_0)\) is normalized by all exchanges and normalizes \(T\). The projection of \(M\) onto \(H_z/D_z\) is onto since \(v^{H_z}=v^{D_z}\). Let \(g\) be the order of the field image of \(H_z^+\) on the pair of factors, viewed as an ordered pair of exponents by identifying the factors by \(x\). This is odd. By (1), (4), the determinant analysis of 19-fusion and \(|M\cap D_z|=a^2\),
\[
                 [H_z:D_z]=4d g,\qquad [M:T]=4g.
\]
The image of \(M\) on the three pairs of plane labels under their three swap signs contains the independent vectors from \(x,t\). Thus the kernel \(M_0\) fixing all six labels has \([M_0:T]=g\), odd.

A member of \(M_0\) acts on each \(R_{h,j}\) by a power \(\pm p^e\) for the corresponding field exponent \(e\), by the two eigenvalues. The exponent can also be read on its faithful image in the projective torus at a different letter \(l\) on either side. There the power is \(\pm p^{e'}\) for the field exponent at that side. Thus \(e=e'\) modulo \(f\), by the same inequality for powers as above. In particular these six exponents agree. The image of \(M_0\) supplies the entire odd field image on the two factors at \(z\). Indeed \(M\) surjects onto \(H_z/D_z\), and passing first to its subgroup preserving the factors at \(z\) and then to \(M_0\) costs only powers of two. Therefore the field image of \(H_z^+\) is a simultaneous cyclic subgroup, of order \(g\mid f\).

This does not yet assert \(g=1\). The orders in (1) and (5) are independent of this residual field image. The intended next comparison uses the six generating special linear groups rather than requiring the field image to have been removed by a transfer at odd primes.
