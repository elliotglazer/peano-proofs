# Working notes on finite Chapter 10

The continuation [Simultaneous label tests on an arithmetic rank completion](realization-notes.md) contains the permutation, splitting, recording, joint energy and pencil calculations added after these notes. In particular it addresses the width and common degree questions left open below, conditional on the geometric comparison inputs.

The problem for arithmetic is to retain the special dependencies of the rank argument. In particular, the same grades have to serve as a probability space for all the tests. Shrinking an error while silently changing that space may destroy the desired statement.

## Starting at the end of the argument

Write a symmetric form on one row as a column in the order 11, 22, 12. The desired mixed moment is diagonal with entries r, r, r/2. For independent rows with centered integral labels one has

\[
 \mathbb E\det\left(B+\sum A_i^t T_i A_i\right)
 =\det B+\sum (\det A_i)^2\mathbb E\det T_i.
\]

This is a strong reason to enforce zero expected determinant exactly. The large auxiliary parameter enters the first variation of the determinant with a coefficient of order N. Even microscopic drift in a label mean can be magnified. The subsequent comparison of graphs uses penalized calls which can depend on the support size of the law being compared. An error guarantee expressed in terms of that support size is circular if the precision is what drives the support size.

### Two unsuccessful repairs

* Let the final integral label be T and replace it by T minus its expectation when applying the finite dimension argument. This breaks the rank formula for the actual twists and changes the call constraints. The integrality of labels is what turns a strike exceeding the adjusted degree into a gap of one, so even an essentially harmless drift needs careful transfer.
* Round the three entries of the form independently. If the off-diagonal entry z is rounded with variance w, the expected determinant goes down by w. Iterating the rounding may therefore cause a macroscopic drift, even if the first grid is very fine. The point of the dyadic steps is to use the three squares rather than the three entries as the interpolation basis.

### Repair by calibration on the same grades

First stop an array of J increments on the second form when its partial norm reaches 2C. The alternate law keeps the second form zero. Different times have zero mixed moments by conditioning, including between different coordinates of different forms. The expected number of still active increments, divided by J, is p at least 3/4. In the first plane apply r/(p alpha), or a close rational square. This works at the level of the entire finite history since the stopping decisions use only the second form.

For the actual pair (g,s) let P be the mixed moment matrix and D the desired diagonal. The second entry to round in an auxiliary probability calculation is

\[
 s'= (P^{-1}D)^t s.
\]

A possible sign error here is to multiply by D on the left of the inverse. In fact the new mixed matrix is P times the transpose of the map applied to s. Near invertibility and a Cauchy bound for the determinant difference show that an initial error h²/(16384 C⁴) leaves at most h² error in expected determinant. The three coefficients to round are x=s'11-s'12, y=s'22-s'12, z=s'12. The determinant polynomial is xy+xz+yz. It is separately affine.

After rounding to the first h-grid, add h times two signs in x,y. Both signs have mean zero. Their correlation can be any rational in [-1,1], by taking the four masses (1+ij gamma)/4. This changes the expected determinant by exactly h² gamma. No changes to the later pencil coefficients are needed. In particular, this is not an assertion that the underlying pencil can create correlated signs. A column split with equal weights before the initial history supplies all the randomness needed to assign ideal rounded values at the first grid. All later pencil decisions are genuinely fair branches or no change. The physical form differs from the ideal label by a bounded error because pencil displacements couple sign by sign.

The support needed for the integral labels is bounded by (24C+1)³ per row, for integral C. The number of grades carrying each such label has no comparable bound. All errors above are averaged over grades. Using a separate trace comparison or a separate list of tests for every grade would be a serious change.

## Rank calculations without limiting graded objects

### Why an operator identity must be read as a relation

