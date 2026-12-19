# The two nine-dimensional point spaces

Assume a width-ten row of [Bridge](Bridge.md), and use the setup of [Sixteen](Sixteen.md) with \(w=10,\ m=6,\ k=4\). In particular \(D=D_v\) has dimension nine, \(K_v=D_v\cap N\) has dimension five, and the point parameter space \(J=v^{\perp_\beta}/\langle v\rangle\) has dimension four. We work with \(v\in I_t\). Write \(\mathcal T=t^\Gamma\), \(\mathcal A=\mathcal T\cap D_v\). Addition is the law of \(D_v\). The group \(L\) is the simple normal subgroup of [Socle](Socle.md).

**Theorem.** The action of \(\Gamma_v\) on \(D\) has kernel \(D\). In the two possible signs, with \(H=\Gamma_v/D\), it takes the following form.

* In plus type \(D\) is the binary space of three-by-three matrices. The group \(H\) contains the two independent \(\mathrm{GL}_3(2)\) factors acting on the two coordinates of rank-one tensors and lies in their extension by interchange. The subgroup \(L_v/D\) already contains the two factors.
* In minus type \(D\) is the binary space of Hermitian three-by-three matrices over \(\mathbf F_4\). The group \(H\) contains \(\mathrm{PSL}_3(4)\) acting by congruence, and lies in \(\mathrm P\Gamma\mathrm L_3(4)\) acting by semilinear congruence. The subgroup \(L_v/D\) already contains \(\mathrm{PSL}_3(4)\).

In each case the marked vectors \(\mathcal A\) are precisely the rank-one matrices and \(f_v\) is the determinant. Their number is 49 in plus type and 21 in minus type.

## 1. The orbit lengths

The argument of [Sixteen §1](Sixteen.md) for the nonzero fibers works here with section ranks \(2,2,2\) totaling six. In detail, an element \(s\in\mathcal A-K_v\) has nonzero parameter \(b\in J\). If nonsingular, the action on \(U\) has difference rank \(k=4\) by [Clifford (9)](Clifford.md), impossible with the two outside ranks. Hence \(b\) is singular and the middle rank is \(k/2=2\). Equality forces
\[
        W_s\cap W=\langle v,b\rangle,\qquad W_s\cap W^\perp=(s-1)W^\perp .
\]
The differences of two solutions over this parameter belong, modulo \(t\), to \(\operatorname{im}(A_v A_b|_Z)\) of dimension two. The proof there uses a norm-one vector perpendicular to the indicated plane, available since the nonsingular perpendicular quotient has dimension two. Also two solutions cannot differ by \(t\), since this perpendicular has dimension four, strictly above two. Conjugation by \(N\) attains all four differences modulo \(t\). Thus there are four solutions over each nonzero singular parameter if any such fiber occurs, by the even isometries of \(J\). In dimension four their singular transitivity follows by extending hyperbolic bases and adjusting parity by a symmetry fixing the target. These solutions with \(t\) span \(D\) by the same argument as in Sixteen.

In minus type [Movement §§2–4](Movement.md) supplies a second conjugate in \(D\) and precludes one inside \(K_v\) since its annihilator would be a singular three-space of the second form on \(W\). The number of nonzero singular parameters in the minus four-space is five. Hence \(|\mathcal A|=1+5\cdot4=21\).

In plus type the two vacuum coefficients in the monomial basis of [PureSpinors §2](PureSpinors.md) are split one per parity. Otherwise the complementary-index argument of [Twelve §1](Twelve.md) at \(r=3\) would make both summands degenerate. In particular the common annihilator on \(Z\) at any maximal singular three-space is a line, and both families occur. Through \(v\) there are six such spaces, three in each family, by counting maximal planes on the plus four-space \(J\). The subgroup of even isometries fixing \(v\) is transitive on each family, and each contributing vector has both its lifts in \(\mathcal A\cap K_v\). There are nine nonzero singular parameters in \(J\).

### 1.1. Existence of a nonzero fiber in plus type

