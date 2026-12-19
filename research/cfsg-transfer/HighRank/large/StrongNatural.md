# A natural action above a Sylow subgroup normalized at high odd rank

Let \(G\) be finite of characteristic two type. Let \(H<G\) be strongly \(p\)-embedded, \(p\) odd, and assume
\[
 D\ \text{a 2-local},\quad r_p(H\cap D)\ge2
             \quad\Longrightarrow\quad D\le H .                         \tag{1}
\]
Suppose \(T\in\operatorname{Syl}_2(H)\) is nonidentity and \(N_H(T)\) contains an elementary abelian group \(P\) of order \(p^4\). This last condition holds if \(r_p(H)\ge4\) and \(H/O_{p'}(H)\) is odd. Indeed the Sylows at two of \(O_{p'}(H)\) are then Sylow in \(H\), and \(P\) fixes one of them since their number is prime to \(p\). Use conjugacy in \(H\).

Write \(A=\Omega_1 Z(T)\). Suppose \(T\le X\nleq H\) and \(V\triangleleft X\) is elementary abelian with the following properties.

* \(V\le T\), \(R=C_T(V)\triangleleft X\), and \(X/R=\mathrm{SL}_2(q)\), \(q=2^f\), \(f\ge1\), acting naturally on \(V\).
* \(A\) is the whole fixed field line in \(V\) for the translations \(T/R\).

**Theorem.** Such an \(X\) does not exist. First we force \(q=2\). In this last case write \(Y=N_G(A)\), \(U=O_2(Y)\). The group \(Y/U\) acts faithfully on \(L=U/\Phi(U)\), and the centre of its Sylow \(T/U\) contains an elementary abelian subgroup \(B\) with
\[
    r_2(B)\ge4\operatorname{ord}_p(2)-1,\qquad
    [L,B,B]=0,\qquad
    \operatorname{codim}_L L_0\le1,\qquad \dim[L_0,B]\le1             \tag{2}
\]
for a subspace \(L_0\le L\). In particular \(r_2(B)\ge7\), and \(r_2(B)\ge11\) for \(p\ge5\). The [quadratic Sylow bound](SylowQuadratic.md) makes this impossible.

The proof needs neither a catalogue nor any bound on the ranks of subgroups at other primes. The two-vertex and line arguments refine [Return](../three/Return.md) and [Intersection](../three/Intersection.md). In §5 the regular action of the translations gives a direct comparison for \(q\ge4\).

## 1. Containment and the group at a line

Both \(N=N_G(T)\) and \(Y=N_G(A)\) lie in \(H\) by (1). Normalizer growth gives \(T\in\operatorname{Syl}_2(G)\). In particular \(T/R\) is the full translation group in the assumed coordinates. Inside \(X\), \(N_X(T)=N_X(A)\) is the point stabilizer in the line action. Indeed on the projective line a full translation subgroup fixes just one point and is the normal Sylow 2-subgroup of that point stabilizer.

For \(x\in X\setminus H\) we have \(C_G(V)\le Y\cap Y^x\le H\cap H^x\), so
\[
                             p\nmid |C_G(V)|.                         \tag{3}
\]
In particular this conclusion uses only centralization of the two full lines. There is no need for centralizer containment on their individual vectors.

We have \(A\le U\le T\) and
\[
                       V\le U,\quad [V,U]\le A .
\]
Indeed \(A\triangleleft Y\). The joint kernel in \(Y\) on \(A\) and \(U/A\) is a normal 2-group. An odd-order member of it centralizes \(U\) by iterating the changes in \(A\), which it centralizes, and \(C_Y(U)\le U\) by characteristic two. Every member of \(V\) belongs to the kernel because \(V\le T\) and \([V,T]=A\). Here and throughout, for a translation acting nontrivially the whole displacement space on \(V\) equals \(A\).

## 2. Conjugation within the Sylow normalizer

Put \(W=\langle V^N\rangle\). We claim
\[
                W\le U,\qquad W\text{ elementary abelian},\qquad
                              [W,T]=A .                              \tag{4}
\]
Only commutation needs proof. Suppose \(J=V^n\), \(n\in N\), does not centralize \(V\). Then \(C_J(V)=C_V(J)=A\), by the natural translation action at both copies. Hence \(T=RJ\) and \(T=R^n V\), since \(|J:A|=|T:R|=q\). Also \([R,J]\le A\).

