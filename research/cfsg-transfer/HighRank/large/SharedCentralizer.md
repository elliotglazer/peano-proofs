# Full centralizers in the nine numerical cases

Assume the hypotheses of [Shears](Shears.md). At a shared \(t\) suppose the points \(I=I_t\) span \(W=(t-1)V\) and \(m=\dim W<w\). Exclude the plus grid in dimension four. Use the notation of [Shared](Shared.md), [Clifford](Clifford.md) and [Symplectic](Symplectic.md). Put
\[
      C=C_\Gamma(t),\quad R=\langle D_v:v\in I\rangle,\qquad
      N=\ker(R\to\mathrm{GL}(W)),\quad K=\ker(C\to\mathrm{GL}(W)).
\]
Recall \(Z=N/\langle t\rangle\) and \(k=w-m\) in the orthogonal rows, \(k=w-m-1\) in the symplectic rows. We use \(C\) here for a subgroup of the local quotient only.

**Theorem.** The group \(N\) is extraspecial of plus type and order \(2^{1+2k}\), with \(N_\Gamma(N)=C\) and \(C_\Gamma(N)=\langle t\rangle\). The table gives the possibilities for \(R/N\) and an upper bound on \(C/R\) up to embedding. The denominator in \(d=4k/2^{m/2}\) is the degree of the even-dimensional full Clifford matrix algebra.

| \(R/N\) | \(m\) | \(k\) | \(w\) | \(d\) | \(C/R\) embeds in |
|---|---:|---:|---:|---:|---|
| \(\Omega^-_6(2)\) | 6 | 4 | 10 | 2 | \(S_3\) |
| \(\Omega^-_8(2)\) | 8 | 8 | 16 | 2 | \(S_3\) |
| \(\Omega^+_6(2)\) | 6 | 4 | 10 | 2 | \(S_3\) |
| \(\Omega^+_8(2)\) | 8 | 4 | 12 | 1 | \(1\) |
| \(\Omega^+_8(2)\) | 8 | 8 | 16 | 2 | \(S_3\) |
| \(\Omega^+_{10}(2)\) | 10 | 8 | 18 | 1 | \(1\) |
| \(\Omega^+_{12}(2)\) | 12 | 16 | 28 | 1 | \(1\) |
| \(\operatorname{Sp}_6(2)\) | 6 | 4 | 11 | 2 | \(1\) |
| \(\operatorname{Sp}_8(2)\) | 8 | 8 | 17 | 2 | \(1\) |

For an orthogonal minus row, \(K/N\) embeds in \(C_3\), with inversion by any element of \(C\) inducing an odd isometry. For an orthogonal plus row, either \(K=N\) or
\[
                           C/N=(K/N)\times (R/N)
\]
with \(K/N\le S_3\). In every row \(C_G(x)\) has order less than \(2^{244}\).

## 1. The two actions determine the kernel

The numerical rows and \(R,N\) follow from [Movement](Movement.md), [PureSpinors](PureSpinors.md), Clifford and Symplectic. In particular the two exceptional fifteen-point actions do not occur. Since \(C\) transports \(D_v\) to \(D_{gv}\) for \(g\in C\), it preserves \(I\), normalizes \(R\) and normalizes \(N\). The reverse containment \(N_\Gamma(N)\le C\) follows from \(Z(N)=\langle t\rangle\).

In the orthogonal case \(C\) acts on \(Z\oplus U\), each summand of dimension \(2k\), transporting \(A_b\) to \(A_{gb}\) for \(b\in W\) by Clifford §6. Here \(U=W^\perp/W\). The image on \(W\) preserves the quadratic form \(Q\) of Shared since it preserves its singular set. It contains \(\Omega(W,Q)\). By Clifford (8) a member of \(K\) acting trivially on \(U\) lies in \(N\).

