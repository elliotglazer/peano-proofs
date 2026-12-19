# From a shared involution to an extraspecial subgroup and a Clifford module

Use [Shared](Shared.md) with \(P=W=(t-1)V\), \(\dim W=m<w\), \(h=w-m\), and
\[
              d=t-1,\quad F=W^\perp=\ker d,\quad U=F/W .
\]
The space \(U\) has its induced nonsingular quadratic form from \(V\), of dimension \(2h\). As in Shared let \(I=\{v\in\mathcal O:t\in D_v\}\), \(R=\langle D_v:v\in I\rangle\), and let \(N\) be the kernel on \(W\) in \(R\). Write \(K_v=D_v\cap N\). Pairings on \(V,U\) are written \((\, ,\, )\), and \(\beta\) is the second pairing on \(W\), given by \(\beta(dx,dy)=(dx,y)\).

**Theorem.** Suppose the point images on \(W\) have order \(2^{m-2}\). Then the following hold.

1. The two exceptional images on fifteen points in Shared are impossible. We have \(I=\{v\ne0:Q(v)=0\}\), \(R/N=\Omega(W,Q)\) for a nonsingular \(Q\) with polar form \(\beta\).
2. At any dual pair \(v,u\in I\) for \(\beta\), \(K_vK_u\) is an extraspecial group of plus type, of order \(2^{1+2h}\) with center \(\langle t\rangle\).
3. There is a representation of the binary Clifford algebra of \((W,Q)\) on \(Z\oplus U\), where \(Z=(K_vK_u)/\langle t\rangle\) and \(\dim Z=2h\). Each vector of \(W\) interchanges the two summands in the sense of mapping each into the other. In particular
\[
                          m\le 2h,\qquad 2^{m/2}\mid4h .                \tag{1}
\]
4. Unless \(m=4\) and \(Q\) has plus type, \(N=K_vK_u\). In this range the action of \(R/N\) on \(Z\oplus U\) is given by the explicit even Clifford products in §6.

The proof uses only finite group and binary module calculations. It does not rely on any information about central extensions of the orthogonal quotient.

## 1. What a point fixes in the residual space

For \(v\in I\), let
\[
                      Y_v=((X_v\cap F)+W)/W\le U .
\]
We have \(dX_v=\langle v\rangle\), since \(t\in D_v\) is a nonidentity addition on \(X_v\). Thus \(\dim(X_v\cap F)=w-1\). As \(X_v\cap W=v^{\perp_\beta}\) in \(W\) by Shared (1), \(Y_v\) is totally singular of dimension \(h\) and is its own perpendicular in \(U\). The action of \(D_v\) on \(U\) fixes \(Y_v\) pointwise with all differences in \(Y_v\), since \(F\le v^\perp\) and \([v^\perp,D_v]\le X_v\).

Every \(k\in K_v\) acts on \(X_v\cap F\) by
\[
                        p\longmapsto p+\lambda_k(\bar p)v,
                         \qquad \lambda_k\in Y_v^* .
\]
Here \(\bar p=p+W\). The functional descends since \(k\) fixes \(W\). Its kernel as a function of \(k\) is exactly \(\langle t\rangle\), since \(X_v\cap F\) is the hyperplane fixed by \(t\) on \(X_v\), and the action by additions is faithful. In the rows of the theorem \(\dim K_v=h+1\), so all functionals occur.

If \(v,u\in I\) are dual for \(\beta\), then
\[
                          U=Y_v\oplus Y_u .                              \tag{2}
\]
Indeed representatives of a member of the intersection in \(X_v\cap F\) and \(X_u\cap F\) differ by a member of \(W\). For \(k\in K_v\) their two differences under \(k\) agree. The first difference lies in \(\langle v\rangle\), the second in \(X_u\) since \(k\) fixes \(u\). But \(v\notin X_u\) by Shared (1). All the functionals vanish on the member, giving zero. Thus \(K_v\) acts trivially on \(U\), since its differences there lie in \(Y_v\) and it preserves the complement \(Y_u\). The same holds for all points by transitivity.

