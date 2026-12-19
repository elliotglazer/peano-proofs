# A primitive recursive test for an affine domain

Working paper argument, 18 December 2026 UTC. This is for the coordinate presentations in the [finite isogeny criterion](../../editor/08-isogenies.md). A separate [review](f4-review.md) treats the characteristic-two quotient comparison.

**Input.** A prime $p$, a finite extension of $\mathbf F_p$ given by tables or irreducible successive adjunctions, and a finite list of polynomials in finitely many variables with coefficients in it. Let $k=\overline{\mathbf F}_p$ and let $I$ be the ideal the list generates in the polynomial ring over $k$. Include variables for inverse coordinates when necessary. This tests the geometric coordinate ring. It can reject a domain over the original coefficient field.

**Output.** A primitive recursive test for $A=k[X_1,\ldots,X_n]/I$ to be a nonzero integral domain. In the positive case we give an injection into a finite extension of a rational function field, together with a finite ideal comparison proving injectivity. In the negative case we give either an expression of 1 in the ideal or two explicit polynomials outside the ideal with product in it. The test retains the input ideal, so it detects nonreduced rings including embedded nilpotents.

We use [L1 on finite fields and projections](../bounded-words.md), [C1–C2 on factorization and a full-dimensional chart](../components.md), [H1–H3 on homogeneous elimination](../../editor/04-integral-closure.md), and [F1 on affine ideal membership and powers](../../editor/08-isogenies.md). The argument uses only those finite procedures, detailed further here to specify the exact dependence.

## D1. One branch over independent parameters

First use F1 to test $1\in I$ and return its ideal expression if true. Otherwise $X=V(I)$ has a geometric point. Choose a largest subset $t$ of the input coordinates whose projection on $X$ has no nonzero polynomial identity. Reorder the variables as $t=(t_1,\ldots,t_d)$ and $x=(x_1,\ldots,x_r)$. L1 eliminates the unwanted coordinates. A disjunction of conjunctions in $t$ contains a principal open if one conjunction has all its equations identically zero and the product of its inequations nonzero as a polynomial. Otherwise a product of one nonzero equation from each potentially nonempty conjunction is a nonzero identity. This decides independence over all of $k$ and supplies a principal open in the independent case.

For every $x_i$ the projection on $(t,x_i)$ has a nonzero equation
$$
P_i(t,x_i)=0 \text{ on } X,\qquad b_i=\deg_{x_i}P_i>0.
$$
Positivity follows by independence of $t$. These equations need only vanish on the points at this stage. Write $K=k(T_1,\ldots,T_d)$ using fresh formal variables.

The following data from C1–C2 are used. There is a power $q_0=p^e$ with $e\ge0$, a nonzero polynomial $S(T)$, a monic irreducible $R(V)\in K[V]$ of positive degree, and $Q_i(V)\in K[V]$. All coefficients belong to $D=k[T,1/S]$. For every $u\in k^d$ with $S(u)\ne0$, the roots $w$ of $R_u(V)$ give points
$$
 t=u,\qquad x_i^{q_0}=Q_{i,u}(w)
$$
in $X$. Call this subset $Y$. Every such $u$ is attained since $R_u$ is monic of positive degree and raising to a $p$-power is bijective in finite fields. In particular $t$ stays independent on $Y$. No density in $X$ has yet been assumed. If $r=0$ take $R(V)=V$ and retain an open already found in the projection. The case $d=0$ has $K=k$ and the same construction gives one point.

Here is how the cited procedures obtain this input to the kernel test.

1. Factor the $P_i$ in $K[U]$. C1 clears denominators and uses the transformation $a^{m-1}P(U/a)$ for leading coefficient $a$ and $U$-degree $m$ to obtain a monic polynomial. Its total degree bounds the coefficient degrees of every monic factor. The line-substitution proof in C1 is uniform in $d$. L1 therefore searches for factors by finitely many coefficient equations, splitting fewer than $m$ times. The factor test uses algebraically closed constants, so irreducibility persists after any finite extension of the coefficient table.

