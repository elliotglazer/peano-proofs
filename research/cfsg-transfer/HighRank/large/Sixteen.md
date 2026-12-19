# The point orbit at width sixteen

Assume a width-sixteen row of [Bridge](Bridge.md). Use \(V,\mathcal O,\Gamma,D_v,X_v\) as there, and a shared involution \(t\) with \(W=W_t=(t-1)V\) of dimension eight spanned by \(I=I_t\). The form \(Q\) with polar form \(\beta\) on \(W\) is the second form of [Shared](Shared.md). Write \(\mathcal T=t^\Gamma,\ F=W^\perp,\ U=F/W,\ Z=N/\langle t\rangle\) and
\[
                 K_v=D_v\cap N,\quad
                 J=v^{\perp_\beta}/\langle v\rangle,\quad v\in I .
\]
Thus \(D_v\) has rank fifteen, \(K_v\) has rank nine, \(\dim U=\dim Z=16\), and the action on \(W\) identifies \(D_v/K_v\) with the six-space \(J\) of the same sign as \(W\). For other members of \(\mathcal T\) use corresponding subscripts.

**Theorem.** The form \(Q\) has plus type. The action on \(Z\oplus U\) consists of two copies of the same parity on \(Z\), and the other parity on \(U\), in the exterior coordinates of [PureSpinors (4)](PureSpinors.md). At each \(v\in I\),
\[
                          |\mathcal T\cap D_v|=651=1+90+35\cdot16 .
                                                                    \tag{1}
\]
The 90 are both lifts over each of the 45 nonzero vectors of \(K_v/\langle t\rangle\) with maximal singular annihilator. The final term consists of a single \(N\)-orbit over each nonzero singular parameter in \(J\). These elements together span \(D_v\). No assumption identifying \(\Gamma\) by its order is made.

## 1. The nonzero fibers

Suppose \(s\in\mathcal T\cap(D_v-N)\) and let \(b\) represent its parameter in \(J\). The rank of \(s-1\) on \(W\) is two with image \(H=\langle v,b\rangle\), and its rank on \(V/F\) is two by duality. By [Clifford (9)](Clifford.md) the action on \(U\) has difference \(A_v A_b\). For \(Q(b)=1\) this has rank eight since \(A_b\) is invertible, impossible since the sum \(2+8+2\) would exceed eight. Thus \(b\) is singular. In this case \(A_v A_b\) has rank four on each of \(U,Z\) by [Movement §5](Movement.md). Equality in the sum of the three ranks gives
\[
             W_s\cap F=(s-1)F,\qquad W_s\cap W=(s-1)W=H .             \tag{2}
\]
Indeed the successive ranks lower bound the dimensions of the three layers of the image. Equality forces equality of these dimensions and then the indicated containments are equalities.

