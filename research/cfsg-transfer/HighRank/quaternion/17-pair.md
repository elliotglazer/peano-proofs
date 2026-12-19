# Two conjugate factors sharing their central involution

We use only universality from [01-crossings](01-crossings.md) in this note. The two-factor case was isolated in [05](05-blocks.md)–[06](06-three.md) with additional transfer assumptions. The argument here begins after that reduction, and does not assume the two factors generate a subgroup of index two in the involution centralizer.

At \(z\in\mathcal Z=z^G\) let \(A_z,B_z\) be the two conjugate components in its block, with \(z\) their common unique involution. Put
\[
     H_z=C_G(z),\qquad D_z=A_z B_z,\qquad C_z=C_G(D_z).
\]
Write \(\sigma_z:H_z\to\mathbb F_2\) for the permutation on the two factors. The stabilizer of their block is exactly \(H_z\), by the common central involution and uniqueness of the block of an attached involution. In particular \(\sigma_z\) is onto since the two factors are conjugate. Every involution centralizing even one of the two is attached to this block, and its entire centralizer lies in \(H_z\). Thus any other center in \(\mathcal Z\) centralizes neither of the two factors.

Call a pair of distinct commuting centers \(z,x\) a crossing. It is a swapping crossing at \(z\) if \(\sigma_z(x)=1\). We will prove existence and reciprocity of swapping crossings. The two simple quotient possibilities for each factor are \({\rm PSL}_2(q)\) with \(q\ge5\) odd and \(A_7\), as in 01-crossings. In particular the outer automorphism group is abelian. An odd central kernel on a factor is allowed.

## 1. A choice of exchange

Suppose \(x\) is an involution normalizing one factor \(A=A_z\), acting nontrivially. There is an element \(s\in A\) such that
\[
               s^2=z,\qquad s^x=s^{-1},\qquad
                     sx\text{ is }A\text{-conjugate to }x.          \tag{1}
\]
The first two relations give \(x^s=xz\). They were proved in [01-crossings, §2](01-crossings.md). To check the extra choice it is enough to arrange that the actions of \(sx,x\) on the simple quotient are conjugate by the inner group. Indeed their conjugated ratio then belongs to \(A\) and induces the identity there by perfectness. Thus it is central in \(A\). Modulo \(O(A)\) it can only give the central sign \(z\), which \(s\) can remove. Two involutions in the same coset \(xO(A)\) are conjugate by \(O(A)\) by Sylow conjugacy.

For a linear projective action use the anticommuting representative of 01-crossings. Its product with the trace-zero representative of \(x\) is again nonscalar with scalar square and the same determinant class. Two such projective involutions with matching determinant class are conjugate by a determinant-one matrix, by scaling to the same characteristic polynomial and adjusting determinant in the general linear centralizer. For a field involution, first move the action to the pure field operation \(\phi\) on the quadratic extension as there. An element \(s\) chosen there satisfies \(s s^\phi=1\) on the special linear cover. The corresponding semilinear involution \(s\phi\) has a basis of fixed vectors by the fixed-basis calculation in that note. The determinant of the basis matrix is in the fixed field by \(\det s=1\). Rescaling one basis vector over that field makes the determinant one.

On \(A_7\), for an inner involution take the other member of a regular four-group on the same four letters. The lifts of the two double transpositions anticommute. Their product projects to another double transposition. For \((12)\) use \((12)(34)\) and for \((12)(34)(56)\) use \((13)(24)\), with anticommutation as in 01-crossings. The products have again one or three transpositions, respectively. These cycle types are single \(A_7\)-orbits since an odd element centralizes each representative. This proves (1).

## 2. There is a swapping crossing

First \(H_z\) has odd index. In fact take \(S\) Sylow at two in \(H_z\). Its intersection with \(D_z\) contains a Sylow two-subgroup in each factor, by normality of \(D_z\) and normality of the factors there. If \(x\in\mathcal Z\cap Z(S)\) were different from \(z\), then \(x\) would preserve the factors individually, since a swap cannot fix the noncentral elements of either Sylow subgroup. Its nontrivial action on each factor cannot fix a full Sylow subgroup. This is the fixed-group calculation of [01-crossings, §2](01-crossings.md) and [05-blocks, §3](05-blocks.md), including the triple transposition on seven letters. Therefore \(N_G(S)\le H_z\) and normalizer growth proves the assertion.

