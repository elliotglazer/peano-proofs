# Pure field involutions with dihedral group of order eight

**Theorem PF.** Assume [32 (1)](../projective/32-field.md), with \(q=r^2,\ (q-1)_2=8\), and suppose the determinant projection of the action is trivial. Then \(G\) cannot be nonabelian simple. This includes \(q=9\). The proof uses no selection on proper sections, no hypothesis on the odd kernel and no bound on the order of a Sylow subgroup of \(G\).

[HS](HS.md) treats the other possibility at this two-part, after the exclusion of the mixed order-two lift in 32. The two arguments use the same elementary groups but different normalizers.

## 1. Common local data

Write \(H=C_G(t)\). We use the conclusions of [33 §§1–4](../projective/33-fours.md) and [38 §1](../projective/38-eight-labels.md). In the present case the field image has two-part two because \(r\equiv3,5\bmod8\). We have
\[
 \begin{split}
  J&\in{\rm Syl}_2(H),\qquad J=D\times\langle t,v\rangle,
           \quad D=\langle s,d\rangle,\quad |D|=8,\quad |J|=32,\\
  s^2&=d^2=1,\quad z=[s,d]=(sd)^2,\qquad A_0=Z(J)=\langle z,t,v\rangle,\\
  E_0&=A_0\langle s\rangle,\quad E_1=A_0\langle d\rangle,\qquad
        U_0=\langle z,s\rangle,\quad U_1=\langle z,d\rangle .
 \end{split}
\]
Here \(d\) is the second reflection, the conjugation is \(a^g=g^{-1}ag\), and the choice of \(v\) among the lifts of the field involution will be specified in each case. Write \(\mathcal T=t^G\), and call its elements labels. We use the following facts throughout.

1. The elementary groups of order sixteen in \(J\) are exactly \(E_0,E_1\). In \(E_i\) the stabilizer of \(t\) induced by \(H\) acts as the full linear group of \(U_i\), fixing the complementary plane of 33 (1). We have \(C_G(E_i)=E_i\times O(C_G(E_i))\). Indeed its Sylow subgroup at two is \(E_i\), by putting any two-subgroup there containing \(E_i\) into \(J\) by \(H\) and using the centralizers of these two elementary groups. Use central Sylow transfer. Consequently in \(N_G(E_i)\) modulo this odd group the kernel on \(E_i\) is exactly \(E_i\). Any normal two-subgroup of this quotient is in the image of every Sylow subgroup. We do conjugations inside that quotient and read the equalities among elements of a chosen Sylow subgroup there as exact equalities in the Sylow lift.
2. By 33 §4, \(N_G(J)\) induces the action of \(N_G(A_0)\) on \(A_0\), fixes \(z\) and is transitive on \(A_0\cap\mathcal T\). Its point stabilizer at \(t\) acts by inner automorphisms on \(J\). Indeed the automorphisms fixing \(z,t\) act by a two-group on \(A_0\), and on \(J/A_0\) they fix the unique nonzero vector without involution lifts. The remaining kernel acts by central shifts and is also a two-group. The inner action is already induced by a Sylow subgroup of the stabilizer. Thus the two-part of \(|N_G(J)|\) is \(32|A_0\cap\mathcal T|\). Any Sylow subgroup there through \(J\) acts transitively on these two or four labels by its point stabilizer order.
3. In each case a group \(R\) will contain \(J=C_R(t)\) normally, with \(W=Z(R)\le A_0\) a four and displacements \([t,-]\) identifying \(R/J\) with a subgroup of \(W\). Write \(N=N_G(R),\, O_R=O(C_G(R))\). Then \(C_G(R)=W\times O_R\): \(C_G(J)\) is the product of its central Sylow subgroup \(A_0\) and its odd complement, and the two-elements centralizing \(R\) within \(A_0\) are precisely \(W\). An element of \(N\) fixing \(t\) normalizes \(J\), hence after correction by \(J\) centralizes \(J\). It then acts trivially on \(R/J\) by the displacement formula. Its odd part centralizes \(R\), since it acts on each coset of \(J\) by a shift of two-power order. This proves \(N_t=J O_R\).

