# Arithmetic notes on the determinant reduction

This record accompanies `i-determinant.tex`. The scope and source audit are in `i-review.md`. The parameters can be nonstandard.

## Simultaneous choices

At a given comparison one needs the tuple on the whole list of modules, its intertwinings at every change, and the specified scalar target at the same time. For instance the sets
\[
    \{(0,0),(1,1)\},\qquad \{(0,1),(1,0)\}
\]
have identical one-coordinate projections and empty intersection. Replacing a joint condition by marginal conditions loses the conclusion even for two bits.

Three ways to make choices in restricted induction are useful here.

1. For an existential test with primitive recursive matrix, existence of a numerical list through position \(i\) with its verification records is \(\Sigma_1\). Use induction on that formula with the pole hypothesis outside the induction formula.
2. For a universal test on a fixed finite array, maximize the length of a distinct list of failing candidates supplied with witnesses. Existence of a list of length \(j\) is \(\Sigma_1\). If \(L\) bounds the lengths, induct under the assumption of no maximum on \(i>L\lor\exists j\,[i\le j\le L\land R(j)]\). Success at \(L\) contradicts the assumption. Marking this list leaves exactly the successful candidates. With cross constraints the candidates must already be tuples.
3. Use a fixed number of such passages with the previous arrays as parameters. A variable-length recurrence is justified by positive finite transitions after every successful prefix or by a previously fixed entire array. The preceding argument gives no arbitrary collection of unbounded \(\Pi_1\) witnesses.

At each base level record the good generators outside the common bad set, the pure conditions, the selected norm kernels, the fixed Fricke sign and both systems for the inverted two-primary type. The good integral polynomial identities of b13is:good are common to the levels. A scalar sequence prescribed independently would not automatically satisfy them. Use either an already realized residual system or the tuple with an extra action giving the residual traces. This is how late all-label tests can be imposed on the fixed base choices.

The additive span \(A\) in b05:igspan is a subring of the product with the indicated opposite rings. Reducing it means \(A/\ell A\). For example the unital subalgebra \(\{(x,y)\in(\mathbb Z/\ell^2)^2:x\equiv y\bmod\ell\}\) has \((0,\ell)\) zero on ambient reduction and nonzero on relative reduction. The small field quotient and the simultaneous additive generation in b05:igselect use relative reduction. After lifting, the additional trace gives the scalar in the very same combination.

## Precision before and after the auxiliary primes

Take \(m\) bounding the full base ranks by \(2L^2\), adding for sums. The polynomial in the length argument is padded to this bound. The branch at a cubic prime \(p\) is fixed at \(v_3(p^2-1)+2\) original digits and at \(v_3(p^2-1)+\max(2,j)\) for equations to \(j\) digits. Once all base systems are fixed in a common splitting field, the least wrong \(R\) is a bounded minimum over an already computed Boolean array. For \(U=U(R)\) the target at \(R\) satisfies the component equations for \(U\), and \(U(U)=U\) supplies the initial entry at \(U\). The scalar separator kills the whole lower parabolic lattice. Its support and the bound \(k_*\) for separation digits precede the auxiliary primes. In a field of index \(e'\), the final demand is \(me'k_*\) in uniformizer units. An eigenvector used to detect an operator relation must have a unit coordinate.

For the terminal curve the last demand is \(mK\). Each addition has two earlier demands,
\[
     1+m(c+\textstyle\sum_{j<i}\lambda_{p_j}),\qquad
     1+\lambda_{p_i}.
\]
Here \(\lambda_3=1\), otherwise \(\lambda_p=1+v_3(p+1)\). For the inverted case use both tests on a common module. With \(B=\sum_{p\in S\setminus\{3\}}v_3(p^2-1)\) their orders are bounded by \(B+1,B+1/2\). Take \(F(B+1,m(B+2))-1\) for the first entry bound. The fixed product at the formal point costs only \(B+1\). The temporary \(y\) need not have any prescribed value on a separate target.

Writing \(K_0(u)\) for the function in b05:ijF, the recurrence gives
\[
  b_i=\max(2b_{i-1},K_0(u_i)),\qquad
  h_j=1+\max(2^j b_0,\max_{1\le i\le j}2^{j-i}K_0(u_i)).
\]
Use the maximum over the required comparisons, three digits and the independent test orders. The spaces and identifying dimension were computed at residual level, so this number precedes every \(q\equiv1\bmod3^{h+1}\). Fix one simple residual root at each such prime on the common action. Fix the deck group and choose the prime satisfying all enlarged label congruences. The support bound of b05:ijrepr now uses the actual enlarged levels and their additive ranks. It persists under coefficient increases. A later Frobenius representative on a larger field is used to verify a relation and imposes no new condition on the earlier auxiliary list.