We also have
\[
                           K_v\cap K_u=\langle t\rangle .
\]
For \(k\) in the intersection, its differences on \(X_v\cap F\) lie in \(\langle v\rangle\) and in \(X_u\) by \([u^\perp,D_u]\le X_u\). Apply the kernel statement above. Since \(K_v\) fixes \(u\) and \(W\), it normalizes \(K_u\) and conversely. In particular \([K_v,K_u]\le\langle t\rangle\).

## 2. The displacement maps

Let \(C_0\) be the subgroup of \(C_\Gamma(t)\) acting trivially on both \(W\) and \(U\). For \(g\in C_0\) define
\[
             E_g:W\longrightarrow U,\qquad
                        E_g(dp)=(g-1)p+W .
\]
This makes sense since \(d(g-1)=0\) and \((g-1)F\le W\). Let \(E_g^*:U\to W\) denote its adjoint, using \(\beta\) on \(W\). It is given by
\[
                             E_g^*(p+W)=(g-1)p\qquad(p\in F).
\]
Indeed the pairing of \((g-1)x\) with \(p\) equals that of \(x\) with \((g^{-1}-1)p=(g-1)p\) because \(g\) fixes \(W\). This proves the assertion by definition of \(\beta\).

The maps add under multiplication. We have
\[
 \begin{aligned}
                  g^2-1 &= E_g^*E_g d,\\
      ghg^{-1}h^{-1}-1 &= (E_g^*E_h+E_h^*E_g)d \qquad(g,h\in C_0).
 \end{aligned}                                                          \tag{3}
\]
Indeed \((g-1)(h-1)=E_g^*E_h d\), and all triple products of the differences vanish. The kernel of \(g\mapsto E_g\) consists of maps supported on \(W\), fixing \(F\) pointwise and acting by additions \(p\mapsto p+M dp\), \(M\in\operatorname{End}(W)\).

For every \(x\in I\),
\[
                            E_g x\in Y_x .                              \tag{4}
\]
Choose \(p\in X_x\) with \(dp=x\); the assertion follows from invariance of \(X_x\) under \(g\), which fixes \(x\). For \(k\in K_v\), the map \(E_k^*\) takes values in \(X_v\cap W\), so \(E_kv=0\). It sends \(z\in Y_v\) to \(\lambda_k(z)v\), by §1. Consequently, for \(\beta(v,u)=1\),
\[
                  (E_k u,z)=\lambda_k(z)\qquad(z\in Y_v).
\]
Thus \(k\mapsto E_k u\) induces an isomorphism \(K_v/\langle t\rangle\to Y_u\), by (2) and (4).

## 3. The extraspecial product

Take a dual pair \(v,u\in I\) and set \(B=K_vK_u\). For \(k\in K_v,\ l\in K_u\), the exponent of \(t\) in \(klk^{-1}l^{-1}\) is
\[
                                (E_k u,E_l v).
\]
Indeed (3) gives this upon pairing its induced map on \(W\) with \(u,v\) under \(\beta\), using \(E_k v=0=E_l u\). The pairing is perfect on the two quotients by §2. Thus \(B\) is extraspecial of the claimed order and plus type, since the two elementary factors give complementary maximal singular spaces for its square form. The square and commutator in \(B\) give the norm \(q_Z\) and polar pairing \((\, ,\, )_Z\) on \(Z=B/\langle t\rangle\).