By [31 §1](../projective/31-transfer.md), in a global Sylow subgroup \(P\) the classes of labels with centralizer order 32, called **full** classes, are odd in number. Each nonzero homomorphism \(P\to\mathbf F_2\) vanishes on a full class. We will use that \(C_P(a)\simeq J\) for every full label \(a\).

## 2. Row II

In this paragraph choose \(v\) to be the other label in \(A_0\) and put \(w=tv,\ W=\langle z,w\rangle\). The labels in \(E_0\) are \(t,v\), those in \(E_1\) are \(t,v,vd,vzd\), after naming the indices as in 33. The induced actions have orders twelve and 24, respectively. In particular \(N_G(E_1)\) induces the symmetric group on its four labels.

Take \(R\) Sylow in \(N_G(J)\) through \(J\). It has order 64. Pick \(x\) interchanging \(t,v\), preserving both \(E_i\) by their unequal counts. We may arrange
\[
                       [s,x]=1,\qquad [d,x]=w .
\]
For the first, \(x\) preserves \(U_0\): the stabilizer of \(t\) on \(E_0\) is also that of \(v\), so its commutator space \(U_0\) is preserved. On \(E_1\), \(x\) preserves the pair \(vd,vzd\). Thus the two commutators are determined up to independent \(z\)-shifts, removed by multiplying by \(d,s\). The square \(x^2\) centralizes \(J\) and commutes with \(x\), hence lies in \(W\). With \(e=td\), \(R/W\) has basis \(s,e,x,t\), with only pairings \([s,e]=z,\ [x,t]=w\) nontrivial. Thus \(Z(R)=R'=W\).

Take a Sylow subgroup of \(N_G(E_1)\) through \(R\). It has order 128 and so normalizes \(R\). It is transitive on the four labels and therefore contains \(b\) sending \(tW\) to \(eW\). The label pairs in those two cosets have products \(w,z\), respectively, so \(b\) interchanges \(z,w\). For \(z,w\) the subspaces of \(R/W\) with commutators in their lines are the two indicated planes. They are exchanged by \(b\). Each therefore has two nonzero singular vectors (vectors with square-one representatives). Replacing \(x\) by \(xt\) if necessary makes \(x^2=1\). Now \(b\) exchanges \(tW,eW\) and \(sW,xW\). We obtain
\[
                 R=\langle s,e\rangle\times\langle x,t\rangle
                         \simeq D_8\times D_8 .
\]

The orbit of \(tW\) in \(N\) is just \(tW,eW\). Indeed \(t\) has commutators in one central line, so the only other candidate cosets are \(sW,xW\) (there is no nonzero vector with commutators confined to \(\langle zw\rangle\)). Both are unlabelled by \(E_0\) and \(b\). Its stabilizer is \(R O_R\) by §1, since the two labels there are \(R\)-conjugate. Thus \(P=R\langle b\rangle\) is Sylow in \(N\).

The subgroup \(R\) is characteristic in \(P\). Indeed an intersection with a different automorphic image would give an index-two subgroup of \(R\) normal in \(P\). Its derived group is \(W\): on the hyperplane in \(R/W\) the scalar form with \(z,w\) both taking value one cannot vanish by nondegeneracy in dimension four. A form selecting just one coordinate cannot vanish either, since the other one would vanish by the interchange. This forces the other automorphic image to have the same derived group \(W\), and hence to centralize it, impossible since \(C_P(W)=R\). By normalizer growth \(P\) is Sylow in \(G\).

The four labels in \(tW,eW\) form one full class. No involution in \(W\) is a label by centralizer size. An involution outside \(R\) has centralizer of order at most 16 in \(P\): its action exchanges the two planes modulo \(W\), so at most four fixed vectors occur there and each has at most two fixed lifts. This bound suffices. For a mixed vector with nonzero singular coordinates in both planes the centralizer in \(R\) is the product of the two centralizing fours in the dihedral factors. If its centralizer in \(P\) has order 32, the center of that centralizer lies in the product of the two fours since outside elements move \(W\). Modulo \(W\) the fixed subspace of the interchange on that product has dimension at most one, and the fixed subgroup in \(W\) has order two. The center therefore has order at most four, excluding \(J\). Thus there is only the one full class. The linear form on \(R/W\) taking value one on \(t,e\) and zero on \(s,x\) is invariant under \(b\) and kills \(b^2W\), since the latter is fixed by the interchange. It extends to \(P\), contradicting transfer.

## 3. Row I and cyclic row III

First consider row I. Choose \(v\) to be the field lift fixed on \(E_0\) by its full automizer, as in [H4 §1](HSFour.md). The one on \(E_1\) is \(vzt^\omega\) for some bit \(\omega\). The action on \(E_i\) is the symmetric group on the four labels \(tU_i\).

We can choose \(R\) Sylow in \(N_G(J)\) through \(J\) of order 64 preserving both \(E_i\). Indeed in a Sylow subgroup of \(N_G(E_0)\) through \(J\), of order 128, normalizer growth supplies at least 64 normalizing \(J\). This gives \(R\) and an element \(x\in R\) sending \(t\) to \(tz\). It fixes both \(v,vzt^\omega\), so \(\omega=0\). By multiplying by \(d,s\) arrange that \(x\) centralizes \(D\).

In the cyclic option of row III, let \(v\) denote the nonlabel called \(c\) in 38 §1. The action of \(N_G(J)\) on \(A_0\) is cyclic regular on \(tW\), where \(W=\langle z,v\rangle\). The action on each \(E_i\) is again \(S_4\), fixing \(v_i=v z^i\) with two label orbits \(tU_i,tv_iU_i\). Its translations on the first orbit fix \(U_i,v_i\) pointwise. In a Sylow subgroup of \(N_G(J)\) through \(J\) choose a generator modulo \(J\) acting as
\[
                 t^b=tv,\qquad v^b=vz,\qquad s^b=d,\qquad d^b=s.
\]
The first two formulas specify the choice of cyclic generator. It interchanges the two elementary groups because their intrinsic fixed vectors differ. It sends \(U_0\) to \(U_1\) by taking differences of labels in an orbit. Thus the last two formulas can be obtained by multiplying by \(s,d\). In this case put \(R=J\langle b^2\rangle,\ x=b^2\).

In both cases \(W=\langle z,v\rangle\), \(x\) centralizes \(D,W\), and \(x^2\in W\). We have
\[
    |R|=64,\qquad Z(R)=W,\qquad
    R/W=\langle s,d,t,x\rangle W/W,\qquad [s,d]=[t,x]=z
\]
with no other nontrivial pairings. Write \(I=C_N(W)\). We have \(I_{tW}=R O_R\). For row I this follows from §1 since the only labels in \(tW\) are \(t,tz\). In the cyclic case a stabilizer normalizes \(J=C_R(t)\) since \(W\) is central in \(R\). The action of \(N_G(J)\) on \(A_0\) fixing \(W\) gives only \(t,tz\) as well. In row I \(N_{tW}=R O_R\), and in the cyclic case \(N_{tW}=R O_R\langle b\rangle\).

For either index, \(R\) lies in a Sylow subgroup of \(N_G(E_i)\) of order 128 and is normal in it. We detail the choice of signs in the two such groups. For index zero, use a three-cycle \(\sigma\) in the point stabilizer cycling \(z,s,zs\), in the quotient from §1. Modulo \(B_0=\langle z,v,s\rangle\) we may arrange
\[
           x^{\sigma^2}\equiv f x,\qquad f=x^\sigma
\]
by replacing \(x\) by \(xt\) if necessary. Indeed all these lifts belong to the normal inverse image of the translations in the quotient, so may be read in the chosen Sylow subgroup. This inverse image centralizes \(B_0\), and \(x^{\sigma^2}\) and \(f x\) have the same effect on \(E_0\). Multiplication of \(x\) by \(t\) toggles their difference in \(E_0/B_0\). The element \(d\) conjugates \(\sigma\) to its inverse modulo \(E_0\), and \(E_0\) acts trivially on the translation preimage modulo \(B_0\). As \(x^d=x\), this gives \(f^d\equiv f x\bmod B_0\). In particular
\[
           d^f=d x s^\epsilon w_0,\qquad w_0\in W .
\]
Squaring gives \(x^2=z^\epsilon\). Thus \(f^2=s^\epsilon\). Comparing the squares of \(f x,x^{\sigma^2}\) gives \([x,f]=1\). We have also \(t^f=ts\), and \(f\) fixes \(s,W\).

In row I do the same at index one. The lift of \(xW\) chosen there may initially be \(xt^\eta\) modulo \(W\). The new element \(g\) fixes \(d,W,xt^\eta\), takes \(t\) to \(td\), and sends \(s\) to \(sxt^\eta d^{\epsilon+\eta}w_1\) with \(w_1\in W\) and binary exponent. In fact \(\eta=0\). To verify this, work on \(R/W\), on which any subgroup of \(N/(R O_R)\) in this row acts freely at \(tW\) by §3. For \(\eta=1,\epsilon=0\), applying \(g\) then \(f\) to \(tW\) gives \((tsd x)W\) and the whole orbit includes \(sW\). Explicitly the successive images starting with \(t\) under \(g,f,g\), modulo \(W\), are \(td,tsd x,s\). This is impossible since \(sW\) has no labels. If \(\eta=1,\epsilon=1\), switch the roles of \(E_0,E_1\) and use \(xt\) for \(x\), which interchanges the two signs. In the cyclic case we can take \(g=f^b\), so there is no sign mismatch, since \(x^b\in xW\).

Absorb \(w_0\) in \(x\), keeping \(f,g\) unchanged. The actions on \(R\) now read
\[
 \begin{array}{c|cccccc}
    &s&d&t&x&W&\text{square}\\ \hline
   f&s&d x s^\epsilon&ts&x&\text{fixed}&s^\epsilon\\
   g&s x d^\epsilon w&d&td&x&\text{fixed}&d^\epsilon .
 \end{array}                                                      \tag{1}
\]
For the cyclic case, the changes to the original \(x=b^2\) give
\[
      b^2=x t^\rho k,\quad k\in W,\qquad x^b=x w,\qquad
                     w=z^\kappa v^\rho,                            \tag{2}
\]
by \(t^b=tv,\ v^b=vz\), where \(\kappa\) is the \(v\)-coordinate of \(k\).

The group acting on \(R/W\) preserves the square form \(ij+k'\ell+\epsilon\ell\) at \(s^i d^j t^{k'} x^\ell W\). It is hyperbolic with nine nonzero singular vectors, as in [H4 §3](HSFour.md). The orbit of \(tW\) has size at most seven, since \(sW,dW\) have no labels. On \(R/W\) the two transformations (1) generate order four for \(\epsilon=0\) and order six for \(\epsilon=1\). Indeed they are involutions whose product has order two or three respectively, and their orbits at \(tW\) are
\[
   t,ts,td,tsdx\quad\hbox{or}\quad t,ts,td,tx,tsx,tdx
\]
modulo \(W\). Thus the order of \(I/(R O_R)\) equals four or six respectively. In row I the same holds for \(N/(R O_R)\), since its order is a multiple of the displayed orbit size and at most seven. In the cyclic case \([N:I]=2\) by the action on \(W\) fixing \(z\) and (2).

