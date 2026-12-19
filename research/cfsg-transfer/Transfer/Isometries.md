# Integral character lattices, packet extensions and coherence

This paper gives transfer results in \(I\Sigma_1\) for finite character arguments. The input is a finite table or bounded list of tables, with the ordinary character operations of [Characters](Characters.md) CT-01–CT-06. The conclusions concern integral virtual characters, linear and support conditions, induction, Dade maps and the extension of an isometry from degree zero. All arithmetic is exact. The signed-unit argument in §5 proves existence for a substantial class of families. Sections 7–9 distinguish what transfers uniformly from the additional mathematics in a particular application.

## 1. IT-01. Coordinates and scalar comparisons

Take a common cyclotomic field \(F\) whose conductor is a multiple of the orders of the groups in the calculation. For a single ambient table and its sections one may use \(4|G|\). For an input list use four times the product of the orders. Use the rational power basis and the bar sending the primitive root to its inverse. The irreducible list of \(X\) identifies the additive group of virtual characters with \(\mathbb Z^{r_X}\), \(r_X=|\operatorname{Irr}(X)|\). With the inner product linear in the first variable,
\[
  \left[\sum_i a_i\chi_i,\sum_i b_i\chi_i\right]_X
          =\sum_i a_i b_i\qquad(a_i,b_i\in\mathbb Z).
\]
Thus integral means integer coordinates in this basis. Being an actual character adds nonnegativity. Signed irreducibles are exactly the integral vectors of squared norm one. Duality and power changes permute coordinates. Degree is the dot product with the column of irreducible degrees.

For a class function given by \(F\)-values, the coordinates are its \(F\)-valued inner products with the irreducibles. The test for integrality is membership of **each coordinate** in the rational integers. Only after that test can the integer dot product above be used. For inequalities involving partial sums of squared values, take the rational average over all primitive substitutions of \(v\bar v\). This is positive for \(v\ne0\) by the cyclotomic trace form, fixes rational values, and preserves the nonnegative contribution of every retained summand. It need not recover coefficients of arbitrary class functions.

Restriction, induction, inflation and transport by a specified group isomorphism are integer matrices in these coordinates. For instance the matrix for \(\operatorname{Ind}_L^G\) has entry \([\lambda,\chi|_L]_L\) at row \(\chi\), column \(\lambda\), by reciprocity. Multiplication of characters uses the ordinary integer multiplication table and is bilinear. Conditions specified by vanishing, equality, degree, prescribed mean, prescribed projection onto a set of irreducibles, or compatibility with a specified linear operation reduce to integer linear conditions on virtual coordinates. For a condition given using \(F\), expand each value in the rational basis and clear denominators. With a bar or a specified power automorphism, insert its rational matrix before clearing. Each given support is a subset of the finite group table. No enumeration of complex scalars is needed.

A complex-linear map on the span of a specified list of virtual characters with specified virtual images exists exactly when the corresponding map on their integral span respects all relations. Indeed a basis of the rational relation space comes from minors of the integer coordinate matrix. Clearing denominators gives integral relations, and the same minors give a basis after any characteristic-zero field extension. An inner-product identity on all linear combinations follows from the Gram identity on generators by sesquilinearity. This passage covers the span of the given list. For a larger domain one must prove that the list spans it or supply the additional images. For example, a Dade map on all functions supported on a union of classes has the explicit indicator-function formula of §6.

## 2. IT-02. Finite bases for all relations and constrained sublattices

Let \(A\) be an integer \(m\)-by-\(n\) matrix with entries of absolute value at most \(H\ge1\). There is a bounded construction of a basis of \(\ker_{\mathbb Z} A\) and a membership test for a prescribed right hand side \(A x=b\). In particular the test covers the image lattice itself, which can have nontrivial index in its saturation.

Choose a largest nonzero minor of size \(r\), meaning largest by dimension. If \(r=0\), the matrix is zero. Otherwise permute rows and columns to put its block \(D\) first and let \(\Delta=|\det D|\). The remaining columns in its first \(r\) rows form \(B\). Write \(x=(z,y)\) with \(r\) pivot coordinates. Rational consistency is tested by the rank of the augmented matrix. When consistent, all solutions of the first \(r\) equations solve the full system, since the chosen rows span the augmented row space. They have the form
\[
 \Delta z=c+P y,\qquad
 c=\operatorname{sgn}(\det D)\operatorname{adj}(D)b_{\rm first},
 \qquad P=-\operatorname{sgn}(\det D)\operatorname{adj}(D)B.
\]
For integral solvability it suffices to try \(0\le y_i<\Delta\) and require divisibility in every pivot coordinate. This includes the empty list if \(r=n\).

