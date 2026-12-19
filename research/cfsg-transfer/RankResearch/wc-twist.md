# No compatible odd twist in the wreathed case

Use [the degree calculation](wc-degrees.md) and its hypotheses. Write \(E=\langle z,y\rangle\) for the four-group of involutions in the base. We prove
\[
 \boxed{\quad
 \lambda\in\operatorname{Irr}(H),\quad \lambda(1)=1,\quad
 |\lambda|\ \text{odd},\quad
 \lambda|_{C_G(E)}\ \text{invariant under }N_G(E)
 \quad\Longrightarrow\quad \lambda=1 .
 \quad}
 \tag{T}
\]
Here the order of a character of degree one is taken under multiplication. This includes characters inflated from the odd field quotient. It requires no hypothesis on the action of the layer on \(O\). The main issue is that the twisted projection need not contain the principal row. We therefore derive the two possible Gram configurations without specifying a principal position. Only the row of norm eight attached to \((M,M,0)\) is needed to start this argument.

## 1. Twisting and the inputs to the Gram calculation

For the moment \(\lambda\) may be trivial. By [the compatible projection](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/compatible.md), the hypothesis in (T) makes all conjugate twists agree on intersections of centralizers of distinct commuting involutions. Explicitly, \(H\) is transitive on its noncentral involutions, and the normalizer of \(E\) induces all permutations of its three involutions. Thus each commuting pair reduces to the pair in \(E\). Let \(I_\lambda\) apply the selected extension and inflation of [the local table](w-local.md), multiply by \(\lambda\) and induce to \(G\). This map is isometric on the same space \(\mathcal L\), preserves virtual characters, and takes values among the rows of the twisted selection \(P_G^\lambda\).

If \(\lambda\ne1\), no principal row is selected. Indeed this would require the ordinary selection in \(H\) to contain \(\bar\lambda\) by the projection identity at \(z\). A selected linear character kills \(O\) and restricts to an \(A_i\) on \(Y\), since the other local degrees have absolute value greater than one, including for \(q=3\). Oddness forces \(A_i=A_0\), and its unique selected extension is principal. This is impossible for \(\bar\lambda\ne1\).

For a selected ordinary row \(\chi\) the local signed multiplicities now read
\[
         n_\rho(\chi)=\langle\chi|_H,\lambda\,\rho^*\rangle_H ,
\]
where \(\rho^*\) denotes the corresponding selected signed row of \(H\). If \(b\) is a 2-element with involution power \(z\), the projection identity on \(C_G(b)\le H\) first in \(G\) and then in \(H\) gives
\[
              \chi(b)=\sum_\rho n_\rho(\chi)\rho(b).
\]
This uses \(\lambda(b)=1\). Consequently every argument in [the Fourier calculation](w-fourier.md) through equations (10)–(13) holds with \(I_\lambda\) and these multiplicities, omitting the assertion about a principal coordinate. In particular the integer Fourier differences still come from the actual restriction to the base with three axial corrections divisible by \(m\). The correction at the origin counts all three. All coordinates outside the twisted selection are defined to be zero. Projection and the isometry give the same Gram products, and the differences are perpendicular to the degree vector.

For the symmetry of the labels use the cyclotomic substitution \(\sigma\) inverting the roots of 2-power order and fixing the roots of odd order, available by the Chinese remainder theorem and Volume I, Chapter 3. Ordinary irreducibles are permuted by this substitution, with degrees preserved. The weighted sum that defines the twisted projector has eigenvalues
\[
     \frac{1}{\chi(1)}
       \sum_{\substack{u\in G,\ |u|\ {\rm odd}\\ |C_G(u)|\ {\rm even}}}
                          \overline{\lambda(u)}\,\chi(u),
\]
using the well-defined odd-element values of the compatible projection. Each summand is fixed by \(\sigma\), so the selected set is preserved for the chosen reduction at 2. Twisting commutes with this substitution since \(\lambda^\sigma=\lambda\). The same holds for extension by induction and ordinary selection. Thus \(\sigma\) carries \(\Delta_{ij}\) to \(\Delta_{-i,-j}\) and \(V_o\) to \(V_{-o}\). For the latter see the defining Fourier expression with the conjugated exponents and the column entries transformed by \(\sigma\). This argument avoids assuming complex conjugation preserves a nonreal twist.

