# Separating a full-dimensional piece by one more coordinate

Let $k=\overline{\mathbf F}_p$ and let $H\leq\mathrm{GL}_n(k)$ be given inside the invertible matrices by
a Boolean combination of polynomial equations whose degrees sum to at most $D$. There are explicit
primitive recursive functions $C(n,D)$ and $J(n,D)$ such that the component of $H$ has index at most
$J(n,D)$ and is cut out inside $\mathrm{GL}_n$ by at most $(C(n,D)+1)^{n^2}$ equations of degrees at most
$C(n,D)$. The argument gives a field formula for membership, with a fixed number of quantifier blocks
even when $n,D$ vary. No rational parametrization of the component is required.

Use the coded field, the product property and the lemmas `qe`, `closed-group` and `dimension` of
[the manuscript](../transfer.tex). The latter two give closure by the vanishing space of bounded degree
and the dimension $\delta$ with its fibre, union and overlap rules. See also
[the arithmetic details](Dimension.md). We work throughout with coded finite objects in $I\Sigma_1$.

## 1. A numerical bound for one elimination

Count a polynomial test once even if used many times. Give a list of atoms cost at most $b\ge1$ if the
sum of $\max(1,\deg P)$ over its polynomials is at most $b$. All Boolean combinations of these atoms can
share one table of signs. Degrees here are total degrees in the coordinates still treated as variables.
Put
$$
 r=b^2+b+1,\qquad c=b(b^2+1)+1,\qquad
 E(b)=b(b+1)+2^{b+r+c+1}r b^2 .
$$
A single list of cost at most $E(b)$ suffices for all existential projections in one coordinate $t$ of
those combinations, and for all their generic truth values along $t$. A superscript $[j]$ on $E$ denotes
$j$ successive applications, starting with the identity at $j=0$.

Indeed, at fixed remaining coordinates a sign pattern asks for $P_i(t)=0$ for some of the polynomials and
$R(t)\ne0$, where $R$ is the product of the others. The pattern occurs exactly when
$$
                 R^b\notin (P_i)_i\subseteq k[t].
$$
For the zero ideal this is the ordinary nonzero polynomial test, including when there are no equations.
Otherwise the monic gcd has degree at most $b$. If all its roots are zeros of $R$, it divides $R^b$ with
all multiplicities, and the converse follows by evaluation. Successively applying univariate Euclidean
division gives the gcd and its expression in the ideal.

In case of membership one may write $R^b=\sum U_i P_i$ with $\deg U_i\le b^2$. For the zero ideal take
zero cofactors. Otherwise retain one nonzero $P_j$ and reduce every other cofactor modulo $P_j$. The
remaining numerator for $U_j$ is divisible by $P_j$ and has degree at most $\max(b^2,2b-1)=b^2$. Hence
occurrence is a strict increase of rank on augmenting the columns $t^eP_i$, $0\le e\le b^2$, by $R^b$, in
the coefficient rows $0,\ldots,b^2+b$. The augmented matrix has at most $r$ rows and $c$ columns. Each
entry has degree at most $b^2$ in the other coordinates. Each minor therefore costs at most $rb^2$. For
at most $2^b$ sign patterns, allowing $2^{r+c+1}$ minors per pattern covers both rank tests.

The generic sign of each atom is determined by simultaneous vanishing of its coefficients in $t$. These
additional tests cost at most $b(b+1)$. This proves the bound. Empty or cofinite fibres, Boolean
combinations and the elimination of constructible integer weights in `dimension` require only this shared
list. For a weight take the larger of the maximum attained and one plus the generic value. Missing levels
have weight $-\infty$. In particular **all** level sets after $j$ eliminations share a list of cost at
most $E^{[j]}(b)$. There is no extra factor for the number of levels.

A constructible subset of $k^h$ has dimension $h$ exactly when the Boolean test accepts the pattern in
which the identically zero polynomials vanish and every other polynomial is nonzero. Indeed, maximal
dimension requires the cofinite branch at every elimination. Successive generic substitutions on an atom
test exactly that all its coefficients vanish. Thus removing the zero set of any nonzero polynomial
preserves full dimension. If the dimension is less than $h$, the product of the nonzero polynomials of
the test vanishes on the set.

For an input of cost at most $b$ in $N$ coordinates the overlap bound of `dimension` may be taken to be
$$
                  J=\prod_{j=0}^{N-1}\bigl(1+E^{[j]}(b)\bigr).
$$
At depth $j$ of the projection tree each child test is obtained by one projection and the generic test
using the shared list. The bound on a finite fibre at that node is at most $E^{[j]}(b)$. The recurrence
$B(X)=D_X B(X_0)+B(X_1)$ gives the product by summing from the leaves.