Inside a rank category a map nearly defined everywhere need not have a canonical extension. Also, pairwise commutation with small rank defects is weaker than the existence of nearby commuting endomorphisms. For the polynomial calculations one can keep the partial graphs and all intermediate witnesses. Replacing a graph in a positive primitive formula costs at most the rank distance of the graph per occurrence. To compare two expansions of one polynomial, keep shared witnesses, requiring each missing domain only once in the common computation. Rank lost to ambiguous outputs is bounded by the sum of the ambiguities. This gives direct error propagation along a finite derivation.

Two choices of the order of error propagation should be distinguished. The intrinsic 1/n² loss of a covering argument is introduced after its internal operations. It only needs to be small relative to the later uses of the covering argument. It would be erroneous to require it small relative to the total size of its own proof, which also grows with n.

### Sharpening the Schur-complement test

Suppose a surface object has adjusted matrix ((b,l),(l,k)) and q=b-l²/k. For j>q, vanishing on j fibers detects every tuple. One can use direction (k,-l) in characteristic zero, but this can require arbitrary division points. With u any power of two larger than k and v a nearest integer to -ul/k, the degree on (u,v) is at most u²q+k. The smallest possible positive gap j-q is 1/k. There are u²j distinct zeros and these suffice. All the high-degree covers needed for this particular estimate can therefore use doubling.

The deck-character calculation gives the desired upper dimension estimate even if j=q-1. Use n² extra points in a coset of a multiplication kernel. In each summand impose one extra zero, pull back by n and multiply by the equation of the other extra zeros. The missing point varies, so the multiplying sections transform by distinct characters under the common descent. The sum is direct. All summands have all the extra zeros in common after multiplication, so only floor(n²(q-j-1))+1 further zeros are needed for detection. Division by n² leaves the loss k/n² times the mass of the grade. In particular, division by an individual grade mass is never required.

### Recovering a path without constructing a sheaf over the operator category

The input consists of path cuts, multiplication compatibility, surface rectangles and ranks. The most useful low-degree cut is a line of degree one whose two specified evaluations are invertible. To get it, vary a torsion shift c over n² choices. The sum of the evaluation kernels embeds, using the deck characters, into a common degree-n² path cut vanishing over n² specified points. A last evaluation detects this sum. Thus the average kernel costs only 1/n².

For a path based at t use a rectangle with both directions w. The degree-one side carries L_c. Evaluation on the row s=0 gives all the path tuples in the other direction. Restriction to s=-r gives an ordinary scalar curve because the path argument is constant. Let D_r denote evaluation at -r divided by evaluation at 0 in the degree-one path based at t+wr. Multiplying the r-th component by D_r puts the desired tuple object in H⁰(A) tensored with W(t), for A=H+L_c^-. The quotient has exactly the rank of W(t). These images J_A form an ideal for multiplication in the finite collection of degrees.

Take Lambda=3O and the section lambda=x-x0 with three simple torsion zeros. The map lambda identifies W with the degree-Lambda quotient. Multiplication by lambda identifies successive quotients. This follows from evaluation surjectivity on its three zeros in the larger J. In particular one obtains three operator relations x, y, 1/(x-x0) from sections in powers 2, 3, 1 of Lambda. A ten-point grid suffices for their definitions. Larger grids are only needed to prove identities. This separates the size of the degree comparison list from the precision of its rank checks.

For all other A, choose a pair of generating sections s0,s1 and dual sections t0,t1 of m Lambda - A with s0t0+s1t1=lambda^m. Evaluating f t_i / lambda^m gives two equations on f. Each kills J_A. For a scalar alpha, on the common kernel at f=s0+alpha s1 the product (s0+beta s1)(t1-alpha t0) acts as (beta-alpha) lambda^m, and it acts by zero on the beta kernel. Thus any finite list of kernels is independent by products of these isolating operators. One choice has small kernel. Rank now gives all of J_A. On the scalar curve the image condition is simply vanishing at the moving point zeta. Dividing by its equation yields the path shift zeta-c.

