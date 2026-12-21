# Level 81 and the two wild cubic rows

## Choosing the twists

Keep the original set \(S\) throughout. In the first row \((v_3(A),v_3(B),v_3(\Delta))=(1,0,4)\) the residual line has trivial inertia. In the second row \((0,-1,0)\) it has cyclotomic inertia. Thus it takes a ramified quadratic twist in the first row to put the residual system into the orientation used for the initial modular selection. Call this character \(\xi\). The preliminary normalization of the equation and removal of scalar inertia signs have already changed the original curve by another character \(\psi\).

The three objects to track are

* \(E\) for the final series and the original \(D=6|\Delta|\).
* \(E_0=E^\psi\), locally scaled as needed, for the lifting problem, the mixed direction and the curve torsion.
* \(E_0[3]\otimes\xi\) for the untwisted Hecke operators at the auxiliary levels.

Normalization depends on the parity of the three-adic valuation of an initial twist. Dropping its unit part keeps both candidate rows and avoids introducing unnecessary bad primes. After this, scalar-restriction signs away from three can be removed independently. A three-adic unit twist of the first row sends \(s,C\) to \(us,u^3C\), preserving \(-C/(3s^3)\). In the second row it preserves the reduction of \(A\) since the unit square reduces to one. These calculations keep the cubic field choice in the Hesse construction unchanged.

## The correct prime order and a sign test

The Ihara pair for every changing prime and the nonzero trace test at \(s=-1\bmod3\) precede the auxiliary list. The other separating prime \(r_0=1\bmod81d_0\) depends on the common multiple \(d_0\) containing all those auxiliary primes and has to follow that list. An earlier ordering made this circular. The old base short sums are unaffected by enlarging \(d_0\). Matching \(d_1i\) with \(d_0i'\) modulo three makes the quotient of representatives a shear in the old group.

Multiplying all Galois traces by \(\xi\) brings the residual matrices to \(E_0[3]\). The three coefficients of the quadratic equation retrieving a deck generator all acquire the same factor, so its specified root does not change. The Frobenius scalar in a signed transfer does change. If the Tate sign of \(E_0\) is \(\delta\) at \(p\), the correct modular summand is \(w'=-\xi(p)\delta\). Its composite transfer has scalar

\[
 p+1-\xi(p)\delta\,t_p^{\rm mod}
        =p+1-\delta\operatorname{tr}\Phi.
\]

The raw selector on that summand is \(\xi(p)\) times the selector in the joint matrices. Using the same sign on both sides fails already at \(p=2\) in the first row. At primes where \(3\mid p+1\) the wrong sign can pass a mod-three trace test. The opposite sign is killed on its new kernel by the full trace factor, without cancelling \(p+1\).

The same bookkeeping at the end sends \(T_l\) to \(\xi(l)\psi(l)a_l(E)\) for every \(l\notin S\). The character \(\xi\psi\) may be trivial even when both twists were necessary in the argument. Its primitive conductor squared divides \(N'\), and twisting the completely depleted series back gives the original coefficients.

## Why imposing equations on the joint column matters

The full lattice at level \(81M\) can be used to prove a vanishing relation and pass it to a summand. The order calculation at three is for the replacements. Including an unprojected lattice as an additional coordinate of the simultaneous action would require a separate proof of its model.

For a target from a different level use its own replacement first. A primitive integral eigenvector in that summand gives a scalar action on a free line on augmentation. The short condition is positive valuation of both primary eigenvalues, realized by stable kernels at finite precision. A pair of exact zero eigenvalues in characteristic zero would contradict \(\mathcal R\mathcal L=3\). The target column after scalar extension is a quotient of a sum of copies of the old column, even when the extending coefficient ring is ramified. The joint local matrix subalgebra then has its column as a stable additive subgroup. This places every dual-number specialization in the required local class.

With all \(S\) framed and the strict local subspaces zero, \(e=e_3=1\) permits \(n-1\) extra variables. At \(r=1\) the local entries have tangent dimension at most \(1+3=4\). At \(r=2\), five variables may be necessary. Adjoin the mixed direction and enough curve digits locally for the equation in the five-variable case. After the mixed direction is used, the two restricted initial forms have shapes

\[
  Y^2+sTX,\qquad cTX+aX^2+bXY+eY^2,\qquad c\ne0 .
\]

If \(s=0\), adding an appropriate multiple of the first to the second gives nonzero \(Y^2\) coefficient. Twice the symmetric matrix has determinant \(-2c^2(e+\lambda)\). If \(s\ne0\), the first suffices. The monic quadratic extends the finite free basis by \(1,Y\). In the inverted quartic case the temporary second branch at two can then be treated by the conjugate norm in the old unramified filtration. Changing the filtration first can destroy the useful appearance of \(T\) in that quadratic.

## Which lattices give which comparisons

At a cubic prime in a subset \(R\), a trace-two test holds modulo three on the full selected exponent-one lattice. Transfer from that full lattice detects divisibility by \(\zeta_3-1\) on the pure exponent-two target. This valuation \(1/2\) is essential. Ordinary residual congruence to two in an unspecified ramified coefficient ring would also admit traces arising from ninth roots of unity. The depth \(v_3(p^2-1)+\max(2,j)\) distinguishes the remaining two branches and supplies their equations through \(j\) digits.

If the actual subset is smaller than \(R\), the distinguishing polynomial vanishes on the full lower parabolic lattice, hence on the augmented replacement. The finite length argument is now applied to that replacement, whose joint action has the local order. It forces vanishing on the upper target to a precision contradicting the algebraic norm of the distinguishing value. This avoids any assertion that a relation vanishing only on a projected lower module transfers to the pure upper lattice.

At the inverted quartic prime the first length test uses \(y\), whose two eigenvalues give orders \(c_0+1,c_0+1/2\). The reusable element is \((1+x_2+x_2^2)D_0\) in the local matrices. No identification of \(y\) with \(x_2\), or compatibility of the chosen polynomial preimage of \(y\) with later maps, is needed. Its module bound can be much larger than its quotient valuation \(c=c_0+1\). The old intersection uses the latter valuation because it is a point on the prescribed quotient.

## Test families

The companion examples vary the normalized cubic data modulo \(3^6\), the inertia case modulo sixteen and the trace witness modulo five independently. At an assigned prime \(p\ge7\), first take \(A=-3,B=2-1728p^3\) modulo \(p^4\). The identity

\[
     1/j=-(B^2-4)/(4\cdot1728)
           \equiv p^3\bmod p^4
\]

makes the residual Kummer class trivial. A unit twist changes the nodal sign via the square class of \(3z_p\) without changing this identity. The node at the double root has two tangent slopes whose squares equal \(3z_p\). For the extra nontrivial inertia examples take \(B=2+p\) instead. The point-count discriminant at five is a nonsquare in each of the four rows, forcing movement of the unique fixed line of an element of order three from the nonsplit local representation.