These expressions also describe primitive recursive operations on codes. Generate the sign patterns and
the arrays of minors at each step, with the Boolean table on the output signs. No coefficients have to be
searched for in order to compute the numerical bounds. Witnesses of a positive projection can be
recovered by the root calculation in `qe`.

## 2. Monic factors by restriction to lines

Let $u=(u_1,\ldots,u_d)$, and let $Q\in k[u,s]$ be monic in $s$ and of total degree at most $q$. Suppose
$$
                    Q=A B,\qquad A,B\in k(u)[s]
$$
with both factors monic in $s$. Then $A,B\in k[u,s]$ and both have total degree at most $q$.

Choose $b_0\in k^d$ where all denominators of the displayed factors are nonzero. The grid test applied to
their product suffices. For any $v\in k^d$, substitute $u=b_0+zv$. This gives an identity in $k(z)[s]$
with both factors still monic. At any $z=c_0$ let $e_A,e_B$ be the largest pole orders among the nonzero
coefficients of the two factors, computed by counting powers of $z-c_0$ in numerators and denominators.
They are nonnegative because of the leading ones. After multiplication by $(z-c_0)^{e_A}$ and
$(z-c_0)^{e_B}$ respectively, the factors have well-defined nonzero specializations as polynomials in
$s$. If $e_A+e_B>0$ their product would specialize to zero, since $Q$ is polynomial. This is impossible.
Splitting the univariate denominators now shows both factors are polynomials in $z,s$. Their $z$-degrees
are at most $q$ by additivity of degree over the domain $k[s]$.

For one original coefficient $R(u)/T(u)$ put $t_0=T(b_0)$. Form
$$
 L(v,z)=
 \frac{R(b_0+zv)}{t_0}
 \sum_{j=0}^{q}\left(1-\frac{T(b_0+zv)}{t_0}\right)^j
 \pmod {z^{q+1}},
$$
retaining the representative of $z$-degree at most $q$. Since the expression in parentheses is divisible
by $z$, for each $v$ this is the line restriction of the coefficient modulo $z^{q+1}$. The restriction is
polynomial of degree at most $q$, so the congruence is equality. The coefficient of $z^i$ in $L$ is
homogeneous of degree $i$ in $v$. Thus $L(v,1)$ is polynomial of degree at most $q$ representing
$R(b_0+v)/T(b_0+v)$ wherever the denominator is nonzero. Clearing the denominator and using the grid
identity gives equality as rational functions. Translating back gives polynomial coefficients. Additivity
of total degree in $A B$ proves the stated total degree bound, including the powers of $s$.

Only univariate splitting and finite polynomial arithmetic were used. For $d=0$ the assertion is
immediate. For variable $d$ the identity on the principal open follows by multiplying by its defining
nonzero polynomial and checking on a sufficiently large grid. Leading monomials in total degree and then
lexicographic order prove the domain and degree assertions on the supplied lists. The proof requires no
induction on the assertion that polynomial rings in varying numbers of variables have unique
factorization.

## 3. The projection and the separating coordinate

The next construction applies to any nonempty constructible $H\subseteq k^N$ of input cost at most $b$.
Put $d=\delta H$. We seek a constructible $X\subseteq H$ of dimension $d$ that has no two disjoint
constructible subsets of dimension $d$, even with arbitrary coefficients and degrees allowed in those
subsets.

First choose $d$ coordinates $u$ such that the projection of $H$ onto $k^d$ has full dimension. Follow
one maximizing path in the dimension recurrence, retaining an axis exactly when passing to the base of
the cofinite fibres. This retains $d$ axes. To verify the assertion, work back along the path. At a
finite nonempty branch the projection contains the projected child. At a cofinite branch the fibres on
the restored axis over the projected child contain a cofinite set, since at least one lift to the child
is available there. Thus the dimension increases by one in the second case. These are dimension tests on
the projections of the actual nodes, so both the forward choices and the backward induction are primitive
recursive on the supplied data.

Write $v$ for the remaining $m=N-d$ coordinates and $H_u$ for the fibre. The set $U_0$ where
$\delta H_u=0$ has dimension $d$. Indeed every positive-dimensional fibre stratum has base of dimension
strictly less than $d$ by the fibre formula, and their union with $U_0$ is the projection.

There is a linear form $\ell(v)$ injective on every fibre over some full-dimensional constructible
$U\subseteq U_0$. For $m>0$ consider
$$
 \{(u,v,w,\lambda)\mid
 u\in U_0,\ v,w\in H_u,\ v\ne w,\ \lambda\in k^m,\
                 \lambda\cdot(v-w)=0\}.
