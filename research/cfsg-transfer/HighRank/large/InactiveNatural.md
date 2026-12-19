# Returning from a natural binary action

Use the setting of [Inactive §1](Inactive.md), in particular \(U\) centralizes \(A\), the conjugates of \(A\) meet pairwise trivially, and a pair of distinct commuting labels has common normalizer of order prime to \(p\). Keep \(Q=O_2(M)\), \(A=\Omega_1 Z(Q)\). The graph argument below is adapted from [Return](../three/Return.md). The complement at \(p\) and the possible operators on \(U\) are different here.

First, **every 2-overgroup of \(Q\) lies in \(M\)**. Indeed if \(Q\le M_D\) for a conjugate label \(D\), then \(C_D(Q)\ne1\). But \(C_G(Q)\le M\) by centralizing a nonzero member of \(A\), so \(C_G(Q)\le Q\) by characteristic two. Thus \(C_D(Q)\le A\), giving \(D=A\). Now use the Sylow assertion of Inactive §1.

## 1. The obstruction

Suppose \(X\ge Q\) escapes \(M\). Write \(M_0=X\cap M,\ R=O_2(X)\), and suppose \(T=QR\) is Sylow at two in \(X\). Suppose an elementary abelian subgroup \(V\triangleleft X\) satisfies
\[
\begin{gathered}
 V\le Q,\qquad C_T(V)=R,\qquad Z=V\cap A,\qquad
              \dim V=2f,\quad \dim Z=f\ge1,\quad p\nmid 2^f-1,\\
             [V,b]=Z\quad (b\in Q\setminus R),\qquad Q\nleq R,\\
                       V^\#\subseteq\bigcup_{x\in X}(A^x)^\# .
\end{gathered}                                                       \tag{1}
\]
Then these hypotheses are inconsistent.

These are the properties of the natural binary plane for a quotient with \(Q\) inducing all translations, including the plane over the binary field itself. We require no multiplicity or irreducibility property of the action on \(Q/\Phi(Q)\). In the plane action the last condition follows from transitivity on the field lines if the original fixed line lies in \(A\). When each such line is in its own label and the split torus of order \(2^f-1\) fixes two labels, the prime restriction follows from Inactive (3), including when the torus is given just as a quotient of the corresponding stabilizer.

## 2. Why the \(M\)-conjugates commute

For \(m\in M\), both \(V,V^m\) lie in \(Q\), with the same displacement property (1) transported by \(m\). Thus
\[
                  [V,V^m]\ne1\quad\Longrightarrow\quad Z=Z^m .
\]
In fact any noncentralizing element of one induces the full displacement line of the other. A generator \(t\) of \(P_0\) cannot normalize \(Z\), since it acts freely on the \(2^f-1\) nonzero vectors of any invariant \(f\)-space in \(A\). Consequently the \(p\) subgroups \(V^{t^i}\) commute pairwise.

If \(v\in V\) and \(w\in V^m\) did not commute, then \(Z=Z^m\), so every \(V^{t^i}\) for \(1\le i<p\) would commute with \(w\). The product of the \(p\) translates of \(v\) would therefore fail to commute with \(w\). But this product is fixed by \(t\) and belongs to \(Q\), hence is trivial. This contradiction and conjugation give
\[
               W=\langle V^M\rangle\le Q,\qquad
               W\text{ elementary},\qquad [W,Q]\le A .              \tag{2}
\]
For later use the individual generators satisfy the sharper \([V^m,Q]=Z^m\), of dimension \(f\) even if \(\dim A\) is much larger.

## 3. A displacement margin independent of the field of the plane