Suppose \(\mathcal A\subseteq K_v\). By transitivity this is the hypothesis of PureSpinors, with \(r=3\). The proof of [Sixteen §§3.1–3.2](Sixteen.md) applies with a small change to the size argument, which we give explicitly. As there, each \(a\in\mathcal T\) has
\[
             B_a=\sum_{s\in\mathcal T\cap N_a}W_s\le W_a^\perp .
\]
The space \(B_a/W_a\) is a simple four-space for \(R_a\), and \(B_s=B_a\) for each listed \(s\) by PureSpinors (6)–(7). The radical contains \(W_a,W_s\) with intersection a three-space for \(a\ne s\). Hence \(B_a\) is totally singular of dimension ten by irreducibility and the invariant linear norm argument. The annihilators indexing \(\mathcal T\cap(N_a-\langle a\rangle)\) run through all fifteen maximal singular three-spaces in one family, with one vector and both lifts over each.

For commuting \(s,a\in\mathcal T\), the action of \(s\) on \(W_a\) is even. Otherwise the centralizer image, already containing the whole even subgroup, would induce a one-pair swap interchanging the families. A nontrivial even action of \(s\) gives a totally polar-isotropic difference space of dimension at least two inside \(W_s\cap W_a\). Its singular point is a class vector common to \(I_s,I_a\) by Movement (4), so \(s\in N_a\) by the assumption on the zero fiber. This contradicts the nontrivial action. If \(s\) fixes \(W_a\) pointwise then \(s\in N_a\), since at the split parity multiplicities \(1,1\) the kernel modulo \(N_a\) is trivial by [SharedCentralizer §3](SharedCentralizer.md). We have proved
\[
           [a,s]=1\quad\Longleftrightarrow\quad B_a=B_s
                   \quad\Longleftrightarrow\quad s\in N_a .
\]
For the implication from equal spaces, both differences kill the common totally singular space containing their images.

In this case the set of \(s\in\mathcal T\) commuting with \(t\), together with the identity, is itself an elementary group of order \(1+1+2\cdot15=32\). Indeed (3) of PureSpinors concerns sums inside the kernel modulo the center, but closure here follows directly. For distinct commuting \(a,s\), the member \(s\) is noncentral in \(N_a\), so \(as\) is conjugate to \(s\) in that group and commutes with \(a\). Thus it belongs to their common block.

By irreducibility of \(\Gamma\) there is some \(u\in\mathcal T\) with \(B_u\ne B_t\). For any nonidentity \(a\) in this elementary group, the product \(au\) has odd order. Otherwise its central middle power \(h\) makes \(ah\) a member of \(\mathcal T\) commuting with \(a\), as follows by conjugating reflections in the dihedral group. Then \(h=a(ah)\) belongs to \(\mathcal T\) and commutes with both \(a,u\), impossible. It follows as in [Sixteen §3.3](Sixteen.md) that \(W_a,W_u\) pair nonsingularly. Indeed a nonzero common class vector would put \(a,u\) into the same block. For a common nonclass vector, its second-form perpendicular hyperplanes in \(W_a,W_u\) are mutually perpendicular for the original form by [Opposites](Opposites.md). This bounds their cross pairing by two, so averaging over \(\langle au\rangle\) gives intersection dimension at least four, forcing a common class vector. Finally the alternating forms \(((a-1)p,q)\) on \(W_u\) then give a five-dimensional space nonsingular off zero. The binary Pfaffian on six coordinates has degree three, impossible by summing its values over the 32 parameters. This proves existence of a nonzero fiber.

### 1.2. The kernel fiber and the point group

Consequently the plus orbit length is \(37+6j,\ 0\le j\le2\). As in [Twelve §4](Twelve.md) this orbit has odd length dividing \(\prod_{i=1}^9(2^i-1)\). Neither 37 nor 43 divides this product, so \(j=2\), giving 49. Both families of the kernel fiber occur.

As in [Grassmann §3](Grassmann.md), \(C_\Gamma(D_v)=D_v\). Here is the common proof, including minus type. A centralizing element fixes \(v\), centralizes \(t\), and acts on \(W\) by an addition at \(v\), so after multiplying by \(D_v\) fixes \(W\) pointwise. Its action on \(Z\oplus U\) commutes with all \(A_b\) and fixes \(\ker(A_v|_Z)=K_v/\langle t\rangle\) pointwise. Choose a norm-one vector perpendicular to \(v\), so its invertible operator interchanges the two halves of \(\ker A_v\). Thus the whole kernel is fixed. The Clifford identity with a dual \(a\) writes every vector as a sum in \(\ker A_v + A_a\ker A_v\), so the whole action is trivial. By Clifford (8) our element lies in \(N\), and then in \(K_v\) by the extraspecial pairing. This proves the asserted faithfulness of \(H\). The group \(L_v/D_v\) is transitive on \(\mathcal A\) since \(\Gamma=L C_\Gamma(t)\) and \(R_s\le L\) allows the adjustment of a conjugator at \(s\).

