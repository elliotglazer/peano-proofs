# Equations for components in variable dimension

## 1. Statement and inputs

Work over the coded field $k=\overline{\mathbf F}_p$. Use the elimination, dimension, closed subgroup and component results of [the paper](../transfer.tex), labels `qe`, `dimension`, `closed-group` and `component-general`. The argument below needs only the existence part of the last result, including minimality among constructible subgroups of finite index. In particular we initially allow the test for the component to have unknown length. We obtain bounds without any uniform choice of that initial test.

Let $H\le\mathrm{GL}_n(k)$ have a constructible test. Eliminate field quantifiers and clear denominators on the branches where they are nonzero. Write $D$ for the sum of degrees of the resulting polynomial tests in the matrix entries, counting zero polynomials with degree zero. Let $k_0\subset k$ be any finite field containing the coefficients and put $q=|k_0|$. Let $d=\delta H$ and set
$$
 N=n^2+1,\qquad D_0=\max\{D,n+1\},\qquad D_{j+1}=2D_j^2,
 \qquad E=(n+1)D_{n^2-d},\qquad L=\binom{n^2+E}{n^2}.
$$

**Claim.** Inside $\mathrm{GL}_n(k)$, $H^\circ$ is the common zero set of at most $L$ polynomials of degrees at most $E$ with coefficients in $k_0$. A list of such equations can be produced by primitive recursion, provably in $I\Sigma_1$. The last section gives a version with the defining parameters left free.

Here the product property means that finitely many polynomials, each nonzero somewhere on the given set, are simultaneously nonzero somewhere on it. The component $Y=H^\circ$ has this property and is closed inside $\mathrm{GL}_n$. It has dimension $d$ since finitely many translates of $Y$ cover $H$ and translation is a constructible bijection.

## 2. Projection along a monic direction

We first record two elementary facts about the dimension $\delta$. For nonzero $P$ in $m$ variables,
$$
 \delta V(P)\le m-1.
$$
For $m=0$ the zero set is empty. Otherwise pick a nonzero coefficient polynomial when reading $P$ in the last variable. Off its zero set all fibres of $V(P)$ are finite. Over its zero set the base has dimension at most $m-2$ and the fibres have dimension at most one. This proves the assertion by following the selected coefficients down to a nonzero constant. Also, the image of a constructible map has dimension at most that of its domain, with equality for finite fibres. Apply the fibre formula to the two projections of its graph.

Let $Z\subset k^m$ be a nonempty common zero set of polynomials $F_1,\ldots,F_s$ of degrees at most $C$. Suppose a polynomial $P$ vanishes on $Z$ and is monic of degree $r\ge1$ in the last variable $T$, with total degree also $r$. Write $z$ for the other variables. The polynomial $P$ need not be one of the listed equations. Over $k[z]$ form the $r$-row matrix with columns
$$
       T^i F_j(z,T)\bmod P(z,T),
          \qquad 0\le i<r,\quad 1\le j\le s,
$$
using the basis $1,T,\ldots,T^{r-1}$. For any $a\in k^{m-1}$, monic division specializes correctly at $z=a$. The columns span the ideal of the $F_j(a,T)$ in $k[T]/(P(a,T))$, since every multiplier has a representative of degree below $r$. The fibre is nonempty exactly when this ideal is proper. Indeed this is equivalent to the gcd of $P(a,T)$ and all $F_j(a,T)$ having positive degree, which is equivalent to a common root over $k$. The common root lies in the fibre by the definition of $Z$, and the reverse implication uses $P|_Z=0$.

Thus the image is closed, cut out by the maximal minors of size $r$. This test uses the full quotient of dimension $r$, also when the specialized polynomial has repeated roots or vanishing derivative. No separability test enters. Fibres are finite by monicity. The coefficient of $T^i$ in $P$ has degree at most $r-i$, so replacing a leading power of $T$ by the lower terms of the monic relation never increases total degree. Consequently the entries of the matrix have degree at most $C+r-1$ and its minors have degrees at most $r(C+r-1)$. When $r\le C$ this is at most $2C^2$. There are at most $\binom{rs}{r}$ minors, with an empty list allowed.

## 3. Keeping an exterior point outside

Adjoin one coordinate $w$ with $w\det X=1$ to both $H$ and $Y$, and denote the graphs by $H_0,Y_0\subset k^N$. The closed subgroup lemma bounds the degrees for $H_0$ by $D_0$. Both graphs are closed of dimension $d\le N-1$. The product property holds on $Y_0$ by substituting $w=(\det X)^{-1}$ and clearing powers of the determinant.

Fix any $x_0\in k^N\setminus Y_0$. At step $j$ let $m=N-j$. We have closed sets $Y_j\subseteq H_j\subset k^m$ of dimension $d$, $Y_j$ with the product property, a point $x_j$ outside $Y_j$, and equations of degrees at most $D_j$ for $H_j$. Suppose $m>d+1$. Take a nonzero defining polynomial $P$ of $H_j$, possible since $d<m$. Its degree $r$ is positive since $H_j$ is nonempty. Let $P_r$ be the degree $r$ homogeneous part. Choose $v$ outside
$$
 V(P_r)\cup
 \{c(y-x_j):c\in k,\ y\in Y_j\}.