For 81 the additive length in b26k:eightyone uses \(m_{\rm add}=c'|\Delta_Q|\max L^4\) after \(Q\). For 243 use the actual selection to choose the projector bound \(b\), then \(J=h+b+3\max(h+b,2)\). Take \(s=d_T+2\) in the chain for 243 and \(s=2\) for 9 and 27. The different exponent of the chart extension must precede the subsequent torsion splitting fields. Substituting either \(m_{\rm add}\) or \(J\) in the first recurrence creates a dependency on its own output. The much larger finite algebra bounds for polynomial preimages also stay out of b05:ijh.

## Local equation

Work over an unramified coefficient ring. A ramified target field is a coordinate. Adjoin the curve through \(h\) digits and the mixed lift over \((\mathcal O/9)[\epsilon]/(\epsilon^2)\) in a common frame locally at three. The second specializes at zero to the curve modulo nine. Identify the two reductions before subtracting scalar values. The fixed exponent 38 for producing the mixed lift has a different role from the chosen \(h\).

The stable column over the entry algebra is a subgroup of the sum of the input columns, so the stated order and dual hypotheses pass by the finite table arguments. In relative cotangent dimension five there is a square-zero entry \(Y\bmod3\) and a forbidden \(X\)-direction over the dual numbers modulo nine. The centered lifts have mixed images multiples of \(\epsilon\), a unit multiple for \(Y\). The shear of the other variables by \(Y\) leaves the forbidden \(X\)-assignment unchanged. A relation has constant divisible by \(3^h\), linear coefficients divisible by three and \(Y\)-coefficient divisible by nine. Thus neither \(TY\) nor \(T^2\) remains in the initial form, while \(TX\) survives in some relation by the forbidden direction.

The monic combination with nonzero \(TX\) has discriminant at \(Z=0\) equal to \(X(\alpha X+\beta T)\), \(\beta\ne0\). In a squared-norm identity the first nonzero coefficient in the other variables would have odd \(X\)-order. This excludes zero divisors degree by degree. It would fail for \(Y^2+TX\) after setting \(T=0\), or for \(Y^2-X^2\) without the \(TX\) requirement.

For a surviving element at \(u\) the norm is detected in degree at most \(g_0(u-1)\), with \(g_0=4^a2^b\). The filtered multiplication calculation of a formal identity at order \(L\) uses \(L+a+b\) digits on a polynomial representative. No curve origin at \(L=mh\) is asserted. For the inverted factor first reduce the polynomial lift modulo \(\pi^2+3\pi+3\). The norm of \(w_0+\pi w_1\) has order \(\min(2v_0,1+2v_1)\), since the two orders differ in parity and \(1+v_0+v_1\) is strictly larger than the minimum. Survival implies \(\min(v_0,1+v_1)<u\), so the new bound is \(2g_0(u-1)\). Discarding high powers of \(\pi\) first can change ordinary coefficient digits, as \(\pi^4=9(1+\pi)^2\) illustrates.

Project the local generators and equation back to the original local action. Surjectivity follows by generation with the same entries. A strict global tangent class is measured on the original joint action, without assuming a global mixed representation. Each deck element is the unique near-one root of \(u z^2-t(\sigma\iota)z+v\), whose derivative is a unit. Vanishing of trace variations therefore kills deck variations. The extra generator count is \(n-1\) after charging frame centralizers. Together with the four free parameters at three the count is \((n-1)+3(t-1)+4=n+3t\). The rank cost \(2g_0\le2\cdot4^t\) covers the temporary inverted factor.

## Cusp lifting and use of the determinant

The general operation of reducing the kernel of an integral matrix can miss elements of its modular kernel, as the single equation \(\ell x=0\) shows. In the coset presentation there is a separate reason for surjectivity. Adjust correction values by a vertex potential to make the \(s=S\) edges zero, then write the \(r=ST\) edges as \(x_\omega-x_{\omega r}\) using their cycle sums. This works also for cycles of length one since stabilizers are killed. Each cusp \(C\) has defect \(\sum_{\omega\in C}(x_{\omega s}-x_\omega)\). The column of \(x_\omega\) is the difference of the two corresponding cusp unit vectors. This is an incidence matrix of a connected graph because the two permutations \(s,sr\) generate a transitive action. Any integral lift of a modular solution has defects divisible by the modulus and summing to zero. A tree flow from leaves to root corrects all defects by multiples of the modulus. The natural map is therefore onto. This independently justifies passage of the polynomial to the full parabolic table. It does not purport to lift the marked eigenspace.

On the final augmentation take all traces in a single group. At 81 multiply the joint trace at \(p\) by \(\xi(p)\), changing the target to \(\psi(p)\xi(p)a_p\). The adjustment is trivial on \(Q\) by \(q\equiv1\bmod3\). In the five-adic comparison an original good prime in the determinant list can have occurred in the companion level and thus be bad earlier. Take an arbitrary lift of its Frobenius on the whole tuple. Only the final augmentation and curve target need the unramified identity there.

Apply the characteristic polynomial of the sum of squared differences on the integral parabolic lattice. Squaring the cusp characteristic polynomial via periods is useful for deducing the cusp kernel. Merely knowing a square identity would not suffice to transport the unsquared polynomial as an annihilator, as a nilpotent Jordan block of size two shows. Here b04:isper explicitly gives the direct sum and integral operator identities. The direct parabolic polynomial avoids this issue entirely. It evaluates at the target to the signed determinant, yielding \(\ell^K\mid\Lambda\) at last demand \(mK\). The entry estimate is strict, including the contradiction for an empty determinant.

Individual singular operators need not have a common kernel. Commuting operators with vanishing sum of squares need not either. On the cusp side self-adjointness for the positive pairing resolves the second problem. A nonzero image has a strict positive lower bound, and all remaining nonnegative terms can be approximated on a single list. This gives one vector on the entire original prime list. For each additional good \(p\), including a good five, the span comparison at its own exponent makes this same rational vector satisfy the missing equation. This last step does not require a single field for all \(p\).

## A conditional finite consequence

Conserve \(\forall Z\exists b[Z\notin\mathcal D\lor P_3(Z)\lor\operatorname{Bad}(Z,b)]\) with the analytic hypothesis discharged. An unbounded search for a valid bad record, justified on determinant failure by this implication, need not itself be an explicit primitive recursive algorithm. The proof gives an external witnessing result via passage to PRA and a finite list of terms in the substructure generated by \(Z\). If a finite list were insufficient, compactness would give a model and a counterexample \(Z\) avoiding every term. Quantifier-free induction still holds in its generated substructure, since the first failure up to a proposed endpoint is found by a primitive recursive function. This contradicts the PRA sentence. The first successful term on a fixed finite list therefore gives a primitive recursive function \(f\). It suffices to exclude bad records of code at most \(f(Z)\) at the chosen argument. No actual bound from this argument has been calculated. Existence of the function proves neither the bounded exclusion nor absence of all signed records.

## One-digit residual criterion in the later assembly

The new b05:irone can replace \(P_3\) on the left of the conditional failure argument. Its matrix stacks \(\mathcal P-1\) on the initial ordinary level with \(T_p-\xi_0(p)a_p\) modulo three, before the marked replacement. In the inverted arrangement the nonzero projector image must be included. At 81 the ordinary factors are \(3,1\) in the order \((1,0,4),(0,-1,0)\), and \(\xi_0=\psi\xi\) includes the modular sign. Taking one projected kernel v gives the same primary selection over any larger list once the good equations have been propagated. The converse passage from a nonzero primary image to a nonzero common kernel uses a longest nonzero product of the commuting nilpotents. Its length is below the sum of their nilpotence bounds. No simultaneous lift of prescribed exact individual eigenvalues is needed.

To propagate a single residue vector there are two choices. Use b05:irspan and b05:irfour at \(a=h=1\) with b05:ireight to obtain the advertised small cutoff. Alternatively enlarge the residue list initially to include b05:igselect for the full ordinary level and one additional twisted residual action, excluding \(D\). The paired span gives all scalar identities by applying it to that one vector. This second route proves the implication using the larger list without relying on the smaller trace dimension bound.

Elimination either gives a normalized nonzero vector or an explicit left inverse of the stacked matrix. Dropping a prime whose kernel already contains the current subspace preserves every subsequent intersection. At most the number of columns many prime blocks remain. The passing case proves \(P_3\). On failure the proof of \(\mathcal A\Rightarrow\mathcal K\) alone supplies a term \(f_0\) for a bad record by the external PRA argument. This supplies the two outcomes of b01:iseed. It leaves universal nonvanishing of the initial kernel open.
