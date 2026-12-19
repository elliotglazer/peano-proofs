# Wreathed Sylow subgroups. The odd core by multiplicity and inertia

Use the [fixed-space theorem](wc-fixed.md), including its hypothesis that the odd field factor is trivial. The irreducible \(p\) of degree \(h(h+1)=q(q+\delta)\) will be denoted by \(\chi\) to free the letter \(p\) for the characteristic of the field \(\mathbf F_q\). As there, \(H=C_G(z)\), \(O=O_{2'}(H)\), \(H/O=Y\), \(h=\delta q\equiv1\bmod4\), \(m=(q-\delta)_2\ge4\), \(k=(q-\delta)/m\). Retain the base \(B\), \(E=\Omega_1(B)=\langle z,y\rangle\), \(H_i=C_G(i)\), \(O_i=O_{2'}(H_i)\), and \(A_i=C_{O_i}(E)\) for \(i\in E^\#\).

**Theorem.** If \(\Gamma=1\), then
\[
 O\le Z(H),\qquad |O|=a=[A_z:A_z\cap A_y]\mid k,\qquad
 A_z\cap A_y=1,\qquad O\text{ cyclic}.
\tag{1}
\]
Consequently
\[
 [G:H]=q^2(q^2+\delta q+1),\qquad
 H\cong
 \begin{cases}
 {\rm GL}_2(q)/C_d&\delta=1,\\
 {\rm GU}_2(q)/C_d&\delta=-1,
 \end{cases}\qquad d=k/a,
\tag{2}
\]
where \(C_d\) is the scalar subgroup of order \(d\) and the unitary group is the full isometry group. The proof makes no assumption (C) about the action on \(O\), no confinement assumption and no use of the recognition of a smaller simple group with wreathed Sylow subgroups. The dihedral recognition input needed to obtain the plane quotient is unchanged.

Here is the idea. Two sets of nonprincipal linear characters of \(A_z\) give lower bounds for the multiplicities of certain irreducibles of \(O\) in \(\chi\). Even if these irreducibles are invariant under all of \(H\), the character table of \(Y\) gives a sufficiently strong lower bound. The sum reaches the upper bound on the dimension outside the \(O\)-fixed space. Faithfulness then makes \(O\) abelian. A possible orbit on the projective line is excluded by two finite summations in its character group.

## 1. The two lists

Put
\[
 A=A_z=C_O(y)=C_O(zy),\quad
 D_1=A\cap A_y,\quad D_2=A\cap A_{zy},\quad
 \Lambda_j=\operatorname{Irr}(A/D_j)\setminus\{1\}\quad(j=1,2),
\]
inflating to \(A\). As in (2) of [the fixed-space theorem](wc-fixed.md), both quotients are cyclic of order \(a\mid k\), and \(C_H(y)=C_G(E)\) acts trivially on both. Indeed the quotients embed in the abelian diagonal tori of \(H_y/O_y,H_{zy}/O_{zy}\), respectively. An element \(w\in H\) interchanging \(y,zy\) and normalizing \(B\) interchanges the lists. Take for \(w\) the swap in the given Sylow subgroup.

If \(a=1\), the fixed-space theorem gives \(O=1\), so (1) and (2) hold directly, including \(q=3\). In the remainder assume \(a>1\). Then \(k\ge3,\ q-\delta\ge12,\ q\ge11\). Define
\[
                        u=(q-\delta)/a\ge m\ge4.
\]
Let \(V\) afford \(\chi\). The dimension outside the fixed space is bounded by
\[
             \dim V-\dim V^O\ \le\ (q^2-1)(1-1/a)
                              =(a-1)(q+\delta)u.
\tag{3}
\]
For \(v\in A\) we have, by (3) of the fixed-space theorem,
\[
 \chi(yv)=2+(h-1)[v\in D_1],\qquad
 \chi(zyv)=2+(h-1)[v\in D_2],\qquad
 \chi(zv)=h+1 .
\tag{4}
\]
The last identity holds on the entire coset \(zO\). In particular if \(\lambda\ne1\) is irreducible on \(A\), the scalar product of the first function with \(\lambda\) is \(\delta u[\lambda\in\Lambda_1]\), and similarly for the second. This uses the regular character of the cyclic quotient, namely \(a[v\in D_j]=\sum_{\lambda\in\operatorname{Irr}(A/D_j)}\lambda(v)\).

### The elementary correspondence on the coset \(yO\)

There is a bijection between the \(y\)-invariant irreducibles \(\theta\) of \(O\) and the irreducibles \(\lambda\) of \(A\), characterized by an extension \(\widehat\theta\) to \(O\langle y\rangle\) chosen to satisfy
\[
                       \widehat\theta(yv)=\lambda(v)\qquad(v\in A).
\tag{5}
\]
This requires no prior commutativity of \(A\). Indeed \(y\)-invariance gives two extensions differing by the sign, by the cyclic-quotient multiplicity argument in [the section note](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md#3-an-odd-normal-kernel-and-an-odd-cyclic-extension). Alternatively choose an intertwiner for \(y\) on \(\theta\), whose square is scalar, and normalize the square. A noninvariant orbit of irreducibles gives zero trace at the coset by interchange of the two isotypic spaces.

Each \(yO\) element has a 2-part conjugate to \(y\) by \(O\), hence is conjugate to some \(yv,\ v\in A\). Conjugacy there is exactly conjugacy on \(A\), since any conjugation between representatives preserves the 2-part. Its centralizer in \(O\langle y\rangle\) has order \(2|C_A(v)|\). Thus the normalized scalar product on the coset equals the normalized scalar product of the functions on \(A\). Each function in (5) is integral virtual on \(A\), being the difference of the two \(y\)-eigenspace characters. Its norm is one by orthogonality on \(O\langle y\rangle\) and on \(O\), and distinct invariant rows give orthogonal functions there. They span all class functions on \(A\) by restricting the full list to the coset. We can therefore choose the signs to obtain precisely the irreducibles of \(A\). The principal row corresponds to the principal row. The correspondence commutes with automorphisms preserving \(O\) and the action of \(y\), by its uniqueness. The actions of \(y,zy\) on \(O\) agree. In particular the correspondence also commutes with the action of \(w\), identifying \(O\langle y\rangle\) with \(O\langle zy\rangle\) by the identity on \(O\).

### Multiplicity at a fixed constituent

Write \(\theta_\lambda\) for the correspondent of \(\lambda\). For \(\lambda\) in the union of the two lists let
\[
                   n_\lambda=[\lambda\in\Lambda_1]+[\lambda\in\Lambda_2].
\]
The inertia subgroup of \(\theta_\lambda\) in \(H\) contains \(O\,C_H(y)\) by (5) and the action in section 1. This subgroup maps onto the diagonal torus \(U\) of \(Y\). If \(b_\lambda\) denotes its multiplicity in \(V|_O\), then
\[
                            b_\lambda\ge n_\lambda u.
\tag{6}
\]
In fact extend \(\widehat\theta_\lambda\) in (5) to \(OE\) by making the central \(z\) act as one. On its \(O\)-isotypic component write the representation as the tensor product of this extension with the multiplicity representation of \(E\), allowing the zero space. This factorization follows by Schur's lemma on the first factor. Let \(\mu\) be the latter character. On \(yA\) the contributions of the \(y\)-invariant \(O\)-rows are \(\mu(y)\lambda\), and every moved pair contributes zero. The analogous formula holds on \(zyA\). At \(zO\) we take the scalar product with \(\theta_\lambda\) on \(O\) itself. Thus (4) gives
\[
 \mu(y)=\delta u[\lambda\in\Lambda_1],\qquad
 \mu(zy)=\delta u[\lambda\in\Lambda_2],\qquad \mu(z)=0.
\]
The linear character of \(E\) taking \(z\) to \(1\) and \(y\) to \(-\delta\) has multiplicity \((b_\lambda-n_\lambda u)/4\). Nonnegativity proves (6). In particular these correspondents actually occur.

## 2. Possible inertia subgroups

Let \(P={\rm PGL}_2(q)\) in its action on the rational projective line. The quotient \(Y/Z(Y)\) is \(P\), with \(Z(Y)\le U\), and \(T_0=U/Z(Y)\) is the torus of order \(q-\delta\). For \(\delta=1\) it fixes two rational points. For \(\delta=-1\) it fixes two conjugate nonrational points. We give the elementary subgroup test needed here, in particular without an induction on subgroups of \(G\).

**Torus test.** Suppose \(q\ge11\) and \(T_0\le R\le P\). Then \(R=P\), or \(R\le N_P(T_0)\), or \(\delta=1\) and \(R\) is the full stabilizer of one of the two rational points fixed by \(T_0\).

In the split case take the fixed points as \(0,\infty\), so \(T_0\) acts by all nonzero scalar multiplications. If \(R\) fixes either point, the corresponding stabilizer in \(P\) is the affine group with this scalar group. Its translation subgroup meets \(R\) either trivially or in all translations by stability under all scalars. If \(R\) preserves the pair, it lies in \(N_P(T_0)\). These alternatives cover every intransitive \(R\) by the orbits of \(T_0\). If \(R\) is transitive, its stabilizer at infinity is therefore either the full affine group, giving \(R=P\), or \(T_0\).

In the latter case each point stabilizer fixes just one other point, defining a pairing invariant under \(R\). Indeed the second stabilizer has the same order as the first and contains it. The pairing interchanges \(0,\infty\) and pairs \(x,-x\) for \(x\ne0,\infty\), because it commutes with the scalar group and has no fixed points. A projectivity \(g\in R\) taking the first pair to another has the form \(g(x)=(Ax+B)/(Cx+D)\) with all four entries nonzero. Then \(g(-x)=-g(x)\) whenever \(x\) and \(g(x)\) are finite and nonzero. There are at least \(q-3>2\) such \(x\). Clearing denominators gives \(ACx^2=BD\), impossible.

For the nonsplit case \(T_0\) is regular on the \(q+1\) rational points. A nonidentity member is multiplication by a nonrational scalar on the quadratic extension viewed as a plane, so fixes no rational line. Thus \(R\) is transitive. Its rational point stabilizer has order \(v c\), where \(v\) is the size of its translation subgroup and \(c\mid q-1\) the order of its group of multipliers. If \(v>1\), then \(c\mid v-1\) by free action on nonzero translations.

Count on the projective line over the quadratic extension. Every nonidentity projectivity has two distinct fixed points there, except a nonidentity unipotent, which fixes a single rational point. Such unipotents are precisely the nonidentity translations in each rational point stabilizer, giving \((v-1)(q+1)\) of them. For the orbits of points with nontrivial stabilizers of orders \(e_j\), counting fixed points yields
\[
         \sum_j (1-1/e_j)=2-\frac{2+(v-1)(q+1)}{|R|}.
\tag{7}
\]
A nonrational point fixed by \(T_0\) has stabilizer of order \(q+1\) in \(R\), since any projectivity fixing it fixes its conjugate, and their pointwise stabilizer in \(P\) is precisely \(T_0\).

If \(v>1\), use the rational orbit of stabilizer order \(vc\) and this nonrational orbit in (7). Since \(|R|=(q+1)vc\), we get
\[
                vc\ge (v-2)(q+1)+2,\qquad c\ge q+1-2q/v .
\]
When \(1<v<q\), the additive subgroup has order \(3\le v\le q/3\), so \(c\le v-1\le q/3-1\) contradicts the last inequality. Therefore \(v=q\), whence \(c\ge q-1\), giving \(R=P\).

If \(v=1\), the right side of (7) is \(2-2/|R|\), strictly between one and two. There are two or three terms. With two terms both stabilizers have order \(|R|\), since \(1/e_j\ge1/|R|\). As one has order \(q+1\), \(R=T_0\). With three, one stabilizer has order \(q+1\ge12\). The other two must both have order two, since otherwise the sum of the three reciprocals is at most \(1/12+1/2+1/3<1\), contradicting (7). Thus \(|R|=2(q+1)\), and \(R\) normalizes its index-two subgroup \(T_0\). This proves the torus test. The normalizer of either torus has order \(2(q-\delta)\), by the eigenline swap and the pointwise pair stabilizer.

Apply the test to the image in \(P\) of the inertia subgroup of \(\theta_\lambda\). By (6), if the image lies in the torus normalizer, the dimension of its isotypic orbit is at least
\[
                   u\,[P:N_P(T_0)]
                  =u q(q+\delta)/2 \ \ge\ 2q(q-1)>q^2-1.
\]
All these constituents are nonprincipal on \(O\), contradicting (3). Hence either \(\theta_\lambda\) is \(H\)-invariant or the sign is split and the orbit is the rational projective line. In the latter case exactly two members of that orbit are fixed by \(U\), interchanged by \(w\). They are \(\theta_\lambda,\theta_{\lambda^w}\), and both have the same list count \(n_\lambda\) by transport of (5). No other member of that orbit belongs to our lists, since every member obtained from the lists is \(U\)-fixed. Here and below “fixed by \(U\)” refers to the action of \(H/O\) on irreducibles of \(O\).

## 3. A lifting fact for the full inertia case

We need two elementary facts about \(Y\) when \(q\ge11\). We include the proofs to keep the character argument independent of an assumption on the lift of the local layer.

**Odd central kernels.** Every central extension of \(Y\) by an odd kernel \(Z_0\) splits as a direct product of that kernel and a copy of \(Y\).

Let \(L={\rm SL}_2(q)\triangleleft Y\), including the unitary realization of the plane model. Then \(Y/L\) is cyclic of order \(m\). The group \(L\) is perfect since the opposite translation groups generate and commutation with a diagonal having square different from one generates each translation group. In its preimage take the last term \(D\) of the derived series. It is perfect and maps onto \(L\). Write \(Z_1=D\cap Z_0\).

For an odd prime \(\ell\ne p\) the Sylow \(\ell\)-subgroups of \(L\) are cyclic, by the tori of orders \(q-1,q+1\) and \(|L|=q(q^2-1)\). Their preimages are central extensions of cyclic groups and hence abelian. Transfer in \(D\) to an abelian Sylow \(\ell\)-subgroup takes a central \(\ell\)-element to its index power, a bijection on its cyclic group. Since \(D\) is perfect this proves \(\ell\nmid |Z_1|\).

Now \(Z_1\) is a \(p\)-group. The preimage \(P_0\) in \(D\) of the additive translation group of \(L\) is Sylow at \(p\). Transfer to \(P_0/P_0'\) on \(Z_1\) similarly yields \(Z_1\le P_0'\). As \(P_0/Z_1\) is elementary abelian and \(Z_1\) central, the commutators give an alternating additive pairing \(\mathbf F_q\times\mathbf F_q\to Z_1\), generating \(Z_1=P_0'\), of exponent dividing \(p\). The diagonal torus in \(L\) makes the pairing invariant under simultaneous multiplication by every square scalar. Here both applications of transfer use only the index-power formula on central elements, valid without a fusion assumption.

Write \(q=p^f\). If \(Z_1\ne1\), take a nonzero scalar component over \(\mathbf F_p\) and regard its values as in \(\mathbf F_q\). Expand the resulting bilinear function uniquely in the monomials \(x^{p^i}y^{p^j}\) for \(0\le i,j<f\). Independence follows from the polynomial root bound in each variable, and there are \(f^2\) of them, the dimension over \(\mathbf F_q\) on testing pairs of basis vectors over the prime field. Alternation gives a nonzero term with \(i<j\), by uniqueness and skew symmetry in odd characteristic. Invariance forces \((q-1)/2\mid 1+p^{j-i}\). This is impossible since
\[
                     1+p^{j-i}\le 1+q/3<(q-1)/2
                          \qquad(q>9).
\]
Consequently \(Z_1=1\), and the preimage of \(L\) equals \(D\times Z_0\). The subgroup \(D\) is normal in the extension since it is characteristic in that preimage. Take a Sylow 2-subgroup \(S_0\) of the extension. It maps isomorphically to a Sylow of \(Y\) and the image supplements \(L\) because \(Y/L\) is a 2-group. Every 2-element above \(L\) belongs to \(D\) by the direct product with \(Z_0\). Thus \(D S_0\) maps bijectively onto \(Y\), proving the splitting.

**Extension of an invariant row.** If \(\theta\in\operatorname{Irr}(O)\) is invariant under \(H\), it extends to \(H\). To see this, take a representation \(\rho\) of degree \(s=\theta(1)\), which is odd since irreducible degrees divide the order of the group (Volume I, Chapter 3). Work in a common splitting field of characteristic zero, enlarging by finitely many scalar roots if needed. Form the group of pairs \((g,T)\), \(g\in H\), for which
\[
              T\rho(x)T^{-1}=\rho(gxg^{-1})\quad (x\in O),
                        \qquad (\det T)^{|O|}=1 .
\]
Invariance supplies intertwiners which can be normalized to determinant one by multiplying by a scalar. Two choices over \(g\) differ by a scalar of order dividing \(s|O|\) by Schur's lemma. The group projects onto \(H\) with central odd kernel. The pairs \((x,\rho(x))\), \(x\in O\), form a normal copy of \(O\) by the intertwining condition. Dividing by this copy gives a central extension of \(Y\) by the same odd scalar kernel. Use the splitting just proved and take the preimage of a complement. This preimage projects bijectively onto \(H\) and contains the specified copy of \(O\). Its second coordinate gives the required extension.

## 4. The cost of one invariant constituent

Suppose \(\theta=\theta_\lambda\) is invariant under all of \(H\). Then \(\lambda^w=\lambda\) by (5). Thus \(n_\lambda=2\). We claim
\[
                             b_\lambda\ge(q+\delta)u .
\tag{8}
\]
Take the extension \(\widetilde\theta\) of section 3. The multiplicity space in \(V\) is now a representation of \(Y\). Write \(\psi\) for its character, of degree \(b_\lambda\). For every \(g\in H\),
\[
       \psi(gO)=\frac{1}{|O|}
              \sum_{x\in O}\chi(gx)\overline{\widetilde\theta(gx)} .
\tag{9}
\]
Indeed the multiplicity space is the \(O\)-fixed part of the tensor product of \(V|_H\) with the dual of the extension. Take the trace with the \(O\)-averaging projector.

On \(\langle O,y\rangle\) the extension differs from the normalized one of (5) at most by the nontrivial sign. Thus \(|\psi(yO)|=u\), by the multiplicity-space computation at (6). On every element of \(Y\) with involution power \(zO\), \(\psi\) vanishes. In fact all its lifts have involution power \(z\), so \(\chi\) is constant on the corresponding \(O\)-coset by [the even-column theorem](wc-even.md). In (9) the average of the extension on that coset is zero since \(\theta\) is nonprincipal. In particular \(\psi(zO)=0\).

For this paragraph identify the images of \(y,z\) with their letters in \(Y\). The \(z\)-positive part of \(\psi\) has degree \(b_\lambda/2\) and trace \(\psi(y)\) at \(y\), since \(y,zy\) are conjugate and its trace is \((\psi(y)+\psi(zy))/2\). In the local table let \(u_i,v_i\) be the nonnegative multiplicities in \(\psi\) of the actual irreducibles \(A_i,\delta B_i\) respectively. The virtual character
\[
                       (A_i-B_i)-(A_j-B_j)
\]
is zero on the odd elements and on the regular diagonal torus. Thus its support has involution power \(z\), and its scalar product with \(\psi\) vanishes. Hence \(u_i-\delta v_i\) is independent of \(i\). As \(m\) is even this gives
\[
                  \sum_i (-1)^i u_i=\delta\sum_i(-1)^i v_i .
\]
All the \(A,B\) constituents are \(z\)-positive. Their combined trace at \(y\) is twice the left sum, while their total degree is \(\sum_i u_i+q\sum_i v_i\), at least \(q+1\) times the absolute value of that sum. Each remaining \(z\)-positive irreducible is of type \(P\), of degree \(q+\delta\) and absolute trace at most two, or of type \(C\), of trace zero. The triangle inequality, here only on integer traces at an involution, gives
\[
            b_\lambda/2\ \ge\ (q+\delta)|\psi(y)|/2
                            =(q+\delta)u/2 .
\]
This is (8). The equality of the alternating sums prevents the linear characters from evading this estimate.

## 5. Exhausting the fixed-space bound

Count the two lists with multiplicity, so a label in both lists counts twice. Their combined length is \(2(a-1)\). Group the corresponding constituents of \(O\) into \(H\)-orbits. All constituents in one orbit have equal multiplicity and equal degree.

* An invariant \(\theta_\lambda\) accounts for two occurrences, and its isotypic dimension is at least \((q+\delta)u\,\theta_\lambda(1)\) by (8).
* A projective-line orbit has size \(q+1\) and requires \(\delta=1\). It accounts for exactly \(2n_\lambda\) occurrences, by the two \(U\)-fixed points in section 2. By (6) the sum of its isotypic dimensions is at least \((q+1)n_\lambda u\,\theta_\lambda(1)\).

Thus each occurrence costs at least \((q+\delta)u/2\) in the dimension outside \(V^O\), with the extra factor \(\theta_\lambda(1)\) available on its entire orbit. The sum without this factor is \((a-1)(q+\delta)u\), exactly the upper bound (3). Consequently all corresponding \(\theta_\lambda\) are linear, all lower bounds are equalities, and every nonprincipal constituent of \(V|_O\) is in one of these orbits. In particular the integer \(J\) of the fixed-space theorem is zero. Since \(\chi\) is a nonprincipal irreducible of a simple group, \(V\) is faithful. All its constituents on \(O\) being linear, \(O'=1\).

## 6. Excluding an orbit on the projective line

Now \(O\) is abelian of odd order. Its \(y\)-fixed subgroup \(A\) and the subgroup inverted by \(y\) form a direct product, by taking square roots of the product and quotient of an element and its \(y\)-image. Restriction gives an isomorphism from the group of \(y\)-invariant characters of \(O\) to the character group of \(A\). This is exactly the correspondence (5) on linear characters, since the extension taking \(y\) to one has the specified positive trace.

Write the character group of \(O\) additively and let \(X\) be the cyclic group of order \(a\) of \(y\)-invariant characters trivial on \(D_1\). Its nonzero elements correspond to the first list. The second group is \(X^w\). Take a generator \(\vartheta_\infty\) of \(X\). If it is \(H\)-invariant then \(X\) is fixed pointwise and \(X^w=X\), so only one group of characters occurs. We first exclude the remaining case.

By section 2 this case has split sign with a projective-line orbit. Label its members by \(\vartheta_t\), \(t\in\mathbf F_q\cup\{\infty\}\), equivariantly for \(P\) acting by projectivities. Indeed the inertia is the full point stabilizer, containing the diagonal torus. The whole orbit action factors through \(P\) since \(Z(Y)\) belongs to the inertia and is normal. Use the left action on characters \(g\cdot\theta(x)=\theta(g^{-1}xg)\). Choose coordinates with the stabilizer point at infinity and the other torus-fixed point at zero. Then \(y\) acts by \(t\mapsto-t\), the unique involution of this split projective torus.

Take \(g\in A_y\) with nonidentity image in \(A_y A_z/A_z\) of order dividing \(a\). Its projective action is \(t\mapsto s t\) with \(s\ne\pm1\), since the kernel from \(Y\) to \(P\) is a 2-group and the nontrivial image has odd order. Moreover \(g\) centralizes \(D_1\), since \(D_1\le A_y\le O_y\) and \(O_y\) is abelian by conjugacy with \(O\). For every \(t\in\mathbf F_q\), \(\vartheta_t+\vartheta_{-t}\) is \(y\)-invariant. Its difference under \(g\) is again \(y\)-invariant since \(g\) commutes with \(y\), and trivial on \(D_1\). Thus
\[
     \nu_t=\vartheta_{st}+\vartheta_{-st}-
                   \vartheta_t-\vartheta_{-t}\in X .
\]
Every projective translation fixes \(\vartheta_\infty\), hence fixes \(\nu_t\). Applying translation by \(c\) gives
\[
          \vartheta_{c+st}+\vartheta_{c-st}
                    -\vartheta_{c+t}-\vartheta_{c-t}=\nu_t
                          \qquad(c,t\in\mathbf F_q).
\tag{10}
\]
Sum over \(c\). Each of the four sums on the left is the sum over the finite affine labels. Thus \(q\nu_t=0\). Since \(a\mid q-1\), this gives \(\nu_t=0\). Next set \(c=t\) and sum over \(t\). The three scalars \(1+s,1-s,2\) are nonzero. Consequently
\[
              \sum_{x\in\mathbf F_q}\vartheta_x=q\vartheta_0.
\]
Translations again give this equality with \(q\vartheta_c\) for every \(c\). Each orbit member has order \(a\), so \(\gcd(a,q)=1\) implies \(\vartheta_c=\vartheta_0\) for all finite \(c\), contrary to the projective-line orbit. This proves the asserted invariance.

All constituents of \(V|_O\) therefore lie in \(X\), by the exhaustion in section 5. Each is invariant under \(H\). Hence all commutators \([O,H]\), as well as \(D_1\), act trivially on \(V\). Faithfulness gives \(O\le Z(H)\) and \(D_1=1\). We have \(O=A\), so \(O\) embeds into \(K/A_y\cong C_k\) by (2) of the fixed-space theorem. This establishes (1).

## 7. The local group and the index

For \(a>1\), section 3 now applies to \(H\) itself and gives \(H\cong C_a\times Y\). It applies also to the quotient \(J/C_d\) of the plane group \(J\) by the scalar subgroup of order \(d=k/a\). Indeed the map to \(J/C_k=Y\) has central cyclic kernel \(C_k/C_d\) of order \(a\). This gives the group in (2). For \(a=1\) the conclusion is immediate from \(O=1\) and the given definition of \(Y\), even when \(q\le9\). Finally \(e=[O:C_O(y)]=1\) by (1), so the index follows from [the degree theorem](wc-degrees.md). Thus the recognition inputs use the actual local plane group and actual index. The value \(d=(3,q-\delta)\) is left to the final model identification and comparison of orders.

## 8. Checks and finite bounds

The proof uses the odd field quotient only by assuming \(\Gamma=1\). The critical numerical budget (3) is derived from the ordinary \(O\)-fixed character in [the previous note](wc-fixed.md). Its upper bound is used before any assertion on the commutativity of \(O\). Equations (4) and (5) concern scalar products on the whole of \(A\), which can be nonabelian. Only the quotients defining the two lists are assumed cyclic. The two list counts are preserved under their possible overlap, including coincident lists. In particular an \(H\)-invariant correspondent is counted twice and there is no loss of a factor of two in (8).

The smallest nonsplit case with \(a>1\) is \(q=11,m=4,k=a=3\). Here \(u=4\), the total budget is \(80\), and each of the two possible invariant correspondents costs at least \(40\). A torus-normalizer orbit alone would cost at least \(220\). At \(q=13,m=4,k=a=3\) in the split sign the budget is \(112\), and a rational-line orbit of list count one would cost at least \(56\). The orbit summation argument is necessary since this last lower bound alone permits equality.

All representation arguments use ordinary finite lists and matrix coefficients as in Volume I, Chapter 3. The group in section 3 has at most \(|H|s|O|\) pairs, since all choices over a fixed element differ by one of at most \(s|O|\) scalars. One can choose an intertwiner for each element by solving the linear equations over a common number field and adjoining a root of the degree-\(s\) determinant-normalization equation for each element in succession. This uses at most \(|H|\) adjoining steps, each of degree at most \(s\), with the finite field-quotient construction of Volume I. Scalar roots of unity of order \(s|O|\) suffice for the remaining choices. No induction over such extensions of unspecified length is used. The orbit calculation uses the rational projective line and its quadratic extension, and (10) uses two sums of \(q\) terms in the finite character group of the odd abelian \(O\).