Suppose every crossing preserves both factors at both ends. At a crossing put \(E=\{1,z,x,y\}\) with \(y=zx\), and \(D=C_G(E)\). Applying (1) at both ends puts \(y\) in \(\mathcal Z\) and gives all six permutations on \(E^\#\).

The three signs \(\sigma_z,\sigma_x,\sigma_y\) agree on \(D\). Otherwise the image of \(D\) in \(\mathbb F_2^3\) is permutation invariant and contains all weight-two vectors, by adding a vector with two different coordinates to a transposed vector. Choose \(g\in D\) interchanging the factors at \(z\) with \(\sigma_x(g)\ne\sigma_y(g)\). Take \(s\in A_z\) as in (1) for \(x\), and set
\[
                      u=s^{-1}s^g\in D_z .
\]
The two factors of this product commute and each squares to \(z\). Thus \(u\) is an involution, and \(x\) centralizes \(u\) by inversion on each factor. Moreover
\[
                 \sigma_x(u)=\sigma_y(g)+\sigma_x(g)=1,
\]
since \(u=(g^{-1})^s g\) and \(s\) exchanges \(x,y\). But \(xu\) is conjugate to \(x\). Indeed (1) holds also for \(s^{-1}=zs\) since \(x\sim xz\) by \(s\), which centralizes \(s\) itself. It holds for \(s^g\) by conjugating (1) by \(g\). We can therefore choose one element of \(A_z\) and one of \(B_z\) giving the two separate corrections \(s^{-1}\) and \(s^g\) on the left of \(x\) under conjugation. Their product gives both corrections at once since the factors commute. Thus \(xu\in\mathcal Z\), a distinct center commuting with \(x\) and interchanging the factors there. This is a contradiction.

For completeness the local equality implies transfer to \(G\). To compare \(\sigma_i(g),\sigma_j(g)\) for \(g\in H_i\cap H_j\), first take \(i,j\in\mathcal Z\) with \(ij\) odd. There is a conjugator between them in \(\langle ij\rangle\) centralizing \(g\). For \(ij\) of order \(2d\), its involution power \(w\) commutes with both and with \(g\), and \(iw\) is a center, conjugate to \(i\) or \(j\) by the dihedral formula. Then \(w\) is a center too, by the four-group property for \(i,iw\). If \(i\ne j\), \(w\) differs from both, since equality with one would make the original pair commute and force the other to be the identity. The comparison follows at both crossings with \(w\). The transported signs therefore agree on all intersections. The transfer of \(\sigma_z\) from \(H_z\) to \(G\) restricts on \(H_z\) to its odd index multiple by the coset cycles, impossible by perfectness of \(G\).

## 3. Reciprocity and the common diagonal

Take a swapping crossing \(z,x\) with \(\sigma_z(x)=1\). The group
\[
               \Delta=\{a a^x:a\in A_z\}
\]
is perfect. Its simple quotient is the same as that of \(A_z\), and its center is odd since the unique central involution in \(A_z\) maps to one. In more detail the kernel is central, as follows by projection to each simple coordinate. The center of the image is exactly the image of the center, by the same simple projection. The group \(\Delta\) is normal in \(H_x\cap H_z\), as it is the commutator subgroup of \(C_{D_z}(x)\). Modulo \(Z(D_z)\) the fixed subgroup lies on the diagonal and \(\Delta\) covers it, proving this last equality.

On either factor at \(x\) the action of \(\Delta\) is by inner automorphisms since it is perfect. The action cannot be trivial. Indeed take \(a\in A_z\) with \(a^2=z\). Then \(v=a a^x\) is a nonidentity involution in \(\Delta\), centralizing \(a\). If \(\Delta\) centralized even one factor at \(x\), then \(v\) would be attached there, giving \(a\in H_v\le H_x\). But \(x\) takes \(a\) to the opposite factor and \(a\) is noncentral. Thus both actions are nontrivial. A proper normal subgroup of a quasisimple group is central. Comparing simple orders now gives the full inner action on each side.

If \(z\) preserved either factor at \(x\), its induced automorphism there would centralize the full inner group since \(z\) centralizes \(\Delta\). The centralizer of the inner group in the automorphisms of a centerless simple group is trivial. By perfectness \(z\) would centralize that factor, impossible. Therefore \(\sigma_x(z)=1\) too. The two diagonals, one constructed at each end, coincide. Indeed both are normal in the common centralizer. The one just constructed acts nontrivially on the other, whose simple coordinate at \(x\) is full. Thus their commutator is noncentral in the latter by projection, giving containment by quasisimplicity, and conversely.

We have proved the existence of a reciprocal swapping pair without using the common-centralizer lifting hypothesis again. The element \(zx\) has not been assumed to be a center. For any \(v=a a^x\) as above one has \(x^a=xzv\). This identity distinguishes the two possible products \(xv,xzv\) even when they have the same action on the simple quotient of a factor.
