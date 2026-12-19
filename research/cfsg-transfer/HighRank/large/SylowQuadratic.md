# A quadratic group in the centre of a binary Sylow subgroup

**Theorem.** Let \(L\) be a finite binary space, \(J\le\mathrm{GL}(L)\), \(O_2(J)=1\), \(S\in\mathrm{Syl}_2(J)\). Let \(B\le Z(S)\) be elementary abelian. Suppose
\[
       [L,B,B]=0,\qquad
       \operatorname{codim}_L L_0\le1,\qquad
       \dim[L_0,B]\le1                                               \tag{1}
\]
for some subspace \(L_0\). Then \(r_2(B)\le4\).

We use the elementary involution test in [EvenAffine §1](../balance/EvenAffine.md). In particular for every involution \(b\in J\) there is a conjugate \(x\) with \(bx\) of order other than a power of two. The proof below uses column vectors and linear forms on the left. Write \(N_b=b-1\). In (1) the maps \(N_b\) multiply to zero in either order, so the map \(b\mapsto N_b\) is linear.

## 1. Rank one

Two distinct transvections in \(Z(S)\) cannot have the same image line for their displacements. Suppose they are \(1+v\varphi,\ 1+v\psi\), where \(v\ne0\) and the two independent forms vanish at \(v\). All of \(v,\varphi,\psi\) are fixed by \(S\) since the scalars are binary.

Take a conjugate \(x=1+X\) of \(1+v\varphi\) with their product of order other than a power of two. Necessarily \(\varphi Xv=1\). If it were zero, then \((v\varphi)X(v\varphi)=0\), and since \(X^2=(v\varphi)^2=0\) every word in these two operators of length at least four would vanish. Their product as group elements would be unipotent.

As \(X\) has rank one, a nonzero form \(\gamma\) in the span of \(\varphi,\psi\) satisfies \(\gamma X=0\). Then \(d=1+v\gamma\in J\) and \(dd^x=1+(Xv)\gamma\). The subgroup of \(J\) of elements acting trivially on both \(\ker\gamma\) and \(L/\ker\gamma\) is a 2-group normalized by \(S\), hence contained in \(S\). It contains \(dd^x\). But \(1+v\varphi\) does not commute with this element, since \(\varphi Xv=1,\ \gamma(v)=0\). This proves the assertion. Dually two distinct transvections in \(Z(S)\) cannot have the same fixed hyperplane. The dual representation is faithful with the same Sylow subgroup and 2-core.

## 2. The two directions

Suppose \(k=r_2(B)\ge5\). Both dimension bounds in (1) must be equalities by §1. Write \(L_0=\ker\lambda,\ [L_0,B]=\langle v\rangle\), and choose a vector \(t\) with \(\lambda(t)=1\). We have
\[
                  N_b=w_b\lambda+v\alpha_b,\qquad
                  w_b=N_bt,\quad \alpha_b(t)=0 .                     \tag{2}
\]
The forms \(\alpha_b\) are obtained from \(N_b\) on \(L_0\). All parameters are linear in \(b\). In each of the two maps
\[
      b\longmapsto w_b\bmod\langle v\rangle,\qquad
      b\longmapsto\alpha_b\bmod\langle\lambda\rangle
\]
the kernel has dimension at most one, by the image-line and fixed-hyperplane assertions of §1 respectively.

The space \(L_0\) is intrinsic. It consists of the \(u\) for which \(\langle N_bu:b\in B\rangle\) has dimension at most one, by projection of (2) modulo \(v\). Thus \(S\) fixes \(\lambda\) and \(v\), and because it centralizes \(B\), it fixes every \(w_b\) modulo \(v\) and every \(\alpha_b\) modulo \(\lambda\). The space
\[
                    W=[L,B]=\langle v,w_b:b\in B\rangle
\]
lies in \(C_L(B)\le L_0\) by (1) and the intrinsic description. In particular \(\lambda\) and all \(\alpha_b\) vanish on \(W\).

Choose a transvection \(b\in B\) if one exists, otherwise any nonidentity \(b\in B\). Put \(N=N_b\) and take a conjugate \(x=1+X\) of \(b\) with \(bx\) of order other than a power of two. Write \(r=\operatorname{rank}X\in\{1,2\}\). We will prove
\[
                         NXv=0,\qquad \lambda XN=0.                 \tag{3}
\]
This is immediate if \(Xv=\lambda X=0\), so assume at least one is nonzero.