$$
The first set has dimension at most $m-1$. The second has dimension at most $1+d$ by the image bound. Their union has dimension below $m$, so such a $v$ exists and can be found by elimination.

Complete $v$ to a basis with $v$ last and drop that coordinate. The transformed $P$ divided by $P_r(v)$ is monic of total and last-variable degree $r$. Apply §2 to $H_j$ and to $Y_j$ using this **same** monic polynomial. Both images are closed and retain dimension $d$. The image of $H_j$ has equations of degrees at most $D_{j+1}$. The argument for $Y_j$ needs only its closedness and can use its own list of equations of any degrees. Its image still has the product property by linear pullback. Finally the line $x_j+kv$ misses $Y_j$, since $x_j\notin Y_j$ and a second point of the line in $Y_j$ would put $v$ in the excluded image. The projected point $x_{j+1}$ therefore stays outside $Y_{j+1}$.

After $N-d-1$ projections the two images $Y'\subseteq H'$ lie in $k^{d+1}$, and $x'\notin Y'$. Take a nonzero equation $F$ of $H'$ of degree at most $D_{N-d-1}$. Among the nonzero polynomial divisors of $F$ vanishing on $Y'$, choose one of least degree, say $f$. Its degree is positive since the nonempty $Y'$ precludes a nonzero constant equation. Existence at each trial degree is a field test on the coefficients of two factors of degrees at most $\deg F$, their product, and vanishing on $Y'$. The product property makes $f$ irreducible, since any proper factorization would give a divisor of smaller degree vanishing on $Y'$.

## 4. The hypersurface step

We show $Y'=V(f)$. By again avoiding the top form and rescaling by a constant, arrange that $f$ is monic in the last coordinate $T$. Write $Z$ for the other $d$ coordinates. If some $b\in V(f)$ were outside $Y'$, a defining polynomial $h$ of $Y'$ would be nonzero at $b$. Division by the monic $f$ shows $f$ cannot divide $h$ even in $k(Z)[T]$, since otherwise the remainder over $k[Z]$ would vanish. Irreducibility over $k(Z)$, proved below, gives a Bézout identity after clearing denominators,
$$
       U(Z,T) f(Z,T)+V(Z,T) h(Z,T)=a(Z)\ne0.
$$
The projection of $Y'$ onto the $Z$ coordinates has dimension $d$ by finite fibres, yet lies in $V(a)$ of dimension at most $d-1$. This also handles $d=0$, since a nonzero constant has no zeros. The contradiction proves the equality.

**Monic divisors over the fraction field.** Suppose $f$ factors monically in $k(Z)[T]$ with both degrees positive. Take a common denominator $b(Z)\ne0$ of the coefficients of the two factors. If $b$ is constant there is nothing to prove. Otherwise make a linear change of the $Z$ coordinates alone, making $b$ monic in $Z_1$ after rescaling. Put $L'=k(Z_2,\ldots,Z_d)$ and $R=L'[Z_1]$. Each monic factor can be multiplied by an element of $R$ to make a primitive polynomial in $R[T]$, by clearing denominators and dividing by the gcd of the coefficients in the Euclidean ring $R$. The multiplier lies in $R$ since it is the new leading coefficient. Denote the resulting polynomials by $U_1,U_2$, so $U_1U_2=c f$ for the product $c\in R$ of these leading coefficients.

If $c$ is nonconstant in $Z_1$, reduce modulo $c$. The coefficients of each $U_i$ still generate the unit ideal in $R/(c)$. Since $U_2$ is nonzero here and $U_1U_2=0$, take a nonzero polynomial $W$ of least $T$-degree annihilated by $U_1$. This search stops at $\deg_T U_2$ and each question consists of linear equations over $L'$ in the finite basis of $R/(c)$. For the top coefficient $a$ of $U_1$ the leading equation in the product gives $aW$ of smaller degree or zero. It is still killed by $U_1$, hence is zero. Remove that top term from $U_1$ and repeat the leading equation. At every step each coefficient times $W$ is killed by the original $U_1$, so the same minimality applies. All coefficients annihilate $W$, contradicting that they generate $1$.

Thus $c$ is a unit, so both original monic factors belong to $R[T]$. For each coefficient written as $a(Z)/b(Z)$, divide $a$ by monic $b$ in $k[Z_2,\ldots,Z_d][Z_1]$. The remainder is zero over $L'$ and hence zero already over the coefficient ring. Undoing the coordinate change puts the factors in $k[Z,T]$, contrary to irreducibility. This proof needs only univariate gcds and field arithmetic on rational functions represented by polynomial pairs. It does not require a factorization procedure over $k(Z)$.

## 5. Returning to the original field

