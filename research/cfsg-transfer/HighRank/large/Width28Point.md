# The point orbit at width 28

Assume the width-28 case in [Bridge §1](Bridge.md), including its characteristic two type hypothesis. Use the notation and the disjointness conclusion of [Twelve §§1–2](Twelve.md). Thus \(W=W_t=(t-1)V\) has dimension 12 with its second quadratic form \(Q\) of plus type, \(F=W^\perp\), \(U=F/W\), \(Z=N/\langle t\rangle\), with \(\dim U=\dim Z=32\), and the Clifford action on \(Z\oplus U\) has multiplicity one. Put \(\mathcal T=t^\Gamma\). For \(v\in I_t\) the elementary group \(D_v\) has rank 27, the kernel \(K_v=D_v\cap N\) has rank 17, and the parameter space on \(W\) is
\[
                    J=v^{\perp_\beta}/\langle v\rangle
\]
of dimension ten and plus type.

**Proposition.** The \(\Gamma_v\)-orbit \(\mathcal T\cap D_v\) has size
\[
           139503=1+2\cdot2295+527\cdot256.
\]
The intersection with \(K_v\) consists of \(t\) and both lifts of each nonzero spinor there with maximal annihilator. Each of the 527 nonzero singular parameters in \(J\) gives a single \(N\)-orbit of 256 members. The choice of lifts in each such fiber is described by a nonsingular quadratic function on eight binary coordinates after choosing an origin and a linear section.

## 1. The fiber of zero

For \(s\in(\mathcal T\cap K_v)-\{t\}\) the vector \(z=s\langle t\rangle\) is nonzero in \(\ker(A_v|_Z)\). Its annihilator
\[
                    L_z=\{x\in W:A_xz=0\}
\]
is a maximal singular six-space by [Movement (2)–(3)](Movement.md). It contains \(v\). Both lifts are conjugate by the extraspecial pairing in \(N\).

If there is one such vector, the entire set of them has size 2295. Here is the count. For each maximal singular \(L\), choose a hyperbolic basis with the first members spanning \(L\). By [PureSpinors (4)](PureSpinors.md) the common annihilator on \(Z\oplus U\) is one-dimensional, belonging to exactly one of \(Z,U\). Comparing \(L_z\) with any \(L\) through \(v\), the annihilated vector belongs to \(Z\) precisely when
\[
                          d=6-\dim(L_z\cap L)
\]
is even. Indeed arrange the two spaces as in PureSpinors §2. The vector is obtained by inserting exactly the first \(d\) bits into the vacuum \(z\). If \(d\) is even the interchange on those hyperbolic pairs is realized by \(\Omega(W,Q)\) fixing \(v\). It lifts to \(R_v\) and carries \(z\) to this vector by equivariance. This proves the orbit assertion without assuming the global hypothesis (1) of PureSpinors. Only its basis calculation was used.

Modulo \(\langle v\rangle\) the spaces through \(v\) are the maximal singular five-spaces of \(J\). In a plus \(2h\)-space their total number is
\[
                        2\prod_{i=1}^{h-1}(2^i+1).
\]
Indeed the number of nonzero singular vectors is \((2^h-1)(2^{h-1}+1)\) by the dot product model. Count incidences with maximal spaces, using the plus quotient of dimension \(2h-2\) at each point and starting with two lines in a hyperbolic plane. Exactly half are in the even family, since a hyperbolic swap interchanges the two parities by the triple parity rule in [LinearExclusion §4](LinearExclusion.md). This gives \(3\cdot5\cdot9\cdot17=2295\). Thus \(|\mathcal T\cap K_v|=1+4590\epsilon\) with \(\epsilon=0\) or \(1\).

## 2. The nonzero fibers

There must be a member \(s\in\mathcal T\cap(D_v-N)\). Otherwise transitivity of \(R\) on \(I_t\) gives the hypothesis of PureSpinors, whose theorem excludes \(r=6\). Its parameter in \(J\) must be singular. Indeed for a representative \(b\in v^{\perp_\beta}\) of that nonzero parameter, the image on \(W\) of \(s-1\) is
\[
                         L=\langle v,b\rangle .
\]
Thus \(b\in W_s\cap W_t\), and a nonsingular \(b\) would violate Twelve §2. There are \((32-1)(16+1)=527\) nonzero singular parameters. They form a single orbit under the even isometries on the other five hyperbolic pairs, realized in \(R_v\). A basis transport can be adjusted by a symmetry at a nonsingular vector perpendicular to the target if necessary. Hence all these fibers occur.

For a fixed such parameter the ranks of the difference on the successive spaces \(W,U,V/F\) are \(2,8,2\). The middle rank follows from [Clifford (9)](Clifford.md) after taking \(v,b\) as two of the first members of a hyperbolic basis. In the parity basis the product removes two specified bits and has eight independent outputs in each summand. The last rank follows by the pairing with \(W\). The total already equals twelve, the rank of \(s-1\) on \(V\). Equality therefore forces
\[
         W_s\cap F=(s-1)F,\qquad W_s\cap W=L.                       \tag{1}
\]
The same equations hold for every conjugate in this fiber.

