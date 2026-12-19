# An even outer action at the small dihedral parameter

## 1. Two possible local groups

Let \(G\) be nonabelian simple, \(t\) an involution and \(H=C_G(t)\). Assume
\[
 L\triangleleft H,\quad L\simeq {\rm PSL}_2(q),\quad
 q=p^f\ge5,\quad q\equiv3,5\bmod8,\quad
          |C_H(L)|_2=2
\]
and assume the image of \(H\) in \({\rm Out}(L)\) is even. This is the other outer action at the parameters of [01 §2](01-eight.md). The ordinary comparison is [V. M. Sitnikov, *The Mathieu group \(M_{12}\)*, Theorem B, pp. 651–652](https://www.mathnet.ru/eng/mzm7389). We give a direct argument for the Sylow restriction, with no assumption as to the other simple groups of a given Sylow order.

Write \(O=O_{2'}(H)\). As in 01, \(C_H(L)=\langle t\rangle\times O\). In \(\bar H=H/O\) the action on \(L\) has kernel exactly \(\langle\bar t\rangle\). Since \(f\) is odd, the action contains \({\rm PGL}_2(q)\) with odd index \(g\mid f\) by [III.8](../../RankTwo/08-four-recognition.tex). Take the preimage \(H_0\) of \({\rm PGL}_2(q)\) in \(\bar H\). It contains the embedded \(L\) and is the fiber product of \({\rm PGL}_2(q)\) and the group \(H_0/L\) of order four over their determinant quotient of order two. Indeed the homomorphism to this product is injective by the trivial intersection of its two kernels, and the two orders agree.

The only inputs needed through [24](24-sylow.md) are the normal odd-index subgroup \(H_0\) in \(\bar H\) and this fiber product with central kernel \(\langle\bar t\rangle\). Thus for these two notes one can equally assume this description modulo \(O\).

Let \(S\) be Sylow at two in \(H\), identified with its image in \(H_0\). Write \(K=S\cap L\) in this identification. It is a four-group, and
\[
   E=\langle t\rangle K,\qquad K=\langle i,z\rangle,\qquad
   S=E\langle x\rangle,\qquad i^x=iz,\quad
             x^2=1\ \text{or}\ t .                               \tag{1}
\]
Indeed a projective Sylow group is dihedral of order eight by the two tori and inversion in \({\rm PGL}_2(q)\). The inner four is normal in it. Choose an outside reflection inducing an interchange of the two inner reflections. Its two lifts have the indicated squares according as \(H_0/L\) is elementary or cyclic. We call these the split and nonsplit cases, respectively, so in the split case \(H_0=\langle\bar t\rangle\times{\rm PGL}_2(q)\). In both cases
\[
                         Z(S)=\langle t,z\rangle,\qquad S'=\langle z\rangle .
\]
The three involutions of \(K\) are conjugate in \(H\). This follows from the projective conjugacy and lifting over the odd kernel. There is also a three-cycle on them in \(N_H(K)\) fixing \(t\), by the quaternion matrix calculation of [22 §1](22-dihedral.md) and Sylow conjugacy over \(K\). The pointwise centralizer of \(K\) in the projective group is \(K\) itself. Indeed in \({\rm PGL}_2(q)\) the full centralizer of the inner involution is dihedral and centralizing the second one leaves the four. Thus
\[
 |C_H(K)|_2=8,\qquad |N_H(K)|_2=16,\qquad
             {\rm Aut}_H(K)={\rm GL}_2(2).                       \tag{2}
\]
The same holds for every inner four transported to another involution centralizer of this type.

Use \(\mathcal T=t^G,\ \mathcal Z=z^G\). The two classes are distinct. In fact if \(S\) is Sylow in \(G\) then its central elements are fused only by its normalizer, and \(z\) is fixed there since it generates \(S'\). If \(S\) is smaller, a larger two-group normalizing \(S\) centralizes \(z\), whose centralizer therefore has too large a two-part for membership in \(\mathcal T\).

## 2. The local Sylow group is proper

Suppose \(S\) is Sylow in \(G\). As in [22 §1](22-dihedral.md), the action of its normalizer on \(Z(S)\) is trivial, so \(t,z,tz\) have three different classes. Thus no member of \(E\) except \(t\) can be in \(\mathcal T\). In the nonsplit case there are no involutions outside \(E\), impossible by isolation of \(t\) in its centralizer and [III.1](../../RankTwo/01-isolation.tex#L795).

In the split case the remaining involutions are \(x,xz,tx,txz\). The first pair and the second pair are each conjugate by \(i\). The transfer test of 22 §2 applied to the index-two subgroup \(\langle K,x\rangle\) forces \(x\in\mathcal T\), and applied to \(\langle K,tx\rangle\) forces \(tx\in\mathcal T\). Thus in
\[
                         E_*=\langle t,z,x\rangle
\]
there are five members of \(\mathcal T\), just one member \(z\) of \(\mathcal Z\), and \(tz\) of a third type. View this eight in a Sylow two-subgroup of \(C_G(x)\). It must contain the center there, since that subgroup has order sixteen and is nonabelian. Its derived involution is conjugate to \(z\), so is \(z\) itself. Consequently \(xz\sim tz\), impossible. This excludes the Sylow assumption.

Now take \(T\in{\rm Syl}_2(G)\) containing \(S\), and put
\[
                           Q=N_T(S).
\]
It has order 32. Indeed \(Q>S\), it fixes \(z\), and the stabilizer of \(t\) in \(Q\) is \(S\). Thus every element of \(Q-S\) interchanges \(t,tz\), and
\[
                K^\#\subset\mathcal Z,\qquad tK\subset\mathcal T .
                                                                  \tag{3}
\]
In particular the five possibilities in the preceding Sylow argument are no longer the fusion pattern inside \(E_*\).

## 3. The normalizer of order 32 in the split case

Suppose first \(x^2=1\). We prove that \(Q\) has exponent four, center and derived subgroup \(\langle z\rangle\), that it normalizes \(E\), and that \(T>Q\).

If \(Q\) interchanges the two eights \(E,E_*\) of \(S\), then one of \(x,tx\) is in \(\mathcal Z\) and the other is in \(\mathcal T\) by (3). Choose \(x\) in \(\mathcal Z\). The subgroup \(D=\langle i,x\rangle\) is dihedral of order eight and normal in \(Q\), since it is generated by the involutions of type \(\mathcal Z\) in \(S\). Write \(r=ix,\ s=i\), so \(r^2=z\). For \(y\in Q-S\), the calculation in 22 §2 gives \(y^2\in D\) and, after adjustment, \(r^y=r,\ s^y=sr,\ y^2=r\). Indeed \(Q/D\) has order four, the square in \(D\) cannot be a reflection, and the shift exponent is odd by interchange. Hence \(\langle r,t\rangle\) is precisely the subgroup of \(Q\) central modulo \(\langle z\rangle\). One can see this by taking the quotient, where \(\langle\bar y,\bar s\rangle\) is dihedral of order eight with \(\bar r=\bar y^2\) and \(\bar t\) an independent central generator. Also \(Z(Q)=\langle z\rangle\), since a central element belongs to \(C_Q(t)=S\) and is fixed on \(Z(S)\) by \(y\). Consequently \(\langle t,z\rangle\) is characteristic in \(Q\) as the involution subgroup of the second center. Then \(N_T(Q)=Q\), since the images of \(t\) in this four are already obtained in \(Q\), and \(C_T(t)=S\). Thus \(T=Q\). But \(ytD\) contains no involutions, as in the odd-shift calculation of 22 §2. Transfer into \(\langle yt,D\rangle\) fails. This excludes interchange.

Hence \(Q\) preserves both eights. By (3) and adjustment by \(x\) we may take \(i^y=i\) for \(y\in Q-S\). Adjusting by \(i\) we also have \(x^y=x t^\alpha\), with \(\alpha=0,1\). As \(y^2\) centralizes \(i\) and is in \(S\), it belongs to \(E\). Commuting with \(y\) puts it in \(K\). Since \(x^{y^2}=xz^\alpha\), multiplying \(y\) by \(t\) if necessary gives
\[
           t^y=tz,\qquad i^y=i,\qquad x^y=xt^\alpha,\qquad
                             y^2=i^\alpha .                     \tag{4}
\]

If \(\alpha=1\), \(Q'=\langle t,z\rangle\) is characteristic, so again \(T=Q\). There are no involutions in \(Q-S\), since the square of an element of \(yS\) equals \(i\) modulo \(\langle t,z\rangle\). We use transfer of \(T\to T/S\) at \(y\), of order four. Every conjugate of \(y\) in \(T\) has centralizer of order at most eight there. Indeed for any member of \(yS\) the commutator with \(t\) gives \(z\), and the commutator with \(x\) gives \(t\) modulo \(\langle z\rangle\). This gives at least four conjugates, by the action of \(\langle x,t\rangle\). For members of \(S\) of order four the two cosets are represented by \(ix,tix\) up to the factor \(z\); conjugation by \(i\) multiplies them by \(z\), and \(y\) changes them modulo \(\langle z\rangle\). This gives the same bound. Both \(C_T(y)\) and \(C_T(ix)\), \(C_T(tix)\) therefore have order eight, and are Sylow at two in their full centralizers. The former is \(\langle y,z\rangle\), with all three involutions in \(\mathcal Z\); the latter contain \(t\). They cannot be conjugate. Hence no conjugate of \(y\) lies in \(S\). In transfer the fixed cosets give the nontrivial image of \(y\) an odd number of times, while the even cycles give images of conjugates of \(y^2\) or of the identity, all trivial. This contradicts perfectness.

Thus \(\alpha=0\), and \(Q\) is the central product of \(\langle t,y\rangle\) and \(\langle i,x\rangle\), each dihedral of order eight with the same central involution \(z\). In particular \(Q'=Z(Q)=\langle z\rangle\). Suppose \(T=Q\). On \(Q/\langle z\rangle\), a four-dimensional binary space, there are nine nonzero vectors lifting to involutions. Indeed the square is the sum of the two products of coordinates in the displayed pairs, written as a binary exponent of \(z\), giving \(3^2+1-1=9\) nonzero zeroes. Each such vector has two lifts conjugate in \(Q\), and their centralizers in \(Q\) have order sixteen and derived subgroup \(\langle z\rangle\). For the last assertion the commutator form is the direct sum of two hyperbolic planes, and the perpendicular of a nonzero vector has a nonzero restricted form.

All the vectors lifting to \(\mathcal T\) form a single orbit of \(N_G(Q)\). First a fusion between two such lifts may be corrected to carry their Sylow centralizers in \(Q\) to each other, since these have the full order sixteen. It therefore fixes \(z\) by the preceding derived-subgroup calculation. In \(C_G(z)/\langle z\rangle\) the Sylow subgroup \(Q/\langle z\rangle\) is abelian, so fusion there is controlled by its normalizer through Sylow conjugacy. This proves the orbit assertion. The action has odd order and divides \(|{\rm GL}_4(2)|=20160\). In fact it preserves the hyperbolic square form and hence has order dividing 72. For an elementary count, a hyperbolic basis is chosen by nine choices of first singular vector, four singular partners of pairing one, and two orders on the singular pair in the complementary hyperbolic plane. Among the eight vectors pairing to one with the first vector, addition of that vector toggles the square. The complementary plane has two nonzero singular vectors by counting zeroes of the total form.

The orbit has size greater than one by \(t\sim ti\), and less than nine since \(i\in\mathcal Z\). It must have size three. In a transitive odd action on three letters the three unordered pairs are conjugate, and the pairing vanishes on one pair, represented by \(t,ti\). Hence the three vectors span a totally isotropic subspace, necessarily of dimension two. This includes their sum vector represented by \(i\), impossible. Thus \(T>Q\).

In particular \(N_G(E)\) has order divisible by 64 at two. The action of \(N_H(E)\) on \(E\) fixes \(t\) and gives the symmetric group on \(K^\#\) by (2). The element \(y\) in (4) supplies a translation \(t\mapsto tz\) fixing \(K\). Consequently all four translations of \(tK\) occur. Since \(E\) is Sylow in \(C_G(E)\) by (2), the stabilizer of the distinguished plane \(K\) in \({\rm GL}_3(2)\) gives equality
\[
              |N_G(E)|_2=64,\qquad {\rm Aut}_G(E)\simeq S_4 .
                                                                  \tag{5}
\]
Here the plane is distinguished by (3).

## 4. Excluding the nonsplit case

Suppose \(x^2=t\). All involutions of \(S\) are in \(E\), and (3) distinguishes the four \(K\). Thus \(Q\) normalizes both \(E\) and \(K\). Take \(y\in Q-S\) adjusted by \(x\) to centralize \(K\). Since \(x^y\) has square \(tz\), it has the form \(x i t^\alpha z^\beta\). Computing \(x^{y^2}\) and using \(y^2\in C_S(K)=E,\ [y^2,y]=1\) gives \(y^2\in i^\alpha\langle z\rangle\).

If \(T=Q\), use transfer at \(x\). The quotient \(Q/E\) is a four. Modulo \(z\) every member of each of the cosets \(xE,yE,xyE\) has the respective square
\[
                         t,\qquad i^\alpha,\qquad (it)^{1+\alpha}.
\]
Indeed \(E\) is central modulo \(z\) in \(Q\), with \([x,y]\equiv it^\alpha\bmod\langle z\rangle\). Exactly one of the last two cosets has trivial square modulo \(z\). Choose the map \(T/E\to C_2\) killing that coset and detecting \(xE\). It kills all involutions. Every conjugate of \(x\) in \(T\) is detected, since its square belongs to \(\mathcal T\) and the square of every element of the kernel belongs to \(\langle z\rangle\). Thus transfer at \(x\) gives a nontrivial value from the fixed cosets and the identity on all longer cycles. This excludes \(T=Q\).

For \(T>Q\), take a normal four in \(T\) as in 22 §2. It contains no member of \(\mathcal T\), since the centralizer in \(T\) of such a member would have order at least \(|T|/2>16\). By transfer a conjugate of \(t\) centralizes this four. In its involution centralizer every four missing \(\mathcal T\) is inner by (1) and (3). After conjugation we may thus take \(K\) normal in a Sylow subgroup of \(G\). In particular a Sylow subgroup of \(N_G(K)\) is Sylow in \(G\). The calculation in [24 §§1–2](24-sylow.md), using only (1)–(3) for this case, shows that this is impossible.

This proves the nonsplit exclusion subject only to that normalizer calculation. All quotient actions in §§1–4 have degree at most sixteen as binary vector actions on the indicated groups, apart from the initial projective calculations. The local lifts use odd-kernel Sylow conjugacy, including when \(O\) has order divisible by three. In particular lifting a three-cycle in (2) is an assertion about induced action, with no need to choose a lift of order exactly three.


