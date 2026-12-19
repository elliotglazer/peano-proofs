# A class representative of a shared linear involution

Use the conclusions of [Shears](Shears.md), [Overlap](Overlap.md), and [Shared](Shared.md). In this note suppose that **every shared involution has the linear action**. Thus its points form the nonzero part of a totally isotropic subspace of its difference space for the second alternating pairing. The neighborhood of a class vector \(v\) means \(\mathcal O\cap X_v\), including \(v\). Two points are incident when each lies in the other's neighborhood.

**Theorem.** There are class involutions \(x,y,z,\sigma\) such that \(x,y,z\) generate an elementary group of rank three with all its nonidentity members in the class and this whole elementary group lies in the core of each of its nonidentity members. Moreover
\[
                   \sigma\in Q_y\cap Q_z-Q_x,\qquad [\sigma,x]=1 .
\]
In particular in \(\Gamma=M_x/Q_x\) the image \(t\) of \(\sigma\) is a shared involution in \(D_v\cap D_u\), with \(v,u\) the vectors of \(y,z\). This is the existence statement needed in the all-linear case. We give a direct proof using the invariant cubic.

## 1. A common lift for every member of an intersection

For distinct incident \(v,u\), let \(y,z\) be class lifts in \(Q_x\), and put
\[
                   S=X_v\cap X_u,\qquad K=D_v\cap D_u .
\]
Here \(x,y,z\) lie in the cores of one another. Their span \(A\) is elementary of rank three. Each \(Q_a\) for \(a=x,y,z\) normalizes \(A\) and acts on \(A\) by all additions with center \(a\), by nonsingularity of its commutator pairing. These three groups induce all of \(\mathrm{GL}(A)\), so every nonidentity member is in the class and has \(A\) in its core. In particular all permutations of the three chosen basis members can be induced in this normalizer.

We have
\[
          K=\pi_x(Q_y\cap Q_z)
            =\operatorname{Ann}_{D_v}(S/\langle v\rangle),\qquad
          \dim K=w-\dim S ,                                             \tag{1}
\]
where \(\pi_x:M_x\to\Gamma\) is the quotient. Indeed \(Q_y\cap Q_z\) is elementary of rank \(w+1\) by the maximal-intersection result at \(y\), and it contains \(x\), so centralizes \(x\). Its image lies in \(K\) and the kernel has rank \(1+\dim S\). Conversely every element of \(K\) acts by adding multiples of both \(v\) and \(u\) on \(S\), hence fixes \(S\) pointwise. The annihilator in (1) has dimension \(w-\dim S\). This proves equality. For distinct points of intersection in the opposite direction, if \(K\ne1\), the linear action of any of its nonidentity members implies incidence by Shared (1).

## 2. If the class representative does not exist

Assume for contradiction that there are no data of the theorem. If \(v,u\) are incident and \(p\in X_v\cap\mathcal O\), then \(p\in X_u\). Otherwise take a lift \(r\in Q_x\cap Q_y\) of \(p\) with \(r\notin Q_z\). Interchange \(x,z\) while fixing \(y\) by §1. The image of \(r\) belongs to \(Q_z\cap Q_y-Q_x\), as required. Thus incident points have the same neighborhood.

