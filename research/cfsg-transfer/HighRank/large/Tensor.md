# The two cores give an alternating form and a cubic function

Use the local setup of [Commuting §1](Commuting.md), without assuming that the class involutions in the core commute. Write \(V=Q_x/\langle x\rangle\) with polar pairing \((\, ,\, )\), and let the class vector \(v\) have lift \(y\). Put
\[
 \begin{gathered}
     A=C_{Q_x}(y),\quad B=C_{Q_y}(x),\quad K=Q_x\cap Q_y,\quad
     L=\langle x,y\rangle,\quad X_v=K/\langle x\rangle,\quad D_v=\pi_x(B),\\
     E=K/L,\quad U=A/L,\quad U'=B/L,\quad
     n=w-1,\quad d=\dim E=k-2,\quad c=n-d .
 \end{gathered}
\]
The two spaces \(U,U'\) are nonsingular binary quadratic spaces of dimension \(2n\), by passing to the perpendicular of a singular vector modulo its line in \(V_x,V_y\), respectively. In each, \(E\) is a totally singular subspace. The dimensions of \(X_v,D_v\) are \(d+1,d+2c\) respectively. We use additive notation on \(D_v\) when writing polynomial identities.

## 1. The alternating trilinear form

There is a trilinear alternating form \(\tau\) on \(E^*\) such that
\[
        \theta([a,b]L)=\tau(\alpha(a),\eta(b),\theta)
               \qquad(a\in A,\ b\in B,\ \theta\in E^*).                  \tag{1}
\]
Here \(\alpha(a),\eta(b)\) are respectively the functionals on \(E\) obtained by commutation with \(a,b\) in the two extraspecial groups. Their values are the exponents of \(x,y\), respectively. Both maps onto \(E^*\) are surjective by nonsingularity, and \(\eta\) factors through \(B/K=D_v\).

Indeed \(A,B\) normalize one another, \([A,B]\le K\) and \([K,AB]\le L\). Thus \([a,b]L\) is bilinear on \(U\times U'\) with values in \(E\). Fix \(b\). The induced action on \(U\) adds this vector to the vector of \(a\) and preserves the quadratic form. The added vector is singular. Consequently
\[
                         \alpha(a)([a,b]L)=0 .
\]
Polarizing in \(a\) shows that if \(\alpha(a)=0\), every functional \(\alpha(a')\) vanishes on \([a,b]L\), so this bracket vanishes. The same applies to \(b\) with \(\eta\), since the reversed bracket agrees modulo \(L\). This proves factorization in (1) and alternation in positions one and three and positions two and three. These two symmetries imply alternation also in the first two positions.

Write \(T(\alpha,\eta)\in E\) for the vector with pairings (1), and
\[
       R=\{\eta\in E^*: T(E^*,\eta)=0\},\qquad r=\dim R .
\]
The induced transformation of \(t=\pi_x(b)\) on \(U\) is \(I+L_t\), where
\[
                    L_t p=T((p,-)|_E,\eta(t)).
\]
In particular it fixes \(E^\perp\) pointwise in \(U\). It acts trivially on \(U\) exactly for \(\eta(t)\in R\). The form (1) is invariant under the simultaneous action on \(E^*\) of the two-point centralizer, since conjugation preserves both commutators and the centers. This realizes the action of \(\Gamma_v\) on \(E=X_v/\langle v\rangle\), by [Commuting §1](Commuting.md).

## 2. Coordinates opposite the point

Choose a singular \(e\in V\) with \((e,v)=1\). One may start with any dual vector and correct its norm by adding \(v\). Identify \(U\) with \(\langle v,e\rangle^\perp\) and \(E\) with \(X_v\cap e^\perp\). For every \(t\in D_v\) there is a unique \(a_t\in U\) with
\[
\begin{aligned}
                  t e &= e+a_t+q(a_t)v,\\
                  t p &= p+L_t p+(p,a_t)v \quad(p\in U),\\
          (a_t,-)|_E &= \eta(t),\\
              a_{s+t} &= a_s+a_t+T(\eta(s),\eta(t)).                    \tag{2}
\end{aligned}
\]
In the first line use preservation of the norm. Pairing with \(te\) in the second first gives the coefficient \((p+L_t p,a_t)\). For \(p\in E\) this is \((p,a_t)\) since \(L_t p=0\), and the given action of \(D_v\) on \(X_v\) supplies the third line. Now \((L_t p,a_t)=0\) by alternation, proving the second line in full. The last line follows by composing the two maps at \(e\).

**The map \(t\mapsto a_t+E\) is a linear isomorphism \(D_v\to U/E\).** Linearity follows from the last line of (2). For injectivity let \(b\in B\) represent \(t\), and \(z\in Q_x\) represent \(e\). If \(a_t\in E\), the vector of \([z,b]\) belongs to \(X_v\), hence \([z,b]\in K\). We used that \(t=t^{-1}\) to pass between the two conjugation conventions. Therefore \(b^z\in Q_y\), and also \(b^z\in Q_{xy}\) since \(y^z=xy\). But
\[
                           Q_y\cap Q_{xy}=K.
\]
Indeed an element of \(Q_y\) interchanging \(x,xy\) normalizes \(K\), which contains the center of \(Q_y\). It conjugates \(Q_y\cap Q_x\) to the claimed intersection. Also \(Q_x\) normalizes \(K\), so \(b\in K\). This proves injectivity, and both dimensions are \(2n-d\).

In particular, \(D_v\) acts freely on **every** vector pairing to one with \(v\). To check this also for a nonsingular vector, add \(v\) to make it singular, without changing the stabilizer. For a singular vector \(e\) as above its orbit of size \(2^{2n-d}\) has exactly one vector over each coset of \(E\) in \(U\) in the coordinates \(e+p+q(p)v\).

## 3. Rank, shear and sign tests

The binary rank of \(t-I\) for \(t\ne1\) is
\[
                   2+\operatorname{rank} T(-,\eta(t)).                  \tag{3}
\]
If \(\eta(t)\ne0\), its image on \(X_v\) contributes the line of \(v\), the image on \(v^\perp\) modulo that line gives precisely the displayed rank term, and the difference at \(e\) gives another independent vector by the isomorphism above. If \(\eta(t)=0\), the second line of (2) still gives an image of dimension one on \(v^\perp\), since \(a_t\ne0\) and \(U\) is nonsingular. Thus (3) covers this case too.

The transformations of rank two, together with the identity, form the elementary subgroup
\[
          H_v=\eta^{-1}(R),\qquad \dim H_v=2c+r .
\]
These are exactly the elements of \(D_v\) acting trivially on \(v^\perp/\langle v\rangle\). Their formula is
\[
        s(v,a)p=p+(p,v)a+\big((p,a)+q(a)(p,v)\big)v ,
                \qquad a=a_t \quad(p\in V).                            \tag{4}
\]
In particular \(t\mapsto a_t\) on \(H_v\) is linear and injective. For \(t\ne1\) in \(H_v\) the difference plane \(\langle v,a_t\rangle\) is totally singular precisely if \(q(a_t)=0\). This is type \(A_2\). Otherwise \(v\) is its only nonzero singular vector, and the involution has type \(C_2\). The image of \(\ker\eta\) under \(t\mapsto a_t\) maps isometrically onto \(E^\perp/E\) in \(U\). Indeed the third line of (2) and the isomorphism of §2 restrict to that quotient, whose norm is independent of the lift.

For any \(t\ne1\), the entire difference space is totally singular precisely when \(q(a_t)=0\). Its image from \(v^\perp\) lies in \(X_v\) and is therefore singular, and the norm of the additional vector \(a_t+q(a_t)v\) is \(q(a_t)\). All differences are mutually perpendicular since the isometry is an involution, so the norm restricts linearly. Thus the individual involution types in \(D_v\) are encoded by
\[
                        f_e(t)=q(a_t)=(te,e).
\]
This function has degree at most three in binary coordinates. More precisely
\[
\begin{aligned}
 f_e(s+t)+f_e(s)+f_e(t)&=(a_s,a_t),\\
 f_e(s+t+u)+f_e(s+t)+f_e(t+u)+f_e(u+s)+f_e(s)+f_e(t)+f_e(u)
           &=\tau(\eta(s),\eta(t),\eta(u)).                             \tag{5}
\end{aligned}
\]
In the first equality the additional term \(T(\eta(s),\eta(t))\) in (2) is singular and perpendicular to both parameters by alternation. Applying (2) again gives the second equality. The first equality and (2), or a further difference in (5), give the degree bound. Explicitly \(a_t\) is a sum of the linear terms on a chosen basis of \(D_v\) and the \(T\)-terms on basis pairs. The latter lie in the totally singular space \(E\), so no degree-four term survives.

Although the coordinates in (2) depend on \(e\), the function \(f_e\) is independent of it. Replacing \(e\) by \(e+p+q(p)v\) replaces \(a_t\) by \(a_t+L_t p\), and \(L_t p\) is singular and perpendicular to \(a_t\). Write \(f_v=f_e\). It follows that \(\Gamma_v\) preserves \(f_v\) under conjugation on \(D_v\). More concretely, if \(e\) is a class vector then
\[
                      (se,te)= f_v(s+t)\qquad(s,t\in D_v)               \tag{6}
\]
is the full matrix of pairings on this orbit. When \(c=0\) and \(r=0\) the orbit spans all of \(V\). Indeed the differences at \(e\) span modulo \(X_v\) by the isomorphism of §2. Sums of three such differences give \(T(\eta(s),\eta(t))\) modulo \(v\), spanning \(E\) since the annihilator is \(R=0\). Sums using three parameters and all their nonempty partial sums give \(\tau(\eta(s),\eta(t),\eta(u))v\), by (2) and (5), thus give the remaining line if \(E\ne0\). The case \(E=0\) and \(c=0\) does not arise at the widths in question. Consequently in this case the matrix (6) has rank \(2w\).

## 4. Source and boundary checks

The [source definition of the local group](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S3Qa.lean#L123-L128) is \(B\) above. Its [two images coincide](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S3Qa.lean#L327-L332), and the [involution types](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/Types.lean#L17-L28) use rank of the difference and singularity of its entire image. The [source trilinear identity](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S3cTheta.lean#L169-L215) is in a transvection configuration. Formula (1) comes directly from the two cores before assuming the transvection action is faithful on \(X_v\). In particular the residual space of dimension \(2c\) is retained. The only input beyond the two spaces is the symmetric intersection in [Mutual §§1–2](../../B8/Mutual.md), as detailed in [Commuting §1](Commuting.md).

If \(d=0\), the form is zero and the entire group of dimension \(2n\) consists of shears. If \(c=0\), \(D_v\) acts on \(X_v\) faithfully, but (3) still allows rank two when the alternating form has a radical. Forgetting one of these two sources of rank two would invalidate the case split. The isomorphism in §2 requires the **group** intersection of the three cores. The generic statement that a subgroup of a point stabilizer acts freely on all dual vectors is false. The identities only require finite quotient, matrix and counting operations and at most three differences in a binary function.