## 2. The binary tensor product

Suppose plus type. As in Grassmann §1, the members \(s\ne t\) with \(s+t\in\mathcal A\) are exactly the twelve in \(\mathcal A\cap K_v-\{t\}\). Their images modulo \(t\) are the two sets of three nonzero vectors in two complementary planes. Indeed in the monomial basis with \(e_3=v\) the two coefficient choices for the vacuum give the even and odd subsets of the two other positions. The three annihilators of each family are reached by the even changes of pairs through \(v\), which preserve each coefficient copy. Thus the maximal subspaces through \(t\) with every nonzero vector marked are the two three-spaces above the two planes. Call these subspaces stars. Transitivity gives the same picture at each member of \(\mathcal A\).

There are \(49\cdot2/7=14\) stars. Join stars having a nonzero common vector. At each marked vector the two stars intersect in its line alone. This is a regular graph of degree seven without triangles. For a triangle at the two stars through \(t\), the other two intersection vectors would project into the two distinct plane factors and their sum would belong to the third star. It would be a marked vector of \(K_v\) with both plane components nonzero, impossible. The two neighbor sets at an edge are therefore disjoint and exhaust the vertices. Each is independent, so we have the complete bipartite graph on two sets of seven.

We verify that the induced linear structures on each set of seven agree across the other set. Put \(H_0=L_v/D_v\), and let \(H_1\) preserve the two parts in \(H_0\). Its index is at most two, and it is transitive on edges since their number is odd. Now
\[
       |H_0|=49\,|C_L(t)|/(|I_t|\,|D_v|)
                    \ \ge\ 49\cdot20160/35=28224=168^2.               \tag{1}
\]
This uses \(|N|=|D_v|\), \(|I_t|=35\), and \(|\Omega^+_6(2)|=20160\), obtained by counting hyperbolic bases and dividing by two. Each image of \(H_1\) in a symmetric group on one part has order at most 168. The image of the stabilizer of one star in the opposite part is linear on the seven nonzero vectors of that star. It has index one or seven in the full image, since \(H_1\) is transitive on that opposite part. At index one this gives the bound. At index seven its order is prime to seven since \(7!\) has only one factor seven, so it is at most \(168/7=24\), again sufficient.

Consequently either projection kernel has order at least \(168/2=84\). It acts faithfully on the other part and embeds in the linear group on every fixed star of its own part. This group of order 168 has no subgroup of index two by the elementary commutator proof of perfection in dimension three. Thus the whole linear group occurs independently in each factor. It determines the binary additions on the corresponding seven labels uniquely. Indeed the stabilizer of two distinct nonzero vectors fixes among the other labels just their sum, by linear additions on a complementary vector. This proves the required consistency.

Adjoin zero to each label set, yielding binary three-spaces \(A,B\). The intersection vector belonging to a pair of nonzero labels extends by zero to a bilinear map \(A\times B\to D\) by the two consistent addition rules. Thus \(A\otimes B\to D\) is surjective by §1 and is an isomorphism by dimension. It takes the nonzero simple tensors to \(\mathcal A\). Every induced action respects or interchanges the linear label sets. Conversely the two linear groups already occur independently in \(H_0\), proving the plus assertions.

## 3. The projective plane in minus type

