# Opposite class points have complementary spaces

Let \(G\) be of characteristic two type. Use the hypotheses of [Shears](Shears.md), with \(M_x=C_G(x)\), \(Q_x=O_2(M_x)\), \(\mathcal X=x^G\), \(V=Q_x/\langle x\rangle\). Thus \(V\) is a nonsingular binary space of dimension \(2w\) with quadratic form given by squares and polar pairing \((\, ,\, )\) given by commutation. Write \(\mathcal O\) for the class vectors, namely the images of \(\mathcal X\cap Q_x-\{x\}\). For \(v\in\mathcal O\) represented by \(y\in Q_x\cap\mathcal X\), let \(X_v=(Q_x\cap Q_y)/\langle x\rangle\). Recall that \(x\in Q_y\) by [Mutual](../../B8/Mutual.md), and \(X_v\) is independent of the representative. It is maximal totally singular of dimension \(w\) by [Maximal](Maximal.md).

**Theorem.** If \(v,u\in\mathcal O\) pair to one, then
\[
                         X_v\cap X_u=0 .                              \tag{1}
\]
Consequently \(w\) is even, and for each \(t\in D_v\) with \(f_v(t)=1\) the difference \(t-1\) has rank \(w\). Neither the 1,701-point case of [Six](Six.md) nor either symplectic case of [Movement](Movement.md) can occur.

The proof uses the 2-core at an involution which is outside the given class. None of the tables identifying ambient groups enter the argument.

## 1. Three conjugate involutions inside a centralizer

Suppose \(v,u\) pair to one and \(0\ne p\in X_v\cap X_u\). Then \(p\notin\mathcal O\). Otherwise mutuality for the spaces would give \(v,u\in X_p\), contrary to total singularity. Choose \(y,b\in\mathcal X\cap Q_x\) above \(v,u\) respectively, and take \(z\in Q_x\) above \(p\). Thus \(z\) is an involution outside \(\mathcal X\) and
\[
              [y,b]=x,\qquad z\in Q_x\cap Q_y\cap Q_b .
\]
In particular \(x,y,b\) all commute with \(z\) since they are central in their respective cores.

The elements \(x,y\) are conjugate in \(C_G(z)\). In \(Q_x\) the vectors of \(y,z\) are independent, so there is an element commuting with \(z\) and sending \(y\) to \(yx\) while fixing \(x\). In \(Q_y\) the vectors of \(x,z\) are independent too. Indeed \(x\ne y\) and \(z\) is none of \(1,y,x,xy\), since \(xy\) is conjugate to \(y\). Thus a member of \(Q_y\) centralizes \(z,y\) and sends \(x\) to \(xy\). These two interchanges give the asserted conjugacy. They also show that \(yz\) is conjugate to \(z\) in \(G\), by taking an element of \(Q_y\) not commuting with \(z\). In particular \(yz\notin\mathcal X\). The same reasoning applies to \(x,b\), so \(x,y,b\) are conjugate in \(C_G(z)\) and \(bz\notin\mathcal X\).

## 2. The centralizer core

Put \(R=O_2(C_G(z))\). Then \(z\in R\), and \(C_G(R)\le R\) by characteristic two type, since \(C_G(R)\le C_G(z)\). We have \(x\notin R\). In fact if a term of the derived series of \(R\) contains \(x\), it also contains \(y,b\) by conjugacy in \(C_G(z)\) and characteristicity. Its next term then contains their commutator \(x\). This contradicts termination of the derived series of a 2-group.

We claim
\[
                     R\cap Q_x=\langle z\rangle .                     \tag{2}
\]
This intersection is normalized by \(C_{Q_x}(z)\). Its commutator with \(C_{Q_x}(z)\) lies in \(R\cap\langle x\rangle=1\), so it is contained in the preimage of \((p^\perp)^\perp=\langle p\rangle\), namely \(\langle x,z\rangle\). Now use \(z\in R\), \(x\notin R\).

Write \(A=C_R(x)\). For every \(a\in A\), the commutator \([a,y]\) lies in \(R\) since \(y\) centralizes \(z\), and in \(Q_x\) since \(a\in M_x\). By (2) it is trivial or \(z\). The latter is impossible because \(yz\notin\mathcal X\). Thus \(A\) centralizes \(y\) and likewise \(b\), and
\[
                             D=\langle y,b\rangle
\]
is a 2-group in \(Q_x\) centralizing \(A\) elementwise. It normalizes \(R\).