It follows that the neighborhoods partition \(\mathcal O\) and are sets of the form \(P^\#\) for subspaces \(P\). Indeed distinct members are incident, so their sum is another point in the neighborhood by the point additions. We call the subspaces the parts of the partition. They have common dimension at least two, by transitivity, the existence of a shared involution from Overlap, and the linear hypothesis giving incidence. They are totally singular. There is more than one part, since \(\mathcal O\) spans the nonsingular \(V\).

If \(v\in P^\#,\ u\in R^\#,\ P\ne R\), then
\[
                 D_v\cap D_u=1,\quad X_v\cap R=X_u\cap P=0 .             \tag{2}
\]
The first assertion follows from incidence for shared involutions and the second from the partition.

## 3. No commuting pair across different parts

We claim that no nonidentity members \(s\in D_v,\ t\in D_u\) can commute in (2). Suppose first that they do. Then \(t\) preserves \(P\), since \(D_{tv}\) contains \(s\) and \(tv\) must belong to \(P\). Likewise \(s\) preserves \(R\). If \(tv\ne v\), then \(s\) is shared at \(v,tv\), so by the linear action it is shared also at \(v+tv\). For each \(p\in R\) at least one of these three points \(q\) is perpendicular to \(p\). Then
\[
                         (s-1)p\in X_q\cap R=0
\]
by the difference property of \(D_q\). Thus \(su=u\), which implies \((u,v)=0\) by freeness on duals for \(D_v\). But this yields \((t-1)v\in X_u\cap P=0\), a contradiction. Therefore \(tv=v\), and by symmetry \(su=u\).

Put \(A=(D_v)_u,\ B=(D_u)_v\). These are both nontrivial under the supposition of commutation. Both are proper since the entire point group fixes just its own line. They centralize one another, as they normalize each other and have trivial intersection. Moreover
\[
                         [D_v,B]\le A,\qquad [D_u,A]\le B .
\]
For \(d\in D_v,\ b\in B\), the commutator lies in \(D_v\) since \(B\) normalizes it. It centralizes \(A\) automatically. To see that it belongs to \(A\), observe that it also centralizes \(b\) if \(b\ne1\). Indeed it is a product of \(d\) and its conjugate by \(b\) in the elementary abelian \(D_v\), so \(b\) swaps its two factors. The commuting-pair conclusion then puts it in \(A\). This pointwise argument suffices for the subgroup inclusion. The other assertion follows by symmetry.

For fixed \(d\in D_v-A\), the map \(b\mapsto[d,b]\) from \(B\) into \(A\) is an injective homomorphism. It is a homomorphism since \(B\) centralizes \(A\), and the kernel is trivial by the commuting-pair conclusion. Interchanging the two point groups gives the reverse order inequality, so the map is onto. Therefore conjugation by \(B\) on \(D_v\) fills \(d+A\) for **every** \(d\notin A\). It follows that \(f_v\) is constant on each such coset.

Also \(f_v|_A=0\). Indeed if \(a\in A\) fixes \(u\), it preserves the totally singular \(X_u\). If \(f_v(a)=1\), then Overlap (1) forces \(X_u\le v^\perp\) since every difference on \(X_u\) is singular. But \(X_u=X_u^\perp\), so this gives \(v\in X_u\), contrary to (2). Thus the function \(f_v\) is invariant under all translations by \(A\) on its entire domain. Its third polarization has \(A\) in its radical, impossible by Shears. This proves the claim.

## 4. A whole singular fiber

It follows that \(D_v\) acts freely on every point \(u\) outside \(P\). Any involution of \(D_v\) fixing \(u\) would normalize \(D_u\), and hence fix a nonidentity member there by parity. This contradicts §3.

Take an exterior point \(u\perp v\). Such a point exists by taking a different part of dimension at least two. The map \(v^\perp\to D_v\) by pairing with \(E_v=X_v/\langle v\rangle\) has kernel \(X_v\). The image \(\alpha\) of \(u\) is nonzero. In its fiber there are \(2^{w-1}\) singular vectors by adding members of \(X_v\) to toggle the norm. The orbit of \(u\) under \(D_v\) is contained in this fiber by the difference property, and fills the singular vectors since \(|D_v|=2^{w-1}\). In particular \(u+v\) is a class point.

This proves that the sum of any two distinct perpendicular class points is a class point. Within a part that was already known, and between different parts the preceding argument applies. Now if \(0\ne a\in X_v\cap u^\perp\), the vector \(u+a\) belongs to the same singular fiber and therefore is a class point. It is perpendicular to \(u\), so their sum \(a\) is a class point. Thus
\[
                              X_v\cap u^\perp\le P .
\]
The left side has dimension \(w-1\). On the other hand some nonidentity member of \(D_v\) is shared by Overlap. It belongs also to \(D_p\) for another \(p\in P\), hence fixes \(P\) pointwise since it acts there by additions at both centers. This gives \(\dim P\le w-1\). Consequently \(P=X_v\cap u^\perp\) and \(\alpha\) is the unique nonzero member of the annihilator of \(P/\langle v\rangle\). It must be shared and hence \(f_v(\alpha)=0\).

But \(\alpha\) then fixes \(u\). In the notation of Tensor (2), write \(u=\lambda v+a_\alpha+b\) with \(b\in E_v\). Its difference under \(\alpha\) is \((b,a_\alpha)v=f_v(\alpha)v\), by alternation and the norm of \(u\). This contradicts freeness on exterior points. The contradiction proves the theorem.

## 5. Checks and source comparison

The [pinned existence statement](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S11Basic.lean) asks for a class representative in the other point core, exterior to \(Q_x\), with the generated group strictly larger than its initial point group. Here the representative is even in the two indicated cores, and the two projected point groups are distinct by their distinct fixed lines. This bypasses the [commuting-pair analysis](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S111BMain.lean) and the [subsequent isolation condition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S111CMain.lean) by using the nondegenerate cubic polarization.

The step from different parts to (2) needs the all-linear assumption. In §3 equality of the two subgroup sizes is derived twice with the roles interchanged, not by an assumption on paired suborbits. The possible value of the cubic on the zero coset has to be checked independently before drawing the radical conclusion. Finally the existence of a common lift in (1) does not assert it is a class member. The contradiction in §§2–4 is needed for a representative of that kind.

Inputs include [Shears](Shears.md), SHA-256 **F2C348772D9EB7CE636F10A115E97D30BF13B76530C6E1477A55645558ED11A1**, [Overlap](Overlap.md), **46F43A0DE298A9844AEF4EC30E3F9A7C6BD88D430AB2A63205B56C94E3F6A23D**, [Shared](Shared.md), **CCC716C8B3C2BDEDD37A114A0BFF827866002E4D23887F385ACECE072417711E**, and [Tensor](Tensor.md), **D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272**.