In the homogeneous case the projection to \(y\) identifies the kernel with
\[
       S=\{y\in\mathbb Z^{n-r}: P y=0\bmod\Delta\}.
\]
This contains \(\Delta\mathbb Z^{n-r}\). Construct a triangular basis \(v_i\) by choosing a member with first \(i-1\) coordinates zero, least positive \(i\)-th coordinate, and all later entries reduced to \([0,\Delta-1]\). These choices exist within the displayed box enlarged to allow \(v_{i,i}=\Delta\), since adding multiples of \(\Delta\) to later entries preserves membership. Euclidean division by the successive positive diagonal entries reduces every \(y\in S\) to zero. A positive remainder would violate minimality after reducing its later entries. Triangularity gives independence. Lift each \(v_i\) by \(z=P v_i/\Delta\). Since the entries of \(P\) and \(\Delta\) are bounded by \(r!H^r\), entries in the lifted basis are bounded by \((n+1)r!H^r\). In particular unlike a merely rational kernel, this basis tests primitive relations even when clearing an arbitrary linear basis would leave a proper sublattice.

For generators given by the columns of \(C\), this construction first gives the relations \(\ker C\). If a homogeneous test on the image is \(A f=0\), a basis of \(\ker AC\) maps under \(C\) to a generating list of **all** such elements of the image. Repetitions and zeros in this list cause no problem. Both the subgroup generated by specified virtual characters and the subgroup consisting of all integral solutions of a condition are therefore available. They should be distinguished. For instance the lattice generated by twice one irreducible omits the irreducible, though their rational spans coincide.

## 3. IT-03. Integral isometry and coherence test

Let \(C\) be the coordinate matrix of a list of source virtual characters and \(\Lambda=\operatorname{im}_{\mathbb Z} C\). Let \(D\le\Lambda\) be given by linear conditions as in §2, and let \(T\) be a specified additive map on \(D\) given by a finite linear formula, for instance the packet extension of §6. Choose a matrix \(Z\) of lifts of generators of \(D\), so \(D=\operatorname{im} C Z\). Let \(T(CZ)\) denote the matrix of the corresponding images. If a column has a nonintegral coordinate, an extension into the virtual lattice is impossible.

**Theorem.** There is an additive isometry \(\nu:\Lambda\to\mathbb Z^s\) agreeing with \(T\) on \(D\) if and only if there is an integer matrix \(Y\) with
\[
          Y^{\mathsf t}Y=C^{\mathsf t} C,\qquad YZ=T(CZ).
 \tag{1}
\]
Each matrix yields exactly one such map by \(C v\mapsto Y v\). If the target must belong to a prescribed sublattice, apply the image test of §2 to each column of \(Y\). Equivariance on a specified stable lattice or additional equalities and inequalities on a finite input list may be imposed by testing those same identities.

*Proof.* Necessity follows by taking images of the given generators. If \(Cv=0\) then \(Yv\) has squared norm \(v^{\mathsf t}C^{\mathsf t}C v=0\), hence is zero. This proves well-definedness. The first identity gives preservation of all pairings and the second gives the required restriction. If \(c_j\) is the \(j\)-th column of \(C\), every entry of column \(j\) of \(Y\) has square at most \(c_j^{\mathsf t}c_j\). This proves the bounded quantifier replacement in both directions, including empty and dependent generator lists. \(\square\)

Taking degree zero for \(D\) gives the usual coherence condition. For a sharper description, suppose degree on \(\Lambda\) has image \(d\mathbb Z\) with \(d>0\). Choose \(w\in\Lambda\) of degree \(d\) by the Euclidean algorithm on generator degrees and let \(f_i\) generate \(D\). Thus \(\Lambda=D\oplus\mathbb Z w\). First check that \(T\) is an integral isometry on \(D\) by its prescribed images. An extension exists precisely when there is an integral vector \(y\) with
\[
            [y,T f_i]=[w,f_i]\ \text{for every }i,
        \qquad \|y\|^2=\|w\|^2.                                      \tag{2}
\]
The extension sends \(w\) to \(y\). To test (2) one may keep only a maximal rationally independent sublist of the \(f_i\), since \(T\) is already an isometry on \(D\). If its Gram matrix is \(B\) and \(a_i=[w,f_i]\), the projection of \(y\) onto the span of their images has coefficients \(B^{-1}a\). The squared norm still to be accounted for is \(\|w\|^2-a^{\mathsf t}B^{-1}a\). These statements follow by the normal equations for orthogonal projection. Integral solvability of the final condition remains a separate question. When \(\|w\|^2=1\), (2) is just a test of the \(2s\) signed unit vectors. If degree vanishes identically the extension question is simply the given map on the whole domain.

## 4. IT-04. Induction from a normal subgroup