In \(B\oplus\mathbf F_2\) take the solutions \((d,c)\) of
\[
           X(w_d+cv)=0,\qquad (\alpha_d+c\lambda)X=0.
\]
There are at most \(2r\) linear constraints. Projection to \(B\) is injective on the solution space, since \(Xv,\lambda X\) are not both zero. Its image \(D\) has dimension at least \(k+1-2r\). For \(d\in D\) put \(u_d=w_d+cv,\ \eta_d=\alpha_d+c\lambda\), linear in \(d\). Then
\[
     N_d=u_d\lambda+v\eta_d,\qquad Xu_d=0,\qquad \eta_d X=0 .
\]
The \(u_d\) modulo \(v\) span a space of dimension at least two, as do the \(\eta_d\) modulo \(\lambda\). Indeed for \(r=1\) we have \(\dim D\ge4\) and the two kernel bounds above. For \(r=2\) we have \(\dim D\ge2\) and both kernels are zero as there are no transvections in \(B\).

Set \(\rho=\lambda Xv\). Direct multiplication, using \(x^2=1\), gives
\[
         dd^x=1+u_d\lambda X+(Xv)\eta_d+\rho\,u_d\eta_d.             \tag{4}
\]
Here \(N_dN_d^x=\rho\,u_d\eta_d\), so the last term is required even though the original \(B\) acts quadratically.

## 3. The opposite actions

Suppose \(\rho=1\). On \(M=\langle v,u_d:d\in D\rangle\) the elements (4) fix every \(u_e\) and take \(v\) to \(v+u_d\). Indeed \(\eta_d(W)=0,\ Xu_e=0\). Also \(v\) is independent of the \(u_d\)'s since \(\lambda Xv=1\). Thus their restrictions generate a 2-group on \(M\) with joint displacement space of dimension at least two.

Yet the stabilizer of \(M\) in \(J\) contains \(S\), since \(S\) fixes the \(u_d\) modulo \(v\). Its image on \(M\) has the image of \(S\) as a Sylow 2-subgroup. That Sylow has joint displacement contained in the single line \(\langle v\rangle\). All 2-subgroups of the image must therefore have joint displacement of dimension at most one, a contradiction.

Suppose \(\rho=0\). Fix \(d\in D\). The spaces
\[
           M_d=\langle v,u_d\rangle\ \le\
           K_d=\ker\lambda\cap\ker\eta_d
\]
are \(S\)-invariant. The operator \(dd^x-1\) kills \(M_d\), sends \(K_d\) into \(M_d\), and sends \(L\) into \(K_d\), by (4). The subgroup of \(J\) acting trivially on the successive quotients of this flag is a 2-group normalized by \(S\), as seen in an adapted basis. Thus \(dd^x\) belongs to \(S\). Since \(b\in Z(S)\), commutation in (4) gives
\[
                           (NXv)\eta_d=u_d(\lambda XN).
\]
Choose \(d\) with \(\eta_d\ne0\) and \(u_d\notin\langle NXv\rangle\). Each failure condition is a proper linear subspace of \(D\) by §2, and two proper subspaces cannot cover a vector space. The two sides now have disjoint possible image lines, proving (3).

Finally (2) and (3) give
\[
               NXN=v\,\alpha_b(Xw_b)\lambda,\qquad (NX)^3=0 .
\]
Since \(N^2=X^2=0\), any nonzero word must alternate, and every alternating word of length seven contains \((NX)^3\). Therefore \((bx-1)^7=(N+X+NX)^7=0\), contradicting the choice of \(x\). This proves the theorem.

## 4. Scope

The argument uses centrality in a full Sylow subgroup twice. It puts flag kernels in \(S\) and controls the joint displacement of the entire Sylow image on \(M\). A bound of two on the rank of each individual displacement does not furnish (1). In [StrongNatural §6](StrongNatural.md) the *same* index-two subgroup of the acting module supplies \(L_0\) for all the operators. All operations here are linear algebra in the given finite spaces and subgroup and conjugacy tests on \(J\). The cited involution test uses induction on subgroups of that same finite group.