If \(A<R\), the quotient \(N_R(A)/A\) is a nontrivial 2-group normalized by \(D\). Choose a nonidentity coset \(rA\) fixed by \(D\), by parity. For \(d\in D\) write \(r^d=r c_d\) with \(c_d\in A\), using right conjugation. The element \(c_d\) centralizes \(A\). Indeed for \(a\in A\) both \(a\) and \(a^r\) belong to \(A\), so \(a^{r^d}=(a^r)^d=a^r\). Thus \(c_d\in Z(A)\), and \(c_{de}=c_e c_d\) since \(D\) centralizes \(A\). This map to the abelian group \(Z(A)\) kills \(x=[y,b]\). Hence \(r\in C_R(x)=A\), a contradiction. It follows that \(R=A\). But then \(x\) centralizes \(R\), forcing \(x\in R\) by characteristic two type. This proves (1).

The argument does not pass from membership of \(x\) in a 2-group to centrality of \(x\) there. The derived series and normalizer steps address those two questions separately. In (2) one must use \(C_{Q_x}(z)\) rather than assuming the full \(Q_x\) normalizes \(R\).

## 3. The full-rank condition on the cubic

Fix \(v\in\mathcal O\) and \(u\in\mathcal O\) pairing to one, available by spanning. By [Tensor](Tensor.md) and Shears the cubic \(f_v\) on the elementary group \(D_v\) has nonzero third polarization \(\tau_v\), so takes the value one. For any \(t\) with that value we have
\[
               (u,tu)=q(u+tu)=(u,v) f_v(t)=1 .
\]
Also \((v,tu)=1\). Thus \(X_v,X_u,X_{tu}=tX_u\) are pairwise complementary by (1). The last is the graph, relative to the first two, of an invertible map \(X_u\to X_v\). Pairing identifies \(X_v\) with \(X_u^*\), and singularity of the graph says that the resulting bilinear form on \(X_u\) is alternating. Its nonsingularity forces \(w\) even. The operator \(t-1\) is injective on \(X_u\) and squares to zero on \(V\), so its rank is exactly \(w\). In particular
\[
             f_v(t)=1\ \Longrightarrow\
           \operatorname{rad}\bigl(\tau_v(t,-,-)\bigr)=\langle t\rangle
\]
by the difference-rank formula of Tensor on the space of dimension \(w-1\). This excludes the two symplectic rows, of widths eleven and seventeen.

## 4. The counting obstruction at width six

For any nonzero singular vector \(p\), the set \(\{v\in\mathcal O:p\in X_v\}\) consists of pairwise perpendicular vectors by (1). Its span is totally singular, so it has at most \(2^w-1\) members. In the second case of Six the number of nonzero singular vectors is \(63\cdot33=2079\), by counting solutions of \(a\cdot b=0\) on two binary six-spaces. There are 1,701 class vectors, each \(X_v\) has 63 nonzero vectors, and 33 of them are class vectors. The resulting number of incidences \((v,p)\) with \(p\in X_v^\#-\mathcal O\) satisfies the impossible inequality
\[
                  1701\cdot30\le(2079-1701)\cdot63 .
\]
This contradiction uses neither the abstract name of a group with the prescribed point stabilizer nor a presentation. It applies even before [Rotation](Rotation.md), whose local conclusions remain available independently under the hypothesis of Six.

## 5. Source comparison and scope

The width-six source uses a [separate alternative at the level of the quotient](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/BridgeConclusion.lean#L97-L112) followed by [ambient recognition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L74-L80). Here the extra hypothesis at the involution \(z\) is essential. The claim is for characteristic two type, which holds at every nontrivial 2-local on the B8 branch. A proof for a group required to have a large extraspecial group only at \(x\) would not have this input. All the counts involve subsets of the original group or its quotient spaces. The derived series proof uses only strict order decrease in a finite 2-group and the quotient fixed point uses parity.

The numerical input [Six](Six.md) has SHA-256 **D46CBDB5A8B4160083410F40B65D4DCC8A5EAEDAB864D0B0B8F41EECFF80F97D**, and [Tensor](Tensor.md) has **D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272**. The argument proves no classification of the even-width proper-difference rows.
