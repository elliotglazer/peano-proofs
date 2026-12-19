# Two numerical tests for the inactive centre

Keep [Inactive](Inactive.md), including the bound \(e_3(G)\le3\). We show that one of two failures must occur. The first is the existing crossing with a rank at least \(k=\dim A\). The second uses a **different choice of minimal subgroup**, made over \(Q\). It calls for a displacement gap only above rank thirty, and only inside the normal 2-subgroup of the point stabilizer. We make no assumption of a general displacement theorem.

## 1. The two failures

* **I.** The situation of Inactive §§2–4 with
\[
          J\le W,\qquad j=r_2(J)\ge k,\qquad d_V(J)\le j .            \tag{1}
\]
Here \(J\) is elementary, \(r_2(J\cap W_0)\ge j-2\), and the primitive socle is nonabelian by [InactiveSolvable](InactiveSolvable.md).
* **II.** Some largest elementary subgroup of a Sylow 2-subgroup \(S\) of \(M\) crosses \(Q\). There is a subgroup \(X\) minimal over \(Q\) escaping \(M\), with \(F=\langle A^X\rangle\) elementary. For this new \(X\), set
\[
\begin{gathered}
      R=O_2(X),\quad M_0=X\cap M,\quad C=\operatorname{core}_X M_0,
          \quad Y=X/R,\quad D_0=C/R,\quad Y_*=X/C,\\
      M_*=M_0/C,\quad W_0=QR/R,\quad
              Z=C_A(R),\quad V=\langle Z^X\rangle .
\end{gathered}
\]
For an elementary \(J\le W_0\) of rank \(j>0\) one has
\[
                  \max(k,d_V(J))<31j/30.                            \tag{2}
\]
For \(j\le30\) this means precisely \(j\ge k,\ d_V(J)\le j\). The stabilizer \(M_*\) is solvable, core-free and the unique maximal proper subgroup over the image of \(W_0\), normal in \(M_*\). The kernel \(D_0\) is central of odd order in \(Y\).

Indeed if there is no crossing as in I, apply Inactive (5). The original \(X\) in that assertion contains \(S\) and normalizes \(J(S)\), and \(J(S)\nleq Q\). In particular there is a largest elementary subgroup of \(S\) crossing \(Q\). Take a new \(X\) minimal over \(Q\) escaping \(M\) inside the original one. Its orbit product \(F\) remains elementary. We verify (2).

Every 2-overgroup of \(Q\) lies in \(M\) by the opening observation of [InactiveNatural](InactiveNatural.md). Thus \(R\le M_0\), \(F\le R\) by normality, and \(V\le\Omega_1 Z(R)\) as before. The action on the labels \(A^x\), or on the labels \(Z^x\), has kernel \(C\), since \(1\ne Z\le A\) and \(M_0\) preserves \(Z\). In particular \(C_X(V)\le C\). We have \(Q\nleq R\), since otherwise \(V\le A\) by \(C_G(Q)\le Q\), impossible for distinct labels.

The core and generation proof in [ActiveClosure §2](ActiveClosure.md) now applies with \(Q\) in place of its \(D\). Explicitly a Sylow 2-subgroup of \(X\) containing \(Q\) lies in \(M_0\), and its intersection with \(C\) is normalized by \(Q\). By the Frattini argument the normalizer of this intersection generates \(X\) with \(C\). Minimality forces the normalizer to equal \(X\), so the intersection is \(R\). This gives odd \(D_0\). Since \(Q\nleq C\), its normal closure in \(X\) escapes \(M_0\) and equals \(X\). The two subgroups \(D_0,W_0\) are normal in \(M_0/R\) of coprime orders, so commute. Thus \(D_0\) is central, as claimed. We identify \(W_0\) with its image in \(Y_*\).

## 2. Displacement on the full orbit product

Suppose (2) fails for every such \(J\). For elementary \(E\le Q\) put
\[
          j=r_2(ER/R),\qquad t=\log_2|E\cap R:C_E(F)|,
          \qquad r=j+t.
\]
Here \(C_E(F)\le R\) by the core calculation. Then
\[
             d_F(E)\ \ge\ \tfrac43 t+
             \begin{cases}
                0&j=0,\\
                \max(k,d_V(ER/R))&j>0 .
             \end{cases}                                             \tag{3}
\]
For the bound with \(k\) use the entire diagonal argument of Inactive §3. Its lower bound uses only that \(E\) is elementary, normalizes \(F\), and has group kernel on labels \(E\cap R\). For the other bound, first impose \(E\cap R\) on \(F\) at cost at least \(4t/3\) by successive kernels on the labels. Its fixed space contains \(V\), so imposing \(E\) now costs at least \(d_V(ER/R)\) more. This gives (3) and in particular
\[
                     d_F(E)\ge 31r/30 .                            \tag{4}
\]
This combines a bound for motion of whole labels with the displacement inside individual labels. The latter does not require \(R\) to centralize \(F\).

## 3. Forcing \(F\le Q\)

