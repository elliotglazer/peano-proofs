# The exceptional line at rank at least four

This is a conditional analysis of the solvable alternative in the [large-rank uniqueness conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GLBDefs.lean#L53-L95). The two versions of the exceptional line at ranks three and four have different hypotheses. In particular the Frobenius complement below is the one in the displayed source definition. It need not be the entire centralizer of the component.

We derive a restriction on **every** escaping subgroup over the 2-core when the root group acts on the centre. The lower bound on the elementary rank of a quotient is at least sixteen, and grows with the field size. Neither the classification of proper sections nor any bound on their odd ranks enters this restriction.

## 1. Setting and notation

Let \(G\) be finite nonabelian simple. Assume \(C_H(O_2(H))\le O_2(H)\) at each 2-local \(H=N_G(J)\) with \(1\ne J\) a 2-group. Let \(p\ge5\) be prime, \(M\) a solvable maximal 2-local and \(P\le M\) an abelian Sylow \(p\)-subgroup of \(G\) of rank at least four. Assume

* \(N_G(Y)\le M\) for \(Y\le P\) of rank at least two. This is the [generated core](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GeneratedCore.lean#L9-L12).
* Every 2-local meeting \(M\) in \(p\)-rank at least two is contained in \(M\).
* A line \(P_0\le P\) is weakly closed in \(P\) under \(G\), and the normalizers of all the other lines in \(P\) lie in \(M\).
* Write \(C=C_G(P_0)\), \(L=E(C)\), \(V=C_G(L)\). Here we use the layer only as a characteristic subgroup. We have \(L\simeq\mathrm{PSL}_2(q)\), \(q=p^n\), \(n\ge2\), with \(L\nleq M\). The \(p\)-subgroups of \(V\cap C\) are cyclic.
* Put \(Q=O_2(M)\ne1,\ W=O_{p'}(M),\ K=O_{p'}(C)\). The group \(WP_0\) is Frobenius with kernel \(Q\) and complement \(KP_0\). In particular every nonidentity element of \(KP_0\) acts without nonidentity fixed points on \(Q\).

Use right conjugation. Set
\[
 U=P\cap L,\quad T=P\cap V,\quad B=N_M(P_0),\quad
 A=\Omega_1 Z(Q),\qquad k=\dim_{\mathbf F_2} A.
\]
We first give the local calculation independently, to keep track of the weaker information on \(V\). The analogue to compare is [the rank-three calculation](../../B7/ClauseB.md).

## 2. The local group

We have
\[
 \begin{gathered}
      P=U\times T,\quad U=(\mathbf F_q,+),\quad T\text{ cyclic},
      \qquad E=\Omega_1(P)=U\times P_0,\quad n\ge3,\\
      W=Q\rtimes K,\qquad M=Q\rtimes B,\qquad
      N_G(P_0)=L B,\qquad M\cap L=N_L(U),\\
      V\cap C=KT,\qquad C_B(E)=U\times KT,\qquad
      B/C_B(E)\ \le\ \Gamma L_1(q)\times\mathbf F_p^\times .
                                                        \tag{1}
 \end{gathered}
\]
In the last line \(U\) is the first module and \(P_0\) the second. The action contains all pairs \((s,1)\) with \(s\) a nonzero square of \(\mathbf F_q\).

Indeed \(P\le C\), so \(U\) is Sylow in \(L\). The \(q+1\) Sylow groups of \(L\) are its point groups on the projective line. Upper translations form \(U\), and its normalizer is the upper triangular subgroup inducing the square scalars. These statements follow by multiplying the two triangular matrices, counting ordered bases in dimension two and observing that the translations fix just one point. The action on the points is faithful since a matrix fixing every line is scalar. The group \(L\) is simple here. Opposite translations generate it by elimination, and translations are commutators with a nonidentity square scalar. Thus \(L\) is perfect. A nontrivial normal subgroup is transitive by double transitivity and faithfulness, giving a solvable quotient from the point stabilizer and hence the whole group.

Now \(P_0\le V\), \(L\cap V=1\). Each member of \(P\) acts on the points commuting with the regular translations away from their fixed point, so acts by a translation. After removing it, the action on \(L\) is trivial by faithfulness on points. This proves the assertion on \(P\), using the hypothesis on \(V\cap C\) for cyclicity. Its rank is \(n+1\), whence \(n\ge3\). In particular \(N_G(U)\le M\) and \(V\le M\). The subgroup \(K\) centralizes \(L\), since both are normal in \(C\) with trivial intersection. We have \(K\le W\) by the quotient of order \(p\) of \(WP_0\) by \(W\). Counting in the Frobenius decomposition gives \(W=QK\). Also \(K\) has odd order since an involution cannot act freely on \(Q^\#\), of odd size.

For a solvable group \(J\) with abelian Sylow \(p\)-subgroup \(P_J\), its image modulo \(O_{p'}(J)\) has a normal Sylow \(p\)-subgroup. Indeed the Fitting subgroup of that quotient is its \(p\)-core, centralized by the image of \(P_J\), and is self-centralizing by I, Chapter 2. Consequently \(M=W N_M(P)\) by Sylow conjugacy in \(WP\). Weak closure gives \(N_M(P)\le B\), and \(K\le B\). Since \(N_Q(P_0)=C_Q(P_0)=1\), the asserted split follows. Sylow conjugacy in \(L\) and \(N_G(U)\le M\) give \(N_G(P_0)=LB\). Also \(M\cap L\) contains the maximal subgroup \(N_L(U)\), giving equality. Thus \(B\) normalizes \(U\).

Apply the same solvable-group observation to \(V\cap C\). It has \(p'\)-core \(K\) by normality in \(C\), and Sylow group \(T\). In the quotient by \(K\), the image of \(T\) is normal and self-centralizing. Its automorphisms fixing its line form a \(p\)-group by reduction of units modulo \(p\). As \(P_0\) is central here, the quotient is just the image of \(T\). This proves \(V\cap C=KT\). The projective-line calculation again gives \(C_B(E)=U\times KT\). On \(U\), the group \(B\) normalizes the scalar squares because it normalizes \(N_L(U)\). These squares generate the entire field algebra, since their number \((q-1)/2\) exceeds the size of a proper subfield. Conjugation on the algebra is a field automorphism, and a linear map commuting with all multiplications is itself multiplication. This proves (1).

Two consequences will be useful. Every elementary section of a 2-subgroup of \(M/Q\) has rank at most
\[
              h=2+\mathbf1_{2\mid n}\le3.                         \tag{2}
\]
Indeed \(C_B(E)\) is odd and the three cyclic factors in (1) give this bound by taking intersections and images. Also **each nonidentity element of \(KT\) acts freely on \(Q^\#\)**. It suffices to check its prime-order powers. At \(p\) they are conjugate to members of \(P_0^\#\) in \(KT\). At any other prime they belong to \(K\). This says nothing about elements of \(V\) outside \(V\cap C\).

## 3. Large displacement and small supports

Assume from now on that \([A,U]\ne1\). Put
\[
  d=\operatorname{ord}_p(2),\quad N=(q-1)/2,\quad
  \delta=d(N-\sqrt q)/2,\quad
  s=\left\lceil\log_2\!\left(1+N(2^d-1)\right)\right\rceil .
                                                           \tag{3}
\]
All nonintegral bounds can be read by squaring nonnegative quantities or comparing integral powers. We have \(d\ge3,\ q\ge125,\ \delta>75,\ \delta-3>s\ge10\). Indeed \(d=3\) requires \(p=7,\ q\ge343\), and otherwise \(d\ge4\). For the upper comparison use \(s\le \log_2 q+d\), \(\log_2 q\le q/12\) in this range, and \(\delta>dq/6\).

Maximality gives \(N_G(A)=M\). In fact
\[
              C_G(A)=Q,\qquad k\ge Nd .
                                                               \tag{4}
\]
For the first assertion the kernel in \(B\) meets \(U\) trivially by irreducibility of the scalar squares, and meets \(P_0\) trivially by freeness. It therefore centralizes both normal subgroups, so lies in \(U\times KT\). Conjugate a kernel element \(uv\) in this product by a nonidentity square scalar from \(L\). This leaves \(v\) unchanged and forces \(u=1\) by the trivial intersection. Now use freeness of \(KT\).

For the dimension calculation split \(E\) on \(A\) over a finite field containing the \(p\)-th roots of unity. Label weights by \((\lambda,\tau)\in U^*\times P_0^*\) over \(\mathbf F_p\) using a primitive root. We have \(\tau\ne0\) by freeness and some \(\lambda\ne0\) occurs. Hold \(\tau\) constant and use the scalar squares. This gives \(N\) distinct weights since the difference of two distinct scalars is invertible. These lie in distinct Frobenius orbits of length \(d\), since a nonzero \(\tau\) has that length. Each orbit gives a binary summand of dimension at least \(d\). The summands descend by Frobenius invariance of their projections, or by row reduction in the splitting field. This proves the bound in (4).

Call a nonzero vector of \(A\) protected if it is centralized by a plane of \(E\). It then has centralizer contained in \(M\) by the 2-local intersection hypothesis. In particular any nonzero vector supported on at most two of the orbit summands just used is protected. The rank \(n+1\ge4\) leaves at least two dimensions in the common kernel. More generally any support whose weights span at most \(n-1\) dimensions works.

For an involution \(b\) of \(M/Q=B\) we claim
\[
 \begin{split}
       \dim[A,b]&\ge\delta,\\
       [A,b]&\text{ contains a subspace of dimension }>h
           \text{ all of whose nonzero vectors are protected}.      \tag{5}
 \end{split}
\]
Here the bracket denotes the image of the linear difference. For the first assertion an involutory field-semilinear map on \(U\) other than the identity fixes at most \(\sqrt q\) dual vectors. A nonidentity scalar fixes only zero, and otherwise its field part has order two. For a map \(z\mapsto a z^{\sqrt q}\) the ratio of any two nonzero fixed elements belongs to the subfield. Transposing the difference preserves nullity. If the action on \(U\) is trivial then (1) forces inversion on \(P_0\) and no occurring weight is fixed. Among the \(Nd\) weights used in (4), at least \(d(N-\sqrt q)\) are moved. Each exchanged pair contributes at least one dimension, including when just one of its members is being counted.

For the second assertion, an exchanged pair of binary summands gives a protected diagonal image of dimension at least \(d\). If no two are exchanged, a moved weight in a preserved summand entails a nontrivial involution on its Frobenius orbit, hence \(d\) even and an image of dimension at least \(d/2\) there. There are at least two such summands by the preceding count, giving at least \(d\) dimensions on their sum.

The only remaining possibility is \(p=7\), \(d=h=3\), \(n\) even. Here a moved weight must have its whole binary summand exchanged since \(d\) is odd. Choose one of the moved weights \((\lambda,\tau)\) above with \(\lambda\ne0\). All six weights \((c\lambda,\tau)\), \(c\in\mathbf F_7^\times\), occur since the prime-field scalars are squares when \(n\) is even. All six are moved, and they represent six distinct summands. Choose two disjoint exchanged pairs among them and their images. The weights in this union lie in the span of \((\lambda,0),(\lambda^b,0),(0,\tau)\), of dimension at most three. As \(n\ge4\), the six-dimensional sum of two diagonal images works. This completes (5).

## 4. Intersections and overgroups of the core

For \(D=A^g\) use the subscript \(D\) to denote the corresponding transported groups, well-defined for \(M,Q\) by \(N_G(A)=M\). The protection test at \(D\) uses the transported elementary group for the chosen \(g\).

Write \(J(S)\) for the subgroup generated by the largest elementary abelian subgroups of a 2-group \(S\), where largest refers to order. For \(S\) Sylow in \(M\), all these elementary subgroups lie in \(Q\). Indeed if \(B_1\) is one crossing \(Q\), the group \(A(B_1\cap Q)\) is elementary. Its gain over \(B_1\cap Q\) in dimension is at least \(\delta\) by (5), whereas the gain for \(B_1\) is at most \(h\). Thus
\[
        J(S)=J(Q),\qquad N_G(J(S))=M .
\]
Here \(J(Q)\ne1\) is normal in \(M\), so maximality applies. It follows that \(N_G(S)\le M\), hence \(S\) is Sylow in \(G\) by normalizer growth. If \(Q\le S^g\), then \(J(Q)\le J(S^g)\) by equality of the largest orders, hence equality of the subgroups and \(g\in M\). In particular **every 2-overgroup of \(Q\) lies in \(M\)**, and \(Q_D\le M\) implies \(D=A\) by Sylow conjugacy.

Consequently for \(D\ne A\) no nonzero member of \(A\cap D\) is protected in \(A\). Otherwise \(Q_D\) centralizes that vector and lies in \(M\). Pick one \(d\)-space in each of the \(N\) distinct summands of §3. The set consisting of zero and their nonzero vectors maps injectively to \(A/(A\cap D)\), since every nonzero difference has at most two summands. We have proved
\[
                 \operatorname{codim}_A(A\cap D)\ge s .             \tag{6}
\]
No assumption that the conjugates commute was needed. In fact
\[
                    \operatorname{codim}_A(A\cap D)\ge16 .           \tag{6a}
\]
Identify \(U^*\) with the field by taking all scalar multiples of a fixed nonzero functional. With \(\tau\) fixed, the \(N\) labels used in §3 can thus be taken to be the nonzero squares. On an affine flat of dimension \(n-2\) their labels \((\lambda,\tau)\) span at most \(n-1\) dimensions. All their binary summands together therefore give a subspace consisting of zero and protected vectors. Its dimension is at least \(d\) times the number of selected labels on the flat.

Partition the field into translates of one such flat. The average number of squares is \(N/p^2=(p^{n-2}-p^{-2})/2\). For \(n\ge4\) this gives at least 13 labels and for \(n=3,\ p\ge11\) at least six, sufficient in either case. At \(n=3,\ p=5,7\) take the line consisting of the translates by the prime field of a root of \(X^3+X+1,\ X^3+3\), respectively. At five the first polynomial takes the values \(1,3,1,1,4\) on \(0,1,2,3,4\). At seven the second takes value 3 at zero and 2 or 4 elsewhere. Neither has a root, so both cubics are irreducible over the specified fields. The norm of a root minus \(u\) is the negative polynomial value at \(u\). Being a square is equivalent to having square norm by cyclicity. At five this gives four squares on the line, and at seven use the negative of the line to get six. The dimensions are at least 16 and 18 respectively. This proves (6a).

Also
\[
                D\le M\quad\Longleftrightarrow\quad
                D\le Q\quad\Longleftrightarrow\quad [A,D]=1 .      \tag{7}
\]
For the first implication \(D\cap Q\) has codimension at most \(h\) in \(D\). It therefore contains a nonzero protected vector in \(D\), for instance by using two summands. Hence \(A\le M_D\) and \(A\cap Q_D\) has codimension at most \(h\) in \(A\). As \(D\) fixes this subspace pointwise, (5) forces \(D\le Q\). The other assertions follow from (4).

Now let \(H\ge Q\) have \(R_H=O_2(H)\) with \(C_H(R_H)\le R_H\). Then
\[
             \langle A^H\rangle\ \le\ Q\cap R_H
                    \quad\text{is elementary abelian}.               \tag{8}
\]
Indeed \(Q R_H\le M\). If \(R_H\le Q\), then \(A\le C_H(R_H)\le R_H\) and all its translates lie in \(Q\). Otherwise use an element of \(R_H\) inducing an involution in \(M/Q\). The difference on \(A\) takes values in \(A\cap R_H\), so this intersection contains a subspace as in (5). For each \(D=A^x,\ x\in H\), we have \(R_H\le M_D\). By (2) that subspace contains a nonzero protected vector belonging to \(Q_D\), whence \(D\le M\). Now (7) puts every translate in \(Q\). In both cases they commute pairwise, by translating any one to \(A\). Their product is normal in \(H\), giving (8).

In particular intersecting conjugates of \(A\) commute, by applying (8) to the centralizer of a shared involution at both centres. For \(D\ne A\) commuting with \(A\) we also have \(p\nmid |M\cap M_D|\). To see this, move a common line by \(M\) into \(P\) and adjust the second Sylow subgroup there. A line other than \(P_0\) has centralizer contained in \(M\), so both abelian Sylow groups lie in \(M\), and conjugacy in \(M\) and \(N_G(P)\le M\) give \(M_D=M\). In the remaining case weak closure gives a conjugator in \(N_G(P_0)=BL\), so \(D\in A^L\). The action on this orbit is the projective line action by (1). Double transitivity would make all its members commute, and their elementary product would have normalizer containing \(L\) and meeting \(M\) in \(U\), impossible.

## 5. An escaping subgroup

Suppose \(H\ge Q\) escapes \(M\), meaning \(H\nleq M\), and \(\langle A^H\rangle\le Q\). The latter follows from (8) for any \(H\) of characteristic two. Choose a subgroup \(X\) minimal over \(Q\) in \(H\) escaping \(M\), and set
\[
 R=O_2(X),\quad M_0=X\cap M,\quad Y=X/R,\quad
 W_0=QR/R,\quad D_0=\operatorname{core}_Y(M_0/R),\quad
 F=\langle A^X\rangle .
\]
We give the key conclusions.

1. \(M_0\) is the unique maximal subgroup of \(X\) containing \(Q\). The subgroup \(D_0\) is central of odd order in \(Y\), which is generated by conjugates of \(W_0\).
2. \(F\le R\cap Q\) is elementary abelian. There is an elementary abelian \(B_1\le Q\) with \(\bar B_1=B_1 R/R\) of rank \(j\ge\max(s,16)\), satisfying
\[
 \operatorname{codim}_F C_F(B_1)\le
 \begin{cases}
 j &\text{if }j<\delta-3,\\
 \delta j/(\delta-3)&\text{in all cases}.
 \end{cases}                                                       \tag{9}
\]
3. There is a binary \(Y\)-module with kernel contained in \(D_0\) and displacement of \(\bar B_1\) at most the right side of (9).

For 1, \(R\le M_0\) since \(RQ\le M\), and uniqueness follows by minimality. If \(C_0\) is the core of \(M_0\) in \(X\), a Sylow subgroup of \(X\) at two containing \(Q\) lies in \(M_0\) by §4. Its intersection with \(C_0\) is a Sylow subgroup of \(C_0\), whose normalizer contains \(Q\). By the Frattini argument this normalizer cannot be proper, so the intersection equals \(R\). This proves oddness of \(D_0\). The normal closure of \(Q\) in \(X\) escapes \(M\), since \(Q^x\le M\) implies \(x\in M\) by §4. Hence it equals \(X\). As \(W_0\) and \(D_0\) are normal of coprime orders in \(M_0/R\), they commute. Generation gives centrality.

Now \(F\le Q\) by choice and all its generating translates commute as in (8). This gives \(F\le R\). By (4) the subgroup \(C_X(F)\) lies in \(Q\), hence in \(R\). Choose a largest elementary subgroup \(B_1\) of \(Q\) crossing \(R\). Such a choice exists since otherwise \(J(Q)=J(R)\) by §4 and \(R\le M\), forcing \(X\le M\).

Put \(B_0=B_1\cap R\), \(i=\log_2|B_0:C_{B_0}(F)|\), and \(j=\log_2|B_1:B_0|\). Comparison with the elementary group \(C_{B_1}(F)F\le Q\) gives
\[
        d_F(B_1):=\operatorname{codim}_F C_F(B_1)\le j+i .
\]
We also have \(d_F(B_1)\ge\max(s,16)\). Indeed \(B_1\) does not centralize \(F\), so some member moves some \(D=A^x,\ x\in X\), either as a subgroup or as vectors. If it moves the subgroup then its fixed subspace in \(D\) has codimension at least \(\max(s,16)\) by (6) and (6a). Otherwise a nonidentity induced involution has displacement at least \(\delta\) by (5).

The effect of \(B_0\) admits a separate bound. It normalizes every \(D\) by \(R\le M_0^x\). If it acts nontrivially on one, pass to the kernel on that \(D\). This loses at most \(h\) ranks in \(B_0\), by (2), and gains at least \(\delta\) dimensions in the fixed space on \(F\), by counting the gain on \(D\) alone. Repeat until reaching \(C_{B_0}(F)\). Thus
\[
              \delta i/3\ \le\ d_F(B_0)\ \le\ j+i .
\]
If \(i>0\), already the first step costs \(\delta\), and the same iteration with \(\lceil i/3\rceil\) steps gives \(j\ge\delta-3\). This proves (9) and \(j\ge\max(s,16)\). In particular no assumption \(R\le Q\) was inserted in taking this quotient.

For 3, take the direct sum of the successive quotients of \(F=F_0,\ F_{a+1}=[F_a,R]\). This chain ends at zero by triangularization for a 2-group in characteristic two, obtained by repeatedly taking a nonzero fixed vector on the quotient. The sum is a \(Y\)-module and passage to the quotients cannot increase displacement. The kernel on the sum in \(X\) acts on \(F\) through a 2-group of triangular transformations. Its kernel there is \(C_X(F)\le R\). Consequently the kernel on the sum is contained in \(R\) by normality. In fact the \(Y\)-module is faithful.

## 6. Scope

The comparison in §5 is conditional on an escape over \(Q\), and §§3–5 use the action of \(U\) on \(A\). For example failure of the trivial-intersection property of \(A\) gives such an escape by a centralizer and (8), since \(Q_D\le M\) cannot hold for \(D\ne A\). More generally any normalizer of a nonidentity 2-subgroup containing \(Q\) and escaping \(M\) suffices. These results alone do not prove existence of one of these normalizers, or exclude the case where \(U\) centralizes \(A\).

The projections, module decompositions, intersections and chains here are finite constructions on subgroups and maps of a supplied finite group. The field containing \(p\)-th roots of unity can be built by bounded polynomial search in degree \(d\le p-1\) as in I, Chapter 3. All dimension estimates use finite weight lists, cardinalities or inequalities on integers. Membership in a class of groups satisfying an inductive theorem was not used in selecting \(X\). This gives a paper argument in the finite-table interpretation of \(I\Sigma_1\).