Since $x'\notin V(f)$, pullback under the composed linear projection gives an equation on $Y_0$ nonzero at $x_0$, of degree at most $D_{n^2-d}$. For an invertible matrix $X$ outside $Y$, use $x_0=(X,(\det X)^{-1})$. Substitute $(\det X)^{-1}$ for $w$ in the separating equation and multiply by $(\det X)^{D_{n^2-d}}$. The resulting polynomial in the entries has degree at most $E$, vanishes on $Y$, and is nonzero at $X$.

In the fixed monomial order of degree at most $E$ let $V_E$ consist of the coefficient rows of all polynomials vanishing on $Y$. This space has a basis of at most $L$ rows, for example by taking the annihilator of the span of the monomial evaluation rows at points of $Y$. Independent evaluation rows are found by elimination up to the bound $L$. The separation just proved shows that the equations from any basis cut out $Y$ inside $\mathrm{GL}_n$.

The $q$-power Frobenius is a bijection of $k$, and entrywise it carries $H$ onto itself since $H$ has coefficients in $k_0$. Its image and inverse image of $Y$ are constructible subgroups of the same finite index. Minimality of $Y$ gives containment of $Y$ in both of them and thus equality. Raising coefficients to the $q$-th power consequently preserves $V_E$ in both directions. The reduced row echelon basis is unique and taking $q$-powers preserves its pivot pattern and reduced form. All its entries are therefore fixed. They belong to $k_0$ since the $q$ elements of this field exhaust the roots of $T^q-T$. This proves the claimed description bound even though the projections separating individual points could use much larger fields.

## 6. Extracting the equations

Take $B=B(H)$ from the dimension and component theorems, applied to the test in affine matrix space including $\det X\ne0$. Enumerate the $q^{L^2}$ coefficient arrays with $L$ rows and $L$ columns, allowing zero rows. Each array specifies a common zero set $J$ inside $\mathrm{GL}_n$. Retain it if $J\le H$ and
$$
 \exists a_1,\ldots,a_B\in H\quad
 \forall x\in H\quad\bigvee_{i=1}^{B}a_i^{-1}x\in J .
$$
Repetitions are allowed. The subgroup test uses the identity and closure under $xy^{-1}$. All denominators can be cleared on invertible matrices. These are fixed numbers of quantifier blocks, so elimination decides every test. The genuine $Y$ occurs by §5 and the index bound. Every retained $J$ contains $Y$ by minimality. Stack all retained rows and take a basis of their row space over $k_0$. This gives at most $L$ equations with the required common zero set.

To justify the arithmetic, fix any initial description of $Y$ supplied by the component theorem. The closed subgroup lemma produces its equations. In §3 carry finite lists of projection matrices, points, equations and degree bounds. At each step the choice of direction, projection equalities and dimension checks are decidable by elimination and the dimension recursion. The bounds on minors in §2 update the records by primitive recursion, also when the initial degrees for $Y$ are large. The product property need not be part of any induction predicate. At the end pull a supplied finite list of polynomials back along the recorded composite and apply the property directly on $Y$. The proof of §4 uses finite division and linear systems, with zero and equality tests by coefficient comparison after clearing denominators. The initial description of $Y$ enters only the proof that one of the arrays is correct. The extraction just given takes its bounds and tests from $H$ alone.

## 7. Parameters left free

For a family $H_a$ use a guard saying the specified fibre is a subgroup. One need not enumerate fields of definition of all parameter choices. After elimination bound $D$ by the sum of the syntactic degrees in the matrix variables. Use $E_*=(n+1)D_{n^2}$ and the corresponding $L_*$ so that no dimension of a special fibre has to be supplied.

There is also a uniform index bound $B_*$. Apply the dimension recursion with the parameter tuple left free. At a node with one or more remaining coordinates, use the sum $D'$ of degrees in the last coordinate as an upper bound on finite fibre sizes. Form the tests $X_0,X_1$ for finite nonempty and cofinite fibres as in the paper. Return $D' B_*(X_0)+B_*(X_1)$ and use $1$ at every zero-coordinate leaf, even when the specialized set is empty. This is a uniform version of the overlap proof. For each supplied parameter value and list of full-dimensional subsets with bounded overlap, apply that proof using these bounds at the successive nodes. Specializing a leading coefficient to zero cannot increase the finite fibre bound. This avoids requiring that elimination before specialization produce the same strings of polynomials as elimination afterwards.

For a coefficient array $C\in k^{L_*^2}$ write $J_C$ for the subgroup candidate of §6. Then on the subgroup guard, $x\in H_a^\circ$ is equivalent to
$$
 x\in H_a\quad\text{and}\quad
 \forall C\ \Bigl(\bigl[J_C\le H_a\ \land
       H_a\text{ is covered by }B_*\text{ translates of }J_C
       \bigr]\ \Longrightarrow\ x\in J_C\Bigr).
$$
The cover condition uses representatives from $H_a$. For each $a$ the actual component has such an array by the separation argument. Every candidate satisfying the antecedent contains the component. This formula has a fixed number of quantifier blocks, including the array, subgroup and cover tests. Elimination yields a constructible family of components uniformly in the original data. In particular equality with the component, equivalently the product property for a constructible group, is decidable by comparing the two tests. For this equivalence use the cover by the finitely many closed cosets of the component.