To infer commutation between different paths, consider a rectangle with cuts H and L in directions w and v. Apply D_r in direction w at every v-coordinate. The resulting rectangle lies in scalar sections tensored with E, the full v-tuple object. It is transverse to lambda^n tensored with E by the quotient calculation at every coordinate. The two ranks fill the ambient rank. Thus decomposing f tensored with E along these two summands shows that the coordinate operators from w preserve E. Transporting E by D_s in direction v makes it an ideal of the other path. Passing to its quotient proves commutation, up to the propagated rank errors.

### A finite replacement for generic bases

For a projector P of prescribed constant rank q, a certificate that the q-minors generate one is enough for a finite estimate. Consider det(VPU) with independent variables in V and U replaced by distinct powers z^(2^i). A given minor occurs up to sign as a coefficient because the relevant monomials in the auxiliary variables are squarefree. If D(z) has degree d and its coefficients generate one then every d+1 evaluations generate one by interpolation. Multiply all these certificates. Every resulting monomial contains factors from at least l-d distinct indices, where l is the total number of sample points. If a relation lies in the first d Vandermonde equations among the individual kernels, multiply it by each such product. At most d terms remain, and the square Vandermonde system separates them. Summing with the certificate coefficients proves injectivity into d copies. The mean kernel rank is at most d/l of one copy, with finite errors. The complementary projector bounds the other side.

The above gives no unconditional derivation of the scalar splittings themselves. In particular, the actual matrix presentation of the pulled line and vector bundles over a common affine coordinate ring has to be given or justified within arithmetic.

## Degree comparisons

### One representative for several directions

For a fixed cut X consider the finite penalized maximum P_N(X)=max(d_I(Z)-N dist(Z,X)). A bounded total variation argument for a finite list finds consecutive scales N,N' with small decrease for every reference. Select a representative S maximizing the later value. If V is also close to X and has good degree at D, optimize a short proximal step at D starting from S. The cross estimate keeps the degree at I-D near its value at S. The resulting flag has good trace and remains near S. Clip to [0,1], average its threshold cuts, and compare with P_N. This bounds the improvement over S at D.

The actual neighborhood where the upper comparison holds is useful. For the short step t=(eta/(64(N+1)M²))² one may take V within t²/2 of X, independently of how far out N' is chosen. The selected representative lies within 2M/N' of X. Thus a second trace comparison can be interleaved between two successive old penalties. Compute its input precision rho for a desired output radius t²/4 before setting N'. Then force 2M/N' below rho divided by the number of old rank errors in that input. This prevents a circular dependence between stabilization of old endpoints and the accuracy required of the new representative.

### Boundaries of graph presentations

A one-sided upper bound on subcut slopes cannot control degree loss under arbitrary small changes in rank. On a chain of three cuts with ranks 0,1-1/n,1 and degrees 0,-1,0, every subcut of the whole has nonpositive degree, yet the last quotient has degree one. An argument which assigns an automatic Lipschitz constant to nearby graphs would fail even on this example.

The comparison of the middle graph can instead be made upstairs. Let Y=U/L. Use the graph A of the surjection S to Y pulled to S plus U in the incoming case. In the outgoing case use the graph A of Y into T/B pulled to T plus U. Let E be the matched graph and Ehat the actual graded graph in X plus the source or target. Form

\[
 Q=\mathrm{pr}_{X,U}\big((\widehat E\oplus\widehat U)\cap(X\oplus\widehat A)\big).
\]

The sum of the two cuts contains X. Without errors its old part is S plus U or the preimage of iY plus U. The projection kernel is ker b or B. The common old comparison controls exactly these cuts from above, and supermodularity and separation therefore give the required lower comparison on Q. No modulus for the degree of an arbitrary projected graph is needed. More importantly all Q now share one ambient table. With a complementary pair of initial tests, the starting trace maximum for a last penalty can be bounded below by a single short proximal step. One can then use the common trace construction and clamp between the old endpoints.

### Transverse restrictions