Suppose \(sn\) is another member, \(n\in K_v\) with image \(z\in Z\). The displacement map \(E_n:W\to U\) and its adjoint are as in Clifford §2. On \(F\), \(n-1\) has image in \(W\). For \(u\in C_U(s)\), take any lift in \(F\). Its differences under \(s,sn\) both belong to \(W\), hence to \(L\) by (1). Subtracting gives \(s E_n^*u\in L\), so \(E_n^*u\in L\). Therefore
\[
                E_n(L^{\perp_\beta})\le C_U(s)^\perp=(s-1)U .
\]
Take \(x\) of \(Q\)-norm one perpendicular to \(L\), using one of the remaining hyperbolic pairs. Then \(A_xz=E_n x\in\operatorname{im}(A_vA_b|_U)\), which is killed by \(A_b\). Since \(A_x\) is invertible and commutes with \(A_b\), we obtain \(A_b z=0\). Hence all possible \(z\)'s lie in
\[
           \ker(A_v|_Z)\cap\ker(A_b|_Z)=\operatorname{im}(A_vA_b|_Z),
\]
of dimension eight by the same parity basis.

**At most one lift of each such \(z\) occurs relative to \(s\).** For if \(s_0,s_0t\) both occurred, choose \(x\in L^{\perp_\beta}-L\) and \(y\in V\) with \((t-1)y=x\). The operator \(t-1\) identifies \(V/F\) with \(W\), equivariantly for both transformations. Thus both differences at \(y\) lie in \(F\) since the orthogonal addition fixes \(x\). By (1) they lie in
\[
                (s_0-1)F=(s_0t-1)F .
\]
Their sum is \(s_0x=x\). This contradicts (1) since the common image meets \(W\) only in \(L\).

There are consequently at most 256 elements in the fiber. On the other hand \(N\) fixes \(W\) pointwise, normalizes \(D_v\), and acts within the fiber. Its centralizer of \(s\) projects into the kernel of \(A_vA_b|_Z\), of codimension eight. The orbit therefore has at least 256 members. All the bounds are equalities.

## 3. The lift function

This paragraph is optional for the count. Set \(B=A_vA_b|_Z\). Since \(s\) acts on \(Z\) by \(1+B\), for \(n\in N\) the element \(k(n)\) defined by \(s^n=s k(n)\) belongs to \(K_v\) and has image \(B\bar n\) on \(Z\). By uniqueness of the lift, this element depends only on \(B\bar n\). For any \(n,m\in N\),
\[
                k(nm)=k(m) k(n)t^{(B\bar n,\bar m)_Z}.
\]
Choose any linear section of \(\operatorname{im}B\) in \(K_v\). Relative to this section the exponent of \(t\) in \(k(n)\) is a quadratic function of \(B\bar n\), with polar form
\[
                   (B\bar n,B\bar m)\longmapsto (B\bar n,\bar m)_Z .
\]
Indeed \(B\) is self-adjoint by the Clifford identities and \(\ker B=(\operatorname{im}B)^\perp\), so the expression is well defined. It vanishes on equal arguments by \(n^2\in\langle t\rangle\) and the multiplication formula, and is nonsingular by the full pairing on \(Z\). Over the binary field the polar identity and zero constant term give the asserted quadratic function. No choice between its two possible types is made here.

## 4. The last divisor test

As in Twelve §4, the set \(\mathcal T\cap D_v\) is one orbit of \(\Gamma_v\). Indeed \(R_s\) is transitive on the points of \(s\), allowing a conjugator to be adjusted to fix \(v\). The kernel of the action of \(\Gamma_v\) on \(D_v\) is a 2-group by the duality with \(X_v/\langle v\rangle\) and the two-step polar flag. Thus its odd orbit size
\[
                    1+527\cdot256+4590\epsilon
\]
divides \(\prod_{i=1}^{27}(2^i-1)\).

For \(\epsilon=0\) the proposed size is \(134913=3\cdot44971\). The product is coprime to 44971. A short hand check starts at \(a_0=1\), replaces \(a_i\) by the least nonnegative residue of \(a_{i-1}(2^i-1)\) modulo 44971, and gives
\[
\begin{array}{c|rrrrrrrrr}
 i&3&6&9&12&15&18&21&24&27\\ \hline
 a_i&21&30572&39088&24366&30003&36503&20798&38339&26529 .
\end{array}
\]
The Euclidean remainder sequence from 44971 and 26529 is \(18442,8087,2268,1283,985,298,91,25,16,9,7,2,1,0\). Hence \(\epsilon=1\) and the point orbit size is \(139503=3\cdot7^2\cdot13\cdot73\), as claimed.

## 5. Scope and versions

This calculation uses the preceding manuscript arguments, with no recognition theorem and no assignment of a group from its orbit length. The preliminary divisibility approach allowed between one and 512 blocks of 256 conjugates per nonzero singular parameter. Equality in all three ranks gives the stronger bound directly. The explicit lift test above reduces the residual computation to the displayed fixed products and Euclidean divisions. No software is needed to replay the proof.

Hashes of the principal inputs follow.

```
Twelve.md 2F487CABCAF68AD69B9519544A938E3A277424239FADFBABE857D1019498F5EC
Movement.md 4F44B5E8CA85D0508CE4B52EF98A51BE3AEA64B3188B2A48388674F28CFD5B91
PureSpinors.md C7484B3AD9E8FD79D4AAAB6A32807C5A5D5D524A7EC8B8A48770F6D6576BBE82
Clifford.md DD554594AAECAC03798982A117AE5343AD077E5287055F8080BD1DB89CF17B8E
LinearExclusion.md C34A40DF140033F228F3C5ECCB7FB423495965F4A9015360D8BE275500641D77
```