We give the lift argument also used at width 28 in [Width28Point §§2–3](Width28Point.md). If \(s'=s a\) is in this same fiber of conjugates, \(a\in K_v\), take any \(l\in H^{\perp_\beta}\) and choose \(p\) with \((t-1)p=l\). The differences \((s-1)p,(s'-1)p\) lie in \(F\), since \(s,s'\) commute with \(t\) and fix \(l\). By (2) they project in \(U\) into \(\operatorname{im}(A_v A_b|_U)\). Subtracting gives
\[
                          A_l\bar a\in\operatorname{im}(A_v A_b|_U),
                          \qquad \bar a=a\langle t\rangle\in Z .
\]
Here we used \(s'=a s\) and the displacement map of Clifford §3, since \((t-1)sp=l\). Take \(l\) with \(Q(l)=1\), available on the nonsingular quotient of dimension four. Now \(A_l\) is invertible and commutes with \(A_v,A_b\), so \(\bar a\in\operatorname{im}(A_v A_b|_Z)\). This gives at most sixteen possibilities modulo \(\langle t\rangle\).

Two lifts differing by \(t\) cannot both occur. Otherwise compare \(s,st\) at \(p\) as above. Both differences lie in \((s-1)F\) by (2), since \(t\) fixes \(F\) pointwise. Their sum is \(s l=l\). This contradicts \((s-1)F\cap W=H\) for \(l\in H^{\perp_\beta}-H\). Conversely the \(N\)-orbit of \(s\) contains at least sixteen members of the same fiber since its commutators with \(N\) fill \(\operatorname{im}(A_v A_b|_Z)\) modulo \(\langle t\rangle\). Thus it contains exactly sixteen and exhausts the fiber.

The nonzero singular parameters are a single orbit under \(\Omega(J)\), realized by extending to fix a hyperbolic pair through \(v\) and using \(R_v\). Their number is 35 in plus type and 27 in minus type by splitting off hyperbolic pairs and counting zeros. Thus all such fibers occur if one does.

In that event \(\mathcal T\cap D_v\) spans \(D_v\). Its projection spans \(J\), and the differences of the lifts in each fiber, together with \(t\), span in \(K_v/\langle t\rangle\) every image \(A_v A_b Z\) for nonzero singular parameters \(b\). Those parameters span the chosen residual six-space. A norm-one vector \(l\) in that space gives \(A_v A_l Z=\ker(A_v|_Z)\), by \(A_l\) invertible and the two rank-eight maps between the two summands. This kernel is exactly \(K_v/\langle t\rangle\) by Clifford (8).

## 2. The minus sign

By Movement §§2–4, no member of \(\mathcal T\cap N\) other than \(t\) is possible in minus type. Indeed such an element requires a singular annihilator of dimension four. There is another conjugate in \(D_v\) by Movement, so §1 gives
\[
                             |\mathcal T\cap D_v|=433 .
\]
As in [Twelve §4](Twelve.md), \(\mathcal T\cap D_v\) is a \(\Gamma_v\)-orbit and the kernel on \(D_v\) is a 2-group. Thus its odd size divides \(\prod_{i=1}^{15}(2^i-1)\). The only primes in this product are
\[
             3,5,7,11,13,17,23,31,43,73,89,127,151,8191 .
\]
For this test the last entry need not be checked prime, as it comes from \(2^{13}-1\) and is coprime to 433. The last other factors after the list in Twelve are \(2^{12}-1=3^2\cdot5\cdot7\cdot13\), \(2^{14}-1=3\cdot43\cdot127\) and \(2^{15}-1=7\cdot31\cdot151\). Since 433 is coprime to the product, minus type is impossible.

## 3. The case of conjugates only in \(N\)

Now assume plus type. Suppose for some \(v\in I_t\) that \(\mathcal T\cap D_v\subseteq N_t\). This holds throughout \(I_t\), and throughout every conjugate configuration. We first recall exactly what [PureSpinors §§1–3](PureSpinors.md) then gives. For a noncentral conjugate \(s\in\mathcal T\cap N_t\), the annihilator of its image \(z\) in \(Z\) is
\[
                      L_z=\{a\in W:A_a z=0\}=W_t\cap W_s,
\]
a maximal singular four-space for \(Q\). These \(z\)'s correspond bijectively to the maximal singular four-spaces in one family, with both lifts for each. All even changes of hyperbolic pairs occur, and a change in just one pair is forbidden. The set of these images is denoted by \(\Sigma_t\).

Put
\[
           B_t=\sum_{s\in\mathcal T\cap N_t} W_s\le W_t^\perp,\qquad
                         Y_t=B_t/W_t\le U_t .
\]
The space \(Y_t\) is an irreducible eight-space under \(R_t\), by the Clifford matrix units on the odd monomials of [PureSpinors (6)](PureSpinors.md) and the generation of even products in [Socle §1](Socle.md). Also \(B_s=B_t\) for \(s\in\mathcal T\cap N_t\), by PureSpinors (7) applied at its corresponding annihilator. For \(s\ne t\) we have \(W_s\ne W_t\) by their four-dimensional intersection. Thus \(B_t\) has polar radical properly larger than \(W_t\), since both \(W_t,W_s\) are in the radical. The radical of \(Y_t\) is therefore nonzero, hence is all by irreducibility. Its norm is a linear invariant functional and so vanishes. Consequently \(B_t\) is a maximal totally singular sixteen-space in \(V\).

The set
\[
                      P_v=(\mathcal T\cap D_v)\cup\{1\}
\]
is an elementary group of rank five. To verify this choose the coordinates of PureSpinors (4) for an annihilator containing \(v=e_4\), with vacuum \(z\) giving the chosen coefficient. The possible images in \(K_v/\langle t\rangle\) lie among the even monomials on \(z\) with the fourth bit absent, of dimension four. All fifteen nonzero vectors occur. Indeed the number of maximal singular spaces of the given family through \(v\) equals fifteen, since their images in \(J\) are the three-spaces of one family. There are \(35\cdot6/7=30\) maximal singular three-spaces in \(J\), by counting incidences with points and the six maximal planes in the residual plus four-space. A swap of one hyperbolic pair interchanges the families. Every annihilator contributes one image and both lifts in \(K_v\), by [Movement (3)](Movement.md). This proves the assertion and gives \(B_s=B_t\) for every nonidentity \(s\in P_v\).

### 3.1. Commutation determines the space

We claim that for \(s\in\mathcal T\)
\[
                        [s,t]=1\quad\Longleftrightarrow\quad B_s=B_t . \tag{3}
\]
The reverse implication follows since the differences have images in the common totally singular space and kill it. Suppose \(s\) centralizes \(t\). The image of \(C_\Gamma(t)\) on \(W\) is precisely \(\Omega(W,Q)\). It contains that group, and any larger image would include a single hyperbolic swap after a basis choice at some \(z\in\Sigma_t\). This would send \(L_z\) to an annihilator excluded by the one-swap restriction. Here equivariance holds for the whole centralizer since it preserves \(N_t,\mathcal T\) and transports the Clifford operators.

If \(s\) acts nontrivially on \(W\), then \((s-1)W\) has even dimension at least two. It is totally isotropic for \(\beta\), since \(s\) is an involutory isometry. Hence it contains a nonzero \(Q\)-singular vector \(a\), by linearity of \(Q\) on this subspace. The vector lies in \(I_t\) and \(W_s\), so lies in \(I_s\) by [Movement (4)](Movement.md) at \(s\). Therefore \(s\in D_a\) and the assumption of §3 gives \(s\in N_t\), contradicting its action on \(W\). Thus \(s\in K\), the kernel of \(C_\Gamma(t)\) on \(W\).

For \(s\in N_t\) the claim has been proved. Otherwise \(s\) induces a nonidentity on \(U\) by Clifford (8). This action commutes with the action of \(R_t\) since \([K,R_t]\le N_t\). It preserves \(Y_t\) and is the identity on both \(Y_t\) and \(U/Y_t\). Indeed each is an eight-space with the full matrix units of the even Clifford products, as in Socle §1 with \(U\) in place of \(Z\). Only the identity can commute invertibly there. Thus the difference on \(U\) is a nonzero module map \(U/Y_t\to Y_t\), necessarily onto and injective. Its rank eight exhausts the entire difference rank of \(s\) on \(V\). Consequently
\[
                     W_s\cap W_t=0,\qquad W_s+W_t=B_t .
\]
The same argument with \(t,s\) interchanged gives \(W_t+W_s=B_s\), since the case \(t\in N_s\) would give a nonzero intersection. This proves (3).

### 3.2. Different spaces force an odd product

Suppose \(B_s\ne B_t\) and \(st\) has even order \(2j\). The central involution \(h=(st)^j\) in the dihedral group commutes with \(s,t\), and \(sh,th\) are each conjugate to one of \(s,t\) by powers of \(st\). This follows by writing the reflections with exponents of the same parity, which differ by even translations. In particular both belong to \(\mathcal T\). Now \(th\ne t\) and \(B_{th}=B_t\) by (3). If \(W_t\cap W_{th}\ne0\), the calculation in §3.1 shows that the intersection contains a common point \(a\in I_t\cap I_{th}\), since then \(th\in N_t\). Thus \(h\) belongs to \(P_a-\{1\}\), so \(h\in\mathcal T\). Equation (3) applied to \(h\) contradicts \(B_s\ne B_t\).

In the disjoint case, \((h-1)V=B_t\). Indeed the images of \(t-1,th-1\) are disjoint and sum to \(B_t\), and their kernels are the perpendiculars of their images, intersecting in \(B_t\). Each difference kills the other's image. Hence the product difference is their sum, with kernel exactly \(B_t\). Applying the same argument at \(s\) forces \(B_s=B_t\). This proves that \(st\) has odd order.

### 3.3. The alternating-form bound

For \(B_s\ne B_t\) the spaces \(W_s,W_t\) pair nonsingularly for the original form on \(V\). First,
\[
                        W_s\cap W_t^\perp=W_s\cap W_t .                 \tag{4}
\]
Indeed a vector in the left side is fixed by \(s,t\). Average a preimage under \(s-1\) over the cyclic group \(\langle st\rangle\) of odd order. Since \(s\) normalizes that group, the averaged preimage maps to the same vector, and \(s,t\) agree on the averaged preimage. This puts the vector in \(W_t\). The reverse inclusion follows by singularity.

Any common class vector would give a member of \(I_t\cap I_s\), forcing the same space by §3. Suppose instead \(0\ne c\in W_t\cap W_s\) lies outside the class. Then \(Q_t(c)=Q_s(c)=1\). All the class vectors in the respective second-form perpendicular hyperplanes of \(c\) in \(W_t,W_s\) have \(c\in X_a\) by Shared (1). They are pairwise perpendicular by [Opposites (1)](Opposites.md), and span their two hyperplanes by the hyperbolic basis argument of [Twelve §2](Twelve.md). Therefore the original pairing between \(W_t,W_s\) has rank at most two. By (4) the intersection has dimension at least six and must contain a nonzero \(Q_t\)-singular vector, a common class vector. Indeed any binary quadratic space of dimension at least three has a nonzero singular vector. This contradiction proves the pairing assertion.

There must be some \(s\in\mathcal T\) with \(B_s\ne B_t\), by irreducibility of \(\Gamma\) on \(V\). For each \(a\in P_v\) take the bilinear form on \(W_s\)
\[
                          (p,q)\ \longmapsto\ ((a-1)p,q).
\]
It is alternating by the involution formula and total singularity of its difference space. It depends linearly on \(a\) in the elementary group \(P_v\), since all differences have image in \(B_t\) and kill \(B_t\). Every nonidentity \(a\) gives a nonsingular form by the preceding pairing assertion, applied at \(a,s\). Indeed \(a-1\) maps \(W_s\) bijectively onto \(W_a\) since its kernel is \(W_a^\perp\).

This is impossible for a five-dimensional parameter space of alternating forms on eight coordinates. In characteristic two the determinant of an alternating matrix is the square of the sum of the products for perfect matchings. In the permutation expansion cancel each term with that for the inverse permutation unless the permutation is a fixed-point-free involution, since the diagonal entries are zero. Each surviving term is the square of the product for its matching. Thus the function detecting nonsingularity here is a polynomial of degree at most four in the five parameters, evaluated on binary values. Every monomial has even weight on the 32 inputs since one variable is missing. The required function has weight 31. This contradiction disposes of §3.

## 4. Counting the remaining possibilities

There is now a conjugate outside \(N\), so §1 applies in plus type. Over the zero parameter the possible conjugates other than \(t\) come in pairs over vectors \(z\in\ker(A_v|_Z)\) with \(L_z\) a maximal singular four-space through \(v\), by Movement (2)–(3). In the exterior model the two-dimensional vacuum space splits between \(Z,U\) with dimensions \(a,2-a\). For one family of maximal singular four-spaces the common annihilator on \(Z\) has dimension \(a\), and for the other it has dimension \(2-a\), since one hyperbolic swap switches the parity of the monomials. The even subgroup fixing \(v\) acts transitively on each family through \(v\), by completing bases of two maximal singular spaces adapted to their intersection and swapping the even number of differing positions as in PureSpinors §2. Thus the number of contributing images is a multiple of fifteen and at most
\[
                        15\bigl((2^a-1)+(2^{2-a}-1)\bigr)\le45 .
\]
Both lifts over a contributing image occur by extraspecial conjugacy. Hence
\[
           n=|\mathcal T\cap D_v|=561+30j,\qquad 0\le j\le3.           \tag{5}
\]
As in §2 this divides the odd part of \(|\mathrm{GL}_{15}(2)|\). The value \(591=3\cdot197\) is excluded immediately. To treat the other two unwanted sizes use the invariant alternating trilinear form \(\tau=\tau_v\) on \(D_v\), with zero radical by [Shears](Shears.md). Each \(p\in\mathcal T\cap D_v\) has contraction \(\tau(p,-,-)\) of rank six by [Tensor (3)](Tensor.md).

If \(n=561\), there is an element of order 17 in \(\Gamma_v\), acting nontrivially on \(D_v\) by the 2-kernel argument. Here \(D_v\) has one irreducible moving eight-space \(B\) and a fixed seven-space. As in Twelve §5 no three distinct eigenindices on \(B\) sum to zero modulo 17. Hence \(\tau(B,B,B)=0\), and the restriction of \(\tau(p,-,-)\) to \(B\) is invariant under this element for every \(p\). Such an invariant alternating form is zero or has rank eight by irreducibility. Thus \(\tau(p,B,B)=0\) for all \(p\in\mathcal T\cap D_v\), and for all \(p\in D_v\) by the spanning assertion of §1. This forces \(B\) into the radical of \(\tau\), since the terms with exactly one moving argument also vanish by invariance.

If \(n=621=27\cdot23\), an element of order 23 acts with one moving eleven-space and fixed four-space, since the order of two modulo 23 is eleven. No nontrivial weight on the moving space has its inverse there, because the multiplicative subgroup generated by two has odd order. Therefore \(\tau\) has no mixed terms between the two spaces. An alternating trilinear form on a four-space has a nontrivial radical, by choosing a triple with value one when the form is nonzero and correcting the fourth basis vector by a combination of that triple to cancel its three pairings. This gives a nontrivial radical for \(\tau\), again a contradiction.

This proves \(n=651\), which forces \(j=3\) and \(a=0\) or \(2\). Thus both copies on \(Z\) have the same parity, and every possible nonzero image with maximal annihilator contributes both lifts. Together with §1 this gives all assertions.

## 5. Checks and remaining recognition

In §3 the image \(B_t\) is proved totally singular before using it to test commutation. The original and second forms have separate roles in (4). Odd order of \(st\) alone need not give nonsingular pairing on the difference spaces, since a common summand on which \(s=t\) could be present. The additional use of Opposites excludes just that obstruction. The determinant argument concerns five binary variables. No size estimate on a field-independent polynomial zero locus is used. In §4 the order-17 argument uses generation of the whole parameter space by the marked orbit, proved from the exterior fibers. Orbit size by itself is insufficient there.

Principal inputs are [Opposites](Opposites.md), SHA-256 **20D3A13D8146C4742283C7C11F1AABD79500E000F069178D387352A88DBD8D2A**, [Twelve](Twelve.md), **2F487CABCAF68AD69B9519544A938E3A277424239FADFBABE857D1019498F5EC**, [PureSpinors](PureSpinors.md), **C7484B3AD9E8FD79D4AAAB6A32807C5A5D5D524A7EC8B8A48770F6D6576BBE82**, and [Socle](Socle.md), **B8ADD02F12C845A1A3C67353DB7ABFE19532AC3180656E17C133F76410CB43A3**. The conclusion concerns the point orbit and Clifford multiplicities. The [width-sixteen source target](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L101-L116) still calls for simplicity of \(\Gamma\), the full \(S_3\) acting on the two multiplicities, and ambient recognition from that configuration.