We detail the operator estimate needed here. On \(L=Q/\Phi(Q)\) the action of \(M/Q\) is faithful. Indeed the kernel on \(Q\) modulo automorphisms is trivial in this quotient for the outer action by \(C_M(Q)\le Q\). The kernel on \(L\) is a normal 2-subgroup by the Frattini kernel test, hence trivial. The action of \(P_0\) on \(L\) is free by coprime lifting.

Let \(b\) be an involution of \(M/Q\) acting trivially on \(A\). It centralizes \(P_0\) in the complement by faithfulness there on \(P_0\), so acts nontrivially on \(U\) by [Exceptional (1)](Exceptional.md). There is \(u\in U\), inverted by that operator, for which
\[
                        \dim [[L,b]^u,b]>60.                        \tag{5}
\]
Use a set of \(N=(q-1)/2\) distinct nonzero \(U\)-weights at a common nonzero \(P_0\)-weight as in Exceptional §3. At least \(N-\sqrt q\) are moved by \(b\), and each such functional is nonzero on the minus space of \(b\) on \(U\). Counting over that minus space yields a choice of \(u\) detected by at least \((1-1/p)(N-\sqrt q)\) moved weights. Count also their distinct Frobenius translates. On an exchanged pair detected by \(u\), the first displacement contains all pairs \(v+v^b\) from a weight space. After translation by \(u\) and a second displacement, the two scalars are reciprocal and unequal, so the whole dimension of that weight space survives. Allowing each pair to have been counted twice gives the bound
\[
                          \frac{d}{2}(1-1/p)(N-\sqrt q)>60,
\]
since \(\delta=d(N-\sqrt q)/2>75\) in Exceptional (3).

Write \(F_0=F\cap Q\). If \(F\nleq Q\), take \(e\in F\setminus Q\). Its image \(b\) centralizes \(A\) since \(F\) is elementary and contains \(A\). Moreover
\[
                      i=\log_2|F:F_0|\le2 ,
\]
by the kernel of the last projection in Exceptional (1), exactly as in Inactive §4. Choose \(u\) by (5) and put \(E=F_0^u\le Q\). The projection of \(F_0\) to \(L\) contains \([L,b]\) since \(F\) is normalized by \(Q\). The projection of \(C_E(F)\) centralizes \(b\), so
\[
                        r=\log_2|E:C_E(F)|>60 .
\]
On the other hand \(eu\) interchanges \(F_0\) and \(E\). This uses only that \(e\) normalizes \(F_0\), that it inverts \(u\) modulo \(Q\), and that \(F_0\triangleleft Q\). Consequently
\[
             31r/30\le d_F(E)
                  \le i+d_{F_0}(E)=i+d_E(F_0)\le i+r ,
\]
contradicting \(i\le2\). This proves \(F\le Q\). The argument is the double displacement comparison of [Bridge §2](../three/Bridge.md), applied to the whole orbit product rather than only its central part.

## 4. The largest elementary subgroup

For every \(m\in M\) the elementary subgroups \(F,F^m\) normalize each other since both are normal in \(Q\). If they fail to commute, (4) gives \(d_F(F^m)>d_{F^m}(F)\), and conjugation gives the reverse strict inequality. Therefore
\[
                           D=\langle F^M\rangle
\]
is a normal elementary subgroup of \(M\) contained in \(Q\). The action of \(U\) on \(D\) is faithful. Indeed a member centralizing \(F\) belongs to the common normalizer of \(A\) and a distinct commuting label \(A^x\), of order prime to \(p\) by Inactive (3).

Take a largest elementary subgroup \(B\le S\) crossing \(Q\), and write \(B_0=B\cap Q\), \(i=\log_2|B:B_0|\le2\), \(r=\log_2|B_0:C_{B_0}(D)|\). Here \(B\) centralizes \(A\) by Inactive (1). Applying (4) successively on each \(F^m\) where a remaining subgroup of \(B_0\) acts nontrivially gives \(d_D(B_0)\ge31r/30\). Indeed passing to the kernel on that subspace gains at least the stated multiple of the rank lost, and \(Q\) normalizes each \(F^m\). Comparison with \(D C_B(D)\le S\) gives
\[
                   31r/30\le d_D(B)\le r+i,\qquad d_D(B)\le62 .
\]
Yet any member of \(B\setminus Q\) has displacement at least \(\delta>75\) on \(D\). To see this take the sum of the successive quotients of \(D\) by repeated commutation with \(Q\). They give a module for \(M/Q\), still faithful on \(U\) by triangularity, with \(P_0\) free by coprime lifting. Thus the square-scalar and moved-weight estimate of Exceptional (5) applies. Passage to the quotients cannot increase displacement. This contradiction proves the asserted alternative.

The argument accounts for the full operator kernel on labels as well as motion inside them. In particular the new \(X\) need not contain \(S\), and the \(B\) of §4 need not belong to \(X\). The tests and the two kernel iterations have length bounded by the group order. They use no classification except in any subsequent treatment of the failures (1) and (2).
