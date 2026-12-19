# The cubic and the full 27-dimensional action at width twenty-eight

Assume the width-twenty-eight row of [Bridge](Bridge.md), with the notation and results of [Width28Point](Width28Point.md). For \(v\in I_t\) put
\[
 D=D_v,\qquad K=K_v=D\cap N,\qquad
 J=v^{\perp_\beta}/\langle v\rangle\text{ in }W_t,\qquad
                  H=\Gamma_v/D .
\]
Thus \(\dim D=27,\ \dim K=17\), and \(D/K=J\) is the ten-dimensional hyperbolic parameter space with norm \(Q\) and polar form \(\beta\). The class of marked elements \(\mathcal A=t^\Gamma\cap D\) has size 139503. Put \(f=f_v\) and let \(\tau\) denote its third polarization from [Tensor](Tensor.md).

**Theorem.** The action of \(H\) on \(D\) is faithful and is exactly the 27-dimensional matrix group of [E6Matrices](E6Matrices.md) in plus type. In the weight coordinates there the cubic \(f\) is the sum of the 45 square-free triple products whose three weights sum to zero. The group is the full linear stabilizer of \(\tau\). The rank-ten contractions of \(\tau\) are exactly the members of \(\mathcal A\).

## 1. The point stabilizer and its elementary subgroup

We record first the order of \(H\) without using any recognition. The centralizer of \(D\) in \(\Gamma\) is \(D\) itself. Indeed a centralizing element fixes \(v\) by the unique fixed line of the point group and centralizes \(t\). On \(W_t\) it centralizes all the additions at \(v\), hence is one of those additions. To see this, conjugation transports their parameters by the induced isometry of \(J\). If that action is trivial, the image of a dual vector determines the isometry by pairing, giving an addition. Remove this action by \(D\). The remaining kernel is \(N\) by [SharedCentralizer](SharedCentralizer.md) and the single Clifford copy at this width. In \(N\) the centralizer of \(K\) is \(K\) by the maximal singular commutator pairing, as claimed.

By [Socle](Socle.md) and SharedCentralizer we have \(\Gamma\) simple, \(C_\Gamma(t)/N=\Omega^+_{12}(2)\), \(|N|=2^{33}\). The action on \(I_t\) is the full even action on singular points. Its point stabilizer has order \(2^{10}|\Omega(J)|\) by the orthogonal additions and the even subgroup on a hyperbolic complement. Thus
\[
          |H_t|=2^{16}|\Omega(J)|,\qquad |H|=139503\,|H_t| .              \tag{1}
\]
Here transitivity on \(\mathcal A\) follows by adjusting a conjugator at the endpoint using the transitivity on its singular points. The image \(U\) of \(N\) in \(H_t\) is elementary of order \(2^{16}\).