Now \(\mathcal A\) has size 21. For \(b\) one of the five singular nonzero parameters in \(J\), denote by \(\mathcal A_b\) the four members of its fiber. We claim the five-element subsets of \(\mathcal A\) containing \(t\) and summing to zero are exactly
\[
                         \{t\}\cup \mathcal A_b .                       \tag{2}
\]
Here is the lift bit calculation, as in [Width28Point §3](Width28Point.md). Choose \(s\in\mathcal A_b\), and let \(B=A_v A_b|_Z\). For \(n\in N\), the difference \(s^{-1}s^n\) is in \(K_v\) over \(B\bar n\) in \(Z\). The orbit and fiber both have size four and \(\dim\operatorname{im}B=2\). Thus it is the unique difference chosen over its image. Relative to any linear section on that image, its central coordinate has polar form
\[
                 (B\bar n,B\bar d)\longmapsto(B\bar n,\bar d)_Z .
\]
Indeed replacing \(n\) by \(nd\) multiplies the two differences with the commutator bit from conjugating the first by \(d\). The pairing displayed is well defined and nonsingular by self-adjointness of \(B\) and \(\ker B=(\operatorname{im}B)^\perp\). It is alternating by the polar identity, using \(n^2\in\langle t\rangle\). On a binary plane the sum of this bit over the four vectors is one by applying polarization at a basis. Therefore the four members of \(\mathcal A_b\) sum to \(t\).

Conversely the five singular parameters in \(J\) have only one dependence, their total sum. In fact each two distinct ones pair to one since a minus four-space has no singular plane, and pairing any dependence with each parameter makes the coefficients identical. Thus four parameters summing to zero either are all equal or occur in two equal pairs. In the latter case the two differences of distinct lifts have nonzero images in \(\operatorname{im}(A_v A_b|_Z)\) and \(\operatorname{im}(A_v A_c|_Z)\) for distinct \(b,c\). These spaces are disjoint since they lie in the kernels of \(A_b,A_c\), which have anticommutator one. This precludes their sum being \(t\), proving (2).

By transitivity the zero-sum sets of five form lines with a unique line on every pair. There are 21 lines and five at each point. Every line meets each of the others in exactly one point, since the five points on it account for \(5\cdot4=20\) other lines with no repetition.

### 3.1. Coordinates and the acting group

On the four other points of each line through \(t\) the elementary group \(\bar N=N/K_v\) of order sixteen acts transitively. Its action kernel has order four. The five such kernels have pairwise trivial intersections. In fact at \(s\in\mathcal A_b\) the centralizer in \(N\) is the preimage of \(\ker(A_v A_b|_Z)\), by the exact orbit size. Modulo \(K_v/\langle t\rangle\) this kernel is identified by \(A_v\) with the kernel of \(A_b\) on \(\ker(A_v|_U)\). For two parameters the kernels have zero intersection by the anticommutator formula. This proves the assertion.

The group \(\bar N\) is regular on the sixteen lines not through \(t\). An element stabilizing one must fix all its intersections with the five lines at \(t\) since it fixes those five lines setwise. The kernel intersection just computed gives trivial stabilizer. In the dual plane take these sixteen lines for affine points, based at a chosen one of them. Their labels are \(\bar N\) under translation. The four affine points incident in the dual plane with a given point of \(\mathcal A-\{t\}\) form a coset of the corresponding order-four kernel, by regularity and the sizes.

Identify two of the kernel planes with the coordinate spaces of \(B_0\oplus B_0\), \(B_0=\mathbf F_2^2\), and the third with the diagonal by identifying the second with the first. The remaining two planes are graphs of invertible maps without fixed nonzero vectors. In \(\mathrm{GL}_2(2)\) these are just the two rotations of order three. Regard them as multiplication by the two nontrivial elements of \(\mathbf F_4^\times\). We have obtained the usual five directions on the affine plane \(\mathbf F_4^2\), with the extra line at infinity. Thus the original plane is the dual projective plane, also the plane of one-dimensional subspaces in \(\mathbf F_4^3\).

Every incidence-preserving permutation of the points is projective semilinear. For a direct verification, compose with a projective linear map so as to fix the three coordinate points and the point \((1,1,1)\). This is possible since the first three are noncollinear and each coordinate of the fourth relative to them is nonzero. In the chart of last coordinate one the remaining map preserves the two axis directions, fixes the origin, \((1,1)\) and the diagonal. It therefore acts separately on the two coordinates by the same permutation of \(\mathbf F_4\) fixing zero and one. This is the identity or squaring. The points at infinity are determined by pairs of affine points, proving the assertion.

