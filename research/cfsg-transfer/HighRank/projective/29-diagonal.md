# A diagonal outer involution at the larger dihedral parameters

## 1. The square test

Let \(G\) be finite nonabelian simple, \(t\) an involution, \(H=C_G(t)\), \(O=O_{2'}(H)\). Suppose \(H/O\) has a normal odd-index subgroup \(Y\) equal to the fiber product of \({\rm PGL}_2(q)\) with either \(C_4\) or \(C_2^2\) over their common quotient of order two. The projective map uses the determinant class, and its kernel in \(Y\) is \(\langle\bar t\rangle\). Assume \(q\) odd and \(q\equiv\epsilon\bmod8\) with \(\epsilon=1\) or \(-1\). These are the two cases arising from an actual normal simple \({\rm PSL}_2(q)\) with centralizer of two-part two and outer action of even order but odd field projection, by the calculation in [23 §1](23-even.md).

Put \(n=(q-\epsilon)_2\ge8\). The projective group has a dihedral Sylow group
\[
               \langle r,s\rangle,\quad |r|=n,\quad
               r^s=r^{-1},\qquad z=r^{n/2}.
\]
Choose \(s\) an inner involution, so the inner dihedral group is \(\langle r^2,s\rangle\). These formulas follow from the split or nonsplit torus as in [22 §1](22-dihedral.md), now retaining both determinant classes. Identify \(S\in{\rm Syl}_2(H)\) with its image in \(Y\). The involution \(z\) will always denote the lift in the inner group. The center of \(S\) is \(\langle t,z\rangle\), and \(S'=\langle r^2\rangle\) on the inner coordinate. Indeed the second coordinate is abelian and the projection onto the dihedral group is onto. Thus the involution \(z\) is characteristic. Write \(\mathcal Z=z^G,\ \mathcal T=t^G\). As in 23, they are distinct whether or not \(S\) is Sylow in \(G\).

If \(S\) were Sylow in \(G\), \(t,z,tz\) would have distinct classes by the normalizer action on \(Z(S)\). Every inner involution is conjugate to \(z\) in \(H\), by odd lifting. Hence the preimage in \(S\) of the inner dihedral group contains no member of \(\mathcal T\) except \(t\). In the cyclic case there is no other involution in \(S\), giving the isolated-involution contradiction of 23. In the split case each outer reflection is conjugate to \(rs\) under rotations, and the lifts have representatives \(rs,trs\). Transfer into the two index-two subgroups generated respectively by \(\langle r^2,s\rangle\) with \(rs\) or \(trs\) forces both representatives into \(\mathcal T\). As in 23 §2 the eight on \(t,z,rs\) then has five members of \(\mathcal T\), one of \(\mathcal Z\), and \(tz\) of a third type. In a Sylow subgroup at \(rs\) containing the eight, the center is contained in the eight since the two-rank is three. The derived involution there is thus \(z\), so \(rsz\sim tz\), impossible.

Take \(T\) Sylow in \(G\) through \(S\), and \(Q=N_T(S)\). Then \([Q:S]=2\) and every member of \(Q-S\) interchanges \(t,tz\), since \(Q>S\) and \(C_T(t)=S\). This excludes the cyclic case completely. There \(t\) is a square in \(S\) from an outside reflection, but \(tz\) is not. A root of \(tz\) must have odd determinant label, so project either to a reflection or to \(r^j\) with \(j\) odd. Neither has square \(z\) since \(4\mid n/2\).

## 2. The first larger normalizer in the split case

Now \(S=\langle t\rangle\times\langle r,s\rangle\). Take \(y\in Q-S\). Write
\[
           r^y=r^a t^\beta,\qquad
           s^y=s r^e t^\gamma,\qquad
           t^y=tz ,
\]
with \(a\) odd. Indeed elements of order \(n\) project to generators of the cyclic rotations, and the two images must still generate modulo \(Z(S)\).

If \(e\) is odd then \(\beta=0\) by applying the action twice to \(s\), since \(y^2\in S\). Replacing \(r\) by \(r t^\gamma\) arranges that \(s^y=sr^e\). Thus the new dihedral factor is normal in \(Q\), its involutions all in \(\mathcal Z\), and multiplying any of them by \(t\) gives class \(\mathcal T\). Here the outer reflection has been identified with the image of \(s\) and the class assertions follow from \(t\sim tz\) and conjugacy of the inner involutions. As in the odd-shift calculation of [22 §2](22-dihedral.md), \(Q\) modulo that dihedral factor has order four. A cyclic quotient would make \(y^2\) belong to the other coset of the dihedral factor in \(S\). This possibility requires a check independent of transfer, since \(Q\) need not be Sylow. Write \(y^2=r^k t^\lambda\), the reflection possibility excluded by \(a^2\ne -1\bmod n\). On arranging \(a=1\) or \(1+n/2\) by multiplying by \(s\), one has
\[
                   2k=(1+a)e,\qquad (a-1)k=\lambda n/2
                         \pmod n .                                \tag{1}
\]
Thus \(k\) is odd. In either case \(Z(Q)=\langle z\rangle\), and the involution subgroup of the second center of \(Q\) is \(\langle z,t\rangle\). Indeed every member of \(Q-S\) acts by an odd shift on the reflections modulo \(z\); every member of \(S\) central modulo \(z\) is a rotation times a power of \(t\), since \(4\nmid2\). Therefore \(N_T(Q)=Q\), since \(\langle z,t\rangle\) is characteristic and the two images of \(t\) are already obtained. Thus \(Q=T\). Transfer now excludes the cyclic quotient by the argument of 22 §2, and in the elementary quotient it gives the contradiction from the odd-shift case there.

For even \(e\), \(\gamma=0\) since \(s^y\in\mathcal Z\) and \(t\) times any inner involution is in \(\mathcal T\). Adjust \(y\) by a rotation to centralize \(s\). Then \(y^2\in\langle r,t\rangle\), since the exponent of the action of \(y^2\) on rotations is \(a^2+\beta n/2\equiv1\bmod4\). Commutation with \(s,y\) gives \(y^2\in\langle z\rangle\). Multiplying by \(t\) allows \(y^2=1\). We have
\[
      a^2+\beta n/2=1\bmod n,\qquad
      Q'=\begin{cases}\langle r^2\rangle&\beta=0,\\
                        \langle r^2,t\rangle&\beta=1 .
          \end{cases}
\]
Put \(K=\langle z,s\rangle,\ E=\langle t,K\rangle\). The inner normalizer at \(t\) gives \(S_3\) on \(K\) by 22 (3). The element \(y\) translating \(t\) by \(z\) and fixing \(K\) gives all four translations by conjugation. In particular a Sylow subgroup of \(N_G(E)\) induces the translations, and its commutator subgroup contains \(K\), a four of \(\mathcal Z\). Neither displayed \(Q'\) contains such a four. Hence \(T>Q\). If \(\beta=1\), the involutions in \(Q'\) generate \(\langle t,z\rangle\), which again forces \(T=Q\). Consequently \(\beta=0\).

After replacing \(y\) by \(ys\) if necessary, \(a=1\) or \(1+n/2\). Replacing \(r\) by \(rt\) in the latter case makes \(y\) commute with this new \(r\) as well. Hence
\[
     Q=\langle r,s\rangle *\langle t,y\rangle
\]
is a central product of dihedral groups of orders \(2n\) and eight. The inner four \(K\) is unchanged. This is a necessary restriction. The argument to this point does not exclude larger Sylow groups in this split case.