We recall the Clifford coordinates explicitly. Let \(S,S'\) be the even and odd exterior spaces on five binary positions, paired by complementary monomials. Write \(C_p\) for the operator of \(p\in J\), with the five hyperbolic pairs acting by insertion and deletion. The relations are
\[
          C_p^2=Q(p),\qquad C_p C_q+C_q C_p=\beta(p,q).
\]
Each \(C_p\) is self-adjoint for the complementary pairing. On \(Z=N/\langle t\rangle\) the space \(K/\langle t\rangle\) identifies with \(S\), and its quotient with \(S'\). Indeed in the monomial basis of [Clifford §§4–6](Clifford.md) use \(v\) as deletion of a sixth position, choosing the other five pairs to make the missing-position part on \(Z\) even. This is possible by interchanging one of the other hyperbolic pairs if necessary. The complement with the sixth position present gives \(S'\) after deleting it. The Clifford pairing on the full module in that basis is the complementary pairing. This follows since the indicated insertion and deletion operators are all self-adjoint, and the quotient of two such nonsingular pairings commutes with all matrix units and is therefore scalar. The addition at \(v\) of parameter \(p\) on \(W_t\) acts on \(Z\) by \(1+A_vA_p\) from Clifford (9), whose difference on the two pieces is \(C_p:S'\to S\).

Choose linear sections to write an element of \(D\) as \((x,\xi,p)\in\mathbf F_2\oplus S\oplus J\), with \(t=(1,0,0)\). A member of \(U\) with parameter \(u\in S'\) acts by
\[
    (x,\xi,p)\longmapsto
     \big(x+\langle u,\xi\rangle+\kappa_p(u),\ \xi+C_pu,\ p\big).        \tag{2}
\]
Indeed conjugating a member of \(K\) adds exactly its commutator bit in \(N\). The difference modulo \(t\) on a section of \(p\) is the above Clifford action of that section on \(Z\). By linearity in the input, \(\kappa_p\) depends linearly on \(p\), and composition of the additions shows its polar form in \(u\) is \(\langle u,C_pu'\rangle\).

There is a convenient normalization. On each of \(S,S'\) define \(q_p\) to be the unique binary quadratic function with polar form \(\langle C_p\xi,\eta\rangle\) and value zero on the monomial basis. The form is alternating because \(C_p\) is self-adjoint and a one-letter change in five indices cannot produce the complementary monomial. The function depends linearly on \(p\). In (2) the difference \(\kappa_p(u)+q_p(u)\) is bilinear in \(p,u\), hence equals \(\langle u,l(p)\rangle\) for a linear \(l:J\to S\). Changing the section of \(J\) by \(l(p)\) therefore gives \(\kappa_p=q_p\). We use that choice. On both parities,
\[
                      q_p(C_p\xi)=Q(p)q_p(\xi).                         \tag{3}
\]
The polar forms agree by the Clifford square identity. To check equality on a basis note that all monomials in the image of a single monomial under \(C_p\) differ pairwise in two positions, whereas a nonzero pairing under the polar form requires a difference in four positions.

## 2. Obtaining the cubic up to one scalar

By [Shared (2)](Shared.md) we have
\[
                   f(x,\xi,p)=xQ(p)+F(\xi,p)
\]
for a binary polynomial of degree at most three. Put \(h(p)=F(0,p)\). For \(Q(p)=1\) use (2) at \(\xi=0\) with \(u=C_p\xi\). Invariance and (3) yield \(F(\xi,p)=h(p)+q_p(\xi)\). This equality holds for every \(p\).

Here is the low-degree justification. For fixed \(\xi\), the difference \(F(\xi,p)+h(p)+q_p(\xi)\) has degree at most two in \(p\), since the pure \(p\)-terms cancel. A polynomial function of degree at most two vanishing whenever \(Q(p)=1\) is a multiple of \(1+Q\). Write \(Q=\sum x_i y_i\) in hyperbolic coordinates and reduce all monomials to square-free ones. Set one pair to \(1,1\) and all others to zero, then allow one arbitrary position in each of two other pairs. The mixed coefficients from distinct pairs vanish by the two free variables. Having removed them, varying any one position outside the complete pair shows that all linear coefficients vanish, and then the five pair coefficients equal the constant. Thus the difference is \(c(\xi)(1+Q(p))\). Comparing a pair coefficient shows that \(c\) has degree at most one in \(\xi\) and it is zero at zero. Every basis spinor is pure, so by Width28Point both its lifts above \(p=0\) are marked and \(f\) vanishes there. Hence \(c=0\).

Next fix a nonzero singular \(p\) in \(J\). Width28Point gives at least one marked \(s=(x,\xi,p)\) above it. The contraction \(\tau(s,-,-)\) has rank ten by Shared (2) and transport. Its pairing between \(t\) and the last summand is \(\beta(p,-)\), and its restriction to \(S\) is the rank-eight pairing of \(C_p\). Equality at \(2+8=10\) forces
\[
                         C_r\xi\in\operatorname{im} C_p
                              \qquad(r\in p^{\perp_\beta}),
                                                                         \tag{4}
\]
where the image on the right is in \(S'\). In detail split off a nonsingular two-plane on \(t\) and a vector dual to \(p\). Vectors of \(S\) and of \(p^{\perp_\beta}\) can be put in its perpendicular by adding only \(t\), without changing their pairings with one another. The remaining form has rank eight, already attained on \(S\), so the radical on \(S\) pairs trivially with every such \(r\). The mixed pairing is \(\langle C_r\xi,-\rangle\), proving (4).

Take \(r\perp p\) of norm one. Since \(C_r\) is invertible and commutes with \(C_p\), (4) implies \(C_p\xi=0\). The kernel is the image of \(C_p\) from the other parity by rank and the square identity. Equation (3) now gives \(q_p(\xi)=0\), so \(f(s)=0\) forces \(h(p)=0\). This also holds at zero.

A function \(h\) of degree at most three vanishing on \(Q=0\) is \((l+b)Q\) for a linear functional \(l\) and a bit \(b\). Indeed every monomial must contain a complete pair, by testing on all coordinates supported with at most one position per pair. Write the remaining terms as \(\sum_i x_i y_i(b_i+\sum_{k\ne i}(c_{ik}x_k+d_{ik}y_k))\). Set two complete pairs \(i,j\) and allow any one position of a third pair \(k\). Its coefficient gives \(c_{ik}=c_{jk},\ d_{ik}=d_{jk}\). Subtract the resulting linear multiple of \(Q\) and compare two complete pairs to equate the remaining \(b_i\)'s. Replacing \(x\) by \(x+l(p)\), which preserves (2), we obtain
\[
                  f=f_0+bQ(p),\qquad f_0(x,\xi,p)=xQ(p)+q_p(\xi).
                                                                         \tag{5}
\]
In particular the third polarization is now determined.

## 3. Stabilizer of the alternating three-form

We show that the full group \(B\) of linear automorphisms of \(\tau\) has order at most (1). For the orbit of \(t\), count all vectors giving contractions of rank ten.

* With \(Q(p)=1\) the restriction to \(S\) already has rank sixteen.
* With \(p\ne0\) singular, (4) applies to every rank-ten contraction. Use (2) to clear \(\xi\), since it is in the image of \(C_p\). At \((x,0,p)\) the contraction on the first and last summands has rank two if \(x=0\), and rank ten if \(x=1\), since its matrix there has alternating block \(x\beta\) and the functional \(\beta(p,-)\). The \(S\) block contributes eight. Thus over each such \(p\) there are at most 256 possibilities, one lift per \(\xi\in\ker C_p\).
* At \(p=0,\xi\ne0\), the mixed pairing with \(S\) has rank \(10-\dim L_\xi\) where \(L_\xi=\{r:C_r\xi=0\}\). Its contribution to the full rank is at least twice this, by pairing independent vectors of one summand with duals in the other, since \(S\) itself is totally isotropic for this contraction. The space \(L_\xi\) is totally singular by the Clifford identity, so rank ten requires \(\dim L_\xi=5\). There are 2295 such spinors by the parity count in Width28Point §1. Each has at most two lifts.
* On the remaining line the only possible vector is \(t\).

The bound is \(1+4590+527\cdot256=139503\), already attained by \(H\).

For the stabilizer \(B_t\), the radical \(K\) of the contraction at \(t\) is invariant. The induced action on \(J\) preserves \(\beta\), and the pairing on \(S=K/\langle t\rangle\) at each parameter \(p\) has matrix \(C_p\), intrinsically from \(\tau\) since \(\tau(K,K,K)=0\). Its rank distinguishes \(Q(p)=1\) from all other parameters. Therefore the action on \(J\) is orthogonal. If the actions on \(J,S\) are \(g,h\), then
\[
                       h^{-T} C_p=C_{gp}h
\]
on \(S\). On \(S'\) the reverse relation follows first at norm-one \(p\) by taking inverses and then by linearity, since norm-one vectors span. Thus \(h\oplus h^{-T}\) implements the entire Clifford action of \(g\) by conjugation and preserves the two parities. A product of symmetries implementing \(g\) acts by the corresponding product of vector operators, by the Clifford identity. Two implementations differ by a scalar by the insertion-deletion matrix units. Hence \(g\) is even and \(h\) uniquely determined. This gives at most \(|\Omega(J)|\) possibilities.

In the kernel of these two actions, compose with (2) to remove the extra \(t\)-coordinate on the spinor summand. We are left with
\[
                    (x,\xi,p)\mapsto(x+l(p),\xi+X(p),p).
\]
Preservation of \(\tau\) on one spinor and two parameters gives
\[
                       C_p X(q)+ C_q X(p)=0.
\]
Fix a norm-one \(c\). Then \(X(p)=C_c C_p X(c)\). Substituting for two perpendicular-to-\(c\) vectors \(p,q\) pairing to one yields \(C_c X(c)=0\) by the anticommutator identity. Such a pair exists in the eight-dimensional symplectic quotient of \(c^\perp\). Thus \(X=0\). The remaining condition on three parameters is \(l\wedge\beta=0\), forcing \(l=0\), since the kernel of a nonzero functional contains a polar dual pair. This proves \(|B_t|\le 2^{16}|\Omega(J)|\), and hence \(B=H\) by (1).

## 4. Matching the 27 weights

Take the absolute roots of E6Matrices (2), using now \(\theta\) and the six \(\epsilon_i\)'s of that note. Put \(d_i=\epsilon_i-\tfrac16\sum_k\epsilon_k\). The 27 weights of the single minuscule row are
\[
             P_i^\pm=d_i\pm\theta/2,\qquad M_{ij}=-d_i-d_j\quad(i<j).
\]
Indeed \(P_1^+\) has weight coordinate one at node zero alone, and the six-coordinate permutations and reflection at \(\theta\) give all the \(P\)'s. Reflection at \(\beta_{456}^+\) pairs with \(P_i^+\) by the indicator of membership in \(456\), with \(P_i^-\) by minus the indicator of membership in \(123\), and with \(M_{ij}\) by \(1-|\{i,j\}\cap456|\). This exchanges the affected \(P\)'s with the corresponding same-side \(M\)'s and preserves the list. All \(M\)'s follow by permutation.

Triples summing to zero are precisely
\[
                  P_i^+,P_j^-,M_{ij}\quad (i\ne j),
             \qquad M_{ij},M_{kl},M_{mn}
                   \quad\text{for a partition into pairs}.
\]
This follows by comparing the \(\theta\)-coordinate and then the multiplicities of the six indices. There are 30 and 15 such triples. Match the coordinate \(t\) to \(P_1^+\). Index the five spin positions by \(2,\ldots,6\). Match \(M_{1i},P_i^-\) to the insertion and deletion coordinates of \(J\). The empty spin monomial is \(P_1^-\), a pair is \(M_{ij}\) for \(i,j>1\), and a four-set missing \(i\) is \(P_i^+\).

The sum of the three-coordinate products on these triples is exactly \(f_0\). At \(t\) one obtains \(xQ(p)\). At \(M_{1i}\) the spin terms pair complementary subsets of the four positions other than \(i\), precisely the quadratic refinement for insertion of \(i\). At \(P_i^-\) the terms pair subsets both containing \(i\), complementary on the other four positions, the refinement for deletion. These are all terms.

Every root letter of the v2 row preserves this cubic. Indeed a triple summing to zero has pairings with a root all zero or \(1,-1,0\). In the second case exactly one coordinate, say \(w_1\), gains a term from \(w_1-\alpha\) in the substitution by the letter. Write \(w_2\) for the one with pairing \(-1\). The same extra monomial comes from the triple \(w_1-\alpha,w_2+\alpha,w_3\). The new triple is distinct since two weights in one triple have inner product \(-2/3\), so their difference has square length four and is not a root. The two terms cancel in characteristic two. This proves invariance and puts the matrix group inside \(B\).

To see equality, the matrix stabilizer of \(t\) induces every plane-coordinate shear of \(\Omega(J)\) on \(J\). In detail the differences of two \(J\)-weights outside a complementary pair are roots orthogonal to \(t\). The two insertion labels give differences of coordinate indices, and the insertion label \(M_{1i}\) minus a deletion label \(P_j^-\) for \(j\ne i\) gives \(\beta_{\{1,i,j\}^c}^+\). The root letters on the ten labels perform the mixed, paired insertion and paired deletion shears with these directions, because the only two possible replacements are of one label by the other and of the opposite label by the other opposite. They generate \(\Omega(J)\) by [SpinModels §§3–4](SpinModels.md). Also, for each of the sixteen spin labels \(w\) the difference \(t-w\) of weights is a root. For the empty label this is \(\theta\), for a four-set it is an index difference, and for a pair \(M_{ij}\) it is \(\beta_{\{1,i,j\}}^+\). Its letter adds the corresponding coefficient to the top \(t\)-coordinate, fixes \(t\) and is the identity on the two intermediate sections by their weight pairing with \(t\). These sixteen independent functionals attain the full kernel bound in §3. Hence the matrix group contains \(B_t\).

Finally its weight permutations are transitive on the 27 coordinates. The orbit of \(t\) thus contains coordinate spinors and singular coordinate vectors of \(J\). The stabilizer just obtained is transitive on the 2295 pure spinors in the spin section, by hyperbolic basis transport of annihilators within one parity, and (2) gives both lifts. It also moves a nonzero singular parameter to each of the 527 such parameters, with (2) giving 256 spinor coordinates in each. The bound of §3 is attained, proving equality with \(B=H\).

It follows that \(H\) preserves \(f_0\), so preserves the difference \(bQ(p)\) of (5). If \(b=1\) the radical \(K\) of its polarization would be invariant. This contradicts transitivity on the coordinate vectors, with \(t\in K\) and the \(J\)-weights outside \(K\). Thus \(f=f_0\). The same orbit count in §3 gives the asserted characterization of \(\mathcal A\).

## 5. Checks and source boundary

The cubic comparison uses the binary polynomial function, retaining the lower-degree terms until the full matrix group is identified. The count at \(p=0\) and the argument deriving (4) do not assume a priori equality of the automorphism group with the matrix group. In §4 the symbols \(P_i^\pm,M_{ij}\) stand for weights or their coordinate positions as indicated. The degree-one root \(\beta_{\{1,i,j\}^c}^+\) occurs with the complement of the three chosen indices in the insertion-minus-deletion calculation. This sign matters before reducing coefficients to the binary field.

Inputs include [Width28Point](Width28Point.md), SHA-256 **98CF54FCA6F2F7185E4231395BC062614E81F2D2BEC916F28010EBFEA4BDF1C5**, [Clifford](Clifford.md), **DD554594AAECAC03798982A117AE5343AD077E5287055F8080BD1DB89CF17B8E**, and [E6Matrices](E6Matrices.md), **45D19EB51C94DCCE3BF2CCB1C3FC66ED9B6A347D754F53004F2D3D1E03538316**, for the [v2 minuscule row](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4198-L4244). Only that row and its root-letter calculation are used from the previous ambient comparison. This theorem identifies the point quotient \(\Gamma_v/D_v\). Identifying \(\Gamma\) and the ambient group remain further steps.
