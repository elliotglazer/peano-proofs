# Field action at nine, the Sylow calculation

Keep the hypotheses of [32, (1)](../projective/32-field.md) with \(q=9\) and **full** outer image. Thus \(G\) is nonabelian simple and, for an involution \(t\), we have
\[
 H=C_G(t),\quad O=O_{2'}(H),\quad X=H/O,\quad
 L\simeq\mathrm{PSL}_2(9)\triangleleft X,\quad
 C_X(L)=\langle tO\rangle,\quad X/\langle tO\rangle=\mathrm{Aut}(L).
\]
The notation below uses right conjugation \(x^g=g^{-1}xg\), with \([x,g]=x^{-1}x^g\).

**Theorem HF.** In row III of [33](../projective/33-fours.md), assume that the group of pure translations defined below has order two. Then \(|G|_2=512\), \(X=C_2\times\mathrm{Aut}(L)\), and the marked Sylow subgroup, labels and fusion normalizers are as in §§4–6. In particular, no assumption on the odd kernel inside \(H\) is needed. [HSKernel](HSKernel.md) and [HSMatch](HSMatch.md) continue this branch. This theorem leaves the other translation order in III and row I separate.

The problem also occurs in [M. Harris, *Finite groups having an involution centralizer with a 2-component of dihedral type, II*, Theorem 2 on p. 622](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-21/issue-3/Finite-groups-having-an-involution-centralizer-with-a-2-component/10.1215/ijm/1256049015.pdf#page=2). The argument here uses no lower bound on sectional rank and no classification with bounded Sylow order.

## 1. Coordinates and the two translation orders

The Sylow subgroup \(S\) at two of \(H\) has order 64. Use 32–33 and write \(s=s_0\) for the reflection in the derived group of the field centralizer of the first type. Write \(a\) for the rotation of order four, \(z=a^2\), \(D=\langle a,s\rangle\) of order eight in the lifted Sylow coordinates of \(L\), and \(b\) for the determinant-changing rotation. Take \(d=s^b=sa\) for the other reflection. Changing the second reflection of 33 by \(z\) has no effect. In row III let \(v\) be the **nonlabel** in the pair \(h,th\) of 33, so \(tv\) is a label. We have
\[
 \begin{gathered}
  J=D\times\langle t,v\rangle,\quad
  A_0=Z(J)=\langle t,z,v\rangle,\quad W=\langle z,v\rangle,\\
  E_0=A_0\langle s\rangle,\qquad E_1=A_0\langle d\rangle,\\
  b^2=a t^\rho,\quad b^s=b^{-1}t^\rho,\quad
  t^b=t,\quad v^b=vz,\quad d^b=sz,\qquad \rho\in\{0,1\}.
 \end{gathered}                                                   \tag{1}
\]
All relations on \(D\) follow by the disjoint action kernels on \(L\) and on \(X/L\) as in 32. In particular the commutator ambiguity for the field lift is zero by row III. Put \(v_0=v,\ v_1=vz,\ U_0=\langle z,s\rangle,\ U_1=\langle z,d\rangle\). For \(E=E_i,\ U=U_i,\ w=v_i\),
\[
 \mathcal T=t^G,\qquad E\cap\mathcal T=tB,\qquad B=U\times\langle w\rangle.
\]
The action \(M=\mathrm{Aut}_G(E)\) is transitive on these eight points, by 33 and the determinant element interchanging the two groups. Its point stabilizer at \(t\) is \(\mathrm{GL}(U)\), fixing \(w\). The kernel on \(B\) consists of pure translations, maps fixing \(B\) pointwise and sending \(t\) to \(tx\) for \(x\in B\). Since \(|M|=48\) does not divide 168, this kernel is nontrivial. Its translation space is invariant under \(\mathrm{GL}(U)\). The choice \(U\) would give a subgroup of order 12 in the plane stabilizer of order 24 in \(\mathrm{GL}_3(2)\), containing the point stabilizer of order six. This is impossible since the plane stabilizer is \(S_4\) with unique index-two subgroup \(A_4\). Thus the space is either \(\langle w\rangle\) or \(B\).

Take \(\langle w\rangle\) from now on. The image on \(B\) is the full stabilizer of \(w\). Its normal four acts regularly on the four labels modulo \(w\), since the stabilizer there has order six and is a complement to this four. Its matrices on \(B\) are the additions \(u\mapsto u w^{\ell(u)}\) for linear forms on \(U\). Their correspondence to translations \(t\mapsto tx\bmod w\) is the unique \(\mathrm{GL}(U)\)-equivariant bijection between \(U\) and its dual, taking a nonzero \(x\) to the nonzero form vanishing at \(x\). We will use the resulting rule
\[
        t\longmapsto tx\bmod w,\qquad
        u\longmapsto u\,w^{(u,x)},\quad u\in U,                    \tag{2}
\]
where \((\ ,\ )\) is the nonzero alternating form. All elements of \(M\) are obtained by composing these maps with point stabilizers and pure translations.

## 2. The subgroup of order 128

Take \(P_b\) Sylow at two of \(N_G(J)\) through \(S\). By 33 §4 the orbit of \(t\) is \(tW\), so \(|P_b|=256\). The stabilizer in \(P_b\) is \(S\). This subgroup acts on \(W\) by \(b\) as in (1), and \(P_b\) preserves \(W\) as the difference space of \(tW\). Put \(R\) equal to the subgroup of \(P_b\) fixing both \(E_i\). These are exactly the elementary sixteens in \(J\), and \(b\) interchanges them. Thus \(|R|=128,\ R\cap S=J\), and \(R\) is transitive on \(tW\). Moreover \(R\) fixes \(z\) since \(J'=\langle z\rangle\), and \(v\) by the unique translation line in \(E_0\). So \(W\le Z(R)\).

Choose \(y,x\in R\) with \([t,y]=v,\ [t,x]=z\). They act trivially on \(U_i\) modulo \(W\) in \(E_i\), as they preserve \(J\) and each \(E_i\). Their actions on \(B/\langle w\rangle\) in (2) can therefore involve only a transvection centered at \(z\), in addition to (2). Using \(d,s\) as multipliers to remove shifts by \(z=[s,d]\), we obtain
\[
      [s,y]=1,\quad [d,y]=v,\quad [s,x]=[d,x]=v.
\]
Here at \(E_1\) the shift \(v\) of \(t\) is \(z\) modulo \(v_1\), which accounts for the second commutator. The actions on \(J\) commute and square to one. Hence \(y^2,x^2,[y,x]\) lie in \(C_R(J)=A_0\), with the squares in \(W\) by commuting with the respective elements. Also \([y,x]\in W\), since \((y^x)^2=y^2\) whereas \((ytw')^2=y^2 v\) for \(w'\in W\). Adjust \(x,y\) by \(t\) to get \([y,x]=1\), since these adjustments change the commutator by the two independent generators of \(W\).

In particular \(R/W\) is elementary and \(R'=Z(R)=W\). The following three lines of \(R/W\) are intrinsic. For each \(i\in W^\#\) take the nonzero vectors with commutators in \(\langle i\rangle\). In order \(z,v,zv\) they are represented by
\[
                  tsd,\qquad y,\qquad xydt .
\]
These assertions follow by taking the five commutators against \(s,d,t,x,y\) in the preceding display and (1). The representatives commute pairwise, as their commutators belong to two different lines in \(W\). Write \(A\) for the preimage of their span.

The action of \(N_G(R)\) on \(W\) is all \(S_3\). Indeed \(b\) interchanges \(v,zv\). A Sylow two-subgroup of \(N_G(E_0)\) containing \(R\) has order 256 since \(C_G(E_0)\) has Sylow \(E_0\) by \(C_G(E_0)\le H\) and the rank-four description in 33. It normalizes \(R\), and is transitive on the eight labels. Its element sending \(t\) to \(ts\) sends \(z\) to \(zv\) by (2) and preservation of \(W\). Thus all three lines have lifts of order four squaring to the corresponding central involution, since \(u_0=tsd=ta\) squares to \(z\). With \(u_1=y,\ u_2=y^b\) we obtain
\[
 \begin{gathered}
 A=\langle u_0,u_1,u_2\rangle\simeq C_4^2\times C_2,\qquad
 u_0^2=z,\quad u_1^2=v,\quad u_2^2=zv,\qquad
 R=A\rtimes\langle t,s\rangle,\\
 t:\ (u_0,u_1,u_2)\mapsto(u_0,u_1^{-1},u_2^{-1}),\qquad
 s:\ (u_0,u_1,u_2)\mapsto(u_0^{-1},u_1,u_2^{-1}),\\
 b^2=u_0t^{1+\rho},\qquad
 (u_0,u_1,u_2,t,s)^b=(u_0,u_2,u_1 v^{1+\rho},t,st u_0).
 \end{gathered}                                                   \tag{3}
\]
For instance the commutator of \(u_2\) with \(s\) is \(zv\) because \(s^{b^{-1}}\) is \(dz\). The commutator pattern on the three generators identifies \(R/A\) with the even subsets of the three lines, equivariantly for \(N_G(R)\).

## 3. The two remaining extensions

Use [31 §1](../projective/31-transfer.md) for a normal elementary four in a Sylow two-subgroup of \(G\). Its order is at least 256 for the Sylow subgroup, so the four has no label and can be put inside \(S\) as a normal subgroup. Each involution in \(S\) outside \(A_0\) has at least four conjugates, by conjugating reflections by powers of \(b\) including for the diagonal involutions. Thus this four is \(W\). It follows that \(N_G(W)\) contains a global Sylow subgroup. Take such a \(P\) through \(P_b\).

Write \(N_0=N_G(R),\ I=C_{N_0}(W),\ O_R=O_{2'}(C_G(R))\). We have
\[
                   C_G(R)=W\times O_R,\qquad
                   I_{tW}= R O_R.                                \tag{4}
\]
Indeed \(C_G(J)\le H\) projects in \(X\) exactly to \(A_0\). The centralizer of \(D\) in the linear projective group is \(\langle z\rangle\), and the remaining field coset has a representative centralizing \(D\). Thus \(C_G(J)=A_0\times(C_G(J)\cap O)\), which gives the first assertion. For the second, first adjust in \(R\) to centralize \(t\). The result normalizes \(C_R(t)=J\). In \(X\) the normalizer of \(J\) normalizes \(D=J\cap L\) in the projected coordinates, hence lies in \(S\). Here \(N_L(D)=D\) by the order-four rotation and its torus, or the fact that \(\mathrm{Aut}(D)\) is a two-group and \(C_L(D)=\langle z\rangle\). The remaining actions are already realized in \(S\). Fixing \(v\) puts the image in \(J\). After adjustment in \(J\), the element has odd order, centralizes \(J\) and acts trivially on \(R/J\) since displacement of \(t\) identifies \(R/J\) with \(W\). It therefore centralizes \(R\).

The orbit of \(tW\) in \(I\) has size at most three. By (3) it lies in \(tA\), which has exactly four involution cosets modulo \(W\), represented by \(t,t u_1,t u_2,t u_1u_2\). At least one coset is entirely unlabelled since \(sW\) is, and \(N_0\) is transitive on the three nonidentity cosets modulo \(A\) by (3).

Suppose \([I:R O_R]\) is odd. Then \(C_P(W)=R\) by normalizer growth, hence \(P=P_b\). Since \(|N_G(E_0)|_2=256\), \(P\) has a normal elementary sixteen. It contains a normal four by the invariant flag of a two-group on a binary space. Every such normal four is \(W\) even with the present positions fixed. Indeed the center of \(P_b\) is \(\langle z\rangle\) by (3), so commutators of a normal four lie in \(\langle z\rangle\). An element outside \(R\) interchanges the last two lines of \(A/W\), and inside \(R\) the only possible noncentral line in \(R/W\) is that of \(u_0\), without involutory lifts. The sixteen thus centralizes \(W\), so lies in \(R\). There is no such \(b\)-invariant sixteen. This is the routine **small_option** below, testing all commuting pairs of involutions independent modulo \(W\) in (3). The parameter \(\rho\) affects the action only by central shifts here.

We conclude \([I:R O_R]=2\). The other coset in the orbit of \(tW\) must be \(t u_1u_2 W\) by the \(b\)-action. The remaining two are unlabelled, since \(b\) interchanges them and at least one is entirely unlabelled. This description transports by \(N_0\) to all three branches \(tA,sA,tsA\). In each, the two labelled involution cosets are interchanged by \(I/R O_R\). In particular \(t^I W\) and \(s^I W\) have nontrivial shifts modulo \(W\), the latter shift being \(u_0u_2\) since the other two involution cosets in \(sA\) are those of \(s\) and \(s u_0u_2\) of nonlabel type. Explicitly the two labelled cosets there are \(s u_0 W,s u_2 W\), using the three-line permutation in (3).

Put \(Q_1=N_{C_P(W)}(R)\). This group is Sylow in \(I\). To see this without assuming \(R\triangleleft P\), first take a Sylow subgroup of \(N_0\) through \(P_b\), and choose \(P\) in \(N_G(W)\) containing it. Then \(|Q_1|=256\). On \(R/W\) the extra coset of \(Q_1/R\) acts by a shear of rank two with fixed space \(A/W\). Hence \(R/W\) is the unique elementary subgroup of order 32 in \(Q_1/W\), since any other would meet it in dimension at least four. Normalizer growth in \(C_P(W)\) gives \(C_P(W)=Q_1\). We have \(|P|=512\) and \(P\le N_0\), since \(P=Q_1 P_b\).

## 4. A finite list of tables

For this step work in \(N_0/O_R\), where \(Q_1\) is normal and \(P\) still injects. Choose an element of order three permuting the lines cyclically. By coprime lifting choose \(p\in Q_1-R\) fixed by this element. The fixed subgroup in \(R\) has order two, since \(R/A,W\) have no fixed points and \(A/W\) has just the diagonal line. Consequently \(p^2=1\) or \(p^2\in u_0u_1u_2 W\). Write \(\beta=0,1\) accordingly. Write \(u_i^p=u_i\gamma_i\), with \(\gamma_i\in W\). From the two shifts in §3 and comparison of two applications of \(p\) with \(p^2\),
\[
               \gamma_1\gamma_2=z^{1+\beta},\qquad
               \gamma_0\gamma_2=v^{1+\beta}.
\]
The cyclic permutation of the three lines implies \(\gamma_i=(u_i^2)^{1+\beta}\), since a common displacement would be fixed in \(W\). Now allow multiplication of \(p\) by \(A\), giving
\[
 \begin{split}
  p^2&=(u_0u_1u_2)^\beta k,\qquad k\in W,\quad k=1\text{ if }\beta=0,\\
  t^p&=t u_1u_2,\qquad s^p=s u_0u_2 v^\delta,\qquad \delta=0,1,\qquad
  p^b=pD_0,\quad D_0\in A.                                      \tag{5}
 \end{split}
\]
Indeed multiplication by \(u_1,u_2\) removes both shifts in \(W\) at \(t\), and \(u_0\) then removes the \(z\)-coordinate at \(s\). If \(\beta=0\) the square stays one by inversion on \(A\). The commutator \([p,b]\) belongs to \(R\) since \(P/R\) has order four. It centralizes \(A\) by (3) and \(\gamma_i\), giving the last assertion. These relations on \(P\) in the quotient are exact in \(P\).

Use [hs_fusion.py](hs_fusion.py) with Python and NumPy. No group tables are required. The script constructs the multiplication table by adjoining the indicated generators. In increasing bit order, starting at bit zero, they are
\[
                        z,v,u_0,u_1,u_2,t,s,p,b .
\]
Integer \(j\) means the product of its set bits in the displayed order. In particular 0 represents the identity. Multiplication and right conjugation are the arrays \(M[i,j]=ij,\ C[g,i]=i^g\). This convention will be retained in the sequel. At a right extension with new letter \(x,\ x^2=d,\ a^x=\phi(a)\), the tests are bijectivity, compatibility with multiplication by each generator, \(\phi(d)=d,\ \phi^2(a)=a^d\). The product rule for two new coset elements is \((a x)(b x)=a d\phi(b)\). These rules are necessary, and suffice by moving all new letters to the right, since the overlaps \(x a b,x^2a,x^3\) agree. The older subgroup has the same normal forms.

Run **groups** through \((\beta,\delta,k,\rho,D_0)\) of (5), using \(0\le D_0<32\). Exactly 24 tables survive the extension tests. The routine **reductions** maps each to one of eight, retaining the markings \(t,s,z,v,b\). For odd \(D_0\) use \(p\mapsto pv\), reducing \(D_0\) by one. For odd \(k\) on the resulting list reduce \(k\) by one, increase \(D_0\) by \(1-\rho\), and use the images \(u_1 z,u_2 z,p u_0\) of \(u_1,u_2,p\), followed if necessary by the first reduction. The script checks the full multiplication table of each isomorphism. In these reductions \(A\) and \(pA\) are retained.

## 5. The fusion test

Here is the elementary form of the fusion argument used in the calculation. For any finite \(D_1\) with Sylow two-subgroup \(P\), all conjugations between subgroups of \(P\) are composites of restrictions of the following automorphisms.

1. Those induced by \(N_{D_1}(P)\) on \(P\).
2. For proper \(Q\le P\), those induced on \(Q\) by its normalizer, when \(C_P(Q)\le Q,\ N_P(Q)\) is Sylow in \(N_{D_1}(Q)\), and
\[
       B_Q=N_{D_1}(Q)/(Q C_{D_1}(Q))
\]
has a strongly embedded subgroup.

To prove this, descend in order of the subgroup transported. In each conjugacy class take a target \(Q\) satisfying the indicated Sylow condition, by putting a Sylow of its normalizer in \(P\). Each source can be transported there with its \(P\)-normalizer, by Sylow conjugacy in the target normalizer. Thus such transports use the induction when the subgroup is proper. What remains is the automorphism group at \(Q\). If \(C_P(Q)\not\le Q\), adjust any inducing element by the centralizer so that it normalizes \(C_P(Q)\), a Sylow of that centralizer. This extends the map to a larger subgroup. Otherwise \(U=N_P(Q)/Q\) is a nontrivial Sylow subgroup of \(B_Q\). An element with \(U\cap U^g\ne1\) lifts to a map on a larger subgroup in \(P\): take the preimage in \(N_P(Q)\) of a nontrivial intersection subgroup and adjust the target by \(C_{D_1}(Q)\) using Sylow conjugacy in the inverse image of \(U\). Indeed \(N_P(Q)\) is Sylow there and the inverse image is \(C_{D_1}(Q)N_P(Q)\). The kernel of the action modulo inner maps adds only conjugations in \(Q\). If these elements do not generate \(B_Q\), their generated subgroup is strongly embedded. It contains \(U\) and an involution in its intersection with a conjugate can be put into \(U\) on both sides by elements of that subgroup, a contradiction.

In the second case \(B_Q\) has trivial normal two-core, every involution in \(U\) is \(B_Q\)-conjugate and their number is one less than a power of two. For the first assertion use that a strongly embedded subgroup contains a Sylow two-subgroup. For the others see [II.1, points and simple section](../../Embedding/01-reduction.tex) and the [classification there concluded in II.12](../../Embedding/12-recognition.tex). In rank one the Sylow contains a unique involution. Otherwise the involution-generated subgroup has simple quotient by its odd core with a strongly embedded subgroup. Its Sylow subgroups have the same number of involutions as the Sylows of \(B_Q\), by intersection with that normal subgroup followed by the odd quotient. In each of the three [explicit models of II.2](../../Embedding/02-models.tex) the involutions of the root group are exactly the nonidentity elements of its elementary central axis, allowing the whole root group.

Here are the filters used to retain a superset of possible \(Q\)'s. A label function is constant under the conjugations under consideration. First take the zero function.

* Enumerate the subgroups with \(C_P(Q)\le Q\), up to \(P\)-conjugation, by descending through the hyperplanes of \(Q/\Phi(Q)\), starting at \(P\). The subgroup \(\Phi(Q)\) is generated by the squares. If the centralizer condition fails it fails at every descendant. Testing it on the indicated generators of each hyperplane together with \(\Phi(Q)\) suffices.
* On \(V_Q=Q/\Phi(Q)\) assign each vector the sorted list of quadruples of its preimages, recording order, centralizer size in \(Q\), number of square roots in \(Q\) and label. The integer coding in **colors** has separate fields, since all counts and orders are at most 512. Refine the colors until stable by adjoining at \(x\) the multiset of ordered pairs of colors of \(y,x+y\) over \(y\in V_Q\). All these partitions are invariant under the required automorphisms.
* For proper \(Q\) check the preceding involution count for \(N_P(Q)/Q\) and equality of the color multiplicities on the fixed sets in \(V_Q\) for every such involution. Form an invariant flag by taking spans of all parts of size at most \(k\), in increasing \(k\). Reject when some element of \(N_P(Q)-Q\) acts trivially on all successive factors. Indeed the kernel on these factors is a normal two-group in the outer action, by unitriangularity and the automorphism kernel on the Frattini quotient [I.2](../../OddOrder/02-solvable.tex). This conflicts with the trivial normal two-core.
* Finally retain linear forms on \(P/\Phi(P)\) which are constant on equal colors for every surviving subgroup, including \(P\). This is evaluated by taking representatives of the \(\Phi(Q)\)-cosets since \(\Phi(Q)\le\Phi(P)\). Every such form is stable under all fusion by the argument above. A nonzero stable form is impossible in \(G\): transfer restricts to the odd index times the form on \(P\), since on a coset cycle of length \(l\) the contribution is the form on a conjugate of the \(l\)-th power.

## 6. Replay and conclusions

Run from this directory with Python 3.10 or later and NumPy.

~~~text
python -B -X utf8 hs_fusion.py
~~~

The basis of each Frattini quotient is taken greedily in increasing integer order. A form is indexed by its mask on that basis in low-bit-first order. These are the counts before the outer-action filters and the lists of nonzero stable masks after applying all filters to the zero label.

| \((\beta,\delta,k,\rho,D_0)\) | Centric representatives | Stable |
|---|---:|---|
| 0,0,0,0,14 | 384 | none |
| 0,0,0,1,4 | 235 | 6 |
| 0,1,0,0,8 | 221 | 2,4,6 |
| 0,1,0,1,2 | 196 | 2,4,6 |
| 1,0,0,0,10 | 209 | none |
| 1,0,0,1,0 | 196 | 6 |
| 1,1,2,0,12 | 182 | 2 |
| 1,1,2,1,6 | 161 | 2,4,6 |

In both remaining rows the \(P\)-classes of labelled involutions in \(R\) are exactly those of 32 and 68 by §3, since \(68=u_0s\) and \(b\) interchanges the two branches other than \(tA\). One can also get this directly by listing the involutions in the three branches and checking the two labelled cosets in each with (3). The nonidentity involutions of \(A\) are not labelled since their \(P\)-orbits have size at most four. In the first row no involution \(w\in pA\) can be labelled. It inverts \(A\), so \(\langle w,\Omega_1(A)\rangle\) is elementary of order 16. If \(w\) were labelled, this sixteen would be conjugate to \(E_0\) by moving \(w\) to \(t\) and using 33. Its labels would then be \(w\Omega_1(A)\) since the involutions of \(A\) are unlabelled. But \(A\) induces four pure translations since \(A^2=W\), impossible.

The test **full_transfer** eliminates that first row. A fully centralized representative of the label has centralizer of order 64 in \(P\) and no square roots, since \(C_P(t)=S\) and in these rows every square in \(S\) misses \(t\) by (1). There are five such classes, including 32. The remaining possible labelled classes outside \(R\cup pA\) are among these five, by the order and centralizer test in the table. Among the 16 choices of the other four, a necessary condition is odd size of the full list and trivial product in \(P/\Phi(P)\) by 31 §1. For every such choice, counts of labelled elements in the centralizers of the chosen full representatives differ. This is impossible since these centralizers are Sylows of the corresponding full centralizers in \(G\).

We are left with \((1,0,0,0,10)\), called the marked table \(P\). Thus \(\rho=0\), and \(X/L\) is elementary of order eight by (1) and the full outer hypothesis. Taking the inverse image of a complement to \(tL\) gives the claimed direct product for \(X\). The involution classes in the table, in order, have the following representatives and sizes.
\[
 \begin{array}{c|rrrrrrrrr}
 &1&2&28&32&40&64&68&320&448\\ \hline
 |{\rm class}|&1&2&4&8&8&16&16&16&16
 \end{array}
\]
Only the last two are outside \(R\). Use a binary label on involutions and extend to nonidentity elements by the unique involution power. The masks left for the four pairs of labels in the last two columns are
\[
   (0,0):6,\quad (0,1):2,4,6,\quad (1,0):\varnothing,\quad
   (1,1):2,4,6 .
\]
Consequently \(\mathcal T\cap P\) consists precisely of the classes of \(32,68,320\). The only candidates of §5 under this marking are \(P\) and
\[
 \begin{array}{c|l|r|l}
 &\text{generators in the table}& |Q|& Z(Q)\\ \hline
 Q_1&32,64,128&256&0,1,2,3\\
 Q_2&8,32,128,320&256&0,1,6,7\\
 Q_3&4,24,64,384&128&0,1
 \end{array}                                                       \tag{6}
\]
The action at \(P\) is inner, since the final colors on its Frattini quotient are singletons, the automorphism kernel is a two-group and the inner action is Sylow. Omitting \(Q_2\) gives a nonzero stable mask, so its normalizer really gives the second case of §5. Its center is cyclic of order four. In particular its normalizer fixes \(z\), as does that of \(Q_3\).

Write \(K=C_G(z)\). To test fusion in \(K\), label \(z\) separately and again use involution powers. Only \(P,Q_2,Q_3\) survive. In both \(Q_2,Q_3\) the subgroup
\[
                    Y=Q_2\cap Q_3,\qquad |Y|=64
\]
is a union of full color parts lifted from their Frattini quotients even in the global test. Thus the fusion inside \(K\) on \(P\) is controlled by \(N_K(Y)\), since every contributing conjugation, including the inner action at \(P\), lies there. The checks **labelled** and **kernel** include these assertions, \(Z(Y)=Z(Q_2)=\langle6\rangle\), \(\Phi(Y)=\langle z\rangle\), and \(C_P(6)=Q_2\). This proves HF.

The calculations involve only groups of order at most 512 and their finite lists of subsets, indexed by products, masks and words on given generators. Induction over a list of subgroups can equivalently use all masks in cardinality order. Refinement takes at most the original vector count many proper steps. The non-numerical fusion step is induction on the separately bounded subgroup order in the given ambient group. No enumerated small-group library or group identification is used.
