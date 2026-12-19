# The opposite chart and the half-spin group at width sixteen

Use the conclusions of [Grassmann](Grassmann.md) at width sixteen, with \(D_v=D=\bigwedge^2 A\) for a binary six-space \(A\), \(E=X_v/\langle v\rangle=D^*\), and \(\Gamma_v/D=\mathrm{GL}(A)\). The cubic is the Pfaffian and the marked elements \(t\in\mathcal A\) are the bivectors of rank two. Write \(V\) for the original 32-space of class vectors and their linear combinations.

**Theorem.** The group \(\Gamma\) is \(\Omega^+_{12}(2)\) in its binary half-spin action. The class vectors are the 75,735 pure spinors in one family, identified below by their six-dimensional annihilators. Their stabilizer acts on the other class vectors in three orbits, according to annihilator intersection dimension \(0,2,4\). The group \(D_v\) acts regularly on the 32,768 class vectors pairing to one with \(v\).

## 1. Tangent residues

Identify \(E=\bigwedge^2 A^*=\bigwedge^4 A\) by the binary volume. As in [TenOrbit](TenOrbit.md), the class residues in \(E\) are precisely the rank-two forms, with both lifts above each. Here are the details.

The contraction at \(t\) of the cubic polarization is multiplication \(c\mapsto t\wedge c\) into \(\bigwedge^4 A\), by Grassmann §5. At ranks \(2,4,6\) it has ranks \(6,10,14\). Take the sums of the first one, two or three disjoint coordinate pairs as representatives, by alternating reduction. At rank two only the four complementary indices can occur in \(c\), giving six products. At rank four split off the active four-space. Its internal pairs have image dimension one, the external pair contributes one, and the mixed pairs give eight independent products since multiplication by the two-pair sum identifies the four-space with its third exterior power. At rank six the twelve mixed pairs using two different blocks are sent to themselves multiplied by the remaining block. On the three individual pairs the kernel is the line of their sum, giving the last rank.

At \(t=e_1e_2\), the space \((W_t\cap X_v)/\langle v\rangle\) is the image of this contraction by [Tensor (2)](Tensor.md), precisely the alternating forms supported on the last four indices. The nonzero class residues there number 35, by the plus six-space of the second form and [Movement (4)](Movement.md). In the four-index block 35 forms have rank two, counted by unordered binary planes, and 28 have rank four. Each rank is transitive on the full \(E\), so all rank-two residues occur and rank four does not.