2. Each irreducible factor has the form $B(U^{p^j})$ with $B$ separable. Take $e$ at least every such $j$. The transformed variable $Z_i=x_i^{q_0}$ satisfies a separable monic polynomial $C_i$ obtained by taking the least common multiple of the corresponding $B$ with **coefficients** raised to $p^{e-j}$. The equivalence of these equations with the original $P_i=0$ on a principal open follows from the factorization and the product and divisibility identities in C2. Over $K$ the variables $T$ need not have $p$-th roots.
3. The algebra on the $Z_i$ modulo their individual $C_i$ has the finite basis of monomials of degrees individually below $\deg C_i$. One specialization preserving separability and leading coefficients gives a finite grid. Choose a linear form in the $Z_i$ separating all grid points by avoidance of finitely many hyperplanes. Its powers up to one below the algebra dimension give a basis by the nonzero Vandermonde determinant at that specialization. In this basis the algebra is presented by one monic polynomial in $V$, with $Z_i=Q_i(V)$.
4. Factor that polynomial by C1. On each irreducible factor reduce each input equation raised to $q_0$, using $x_i^{q_0}=Q_i(V)$ and $t=T$. Either the remainder is zero or it has an inverse modulo the factor. Keep every polynomial denominator and nonzero leading coefficient needed for these finite identities and the earlier steps as factors of $S$, including the inequality defining the initial projected open. On $S\ne0$ every specialization preserves the decisions. Some factor passes every equation, since each such parameter has a lift to $X$ and each lift gives a root of a factor. Choose a passing $R$.

## D2. The semilinear kernel

Let $E=K[V]/(R)$ and write $\xi$ for the class of $V$. This is a field by the univariate Euclidean algorithm. Define the ring map
$$
\psi:k[t,x]\longrightarrow E,\qquad
c\mapsto c^{q_0}\ (c\in k),\quad
t_j\mapsto T_j^{q_0},\quad x_i\mapsto Q_i(\xi).
$$
It is the ordinary $q_0$-th power of evaluation on the symbolic branch in the sense of the equations in D1. If a $k$-linear embedding is desired at the end, compose on the target with the isomorphism to the field obtained by applying inverse Frobenius to every constant of $R$ and leaving $T,V$ formal. This changes the coefficient convention only.

The ideal $J=\ker\psi$ is prime and contains $I$ by the passing reductions. Each $f\in J$ vanishes at every point of $Y$. Indeed the zero remainder modulo the monic $R$ is a polynomial identity over $D$, hence survives every allowed specialization. It says $f(u,x)^{q_0}=0$ there. The converse follows by specializing an inverse of a nonzero remainder off its finitely many denominators. This last implication is optional.

To **compute** $J$, adjoin a variable $W$ for $1/S$. Choose polynomial lifts $\widehat R,\widehat Q_i$ in $k[T,W,V]$ of the displayed elements of $D[V]$ by replacing $1/a$ with $(S/a)W$ for every coefficient denominator $a$. Choose $\widehat R$ monic in $V$. In $k[t,x,T,W,V]$ form
$$
B=(WS-1,\ \widehat R,\ t_j-T_j^{q_0}\ (1\le j\le d),\
                         x_i-\widehat Q_i\ (1\le i\le r)).
$$
Eliminate $T,W,V$ by H3 and call the resulting finitely generated ideal in $k[t,x]$ by the name $B_0$. This is the kernel of the substitution shown in D2 **with coefficients unchanged**. Indeed the quotient by $B$ identifies with $D[V]/(R)$ by direct substitution. This embeds into $E$, since division by a monic polynomial over $D$ gives the same remainder in $K[V]$ and a remainder of degree below $\deg R$ remains nonzero on passing from $D$ to $K$. No further saturation by rational functions is necessary.

For clarity, H3 applied to this presentation homogenizes all the listed generators with one retained variable $h$, uses the variable block to eliminate first, and dehomogenizes the resulting relations. Every affine combination homogenizes to the common maximum degree of its products. A power of $h$ times the homogenized result is therefore already in the generated homogeneous ideal. This proves the converse inclusion after dehomogenization. The argument works for arbitrary finite equations, including $WS-1$.

Apply inverse $q_0$-power Frobenius **on constants only** to each generator of $B_0$. The resulting list generates $J$, since the coefficient automorphism followed by the unchanged-coefficient substitution is exactly $\psi$. Inverse Frobenius is computed in the current finite coefficient field. If step 1 enlarged that field the same rule still applies. Test every generator of $J$ for membership in $I$ by F1. If all pass then $I=J$ and the displayed field embedding proves the domain assertion.