The mixed moment gives E[g(u) T(w)]=r sum_i (u_i^t w_i)^2. For a graded evaluation U of expected rank (d+T(w))p per grade, the cross term removed by centering therefore vanishes for a one-row w and a transverse u. If the total rank discrepancy is e, Cauchy bounds the error by a multiple of sqrt(l e) for l inputs. The boundedness of grades is only used on ranks divided by their own mass, both lying in [0,l]. To extend lower bounds through a positive primitive expression, add the elementary costs and one upper allowance per unused companion in a meet or join, or per kernel in projection.

For maps of subbundles, negative twists in a basis produce scalar extension maps, and the single-twist losses are nearly proportional to squares in the given basis. Perform the comparison in the ordinary basis and after replacing each basis vector by itself plus an independent vector in its row. A form nearly diagonal in all these bases is small. For the square-line estimate, write x as a parallel part and a transverse part and use Cauchy for the pole plus a small identity. The mixed term is of order sqrt(z(M+z)). For independent integral vectors w,v, the squared length of the projection of w to v-perp is at least 1/|v|². This supplies the loss for intersecting the two lines. For the last gauge comparison use w and w+Nv with N the torsion order of the step. The rank argument must cover both directions in advance.

## Finite pressure calculations

### Eliminating several limiting procedures

For the horizontal versus vertical comparison use the exact midpoint strikes of a finite partition. One slope s contributes to a pressure difference the ramp f_C(y)=min(b,max(0,y-z_minus)), with y=alpha²s+tau. The changes in all the ramps from replacing s by y have the same sign and sum in absolute value to |y-s|. A centered alpha difference gives 2 alpha s times a probability vector on the affected cells, even when s is an atom on a boundary. The centered width difference gives another probability vector. Their supports lie at midpoints within b of s. The cost of replacing the midpoint by s is at most beta(5 b |s|+b²). Thus there is no need for an avoidance argument for boundary atoms. The horizontal prefixes used as competitors for partial moves incur only a controlled boundary cost.

For the cross estimate one can use a single move of length 2N across each slope interval. The full pressure difference is then a quadratic polynomial at the two endpoints up to the specified comparison errors. The column beta g_I x works for every derivative probe simultaneously. In particular the optimizing test can be singular. This calculation needs honest supporting intervals for the tilted degree or a support error small on the scale 1/N. Qualitative approximation of endpoints at some unrelated scale would not suffice.

In the graded comparison, evaluate the new objective on the old optimizer shifted by a constant g_Z per original interval. The extra value of the shift is the full one-half norm square of the mean grades. Hence one can bypass a passage through infinitesimal multiples of Z.

### Charged inequality by a backward refinement

The positive matrix evaluations at X,Y and the polarizations form a vector c in a space of signature (1,k). The square divided by two is AB-beta times the sum of the weighted polarization squares. Positive matrix charges have future-directed vectors. To remove the charge pF, refine the current chain at the preceding test q. If r is the change from the coarse interval mean of the earlier degree to a finer mean, give the finer interval the score s=(q dot r)/(q dot p). Then r-sp is orthogonal to q. Its square is nonpositive. Thus the increase of the Lorentz sum under refinement is bounded by the old degree paired with p on the score flag S, less p² times the squared norm of S divided by two. In the null parallel case the refinement can be omitted.

Apply support for the charged degree at p to the flag with scores S+F' on the common grid, where F' is the grading of F by the current chain. Its interval means coincide with those of F. After subtracting the Euler update the remaining cost is bounded below by p²/2 times the squared norm of S+F' minus its means. The errors of the support tests add. A very small product q dot p can make the required score range large. For a concrete finite table this is a computable rational quantity. In an approximate version one must budget against those actual scores.

At the first chain use the test X+Y, then apply the uncharged one-move comparison at X inside the intervals to bound the Lorentz sum below by the original Euler term. At the other end use the null test picking out the final X. The Lorentz sum there is at most the final Y-degree of the X-slope flag. The argument requires only one refinement per charge. It avoids taking an infimum over all chains in a limiting rank lattice.

