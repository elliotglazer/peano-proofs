# Local exceptions at odd primes

The ordinary finite transfer rules allow a search for the planes, line normalizers and maximal subgroups in a table. They give no reason for two possible answers to be equal. This paper handles that issue for the small-rank steps in the Feit–Thompson argument. The same lemmas about automorphisms and central products can be used at odd primes of groups of even order when their stated action hypotheses hold.

A **line** has order \(p\), a **plane** is elementary abelian of order \(p^2\), and rank is maximum elementary abelian dimension at the indicated prime. A plane is maximal in a group if it has no extension there to an elementary abelian subgroup of order \(p^3\). Write \(X^\#=X\setminus\{1\}\), \(X^g=g^{-1}Xg\). All groups below are finite.

## 1. Transfer and the exceptions

Use [finite interpretation](General.md), [induction on finite families](Induction.md), [local calculations and coprime action](LocalGroups.md) §§1–2 and [field operations](Fields.md). Here is the precise application.

* All subgroups and their normalizers, elementary rank, Sylow tests, complements, candidate characteristic subgroups, orbits, transporter cosets and configurations of distinct maximal subgroups belong to the finite family for one input table. Tests of characteristicity use all automorphisms, a subset of the permutations of the subgroup. Maximality of a plane tests extensions of it, independently of the largest plane or subgroup elsewhere.
* Induction involving quotients is on the sections \(D/N\) of that table. The action on every section used is obtained by restricting or descending a specified automorphism group. Such an action can be retained as a list of maps even when the kernel grows. A further subgroup or quotient is represented by inverse images. For the lemma on central elements of order \(p\), retain the full automorphism set of the section when stating the induction assertion. The proof only uses images of liftable automorphisms in a child. Thus the stronger induction assertion is applicable and no lifting of an arbitrary automorphism is required.
* In the transitivity proof the pair of maximal invariant subgroups with largest bad intersection is chosen among pairs of masks for the **same** \(G,A,q\). Its test includes the whole finite transporter. The subsequent chain of acting groups has length at most \(|G|\). Cyclic group powers and normalizer growth use only the initial element and subgroup lists. Section 3 uses a conjugation operator in dimension at most two, and the power to which its difference operator vanishes can be bounded by \(2|P|\) in a \(p\)-group \(P\). No unbounded search for an eigenvector is needed. The two-dimensional tame action in §2 splits over the degree-two field extension. Other weights below require splitting a prime-order polynomial away from its characteristic, so a degree at most that prime suffices.

For example, in the section induction list all sections of order at most \(j\) together with the checked hypotheses and the witnesses or conclusions available for each. In an orbit or weight calculation record the completed rows and the traces of the operations defining them. With the supplied traces, each verification is bounded, and existence of the next checked prefix is the induction formula. This is the application of \(I\Sigma_1\) used throughout. The exceptional mathematical deductions below include a cyclic center, a unique normal plane, a maximal plane inside a higher-rank group and a maximal overgroup problem with no distinguished line.

## 2. What is detected by the elements of order \(p\)

Here \(p\) is odd. A noncyclic \(p\)-group \(R\) has a normal plane. Take a largest cyclic normal subgroup \(D\) and the inverse image \(J\) of a central line of \(R/D\). If \(J=D\langle x\rangle\), then \(x\) acts on \(D\) by a unit of order dividing \(p\). On a cyclic group of order \(p^a\) such a unit is \(1\bmod p\), and for \(a\ge2\) is \(1\bmod p^{a-1}\) by the binomial formula. Thus \([D,x]\) is central of exponent dividing \(p\). Also \(x^p\in D^p\), since otherwise \(J\) is cyclic. The \(p\)-power map on \(J\) is a homomorphism onto \(D^p\), by the class-two formula at odd \(p\). Its characteristic kernel of order \(p^2\) is the required plane.

An automorphism \(d\) of prime order different from \(p\) fixing every order-\(p\) element of \(R\) is trivial. Otherwise take a minimal invariant \(L\) on which \(d\) acts nontrivially. Then \([L,d]=L\), since if the differences were fixed by \(d\), iterating \(d\) would give each difference order dividing \(|d|\). Both \(L'\) and \(L^p\) are proper characteristic subgroups and fixed pointwise. Conjugations by \(y^d\) and \(y\) agree on each of them, making both central in \(L\). The commutators thus have exponent dividing \(p\), so the \(p\)-power map is a homomorphism. Every difference \(y^{-1}y^d\) has \(p\)-th power 1, contradicting generation. By Cauchy's theorem the kernel on the order-\(p\) elements in any automorphism group is a \(p\)-group.

Call \(R\) narrow here if it has rank at most two or has a maximal plane. For every odd order \(J\le\operatorname{Aut}(R)\) of a narrow group we claim
\[
                  J'\ \text{is a }p\text{-group},\qquad
                  r\mid |J|,\ r\ne p\text{ prime}\ \Rightarrow r<p .
                  \tag{1}
\]

**Rank at most two.** Use the characteristic sections
\[
 Z_0=\Omega_1 Z(R),\qquad
 V=\{x\in R:[x,R]\le Z_0,\ x^p=1\},\qquad V/Z_0 .
\]
Here \(\Omega_1\) on an abelian group denotes its subgroup killed by \(p\). The class-two formula proves closure of \(V\). The two elementary abelian sections \(Z_0,V/Z_0\) have dimensions at most two. Indeed if \(Z_0\) has dimension two then \(V=Z_0\). If it has dimension one the commutator pairing on \(V/Z_0\) is alternating with values in \(Z_0\), and in dimension at least three two independent vectors would commute, extending the central line to rank three.

The common kernel on the two sections is a \(p\)-group. A coprime element in it fixes \(V\) pointwise by the fixed-difference argument above. If \(R\) is cyclic, or \(Z_0\) a plane, this fixes all elements of order \(p\). Otherwise choose a normal plane \(L\). It lies in \(V\), since the \(p\)-action on it is unipotent and its commutators form at most its fixed line. All order-\(p\) elements of \(C_R(L)\) lie in \(L\), so the coprime element centralizes \(C_R(L)\). Its differences on \(R\) lie in this fixed subgroup by the action on \(L\), giving the claim.

An odd subgroup of \(\mathrm{GL}_2(p)\) containing \(p\)-elements fixes a line. Two different Sylow \(p\)-subgroups would fix different lines, and in the basis of those lines would be the two full unipotent groups. The product of the upper, lower and upper elementary matrices with entries \(1,-1,1\) has order four. Thus there is only one Sylow \(p\)-subgroup and the action is triangular. Its derived group is a \(p\)-group. In the coprime case the projective image of order \(n>1\) acts on the lines over \(\mathbb F_{p^2}\), each nonidentity element fixing exactly two. Count pairs of a nonidentity element and a fixed line. For representatives of the line orbits with nontrivial stabilizers of sizes \(d_i\) this gives
\[
                         \sum_i(1-1/d_i)=2-2/n .
\]
Since each \(d_i\ge3\) and \(d_i\le n\), there are exactly two such orbits, both singleton. The original subgroup is diagonal over the extension and abelian. A trivial projective image is immediate. These arguments in dimensions one and two give the derived assertion in (1), and every odd prime divisor of \(p^2-1\) is smaller than \(p\).

**Higher rank with a maximal plane \(A\).** The central subgroup \(Z_0\) is a line in \(A\). This plane cannot be normal. Indeed a rank-three elementary group would centralize \(A\) in rank at least two, because \(\mathrm{GL}_2(p)\) has \(p\)-part \(p\). Those fixed elements would have to lie in \(A\), forcing \(A\) into the rank-three group.

Choose a characteristic subgroup \(D\) of largest order with \([D,R]\le Z(D)\). If \(C_R(D)>Z(D)\), take in \(C_R(D)\) the inverse image \(L\) of the subgroup of \(C_R(D)/Z(D)\) fixed by \(R\), nontrivial modulo \(Z(D)\) by orbit counting. Then \(DL\) is characteristic, larger and still has \([DL,R]\le Z(D)\le Z(DL)\). Thus \(C_R(D)\le D\). Set \(T=\{d\in D:d^p=1\}\), a characteristic subgroup by the class-two formula, with \([T,R]\le Z(T)\). An automorphism of coprime order fixing \(T\) fixes \(D\) by the order-\(p\) test, then fixes \(R\) since its differences lie in \(C_R(D)\). Hence the kernel on \(T\) is a \(p\)-group.

For \(a\in A\setminus Z_0\), the group \(C_T(a)\) equals \(Z_0\). It contains \(Z_0\) by self-centralization of \(D\) and is contained in \(A\) by maximality. If it equalled \(A\), then \(Z_0\le Z(T)\le A\). Either \(Z(T)=A\) or \([A,R]\le Z(T)=Z_0\), both making \(A\) normal. Now the characteristic series \(T_0=T,\ T_{i+1}=[T_i,R]\) has all nontrivial factors of order \(p\). At each nontrivial term \(T_i\), normality gives \(Z_0\le T_i\). The differences by \(a\) attain \(|T_i|/p\) distinct values there, and \(T_{i+1}<T_i\) by nilpotence. The common kernel on the factors is a \(p\)-group by fixed differences up this series and the kernel calculation on \(T\). Thus even the full automorphism group has derived group a \(p\)-group here, and all its coprime elements have order dividing \(p-1\). This proves (1).

## 3. The Sylow subgroup with one normal plane

**Theorem.** Let \(R\) be a nonabelian \(p\)-group of rank at most two for odd \(p\). Suppose an odd \(p'\)-group \(F\) acts on \(R\) with \([R,F]=R\). Then \(p\ge5\) and
\[
       R=E Z(R),\quad |E|=p^3,\quad \exp E=p,\quad E\text{ nonabelian},
       \quad E\cap Z(R)=Z(E)=\Omega_1 Z(R)\cong C_p,\quad
       Z(R)\text{ cyclic}.                                      \tag{2}
\]
Every element of order \(p\) lies in \(E\).

This includes the exact [low-rank Sylow conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L662-L671). In an odd group with solvable Sylow normalizer and \(R\le N_G(R)'\), take \(F\) a Hall \(p'\)-complement there. The image of \(R\) in \(RF/[R,F]\) is a perfect \(p\)-group since that quotient is a direct product. Thus \([R,F]=R\). For the theorem itself it is enough to have no nontrivial \(F\)-trivial elementary abelian quotient of \(R\).

**A central calculation.** Suppose a \(p\)-group \(D\) of rank at most two has every order-\(p\) element central. Put \(A=\Omega_1 Z(D)\). Then \(D/D^p\) is elementary abelian of order \(|A|\), and any automorphism has the same characteristic polynomial there as on \(A\).

For abelian \(D\), put \(D_i=p^i D\) in additive notation. The maps \(D_i/D_{i+1}\to D_{i+1}/D_{i+2}\) by \(p\) are onto, with kernels the successive sections of \(A\cap D_i\). Multiplication of the characteristic polynomials along these exact sequences proves the assertion. In the nonabelian case \(|A|=p^2\) by §2 and \(D/A\) is noncyclic. The \(p\)-th power of a lift maps every elementary abelian subgroup of \(D/A\) injectively into \(A\) by the class-two formula and the definition of \(A\). Hence \(D/A\) has rank at most two. A normal plane there maps isomorphically to \(A\), equivariantly for \(D\), hence is central. Every element of order \(p\) in \(D/A\) lies on that plane by the rank bound. Thus it is characteristic and the induction applies to \(D/A\). Since \(A\le D^p\) by that same power map, \(D/D^p\) identifies with \((D/A)/(D/A)^p\). This proves the assertion.

If \(D\) is nonabelian, \(D'\) is cyclic and the character of its line of order \(p\) is the determinant on \(A\). Indeed \(D\) has two generators lifting a basis of \(D/D^p\), by the maximal subgroup test. Its derived group is normally generated by their commutator. On \(D'/(D')^p\), elementary abelian of dimension at most two by the preceding calculation for \(D'\), conjugation by \(y\in D\) induces \(T\) with \((T-1)^2=0\). Since \(1+T+\cdots+T^{p-1}=(T-1)^{p-1}=0\), collecting \([y^p,z]\) gives \([D^p,D]\le(D')^p\). Now \(D'\le D^p\), so \(D'/(D')^p\) is generated by the single commutator and \(D'\) is cyclic. The alternating map from the exterior square of \(D/D^p\) to \(D'/(D')^p\) is surjective and nonzero. Transport to the order-\(p\) subgroup of the cyclic \(D'\) by a power map and use the determinant equality just proved.

In particular \(R\) cannot have all its elements of order \(p\) central. Otherwise the determinant gives one line of \(A=\Omega_1 Z(R)\), so its one-dimensional quotient has trivial action. Averaging over \(F\) gives a fixed line, and equality of the traces of the averaging projections on \(A,R/R^p\) gives a fixed line on the latter. The dimensions are at most two, strictly less than \(p\), so the traces determine the dimensions even modulo \(p\). A fixed line splits by averaging and supplies a forbidden quotient.

**The large section.** Thus \(Z=Z_0=\Omega_1 Z(R)\) is a line. The subgroup \(V\) of §2 contains a normal plane through \(Z\). If \(|V|=p^3\), its commutator form on \(V/Z\) is nondegenerate by the rank bound. Every element of \(R\) acts on \(V\) by an inner automorphism of \(V\), since its differences are a linear functional \(V/Z\to Z\), represented by commutation with some member of \(V\). Thus \(R=V C_R(V)\). The second factor has only the one line \(Z\), since any other line there would extend a plane of \(V\), and so is cyclic by §2. It is central, and all elements of order \(p\) lie in \(V\) by the exponent of \(V\). This gives (2) with \(E=V\). At \(p=3\) the \(F\)-action on \(R/Z(R)\) must be trivial since \(|\mathrm{GL}_2(3)|=48\), impossible.

**The exceptional section.** Suppose \(V\) itself is a plane. Put \(A=V\), \(C=C_R(A)\), \(x\in R\setminus C\). Then \(R/C\) has order \(p\), \(A\le Z(C)\), and every element of order \(p\) of \(C\) belongs to \(A\). Let \(\alpha,\beta,\gamma\) be the respective \(\mathbb F_p^\times\)-valued characters of \(F\) on \(Z,A/Z,R/C\). The commutator pairing gives
\[
                  \alpha=\beta\gamma,\qquad \gamma\ne1 .
\]
The inequality holds since \(R/C\) is a quotient of \(R\). As \(|F|\) is odd this implies \(\gamma^2\ne1\) and \(p\ge5\).

By the central calculation the \(F\)-module \(W=C/C^p\) is a sum of distinct characters \(\alpha,\beta\). To see this without a splitting-field assertion, twist the trace comparison by each inverse character and average. The resulting projections have rank one. On \(W\), conjugation by \(x\) is \(1+D\) with \(D^2=0\). Conjugating \(x\) by \(F\) changes it modulo \(C\) by the power \(\gamma\), so \(D\) takes the space of character \(\lambda\) into that of \(\lambda\gamma\). Hence \(DW\) is contained in the \(\alpha\)-line, since \(\alpha\gamma\) equals neither \(\alpha\) nor \(\beta\).

We have \(\beta\ne1\). Indeed \(W/DW=C/(C^p[C,R])\) retains the \(\beta\)-line. Its map into the elementary abelian quotient \(R/(R'R^p)\) kills at most the span of \(x^p\), with character \(\gamma\), since \(R/(C^p[C,R])\) is abelian and generated by the image of \(C\) and \(x\). A trivial \(\beta\) would survive and give a trivial quotient of \(R\). If \(C\) were nonabelian, the characteristic line of \(C'\) would be normal in \(R\), hence equal to \(Z\). The determinant assertion gives \(\alpha=\alpha\beta\), impossible. Thus \(C\) is abelian.

The following calculation deals with **all** exponents of \(C\) at once. Write \(C\) additively and again write \(1+D\) for \(x\) on \(C\). We have \(D^2 C\le pC\) and \((1+D)^p=1\). Since \(p\ge5\),
\[
         D^p C\le p^2 D C,\qquad pDC\le pD^2 C+p^2DC .
\]
The first follows by applying \(D^2 C\le pC\) twice, the second by binomial expansion. For \(L=pDC\) this gives \(L=DL+pL\). Reducing modulo \(pL\) and using nilpotence of \(D\) on \(C\) gives \(L=pL\), so \(L=0\). Therefore \(DC\le A\). The map \(D:C/pC\to A/Z\) still shifts characters by \(\gamma\), since \(D^2C\le DA\le Z\) and \((1+D)^i-1=iD\bmod Z\). Neither source character shifts to \(\beta\), so \(DC\le Z\).

We now have \([R,R]\le Z\). The subgroup \(C_C(x)=Z(R)\) is cyclic and \(F\)-invariant, and its line has character \(\alpha\). If \(x^p\) survives in \(C/C^p\), it spans a line of character \(\gamma\) by the class-two formula, but this line is an image of the cyclic center, hence has character \(\alpha\). This contradicts \(\beta\ne1\). If \(x^p\in C^p\), write \(x^p=y^p\) with \(y\in C\). Then \(xy^{-1}\) has order \(p\) by the same formula and has all commutators in \(Z\). It lies in \(V=A\le C\) despite \(x\notin C\). This rules out the exceptional section and proves the theorem.

The use of \(p\ge5\) in the binomial estimate is forced by the previous character argument. Applying it without first excluding \(p=3\) would leave an uncontrolled \(D^3 C\) term.

## 4. Getting to the plane without assuming its uniqueness

From now on \(G\) is a nonabelian simple group of odd order with solvable proper subgroups. In this application a **global** Sylow is one in \(G\). Maximal subgroups are nontrivial and self-normalizing. For a maximal subgroup \(M\) put
\[
\begin{aligned}
 \alpha_M&=\{p:\operatorname{rank}_p M\ge3\},\\
 \sigma_M&=\{p\in\pi(M):N_G(P)\le M\text{ for }P\in\operatorname{Syl}_p(M)\},\\
 I_M&=\pi(M)\setminus\pi(M/M'),\qquad
 B_M=O_{\alpha_M}(M),\qquad D_M=O_{\sigma_M}(M).
\end{aligned}
\]
Here \(\pi(H)\) denotes the primes dividing \(|H|\). The normalizer condition is independent of the Sylow chosen. We call the primes of \(\pi(M)\setminus\sigma_M\) external in \(M\).

We establish the following facts in order, since using length one too soon would be circular. The references LG are to [Local groups](LocalGroups.md).

**Small cores.** For solvable \(H\) of odd order let \(L=H/O_{p'}(H)\). Its \(p\)-core \(R\) contains its centralizer by LG-03. If \(R\) has rank at most two, (1) on \(R\) gives that \(L'\) is a \(p\)-group, since the kernel \(C_L(R)\) is a \(p\)-group. Hence the Sylow \(p\)-subgroup of \(L\) is normal, by taking its image in the abelian quotient. In particular this proves the rank implication needed in LG-07 even when the rank bound is given only on the core. We may now invoke LG-03 through LG-07 in their odd-order application. Every elementary abelian subgroup of order \(p^3\) lies in exactly one maximal subgroup. For \(P\) a nontrivial global Sylow at \(p\), put
\[
 d(P)=\bigcap\{D\le P:D\text{ abelian of largest order}\},\qquad H_P=N_G(d(P)).
\]
The group \(H_P\) is proper since \(d(P)\) contains \(Z(P)\). It controls fusion on \(P\) and \(P\le H_P'\).

**Normalizer primes.** We have \(\alpha_M\subseteq\sigma_M\subseteq I_M\). For \(p\in\alpha_M\), the normalizer of a Sylow \(P\) in \(M\) is proper and contains a rank-three elementary group in \(M\), so is contained in \(M\). For all \(p\in\sigma_M\), \(P\) is global by normalizer growth. In rank at least three, \(H_P\le M\) by the same uniqueness. Otherwise the small-core assertion gives
\(H_P=O_{p'}(H_P)N_G(P)\)
by Sylow conjugacy in the preimage of the normal Sylow. The coprime-kernel adjustment of LG-05 gives fusion control by \(N_G(P)\), and the transfer consequence there gives \(P\le N_G(P)'\). In all cases \(M\) controls fusion at \(p\) and \(P\le M'\). In particular,
\[
        U,U^g\le M,\quad U\text{ a }p\text{-group},\quad p\in\sigma_M
                      \quad\Longrightarrow\quad g\in C_G(U)M.       \tag{3}
\]
Indeed move the two endpoints into \(P\) inside \(M\) and match the resulting conjugation there.

**Hall subgroups.** Suppose \(L\) is solvable of odd order and every Sylow subgroup of \(F=F(L)=\prod_s O_s(L)\) satisfies (1), with \(p=s\) there. Then \(L'\le F\). For a fixed \(r\) all \(r\)-elements of \(L'\) centralize \(F_{r'}=\prod_{s\ne r}O_s(L)\). The group \(J=C_{L'}(F_{r'})\) is normal in \(L\) and acts on \(O_r(L)\) through an \(r\)-group, by (1). The kernel is \(J\cap Z(F)\) by LG-03. Its \(r'\)-part is central in \(J\), so \(J\) is its direct product with a Sylow \(r\)-subgroup, necessarily normal in \(L\). This puts every \(r\)-element of \(L'\) in \(O_r(L)\), as asserted.

Also the Sylow at the largest prime \(t\) of \(L\ne1\) is normal. For such a Sylow \(T\), \(TF\) is normal by abelianness modulo \(F\), and \(T\) centralizes \(F_{t'}\) by the prime bound in (1). Thus \(T\) is characteristic in \(TF=T\times F_{t'}\).

For \(\alpha_M\subseteq\pi\subseteq I_M\) put \(L=M/O_\pi(M)\). The primes of \(F(L)\) are outside \(\pi\), by taking preimages of normal prime-power subgroups, so its Sylows have rank at most two by Sylow lifting. Hence \(L'\le F(L)\) is nilpotent of order prime to \(\pi\). Every Sylow in \(M\) at a prime of \(\pi\) already lies in \(M'\). We conclude that \(O_\pi(M)\) is a normal Hall subgroup of \(M\) contained in \(M'\). For \(\pi\subseteq\sigma_M\) its Sylows are global. In particular
\[
              B_M P\triangleleft M\quad(p\in\sigma_M).
\]
Here \(P\in\operatorname{Syl}_p(M)\), and we applied the result to \(\alpha_M\cup\{p\}\). If \(\alpha_M=\varnothing\) the largest-prime assertion supplies a nontrivial normal Sylow, whose normalizer in \(G\) must equal \(M\). Thus \(\sigma_M\ne\varnothing\) always. For nonconjugate maximal subgroups \(M,T\),
\[
                         \alpha_M\cap\sigma_T=\varnothing.           \tag{4}
\]
Otherwise after conjugation a common global Sylow would force equality by rank three.

**Extendible planes.** Suppose \(A\le E\) with \(A\) a plane and \(E\) elementary of order \(p^3\). Let \(M\) be the unique maximal subgroup over \(E\). Then \(C_G(X)\le M\) for every line \(X\) of \(A\). For any proper \(H\ge A\) choose \(A\le S\in\operatorname{Syl}_p(H)\) and a line \(Z\le Z(S)\). We have \(C_G(Z)\le M\) even if \(Z\nleq A\), since then \(Z\le C_G(A)\le M\) and uniqueness applies to \(AZ\). Thus \(S\le M\). The group \(O_{p'}(H)\) lies in \(M\) by generation over the lines of \(A\) in LG-02. Each member of \(N_H(d(S))\) takes \(Z\) into \(S\), so (3) and \(C_G(Z)\le M\) put this normalizer in \(M\). LG-04 therefore gives \(H\le M\). In particular an external plane is maximal elementary abelian in \(G\), since otherwise \(M\) would be the unique maximal containing the rank-three extension.

**Obtaining length one.** If \(p\notin\alpha_M\), the small-core argument gives a normal Sylow in \(M/O_{p'}(M)\). For the other primes we give the precise use of [the coprime commutator theorem, PL1](../FT/finite-reasoning/PrimeLength.md). Let \(B=B_M\), and choose a Hall complement \(J\) by [solvable Hall theory](../FT/finite-reasoning/Hall.md). Then \(B=[B,J]\), since modulo \([B,J]\) its image is a direct factor contained in the derived group and is solvable. Choose a prime \(q\mid |M/M'|\), external in \(M\). A Sylow \(Q\) at \(q\) in \(J\) is Sylow in \(M\).

Some line \(X\) in \(Z(Q)\) has every Sylow of \(C_B(X)\) cyclic. Indeed if a noncyclic Sylow exists at \(r\), choose a plane \(A\) in it. Extend to an \(X\)-invariant Sylow \(R\) of \(B\) at \(r\) by LG-02, of rank at least three by the Hall result. If \(A\) extends to rank three in \(R\), then \(M\) is the unique maximal over \(C_G(X)\) by the extendible-plane assertion. Otherwise \(X\) fixes \(C_R(A)\) pointwise by the order-\(r\) test in §2. If \(A\le U\le R\) is fixed pointwise, each difference on \(N_R(U)\) lies in \(C_R(U)\le C_R(A)\), so is trivial by coprimality. Ascending gives \(R\le C_G(X)\) and the same uniqueness. If this happened for every line of \(Z(Q)\), their permutation by \(N_G(Q)\) would force \(N_G(Q)\le N_G(M)=M\), impossible.

The quadruple \(M,B,J,X\) thus satisfies PL1, giving length at most one for \(B\) at every prime. For \(p\in\alpha_M\) this extends to \(M\) since \(M/B\) has order prime to \(p\), appending that quotient above the characteristic \(p',p,p'\) series. Intersection gives length at most one for every proper subgroup. In particular for \(H<G\) and \(S\in\operatorname{Syl}_p(H)\),
\[
   H/O_{p'}(H)\text{ has normal Sylow at }p,\qquad
   H=O_{p'}(H)N_H(S).                                                \tag{5}
\]
The second formula follows by Sylow conjugacy in the preimage as before. Applying LG-05 with \(d(S)=S\) gives
\[
    N_G(R)\text{ controls fusion},\qquad R\le N_G(R)'                \tag{6}
\]
for every nontrivial global Sylow \(R\). Thus the hypotheses of §3 are available whenever such an \(R\) is nonabelian of rank two.

**Free action in this setting.** If a prime-order group \(\langle a\rangle\) acts coprimely and without nontrivial fixed points on \(H<G\), then \(H\) is nilpotent. Here is a short proof using (5). For each \(r\mid |H|\) pass to \(L=H/O_{r'}(H)\). Fixed points still vanish by LG-02. Its Sylow \(R\) at \(r\) is normal and self-centralizing in the sense \(C_L(R)\le R\). Were a different prime \(q\) present, take an \(a\)-invariant Sylow \(Q\) there. Then \(U=\Omega_1 Z(Q)\) acts faithfully on \(R/\Phi(R)\) by the kernel calculation in LG-04. A nontrivial weight for \(U\) occurs after adjoining \(q\)-th roots of unity over \(\mathbb F_r\). All such weights move under \(a\), since \(a-1\) is invertible on \(U\). Summing a nonzero weight vector over its orbit now gives a nonzero fixed vector, since the terms are in distinct weight spaces. This descends to the prime field by the rank test and contradicts fixed-point lifting. Hence each \(L\) is an \(r\)-group. The product of the quotient maps has trivial kernel by orders, proving nilpotence.

## 5. Conjugacy for subgroups acted on by a maximal plane

Let \(A\) be a maximal elementary abelian plane in \(G\), at \(p\), and \(q\ne p\). For a \(p\)-group \(B\ge A\) write
\[
 K(B)=O_{p'}(C_G(B)),\qquad
 \mathcal R(B,q)=\{Q:Q\text{ maximal by inclusion among }
                         B\text{-invariant }q\text{-subgroups of }G\}.
\]

**Local step.** In any \(A\le H<G\), a \(p'\)-subgroup \(Y\) normalized by \(A\) lies in \(O_{p'}(H)\). In the quotient by that core the image of \(A\) lies in the normal self-centralizing Sylow \(S\) at \(p\) by (5) and LG-03. This plane is still maximal since a Sylow containing it maps isomorphically. The image of \(Y\) commutes with it by normality of \(S\) and coprimality. The order-\(p\) test in \(C_S(A)\) and ascent through normalizers as in §4 give centralization of \(S\). This annihilates the image of \(Y\).

Thus all \(p'\)-subgroups of \(C_G(B)\) lie in \(K(B)\), by applying the local step to \(H=B C_G(B)\le N_G(B)<G\). Its \(p'\)-core centralizes \(B\) and is normal in its centralizer. Within any \(H\) as above the maximal \(A\)-invariant \(q\)-subgroups are exactly the invariant Sylows of \(O_{p'}(H)\) by LG-02. In particular they are conjugate by \(C_{O_{p'}(H)}(A)\le K(A)\cap H\).

**Relative transitivity.** Two members of \(\mathcal R(A,q)\) meeting a common proper subgroup \(H\ge A\) nontrivially are conjugate under \(K(A)\).

First assume they intersect each other nontrivially. Choose a failing pair \(Q_1,Q_2\) with \(D=Q_1\cap Q_2\) of largest order. Inside \(N_G(D)\), extend each \(N_{Q_i}(D)>D\) to a maximal invariant \(q\)-subgroup. Adjust the second extension by \(c\in K(A)\cap N_G(D)\) to equal the first by the local step. Extend their common value to \(Q\in\mathcal R(A,q)\). Both \(Q_1\cap Q\) and \(Q_2^c\cap Q\) are larger than \(D\), so both groups are conjugate to \(Q\) under \(K(A)\), a contradiction. Now for the stated \(H\) extend the two intersections inside \(H\), conjugate as before to a common extension and enlarge it globally. The nontrivial-intersection result applies twice.

**Lifting the action.** If \(q\mid |C_G(A)|\), all members of \(\mathcal R(A,q)\) are conjugate under \(K(A)\). Choose one containing an element of order \(q\) in \(C_G(A)\). Every other member has nontrivial fixed points for some line \(X\le A\) by LG-02. Apply relative transitivity in \(C_G(X)\).

For each \(Q\in\mathcal R(A,q)\) in this case there is a global Sylow \(R\ge A\) at \(p\) with
\[
                   R\le N_G(Q)',\qquad
             [R,Q]=1\quad\text{if }Q\text{ is narrow}.              \tag{7}
\]
Choose first any such Sylow over \(A\) and ascend to it through subgroups \(B\) each normal in the next \(B_1\). We prove that \(\mathcal R(B,q)\) is a single \(K(B)\)-orbit contained in \(\mathcal R(A,q)\). The initial assertion was just proved. On this orbit \(B_1\) acts, with a fixed member by counting. All fixed members are conjugate by \(C_{K(B)}(B_1)\le K(B_1)\), since each transporter inside \(K(B)\) is an invariant coset of order prime to \(p\).

These fixed members are precisely \(\mathcal R(B_1,q)\). The forward inclusion is immediate. In reverse, a maximal \(B_1\)-invariant \(U\) is nontrivial since a nontrivial fixed member exists. If \(U\) is proper in a member \(V\) of \(\mathcal R(B,q)\), then \(N_V(U)>U\) is \(B\)-invariant. By the local step it lies in \(O_{p'}(N_G(U))\). That core thus has larger Sylows at \(q\), all containing \(U\), one \(B_1\)-invariant by LG-02. This is impossible.

For the final Sylow \(R\), choose \(Q_0\in\mathcal R(R,q)\). The orbit assertion gives
\[
 N_G(R)=K(R)J,\qquad J=N_G(R)\cap N_G(Q_0).
\]
By (6), \(R\le N_G(R)'\), hence \(R\le(K(R)\cap J)J'\) by projecting modulo \(K(R)\). In \(J/J'\) this puts a \(p\)-group in a \(p'\)-group. Thus \(R\le J'\). Conjugate \(Q_0\) to the required \(Q\) by \(K(A)\), carrying the Sylow along. For narrow \(Q\), (1) applied to the image of \(N_G(Q)\) on \(Q\) makes the image of \(R\) a \(q\)-group, proving (7).

## 6. External primes with a line normalizer inside

We first isolate two elementary geometric facts. For a maximal plane \(A\) in a global Sylow \(R\) at \(p\), \(C_R(A)\) is abelian. In rank two this follows from §3, since in (2) one has \(C_R(A)=A Z(R)\). In higher rank choose a normal plane \(L\). We saw in §2 that \(L\ne A\), and \([A,L]\ne1\) by maximality. Thus \(A\) induces the full order-\(p\) action of \(R\) on \(L\), and
\[
                    C_R(A)=A C_{C_R(A)}(L).
\]
Every order-\(p\) element of the second factor lies in the line \(C_A(L)\), so that factor is cyclic by §2. This proves abelianness.

For any \(p\)-group \(P\) containing \(A\) noncentrally, \(Z=\Omega_1 Z(P)\) is a line of \(A\), and \(N_P(A)\) is transitive on the other lines. If \(A\) is normal the action on it is nontrivial. Otherwise a normal plane \(L\le P\) has \([A,L]=Z\) by the nontrivial triangular action on \(L\). Thus \(L\) normalizes \(A\) and acts nontrivially. In both cases the action on the lines contains a nontrivial unipotent, fixing just \(Z\) and permuting the other \(p\) lines transitively.

**One line inside.** Suppose \(p\) external in \(M\), \(A\le P\in\operatorname{Syl}_p(M)\) a plane, and \(N_G(Y)\le M\) for some line \(Y\le A\). In particular \(C_G(A)\le M\), and \(A\) is maximal by §4. Put \(D=D_M\). Choose \(q\mid |D|\), a \(P\)-invariant Sylow \(Q\) at \(q\) in \(D\), and \(g\in N_G(P)\setminus M\). The two global Sylows \(Q,Q^g\) are \(A\)-invariant and cannot be conjugate by \(C_G(A)\), since \(Q^g\le M\) would give \(g\in N_G(Q)M=M\). Relative transitivity applied in \(C_G(X)\) shows that no line \(X\le A\) has nontrivial fixed points on both.

If \(A\) were noncentral in \(P\), the line \(Z\) above would be \(g\)-invariant and hence would have no nontrivial fixed points on either group. Each has such fixed points for some other line by LG-02, hence for every other line by \(N_P(A)\)-transitivity since \(P\) normalizes both. This is impossible. Thus \(P\) lies in \(C_R(A)\) for a global Sylow \(R\ge P\), and
\[
                       P\text{ is abelian},\qquad A=\Omega_1(P).
\]

In particular \(A\) is normalized by every \(g\in N_G(P)\). For \(g\notin M\) there,
\[
                               D\cap M^g=1.                         \tag{8}
\]
Otherwise the intersection is in \(D^g\) by the Hall property. Take an \(A\)-invariant Sylow at some prime \(q\) of that intersection and extend to invariant Sylows in \(D,D^g\) by LG-02. These are global Sylows, conjugate under \(K(A)\le M\) by their nontrivial intersection. As above this would put \(g\) in \(M\).

By (8) we have \(C_D(Y^g)=1\), since \(N_G(Y^g)\le M^g\). The subgroup \(M\cap N_G(P)\) is proper in \(N_G(P)\) and the index is odd. Two distinct cosets other than the identity coset give two different such lines \(Y_1,Y_2\) distinct from \(Y\), since the stabilizer of \(Y\) lies in \(M\). By the free-action result of §4 the group \(D\) is nilpotent.

**A bound independent of the line.** For every external \(p\) one has
\[
                      \operatorname{rank}_p C_M(D_M)\le1.           \tag{9}
\]
Suppose a plane \(A\) there centralizes \(D_M\). If \(\alpha_M\ne\varnothing\), for every line \(Y\le A\), \(C_G(Y)\) contains a rank-three elementary subgroup in \(D_M\). This forces \(M\) to be the unique maximal over \(C_G(Y)\), whence \(N_G(Y)\le M\). The preceding paragraphs give a line acting freely on \(D_M\ne1\), impossible. If \(\alpha_M=\varnothing\), then \(M'\) is nilpotent. For \(q\in\sigma_M\), a global Sylow \(Q\) at \(q\) in \(D_M\) centralizes \(A\). Equation (7) puts a global Sylow \(R\ge A\) at \(p\) inside \(N_G(Q)'\le M'\). Then \(R\) is characteristic in \(M'\), so \(N_G(R)=M\), also impossible.

Thus at any external prime every prime-power subgroup of \(C_{M'}(D_M)\) is cyclic and normal in \(M\). Indeed this centralizer modulo its intersection with \(D_M\) is nilpotent by §4, and the intersection is central, so the centralizer itself is nilpotent. Its external Sylows are cyclic by (9) and §2, giving the claim.

**Normality modulo \(D\).** Return to the one-line hypothesis. For any other external prime \(q\) and \(A\)-invariant Sylow \(Q\) of \(M\) at \(q\) we claim \([Q,A]=1\).

If \(C_Q(A)\ne1\), a cyclic \(Q\) gives this immediately by the order-\(q\) test. A noncyclic \(Q\) contains a plane, maximal elementary abelian even in \(G\) by externality. Thus any extension to a maximal \(A\)-invariant \(q\)-subgroup is narrow. Apply (7). Otherwise write \(V=Z(Q)\). The averaging projections of \(Y_1,Y_2\) on this abelian group commute and their product projects onto \(C_V(A)=1\). Their kernels are the commutator subgroups, so
\[
                            V=[V,Y_1][V,Y_2].
\]
Each \(Y_i\) acts freely on \([V,Y_i]\) by the same averaging, hence on \(D[V,Y_i]\) by considering first the quotient modulo \(D\). This product is nilpotent by §4. Thus \([V,Y_i]\) centralizes \(D\), since \(q\) is external. Now \(V\le C_{M'}(D)\), so \(V\triangleleft M\) by (9) and its consequence. This gives \(N_G(Q)\le N_G(V)=M\), impossible.

Choose a Hall complement \(L\) to \(D\) containing \(P\). Successively remove its largest-prime Sylow by the lemma in §4, since the Sylows still present have rank at most two. The Hall subgroup \(K\) for primes larger than \(p\) is normal in \(L\), and so is \(KP\). Choose \(A\)-invariant Sylows in \(K\) for each prime. They generate \(K\) by orders, and each centralizes \(A\) as just proved. Thus \(A\triangleleft KP\). In fact \(A\) consists of precisely the elements killed by \(p\) in \(KP\), by Sylow conjugacy and \(A=\Omega_1(P)\). This makes it characteristic there and normal in \(L\). We conclude
\[
                            D_M A\triangleleft M.                    \tag{10}
\]

**Disjointness.** If \(T\ne M\) is maximal and \(A\le T\), then
\[
                            D_M\cap D_T=1.                           \tag{11}
\]
Indeed a prime \(q\) in this intersection belongs to \(\sigma_M\cap\sigma_T\). Conjugate \(T\) temporarily to share a global Sylow \(Q\) at \(q\) in \(M\). Since \(D_M\) is nilpotent, \(Q\triangleleft M\), so \(M=N_G(Q)\) lies in that conjugate of \(T\). Thus \(M,T\) are conjugate and \(p\) is also external in \(T\). Return to the original \(T\). Now we have coprime action on both cores. Extend an \(A\)-invariant Sylow of \(D_M\cap D_T\) at \(q\) to invariant Sylows \(Q_M,Q_T\) in the two cores. By relative transitivity \(Q_T\) is \(C_G(A)\)-conjugate to \(Q_M\), hence equal to it by \(C_G(A)\le M\) and \(Q_M\triangleleft M\). But then \(M=N_G(Q_M)\le T\), impossible.

## 7. When there is no distinguished line

**Plane theorem.** For any plane \(A\le P\in\operatorname{Syl}_p(M)\) we have \(C_G(A)\le M\). For \(p\in\sigma_M\), every noncyclic \(p\)-subgroup of \(M\) has its full normalizer in \(M\). For external \(p\), the following assertions hold.

* \(M\) is the unique maximal over \(N_G(Y)\) for some line \(Y\le A\).
* \(P\) is abelian, \(A=\Omega_1(P)\), and \(D_M A\triangleleft M\). At least two lines in \(A\) act freely on \(D_M\), which is nilpotent.
* For every other maximal subgroup \(T\) containing \(A\) we have \(D_M\cap T=1\).

**Proof.** Suppose that for every line \(Y\le A\) we can choose a maximal \(T=T_Y\ne M\) containing \(N_G(Y)\). Then \(T\ge A\), and all ranks of \(C_M(Y)\) are at most two by uniqueness in rank three. We will prove
\[
      p\in\sigma_M,\qquad\alpha_M=\varnothing,\qquad
      M=N_G(P),\qquad C_G(A)\le M.                                  \tag{12}
\]
First \(p\notin\alpha_M\). If \(A\) extended to rank three inside \(P\), every line would have that rank in its centralizer. Otherwise a central line of \(P\) lies in \(A\), and its centralizer contains \(P\), proving the bound.

For any \(A\)-invariant \(p'\)-subgroup \(X\le T\),
\[
                         [X,A]\le D_T .                             \tag{13}
\]
For \(p\in\sigma_T\) this follows since \(A\le D_T\). Here we also have \([X,A]\le B_T P_T\) for a Sylow \(P_T\ge A\) in \(T\), by §4. For \(p\) external in \(T\), use (10) in \(T\), since \(N_G(Y)\le T\). The commutator lies in \(X\cap D_T A\), which maps trivially to \(D_T A/D_T\) by coprimality.

If \(p\) were external in \(M\), take \(X=D_M\cap T\). For \(p\) external in \(T\), (11) applied in \(T\) and (13) give \([X,A]=1\). For \(p\in\sigma_T\), the two maximal subgroups are nonconjugate. The primes of \(B_T P_T\) are disjoint from \(\sigma_M\) by (4) and externality, so again \([X,A]=1\). In both cases \(C_{D_M}(Y)\le X\le C_{D_M}(A)\). By LG-02, \(D_M\) is generated by these centralizers as \(Y\) varies, contradicting (9). This proves \(p\in\sigma_M\).

We can now exclude \(T=M^g\). Indeed \(Y,Y^{g^{-1}}\le M\) gives \(g^{-1}=cm\) with \(c\in C_G(Y),m\in M\) by (3). This gives \(T=M^{c^{-1}}\), and \(c\in T\) forces \(T=M\). Take \(X=B_M\cap T\), a \(p'\)-group since \(p\notin\alpha_M\). By (4) and (13) it centralizes \(A\). Again LG-02 over all \(Y\) shows \(B_M\le C_M(A)\). Since every rank of \(C_M(Y)\) is at most two this gives \(\alpha_M=\varnothing\). Now \(P\le M'\) is characteristic in the nilpotent \(M'\). Thus \(N_G(P)=M\). Finally \(Z=\Omega_1 Z(P)\ne1\) lies in \(A\), since \(A\) cannot extend in \(P\). This \(Z\) is normal in \(M\), giving \(C_G(A)\le N_G(Z)=M\). This proves (12).

If the simultaneous choice of the \(T_Y\) fails, some line has \(M\) as unique maximal over its normalizer, since the normalizer is proper. Then \(C_G(A)\le N_G(Y)\le M\) immediately. For external \(p\) this alternative is forced by (12), so §6 applies. In particular (10) now holds for **every** \(M,A\), being automatic at \(p\in\sigma_M\). Therefore (13) also holds for any maximal \(T\ge A\), without the line condition. For external \(p\) in \(M\) take \(X=D_M\cap T\), \(T\ne M\). By (11) and (13), \(X\) centralizes \(A\), so the free action of a line gives \(X=1\). For \(p\in\sigma_M\) a noncyclic \(p\)-subgroup \(U\le M\) contains a plane. We have \(C_G(U)\le M\) by the plane assertion, hence \(N_G(U)\le M\) by (3). This proves the theorem.

**Uniqueness theorem.** Every nonabelian prime-power subgroup of \(G\) lies in just one maximal subgroup.

Suppose that \(M,T\) were different maximal subgroups over a common nonabelian \(p\)-subgroup. Then \(p\in\sigma_M\cap\sigma_T\), since all external Sylows are abelian. Let \(P\) be a Sylow at \(p\) of \(M\cap T\) containing the subgroup. The plane theorem gives \(N_G(P)\le M\cap T\), making \(P\) global by normalizer growth. Uniqueness in rank three bounds its rank by two. By §3 and (6),
\[
             P=E Z(P),\qquad |E|=p^3,\qquad
       \exp E=p,\qquad Z=Z(E)=\Omega_1 Z(P)\text{ a line}.
\]
Choose a plane \(A\le E\). Necessarily \(Z\le A\), by nonabelianness of \(E\). In \(M\) the simultaneous choice in (12) is impossible, since \(M=N_G(P)\le T\) would follow. Some line of \(A\) therefore has \(M\) as unique maximal over its normalizer.

This line cannot be \(Z\). Put \(U=O_{p'}(M)\). The **quotient plane** \(E/Z\) acts on \(C_U(Z)\). By LG-02 this centralizer is generated by the \(C_U(A_1)\) over all planes \(Z<A_1\le E\). Each lies in \(T\) by the plane theorem, hence \(C_U(Z)\le T\). By (5), \(M=U N_G(P)\) with \(N_G(P)\le T\) normalizing \(Z\). A member of \(U\) normalizing \(Z\) centralizes it by normality of \(U\) and coprimality. Thus
\[
                          N_M(Z)=C_U(Z)N_G(P)\le T .
\]
If \(N_G(Z)\le M\) it lies in \(T\) too, as claimed.

Exchanging \(M,T\) gives noncentral lines of \(A\) singling out each of the two maximal subgroups. They are conjugate under \(N_P(A)\) by §6. That conjugation preserves \(M,T\) individually, a contradiction.

## 8. Exact uses and limits

The low-rank theorem in §3 depends on the action on the Sylow subgroup. The conclusion would fail for the nonabelian group of order \(p^3\) and exponent \(p^2\) without that hypothesis. For example take \(C_{p^2}\rtimes C_p\) acting on the cyclic base by the power \(1+p\). The elements of order dividing \(p\) are exactly the plane generated by the acting group and the order-\(p\) subgroup of the base, by the class-two power formula. There is no subgroup \(E\) as in (2). Thus the quotient-plane argument in §7 requires a structural assertion beyond the rank bound alone.

The proof uses the following parts of the [pinned development](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local) as comparison points for its conclusions.

* Sections 2–4 give the automorphism, [Sylow structure](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/LowRankSylowCentralProduct.lean), [Hall](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/SigmaCoreNormalHallDerived.lean) and [proper length-one](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/MinimalSimpleProperSubgroupPLengthOne.lean) steps. The proof of length one uses PL1, including its independent linear-action argument.
* Section 5 gives the [Sylow lift](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/SupportedPlaneSylowNormalizer.lean) and [centralization](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/NarrowSupportedPlaneCentralizesQSubgroup.lean) using (1). Relative transitivity only requires meeting a common proper overgroup of the plane. Full transitivity uses the additional divisor \(q\mid |C_G(A)|\).
* Sections 6–7 cover [external Sylows](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/ExceptionalSylowAbelian.lean), [the alternative for lines](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/NonuniquePlaneLineCentralizerBounds.lean) and [nonabelian uniqueness](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/NonabelianPrimeSubgroupUniqueMaximum.lean). An arbitrary plane is not assumed to determine a unique maximal subgroup. The normalizer alternative and the quotient plane \(E/Z\) do the extra work.

The auxiliary finite groups used here are sections or permutation images of groups in the stated transfers. In the only new weight computation of §4, a splitting field for a single \(q\)-th root polynomial suffices since \(q\) is prime. Its dimension is at most \(q\) over the prime field. The coprime averages in §6 use inverses modulo the exponent of \(V\). The two line choices, the Hall tower, normalizer chains, relative intersections and every exclusion of a conjugator admit the same finite-family induction described in §1. No appeal to an unrestricted odd-order solvability theorem is used.