For \(z\in Z\) write \(E_z\) for \(E_g\) at any representative \(g\in B\). For each \(x\in W\) define
\[
                 P_x:Z\longrightarrow U,\qquad P_x z=E_z x .
\]
In particular \(P_v,P_u\) jointly identify \(Z\) with \(Y_v\oplus Y_u\). For \(x,y\in W\), taking adjoints using the polar pairings of \(U,Z\), (3) gives
\[
 \begin{aligned}
                 P_x^* P_y+P_y^* P_x &= \beta(x,y)1_Z,\\
                         (P_x z,P_y z)&=\beta(x,y)q_Z(z).
 \end{aligned}                                                          \tag{5}
\]
To see the first equation pair with \(z,z'\in Z\) and expand the commutator formula. The second follows from the square formula. Thus if \(q_Z(z)=1\), the map \(E_z\) is a symplectic embedding of \(W\) into \(U\), proving \(m\le2h\).

For \(x\in I\), the image of \(P_x\) is totally singular by (4), so \(P_x^*P_x=0\). If \(I=W^\#\), apply this at a dual pair and at its sum, contradicting (5). This excludes both fifteen-point exceptions in Shared; their point images have the required order \(2^{m-2}\). Hence we are in the orthogonal row with \(I\) the singular points for \(Q\).

## 4. The Clifford relations

The map \(x\mapsto P_x^*P_x+Q(x)1_Z\) is linear by (5), and vanishes on the spanning set \(I\). Thus
\[
                    P_x^*P_x=Q(x)1_Z,\qquad P_xP_x^*=Q(x)1_U .           \tag{6}
\]
The second identity follows for norm-one \(x\) by equal dimensions and invertibility. For singular \(x\ne0\), choose a singular dual \(y\). From (5) the two ranks add to at least \(2h\), so both equal \(h\) by (4). To verify the second identity in this case, the first relation of (5) implies that \(\ker P_x\) is totally isotropic for \((\, ,\, )_Z\), by pairing at two elements of the kernel against the left side with \(y\) dual. Thus it is its own perpendicular. Since \(\operatorname{im}P_x^*=(\ker P_x)^\perp\), this proves the second identity.

On \(Z\oplus U\) put
\[
                         A_x=\begin{pmatrix}0&P_x^*\\P_x&0\end{pmatrix}.
\]
Then
\[
            A_x^2=Q(x)1,\qquad A_x A_y+A_y A_x=\beta(x,y)1 .             \tag{7}
\]
This is the asserted Clifford action. For the dimension and the center of its generated algebra, take a symplectic basis \(e_i,f_i\) of \(W\). In each pair replace \(A_x\) by \(A_x+Q(x)1\), obtaining two square-zero operators \(p,q\) with \(pq+qp=1\). Their two diagonal matrix units are \(pq,qp\), and their off-diagonal matrix units are \(p,q\). Distinct pairs commute, so products of these units form the matrix units of size \(2^{m/2}\). They sum to the identity on the diagonal, so none vanish, by the multiplication rules. Their span contains all the generators and has scalar center. The diagonal spaces have equal dimension by the off-diagonal units, proving the divisibility in (1).

## 5. The full subgroup acting trivially on the two sections

In this and the next section exclude \(m=4\) with plus sign. First the kernel of \(g\mapsto E_g\) on \(C_0\) equals \(\langle t\rangle\). For such a \(g\) write \(gp=p+M dp\) as in §2. On \(X_v\) this adds \(Mv\) on the coset exterior to \(F\), and fixes \(X_v\cap F\) pointwise. It normalizes \(D_v\). Its conjugation therefore has the form
\[
                            c\longmapsto c+\lambda(c)t
                             \qquad(c\in D_v)
\]
where \(\lambda\) is evaluation on \(Mv\) in the addition action. This functional factors through the action of \(D_v\) on \(W\), since \(Mv\in X_v\cap W\). On that image use the parameter \(b\) in the space \(J=v^{\perp_\beta}/\langle v\rangle\) with induced quadratic form \(Q_0\). By invariance of \(f_v\) and Shared (2), \(\lambda\) vanishes whenever \(Q_0(b)=1\). The norm-one vectors span \(J\) in dimensions at least four by Full §2, and also for an anisotropic plane. This proves \(\lambda=0\), so \(Mv\in\langle v\rangle\).

This holds for every \(v\in I\). For \(m\ge6\) the eigenvalues agree by comparing sums at perpendicular singular points and using a common perpendicular singular point for a dual pair. Such a point exists since the complement of a hyperbolic pair has dimension at least four. In a minus four-space the five singular points have a single dependence, their sum being zero, by Shared §2. Applying \(M\) to this dependence gives the same conclusion. As these vectors span \(W\), \(M\) is scalar, proving the kernel assertion.

All commutators in \(C_0\) now belong to \(\langle t\rangle\) by (3). Therefore \(C_0=B C_{C_0}(B)\), since the commutator pairing on \(B/\langle t\rangle\) is nonsingular. For \(g\in C_{C_0}(B)\), the commutator formula with \(K_v\) gives
\[
                       (E_g v,E_k u)=0 \qquad(k\in K_v).
\]
In view of (2) and (4), \(E_g v=0\), and likewise \(E_g u=0\). Apply (3) again with the pair \(v,x\) and then \(u,x\) for any \(x\in W\), varying \(k\) in \(K_u\) and \(K_v\) respectively. Then \(E_g x\) pairs trivially with both \(Y_v,Y_u\), hence is zero. Thus \(g\in\langle t\rangle\), proving
\[
                                   C_0=B .                               \tag{8}
\]
In particular this group is independent of the initial dual pair. For every \(v\in I\), \(K_v/\langle t\rangle=\ker P_v\) by its dimension and §2.

## 6. The kernel on \(W\) inside the generated group

By (8), \(C_\Gamma(t)\) acts on \(Z\) by conjugation and on \(U\) by the residual action. On \(Z\oplus U\) this action transports \(A_x\) to \(A_{gx}\) for each \(g\in C_\Gamma(t)\), by the defining formula for \(E_k\) and invariance of both pairings.

Take \(g\in D_v\), acting on \(W\) by the orthogonal addition at \(v\) with parameter \(b\in v^{\perp_\beta}\), using \(Q\) as the norm. Its action on \(Z\oplus U\) is exactly
\[
                                1+A_v A_b .                              \tag{9}
\]
In fact (7) gives \((A_v A_b)^2=0\) and
\[
    (1+A_v A_b) A_x (1+A_v A_b)
                =A_x+\beta(v,x)A_b+
                         \big(\beta(b,x)+Q(b)\beta(v,x)\big) A_v .
\]
Thus the proposed action has the correct transport on all \(A_x\). It fixes \(\ker A_v\) pointwise since \(A_v,A_b\) commute. By (4), (6) and (8),
\[
                          \ker A_v=(K_v/\langle t\rangle)\oplus Y_v .
\]
The actual action also fixes this space pointwise by commutation in \(D_v\) and §1. The quotient of the two actions commutes with all \(A_x\) and fixes \(\ker A_v\) pointwise. It is therefore trivial. Indeed, for \(u\) dual to \(v\), (7) writes every vector as a sum in \(\ker A_v+A_u\ker A_v\). This proves (9).

It follows that the action of \(R\) lies in the matrix algebra of §4. A member of \(N\) commutes there with every \(A_x\), so its action is scalar and hence trivial over the binary field. In particular it acts trivially on \(U\), so \(N\le C_0\). Conversely \(B\le N\) by construction. This proves \(N=K_vK_u\).

## 7. Scope and checks

The use of the full functional space \(Y_v^*\) in §1 is essential. When the point images are the larger symplectic groups, the functional space has codimension one and (2) need not follow. In §3 the two exceptional images on fifteen points are excluded before computing any kernel of \(R\) on \(W\). In particular their elimination does not import the full-kernel conclusion from the orthogonal rows. The plus four-space is exceptional in §5 because the three nonzero vectors of a hyperbolic plane have just one norm-one member. The matrix-unit argument of §4 works for every sign and gives information on the generated algebra, not an assumption that its representation is irreducible.

The input [Shared](Shared.md) has SHA-256 **CCC716C8B3C2BDEDD37A114A0BFF827866002E4D23887F385ACECE072417711E**. In the [pinned dispatch from the shared action](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Five.lean#L92-L140), the extraspecial-kernel and numerical configuration steps are separate. This proves the extraspecial-kernel result in the orthogonal range stated above and excludes the two exceptional actions. It does not establish the full numerical list, the plus-four kernel, the symplectic rows, or the recognition of the ambient groups from that list.