Let \(K\triangleleft M\), \(e=[M:K]\). Choose one element \(\theta_i\) in each of any specified collection of \(M\)-orbits in \(\operatorname{Irr}(K)\) and put
\[
 u_i=\operatorname{Ind}_K^M\theta_i,\quad d_i=\theta_i(1),\quad
 s_i=|\operatorname{Stab}_{M/K}(\theta_i)|.
\]
Then \(u_i(1)=e d_i\) and
\[
                         [u_i,u_j]=[i=j]\,s_i.                     \tag{3}
\]
Indeed restriction of \(u_i\) to \(K\) sums the \(M/K\)-translates with multiplicity, and reciprocity proves (3). Thus these are independent integral generators even when some are reducible. Repeated inductions from the same orbit are redundant. Each \(u_i\) vanishes off \(K\), so degree-zero combinations are supported on \(K^\#\). Here and below \(X^\#=X\setminus\{1\}\).

Suppose some \(\theta_0\) is linear with \(s_0=1\). The integral degree-zero basis is \(u_i-d_i u_0\) for \(i\ne0\). If \(T\) on this basis is an integral isometry, write \(t_i=T(u_i-d_i u_0)\). Equations (2) and (3) show that coherence is equivalent to finding one signed irreducible \(y\) in the target with
\[
                         [y,t_i]=-d_i\qquad(i\ne0).                \tag{4}
\]
For each solution the unique extension with that pivot is
\(\nu u_0=y,\ \nu u_i=t_i+d_i y\).
There is no assumption here that the higher-degree indices are free, that a chosen \(y\) is real, or that the map commutes with duality. Each extra property requires its own check. For an induced family with no such pivot, (1) and (2) still apply.

When all nonprincipal irreducibles of \(K\) are included, another useful identity follows without any choice on the individual free orbits. Put \(h=|K|>1\) and
\[
 R=\operatorname{Ind}_K^M(\operatorname{reg}_K-1_K)
    =\operatorname{reg}_M-\operatorname{Ind}_K^M 1_K .
\]
Its first description places it in the lattice. It has degree \(e(h-1)\), value \(-e\) on \(K^\#\), value zero outside \(K\), and squared norm \(e(h-1)\). If \(T\) sends all degree-zero elements to functions supported in \(\Delta\), then off \(\Delta\) we have \(\nu R=(h-1)y\). Consequently on any subset \(S\) of that complement where the rational mean square of the values of \(y\) is at least one pointwise,
\[
                           |S|/|G|\le e/(h-1).                      \tag{5}
\]
The lower bound on the values of \(y\) is an explicit input. A large support of possible values alone does not imply it.

## 5. IT-05. A sufficient condition for existence and its sharp boundary

Here is an extension theorem that does not require searching for the image of the pivot. The conclusion uses only isometry, integer coefficients and the action of the bar. In particular it applies to a Dade map whenever the indicated domain is supported in its defining set.

**Theorem.** Suppose the integral source lattice has an orthonormal basis \(u_i\) with positive degrees \(e d_i\), \(d_i\in\mathbb Z_{>0}\). Suppose there is a fixed-point-free involution \(i\mapsto i^*\) with \(\bar u_i=u_{i^*}\), and \(T\) is an integral isometry of the degree-zero lattice into an ordinary virtual character lattice that commutes with the bar. Write \(m=\#\{i:d_i=1\}\). If \(m\ge4\) and
\[
                L_d=\sum_{d_i<d}d_i^2>2d
                \quad\text{for each occurring }d>1,                \tag{6}
\]
then \(T\) extends uniquely to an integral isometry on the entire lattice. The extension commutes with the bar. When the family consists only of two degree-unit indices interchanged by the involution, exactly two extensions exist.

*Proof.* For each dual pair the vector \(T(u_i-u_{i^*})\) has squared norm two and changes sign under the bar. It therefore consists of opposite signed units on a single dual pair of distinct irreducibles. Distinct unordered input pairs use disjoint output pairs by orthogonality. Call the corresponding two coordinates the pair of \(i\).

First take all \(d_i=1\) indices. If \(i,j\) belong to different pairs, \(T(u_i-u_j)\) has squared norm two and inner products \(1,-1\) with the pair differences of \(i,j\), respectively. It has one signed unit on each of those pairs and no other entries. Its contribution on the pair of \(i\) is independent of the other index \(j\). Indeed replacing \(j\) by \(k\) from outside the pair of \(i\) changes the vector by \(T(u_k-u_j)\), supported away from that pair, also when \(k=j^*\). Call that common signed unit \(v_i\). Subtracting the formulas at \(i\) and \(i^*\), with the same auxiliary \(j\), gives
\(v_i-v_{i^*}=T(u_i-u_{i^*})\). The two units are distinct and dual. Thus \(T(u_i-u_j)=v_i-v_j\) for every pair of degree-unit indices. These choices are forced in any integral isometry extension. Indeed an extension sends each basis element to a signed unit and the specified pair difference forces both units to belong to its pair. If \(m=2\) and there are no other indices, the two possible ordered differences of units, using an irreducible and its dual or the negatives in reverse order, give exactly the two extensions.

Fix a degree-unit index \(0\). At an index \(i\) with \(d_i=d>1\), the only possible image is
\[
                    v_i=T(u_i-d u_0)+d v_0 .
\]
Suppose images of all smaller-degree indices have already been proved orthonormal. Put \(a=[v_i,v_0]\in\mathbb Z\). Expanding norms and pairing the image of the difference with \(v_j-d_j v_0\) gives
\[
              \|v_i\|^2=1+2da,\qquad [v_i,v_j]=d_j a
                     \quad(d_j<d).                                \tag{7}
\]
The second equality uses orthogonality of \(v_0,v_j\) when \(j\ne0\), and holds by definition for \(j=0\). Nonnegativity forces \(a\ge0\). On its own pair \(v_i\) costs at least one, since its pairing with \(T(u_i-u_{i^*})\) is 1. The already assigned units use other pairs. Thus
\[
                         1+2da\ge1+L_d a^2.
\]
By (6) we get \(a=0\). It follows that \(v_i\) is a signed unit on its own pair. Images at equal degree are orthogonal for different pairs. The formula for \(v_i\) and \(T(u_0-u_{0^*})=v_0-v_{0^*}\) give \(v_{i^*}=\bar v_i\). This completes the induction, and the degree-zero basis with pivot \(u_0\) proves agreement on the entire required domain. \(\square\)

**Corollary for Frobenius actions.** Suppose \(K\) is a nontrivial nilpotent group of odd order, normal in \(M\), \(e=[M:K]\) is odd, and \(M\) is a split extension with complement acting freely on \(K^\#\). If
\[
                             |K:K'|>4e^2,                          \tag{8}
\]
every integral isometry commuting with the bar on the degree-zero part of the family induced from all nonprincipal irreducibles of \(K\) extends uniquely. In particular this applies to a packet extension on \(K^\#\) as in §6.

Indeed each nonidentity complement element \(b\) has order coprime to \(|K|\), by counting free orbits on \(K^\#\). Any \(b\)-stable class in \(K\) has a fixed representative. Some member of \(K b\) centralizes a representative, and its part supported on the primes of \(|b|\) does too. Conjugate that part to \(b\) by the cyclic conjugacy argument of §6. So only the identity class is fixed, and the trace of \(b\) on class functions gives the same count for irreducibles. Hence nonprincipal orbits are free. Inversion of the odd group \(K\) fixes only the identity class, so it fixes only the principal irreducible. A complement element sending a nonprincipal irreducible to its dual would interchange two distinct entries, impossible since \(e\) is odd. Thus no nonprincipal orbit contains its dual.

Now \(m=(|K:K'|-1)/e\ge4e\). All degrees \(d_i\) are odd since an ordinary irreducible degree divides the group order. Thus \(L_d\ge m>2d\) if \(d<2e\). At \(d\ge2e+1\) choose a smallest quotient \(Q\) of \(K\) having an irreducible of degree at least \(d\). The center of \(Q\) is nontrivial. Since central elements act by scalars, their contribution to the squared norm of that irreducible gives \(|Q:Z(Q)|\ge d^2\). All irreducible characters inflated from \(Q/Z(Q)\) have smaller degree by minimality. Counting the squares of the nonprincipal ones gives
\[
                    e L_d\ge |Q:Z(Q)|-1\ge d^2-1>2ed .
\]
The quotient need not be invariant under the complement, since we count it inside the full invariant list of smaller degrees. This proves (6).

**Why strict inequality matters.** The following example meets all the abstract hypotheses except strictness in (6). It also preserves both means and degree zero. Put \(G=(C_7\rtimes C_3)\times C_3\), with the first \(C_3\) acting on \(C_7\) by squaring. The abelianization is \(C_3^2\), so choose six nonprincipal linear characters \(f_1,\ldots,f_6\) closed under duality. Induce a nonprincipal character of \(C_7\) to the first factor and inflate to \(G\), obtaining \(g,\bar g\) of degree three from the two nonprincipal orbits. They are distinct and irreducible by (3). Write \(Z=\sum_i f_i\).

In the integral span of these eight characters take the degree-zero basis \(f_i-f_1\) for \(i>1\), \(g-3f_1,\bar g-3f_1\). Fix the first five and send the last two to
\[
                     -g-3f_1+Z,\qquad -\bar g-3f_1+Z .
\]
The degree is zero since \(Z(1)=6\), and all principal coefficients are zero. The map commutes with duality. The new Gram matrix is unchanged since \(Z\) is orthogonal to the five differences, \(\|Z\|^2=6\), and \([Z,f_1]=1\). Any extension must fix all six \(f_i\) by the first paragraph of the proof. It would then send \(g\) to \(-g+Z\), of squared norm seven. So there is no integral isometry extension at \(L_3=6=2\cdot3\). This is an example for abstract isometries. It asserts no corresponding failure for a Dade map.

## 6. IT-06. The packet map for either parity

These are the finite hypotheses of [IsDadeData](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/DadeData.lean). Let \(L\le G\), let \(S\) be an \(L\)-stable subset of \(L^\#\), and assume that two elements of \(S\) conjugate in \(G\) are conjugate in \(L\). Suppose
\[
       C_G(x)=H_x\rtimes C_L(x),\qquad
             (|H_x|,|C_L(y)|)=1\quad(x,y\in S).                    \tag{9}
\]
The normal factor is \(H_x\). The coprimality is required for all pairs. The groups themselves can be arbitrary finite groups.

**Theorem.** For \(f\) a class function of \(L\) supported in \(S\), let \(\tau f\) take the value \(f(x)\) on the \(G\)-conjugates of \(xH_x\), zero elsewhere. This is a well-defined linear isometry preserving means, commuting with the bar, and carrying integral virtual characters to integral virtual characters. For any ambient class function \(\chi\) one has
\[
  [\tau f,\chi]_G
      =\frac1{|L|}\sum_{x\in S} f(x)
                   \overline{\operatorname{av}_{h\in H_x}\chi(xh)}.
 \tag{10}
\]
In particular the inverse on the image is the packet average on \(S\), extended by zero off \(S\). For arbitrary \(\chi\), this average is the adjoint, and its squared norm is at most that of \(\chi\) on the union of the packets. This last inequality is the finite sum-of-squares inequality for averages, with the normalized rational trace form when needed.

*Proof.* Put \(\pi=\bigcup_{x\in S}\pi(C_L(x))\). Then \(x\) is a \(\pi\)-element, and \(H_x\) consists of exactly the \(\pi'\)-elements of its centralizer by (9). Hence \(H_{x^l}=H_x^l\) for \(l\in L\). Taking the \(\pi\)-part recovers \(x\) from \(xh\), so fusion gives well-definedness. The packet for one local class has size \([G:C_G(x)]|H_x|\) since distinct conjugates of \(x\) have distinct \(\pi\)-parts and \(C_G(x)\) normalizes \(H_x\). Its fraction of \(G\) equals \(1/|C_L(x)|\), the fraction of \(L\) in the given class. This gives the isometry, the mean and (10). The bar acts on values and commutes with copying.

We use the following coset identity for a finite subgroup \(U\) normalized by \(x\) with \((|x|,|U|)=1\):
\[
             \operatorname{av}_{u\in U}\chi(xu)
                  =\operatorname{av}_{v\in C_U(x)}\chi(xv).         \tag{11}
\]
First, an element \(y\in Ux\) of order \(m=|x|\) is \(U\)-conjugate to \(x\). Induct on \(m\). If \(m>1\), take a prime \(r\mid m\) and conjugate \(y^r\) to \(x^r\) by induction. Now \(y\in C_U(x^r)\rtimes\langle x\rangle\). Modulo the central subgroup \(\langle x^r\rangle\), the images of \(\langle y\rangle,\langle x\rangle\) are Sylow \(r\)-subgroups. A conjugator taking the first to the second can be chosen in \(C_U(x^r)\), by removing a final power of \(x\). Upstairs this puts \(y\) in \(\langle x\rangle\) and hence at \(x\) by its projection. The case \(m=1\) starts the induction. Apply the result to the part of \(xu\) on the primes of \(m\). This part projects to \(x\) and has order \(m\), since the kernel has order prime to \(m\). Every \(U\)-class in \(xU\) therefore meets \(xC_U(x)\). A conjugator between two such representatives centralizes \(x\) by taking the same part. Thus every matching \(U\)-class is \([U:C_U(x)]\) times the size of the \(C_U(x)\)-class. This proves (11) without any solvability premise.

For each nonempty subset \(B\subseteq S\), let
\[
 U_B=\bigcap_{b\in B}H_b,\qquad P_B=\{l\in L:B^l=B\},\qquad
 J_B=U_B\rtimes P_B.
\]
This subgroup is an internal semidirect product by equivariance and \(H_b\cap L=1\). Let \(f_B\) be \(f|_{P_B}\) inflated to \(J_B\). We have the explicit integral formula
\[
         \boxed{\displaystyle \tau f=
            \sum_{B\bmod L}(-1)^{|B|+1}\operatorname{Ind}_{J_B}^G f_B,}
 \tag{12}
\]
where the sum is over representatives of the \(L\)-orbits of nonempty subsets of \(S\).

To prove (12), pair with an ambient irreducible \(\chi\). By reciprocity the term for \(B\) before its sign is
\[
       \frac1{|P_B|}\sum_{x\in S\cap P_B} f(x)
                   \overline{\operatorname{av}_{u\in U_B}\chi(xu)}.
\]
It is constant on the orbit. Replacing representatives by all nonempty subsets changes \(1/|P_B|\) to \(1/|L|\). For fixed \(x\in S\) the subsets in this sum are exactly the nonempty \(x\)-stable ones. If \(B\) omits \(x\), then
\[
              U_{B\cup\{x\}}=U_B\cap H_x=C_{U_B}(x).
\]
The last equality holds because \(U_B\) is a \(\pi'\)-group. It is normalized by \(x\), and its order is prime to \(|x|\). Equation (11) makes the two averages equal. The two terms cancel. Exactly the singleton \(\{x\}\) survives, giving (10). This proves (12), and restriction, inflation and induction on its right side all preserve integral virtual characters. \(\square\)

The proof by pairing and toggling gives a finite form of the [induction expansion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/DadeMapInductionExpansion.lean) and [virtual character conclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/DadeMapPreservesGenChars.lean). It is unnecessary to divide an induced integral vector coordinatewise by a centralizer index whose divisibility has yet to be established.

## 7. IT-07. Trivial intersections, sections and an example with nontrivial packets

Suppose every conjugator returning a member of an \(L\)-stable \(S\subseteq L^\#\) to \(S\) belongs to \(L\). Then \(C_G(x)=C_L(x)\) on \(S\) and fusion is controlled there. The extension with \(H_x=1\) is precisely \(\operatorname{Ind}_L^G f\) on functions supported on \(S\). The induction sum at a member of \(S\) contains exactly the \(|L|\) returning conjugators. Conversely the weaker hypotheses of fusion on \(S\) and equality of centralizers suffice for the same conclusion, since composing a given return with the inverse of a local return centralizes the starting element.

**Involution centralizer.** For any involution \(z\in G\) let \(L=C_G(z)\) and \(S=\{x\in L:z\in\langle x\rangle\}\). The unique involution in the cyclic subgroup of each \(x\in S\) is \(z\), so every returning conjugator centralizes \(z\). Consequently induction is an integral isometry on every virtual sublattice supported there. More generally the same proof works when \(z\) has prime order and \(L=N_G(\langle z\rangle)\), with \(S\) defined by the same power condition. In the latter case the returning conjugator preserves the unique subgroup of order that prime. These assertions give a uniform induction step for low-rank involution-centralizer arguments.

For a specified subset \(I\) of the irreducibles of \(L\) one obtains all integral combinations of those irreducibles supported in \(S\) by restricting the character table to columns outside \(S\), taking only the rows in \(I\), transposing, and using §2 after expanding cyclotomic entries. Their induced coordinates are computed by §1. To conclude that their images also lie in a specified subset \(J\) of the ambient rows, the required extra equality is that every such induced basis vector has zero coordinates outside \(J\). In particular preservation of a block or commutation with a projection is a further statement. On a finite presentation one can check it on the generators. A uniform assertion as the group varies needs a uniform proof of that equality.

**A nontrivial normal factor in an alternating group.** Let \(\ell\ge5\) be prime, \(G=A_{\ell+3}\). On \(\ell\) letters labelled by \(\mathbb F_\ell\) take all affine maps \(t\mapsto at+b\). Correct their parity on the remaining three letters by a fixed transposition raised to the parity bit. This gives a subgroup \(L=C_\ell\rtimes\mathbb F_\ell^\times\) in \(G\). Write \(P\) for the translations and \(S=P^\#\). The complement is transitive on \(S\), so fusion is automatic. A permutation commuting with a nonidentity translation preserves its \(\ell\)-letter orbit and is a power of that translation on it. Thus
\[
      C_L(x)=P,\qquad C_G(x)=P\times A_3\quad(x\in S).
\]
Equation (9) holds with \(H_x=A_3\). Take any nonprincipal linear character \(\gamma\) of \(P\). The virtual character \(f=\operatorname{Ind}_P^L(\gamma-1_P)\) equals \(-\ell\) on \(S\), zero elsewhere, by summing all nonprincipal linear characters of \(P\). Its packet extension is \(-\ell\) on elements with cycle type \((\ell)\) or \((\ell)(3)\), zero elsewhere. Indeed every \(\ell\)-cycle can be conjugated to a translation by an even conjugator, correcting parity on the three unused letters if necessary. The commuting three-cycle, if present, then belongs to \(A_3\). Formula (12) proves integrality, and the squared norm is \(\ell\). Direct induction from \(L\) would vanish at \((\ell)(3)\) because no such element is conjugate into the support \(S\). This illustrates the role of the full packet hypothesis.

## 8. IT-08. A signed array for two cyclic factors

Here the sizes of both cyclic factors may be composite. Let \(G\) be finite and perfect. Suppose \(W=A\times B\le G\), with \(e=|A|,p=|B|\) coprime odd integers greater than one and \(A,B\) cyclic. Assume that for \(W^\circ=A^\# B^\#\) every returning conjugator lies in \(W\). Index the linear characters of \(A,B\) by \(\alpha_i,\beta_j\), with zero denoting the principal index. Then there is a unique orthonormal family of signed irreducibles \(\eta_{ij}\) with \(\eta_{00}=1\) and
\[
  X_{ij}:=\operatorname{Ind}_W^G((\alpha_i-1)(\beta_j-1))
       =\eta_{ij}-\eta_{i0}-\eta_{0j}+1.                            \tag{13}
\]
It is equivariant for power changes, and \(\eta_{ij}(ab)=\alpha_i(a)\beta_j(b)\) on \(W^\circ\). Every irreducible outside the family vanishes there.

*Proof.* For nonzero indices (13) has principal coefficient one and the induction isometry of §7 gives
\([X_{ij},X_{kl}]=(1+[i=k])(1+[j=l])\).
Each \(X_{ij}-1\) is therefore a triple of signed units on distinct nonprincipal irreducibles and has degree \(-1\). Two distinct triples sharing an index have inner product one. They share exactly one underlying unit with agreeing sign. The alternative of all three units in common with one sign changed is incompatible with equality of degrees.

Partition the nonzero indices on each axis by the exact order of the character. Inside each rectangular block the power changes are transitive on cells by coprimality and lifting units modulo prime powers. In one block no underlying unit occurs with both signs. Indeed carrying one triple to the other would give two oppositely signed entries of equal absolute degree in the latter. Their degrees cancel, leaving a nonprincipal signed unit of degree \(-1\), impossible by perfectness. Consequently within one block triples sharing neither index have disjoint underlying units.

In any cell of the block the units shared along a row and those shared along a column form disjoint sets. Their sizes are constant by transitivity, both positive, with sum at most three. If either size were two, along that row or column there would be distinct two-element sets with pairwise intersection of size one, in which every element repeats. Starting from \(\{a,b\},\{a,c\}\), a family all containing \(a\) cannot repeat its other entries. Otherwise \(\{b,c\}\) is forced, with no fourth possibility. This would give a line of length three. Both block dimensions are even since they are totients of odd integers greater than one. Thus the triples have one common signed unit along their row, one along their column and one private unit within the block.

Fix a nonzero row \(i\). If \(p\) is prime its column indices are all in one block for this row. Otherwise the block with second character of order \(p\) contains at least four columns, since \(1,-1,2,-2\) are distinct units modulo the odd composite \(p\). A triple in the same row outside that block must meet every one of those triples in a common signed unit. Without the common row entry it could meet at most three, since all other units in this row of the block are distinct. This identifies a single signed row entry across the blocks for that row. The same reasoning, using \(e\), identifies every column entry.

The global row entries are distinct since two rows in one column already share their column entry. The global column entries are distinct for the same reason. No row entry equals a column entry even up to sign, by the cell at their intersection. A remaining private unit cannot equal any other row entry up to sign, by comparing within its own column, and likewise for other column entries. Two private entries cannot agree up to sign in distinct cells sharing an index, by the single intersection proved above. In cells differing on both axes this would be their only common entry, contrary to inner product zero. Thus the construction gives all required distinct units. Take negatives of the common row and column entries for \(\eta_{i0},\eta_{0j}\), and the private entries for \(\eta_{ij}\). Intersections determine them uniquely and equivariantly.

For the values, subtract \(\alpha_i\beta_j\) from \(\eta_{ij}|_W\). The resulting coefficient matrix \(c_{kl}\) satisfies \(c_{kl}-c_{k0}-c_{0l}+c_{00}=0\) by reciprocity and (13). It is a sum of a function of \(k\) and a function of \(l\). Summing full sets of characters of the two cyclic groups gives zero on \(W^\circ\). The same argument, without subtraction, gives the outside-row assertion. \(\square\)

For a virtual character \(T\) vanishing on \((W^\circ)^G\) put \(t_{ij}=[T,\eta_{ij}]\). Orthogonality to (13) gives \(t_{ij}=t_{i0}+t_{0j}-t_{00}\). If the principal coefficient is zero and \(t_{i0}\ne0\), every column has a nonzero entry, costing at least \(p\) in squared norm. Equality forces a single signed full row on the array. Indeed column zero then has just one unit, and a nonzero \(t_{0j}\) would cost at least \(e-1\ge2\) in its column. A corresponding conclusion holds with the axes interchanged. This transfers a common array estimate. Whether an actual local character or difference supplies such a nonzero entry requires additional information.

## 9. Two applications and the scope of the tests

### 9.1. A small even group with exactly two coherent maps

Let \(G=\mathrm{GL}_3(2)\), of order \((8-1)(8-2)(8-4)=168\). Identify the vector space with the additive group of \(\mathbb F_8\), obtained for example using \(t^3+t+1\), which has no root in \(\mathbb F_2\). Let \(K\) be multiplication by the nonzero field elements, of order seven, and \(M=N_G(K)\). A linear normalizer induces an automorphism of the field. Indeed, conjugation on the multiplication operators preserves their products and sums, including zero. Dividing the linear normalizer by its value at 1 leaves exactly this field automorphism on the vectors. Squaring has order three, and there are at most three automorphisms from the three roots of the generating cubic. Hence \(M=K\rtimes C_3\).

Every nonidentity element of \(K\) generates it, so \(K^\#\) has the returning-conjugator property outside \(M\). The two nonprincipal character orbits on \(K\) give a pair \(u,\bar u\) of irreducibles of \(M\) of degree three, since the orbits of doubling modulo seven are \(\{1,2,4\}\) and \(\{3,5,6\}\). On the degree-zero lattice \(\mathbb Z(u-\bar u)\) take \(T=\operatorname{Ind}_M^G\). Its image of the difference is integral, anti-invariant, and has squared norm two by §7. Thus it is \(\chi-\bar\chi\) for one of the two orientations of a distinct ordinary pair. Exactly two coherent maps exist by §5. Their ordered images are
\[
                        (\chi,\bar\chi),\quad(-\bar\chi,-\chi).
\]
These are different maps even though they coincide on the entire prescribed degree-zero lattice.

For an independent degree check, \(G\) has six classes. The possible characteristic polynomials of invertible three-by-three binary matrices are \((t+1)^3\), \((t+1)(t^2+t+1)\), and the two irreducible cubics. The first gives three classes according to the nilpotent Jordan chains of lengths \(3\), \(2+1\), or \(1+1+1\). The second has two coprime primary factors giving a line and the unique irreducible plane. In each irreducible cubic case a nonzero vector generates the cyclic module, giving one class. The two cubics are \(t^3+t+1,t^3+t^2+1\), found by excluding roots \(0,1\). These arguments use only bases and polynomial division on this three-dimensional space.

There are doubly transitive actions on the seven nonzero vectors and on the eight Sylow seven subgroups. Any two distinct nonzero vectors are independent. For the second action, \(K\) fixes its own point and no other, since the normalizer of each Sylow has a unique subgroup of order seven. The other seven points are one \(K\)-orbit. Removing the constant character in these two permutation actions gives irreducibles of degrees six and seven by the two orbits on ordered pairs. They are real. Along with the principal character and \(\chi,\bar\chi\) this leaves one degree \(s\). Writing \(d=\chi(1)\), the degree sum is \(2d^2+s^2=82\). For \(1\le d\le6\) the only positive square \(82-2d^2\) is \(64\), at \(d=3\). Thus the transferred pair has degree three.

### 9.2. What remains special in the odd-order contradiction

The exact [noncoherence assertion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L573-L578) uses §4 with \(K=M'\), the full nonprincipal induction lattice and degree zero. Its specified [Dade map and lattice definitions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L113-L160) have the form of §§3–6. The free linear orbit supplies the signed pivot in (4). Some nonlinear inductions have squared norm \(e\), so the orthonormal-basis hypothesis of §5 is unavailable for the full family. The two cyclic factors have the form of §8. These facts leave the following separate mathematical tasks.

* The proof must align a type II partner with the given witness, establish fusion and (9) for the prescribed signalizer, and obtain the actual disjointness of two supports. Merely having the group tables gives tests for these requirements.
* For a chosen signed pivot it must force the principal column identity and identify a nonprincipal column. This uses a special local signed character, an integral congruence modulo \(e\), a least-norm argument and parity.
* In the nonfree case the type II partner must supply an equal-degree pair, with one fixed and one free character of the derived subgroup, both detecting the Hall core. The crossed difference then supplies a full row meeting the forced column once. The pairing becomes \(\pm1-Dn=0\), impossible for \(|D|>1\) and \(n\in\mathbb Z\).
* In the free case the special column makes the pivot an odd integer on the relevant complement of the packets. The group-theoretic count there gives a proportion greater than \(1/(2p)\), contradicting (5) because \(h\ge p(2e+1)\).

The detailed application is [the noncoherence paper](../FT/coherence/README.md). These special deductions supply the universal contradiction. A finite search bound for (1) alone gives no group-independent verdict, as the example of §9.1 illustrates.

## 10. Arithmetic proof obligations

Use the [finite interpretation theorem](General.md) with its conventions for primitive recursive operations, finite lists and arithmetic traces. Ordinary character lists and the rational basis of the common cyclotomic field are the inputs of §1. If they have been obtained by simultaneous finite maximization, keep the completed lists and their proved specifications as parameters. No bound on an arbitrarily chosen representation matrix is inferred from its dimension.

* In §2 the determinant of a \(k\)-square matrix with entries bounded by \(H\) has absolute value at most \(k!H^k\) by its permutation sum. The divisibility and triangular-basis searches use boxes of side at most \(r!H^r+1\). Inhomogeneous lifts also use the size of the given right hand side. The basis argument for arbitrary solutions uses ordinary integer division with remainder at most \(n\) times.
* In §3, with \(k\) columns and \(s\) target rows, an upper bound on the number of matrices is \((2B+1)^{sk}\), where \(B=1+\max_j\|c_j\|^2\), taking the empty maximum as zero. Relational checks use the given finite generators. The arbitrary integer combinations in the proof are handled by additivity, with the induction on a supplied coefficient or list recording the current sum.
* The successive assignments in §5 take at most the number of indices. The existential invariant is a list of the signed units chosen so far and traces checking the pair identities, orthonormality and agreement on all degree-zero basis differences so far. The quotient used in (8) is chosen among masks of normal subgroups of the fixed \(K\). Its character list may be included in the initial family of all quotients. There is no recursive choice of a new unconstrained ambient group.
* For §6 there are at most \(2^{|S|}\) subset masks. Stabilizers, intersections, induced coefficients and the involution toggling \(x\) are bounded table calculations. In (11), conjugacy of a given \(y\) to \(x\) is witnessed by an element of the original group. A least failure of the assertion on its subgroup masks and element pairs would give one at the strictly smaller order \(m/r\). Sylow conjugacy in the elementary quotient is the finite Sylow theorem. The argument avoids recursion on any family of unknown fields.
* In §§7–9 the order blocks, intersections of triples, signs and support checks use lists of at most the group order in each character-table index. Each power change is a unit residue at the given conductor, and all class and subgroup tests range over the bounded finite records. The finite-field example uses only the displayed degree-three field.

Induction on each bounded traversal asserts existence of a partial result and its computation trace. Bounds and equality tests are interpreted using those traces as in the finite interpretation theorem. The conclusions apply to any fixed mathematical argument built out of these rules with verified inputs. No general principle transferring a formal development or all assertions about ordinary characters follows from the existence of finite coordinates.