## 4. The Sylow lifts for (1)

Calculate in \(N/O_R\), using the same symbols for the images. Lift the indicated Sylow subgroups to actual Sylow subgroups \(P_0\) of \(N\) containing \(R\) and, in the cyclic case, \(b\). All relations within those two-groups are preserved by the lift.

For \(\epsilon=0\), the group over \(I\) is generated by \(R,f,g\) with \([f,g]\in\langle W,x\rangle\). Indeed the commutator lies in \(R\) and centralizes \(s,d,x\) by (1). In the cyclic case adjoin \(b\) by (2) and \(f^b=g,\ g^b=f^{b^2}\). For \(\epsilon=1\) in row I take just \(R,f\). For the cyclic case with \(\epsilon=1\), the coset of \(h=f^g\) in \(I/(R O_R)\) is fixed by \(b\) since it is the unique member sending \(tW\) to \(txW\), which are both fixed by \(b\). By (1), \(t^h=t x z\). Comparing \(t^{h^b}\) with \(t^h\) gives \(\rho=0\): the conjugation by \(b\) contributes \(w\), but an adjustment in \(R\) can contribute only a factor from \(\langle z\rangle\). The same calculation with \(s,d\) gives \(s^h=d z,\ d^h=s\) up to factors in \(\langle z\rangle\), since \(w\) has trivial \(v\)-coordinate. Adjust by \(s,d\) and by \(x\) to arrange
\[
    s^h=d,\quad d^h=sz,\quad t^h=tx,\quad [h,x]=[h,W]=1 .
\]
Applying this twice, \(h^2=xsd\,l\) for \(l\in W\), since \(h^2\in R\) with commutators \(z\) against all of \(t,s,d\). The remaining relation is \(h^b=h u\) with \(u\in\langle W,x,s,d\rangle\), since \(h^b\) centralizes \(x\). Take \(P_0\) over the group generated by \(R,h,b\).