Write \(\bar W=W/(W\cap A)\), a binary \(M/Q\)-module by (2), and let \(\Lambda\) be the image of \(V\), of dimension \(f\). Each vector of \(\Lambda^\#\) has trivial stabilizer in \(U\). Indeed if \(v^u=v a\) with \(v\in V\setminus Z,\ u\in U,\ a\in A\), then \(u\) fixes \(a\) and has odd order, so \(a=1\). The element \(v\) belongs to a different label \(D\) by (1), which commutes with \(A\) since \(v\in Q\). Consequently \(u\in C_G(v)\le M_D\), forcing \(u=1\).

We claim
\[
                    d_{\bar W}(s)>f+3\qquad(s\in T\setminus Q).
                                                                      \tag{3}
\]
Take \(r\in R\) with the same image modulo \(Q\) and replace it by a power giving an involution modulo \(Q\). This cannot increase displacement. It fixes \(\Lambda\) pointwise. Use the action of the complement in [Exceptional (1)](Exceptional.md), writing \(n\ge3,\ q=p^n,\ N=(q-1)/2,\ d=\operatorname{ord}_p(2)\ge3\). The action of \(P_0\) on \(\bar W\) is still free by coprime fixed-point lifting.

First suppose that \(r\) acts nontrivially on \(U\) in that complement. Its minus space \(U_-\) over \(\mathbf F_p\) has dimension \(a\ge2\). Indeed a nontrivial scalar involution is inversion, and otherwise the fixed space has size at most \(\sqrt q\) by the ratio argument for a semilinear involution. In the latter case \(n\) is even.

Split \(U\times P_0\) on \(\bar W\). The square scalars provide \(N\) distinct dual labels \(\lambda\ne0\) occurring with a fixed \(\tau\ne0\) on \(P_0\), exactly as in Exceptional §3. These yield distinct Frobenius orbits of length \(d\). At least \(N-\sqrt q\) of the \(\lambda\)'s are moved by \(r\). A uniformly counted nonzero \(u\in U_-\) lies in the kernel of each such \(\lambda\) with proportion at least
\[
                     \frac{p^{a-1}-1}{p^a-1}\ \ge\ \frac1{p+1}.
\]
Thus some \(u\ne1\) kills at least \((N-\sqrt q)/(p+1)\) of these moved labels, hence also their Frobenius translates. Each exchanged pair of weights costs at least one dimension on \(C_{\bar W}(u)\). The loss there is at least
\[
                     \frac{d(N-\sqrt q)}{2(p+1)}>3 ,
\]
since \(N-\sqrt q>q/3,\ q\ge p^3,\ p\ge5\). On the other hand the map
\[
            \Lambda\longrightarrow [\bar W,u],\qquad
                   v\longmapsto v^u+v^{u^{-1}}
\]
is injective by the trivial stabilizer property, since \(u^2\ne1\). Its values are displacements by \(r\) on the vectors \(v^u\). The two spaces \(C_{\bar W}(u)\) and \([\bar W,u]\) are complementary and \(r\)-invariant. This proves (3) in the first case.

Otherwise \(r\) centralizes \(U\) in the complement and inverts \(P_0\), since the simultaneous action has odd kernel. Then \(r\) fixes the whole span \(J=\langle\Lambda^U\rangle\) pointwise. The \(U\)-weights occurring on \(J\) span the dual, since \(U\) acts faithfully. Choose two independent ones, and \(u\ne1\) in their common kernel, possible since \(n\ge3\). The corresponding two distinct Frobenius orbits give \(\dim C_J(u)\ge2d\). This space meets \(\Lambda\) trivially, whence \(\dim J\ge f+2d\). The inversion of \(P_0\) exchanges opposite nonzero weights on \(\bar W\), so the fixed dimension of \(r\) equals its displacement. This proves (3) also in the second case.

## 4. A shortest path

Form the connected graph of right cosets of \(X,M\) in \(\langle X,M\rangle\), with edges the right cosets of \(M_0\). At a vertex \(Xg\) transport \(V,R\) by \(g\), and at a vertex \(Mg\) transport \(A,W,Q\) and the family of \(M\)-conjugates of \(V\). The data are independent of representatives. At either end of an edge, the transported \(V\) lies in the transported \(W\). The transported \(Q\) and \(R\) both lie in the edge stabilizer.

Two \(M\)-vertices must have noncommuting \(W\)'s. Otherwise their join is a nontrivial elementary abelian 2-group with normalizer containing \(M\) and \(X\), contradicting maximality as a 2-local. Choose a closest such pair \(\alpha,\beta\) and a shortest path. Then \(W_\alpha\) lies in the final edge stabilizer at \(\beta\). At an intermediate \(M\)-vertex \(\gamma\) it centralizes \(W_\gamma\) by minimality. If already in the incoming edge stabilizer, it lies in \(Q_\gamma\) by (3), since every 2-subgroup of \(M_0\) is conjugate in \(M_0\) into \(T\) and \(W,Q,A\) are \(M_0\)-invariant. This permits passage to the outgoing edge. At an \(X\)-vertex it centralizes the corresponding \(V\) by containment in the preceding \(W\), including the first step by (2). Thus it lies in the transported \(R\), since \(C_T(V)=R\) and \(R\triangleleft X\), and again it passes to the outgoing edge. The reverse argument applies to \(W_\beta\).

In fact \(W_\alpha\le Q_\beta\). Otherwise choose \(s\notin Q_\beta\) from a generating member \(V'\) of the family at \(\alpha\). Then
\[
       \operatorname{codim}_{W_\beta}(W_\beta\cap Q_\alpha)\le3,
       \qquad [W_\beta\cap Q_\alpha,s]\le [Q_\alpha,V'] ,
\]
using Exceptional (2) and the reverse path. The last image has dimension \(f\), so the displacement on \(\bar W_\beta\) is at most \(f+3\), contradicting (3) after conjugation in the final edge stabilizer. Similarly \(W_\beta\le Q_\alpha\).

It follows that \(1\ne[W_\alpha,W_\beta]\le A_\alpha\cap A_\beta\). The two labels agree, forcing the same \(M\)-vertex since \(N_G(A)=M\). This contradicts the choice of the pair.

The argument works for all \(f\), including \(f=1,2\). It needs the full orbit covering in (1). Merely knowing that the natural plane occurs as a composition factor does not supply the stabilizer property in §3. The counts use finite weight lists over the degree-\(d\) splitting field for the elementary group, and the shortest path has at most \(2|G|\) vertices. No induced action on an unspecified infinite building or presentation is required.