### What is unresolved

The finite variation results are implications from common tables with simultaneous laws, endpoint comparisons and support bounds. The laws on the two charts and the original raw slope inputs still require an arithmetic derivation. The finite sign distribution with moments 1,3,11,43 at orders 2,4,6,8 is useful for polynomial errors in the permutation calculation. Equality of second and fourth moments alone does not control a width defined by optimization over flags. A proof of suitable finite nonlinear separation and of a nonzero uniform mixed scale remains essential.

The same issue occurs at a different level in the path calculation. A universal proof must produce the scalar extension certificates and bound the sizes of the degree formulas before choosing their rank tolerance. A failure of uniformity at that point would reintroduce the lost dependence on the rank covers.

## Further work on the scalar problems

The curve used in the interpolation has a particularly convenient two-chart description. This resolves several of the scalar inputs left open by the preceding arguments.

### A constructive splitting test

A recurring problem is to pass from the fiberwise rank of a matrix to an actual splitting matrix on an affine open. The usual geometric argument does not by itself specify a uniform arithmetic bound. An elementary elimination gives one.

Given polynomials over a characteristic-zero field, make a nonconstant one monic in the last variable by a linear coordinate change. If it has degree d, the quotient by that polynomial is free over the remaining polynomial ring on the d residue powers. Form the matrix whose columns are the reductions of all products of the given polynomials by those powers. Recurse on the d-rowed minors, now in one variable fewer. On success combine the adjugates to express one in the original ideal. On failure a common zero of the minors in a nonzero finite algebra gives a nonzero quotient algebra by the original columns. Indeed if the quotient vanished the matrix would have a right inverse, in contradiction with the vanishing of every full minor.

The failure branch avoids choosing a chain of irreducible factors. Only at the end is a point over a field required. In the resulting finite algebra the existence of a proper ideal of dimension r has a finite witness. A largest witnessed dimension exists in IΣ₁. The quotient of that ideal is the required field. In the successful case no extension is chosen at all.

### Effective extension on the two charts

The second chart has variables z=1/x and w=y/x². The equation w²=z-z³ makes the order-two translation at (0,0) a chart exchange. Addition of two affine points is regular on the principal opens obtained from the two slope pairs (a,b)=(y2-y1,x2-x1) and (x2²+x1 x2+x1²-1,y2+y1). Their union covers because a failure forces a multiple root of the cubic. When b vanishes the infinity chart uses u=a²-b²(x1+x2), and the formulas remain regular on D(u).

The highest-weight part of the product chart has a monomial parametrization with x=t², y=t³, or z=-t²,w=t³ on an infinity factor. Hence if bu=a in a chart ring and b is nonzero then the weighted degree of u is at most that of a. Scalar polynomial division when the quotient is known regular is a bounded linear calculation.

For a section of the product twist with n_i powers of 2 theta, the Laurent monomial x^a y^e is allowed in an intersection whenever it satisfies the lower bound a_i≥0 at factors entirely in the zero chart and the upper bound a_i+2e_i≤n_i at factors entirely in the infinity chart. When n_i≥1, the two violations cannot occur together in one factor. To contract cochains by inserting a chart, insert a zero where the lower bound fails and an infinity where the upper bound fails. The reversal of this choice is tempting and incorrect. Inserting a chart must keep a forbidden index set forbidden, because the cochain has been extended by zero on it.

For general bundles generate by negative product lines, using powers of the local frame products to clear the pole coordinates of each transition matrix. The columns of the local projector extend, so generation splits on the original charts. Repeat on the kernel to the number of product charts. Lift a cocycle into each generation and take the differential, going up in cochain degree until it is zero. Descend with the Laurent contraction at the chosen twist. This gives an explicit lift of any section of a quotient at sufficiently high twist. Applied to the restriction of duals and to the quotient map of Hom bundles, this is exactly the pair of extension problems in the pole proof.