## D3. Construct zero divisors whenever the comparison fails

Take a failed generator $f\in J$ with $f\notin I$. Reduce
$$
1,f,\ldots,f^M,\qquad M=\prod_i b_i
$$
in $k(t)[x]$ by the individual equations $P_i(t,x_i)$. They become $M+1$ vectors on the $M$ monomials with exponents below $b_i$ in each $x_i$. Find a nontrivial linear dependence over $k(t)$ and record the reductions as polynomial multiples of the $P_i$. Clearing all denominators in the dependence and all recorded multiples gives
$$
\sum_{j=0}^M c_j(t)f^j = \sum_i u_i(t,x)P_i(t,x_i)
$$
with polynomials on both sides and not all $c_j$ zero. It is important here to keep every leading factor used for clearing denominators. This proves vanishing of the left side on **all** of $X$, even on parameters excluded from the chart.

Let $s$ be the first nonzero coefficient index. Since $f$ vanishes on $Y$ and $t$ is independent there, $c_0=0$ and $s\ge1$. Put $g=\sum_{j=s}^M c_j(t)f^{j-s}$. Then $f^s g$ vanishes everywhere on $X$, but $g$ is nonzero at a point of $Y$ where $c_s(t)\ne0$. The grid test supplies such a parameter. By F1 applied to $f^s g$, find $m\ge1$ with $(f^s g)^m\in I$. In detail, the ideal $(I,1-Z f^s g)$ has no point and has a computed expression for 1. Substitution of $1/(f^s g)$ for $Z$ and multiplication by a sufficiently large power gives the claimed membership. Here $g^m\notin I$ by the chosen point.

Find the least $1\le j\le sm$ with $f^jg^m\in I$, testing by F1. Then the two explicit nonzero classes
$$
[f],\qquad [f^{j-1}g^m]
$$
multiply to zero. This proves failure of the domain property by finite witnesses. Conversely an actual domain can never fail the comparison. The empty product case $M=1$ also works.

## D4. Arithmetic verification and examples

In D1 the number of coordinate projections is bounded by the number of subsets of the input list. Each elimination uses the finite degree and pivot loops of L1. C1 places explicit coefficient-degree bounds on all attempted factorizations, C2 uses products of given univariate degrees, and D2 uses just one extra affine elimination and inverse Frobenius on finite constants. The multiplication matrix in D3 has $M$ rows. Each univariate reduction decreases the exponent in that variable, without raising any other $x$-degree. The power $m$ comes directly from the ideal expression in F1. Consequently each numerical loop is bounded by the input or a previously computed primitive recursive quantity. Negative ideal tests use monic remainders stable over further coefficient extensions. The field argument on the positive side checks the product of any supplied pair by ordinary univariate multiplication and division. This describes a primitive recursive decision procedure with correctness proved by finite arithmetic operations and bounded histories, suitable for the intended $I\Sigma_1$ use. No independent formal arithmetic derivation is claimed.

* **Pure inseparability with non-prime constants.** In characteristic two take $\alpha^2=\alpha+1$ and $I=(x^2-\alpha t)$. With $t$ as parameter take $q_0=2$, so $\psi(t)=T^2$, $\psi(x)=\alpha T$. Before inverse Frobenius on coefficients the eliminated ideal is $(x^2-\alpha^2t)$. After the correction it is $I$. Omitting that correction would reject a polynomial ring.
* **An embedded nilpotent.** For $I=(x^2,tx)$ the geometric set is one line. The computed chart ideal is $(x)$. The element $x$ is outside $I$, and its square is zero modulo $I$. A geometric irreducibility test alone would accept this ring.
* **Two components.** For $I=(x(x-t))$, taking the branch $x=0$ gives $J=(x)$ and the two nonzero classes $x,x-t$ multiply to zero. Even if the extra component lies entirely over an excluded parameter, as for $I=(tx)$, clearing denominators on **both** sides in D3 recovers $t$ as the second factor.
* **Extension of constants.** In characteristic two $I=(x^2+x+1)$ defines a field over $\mathbf F_2$ but splits over $k$. A chart ideal is $(x-\alpha)$, where $\alpha^2=\alpha+1$. The coordinate ring over $k$ is rejected.

The presentation is finite and explicit. The test by itself supplies neither presentations for unspecified group schemes nor any bound on the degrees or number of possible covering maps.