Finally the class equation (1) of [the degree calculation](wc-degrees.md) holds unchanged. On a contributing product of two involutions in \(H\), the extra linear character has value one. The group index and the lifting count are those of the untwisted calculation. In particular the right side for any \(\Delta_{ij}\) is the fixed positive number
\[
                   R=\frac{(h-1)(h+1)^2}{hT},
                \qquad T=h^2+h+1.
\tag{1}
\]

## 2. Recovering pairs without a principal coordinate

Below the letters \(\Delta,D,W,V\) denote the images of the indicated vectors. Every \(\Delta_{ij}\) and \(D_i\) has squared norm three and degree zero, and
\[
 \Delta_{ij}\cdot\Delta_{kl}=2[i=k]+[j=l],\qquad
 D_i\cdot\Delta_{kj}=[i=k]-[i'=k].
\]
A signed position means one irreducible with a chosen sign. Denote its signed degree by its value at one. Changing the sign changes both the coordinate and this degree. In particular every position has nonzero signed degree.

Take first \(M\ge4\). Fix an odd \(j_0\). The \(M-1\) differences
\[
                d_j=\Delta_{ij}-\Delta_{i j_0}\qquad(j\ne j_0)
\]
are independent of \(i\) by the local expressions. Each has squared norm two, degree zero, and any two have dot product one. The two-position supports have a common position. In fact two distinct such supports meet at one position with matching sign. A third avoiding that position would make a triangle. A triangle forces the three signed degrees at its vertices to sum to zero on each edge, giving zero at every vertex. Thus one may write \(d_j=c_j-c_{j_0}\) with all \(c_j\) distinct signed positions of a common nonzero degree \(C\).

Write \(\Delta_{ij}=P_i+c_j\). Equality of norms as \(j\) varies gives a common coefficient \(v\) of \(P_i\) on all the \(c_j\). The contribution to \(\|\Delta_{ij}\|^2\) there is \(M v^2+2v+1\). A nonzero integer \(v\) would require \(M=4,v=-1\), using the entire norm, with degree \(-3C\ne0\). Therefore \(v=0\). The \(P_i\) are orthogonal two-position vectors of degree \(-C\) disjoint from all \(c_j\). Their supports are pairwise disjoint. Indeed orthogonality would otherwise require identical supports and agreement at one sign but disagreement at the other, which contradicts equality of degrees.

For \(M=2\) define \(c_1-c_3=\Delta_{i1}-\Delta_{i3}\). The two signed positions again have equal nonzero degree \(C\). Each \(\Delta_{ij}\) has three distinct signed positions. Thus the two vectors at fixed \(i\) are either \(P_i+c_j\) or \(P_i-c_l\), where \(\{j,l\}=\{1,3\}\). To see this, the common coefficient of \(\Delta_{ij}-c_j\) on \(c_1,c_3\) can only be 0 or \(-1\). In either form \(P_i\) has two positions outside \(c_1,c_3\). Within one form the supports of the \(P_i\) are disjoint by the preceding argument. Between different forms they meet once, with equal sign, as their dot product is one.

If both forms occur, neither can occur three times because a pair cannot meet three disjoint pairs. Thus there are two of each form. All four places of the first two disjoint pairs are then covered by the other two disjoint pairs, with matching signs. Their total signed degree would be both \(-2C\) and \(2C\), impossible. If only the second form occurs, replace \((c_1,c_3)\) by \((-c_3,-c_1)\). This proves the common description in all cases.

Orient the pairs as \(P_i=a_i-b_i\). For any \(D_i\) the \(c_j\) coefficients are all equal. If the common coefficient were nonzero, its norm budget would require at least \(M+(m-2)\ge4\) positions, since for each pair other than \(i,i'\) a compensating nonzero difference is needed. Thus \(D_i\) has one place from each of \(P_i,P_{i'}\), and one outside all pairs and \(c_j\). The identity \(D_i-D_{i'}=P_i-P_{i'}\) forces the same outside term for \(i,i'\) and the complementary choices in their two pairs. Different unordered pairs have different outside places by orthogonality of \(D\)'s from different pairs. Using the choice \((a_i,b_i)\leftrightarrow(-b_i,-a_i)\) and naming the outside positions gives
\[
\begin{aligned}
 \Delta_{ij}&=a_i-b_i+c_j,\\
 D_0&=a_0-a_M+p,\qquad D_M=b_0-b_M+p,\\
 D_i&=a_i+b_{i'}-p_i\quad(i\ne0,M),\qquad p_i=p_{i'} .
\end{aligned}
\tag{2}
\]
So far \(a_0\) is simply a signed position.

## 3. The norm-eight vector and the other Fourier differences

For \(V_o\) let \(c\) be its common coefficient at all \(c_j\). By orthogonality to \(\Delta_{ij}\), if its coefficient at \(a_i\) is \(x_i\), that at \(b_i\) is \(x_i+c\). Put \(x=x_0,y=x_M\). The pairings with \(D_0,D_M\) give \(y-x-r_0\) at \(p\), where \(r_0=3+[o=o_M]\). Therefore
\[
 \|V_o\|^2\ \ge\
 x^2+(x+c)^2+y^2+(y+c)^2+(y-x-r_0)^2
                     +M c^2+(m-2)|c| .
\tag{3}
\]
Indeed \(x_i^2+(x_i+c)^2\ge|c|\) for the other integer pairs. Put \(X_0=x+c/2,Y_0=y+c/2\). The first five terms equal
\[
 c^2+2X_0^2+2Y_0^2+(Y_0-X_0-r_0)^2
                       \ \ge\ c^2+r_0^2/2,
\]
by writing \(r_0=Y_0-X_0-(Y_0-X_0-r_0)\) and applying the squared sum inequality with weights \(2,2,1\). If \(c\ne0\) the full bound is at least \(1+9/2+2+2>8\). Thus \(c=0\) for every \(V_o\).

At \(o_M\) the squared norm is eight and \(r_0=4\), giving equality throughout. The unique minimum is \(x=-1,y=1\), with coefficient \(-2\) at \(p\) and no residual terms. For every other orbit \(2x^2+2y^2+(y-x-3)^2\le8\). If either \(|x|\) or \(|y|\) is at least two, the other must vanish and the last term must vanish as well, impossible. Testing \(-1,0,1\) gives exactly these rows. The last columns give the residual squared norm after the five positions \(a_0,b_0,a_M,b_M,p\).
\[
\begin{array}{c|rrr|rr}
 &x&y&p&\text{free}&\text{repeated}\\\hline
 I&-1&0&-2&1&2\\
 I'&0&1&-2&1&2\\
 II&-1&1&-1&2&3
\end{array}
\tag{4}
\]
The residual uses both members of any remaining pair with equal coefficients, if either is used. Any two different \(V_o\) have dot product six. The dot product of the initial parts of two different types in (4) is four. Two free orbits of different types would need residual dot product two with squared norms at most one and two, impossible. There is at least one free orbit, since \((m-1)(m-2)/6\ge1\).

If all free orbits have type \(I'\), replace
\[
 (a_0,b_0,a_M,b_M)\ \mapsto\
             (-b_M,-a_M,-b_0,-a_0).
\]
This interchanges \(\Delta_{0j},\Delta_{Mj}\) and \(D_0,D_M\) in (2), keeping \(p\) fixed. We may interchange these names since the later local tests use \(2i\), parity and the pair \(\{0,M\}\) only. It preserves the vector at \(o_M\), converting \(I'\) to \(I\).

When the free orbits have type \(I\), every other orbit in (4) has that type as well. Its residual would otherwise need dot product two with a squared-norm-one free residual, exceeding its own norm. The free residuals are distinct signed positions \(r_o\). Since
\[
 V_o\cdot D_i=[o=o_i]+[o=o_{i'}]-[o=f_i]
                    \qquad(i\ne0,M),
\tag{5}
\]
we have \(r_{f_i}=p_i\). The repeated residuals are perpendicular to the free residuals, and at \(o_i\) the required pairing one with \(D_i\) forces \(a_i+b_i\) or \(a_{i'}+b_{i'}\). Orthogonality gives the complementary choice at \(o_{i'}\). We can interchange names in the pair \(i,i'\) if necessary. As above this preserves \(2i\), parity and (5).

When all free orbits have type \(II\) and \(m\ge8\), their residuals have squared norm two and mutual dot product one. There are at least seven, so the common-position argument gives \(r_*+r_o\) with distinct signed residual positions \(r_o\). None uses an \(a_i,b_i\) pair, which would occupy both its places and hence preclude dot product one with the others. Thus (5) gives \(r_{f_i}=p_i\), since its negative pairing occurs at just one free orbit. A repeated residual of type \(I\) or \(I'\) would have to equal every free residual, by equality in the squared sum inequality. A type \(II\) repeated residual of squared norm three has dot product one with every \(r_*+r_o\). Thus its coefficient at \(r_*\) is one and those on the free positions vanish. The other two places follow from (5) as above.

For \(m=4\) the only free orbit is \(f_1\), the permutations of \((0,1,3)\). In type \(II\) it has a two-position residual. The substitution \(\sigma\) of section 1 fixes this orbit and interchanges the supports of \(P_1,P_3\) in (2). Indeed the common differences interchange the \(c_1,c_3\) places as a set and the two remaining supports are read off from the \(\Delta\)'s. A single pair support thus cannot be the free residual. By (5) the residual is \(p_1+r_*\) for some new signed position. A repeated residual of either type \(I\) or \(I'\) would have to equal \(p_1+r_*\), which gives \(-1\) in (5) instead of \(+1\). For a type \(II\) repeated residual, the coefficients at \(p_1,r_*\) sum to one and have squares summing to at most three, hence are \(1,0\) in some order. A coefficient one at \(p_1\) would require a sum of two from \(a_1,b_3\). This is impossible with the remaining squared norm two and the pair-equality condition. Thus \(r_*\) occurs with coefficient one and the same pair argument finishes this case.

For later use put
\[
 U_0=a_0+b_0+2p,\qquad U_{o_i}=a_i+b_i,\qquad U_o=r_o
                                          \quad(o\text{ free}).
\]
We have obtained \(V_o=U_o-U_0\) in type \(I\). In type \(II\) the same vectors are reflected by
\[
 \mathcal R(v)=v-\tfrac12(v\cdot u)u,\qquad u=a_M+b_M+p+r_*.
\]
Indeed the reflection adds \(u\) at every orbit other than \(o_M\) and fixes \(V_{o_M}\). It fixes all the vectors (2). In particular the coefficient at \(a_0\) is \(-1\) at **every** nonzero orbit in both cases.

## 4. The central corrections and the degree at \(a_0\)

The recovery of the \(W_s\) from [the Gram calculation, section 4](w-gram.md#4-the-central-correction-vectors) uses only the resulting \(V,\Delta\) vectors and their pairings, so it applies to (2)–(5). For clarity, with \(m_s(o)\) counting the entries equal to \(-s\) in the exponent triple, put
\[
 T_s=[s=0](b_0+p)
 +\sum_{i\ne0}\big([s=-i](a_i+b_i)+[s=2i]b_i\big)
 +[s\ {\rm odd}]c_s+\sum_{o\ {\rm free}}m_s(o)r_o .
\]
Then \(W_s=T_s-T_0\) in type \(I\), and \(\mathcal R(T_s-T_0)\) in type \(II\). Here is a check of the needed span argument. The \(T_s\) have squared norms \(M+2\) and distinct ones have dot product one, by counting triples containing a given entry or pair. Further,
\[
 T_s\cdot U_o=m_s(o),\qquad T_s\cdot U_0=3[s=0],
       \qquad T_s\cdot\Delta_{ij}=-[s=2i]+[s=j].
\]
These formulas give exactly the required pairings with \(V,\Delta\) after taking differences. A vector orthogonal to all template \(U_o-U_0,\Delta_{ij}\) has common coordinates \(d,d+c,c,p_0\) at \(a_0,b_0,c_j,p\) and \(d+p_0,d+p_0+c,2d+2p_0+c\) at \(a_i,b_i,r_o\) for \(i\ne0\) and \(o\) free. Its product with \(T_s\) is \(m(d+p_0)+(M+1)c\) for every \(s\). Hence each difference lies in the tested span. Equality of projected vectors and norms proves the claimed formulas, also after reflection. This check explains why the possible interchanges in section 3 do not change the character tests.

In particular all \(W_s\) have zero entry at \(a_0\). The Fourier congruence of [the Fourier calculation, (10)](w-fourier.md#2-integrality-after-the-change-on-the-axes) therefore gives
\[
                  d_0=a_0(1)\equiv-\sum_{o\ne0}|o|
                                  =1-m^2\equiv1\pmod {m^2}.
\tag{6}
\]
For clarity, the involution column also follows without any degree-one assumption. At \(z=(M,M)\), add \((h-1)\sum_s(-1)^s T_s\) to the regularized column \(U_0+\sum_{o\ne0}U_o\sum_{(i,j,l)\in o}(-1)^{i+j}\) in type \(I\), and reflect that sum in type \(II\). In particular
\[
 a_0(z)=1,\quad b_0(z)=h,\quad c_j(z)=-(h-1),\qquad
 a_i(z)=-h,\quad b_i(z)=b_{i'}(z)=-1,\quad r_{f_i}(z)=-(h+1)
\]
for \(i\) odd. These are precisely the positions unchanged by reflection. All occur inside the twisted selection by their nonzero coefficients in \(\Delta,D,V\).

## 5. The twisted degree contradiction

Put \(X=b_0(1)\) and \(C=X-d_0=c_j(1)\). Each \(b_i(1)=a_i(1)+C\) by (2). The \(V_o\) have degree zero, so as in [the degree calculation, section 3](wc-degrees.md#3-common-degree-coordinates-in-the-two-configurations) all \(a_i,b_i\) off \(0,M\) have respective degrees \(A,B=A+C\). The common reflected correction, if present, affects the free orbits and those repeated orbits alike. In particular \(r_{f_i}(1)=A+B\).

Apply the same class calculation to \(\Delta_{ij},D_i\) for one odd \(i\). Since the local coefficients are unchanged, we have
\[
 R=\frac{(hB-A)^2}{ABC},\qquad
 \frac{h-1}{h+1}R=\frac{(hB-A)^2}{AB(A+B)} .
\]
Thus \(B=hA,\ C=(h-1)A\). Substitution in the first gives
\[
         R=\frac{(h-1)(h+1)^2}{hA}.
\]
Comparison with (1) yields \(A=T,\ C=h^3-1\). For the vector \(\Delta_{0j}\) in (2), which may carry original index \(M\) after the naming change, the local class expression is the same since \(M\) is even. Consequently
\[
 \frac1{d_0}-\frac{h^2}{d_0+C}+\frac{(h-1)^2}{C}=R
      =1-\frac{h^2}{h^3}+\frac{(h-1)^2}{h^3-1}.
\]
Cancel the last terms. Clearing gives
\[
       (h-1)d_0(d_0+C)-h(d_0+C)+h^3d_0
                   =(h-1)(d_0-1)(d_0+hT)=0 .
\]
The root \(-hT\) violates (6), since \(hT+1=(h+1)(h^2+1)\) has exact 2-part four, whereas \(m^2\ge16\). Hence \(d_0=1\). A signed irreducible of degree one belongs to the positive principal row by nonabelian simplicity. This contradicts exclusion of that row in section 1 for every nontrivial \(\lambda\). This proves (T).

## 6. Consequences and boundary checks

Restriction to \(C_G(E)\) of any nontrivial odd linear character of \(H\) is thus nontrivial and fails invariance. In particular for a quotient map \(\pi:H\to\Gamma\) to an odd cyclic group, the elements
\[
   \pi(c^g)\pi(c)^{-1}\qquad
           (c\in C_G(E),\ g\in N_G(E))
\]
generate \(\Gamma\). Otherwise a nonprincipal character of the remaining cyclic quotient would inflate to a forbidden character. If the induced map is already invariant, the quotient is trivial.

At \(m=4\) there are two \(c_j\), two nonexceptional pairs and a single free orbit. The argument at (3) has minimum \(1+9/2+2+2=19/2\) for a nonzero \(c\) when \(r_0=3\), so the norm exclusion remains strict. The substitution interchanging the two nonexceptional supports fixes the sole free orbit. At \(h=-3\), the excluded degree \(-hT=21\) is 5 modulo 16. At \(h=5\) it is \(-155\), again 5 modulo 16. In general the exact 2-part calculation bypasses any residue enumeration.

Every support count uses the finite ordinary row list of \(G\). The only extra substitution is determined modulo the finite cyclotomic conductor. It fixes the odd roots used for the weighted projection, so no conjugate choice of a place over 2 has to be made. The proof uses the finite coefficient construction of [the compatible projection, section 3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/compatible.md#3-finite-coefficients) and the arithmetic bounds of the untwisted calculation. No hypothesis about smaller wreathed groups is needed beyond the standing local inputs.