### Families and division algebras

The family of sections of H(r)+P(r,y) has a finite chart presentation as the kernel of evaluation at y on H⁰(H+theta), tensored with the line theta at y. This uses the two zero graphs and two double poles of x(r)-x(y). Evaluation at a fixed point is obtained by dividing by the moving zero. On the chart of the translated origin where 1-z² is a unit, z=w²/(1-z²), so the ideal of the origin is generated by w. This deals with a point on the diagonal rather than excluding it.

If a line on M times the base is trivial on every first fiber, generate the dual along that coordinate and then generate the dual of the quotient in the same way. This writes the section space as a kernel of a matrix on ordinary first-coordinate polynomials with base coefficients. Stacking this matrix with evaluation at the origin is injective on every fiber. Use the preceding affine splitting test to solve for the unique normalized section. This gives the scalar Poincaré addition law from the point-divisor calculation on one curve. The square law then gives the full integral matrix identities.

For multiplication by an arbitrary H, the origin line pulls back to a line of degree H². The derivative is H at the identity and hence nonzero everywhere by translations. The rational first-coordinate formula has degree H², so the deck invariant field calculation works also for H with odd factors. A point algebra for a specified fiber D is the degree-(H²+1) section space of a pole at an auxiliary point off D, modulo sections vanishing on D. The same construction at twice the degree defines multiplication. It splits after scalar extension by evaluation at the H² points, without requiring those points in the parameter field. The trace of the Poincaré line identity gives the direct sum over the H⁴ branches on two axes. Ratios of columns give all the deck characters. A section on the covered path splits into components by this fiber calculation and equality of the two total dimensions.

For a positive surface form ((b,l),(l,k)) use the triangular covering (u,v)↦(ku,v-lu). The pulled-back form is diagonal (k det D,k). Its section space decomposes into the k² characters corresponding to twists by the k-torsion points on the first target axis. Every such twist is a translate by solving Dt=(a,0) with the adjugate. Thus all components have equal dimension, giving det D. The regularity check for descent reduces to one axis over the second function field, then a finite interpolation in the first variable.

### Finite replacement for all torsion tests

A lower-prefix divisor used for multiplication can erase constraints at its own support. With a finite test list, injectivity on the through-prefix quotient is therefore not automatic. Order the constraints and let r_i be the successive rank drops. Deleting tests can only increase the marginal drops at the remaining positions. Thus the increase of kernel rank on removing positions in a random set D is at most the sum of the r_i over D, and its expectation is bounded by the largest marginal probability times the original section rank. The test list can include the entire sample support. This argument requires a lower comparison for sections through the prefix on the enlarged list, and the quantitative component call estimate.

Remaining inputs now include the actual arithmetic realization of the original coefficient-field action and torsion translations, the variation and frame data, and the quantitative through-space and pressure estimates. The constructions above supply the scalar operations given ordinary chart data.

### Starting with standard line objects

When the input is the prescribed system of even standard lines, the common affine open can also be recovered finitely. First use nonnegativity of all ranks on a sufficiently long but finite interval of twists and small second differences from the two-section sequence. This fixes the ranks near the base rank even for negative twists. At each selected lattice position, the kernels of multiplication by x-a for different scalars a are independent up to the propagated pencil errors. Multiplying by the product of all the other sections separates a chosen kernel. Only one scalar with small kernel at the specified positions is needed.

The appropriate coordinates on the resulting open are u=1/(x-c) and v=y/(x-c)². The point at infinity of the original curve belongs to this open. Therefore x itself is unsuitable as a regular generator. The two inverse formulas use D(u) and D(1+cu). The scalar charts, projectors and splittings can be computed with c still a parameter. This keeps the rank budget for the pencil isomorphisms independent of the list length needed for selecting them. The conclusion is a finite generic evaluation. The degree of a graph on the original interval objects is a separate comparison.