$$
The triples $(u,v,w)$ have dimension at most $d$ by additivity on products and the fibre formula. On such
a triple the last equation leaves dimension $m-1$, by solving for a coordinate with nonzero coefficient.
Thus the projection to $(u,\lambda)$ has dimension at most $d+m-1$. Its complement inside $U_0\times k^m$
has dimension $d+m$. Some $\lambda$ therefore has a fibre of good $u$ of dimension $d$. Take
$\ell(v)=\lambda\cdot v$ and take all those good $u$ for $U$. The parameter calculation of dimension and
field elimination find such a $\lambda$. For $m=0$ take $\ell=0$ and $U=U_0$.

The map $(u,v)\mapsto(u,\ell(v))$ is a constructible bijection from the part of $H$ over $U$ onto
$$
       W=\{(u,t)\mid u\in U,\ \exists v\ ((u,v)\in H,\ t=\ell(v))\}.
$$
Here and below a comma in the conditions indicates conjunction. The set $W$ has dimension $d$ and
projects onto $U$. For the chosen coefficients of $\ell$, the respective costs of $U,W$ are bounded by
$$
 A_m=E^{[m]}(b)+E^{[2m]}(2b+m+1),
 \qquad L_m=A_m+E^{[m]}(b+1).
$$
The two terms in $A_m$ test dimension zero and absence of a collision. Inequality of two vectors uses at
most $m$ linear tests. In $W$ the test for $U$ is outside the last projection.

## 4. Obtaining a piece that cannot split in full dimension

Put $L=L_m$. Let $P(u,t)$ be the product of the nonzero polynomials in the test for $W$. It is nonzero,
of degree at most $L$, and vanishes on $W$ by §1 since $d<d+1$. Its degree $j$ in $t$ must be positive,
as its projection base $U$ has full dimension. Write $P=\sum_{i=0}^j p_i(u)t^i$ and $a=p_j$. Removing
$a(u)=0$ leaves a full-dimensional base. Define
$$
 Q(u,s)=s^j+\sum_{i<j}p_i(u)a(u)^{j-1-i}s^i .
$$
This polynomial is monic, has total degree at most $L^2$, and satisfies $Q(u,at)=a^{j-1}P(u,t)$. On the
restricted set $a\ne0$, replacing $t$ by $s=at$ preserves injectivity.

For each proposed monic divisor $F$ of $Q$ in $k[u,s]$, let
$$
 X_F=\{(u,v)\in H\mid u\in U,\ a(u)\ne0,\ F(u,a(u)\ell(v))=0\}.
$$
Choose such a divisor of least positive $s$-degree for which $\delta X_F=d$. The choice $F=Q$ is
permissible by the fibre formula. For each of the $j$ possible positive degrees test the coefficient
tuples for $F$ and a complementary monic factor, both of total degree at most $L^2$. The equation of
their product with $Q$ is coefficientwise. The dimension condition is a constructible test with the
coefficient tuples as parameters. Thus this minimum and the corresponding coefficients are obtained by
bounded degree tests and one block of field witnesses per degree.

This $F$ is irreducible in $k(u)[s]$. A factorization into two positive-degree monic factors there gives
polynomial factors by §2, hence two smaller monic divisors of $Q$. Their two sets cover $X_F$, so one has
dimension $d$, contradicting the minimum.

Every constructible subset of $V(F)\subseteq k^d\times k$ of dimension $d$ contains all of $V(F)$ over
some nonempty principal open of the base. To see this, let $T(u,s)$ be any atom polynomial in the subset
test. Over the field $k(u)$ either $F$ divides $T$ or the gcd is $1$. In the first case clear
denominators in the division identity. In the second clear them in the Bézout identity. Away from the
zeros of their product in $u$, in the first case $T$ vanishes at every root and in the second at none.
Multiply the nonzero denominator polynomials for the whole list. The Boolean answer is constant on $V(F)$
over the resulting open. It is true there because a subset of dimension $d$ projects onto a set of
dimension $d$ by finiteness of the fibres. Any two such opens have a common point, and over it $F$ has a
root by monicity and positive degree. This argument also works for inseparable $F$.

Now put $X=X_F$. The injective map $(u,v)\mapsto(u,a(u)\ell(v))$ on $X$ carries constructible subsets to
constructible subsets of $V(F)$ of the same dimension. The preceding paragraph therefore excludes two
disjoint subsets of $X$ of dimension $d$. The cost of $X$ is at most
$$
                  x_m=b+A_m+L_m+L_m^2(L_m+1).
$$
Here $\deg a\le L_m$ and $\deg(a\ell)\le L_m+1$.