The action of \(X\) on \(R/V\) modulo inner automorphisms factors through \(X/R\) and is trivial on \(T/R\). Its conjugates generate \(X/R\) by the two opposite translation groups. Thus every odd-order element of \(X\) centralizes \(R/V\). Take \(c\in X\) of order three. It acts without nonzero fixed vectors on \(V\), since a determinant-one plane matrix of order three has two nonidentity eigenvalues. As \(V\le Z(R)\), each coset of \(V\) in \(R\) has a unique \(c\)-fixed representative. Thus \(R=V\times C_R(c)\) and \(R'\cap V=1\).

Put \(C=C_T(VJ)\). Then \(T=VJC\). In fact \(T=RJ\) and \(R=VC\) by the full image of \(V\) on \(J\). For \(w\in W\cap C\), \([w,R]\le R'\cap A=1\) by \(C\le R\). Since \(w\) centralizes \(J\), it belongs to \(Z(T)\). This proves
\[
              W=VJ(W\cap Z(T)).
\]
On \(W/(W\cap Z(T))\) we therefore have two field coordinates \(V/A,J/A\) and the commutator pairing to \(A\) is the determinant
\[
                         (x,y),(s,t)\longmapsto xt+ys .
\]
Use the given coordinates of \(V\) and the map \(J/A\to T/R\) for these identifications. The two axes have trivial intersection after projection since the action across the axes is nonsingular.

The action of \(P\) on this quotient is faithful. Any element in the kernel centralizes \(A=[V,J]\) by the determinant formula. It changes a member of \(V\) by a central factor of \(T\) which has square one, hence belongs to \(A\). Its odd order therefore makes it centralize \(V\), and (3) applies.

Every induced linear operation on this binary space permutes the field lines because zero determinant detects precisely the collinear pairs. Such an operation is field-semilinear. After composing with a field-linear map to fix the two basis vectors it acts by two additive bijections on the axes. The diagonal line gives the same function on both, and the lines of every slope give multiplicativity. But \(\Gamma L_2(q)\) has odd elementary rank at most three. The field automorphisms contribute at most one, and commuting matrices of odd prime order are simultaneously diagonalizable over a splitting field, contributing at most two. This contradicts the rank of \(P\), proving (4).

## 3. The nearest pair

Take the graph of right cosets of \(X,N\) in \(\langle X,N\rangle\), with edges the cosets of \(X\cap N\). Transport \(R,V\) at \(X\)-vertices, and \(A,T,W,U\) at \(N\)-vertices by right conjugation. Each datum is invariant under its vertex stabilizer. At an edge, \(V\le W\) and \(R\le T\).

Some two \(N\)-vertices have noncommuting \(W\)'s, since otherwise their join would be a nonidentity normal elementary 2-subgroup of \(\langle X,N\rangle\), and (1) would imply \(X\le H\). Take a closest such pair \(\alpha,\beta\) and a shortest path. Then
\[
                   W_\alpha\le T_\beta,\qquad W_\beta\le T_\alpha .
\]
Indeed move \(W_\alpha\) along the path. It starts in \(T_\alpha\). At any \(X\)-vertex the corresponding \(V\) lies in the preceding \(W\), centralized by \(W_\alpha\) by minimal distance and (4). Thus \(W_\alpha\) lies in the incoming \(T\) and centralizes \(V\), so lies in \(R\) and passes to the outgoing \(T\). The same argument works from the other end.

Some two generating planes \(V',V''\) of the two \(W\)'s do not commute. The action from either end on the opposite plane therefore gives the full displacement line there. It follows that
\[
                  [W_\alpha,W_\beta]=A_\alpha=A_\beta.               \tag{5}
\]
Consequently \(U_\alpha=U_\beta\), as these are the 2-cores of the normalizer of that line. The path has length at least four. Indeed at an \(X\)-vertex distinct incident edges have distinct lines by §1.

## 4. The pencil of lines

Transport the first edge to the base edge. Denote the \(q+1\) neighbors of the first \(X\)-vertex by indices \(i\), with \(i=0\) at \(\alpha\) and \(i=1\) on the path toward \(\beta\). Their groups \(A_i\) are precisely the field lines of \(V\). Each \(W_i\) lies in \(R\) by (4) and centralization of \(V\). For \(i\ne j\),
\[
                     [W_i,W_j]\le A_i\cap A_j=1 .
\]
Hence \(D=\langle W_i:i\rangle\le R\) is elementary abelian and normal in \(X\). The group \(W_\beta\le U_0\) centralizes \(W_1\) by minimal distance, hence lies in \(R\).

There is a subgroup \(B_0\le U_0\) with
\[
                [B_0,U_0]\le A_0,\qquad B_0 R=T_0 .
\]
In fact use \(V',V''\) of (5) and conjugate the pair by a member of \(N\) sending \(V'\) to \(V\). The image of \(V''\) is \(B_0\). It lies in \(U_0\) by (5) and satisfies the commutator bound there. Because \(V\) also lies in \(U_0\), its action on \(B_0\) comes from inside the transported Sylow subgroup at the other end. A nontrivial translation has just the line \(A_0\) as fixed space there. Thus \(B_0\cap R=C_{B_0}(V)=A_0\), proving the projection assertion. Transport by \(X\) for the corresponding \(B_i\) at every index.

If \(w\in R\cap U_i\) centralizes \(W_j\) at one \(j\ne i\), then it centralizes all \(W_k\) with \(k\ne i\). Indeed \(B_i\) is transitive on those indices and changes \(w\) only by members of \(A_i\le V\le W_k\), which centralize every \(W_k\). Applied at 0 this gives
\[
         [W_\beta,W_j]=1\ (j\ne0),\qquad [W_\beta,W_0]\ne1.         \tag{6}
\]
We will also use
\[
                 W_j\cap U_i=W_*:=\bigcap_k W_k\qquad(j\ne i).
                                                                       \tag{7}
\]
Indeed a member of \(W_j\cap U_i\) is changed by \(B_i\) only by members of \(A_i\), so belongs to all \(W_k\) for \(k\ne i\). Apply the same argument at \(j\) using a third index to get membership also in \(W_i\). This step still works at \(q=2\).

## 5. A quadratic action on a regular orbit

Modulo \(V\) the action of \(B_i\) on \(D\) is quadratic, since
\[
              [D,B_i]\le U_i,\qquad [U_i,B_i]\le A_i .
\]
Here \(D\le R\le T_i\) normalizes \(U_i\). On the other hand (6) shows that \(W_0\) is not contained in the span of the other \(W_j\). Thus the same holds at every index by transitivity. Quotient \(D\) by the \(X\)-invariant sum
\[
                 \sum_i\left(W_i\cap\sum_{j\ne i}W_j\right).
\]
This contains \(V\). The images of the \(W_i\)'s are nonzero and independent as a family. Indeed in the quotient any relation lifts to a relation in \(D\) after subtracting terms of the displayed sum within their own coordinates, so each term of the relation is zero in the quotient.

The translations at \(i\) permute the other \(q\) nonzero summands regularly. If \(q\ge4\), take two independent translations \(s,t\). On a nonzero vector in any one of those summands, \((s-1)(t-1)\) gives four nonzero terms on distinct summands, contradicting quadraticity. Thus \(q=2\).

## 6. The binary remnant

Now \(\dim A=1,\ \dim V=2,\ |T:R|=2\). Every \([W_*,R]\) lies in every \(A_i\), so is trivial. The involution of \(T/R\) acting on \(W_*\) has fixed space \(A\) by \(W_*\le T\) elementary. Its displacement has square zero, giving \(\dim W_*\le2\) and \(W_*=V\).

For \(v\in V\setminus A\), \(C_P(v)=1\), since \(P\) centralizes \(A\) and (3) holds. Thus \(P\) acts faithfully on \(W/A\). An element of \(P\) acting trivially there would act trivially on \(W\) by odd order. At least four independent weights occur after adjoining the \(p\)-th roots of unity, and their distinct Frobenius orbits have length \(\operatorname{ord}_p(2)\). It follows that
\[
                     \dim W-\dim V\ge4\operatorname{ord}_p(2)-1.
\]
Take \(B=W_1U_0/U_0\). By (7) it has this lower bound on its rank. Since \([R,W_1]\le A_1\le V\le U_0\) and \(T_0=R U_0\), \(B\) centralizes \(T_0/U_0\). The module \(L=U_0/\Phi(U_0)\) is faithful for \(Y/U_0\) by the Frattini kernel test, \(C_Y(U_0)\le U_0\) and \(O_2(Y/U_0)=1\). Its subspace \(L_0\) given by the image of \(R\cap U_0\) has codimension at most one. Then \([L_0,B]\) lies in the image of \(A_1\). Finally \(U_0\le T_0\le X\) normalizes the elementary \(D\) containing \(W_1\), giving \([U_0,W_1,W_1]=1\). This proves (2).

Apply [SylowQuadratic](SylowQuadratic.md) to \(J=Y/U_0\) on \(L\), with \(S=T_0/U_0\). This is a full Sylow subgroup since \(T_0\le Y\le H\). The group has trivial normal 2-subgroup, and (2) gives all the module conditions. Consequently \(r_2(B)\le4\). But \(\operatorname{ord}_p(2)\ge2\) for every odd prime, so \(r_2(B)\ge7\), the final contradiction.

All graph and module arguments above use finite vertex sets, at most \(2|G|\) cosets, and linear operations over bounded splitting fields. This excludes a specified escaping natural action. It does not produce such an action from strong embedding alone.
