# Computing components of constructible matrix groups by finite operations

Working proof, 18 December 2026 UTC. This addresses the use of finite irreducible components in `SeminaireExp3Component.lean` for explicitly given subgroups. It supplements [the word and Frobenius argument](bounded-words.md), whose conventions and numbered steps are used below.

**Claim.** Let $G\subseteq {\rm GL}_n(k)$ be given by a finite Boolean combination of polynomial equations over $k=\overline{\mathbf F}_p$, with the promise that it is a group. There are primitive recursive procedures giving equations for a closed irreducible normal subgroup $H$ and representatives of a finite disjoint decomposition $G=\bigcup_i g_iH$. These cosets are closed in $\operatorname{GL}_n$ and are the connected and irreducible components of $G$. An effective bound on the number of components is derived below. In particular every such constructible subgroup is closed. The proof uses no termination principle for unrestricted descending chains of closed sets.

All geometric claims here concern points over finite extensions with common embeddings, as in L1. The topology statements needed for the reduction have a finite meaning. A separation of $G$ by relatively closed sets with finite equations can be checked by projection. A polynomial nonzero somewhere on an irreducible piece can be simultaneously avoided with any finite list of others each nonzero somewhere. The same product test excludes even a proposed separation by two arbitrary common zero sets, since one offending polynomial from each would suffice.

## C1. Bounded factor test over a rational function field

Let $t$ be a finite tuple of independent indeterminates, $K=k(t)$. A polynomial in $U$ over $K$ can be factored into irreducibles by L1 and finite field arithmetic. Here is a uniform degree argument.

Clear denominators. For a polynomial $P(t,U)$ of positive $U$-degree $m$ with leading coefficient $a(t)$, the polynomial
$$
Q(t,U)=a(t)^{m-1}P(t,U/a(t))
$$
is monic and has polynomial coefficients. Factoring one gives a factorization of the other over $K$. Let $D$ be the total degree of $Q$. Each monic divisor in $K[U]$ has coefficients in $k[t]$ of degrees $\le D$.

To prove the bound, consider any pair of complementary monic divisors, and choose $c\in k^{|t|}$ off all the denominators in their coefficients by the grid. Substitute $t=c+\lambda y$ with $y$ a tuple of indeterminates. Over $L=k(y)$ the divisors now have coefficients in $L(\lambda)$. By the univariate primitive polynomial argument below, their coefficients lie in $L[\lambda]$. Their degrees in $\lambda$ are at most $D$ by multiplication of polynomials over the domain $L[U]$. A substituted coefficient $r(c+\lambda y)/s(c+\lambda y)$ with $s(c)\ne0$ has its coefficient of $\lambda^j$ given by formal division at zero. This is a polynomial in $y$ of degree at most $j$, by the recurrence using powers of $s(c)^{-1}$. Evaluation at $\lambda=1$ now shows that $r(c+y)/s(c+y)$ is polynomial of degree at most $D$. Translate back to $t$.

For completeness, in $L[\lambda][U]$ take primitive parts by clearing denominators and removing a coefficient gcd using the Euclidean algorithm. The product of two primitive polynomials $f,g$ is primitive. If a nonconstant polynomial $b(\lambda)$ divided all its coefficients, reduce modulo $b$. The reductions satisfy $fg=0$ and $g\ne0$. Starting with $h=g$, eliminate the leading coefficient $a$ of $f$ as follows. If $ah=0$, delete the leading term of $f$. If $ah\ne0$, replace $h$ by $ah$, whose degree drops because the leading coefficient of the product $fh$ was zero. The invariant is that the current $f$ annihilates $h$, and every deleted coefficient annihilates $h$. The sum of degrees decreases, so eventually a nonzero $h$ is annihilated by all original coefficients of $f$, contradicting their Bézout combination $1$. This proves primitivity. The product of the two primitive parts is a scalar multiple of the monic polynomial $Q$. That scalar is a polynomial in $\lambda$ by the leading term and is a unit by primitivity. Thus the leading coefficients of both primitive parts are units, proving the assertion about the monic divisors.

L1 can therefore test for a proper factor of any specified degree by unknown coefficients of polynomial degree $\le D$ in $t$, equating coefficients of the product. It supplies such factors over finite extensions if the test passes. Repeated splitting takes fewer than $m$ successful steps. The bound above applies to all monic subfactors of $Q$. Every negative factor test ranges over coefficients in the full algebraic closure. This last condition ensures that subsequent finite extensions of constants preserve the irreducibilities just proved.

