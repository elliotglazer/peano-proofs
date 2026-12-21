# The missing tame case at five

The condition on the original three-torsion in 26, ellfive.tex (`teams/26/ellfive.tex`) is used to cut down the list of minimal equations at five. For the application to a curve with large three-torsion it is useful to remove that preliminary cut. If the invariant is integral at five, a short minimal equation outside the twist of good reduction has discriminant order \(2,3,4,8,9,10\). The twist by five interchanges two and eight and interchanges ten and four. This accounts for the possible tame order six using the cubic construction. The remaining orders three and nine give the same extra calculation.

## Why the base extension is quadratic

A direct scaling by a fourth root of five gives good reduction at ramification index four. That reaches the boundary of the rank-five uniqueness argument. Instead use
\[
 K=\mathbf Q_5(\sqrt5),\qquad b=(\xi_5-\xi_5^{-1})^2,
 \qquad v_K(b)=1 .
\]
Twist by \(b\) over \(K\). The twist character \(\eta\) sends the nontrivial action on the fifth roots over \(K\) to minus one. For initial discriminant order \(3r\) with \(r=1,3\), the scale exponent in the uniformizer of \(K\) is \((r+1)/2\). The result has an ordinary residue equation with zero constant and nonzero linear coefficient. The absolute ramification index two allows the ordinary endpoint proof. On the untwisted generic representation the connected line is exactly the fixed part of inertia over \(K\). This characterization persists on dual-number lifts, because the twisted connected group is multiplicative and the other character is nontrivial. The line therefore descends. If \(\psi\) is the original quotient character, then \(\psi\) on inertia is either \(\omega\) or \(\omega^3\). The extension character has inertia \(\omega^3\) in both cases. Its one-dimensional local cohomology and the unramified variation of the diagonal suffice for the dimension bound.

## The label correspondence

For each five-line \(l\) the geometric stabilizer \(B_l\) has order ten and unipotent subgroup \(C_l\) of order five. The vector field fixed by \(C_l\) is quadratic over the line field. I use
\[
 R=\sum_l(2[C_l]-[B_l]).
\]
The two sums count the same norm and then its anti-invariant part. No denominator five enters this expression. On each tuple entry the term is restriction of \((1-\iota_l)\mathrm N_{C_l}\). The vector charts have two components and one edge over each marked base point. The quadratic involution fixes each edge, so these anti-invariants have zero slopes.

The important sign comes from the comparison of arithmetic and geometric actions. Over \(K\) the determinant of the arithmetic change of the marking is a square. Correct it by the geometric diagonal to fix the tuple index. At the width-one cusp the line coordinate \(w\) is rational and \(\sqrt{w^2+22w+125}\) has constant term \(5\sqrt5\). Thus its original coefficients are fixed. The geometric diagonal negates the root precisely for the nontrivial action on \(\xi_5\). The action after tensoring by \(\eta\) is therefore the action used on the vector charts. With the incorrect sign the twisted order at the curve and the order on the auxiliary images would concern different generic representations.

The central group sum has coefficients \(6,-2,0,1\) at orders \(1,2,3,5\). Its square is twenty times the same sum. On the ordered-pair module it has rank six over characteristic zero. The power of five in twenty is essential. Passing directly to a putative integral direct summand by division by twenty would invalidate the comparison. I use 26, b26f:sandwich (`teams/26/ellfive.tex`) on the full modules, with the image taken after the level maps are constructed.

## Testing the same component on the companion

Choose \(m=3^j>3600n\), where \(n\) is the degree of the full independent marking. A primitive common period character with the companion good traces has an entry of order at least \(m/(2n)\) on restriction to the marked field. For a simultaneous tame generator \(\sigma\) at five, \(\sigma^6\) fixes \(5^{1/6}\) and negates the companion's three-power torsion. Its corrected action on line quotients is unipotent, and on the quintic tree quotients it is trivial. All the corresponding norms of the tuple vanish. For the quintic stabilizer the fixed combinations are killed by twelve. One must retain this factor since the working modulus is a power of three. The integral identity 26, b26f:identity (`teams/26/ellfive.tex`) then gives \(1800z=0\) if the quartic sum vanishes, contrary to the order of the entry. Taking a primitive vector on the nonzero rational image gives the scalar twenty. The simultaneous five-adic bound on this factor is one digit.

The resulting correspondence commutes with the two degeneracy maps and the common Frobenius tables. In the reverse crossing its preservation of the old slope kernel and of the toric part follows from their descriptions by the common inertia difference on the selected graph. Thus no extra scalar is needed for compatibility in the lowering step. The initial order of the whole product still has to be evaluated on this same companion, including all new nodes.

## The role of three

When the least ramification index for good reduction at three is twelve, the two-torsion cubic gives a transitive inertia action and its root-difference product has half-integral order. Hence the permutation action is \(S_3\). On the reduced equation a transposition lifts to an element squaring to inversion and inverting the nonzero translation of order three. Their action on five-torsion is faithful. The two eigenspaces of the translation are interchanged, giving absolute irreducibility already on inertia at three. The projective action alone forces every five-congruent companion into the same index-twelve problem. To gain anything here the switch must be allowed to vary the shape *within* those rows. `teams/05/switch3.tex` makes this change.
