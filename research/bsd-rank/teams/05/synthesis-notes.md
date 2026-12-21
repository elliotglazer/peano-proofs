# One character test for all deleted series

## Choosing the assertion

The growth proof needs only the deleted series at \(N(D)=2^{18}3^5\prod_{p\mid D,\ p\ge5}p^2\), with \(D=6|\Delta|\). The lower shear at this level implies every decay test. Full local Euler factors and a parametrization would be stronger requirements. The theorem in `teams/05/synthesis.tex` identifies a condition equivalent in PA to the deleted-series assertion for all curves, and implies the growth assertion from that condition. The implication back from growth has not been proved.

The family used for this reduction can be written
\[
   C\qquad y^2=x^3+27u x+3g,\qquad
   u\equiv g\equiv1\bmod3,\qquad
   \operatorname{im}(\mathbf P C[3])=S_4 .
\]
For the integral Hecke algebra at \(N_C=N(6|\Delta(C)|)\), take the good primes through the finite bound \(Y_C\) in `teams/05/paired.tex`. For \(d_C=\dim S^\circ(N_C)\), use the least \(k_C\ge2\) with \(3^{k_C}>(2Y_C+1)^{d_C}\). One unital character to \(\mathbf Z/3^{k_C}\) with the specified good prime values suffices. An actual deleted form at this level gives the character at once. The finite character formulation permits a proof through precision \(k_C\) without first constructing a characteristic-zero form.

The integer relation calculation matters. With \(A=\operatorname{diag}(0,9)\), the integral algebra has the sole defining relation \(A^2=9A\). Evaluation at \(3\bmod9\) is a character even though the reduced matrix itself is zero. Computing matrix relations after reducing would reject this valid character. In b05:symatrix I reduce exponents by the integral characteristic polynomials and then use the integral kernel of the remaining columns. This gives a primitive recursive test with exactly the needed relations.

## Why the last residue pair can be fixed

The earlier switch proves that the rows \(d=1\) and \(d=5,\ v_3(A)\ge2\) reach \(v_3(j)=7\). In the normalized equation the first unit digit of \(3^{-7}j\) equals \(u\bmod3\). At \(d=5\) the linear reduction of the numerator lets this digit be prescribed. At \(d=1\) the degree-nineteen minimum has odd degree and changing the sign usually suffices. When it ties with degree twenty, one unit residue gives cancellation, leaving only one nonvanishing choice. Increasing the negative valuation of the parameter by one then selects the degree-twenty term alone and gives the opposite residue. This uses the same global switch and congruence modulus. The sign of \(g\) is fixed by the optional twist by \(-1\). The twists used for this normalization have product conductor dividing twelve. They are undone on the deleted form before it is used for five-torsion comparison.

## Low and high discriminant orders at three

The normalization \(a\ge0,\ c\ge-1,\ a<2\) or \(c<2\) means the only case where \(3a=3+2c\) is \(a=1,c=0\). If \(d\ge6\), solve \(s^2\equiv-A/3\bmod9\) with \(s\equiv-B\bmod3\). The congruence \(B^2+4(A/3)^3\equiv0\bmod27\) gives \(B-2s^3\equiv0\bmod27\). Translating and scaling after twisting by \(-3\) lowers the order by six, with new \(c_4\) a unit. Thus the equality case gives good reduction and every larger order gives a node. This directly supplies the hypotheses of the good and nodal theorems. It avoids a separate appeal to a classification at three.

## Three-restriction failures

Outside the eight fixed invariants the quadratic restriction theorem gives absolute irreducibility over \(\mathbf Q(\sqrt{-3})\) or \(\mathbf Q(\sqrt5)\). In the first seven rows of b05:sytable use the three-adic result directly whenever possible. Otherwise the five-torsion switch with its original high congruence at three preserves the exact row, including the translated test modulo nine. Consequently its companion is already covered by the same three-adic result and there is no recursion to another lifting hypothesis. In the last five rows absolute irreducibility on five-torsion follows directly on inertia at three. Its order is twelve, so the prime-to-five part gives the entire residual inertia representation. The local rigid comparison permits moving the equation at three even when the original three-restriction succeeded.

## Simultaneous choices

The common product for the primes away from three uses the full mixed choice of pure cubic types, the two-line projections and, where needed, both \(y\)-systems in the inverted quartic case. A list of forms individually realizing one place apiece would not justify the determinant bound. I kept an explicit list of which theorem supplies the simultaneous result and where the sign twist in the level-81 argument enters. There the modular sign is the joint sign multiplied by \(\xi(p)\) at a changed prime. At level 27 the chosen sign comes from the normalized curve in the very ramified calculation.

When switching, the prime-to-three tests on the original fixed support and all the newly added nodal primes are evaluated on the same companion. The deleted level at the companion contains each new prime twice. The first lowering removes one copy, the second comparison at five removes the remaining copy. At good five the companion form still has its coefficient at five, which is needed to recover the deleted comparison without losing that good Euler factor. At exponent five of three no further room is consumed by deletion since \(U_3\) already lowers the ambient level there.

## Applying the conductor-\(243\) result

The precision of the local order must be taken after fixing the auxiliary level. This resolves an apparent circularity. In 04, level243-main (`teams/04/level243-main.tex`) one chooses the ranks, finite comparison length and auxiliary primes first. The integral Hecke denominator bound then gives the higher precision for 13, level243-sign (`teams/13/level243-sign.tex`). The number of layers for descent can grow with this higher precision while the base module ranks and the auxiliary primes stay fixed. The simultaneous choices at the other primes already live on the same signed module by 13, level243 (`teams/13/level243.tex`), b13p:mark.

The full projective group on the companion implies absolute irreducibility on the cyclotomic quadratic kernel. Its projective subgroup contains \(A_4\), whose distinct subgroups of order three have distinct unique fixed lines, even over the algebraic closure. Thus b04:tfprojective applies to every equation in b05:syhyp. It supplies more than one needs by allowing every finite list and precision. Taking the one list and precision above gives b05:sycompletion. This last step is logically separate from the equivalence in b05:syall.