## C2. A full-dimensional irreducible subset

Take a nonempty constructible $X\subseteq k^N$ and $d=d(X)$. Fix $d$ independent coordinates $t$, and call the other coordinates $x_i$. L2 supplies one equation $P_i(t,x_i)=0$ per other coordinate with nonzero leading coefficient in $t$ and positive $x_i$-degree $b_i$. Thus away from the zeros of a specified nonzero polynomial in $t$ there are at most $\prod_i b_i$ points over a given $t$. The projection of $X$ contains a principal open in $k^d$ by L2. We shall find an irreducible constructible subset $Y\subseteq X$ whose projection still contains such an open.

Work over $K=k(t)$. At each step a finite list of nonzero polynomials in $t$ may be required to stay nonzero. Restricting the open by all these conditions leaves a nonempty open by the grid. In particular we may specialize any displayed finite list of rational identities over $K$ away from its denominators. A univariate Bézout identity over $K$ preserves coprimality there.

Use C1 to factor each $P_i$ over $K$. Each distinct monic irreducible factor is $D(U^{p^j})$ with $D$ irreducible and $D'\ne0$, by extracting common powers of $p$ from exponents until the derivative is nonzero. Then $D$ is separable by univariate gcd. Take $e$ to be the largest such $j$ over all factors, using $0$ for an empty list. Set $z_i=x_i^{p^e}$. For the indicated factor the corresponding equation for $z_i$ is
$$
 D^{[p^{e-j}]}(z_i)=0,
$$
where only the coefficients are raised to that power. This new polynomial is separable by the coefficientwise image of a Bézout identity. For each $i$ take the monic least common multiple $B_i$ of these polynomials. It is separable, since the lcm of two separable polynomials is a product of coprime separable factors by division by the gcd. The equivalence of the original equation and $B_i(z_i)=0$ holds on the restricted open. Preserve the divisibility identities between each factor and the lcm and between the lcm and the product. Raising to a $p$-power is bijective on the constants of each finite field and therefore on points in $k$.

Form the finite algebra
$$
A=K[Z_i:i]/(B_i(Z_i):i).
$$
It is given by ordinary reduction on monomials of individual degrees below $\deg B_i$. These monomials are a basis by independent monic division in the variables. Write $b=\prod_i\deg B_i$. There is a linear form $\theta=\sum_i c_i Z_i$ with $c_i\in k$ for which $1,\theta,\ldots,\theta^{b-1}$ is another basis. To see this, choose one value of $t$ in the restricted open, preserving the Bézout identities for the derivatives. The specialized grid of $b$ distinct tuples of roots lies in a finite extension by splitting the $B_i$. Take the $c_i$ so that the values of the form on these tuples are distinct, by avoiding finitely many nonzero linear equations. Evaluation on the tuples gives an invertible Vandermonde matrix for the powers. Hence the determinant of their coordinates in the monomial basis is nonzero at this specialization and over $K$. This includes the case $b=1$.

By finite linear algebra, obtain
$$
A=K[V]/(R(V)),\qquad Z_i=Q_i(V),
$$
with $V$ standing for $\theta$ and $R$ the monic relation of degree $b$. Both inverse substitutions, their defining relations and their compositions are finite polynomial identities after reduction. Preserve these in all further specializations. Factor $R$ over $K$ by C1. For each irreducible factor $R_\nu$, test every atomic polynomial $f(t,x)$ in the formula for $X$ by expressing $f(t,x)^{p^e}$ in $t,z$, substituting $Q_i(V)$ for $z_i$, and reducing modulo $R_\nu$. A zero remainder gives an identity. A nonzero one is invertible modulo $R_\nu$ by the Euclidean algorithm. Restrict the open using all the resulting division and inverse identities. On this open an atomic equation is therefore either always true or always false on each factor, and the same holds for the Boolean formula.

At least one factor passes. Indeed, at any point of the restricted open there is a point in the fiber of $X$ by the initial projection condition. Its $z_i$ lie on the grid, so its value of $\theta$ is a root of a factor. Fix one passing factor. Let $Y$ be the constructible set given by the restricted open, $R_\nu(V)=0$ and $x_i^{p^e}=Q_i(V)$ for some $V$. Every point belongs to $X$ and every $t$ in this open has a lift, by splitting a monic polynomial and taking unique $p$-power roots. Hence $d(Y)=d$.