If a full-rank residue \(a\in E\) has a class lift \(z\), then \(D_v\cap D_z\) is contained in the annihilator of \(a\) in \(D\) and invariant under the symplectic stabilizer of \(a\), by lifting that stabilizer and adjusting to fix \(z\) by \(D_v\). If nonzero this intersection contains a rank-two vector. Indeed for \(c\) in it, the difference under the transvection at a nonzero \(p\in A\) is
\[
                         p\wedge c(a(p,-)),
\]
where \(c\) is viewed as a map \(A^*\to A\). A nonzero such difference has rank two. If every difference is zero, the composite \(p\mapsto c(a(p,-))\) preserves every line, so is scalar by sums. The inverse symplectic bivector evaluates to one on \(a\) since its three hyperbolic pairs each contribute one. Thus the scalar must be zero. This proves the assertion. But a shared rank-two vector would give \(z\in W_{t'}\) for some marked \(t'\), impossible by the preceding four-index calculation conjugated to \(t'\). Hence \(D_v\cap D_z=1\) and \(X_v=X_z\) by [Lift (1)](Lift.md). Adding to \(z\) a class lift of one of the three pairs in a symplectic basis of \(a\) now gives a class vector with residue of rank four by the addition action at \(z\), a contradiction.

There are \(63\cdot62/6=651\) rank-two residues, each with both lifts by \(D_v\). Thus \(n_0=|\mathcal O\cap X_v|=1303\).

## 2. All the fibers

Map \(p\in v^\perp\) to \((p,-)|_E\in D_v\). The number of class vectors over each nonzero parameter depends only on its rank. The relevant counts are

| Rank | Parameters \(h_i\) | With entry \(12\) one, \(j_i\) | Class points per fiber \(N_i\) |
|---|---:|---:|---:|
| 2 | 651 | 256 | \(64a\) |
| 4 | 18228 | 8960 | \(1024b\) |
| 6 | 13888 | 7168 | \(32768c\) |

The second row total is \(651\cdot28\) by choosing the radical and a nonsingular form on the quotient. To fix the \(12\) entry to one, split off that hyperbolic pair with 256 independent choices for the cross entries, then use the four-index counts. The last column follows from the contraction ranks of §1, since the differences modulo \(v\) under the point group give precisely the contraction images. At rank six the parameter itself is the only possible nonzero stabilizing element and adds \(v\) to every singular member by the norm calculation of TenOrbit §2, as the Pfaffian is one.

Each nonzero fiber has \(2^{15}\) singular vectors, by norm toggling. At a marked parameter \(t\), exactly 128 members of \(W_t\) lie in that fiber and 64 are class vectors. Indeed they are the vectors with second pairing one with \(v\), by the dual difference and the hyperplane \(W_t\cap X_v\). Addition of \(v\) toggles the second norm. Thus
\[
               1\le a\le511,\qquad 0\le b\le32,\qquad c\in\{0,1\}.
\]
Writing \(n=|\mathcal O|\), \(B\) for the number dual to \(v\), \(r=n-2B\), the sum-of-squares and two-lift formulas of TenOrbit §3 give
\[
 \begin{aligned}
             |r|&\le 65536,\\
              r&=1303+8896a+315392b-14680064c,\\
              n&=1303+74432a+36148\cdot1024b+28224\cdot32768c .
 \end{aligned}
\]
Indeed summing the squared character sum over the 32-space gives \(2^{32}n\), while the \(n\) class arguments alone contribute \(n r^2\). Averaging the transform over the class lifts of the residue evaluating entry \(12\) gives \(r=n_0+\sum (h_i-2j_i)N_i\), and \(n\) uses the plus signs. Also \(651 n=135|\mathcal T|\) by counting incidence, so \(45\mid n\).

If \(c=1\), the bound on \(r\) forces \(b=32,\ a=509,510,511\). Even \(a=508,b=32\) gives \(-67049\), and \(a=511,b=31\) gives less. The formula for \(n\) at \(b=32,c=1\) gives \(n\equiv43+2a+41\bmod45\), forcing \(a\equiv3\bmod45\), impossible. For \(c=0\) we get \(b=0,\ 1\le a\le7\). Now \(n\equiv43+2a\bmod45\) gives \(a=1\). Consequently \(n=75735,\ B=32768\). Regularity follows by Tensor §2, and the only nonzero occupied parameters are of rank two.

## 3. The two chart formulas

Choose dual class vectors \(v,u\), giving the complementary spaces of [Opposites](Opposites.md). As in TenLayer §1 put
\[
      E=X_v\cap u^\perp,\quad D=X_u\cap v^\perp,\qquad
      V=\langle u\rangle\oplus D\oplus E\oplus\langle v\rangle .
\]
Use the natural pairing to identify \(D=D_v\), and \(E=D_u\). For a bivector \(t\) put \(t^\#\in\bigwedge^4 A\) equal to its four-index Pfaffians. Equivalently on a sum of independent disjoint pairs it is the sum of the two-pair products. The latter formula follows from the coordinate definition, since polarization gives \(t\wedge s\) and all decomposable pairs have zero four-minors. The same argument proves equivariance.

Write \(h_t\) for the element of \(D_v\) with parameter \(t\). Then
\[
                         h_t u=u+t+t^\#+\operatorname{Pf}(t)v.          \tag{1}
\]
Indeed the correction to \(t\) in \(E\) has polarization \(t\wedge s\) by Tensor (2). The pair stabilizer induces all of \(\mathrm{GL}(A)\) by §2. At \(t=e_1e_2\) the stabilizer fixes no nonzero alternating form in \(E\). To see this add arbitrary multiples of either first vector to any one remaining basis vector. Testing against the unaltered first two vectors and the other remaining vectors puts the whole first plane in the radical. On the remaining four-space no alternating form is invariant under the full linear group, by elementary additions on three distinct indices. Thus the correction vanishes on rank-two bivectors, and its difference from \(t^\#\) is linear and zero on a spanning set. This proves (1).

For rank-two \(t\), \(u+t\) is a class vector and lies in \(X_u\). The additions there show \(t\) is a class vector. There are 651 such vectors, so these are exactly the class residues in the chart at \(u\). The rank of a nonzero alternating form \(s\) on \(A\) is recovered by the number of rank-two \(t\)'s on which it is one. For rank \(j\) this is
\[
                   (64-2^{6-j})\cdot32/6=256,320,336
\]
respectively, by counting ordered pairs evaluating to one and dividing by six. Thus the opposite cubic is the Pfaffian on \(\bigwedge^2 A^*\) in our dual coordinates, since the rank comparison preserves exactly its nonzero set. Its polarization and the native fixed-vector calculation at \(u\) prove the reverse formula in (1) with \(u,v\) interchanged and the dual operations on \(A^*\).

## 4. Recognition of the half-spin action

Identify the four summands of \(V\) with exterior degrees \(0,2,4,6\) of \(A\), taking \(u=1,\ v=\mathrm{vol}\). On the full exterior space, let \(c(a)\) be exterior multiplication and \(c(f)\) contraction, for \(a\in A,\ f\in A^*\). They give the Clifford operators for the hyperbolic space
\[
                    N=A\oplus A^*,\qquad Q(a,f)=f(a)
\]
as in [SpinModels §1](SpinModels.md). On the even space the degree-two parameter \(e_i e_j\) acts by \(1+c(e_i)c(e_j)\). This follows at \(u\) from (1). On \(D\) the difference in \(E\) is exterior multiplication by \(e_i e_j\) and the volume term is zero since \((e_i e_j)^\#=0\), by Tensor (2). On \(E\) the formula is the evaluation pairing. Thus all the coordinates agree. The dual generators at \(u\) are \(1+c(f_i)c(f_j)\), since complementary indices implement the dual coordinates and turn multiplication into contraction.

On the full exterior space these two sets of generators act by conjugation on the Clifford span as the plane shears \(s(e_i,e_j),s(f_i,f_j)\) in \(N\). Their commutators give \(s(e_i,f_j)\) for \(i\ne j\), using a third index \(k\) in the commutator of \(s(e_i,e_k),s(f_k,f_j)\). These mixed shears supply the elementary linear transformations of \(A\) with dual action on \(A^*\). The elimination and plane-shear arguments in [SpinModels §§3–4](SpinModels.md) give the whole \(\Omega(N)\), with trivial kernel on the full exterior space by the insertion and deletion projections.

Restriction to the even space is still faithful. For each nonzero singular \(a\) of \(N\) the kernel on the even space of \(c(a)\) determines the line of \(a\). At \(e_1\) this kernel consists of the even monomials containing 1 and their sums. The only operators \(c(p)\) annihilating all of them have \(p\in\langle e_1\rangle\), as testing the products \(e_1e_j\) for \(j\ne1\) kills all contraction coordinates and all other insertion coordinates. Transport by transitivity gives the assertion. A matrix acting trivially on the even space thus fixes every singular vector of \(N\), and these span. We have proved that \(\langle D_v,D_u\rangle\) is precisely the indicated half-spin copy of \(\Omega(N)\).

## 5. Orbit and stabilizers

The annihilator of \(v\) under \(c\) is the full six-space \(A\). Its stabilizer in \(O(N)\) consists of the block linear group on \(A\) with inverse transpose and the alternating upper shears, by direct preservation of \(Q\). All belong to \(\Omega(N)\) by §4. For any maximal totally singular space \(J\), first put \(J\cap A\) into coordinate position, of dimension \(d\). Its projection on \(A^*\) is the annihilator of the intersection. On this projection the graph modulo \(J\cap A\) is alternating by the norm equation, so it can be removed by an upper shear. Interchanging \(6-d\) individual coordinate pairs then gives \(A\). Each interchange is a symmetry at \(e_i+f_i\), hence the family of \(A\) is exactly that with \(d\) even. Its size, in order \(d=0,2,4,6\), is
\[
                32768+651\cdot64+651\cdot2+1=75735 .
\]
Indeed the number of alternating graphs is \(2^{\binom{6-d}2}\) and at \(d=2,4\) the intersection has 651 choices.

The orbit under \(\langle D_v,D_u\rangle\) therefore has at least this many vectors, since different annihilators give different vectors. It is contained in \(\mathcal O\), so it is all of it and gives one vector per space. Alternatively the common kernel of the six insertions at \(A\) itself is the volume line, explaining the pure spinor description. Consequently the generated group contains all \(D_p\) by transitivity and is normal in \(\Gamma\). By simplicity of \(\Gamma\) in Grassmann it is \(\Gamma\). The stabilizer orbits asserted in the theorem follow from the graph reduction just used. In particular at the coordinate representatives the spinors are the exterior monomials on the \(d\) retained insertion positions. Thus \(d=0\) corresponds to original pairing one, and \(d\ge4\) corresponds to membership in \(X_v\).

## 6. Checks and dependencies

The Pfaffian adjoint here is defined by its four-index coefficients. An ordinary square \(t\wedge t\) would vanish in characteristic two. The scalar argument of §1 uses three hyperbolic pairs, since in even symplectic rank the inverse form might belong to the trace-zero hyperplane. Section 5 uses the parity of pair interchanges only after proving that the whole stabilizer lies in the even group.

Inputs are [Grassmann](Grassmann.md), SHA-256 **4DA3686CF73195F54ACDB8DABBD84A6B90C9A4978B00ECD0689645F5EAC87BE8**, [SpinModels](SpinModels.md), **491CE9EE4E8F06CD261A9E4EB3D0D1E14844A5FD960BAFD2D5C0AD2BA22A3568**, and the coordinate arguments of [TenOrbit](TenOrbit.md) and [TenLayer](TenLayer.md) explicitly recalculated above. The result supplies an action and the full local quotient. It does not yet identify the ambient group.