The first four rows of the check in §8 give characteristicity of \(W\) in \(P_0\). For row I it is \(Z(P_0)\). In the cyclic case the two elements of \(W-\langle z\rangle\) are precisely the involutions with two conjugates including themselves and no square root. Hence \(C=C_{P_0}(W)\) is characteristic. For \(\epsilon=1\) the group \(R/W\) is the unique elementary sixteen in \(C/W\): an element outside it would have a rank-two change on it by (1) or by the action of \(h\), leaving an intersection of dimension at most two.

For \(\epsilon=0\) put \(B=\langle W,x\rangle,\ U=\langle B,s,d,f,g\rangle\). We have \(C=U\langle t\rangle,\ |U|=128,\ Z(U)=B\) and \(U/B\) elementary. The center assertion follows by commuting successively with \(s,d\) in (1). The two elementary groups \(\langle B,s,f\rangle,\langle B,d,g\rangle\) of rank five generate \(U\), and no elementary group of that rank in \(C\) leaves \(U\). Indeed an element of \(tU\) fixes only \(W\) on \(B\), and fixes the plane spanned by \(sB,dB\) on \(U/B\), in which \(sdB\) has no involution lift. Thus the rank is at most \(1+2+1\) when the group leaves \(U\). This recovers \(U,B\) intrinsically in \(C\). The fixed plane of \(tU\) on \(U/B\) has inverse image \(B\langle s,d\rangle\), and the kernel in \(C\) on that inverse image modulo \(W\) is exactly \(R\), by the two shifts by \(x\) in (1).

