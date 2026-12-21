# Finite mixed cubic calculation

## Starting point

The problem is the positive occurrence in MI 25.7, first base
\(M_1=C/A^2\). I separated it from the later substitution of
exponent one and the change of base at three. All products of
residue characters are first reduced to their primitive conductors.
Let the split product be \(P\), the nonsplit product \(R\), and put
\[
       M=M_1P,\qquad C'=MR^2,\qquad N=MR=M_1A.
\]
The principal group used in the period criterion has modulus \(N\).
Its generators need not lie in the kernel of any supplementary
character at \(M_1\). They lie in the kernel of the projective
labels because their residues are central. The observed frequency
is \(1/R\). If a larger period \(N\) is used, the frequency index
must instead be \(M\).

The new scalar list in the compact comparison consists of
\(\xi\chi\) for all unit characters on \(R\). The Fourier
coefficients of the untwisted member of this list are those of the
primitive \(V\otimes\xi\). Multiplying the original coefficients
by \(\xi(n)\) would erase the new degree-one factors at \(P\).
At \(R\), both cubic characters remain nontrivial after any
prime-field scalar twist. At the separate good correction primes
the numerator of the good root quotient uses the determinant
\(\kappa\delta\chi^2\) of the new scalar row.

## Local computation

The six-dimensional induced term comes from a torus of order eight
and the four-dimensional one from the line character of order two.
At a nonsplit prime the inertia order on the original field is
three. Thus restrictions of the two inducing characters to
inertia on their own fields are trivial, also after the split
twist. On the six cosets the inertia orbit lengths are \(3,3\).
On the four lines they are \(1,3\). In particular the sum of
residue degrees on each field is two and the difference of the sums
at ramification index three is one. The signed Frobenius determinant
factor is one because the virtual invariant space is zero.
The ordinary one-dimensional normalized Gauss factor has total
exponent zero and the quadratic-field factor has exponent one.
This avoids the ramified linear case of the more general local
computation. It also avoids imposing any nonabelian analytic
continuation assumption to identify the quotient.

At a nonsplit prime the CRT scale is \(c_p=(R/p)^{-1}\), and
\(M c_p^{-2}=C'/p^2\) in the residue field. The one negative
Fourier sign at every such prime includes two, even though
there is no nonprincipal multiplicative character at two. The
common sign-adjusted scalar disappears in the lower shear because
\(W_M^{-1}\) is a positive multiple of \(-W_M\).
Dropping the minus sign on the inverse would negate the lower
shear calculation in weight one.

## Mixed generators

There are \(\prod_{p\mid R}(p-1)\) actual periodic functions.
The split induced basis requires no further analytic generators.
For the row \(i\) choose \(\sigma_i\) by CRT with split reductions
\(I\) or \(S U_x\), and identity at \(M_1R\). For any lift
\(\gamma\in\Gamma_0(M_1)\) sort the split coset to \(i'\).
The matrix \(\sigma_i\gamma\sigma_{i'}^{-1}\) is in
\(\Gamma_0(M)\), acts with the prescribed nonsplit reduction,
and the split monomial coefficient is the character of its
lower-right entry. A unit upper-left pivot can be arranged
simultaneously at every nonsplit prime by one row addition.
Four elementary shears suffice for the resulting diagonal. This
gives at most seven shears and at most six Fricke defects.
One normalized error is paid at each actual suffix. The extra
split slash is treated through its argument, so a large lift
increases the compact box without introducing a product of
uncontrolled operator norms.

In characteristic zero, extending invariant periods from the
principal group to \(K\) averages over its finite quotient. This
can divide by three and is legitimate only before returning to
the selected integral lattice. The restriction of the full
product to \(J\) need not be irreducible. Use the equivariant map
into the induced module over \(G\) before applying irreducibility.
The identity component of the projected image uses
\(\mu_t=\nu(d_t^{-1})=\xi(t)^{-1}\) on every good operator.
This is an exact multiplier over the coefficient field. It
becomes one at the selected residue place.

## A failed shortcut and its repair

A triangular Hecke list gives the formal coefficient rule, but
its entries can have different residues even at a principal
level. For \(N=105\), \(t=2\), take the long representative
\(\alpha=\operatorname{diag}(2,1)\) and
\(u=\left(\begin{smallmatrix}1&0\\105&1\end{smallmatrix}\right)\).
The kernel match for \(\alpha u\) is
\(\rho=\left(\begin{smallmatrix}1&105\\0&2\end{smallmatrix}\right)\).
The correction is
\[
       \alpha u\rho^{-1}=
            \begin{pmatrix}2&-105\\105&-5512\end{pmatrix}.
\]
Its diagonal modulo \(105\) is \((2,53)\), neither central sign.
Thus this list fails the correction-permutation condition in the
period criterion. The small test uses these numerical levels to
exercise the matrix identity, without claiming a lift of conductor
\(C\) realizing the example.

Use the long representative corrected on the left by
\(\beta_t\equiv\operatorname{diag}(t^{-1},t)\pmod N\).
This gives the common residue \(\operatorname{diag}(1,t)\)
on every entry of the actual list. To compare a whole word
with its exact Fourier expression, process from right to left.
Given the accumulated determinant-one correction for a suffix,
sort the next letter acting on that correction by its kernel
modulo the next prime. The new correction is integral of
determinant one. Its lower-right entry modulo \(N\) acquires a
factor \(t\) exactly when the triangular output letter is long.
The total correction is diagonal modulo \(N\) and has exactly the
product of the long character multipliers. This works with
repetitions, where matching just the kernel modulo the product
of all the letters would require a different argument.

The error for each word occurrence is therefore a single
transformation defect evaluated at the resulting triangular
argument. A denominator-cleared field norm of the formal first
coefficient bounds it from below. The denominator can be large
away from three. Retaining all the conjugate bounds avoids
assuming that a unit at a chosen finite place has complex
absolute value at least one.

## Choice order

Form the full finite field, period, Hecke and projection data.
Obtain the lower bound and the requested observation tolerance.
Run the parameter part of the vector period criterion. Add
the observation-correction matrices at their explicit images
of the strip to the generator and mixed-equation demands.
Choose the compact scalar lists, including every necessary good
auxiliary prime and its character group, after these bounds.
The joint graph selects a single numerical test over this list.
The conclusions are finite rank statements. This method does
not infer an exact global transformation of the original
functions from finitely many approximate tests.