In the symplectic case use \(Z\oplus U'\) and \(\Lambda\) as in Symplectic §§2–5. These constructions are equivariant for the entire \(C\). Indeed the common line is characterized by intersections \(Y_v\cap Y_u\) at dual pairs. The lifts \(\hat v\) are characterized by the images of the \(X_v\) under the pairing map to \(\Lambda\). They span \(\Lambda\). Thus \(K\) fixes \(\Lambda\) pointwise, equivalently its dual \(W'\) pointwise. The displacement formula gives transport of \(A_b\) for \(b\in\Lambda\) by \(C\), and a member of \(K\) acting trivially on \(U'\) lies in \(N\) by Symplectic §5. The action on \(W\) is exactly the full symplectic group since \(R\) already induces it.

For both cases we claim \(v\mapsto K_v=D_v\cap N\) is injective on \(I\). Modulo \(\langle t\rangle\) these spaces are the kernels on \(Z\) of \(A_v\), using \(\hat v\) in the symplectic case. This is Clifford (8) with §2, and follows in the symplectic case from Symplectic §3 at a dual pair. Write \(a,b\) for two distinct parameter vectors, thus independent, with the hats implicit when required. If they pair to one, their two kernels intersect trivially by the Clifford relations. Each has dimension \(k>0\). If perpendicular, choose \(l\) pairing to one with \(a\) and zero with \(b\), available since their images modulo the polar radical are independent. The operator \(A_b A_a\) cannot vanish on the full two-summand space. Otherwise
\[
          A_b=A_b(A_aA_l+A_lA_a)=0
\]
since \(A_b\) commutes with \(A_l\), contradicting the pairing relation for \(b\) and a dual. There is a norm-one \(h\) perpendicular to \(a,b\), namely the radical vector in the symplectic case, or a lift of a norm-one vector in the nonsingular perpendicular quotient of dimension \(m-4\ge2\) in the orthogonal case. The invertible \(A_h\) commutes with the product and interchanges the two summands. Hence the product is nonzero on the second summand, showing that the image of \(A_a\) there gives a member of its kernel on \(Z\) outside that of \(A_b\). This proves injectivity.

A member of \(C_\Gamma(N)\) centralizes \(t\) and fixes each \(K_v\). Thus it belongs to \(K\) since \(I\) spans. It acts trivially on \(Z\) and commutes with all the Clifford operators. A norm-one operator interchanges the summands, so the member acts trivially also on the second and hence lies in \(N\). This proves \(C_\Gamma(N)=Z(N)\). In particular the proper local subgroup already has a normal self-centralizing 2-group. Equality \(O_2(C)=N\) requires a separate check if the displayed upper bound permits a normal 2-subgroup of \(C/N\).

## 2. The symplectic case and a first bound

In the symplectic case a member of \(K\) commutes on \(Z\) with all \(A_\eta A_b\), where \(\eta\) is the polar radical vector in \(\Lambda\). For \(b\) in a complement to that radical, Symplectic §4 gives full matrix units of size \(2^{m/2}=2k\) on this summand. Their invertible centralizer is trivial. A member therefore acts trivially on \(Z\), and \(A_\eta\) gives the same on the other summand. Thus \(K=N\) and \(C=R\).

In the orthogonal case a member of \(K\) commutes on \(Z\oplus U\) with the full matrix units of Clifford §4 of size \(2^{m/2}\). Decompose by their diagonal projections. Every summand now has dimension \(d\), and an invertible commuting map is determined by its restriction to any one, by the off-diagonal units. Thus \(K/N\) embeds in \(\mathrm{GL}_d(2)\). We refine this to include the possible outer action on \(W\).

## 3. The last plane

Write \(m=2r\). In the orthogonal case choose hyperbolic pairs \(e_i,f_i\) for \(1\le i\le r-1\) and a residual plane \(L\), hyperbolic in plus type and anisotropic in minus type. These are with respect to \(Q\). On
\[
                      F=\bigcap_{i<r}\ker A_{e_i}
\]
the dimension is \(2d\) by the matrix units for the first \(r-1\) pairs. The space splits as \(F_Z\oplus F_U\) by the original two summands since the projections \(A_{e_i}A_{f_i}\) preserve both. Each norm-one \(l\in L\) gives an invertible operator \(A_l\) interchanging those two spaces, so they both have dimension \(d\). The remaining diagonal summands for the first \(r-1\) pairs are carried from \(F\) by products of \(A_{f_i}\). Hence the action on \(F_Z\) of any member of \(K\) determines its action on the full space.

If \(C\) induces any odd isometry on \(W\), it induces a prescribed symmetry at a norm-one vector of \(L\), since \(R\) induces the full even subgroup. Such a representative fixes the first pairs and preserves \(F_Z\), transporting the operators for \(L\) by that symmetry. Also \(K\cap R=N\), and \([K,R]\le N\) by normality and the kernel definition.

In plus type let \(a,b\) be the singular basis of \(L\). The complementary projections \(A_a A_b,A_b A_a\) preserve \(F_Z\). If their ranks are \(j,d-j\), then \(K/N\) embeds in \(\mathrm{GL}_j(2)\times\mathrm{GL}_{d-j}(2)\). The symmetry at \(a+b\) interchanges the projections, possible only if \(2j=d\). At \(d=1\) we get \(C=R\). At \(d=2\) either the two ranks are equal, giving \(K=N\) and \([C:R]\le2\), or all isometries induced are even, giving \(C=KR\) with the indicated direct product modulo \(N\). This does not assert that the extension by \(N\) splits.

In minus type let \(a,b\) be a basis of \(L\) with pairing one. Then \(A_a A_b\) on \(F_Z\) has square \(1+A_a A_b\), and \(d=2\). It supplies the scalar action of \(\mathbf F_4\) on a line. Consequently \(K/N\) embeds in its multiplicative group of order three. The symmetry at \(a+b\) interchanges \(a,b\) and induces the squaring automorphism of this field. Thus conjugation by its representative inverts \(K/N\), and all odd isometries have this effect since \(R\) centralizes the quotient. If \(K/N\) has order three and there is such a representative, its square modulo \(R\) lies in \(KR/R\) and is fixed by inversion there. It must be trivial. This proves the stated bound on \(C/R\).

## 4. Sizes without abstract identification

There are fewer than \(2^{2w}\) class vectors and fewer than \(2^{w-1}\) nonidentity elements of each \(D_v\). Each conjugate of \(t\) occurs at \(|I|\) such vectors. In the symplectic case \(|I|=2^m-1\), and in the orthogonal case there are at least \(2^{m-2}\) singular vectors dual to a given singular vector. Indeed choose the component perpendicular to a hyperbolic pair arbitrarily and the coefficient of the first member to make the norm zero. Therefore
\[
                  [\Gamma:C]<2^{3w-m+1}.
\]
The symplectic group has at most \(2^{m(m+1)/2}\) elements, by choosing the images of an ordered basis successively subject to the independent pairing equations with all earlier vectors. Using \(|C/R|\le6<8\) gives
\[
 \begin{aligned}
             |C_G(x)| &= 2^{1+2w}[\Gamma:C]\,|C|\\
                       &<2^{\,5w+2k+6+m(m-1)/2}.
 \end{aligned}
\]
Here the exponent is at most \(140+32+6+66=244\). The estimate bounds the actual centralizer in the simple ambient group and uses no assumed order of \(\Gamma\).

## 5. Scope and checks

The matrix algebra in the symplectic case is used on the single summand of dimension \(2k\). On the two-summand space the displayed numerical \(d\) would give only two, insufficient for the equality \(K=N\). The outer involution test in §3 uses the actual subgroup inducing the entire even group on \(W\). An element of \(K\) need only centralize Clifford operators on the indicated quotients. Its being trivial on both gives membership in \(N\) by the displacement proof, not by faithfulness of the action on \(V\) alone.

The immediate inputs are [Clifford](Clifford.md), SHA-256 **DD554594AAECAC03798982A117AE5343AD077E5287055F8080BD1DB89CF17B8E**, [Shared](Shared.md), **CCC716C8B3C2BDEDD37A114A0BFF827866002E4D23887F385ACECE072417711E**, [Movement](Movement.md), **4F44B5E8CA85D0508CE4B52EF98A51BE3AEA64B3188B2A48388674F28CFD5B91**, [PureSpinors](PureSpinors.md), **C7484B3AD9E8FD79D4AAAB6A32807C5A5D5D524A7EC8B8A48770F6D6576BBE82**, and [Symplectic](Symplectic.md). The remaining [source recognitions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L93-L139) demand more than these orders and centralizers, including simplicity of the local quotient in the higher exceptional Lie rows. No such implication is assumed here.