In both signs \(R\) is characteristic in \(P_0\). By normalizer growth \(P_0\) is Sylow in \(G\). The transfer tests of §8 exclude all these cases.

## 5. Transitive row III

We are left with row III in which \(N_G(J)\) induces the translations of the four \(tW\) on \(A_0\), writing \(v\) again for the nonlabel called \(c\) in 38 §1. Set \(v_0=v,\ v_1=vz,\ W=\langle z,v\rangle\). At \(E_i\) the automizer is transitive on \(tU_i\langle v_i\rangle\), has order 48 and fixes \(v_i\). Its action modulo \(v_i\) is the symmetric group on the four label images. The two lifts of any translation of the plane have the same action on \(U_i\), since the kernel acts trivially there by 38 §1. The shift functional on \(U_i\) associated to each translation is equivariant for \({\rm GL}(U_i)\). It is either identically zero (pure) or the alternating pairing (twisted), as follows also from the fixed functionals at a nonzero vector. The full translation preimage in the automizer is a normal two-group.

Take \(R\) Sylow in \(N_G(J)\) through \(J\), of order 128. It centralizes \(W\) since its point stabilizer is \(J\), its action is the translation group, and it preserves the two \(E_i\) by their distinct intrinsic \(v_i\). Choose \(x,y\) with \([t,x]=z,[t,y]=v\). Let \(e_i\) equal 0 for pure and 1 for twisted at \(E_i\). As in [42 §2](../projective/42-four.md), independent adjustments by \(s,d\) give
\[
 [s,x]=v^{e_0},\quad [s,y]=1,\qquad
 [d,x]=[d,y]=v^{e_1}.                                             \tag{3}
\]
Indeed at \(E_1\) the element \(v\) is \(z\) modulo \(v_1\), and the remaining linear part fixing \(z\) shifts \(d\) by at most \(z\), with the corresponding assertion at \(E_0\). The actions on \(J\) commute and square to identity. Thus \(x^2,y^2,[x,y]\) belong to \(A_0\), the squares to \(W\) by commutation with \(x,y\) respectively. The commutator lies in \(W\) by comparing \(y^2,(y^x)^2\), since replacing \(y\) by \(yt\) changes the square by \(v\). Adjust \(x,y\) by \(t\) to make them commute, using the two independent shifts \(z,v\).