The finite choice proves irreducibility without testing it during the search. Elements of $k(u)$ are
represented by numerator and nonzero denominator, with equality tested by cross multiplication. For the
subdivision argument only the supplied finite list of atom polynomials is processed. Euclidean division
in $s$, including Bézout coefficients, is primitive recursive on these codes. Neither induction over all
rational functions nor a factorization algorithm in a varying number of variables is used.

## 5. Equations and a formula for the component

Return to the group, with $N=n^2$ and $b=1+n+D$. Discard constant tests and include $\det g\ne0$ in the
affine description, so $b$ bounds the cost. Call a constructible subset of $H$ small if its dimension is
less than $d$. With $X$ as in §4 put
$$
               K=\{g\in H\mid \delta(X\triangle gX)<d\}.
$$
This step in `component-general` requires only the property of $X$ proved above. Here is the
verification. Translation preserves smallness, and finite unions of small sets are small. Hence $K$ is a
subgroup. If two translates of $X$ meet in dimension $d$, subtracting their intersection leaves a small
remainder on either side, by the absence of disjoint full-dimensional subsets. Thus distinct left cosets
of $K$ in $H$ give translates with pairwise small intersections. In any list subtract all earlier
translates from each in turn to get a disjoint list of sets of dimension $d$. By §1 the index is at most
$J(n,D)=J$, and representatives can be found by field elimination up to that bound.

Consequently $\delta K=d$. Some right coset $Kc$ meets $X$ in dimension $d$. The set $Y=(X\cap Kc)c^{-1}$
has dimension $d$ and differs from $gY$ by a small set for each $g\in K$. If $K\setminus Y$ had dimension
$d$, the incidence set of $(g,y)\in K\times Y$ with $gy\notin Y$ would have dimension $2d$ via
$(g,y)\mapsto(y,gy)$. But its fibres over $g$ are small, impossible by the fibre formula, also when
$d=0$. Thus $K\setminus Y$ is small, and any two constructible subsets of $K$ of dimension $d$ meet by
the corresponding assertion on $Y$.

For completeness, if a polynomial $P$ is nonzero somewhere on $K$, take a basis of the span of the
polynomials $P(gz)$, $g\in K$, from those polynomials themselves. This takes at most $(1+\deg P)^N$
coefficient rows by testing minors. Their nonvanishing sets cover $K$, because for any $z\in K$ an
appropriate $gz$ makes $P$ nonzero. Since these sets are translates, the nonvanishing set of $P$ has
dimension $d$. This proves the product property for two factors and hence for any coded list by induction
with a witness of nonvanishing on the prefix.

Every constructible subgroup of finite index in $H$ is closed inside $\mathrm{GL}_n$ by `closed-group`,
as are its cosets. The product property forces $K$ into a single coset of each such subgroup, by taking
one equation that fails somewhere on $K$ from each coset if this were impossible. The coset contains $1$.
Thus $K$ is the unique constructible subgroup of finite index having the product property, and
$K=H^\circ$. In ordinary algebraic groups this also identifies the connected component directly. The
product property implies irreducibility, and the finitely many disjoint closed cosets are open in $H$.

To bound the equations, let $x=x_N$ in §4, which dominates $x_m$ for all $m\le N$. Use $z\in gX$ in the
form $\exists y\,(y\in X,\ z=gy)$, with $N$ quadratic equations. The test for $K$ uses the resulting
projection and then the dimension calculation on $z$, leaving $g$ free. Thus define
$$
 C(n,D)=b+E^{[N]}\bigl(x+E^{[N]}(x+2N)\bigr).
$$
This bounds the cost of its constructible test. The degree assertion of `closed-group` and a basis of the
vanishing space give at most $(C(n,D)+1)^N$ equations of degrees at most $C(n,D)$.

Finally let $e$ range over coefficient tuples for that many equations of the indicated degree bound,
allowing zero equations for padding. Let $M_e$ be their common zero set inside $H$. Then a membership
formula for $H^\circ$ is
$$
 g\in H\ \land\
 \forall e\ \bigl((M_e\le H\ \land\ [H:M_e]\le J(n,D))
                         \ \Longrightarrow\ g\in M_e\bigr).
$$
The subgroup test uses identity and closure under $xy^{-1}$, and the index test uses a tuple of $J(n,D)$
representatives in $H$ whose left cosets cover $H$, allowing repetitions. These are fixed blocks of field
quantifiers. Minimality gives one implication, and $H^\circ$ itself occurs among the candidates for the
other. For fixed $n,D$ this is a fixed ring formula with the parameters of $H$ left free. Indeed after
constant tests are removed, one can pad to $D$ polynomial slots of degree at most $D$ and give the
Boolean test by $2^D$ flags for the accepted sign patterns. The formula needs no test for irreducibility
or unrestricted product lists. It bounds the equations and the index without asserting a bound on a
rational parametrization.