The group \(L_v/D_v\) contains the translations on the dual affine plane, from \(N\le L\), and their conjugates at all choices of \(t\). These translations fixing the line at infinity pointwise are the full elementary addition group in this chart. In the dual action they give the additions at one projective point, and after conjugacy at every point. This can also be seen by conjugating the coordinate matrices by the just proved semilinear maps. The elementary additions include all elementary matrices and generate \(\mathrm{SL}_3(4)\) by row reduction, with projective image \(\mathrm{PSL}_3(4)\).

### 3.2. Recovering the module

For a point represented by a column \(a\ne0\) write \(H_a=a\bar a^{\,T}\), with the bar denoting squaring. This does not depend on the representative. These 21 matrices span the binary nine-space of Hermitian matrices. The coordinate points give diagonal entries and the points represented by \(e_i+\lambda e_j\) give all off-diagonal pairs after subtracting the diagonal terms.

On the marked points of \(D\), the invariant alternating three-form \(\tau_v\) is zero on collinear triples and one on noncollinear triples. Indeed its value is constant on each kind of distinct triple under \(\mathrm{PSL}_3(4)\). For a noncollinear triple use the three columns as a basis and rescale one to correct determinant. For a collinear triple use a projective change of basis on its two-space and correct determinant on the complementary line. Sum the form with two fixed distinct arguments over a line not containing either of those points, using the zero-sum property. Exactly one third argument is collinear with the pair, so the collinear value is zero. The other value must be one since the set spans \(D\) and the form has zero radical.

The third polarization of the Hermitian determinant has the very same values. For three rank-one matrices with columns \(a,b,c\) it gives the norm of the determinant of those columns, by factoring the sum as the column matrix times its conjugate transpose and noting that all two-term determinants vanish. Thus any binary relation among the \(H_a\) gives a relation among the corresponding marked vectors of \(D\), by testing against every pair of marked vectors and using the zero radical of \(\tau_v\). We obtain an isomorphism by spanning and equality of dimensions. It realizes all the incidence permutations in \(H\) as the stated semilinear congruences by their action on a spanning set.

## 4. The determinant

In either sign \(f_v\) vanishes on \(\mathcal A\) by the shared-involution condition. It also vanishes on the sum of any two marked vectors. By transitivity take one to be \(t\). The formula [Shared (2)](Shared.md) gives \(f_v(s+t)+f_v(s)=Q_0(b)\) for the parameter \(b\) of the other, and this is zero both at the zero parameter and in the allowed nonzero fibers. All matrices of rank two are such sums. In the binary case use row and column operations, and in the Hermitian case split off orthogonal nonsingular lines after dividing out the radical. A nonzero Hermitian form has a vector of nonzero norm since otherwise trace polarization with all scalar multiples would annihilate every pairing. The only nonzero norm here is one.

All invertible matrices form one orbit under the indicated linear subgroups. This is immediate by multiplication in the binary case. In the Hermitian case any invertible form has an orthonormal basis, and the determinant of a change can be adjusted by any unit phase on a single coordinate. The invariant \(f_v\) cannot be zero everywhere because its third polarization \(\tau_v\) is nonzero. Thus it is one exactly on the invertible matrices. This proves the claimed equality with determinant in both cases.

## 5. Scope

The two projective plane constructions are different. In plus type an intersection of stars gives a pair of binary labels, and equality of the transported additions uses the group-order lower bound. In minus type the recovery of a line uses the central lift bit. For example replacing the four-element fiber by a linear lift could change the sum to zero and would not recover the same incidence structure. The action kernel proof does not require the two vacuum summands to be individually simple in minus type.

The inputs [Sixteen](Sixteen.md), SHA-256 **9D3286450D13335CF527BEEA478F7F0FD4246852BD2939A3F5516B5454E69205**, [Grassmann](Grassmann.md), **4DA3686CF73195F54ACDB8DABBD84A6B90C9A4978B00ECD0689645F5EAC87BE8**, and [Width28Point](Width28Point.md), **98CF54FCA6F2F7185E4231395BC062614E81F2D2BEC916F28010EBFEA4BDF1C5**, supply general calculations explicitly reapplied with the different dimensions. The [width-ten source implication](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L93-L100) requires the simple layer of the *whole* quotient \(\Gamma\) and then an ambient recognition. These conclusions require further work beyond the point stabilizer.