For any further polynomial $f(t,x)$ the same reduction modulo $R_\nu$ tests vanishing on $Y$. A zero remainder vanishes throughout the chosen open. Indeed division uses a monic divisor and substitutions with denominators already removed from the open. A nonzero remainder has an inverse, requiring at worst a further restriction of the open to guarantee nonvanishing. A finite collection of such restrictions has a common point. This proves irreducibility by the product test, including over later extensions of the constants.

## C3. Product, dimension and translation

The product test used in L2 suffices for its equal-dimension result even if the larger set lacks a rational parametrization. All cancellations there are justified by the implication that if a product vanishes everywhere and one factor is nonzero somewhere, the other factor vanishes everywhere. A rational image without poles inherits the test by clearing denominators. A Cartesian product of two sets with this test also has it. Given a finite list of polynomials each nonzero somewhere on the product, choose for each a witness pair. Holding the second coordinates separately fixed, find a common first coordinate by the test on the first set. Fix that common coordinate and apply the test on the second set.

An invertible linear change of coordinates preserves $d$ on an irreducible constructible set. For one direction take $d$ independent original coordinates $t$ and equations for the others of degrees $b_i$, with common leading coefficient $r(t)$ and coefficient degrees bounded by $C\ge 1$ as in L4. Multiply all monomials of degree at most $N$ in the new coordinates by $r^N$. Expansion and reduction give a spanning list with at most $(\prod_i b_i)(1+(C+1)N)^d$ entries, exactly as in the second reduction of L4. If $d+1$ new coordinates were independent, take $N=(d+1)m$ with $m>(\prod_i b_i)(1+(C+1)(d+1))^d$. The monomials of individual degrees at most $m$ in these coordinates yield a nontrivial relation after cancellation of $r^N$ by the product test. Apply the same argument to the inverse change. In particular a fixed left or right translation of matrices preserves the dimension of an irreducible subset.

## C4. Obtain the subgroup and bound its index

Apply C2 to $X=G$. For a point $y\in Y$ let $U=y^{-1}Y$, so $1\in U$ and $d(U)=d(G)$. Then $U^2$ is irreducible by C3 and $U\subseteq U^2\subseteq G$. By the equal-dimension argument every identity on $U$ holds on $U^2$. Use the stabilizer proof L3 for the single letter $U$. The space $I_D$ can be computed here by L1. For example, impose the vanishing test for a candidate coefficient vector by projecting the existence of a counterexample and taking its complement. Grow a basis by asking for a vector outside the current span, at most the number of monomials of degree $\le D$ times. Once a finite-extension vector is selected, the tests continue over the full algebraic closure. This gives the closed subgroup
$$
H=U^{-1}U\subseteq G .
$$
It is irreducible by C3, and $d(H)=d(G)$ since $U\subseteq H$.

For each maximal-size independent coordinate set $t$ of $G$ take the positive degrees $b_i(t)$ of its other-coordinate equations as in C2. Then
$$
[G:H]\le \sum_t \prod_i b_i(t).
$$
Indeed each left coset has the full dimension by C3, and thus has at least one such independent set $t$. For a given finite list of distinct cosets assigned to the same $t$, choose a common value lying in all their projected principal opens and avoiding zeros of the leading coefficients. The fiber of $G$ there has at most $\prod_i b_i(t)$ points. Distinct cosets give distinct points of that fiber. The bound follows by summation, applied just to any proposed finite list exceeding it. We can enumerate representatives by repeatedly using L1 to find a point outside the currently known cosets whenever one exists.

Each coset is closed in $\operatorname{GL}_n$ since $H$ is. Their finite union is closed there. In $G$ each coset is also open by the finite closed complement. Each coset is irreducible, hence connected, and a connected subset cannot meet two of them. These cosets are therefore the components of both kinds. Conjugation preserves the identity component, giving normality.

## C5. Scope

All uses of rational functions in C1–C4 are finite numerator and denominator operations. Matrix reductions have specified finite dimensions. Tests by L1 take only finitely coded coefficient tuples with branch bounds as given there. The number of steps in each splitting, basis computation or coset selection loop is bounded before the loop starts. Successive coefficient growth can be bounded by iterating the previous primitive recursive one-step bounds. The proof identifies the required bounded checks and witnesses for an arithmetic translation. It is a paper argument, with no formal arithmetic proof claimed.

In particular LL from [the Frobenius argument](bounded-words.md) works on $H$ without a rational parametrization by using C3 for irreducibility of images and cancellation. Applying this requires an endomorphism preserving $H$ with the indicated power condition. There is no assertion here about arbitrary abstract subgroups, closure of an infinitely presented group, scheme smoothness, or giving $H$ defining equations over a specified smaller field.