If exactly one of the actions is twisted, [PureMixed](PureMixed.md) obtains a dihedral quotient of order eight in the normalizer and excludes the resulting Sylow possibilities. This leaves the following two cases.

## 6. Two twisted actions

Use [42 §§2–4](../projective/42-four.md) starting with its formula (1), which is exactly (3) for the two twists. We specify where its additional hypotheses stop being necessary. The proof of the three intrinsic lines and of the \(S_3\)-action uses just the two twists and Sylow normalizers. The proof of (4) there uses the point stabilizer and the order of \(J\), as in §1 here. Consequently at the end of its §3 we have \(R\) characteristic in a global Sylow subgroup \(P\) of order 256. This is before invoking the extra involution in \(N_G(W)\). We allow **any** \(b\in P-R\), choosing the Sylow at \(W\) to fix \(z\) and interchange \(v,zv\). Thus \(b^2\in R\), with no prescribed value.

Use the generators \(u_0,u_1,u_2\) and their actions in 42 (2)–(3). The calculations giving 42 (5)–(7) still apply: they use only that \(b\) squares to the identity **on \(R/W\)**, automatic since \(R'=W\). In particular the orbit of \(tW\) cannot be stabilized by \(b\) because that gives centralizer order greater than 32 for \(t\). The involution cosets in its branch have representatives \(t u_1^\alpha u_2^\beta\). The shift must be fixed by interchange of the two coordinates, so both coordinates are one. The other two cosets, being fixed, cannot be labelled. The action on the three branches and the known statuses of \(s,ts\) give 42 (6), and applying \(b\) twice to \(s\) gives 42 (7).

If any involution occurs outside \(R\), use it as \(b\). The rest of 42 §4 applies, including the final contradictory transfer. To handle the other possibility, replace \(b\) by right multiples in \(R\). The generators \(s,t\) first allow removal of the \(z\)-shift at \(u_0^b\) and of the \(v\)-coordinate at \(u_1^b\) after \(u_2\). The latter adjustment is possible since \(t\) inverts \(u_2\) and \(u_2^2=zv\), and \(t\) fixes \(u_0\). Then \(u_1,u_2\) remove both central shifts at \(t^b\), and \(u_0\) removes the \(z\)-shift at \(s^b\) without affecting \(t^b\). Thus all remaining options are
\[
 \begin{split}
  &(z,v,u_0,u_1,u_2)^b=(z,zv,u_0v^a,u_2z^i,u_1z^j v^k),\\
  &t^b=t u_1u_2,\qquad s^b=s u_1t v^\ell,\qquad b^2\in R .
 \end{split}                                                      \tag{4}
\]
At §8 the fusion test gives the stable quotient \(P/R\) whenever the outside coset has no involutions. Transfer excludes that case too.

## 7. Two pure actions

Now take \(e_0=e_1=0\) in (3). Put \(B=\langle W,x,y\rangle\). The group \(R/W\) is elementary of dimension five. For each central line, the vectors with all commutators in it form respectively
\[
 \begin{array}{c|ccc}
    &z&v&zv\\ \hline
  &\langle s,d,x\rangle&\langle y\rangle&\langle xy\rangle
 \end{array}                                                      \tag{5}
\]
modulo \(W\), by (3). Thus \(Z(R)=R'=W\), \(N\) fixes \(z\) and preserves \(B\) and \(BD=C_R(B)\). The stabilizer of \(tW\) in \(N\) is \(R O_R\) by §1. Write \(\Gamma=N/(R O_R)\), acting faithfully on \(R/W\) and regularly on the orbit of \(tW\).

Take \(f\) lifting the translation by \(s\) at \(E_0\) as in [HP §2](HSPure.md). Here are the details which replace the use of a determinant generator. The three-cycle in the point stabilizer sends \(x\) to \(f\) in the translation preimage, and fixes \(y\) modulo \(\langle W,s\rangle\) by the two-lift observation in §5. Hence \(y^2\in\langle v\rangle\) and \(f\) centralizes \(y\). Since \([d,f]\in x E_0\), commuting with \(y\) excludes a \(t\)-coordinate. We have \(d^f=d x s^\epsilon w_0\) for \(w_0\in W\), so \(x^2=z^\epsilon,\ f^2=s^\epsilon\). The second conjugate of \(x\) and \(fx\) centralize \(y\), hence agree modulo \(\langle W,s\rangle\). The same square comparison as in §3 gives \([x,f]=1\).

At \(E_1\), use \(xy\) for \(y\), now obtaining \((xy)^2\in\langle vz\rangle\). Thus \(y^2=v^\epsilon\). The same \(x\) gives the same sign at \(E_1\). Absorb \(w_0\) into \(x\) after taking the two lifts. We obtain exactly (1), now with both \(f,g\) also centralizing \(y\), and \(w\in W\) arbitrary.

The square of a representative of the coset \(t+i s+j d+k x+l y\) modulo \(W\) equals
\[
                  z^{ij+(1+\epsilon)k}v^{(1+\epsilon)l}.            \tag{6}
\]
Since \(t\) is outside \(BD\), this bounds the regular orbit in (5). For \(\epsilon=0\) there are just four possibilities, already occupied by the subgroup generated by \(f,g\), so \(\Gamma\) has order four and fixes \(W\) pointwise. For \(\epsilon=1\) there are twelve possibilities. The subgroup generated by \(f,g\) in \(\Gamma\) has order six with the orbit described after (2). It maps isomorphically to the induced group on \(BD/B\) by (1). Thus \(|\Gamma|=6\) or 12.

In the latter case let \(\gamma\) be the nonidentity element of the kernel on \(BD/B\), of order two and central in \(\Gamma\). Then \(\gamma\) takes \(tW\) into \(tB/W\), since the shift of \(t\) on \(R/B\) is fixed by both transvections on \(BD/B\). The choices \(tW,txW\) already occur under the group of order six. Thus the shift is \(y\) or \(xy\) modulo \(W\). If \(\gamma\) interchanged \(v,vz\), it would interchange \(yW,xyW\) by (5), impossible since \(\gamma^2=1\). Therefore in all cases \(N\) centralizes \(W\). The case of order twelve is excluded in [PureAxis](PureAxis.md), including its possible Sylow extensions of unbounded order.

When \(\epsilon=0\) or when \(|\Gamma|=6\), take a Sylow subgroup \(P_0\) of \(N\) over \(R\). For \(\epsilon=0\) this is generated in \(N/O_R\) by \(R,f,g\), with \([f,g]\in B\) since the commutator centralizes \(B,s,d\) and belongs to \(R\). For order six take \(R,f\). In both cases \(W=Z(P_0)\) as checked below. In the latter case \(R/W\) is the unique elementary group of order 32 in \(P_0/W\), since \(f\) has rank-two change on it. In the former case recover \(U=\langle B,s,d,f,g\rangle\) and \(B=Z(U)\) as in §4. The two generating elementary groups now have rank six, and an elementary group leaving \(U\) has rank at most \(1+2+2\), using the fixed dimensions of \(tU\) on \(B\) and \(U/B\). The kernel on \(B\langle s,d\rangle/W\) recovers \(R\) again. Thus \(P_0\) is Sylow in \(G\), contradicting §8.

## 8. Fixed checks and replay

Use [field_four.py](field_four.py), [hs_four.py](hs_four.py), [hs_pure.py](hs_pure.py) and [hs_fusion.py](hs_fusion.py) in this directory with Python and NumPy. The command is

~~~text
python -B -X utf8 field_four.py
~~~

Use normal forms in ascending bit order as in [HF §§4–5](HSFours.md), with right conjugation by each new high generator. The extension test checks that the prescribed images give an automorphism, its square is conjugation by the prescribed square, and the square is fixed. Thus no group satisfying the relations is lost. The table of a centralizer records the multiset of triples consisting of element order, centralizer order there and number of square roots there. The code uses only equality of this invariant as a necessary test for a centralizer of order 32 to be \(J\).

For §§3–4 the initial generator order is \(z,v,x,s,d,t\), followed by \(f,g\) for sign zero or \(f\) for sign one. For cyclic sign one use \(h\) instead of \(f\), and in both cyclic signs add \(b\) last. In sign zero use all four \(w\) of (1) and all eight commutators in \(\langle W,x\rangle\), also all four \(k\) of (2) when cyclic. In cyclic sign one use the two \(w\in\langle z\rangle\), all four \(k,l\) separately and all 32 choices of \(u\). For §7 the initial order is \(z,v,x,y,s,d,t\), followed by \(f,g\) or just \(f\). In sign zero use \(w\in W\) and all sixteen commutators in \(B\). These are the resulting table counts and complete lists of least class representatives passing the necessary full-class test.

| Branch | Sign | Tables | Possible representatives |
|---|---:|---:|---|
| I | 0 | 8 | 32, 34 |
| I | 1 | 1 | 16, 18, 32, 34, 36, 38, 48, 50 |
| Cyclic III | 0 | 8 | 32 |
| Cyclic III | 1 | 16 | 32, 40, 42 |
| Pure III | 0 | 16 | 64 |
| Pure III, normalizer quotient of order six | 1 | 1 | 64, 68, 72, 76, 96, 104 |

The center or square-root assertions used for characteristicity in §§4 and 7 are checked on each table. The \(t\)-bit is checked to be a homomorphism by every multiplication entry. It takes value one on every candidate except \(16,18\) in sign one of row I. These are \(d,dv\), already unlabelled at \(E_1\). This proves the transfer contradictions.

For (4) use the bit order \(z,v,u_0,u_1,u_2,t,s,b\) and run the five bits and all 128 possible squares. Eight consistent tables have an outside involution and eight do not. On each of the latter eight, apply [HF §5](HSFours.md) with constant initial marking. In detail, enumerate centric subgroups up to conjugacy by maximal subgroups, use the necessary tests from that section for the local fusion generators, and require a linear form on \(P/\Phi(P)\) to preserve the resulting invariant colors in every retained subgroup. There are 147 centric representatives and three retained of orders \(256,128,64\). The basis of \(P/\Phi(P)\) has representatives \(8,64,128\) and the surviving nonzero mask is \(4\), the last coordinate. This means \(P/R\) is stable under all required fusion, contradicting transfer as in HF.

The fixed computations in this proof use groups of order at most 512. [PureAxis](PureAxis.md) uses table orders up to 1024 and then a separate variable-order argument. All larger-group choices in the reductions are within subgroup, coset and element tables of the input group.
