# 172. Finite Euclidean Ramsey configurations in PA

## Statement and scope

Sections 1–6 prove the classification for algebraic coordinates. Sections 7–10 give a second uniform PA theorem using a finite presentation of the ideal of all rational polynomial relations among the coordinates. It covers arbitrary real configurations in the precise sense explained in §10. Section 11 shows on nine rational points why the bound on grid size in the second theorem is essential.

Given a nonempty finite list $A=(a_1,\dots,a_s)$ of distinct points with **real algebraic coordinates**, define $\mathrm{Grid}(A,r)$ to say that there are a finite alphabet $D$ of real algebraic numbers and an integer $N\ge1$ such that every $r$-coloring of $D^N$ contains an ordered tuple with squared distances $\|a_i-a_j\|^2$ and all colors equal.

**Theorem.** PA proves, uniformly in the code of $A$, the equivalence of the following three conditions.

1. The points lie on a common sphere, allowing radius zero.
2. In orthonormal coordinates on their affine span, the coordinate-field tensor system of [the classification paper, Theorem 1.1](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/build/sections) has a solution.
3. $\forall r\ge 1\ \mathrm{Grid}(A,r)$.

In the negative case $(2s+1)^s$ colors suffice to avoid the configuration on every finite grid. In the positive case the grid may be taken in the given scale. The dimension, point count, degrees of all number fields and number of colors are inputs to one assertion.

This is an informal proof in PA. The algebraic argument builds on the [repository's algebraic-coordinate draft](euclidean-ramsey-algebraic-pa.md), especially its finite lattice and convolution calculations. The proof uses the lattice idea in §§2–4 of the classification paper. A finite third-difference estimate and two rational walks replace the analytic smoothing. We use the splitting argument of [Pálvölgyi, Lemma 3.1](https://hexagonmath.org/pdf/2611.00890v1) and give the short coloring argument for the particular permutation groups it produces. This also avoids the group of ultrafilters in §5 of the classification paper.

## 1. Linear obstructions and a separability identity

For a singleton the affine dimension is zero. Take $P=(0)$ and a grid consisting of one point for every color count. In what follows let $s\ge2$. Pass to an orthonormal frame on the affine span using Gram–Schmidt, and write $d$ for its dimension. All computations still use real algebraic numbers. Put $p_i=(1,a_i)^t$, $F=\mathbb Q((a_i)_j)$, $B=F\otimes_{\mathbb Q}F$, and let $m$ multiply the two arguments. The required matrix $P$ of size $d+1$ over $B$ satisfies
$$
(p_i\otimes1)^t P(1\otimes p_i)=0,\qquad
m(P_{\alpha\beta})=\delta_{\alpha\beta}\quad(1\le\alpha,\beta\le d).
$$
Applying $m$ gives $\|a_i\|^2+\ell\cdot a_i+c=0$. Conversely a sphere equation of this form has a solution over $F$ by elimination. Let $Q$ be the symmetric matrix with spatial block $I_d$, constant entry $c$ and mixed entries $\ell_j/2$. Write $F=\mathbb Q[\theta]$, with minimal polynomial $f$. In $B=F[Y]/(f(Y))$ the element
$$
e=\frac{(f(Y)-f(\theta))/(Y-\theta)}{f'(\theta)}
$$
has $m(e)=1$ and $(x\otimes1)e=(1\otimes x)e$ for every $x\in F$. The inner division is polynomial division before passage to the quotient. Thus $P_{\alpha\beta}=(Q_{\alpha\beta}\otimes1)e$ works. Symmetrize by averaging with the transpose followed by tensor flip. This is where algebraicity matters. Sphericity alone does not give the general real-coordinate criterion.

If the sphere equations fail, linear algebra supplies $\lambda_i\in F$ with
$$
\sum_i\lambda_i=0,\quad \sum_i\lambda_i a_i=0,\quad
\sum_i\lambda_i\|a_i\|^2=1 .
$$
Every congruent copy $b_i$ satisfies the last equation too. For example, replace $a_i$ by its difference from $a_1$ and use the preserved distances to $a_1$, together with $\sum\lambda_i b_i=0$ by polarization of the translated Gram matrix. Color $z$ by the $s$ buckets containing $\lambda_i\|z\|^2\bmod 2$, partitioning $[0,2)$ into $2s+1$ equal half-open intervals. If all $b_i$ had the same color, subtract the corresponding values at $b_1$ and sum. The result would be $1$ within strictly less than $1$ of an even integer. This is impossible.

## 2. A finite signed measure on a lattice

View $F^{d+1}$ as a rational vector space of affine rows $w=(v,u)$ with evaluation $e_i(w)=v+a_i\cdot u$. In a rational basis of rows $w_1,\ldots,w_k$, the symmetrized matrix in §1 is a symmetric tensor with rational matrix $C$. Let $U$ be the $d\times k$ matrix of gradient columns $u_j$. Then
$$
U C U^t=I_d,\qquad (e_i\otimes e_i)C=0 .
$$
Here and below the second formula uses the row basis. Put $w(z)=\sum z_jw_j$ and $\Lambda_i=\{z\in\mathbb Z^k:e_i(w(z))=0\}$. Clearing denominators gives a basis for its rational span, the kernel of evaluation.

We need a finitely supported rational function $\nu$ on $\mathbb Z^k$ with zero total on each coset of every $\Lambda_i$ and
$$
\sum_z\nu(z)=0,\quad \sum_z\nu(z)z=0,\quad
\sum_z\nu(z)zz^t=C .
$$
Here is a finite-order argument that does not require a general completion theorem.

In $R=\mathbb Q[X_1^{\pm1},\ldots,X_k^{\pm1}]$ let $\mathfrak m=(X_j-1)_j$. For each $i$ take $J_i$ generated by $X^v-1$ for a finite list of integer kernel vectors spanning the kernel over $\mathbb Q$. Membership suffices for zero coset sums. Write $\phi:R\to M=\bigoplus_i R/J_i$ for the diagonal map and $L=\phi(R)$. There is a number $b$ such that for all $n\ge b$
$$
 L\cap\mathfrak m^n M\subseteq\mathfrak m^{n-b}L .
$$
For an explicit finite algebra proof, introduce a degree variable $t$ and the ring $S=R[(X_j-1)t:j\le k]$. The graded module $\bigoplus_{n\ge0}\mathfrak m^n M t^n$ is generated over $S$ by the degree-zero standard vectors of $M$. The part whose coefficients are in $L$ is finitely generated by homogeneous vectors. To see this algorithmically, present $S$ using variables $Z_j$ for $(X_j-1)t$, and embed the calculation in $R[Z,t]^s$. Take the submodule generated by the diagonal vector, the relations for each $J_i$ in its component, and $(Z_j-(X_j-1)t)$ times each standard vector. Eliminate $t$ and substitute $Z_j=(X_j-1)t$. The images generate the indicated part. Indeed a tuple of polynomials in $Z$ belongs to the elimination module precisely when its substitution is in $L[t]$ modulo the $J_i$. Take homogeneous components, with $t,Z$ of degree one. A maximum generator degree $b$ proves the inclusion by reading degree $n$. Inverse Laurent variables throughout can be implemented by polynomial variables with inverse relations.

Take $n=b+3$. Modulo $\mathfrak m^n$ use truncated coordinates $Y_j=\log X_j$, with inverse $X_j=\exp Y_j$. The identities are finite rational polynomial identities through degree $n-1$, following by formal differentiation and the constant terms. In these coordinates $X^v-1$ generates the same ideal as $v\cdot Y$, since the remaining factor is a unit. The quadratic $\tfrac12 Y^t C Y$ lies in each corresponding linear ideal by the tensor equation, as is seen by extending a kernel basis. Take any polynomial lift $f_0$ to $R$. Its image belongs to $L\cap\mathfrak m^n M$, so $\phi(f_0)=\phi(h)$ for some $h\in\mathfrak m^3$. The coefficients of $f_0-h$ supply $\nu$. The three moments follow on expanding $X^z=\exp(z\cdot Y)$ to degree two.

These eliminations are uniform in PA. In a fixed finite list of module components a strict leading-module increase inserts a monomial not divisible by any earlier one in that component. PA rules out an infinite computable such list by induction on the number of variables. Pass to an infinite constant component, then in the first exponent to a repeated value on an infinite subsequence or a strictly increasing subsequence chosen by search if every value occurs only finitely often. Apply the induction hypothesis to the program computing the remaining coordinates on that subsequence. This is induction on an arithmetic formula about total program indices. Polynomial division and the usual leading-term cancellation proof for Buchberger's algorithm use only finite lists and the well-order of fixed-length lexicographic tuples, proved by the same type of numerical induction. Thus the bound $b$ requires no unrestricted ideal-existence axiom.

## 3. Rational smoothing by two walks

For any rational $\eta>0$ we produce a rational signed measure $\mu$ of finite support with the same coset cancellations, second moment $N C$ for some positive integer $N$, and
$$
 \sum_z\mu_-(z)\|Uz\|^2 < N\eta . \tag{1}
$$
Write $\mu_-=\max(0,-\mu)$ pointwise. All distributions and moments below are finite sums.

Choose a rational symmetric matrix $S$ with $S,S+C$ positive definite and $\operatorname{tr}(USU^t)<\eta/3$. First use $\epsilon P_H+L P_{H^\perp}$ with $H=\operatorname{im} U^t$, $\epsilon>0$ small and $L$ large. The restriction of $C$ to $H$ is positive definite by $UCU^t=I_d$, so the Schur complement proves the assertion. Approximate rationally within the strict inequalities, using principal minors. Real algebraic entries suffice in the preliminary choice.

Take symmetric rational probability laws $P,Q$ on $\mathbb Z^k$ of covariances $S+C,S$ respectively. Rational elimination writes either matrix as $\sum c_i v_i v_i^t$ with $c_i>0$ rational and $v_i$ integral. Give $\pm Mv_i$ mass $c_i/(2M^2)$ each and put the remainder at zero, for $M$ large. The error
$$
 R_0=\nu-(P-Q)
$$
has all moments through order two zero. Hence its Laurent polynomial is in $\mathfrak m^3$, just by the order-two expansion already used. Equivalently $R_0$ is a finite rational linear combination of translates of third differences $\Delta_i\Delta_j\Delta_l\delta_0$, where $\Delta_i$ denotes translation by the $i$th basis vector minus the identity. This also follows by clearing a Laurent monomial and expanding at $1$.

Let $D_L$ be the convolution of three copies of the uniform law on $\{0,\ldots,L-1\}^k$. A first difference of one copy has total variation norm (sum of absolute values) $2/L$. Assigning one difference to each copy proves
$$
 \|R_0*D_L\|_1\le A/L^3
$$
for a fixed rational $A$. Its support is in a box of side $O(L)$ at distance $O(L)$ from zero. All constants here are obtainable from the displayed finite data.

Set $N=h^5$, $L=h^2$ and
$$
 d_0=D_L*\sum_{j=0}^{N-1}P^{*j}*Q^{*(N-1-j)},\qquad
 \mu=\nu*d_0 .
$$
The mass of $d_0$ is $N$, so the first two vanishing moments of $\nu$ give second moment $NC$ for $\mu$. Convolution preserves all zero pushforwards. Telescoping gives
$$
 \mu=(P^{*N}-Q^{*N})*D_L+R_0*d_0 .
$$
The negative part of the first term costs at most $N\operatorname{tr}(USU^t)+B L^2$ in (1). This follows by adding second moments of centered independent steps and a bounded displacement. For the error, each of the $N$ terms costs at most $A'(N+L^2)/L^3$. Indeed condition on each support point of $|R_0*D_L|$ and add the projected second moment of $N-1$ centered steps. Take $B,A'$ rational upper bounds independent of $h$. After division by $N$ the excess is at most
$$
 B/h + A'(1/h+1/h^2),
$$
which proves (1) for sufficiently large integer $h$. This estimate permits repeated indices in the third difference and uses no limiting measure.

Clear denominators by $M$. Make two lists with $M\mu_+(z)$ and $M\mu_-(z)$ copies of the row $w(z)/\sqrt{MN}$. They have equal length. At each $a_i$ their lists of values have identical multisets, by the coset identities. Their gradient Gram matrices satisfy $B_+-B_-=I_d$ and $\operatorname{tr}(B_-)<\eta$. Append the same rows of zero constant term to both lists with gradient Gram matrix $\eta I_d-B_-$, using algebraic Cholesky decomposition. This is positive definite since the largest quadratic form value of the positive semidefinite $B_-$ on unit vectors is at most its trace, by Cauchy–Schwarz on each row. Scale both by $(1+\eta)^{-1/2}$. The resulting vectors $f_i,g_i$ obey
$$
 \|f_i-f_j\|^2=\|a_i-a_j\|^2,\quad
 \|g_i-g_j\|^2=q\|a_i-a_j\|^2,\quad q=\eta/(1+\eta),
$$
and each $g_i$ is a coordinate permutation of $f_i$.

## 4. Making colors constant along finite orbits

Here is the exact version we need. For a finite group $G$ acting isometrically on a finite algebraic point set $X$ and any $r$, there is a finite algebraic set $Y$ such that under every $r$-coloring of $Y$ there is **one** isometric embedding $j:X\to Y$ for which $c(j(x))$ is constant on each $G$-orbit. Different orbits may have different colors.

Call a list with slots either constant in $X$ or $h x$ for fixed $h\in G$ a filling. At least one slot must be active (of the second kind). A certificate is a group of slot permutations moving the filled lists for any two inputs in the same orbit to one another. We first produce a filling certified by a **2-group**. This is the binary specialization of the letter splitting in [Pálvölgyi, §3](https://hexagonmath.org/pdf/2611.00890v1).

**Passage from a regular action to any action.** A certified list on $G$ for left multiplication gives one for a single orbit $Gx_0$ by sending fixed letters $g$ to $g x_0$ and active letters $h g$ to $h x$. To combine a list for some orbits with one for a new orbit, substitute the former independently as the inner list at every slot of the latter. For the new orbit the outer words already match up to permutation. For an earlier orbit the corresponding entries are equal constants or members of that earlier orbit. Independent inner permutations and outer permutations form a wreath product. It is a 2-group when both groups are, and the active counts multiply.

**Splitting.** By induction on $m$, construct both an ordinary substitution on $m$ input letters which certifies all rearrangements of $m$ distinct letters and a certified list for the regular action of $S_m$. In an ordinary substitution the slots are constants or one of the variables $z_1,\ldots,z_m$, each variable used equally often and positively. The first case $m=1$ is immediate.

Let $k=m-1$. By the action result for $S_k$ on the alphabet of length-$k$ words, then expanding the slots, there is an ordinary substitution on $k$ entries that matches all pairs of words with equal content. Each active slot contributes each variable exactly once. Apply this to two $k$-tuples and allow swapping the two blocks. The resulting substitution $D$ matches whenever the **unordered pair of contents** matches. Its group is still a 2-group.

Start with the constant length-$m$ template and the identity substitution. Split a letter occurring at least twice into two letters $a,b$ both appearing, until the template has all letters distinct. In one such step let $w$ be the new template, $\pi$ merge $a,b$, and let $v$ be $w$ with one $a$ and one $b$ removed. At variable slot $j$ of the previous substitution use the pair
$$
 \big((z_i)_{i\ne j},\, z_j v\big)
$$
of length-$k$ words. On rearrangements of $w$ its unordered contents depend only on $\pi(z_j)$, since in the ambiguous case the contents are those of $av,bv$. At a constant slot use a representative pair for that old letter. Apply $D$ to all pairs. The previous outer permutation followed by independent inner matches gives the required certificate. Each previous variable slot supplies every new variable equally often. All groups are built by products and block permutations from groups already constructed and $S_2$.

Let $B$ be the resulting substitution on permutations of $1,\ldots,m$. In $S_m$ set $s_j=(j\ m)$ with $s_m=1$, and let $H$ fix $m$. The left $H$-orbits in $S_m$ are indexed by $\gamma^{-1}(m)$. In $B$ replace a fixed $j$ by $s_j$ and a variable $z_j$ by $s_j\gamma$. Their orbit labels form $B(\gamma^{-1}(1),\ldots,\gamma^{-1}(m))$. Use the certified $H$-action list from the previous induction level inside each slot. Matching labels then matching inside the slots gives the regular $S_m$ construction. Finally for an arbitrary group of order $m$ substitute $(g_1g,\ldots,g_mg)$ into the distinct-letter substitution, relabeling its alphabet by a listing of $G$. This is a regular list for $G$ as required.

**Coloring 2-group orbits.** We give the finite argument to specify how the quantifiers over lengths and colors work. For every action of a finite 2-group $K$ on a finite alphabet $E$ there is a number $b\ge1$ such that for every $r\ge1$ some length $l$ has the following property. Every $r$-coloring of $E^l$ is constant, orbit by orbit, on a filling with exactly $b$ active slots. In particular $b$ is fixed before $r$.

A one-orbit requirement for an involution $\tau$ takes length $r+1$ and two active slots. For a two-point orbit $\{a,b\}$, two words having a single $b$ at different positions and $a$ elsewhere have the same color. Put $x,\tau x$ at those positions. For a singleton use the same formal slots. The remaining fixed letters may be any fixed choice in the singleton case.

We record the composition rule explicitly. If we can make a chosen set of orbit identifications by one filling, we can make them in each of $l$ blocks independently, so that the color of a concatenation depends on the input of each block only up to those identifications. Choose block lengths from first to last. At block $j$ allow as colors the tables of original colors for all raw earlier words and all choices of the $l-j$ later input letters. There are at most
$$
 r^{\,|E|^{\,n_1+\cdots+n_{j-1}+l-j}}
$$
such tables. Pick fillings in reverse order. The earlier raw words guarantee that later insensitivities persist. Each block can use the same prescribed active count if that count is independent of the color bound.

For the involution, add its orbits one at a time. Build $l$ blocks insensitive on the earlier orbits, then choose the outer filling for the next orbit in the induced coloring of $E^l$. Earlier identifications persist since the two active maps preserve each earlier orbit. This multiplies the active count by two and proves the assertion for the involution. The trivial group uses a single active slot.

For $|K|>2$ take a normal subgroup $H$ of index two. Such a subgroup exists by the class equation, which supplies a central involution, and induction on the quotient, taking the inverse image of an index-two subgroup. Apply the block construction with $H$ to get an induced coloring on $(E/H)^l$, with $l$ chosen for the quotient involution. Lift its filling to $E$ using representatives for constants and a fixed lift in $K$ for the nonidentity action. Expand inside the blocks. The active count is the product and is independent of $r$, closing the induction. This argument is the part of the solvable-group word theorem needed here. See also [Kanellopoulos–Karamanlis, §§5–6](https://arxiv.org/abs/1905.04892).

For the isometric assertion, first use the certified filling of length $m$ with $b>0$ active slots for $G$ on $X$. Let $E\subset X^m$ consist of its values and their images under the certifying 2-group. Apply the color construction to $E$ with active count $b'$. Take $Y=(bb')^{-1/2} E^l$, using concatenated Euclidean coordinates. The two successive fillings before scaling multiply squared distances first by $b$, then by $b'$. After scaling they give precisely the asserted embedding. The fixed value of $b'$ makes $Y$ available before coloring.

## 5. The grid at scale one

Choose a Hales–Jewett length $n$ for $s$ letters and $r$ colors. For completeness, the finite alphabet induction works as follows. For a prescribed dimension $l$, make each of $l$ variable blocks insensitive to the last two letters. With the same table bound as in §4, use a block length at least the number of table colors. Among the words consisting of $j$ copies of one letter followed by the other filling the block, two have the same table. Vary the intervening interval. Choose the blocks in reverse order. Restrict the induced coloring to the first $s-1$ letters, taking $l$ to be their line length. The line extends to the last letter by changing one block at a time. The one-letter case takes length one.

Choose $\eta$ with $0<q=\eta/(1+\eta)<1/n$, and take the two lists of §3. Put $\alpha_t=(1/t-q)/(1-q)$ for $1\le t\le n$. Partition $[0,1]$ at the $\alpha_t$ and at zero. For each label $i$, concatenate $\sqrt{|J|}g_i$ for the successive intervals $J$. Replacing $g_i$ by $f_i$ in the intervals ending at or before $\alpha_t$ gives another vector in the same coordinate-permutation orbit. For a pair of labels the resulting squared distance is
$$
 [\alpha_t+q(1-\alpha_t)]\|a_i-a_j\|^2
   = \|a_i-a_j\|^2/t .
$$

Form all length-$n$ concatenations of the original label vectors and close under independent slot permutations inside the intervals of every letter position. Apply §4 to this finite union of orbits. Color words by their images. On a monochromatic line with $t$ variable positions, in each variable position perform the indicated replacement for that $t$, independently in each role. The colors persist by orbit constancy. Common fixed slots cost zero, and the $t$ variable positions give exactly the original squared distances. All resulting points belong to $Y$, which is contained in $D^N$ for the finite set $D$ of its coordinate entries. This proves the positive direction.

## 6. Arithmetic audit

Represent a real algebraic number by a squarefree polynomial and an isolating rational interval, with a separate rational convention if desired. Signs, field operations and positive square roots admit uniform finite algorithms. For instance use squarefree resultants for arithmetic, root isolation by Sturm division and interval refinement. We detail the separation and selection steps since the number of dependent coordinates in §10 is variable.

All real algebraic samples used later can be obtained with rational interval tests. For a monic annihilating polynomial $p$ of degree $d$ take the determinant of multiplication by $p(X+T)$ on $\mathbb Q[X]/(p(X))$ with polynomial parameter $T$. It is monic of degree $d^2$. At a difference $\beta-\alpha$ of roots it vanishes since evaluation at $\alpha$ gives a nonzero left null vector. Remove the power of $T$ at zero and use the reciprocal polynomial root bound. This gives a positive rational lower bound on distinct root separations. The same procedure applied to $p$ itself after removing its power of $X$ bounds nonzero magnitudes from below. Thus narrowing an enclosing interval decides signs, including zero. For rational factoring one may normalize to a primitive integer polynomial, take $d+1$ distinct integers where it does not vanish, and interpolate candidate integer factors from the finitely many divisors of its values. Gauss's lemma and exact division justify this search.

If $H(Z)$ is monic over a presented real number field $K$ and has opposite signs at rational endpoints, bisect using signs in $K$, stopping separately at a rational zero. The determinant of multiplication by $H(Z)$ on a rational basis of $K$ is a monic rational polynomial $p(Z)$ divisible by $H(Z)$ in $K[Z]$, by the adjugate identity applied to $1$. Successive sign brackets specify a root since the variation of $H$ on a bracket is bounded by its length times a fixed bound obtained by telescoping the monomials. The same brackets therefore specify a root of $p$. For its squarefree part $q$ use $p\mid q^{\deg p}$ to see that $q$ on the midpoints becomes arbitrarily small.

Here is a finite sign test giving an isolating interval for this last root. Bézout's identity for $q,q'$ and bounds on the Bézout coefficients on the starting box give a fixed rational $c>0$ such that $|q'(z)|\ge c$ whenever $|q(z)|$ is sufficiently small there. On the box enlarged by one, binomial expansion gives $|q(z+t)-q(z)-tq'(z)|\le Ct^2$ for $|t|\le1$ with a fixed rational $C$. Choose $0<h<1$ rational with $Ch<c/4$ and $2h$ smaller than the root separation. Once the bracket length is below $h$ and the midpoint $z$ satisfies both the smallness condition and $|q(z)|<ch/4$, the values at $z\pm h$ have opposite signs. This interval contains the entire bracket and isolates a root of $q$. The bisection real for $q$ on that interval agrees with the one for $H$ by root separation, all statements being verified at each requested precision. Store the new root by its finite polynomial and isolating data before the next triangular step. This avoids accumulating any hierarchy of real sign oracles when the number of dependent coordinates is an input.

For the field presentation, combine two real generators at a time. For squarefree rational polynomials $p,q$ of degrees $m,n$, work in $\mathbb Q[X,Y]/(p(X),q(Y))$. The classes of $X^iY^j$ for $i<m,j<n$ are a basis. In a splitting field the values of $X+cY$ on the $mn$ pairs of roots are all distinct off at most $\binom{mn}{2}$ rational values of $c$. Hence one of $0,\ldots,\binom{mn}{2}$ gives an invertible matrix of powers through $mn-1$, by the Vandermonde determinant. Test those matrices over $\mathbb Q$. This expresses both coordinates as polynomials in one generator. The irreducible factor for the selected real value is found by the rational factoring and root-isolation tests just given. The auxiliary splitting field for this argument needs only finitely many adjunctions. If an irreducible divisor is needed in a coded intermediate field, choose a monic positive-degree divisor of least degree by the arithmetic least-number principle and adjoin a root by its finite quotient. This is an existence argument in PA and imposes no factoring oracle on the rational computation.

In §§1–5 the only unbounded searches beyond this arithmetic use §2's polynomial elimination and strict rational inequalities with established solutions. The coloring statements in §§4–5 quantify over finite tables. All inductions, including those on group order and template length, are ordinary induction on numerical codes. Thus this is a paper proof in PA of the single uniform assertion in the statement.

One immediate extension covers a list specified by **algebraic squared distances**, since a Gram matrix of differences can be recovered by polarization and factored over the real algebraic numbers. The proof makes no assumption that the coordinates initially shown to the observer are in the field generated by those distances.

## 7. A first-order statement for arbitrary real relation ideals

There is a way to include configurations with transcendental coordinates without coding a real number by a numerical approximation. The distinction to keep track of is the size of a forcing grid. A uniform finite bound on that size can contain information that each individual algebraic specialization loses.

Use affine-span coordinates, with $s\ge2$ and $d\ge1$. Let $X=(X_{ij})$ be $sd$ indeterminates, grouped in points $X_i$. The input consists of $s,d$ and a finite list of generators of a proper prime ideal $I$ in $\mathbb Q[X]$. Primality is an arithmetic hypothesis on the code, quantified over pairs of polynomial codes. Write
$$
 R=\mathbb Q[X]/I,\qquad F=\operatorname{Frac}(R),\qquad a_i=X_i\bmod I .
$$
Require a nonzero $d$-rowed minor of the matrix of differences from $a_1$, and nonzero squared distances between distinct roles. Write $\delta(X)$ for the product of one such minor and the squared distances, so $\delta\notin I$. The tensor test $\mathrm{Tens}(I)$ is exactly the system of §1 with these $a_i$ in this $F$. No separability idempotent is assumed.

Let $V(I)$ here consist of **real algebraic** tuples satisfying the given generators. Use the following hypothesis on algebraic realizations.
$$
 \forall f\in\mathbb Q[X]\setminus I\quad
 \exists x\in V(I)\quad f(x)\ne0. \tag{2}
$$
A finite chart explaining this condition is given in §10. For each $g\notin I$ and integer $B\ge1$ put
$$
 X_I(g,B)=\{x\in V(I):\delta(x)\ne0,\ \max_{i,j}|x_{ij}|\le B,\ |g(x)|\ge1/B\}.
$$
Write $\mathrm{Grid}_{M}(x,r)$ for the grid assertion in the introduction with both $N$ and $|D|$ at most $M$. The bound is on dimension and alphabet cardinality. There is no bound on the heights or degrees of the algebraic numbers in the alphabet.

**General theorem.** PA proves uniformly for these inputs that the following conditions are equivalent.

* $\mathrm{Tens}(I)$ holds.
* There exists $g\notin I$ such that
  $$
   \forall r,B\ge1\quad \exists M\ge1\quad
   \forall x\in X_I(g,B)\quad \mathrm{Grid}_{M}(x,r). \tag{3}
  $$
* The same assertion holds with just $r=r_0=(2s+1)^s$.

There is a stronger negative conclusion. If the tensor test fails then
$$
 \forall M\ge1\quad \exists f_M\notin I\quad
 \forall x\in V(I)\quad
 f_M(x)\ne0\ \Longrightarrow\ \neg\mathrm{Grid}_{M}(x,r_0).
 \tag{4}
$$
The separate implications from success to (3) and from failure to (4) hold even without (2). For real inputs, §10 shows that the relation ideal contains exactly the information needed to determine the finite Ramsey property in the original scale.

**Arithmetic of the test.** In $F$ use pairs of polynomials with denominator outside $I$. Equality reduces to ideal membership after clearing denominators. To test the tensor condition, form $R'=F[Y]/I(Y)$ on a second copy $Y$ of the variables. Then $F\otimes_{\mathbb Q}F$ is the localization of $R'$ at the polynomials in $\mathbb Q[Y]\setminus I(Y)$. Here $I(Y)$ in the quotient means the ideal generated by the given list over $F$. Its intersection with $\mathbb Q[Y]$ consists precisely of the copies of elements of $I$, by division with the original rational Gröbner basis. Multiplication $m$ is evaluation at $Y=a$ and inverts those denominators.

Compute the kernel of the evaluation equations for $P$ over $R'$. This is an ordinary polynomial-module elimination over $F$. For the evaluation matrix $E$ on the list of matrix entries, take the graph generators $(e_j,E e_j)$ and the relations $(0,h e_i)$ for $h$ a generator of $I(Y)$. Eliminate the second component and reduce the first modulo $I(Y)$. The images generate the desired kernel. The elimination rule follows from division in a block order putting every term of the component to be removed above the other terms. A vector involving only retained terms can only be reduced using basis vectors with retained terms alone. Localizing gives the full kernel over the tensor product, by clearing denominators in a finite system. The multiplied spatial blocks of the kernel generators span all attainable blocks over $F$, because every scalar lifts via the left copy of $F$. Thus a finite linear system tests membership of $I_d$ in this span and supplies a witness if successful.

The computations just used are the polynomial divisions of §2, now with arithmetic in $F$. In any fixed finite list in $F$ one can also compute all rational linear relations. Clear a common denominator and take the normal forms of the numerators modulo $I$. The coefficients of their finitely many monomials give a rational matrix.

## 8. Uniform grid size on bounded realizations

Assume the tensor test succeeds. Symmetrize the witness as in §1 and expand it as a finite sum of pure tensors of affine rows in $F^{d+1}$. Take a rational basis $w_1,\ldots,w_k$ of just the span of the rows appearing on the two sides of this sum. This gives a rational symmetric matrix $C$ and gradient matrix $U$ as in §2, with $U C U^t=I_d$ in $F$. The evaluation tensor vanishes already on the finite rational span of the displayed evaluation values. Indeed choose a basis of that span and compute the tensor coefficients by ordinary rational linear algebra. Equivalently the tensor square of an inclusion of rational vector spaces is injective, which for a finite identity can be checked on the finite spans containing its relations.

Apply §2 to these finite row and evaluation spaces. This gives one rational function $\nu$ of finite support on $\mathbb Z^k$, independent of any real specialization. Let $g\notin I$ clear the denominators of the entire list of rows. For $x\in X_I(g,B)$ all their evaluations specialize, $U(x) C U(x)^t=I_d$, and every formal equality of two evaluations remains an equality. A specialization may merge several evaluation values. Their coset sums still vanish since a merged sum is a sum of zero sums. These are all the cancellation identities needed by §3.

We verify that the choices in §§3–5 can be bounded uniformly for the prescribed $B,r$. Choose the word length $n$ and rational $\eta$ as in §5. There is an explicit rational $R_1\ge1$ bounding the Frobenius norm of $U(x)$ throughout $X_I(g,B)$. For each numerator after clearing with $g$, sum the absolute values of its coefficients times the corresponding powers of $B$ and multiply by $B$ to allow for the denominator. Fix also a rational $c\ge1$ bounding the Frobenius norm of $C$.

For a particular $U=U(x)$ let $H=\operatorname{im}(U^t)$. On $H$ we have
$$
 v^tCv\ \ge\ R_1^{-2}\|v\|^2
$$
since for $v=U^t a$ the left side is $\|a\|^2$. Choose rational $0<\epsilon\le1$ with $\epsilon R_1^2<\eta/12$, and $L\ge c+2c^2R_1^2+1$. Put $S_0=\epsilon P_H+L P_{H^\perp}$. Both $S_0$ and $S_0+C$ are bounded below by $\epsilon I$. For the second inequality use the orthogonal decomposition $v+w$ with $v\in H$, $w\in H^\perp$, bounding the absolute mixed term by
$$
 2c\|v\|\|w\|\le (2R_1^2)^{-1}\|v\|^2+2c^2R_1^2\|w\|^2 .
$$
Round $S_0$ symmetrically to multiples of $1/J$ with $J>2k/\epsilon$. The Frobenius error is less than $\epsilon/2$. The rounded $S$ and $S+C$ are positive definite and
$$
 \operatorname{tr}(USU^t)\le(3\epsilon/2)R_1^2<\eta/3 .
$$
All entries of $S$ have absolute value at most $L+1$, so only finitely many rational matrices $S$ have to be considered.

For each such positive pair, the laws $P,Q$ and the third-difference decomposition in §3 are fixed. The constants in the estimates there can be bounded using $R_1$ alone for the projected norms. For example $\|Uz\|^2\le R_1^2\|z\|^2$ bounds every displacement cost and the projected variance of each centered step. Thus the walk length and denominator clearing, and consequently both row-list lengths, admit a common finite upper bound. Appending the Cholesky rows adds at most $d$ entries. The subsequent word and permutation constructions have size bounds depending only on these lengths, the input sizes and $r$. For detail, the initial set in §5 has at most $s^n$ words before taking permutation orbits. Both the permutation group and the orbit closure are bounded by the resulting coordinate count and this word count. The constructions of §4 depend only on finite action tables and color counts. Maximize their output sizes over the finitely many tables of the bounded orders. In the final set $Y$, at most $N|Y|$ different coordinate entries occur. Taking $M$ to bound this number and $N$ gives (3).

## 9. Finite obstruction over a nonzero algebra

We adapt the [classification paper's separation argument, §2](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/build/sections/02-tensors.tex) to finite equation systems. Assume the tensor test fails and fix $M$. There are finitely many pairs $1\le m,N\le M$ for the alphabet size and dimension. For each pair put $W=\{1,\ldots,m\}^N$. A pattern is a list $\mathcal E$ of ordered $s$-tuples of distinct words from $W$ such that every $r_0$-coloring of $W$ makes some tuple monochromatic. Enumerate all such lists without repeated tuples by testing the finite color tables. We will exclude every pattern by a nonzero denominator.

For a given pattern, introduce variables $b_1,\ldots,b_m$ for the scalar alphabet entries. For each tuple $(w_1,\ldots,w_s)\in\mathcal E$ introduce separate scalar variables $v_j$ and $d$-tuples of variables $u_j$ for $1\le j\le N$. Impose the polynomial equations
$$
 b_{(w_i)_j}=v_j+a_i\cdot u_j\quad(1\le i\le s,\ 1\le j\le N),
 \qquad \sum_{j=1}^N u_j u_j^t=I_d . \tag{5}
$$
There are no inequalities in these equations. Over the reals, for a tuple with $\delta\ne0$, every realization of the prescribed distances gives (5). Indeed map the $d$ chosen independent differences from $a_1$ to the corresponding differences of the new points. Their Gram matrices agree by polarization. The resulting linear map is an isometry. Each remaining image has the required scalar products with the chosen differences and its prescribed norm, so the difference from its prescribed linear combination has squared norm zero. Translation determines the constant vector. This proves the assertion also over the real algebraic numbers.

**Claim.** The equations (5) generate the unit ideal in the finite polynomial ring over $F$. Otherwise take the quotient algebra $E$ by their ideal. It is a nonzero commutative $F$-algebra, with the natural copy of $F$ injected. We will work with its coordinate classes, without requiring that $E$ be a field.

Let $V$ be the finite-dimensional $F$-span in $E$ of all the entries of the rows $(v_j,u_j)$, all the $b_h$, and $1$. Use just the rational span $W_0$ of those rows and the additional constant rows $(b_h,0)$. Evaluation $e_i(v,u)=v+a_i\cdot u$ takes $W_0$ to $V$. On $W_0\otimes_{\mathbb Q}W_0$ take the rational linear map
$$
 \Phi\big((v,u)\otimes(v',u')\big)
 =\big((e_i(v,u)\otimes e_i(v',u'))_{1\le i\le s},\ u(u')^t\big)
 \quad\text{in}\quad
 (V\otimes_{\mathbb Q}V)^s\oplus\operatorname{Mat}_d(E).
$$

We show that $y=(0,\ldots,0,I_d)$ is outside the image. Suppose a tensor maps to $y$. Its entries in affine coordinates form an array over $V\otimes_{\mathbb Q}V$. In an $F$-basis $r_1,\ldots,r_t$ of $V$, write this array as
$$
 \sum_{\lambda,\mu} (r_\lambda\otimes r_\mu)\,P^{\lambda\mu},
 \qquad P^{\lambda\mu}\in\operatorname{Mat}_{d+1}(F\otimes_{\mathbb Q}F).
$$
The notation means multiplication of the two scalar factors into their corresponding basis vectors. This expansion is unique by the finite direct sum decomposition of $V$ over $F$. Since every $a_i$ belongs to $F^d$, each $P^{\lambda\mu}$ separately solves the homogeneous evaluation equations. Write $C^{\lambda\mu}$ for its spatial block after multiplication in $F$. Then
$$
 \sum_{\lambda,\mu} r_\lambda r_\mu C^{\lambda\mu}=I_d\quad\text{over } E.
$$
The linear system $\sum c_{\lambda\mu} C^{\lambda\mu}=I_d$ therefore has a solution over $F$. An inconsistent row over $F$ would remain inconsistent in the nonzero algebra $E$. Now $\sum(c_{\lambda\mu}\otimes1)P^{\lambda\mu}$ solves the very tensor test assumed to fail. This proves the assertion about $y$.

Restrict the codomain to the direct sum of the individual coordinate projections of the rational span of the image and $y$, with one projection for each of the $s$ tensor blocks and one for the matrix block. Rational elimination gives a functional $\ell$ on this space, vanishing on the image and taking $y$ to $1$. Write its components as $\ell_i$ and $L$. With $h_i(b_h)=\ell_i(b_h\otimes b_h)$, define
$$
 H_i(w)=\sum_{j=1}^N h_i(b_{w_j})\quad(w\in W).
$$
These are rational numbers. Applying $\ell$ to the tensors of each constant row with itself gives $\sum_i H_i(w)=0$ for every word. Applying it to the self-tensors of the rows for one tuple, and summing over $j$ using (5), gives
$$
 \sum_{i=1}^s H_i(w_i)=-L(I_d)=-1
 \qquad ((w_1,\ldots,w_s)\in\mathcal E).
$$
Color $w$ by the $s$ interval labels of the $H_i(w)$ modulo $2$ as in §1. On a monochromatic tuple the sum of the differences $H_i(w_i)-H_i(w_1)$ would be strictly within $1$ of an even integer, contradicting the last equation. This contradicts the defining property of $\mathcal E$ and proves the claim.

All rational spaces in this separation are finite, even if $E$ has infinite dimension. Compute $F$-relations by polynomial normal forms in the presentation of $E$ and then rational relations as in §7. For tensors, expand the two factors in rational bases of the finite spans of their entries. Thus the separation uses only finite matrices. No maximal ideal, choice of a basis of all real numbers, or algebraic zero-set theorem is needed.

For each pattern, take a representation of $1$ as a polynomial combination of its equations over $F$, available by the claim. Clearing its finitely many denominators yields a polynomial $f_{\mathcal E}\notin I$ which vanishes on any specialization in $V(I)$ where the pattern has a solution of (5). Indeed after clearing, the identities are polynomial identities modulo the generators of $I$. Take $f_M$ to be $\delta$ times the product of these polynomials for all sizes and patterns, using $1$ for an empty product. This is outside $I$ by primality. Any grid of the indicated size with $f_M(x)\ne0$ supplies a pattern by listing all congruent tuples of words, and the real distance argument gives a solution of (5). This proves (4).

## 10. Bounded realizations and the meaning for real points

We prove the elementary strengthening of (2) used to finish the arithmetic argument. For every $g\notin I$ there is **one** $B$ such that
$$
 \forall f\notin I\quad \exists x\in X_I(g,B)\quad f(x)\ne0. \tag{6}
$$
The bound in (6) is fixed before $f$ is given, hence before the bound $M$ in (4). Without that order of choices, (3) would not rule out (4).

Choose a maximal algebraically independent sublist $T$ of the coordinates of $a$ in $F$, and list the other coordinates as $z_1,\ldots,z_l$. Independence of a proposed sublist is tested by eliminating the other variables from $I$. In this paragraph use $T$ also for independent variables and $Z_j$ for the remaining variables. For each $j$, take the monic minimal polynomial of $z_j$ over $\mathbb Q(T)(z_1,\ldots,z_{j-1})$ and express its coefficients using the earlier power bases. We get triangular equations
$$
 H_j(T,Z_1,\ldots,Z_j)=0,\qquad H_j\text{ monic in }Z_j,
$$
with coefficients in $\mathbb Q(T)$. This uses finite arithmetic. For instance search for the first degree giving a dependence of $1,z_j,z_j^2,\ldots$ over the preceding field, by expanding each power against the preceding basis and testing over $\mathbb Q(T)$. For these tests the relations among polynomials in $Z$ over $\mathbb Q(T)$ are precisely the extension of $I$ after inverting the nonzero polynomials in $T$. This follows by clearing denominators. It gives ordinary normal-form linear algebra over $\mathbb Q(T)$. Maximality of $T$ ensures termination.

The products $\prod_j z_j^{i_j}$ with $0\le i_j<\deg_{Z_j}H_j$ form a basis of $F$ over $\mathbb Q(T)$ by successive division. Thus every generator of $I$ reduces to zero by monic division from the last variable backwards. If $f\notin I$, reduce an expression for its inverse in this basis. The product with $f$ reduces to $1$. It follows that, outside the zeros of a finite list of nonzero polynomial denominators in $T$, every solution of the triangular equations satisfies the generators of $I$ and has $f\ne0$. Only the denominators for the inverse calculation have to depend on $f$.

In characteristic zero each last-variable derivative of $H_j$ evaluated at the coordinate tuple is nonzero, by irreducibility over the preceding field. Apply (2) with the product of $\delta g$, the fixed denominators, and the numerators of these derivatives. This gives one real algebraic sample satisfying the triangular equations with simple roots and $\delta g\ne0$. Choose bounded rational open intervals about its coordinates on which the fixed denominators and $\delta$ remain nonzero and $|g|$ has a positive rational lower bound. Choose $B$ for these bounds. We can shrink the intervals so that for each $j$ the values of $H_j$ at the two endpoints in $Z_j$ have opposite signs throughout the earlier intervals. Start at $j=l$ and proceed backwards. A simple root gives opposite signs at sufficiently close rational endpoints. The strict signs persist on a smaller box about the earlier coordinates by polynomial continuity, after clearing nonzero denominators. Shrinking earlier intervals preserves all later sign requirements. All searches here are finite sign and rational interval estimates, for example by bounding the variation of each monomial on a bounded box.

For the given $f$, choose rational values in the final $T$-box avoiding the denominator polynomials for the inverse of $f$. A nonzero polynomial cannot vanish on a product of rational samples with more choices per variable than its degree. Apply this to their product. Take successive real algebraic roots in the resulting intervals, using the endpoint signs. This proves (6), including the empty $T$-list or empty dependent list with the corresponding operations omitted. Applying (6) with $f=f_M$ proves the incompatibility of (3) at $r_0$ with (4). The general theorem follows.

This proof also gives a finite certificate equivalent to (2) for the prime ideals under consideration. Construct the triangular equations over the chosen independent sublist and specify one algebraic sample of the original equations at which the fixed denominators and triangular derivatives are nonzero. Condition (2) gave such a sample. Conversely, use the same interval argument there, omitting $\delta$ and $g$, and avoid the denominator of the inverse of any prescribed $f\notin I$. This proves (2) from the sample.

**Comparison with the usual real formulation.** The following explains the interpretation of the arithmetic theorem. For an actual finite real tuple in affine-span coordinates take its ideal of all rational polynomial relations. The ideal is prime and is finitely generated. Indeed its leading monomials have a finite divisibility basis by the finite-dimensional exponent argument of §2, and corresponding polynomials generate by division. In the triangular construction above one may begin at the actual real tuple. Every required denominator and derivative is nonzero there. The same open-box argument with rational independent parameters and real algebraic dependent roots proves (2). Conversely the simple-root box obtained from (2) contains a tuple with precisely the relations $I$. In the ordinary real interpretation choose the independent coordinates algebraically independent in their intervals and take the successive roots. Such coordinates can be chosen successively since a field generated by finitely many reals over $\mathbb Q$ and its algebraic elements in $\mathbb R$ are countable. The inverse calculation for each $f\notin I$ rules out any extra relation.

For a real tuple with this ideal, the positive construction in §8 works at the tuple itself. Its nonzero denominator $g$ stays nonzero, and the finite rounding, walks, square roots and words work over the reals with the same size estimates. In the negative case the polynomial identities giving $f_M$ work over the reals as well, and $f_M$ cannot vanish at the tuple. Consequently with real alphabets there is no finite forcing grid of any size at $r_0$. Every finite subset of $\mathbb R^N$ is contained in such an ambient coordinate grid. Thus every finite subset admits an avoiding coloring at $r_0$.

To compare with colorings on the whole of $\mathbb R^N$ in ordinary mathematics, impose for every congruent tuple the closed condition on color assignments that its entries do not all have the same color. They have the finite intersection property by the finite result, so compactness of the product of finite discrete color spaces gives an avoiding coloring. In the positive case a forcing grid already works for every coloring of its ambient space. This last compactness comparison belongs to the usual interpretation of the original problem. The PA theorem quantifies only over number codes and proves the equivalence with (3) and the obstruction (4) in the failure case without that comparison. It takes a finite presentation of the exact relations as input and makes no claim to find them from numerical approximations.

## 11. Why the uniform bound matters

One consequence stated entirely with rational points is the following. Fix $r_0=19^9$. For every $M$ there are **nine rational points on the unit circle** for which $\mathrm{Grid}(A,r_0)$ holds but $\mathrm{Grid}_M(A,r_0)$ fails. Thus a bound depending only on the number of points, dimension, colors and even the coordinate field $\mathbb Q$ is impossible.

For the proof use the determinant in [the classification paper, §7](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-classification-of-finite-Euclidean-Ramsey-configurations-September-23-2026/build/sections/07-consequences.tex). Take nine independent indeterminates $t_i$ and set
$$
 a(t)=\big((1-t^2)/(1+t^2),\,2t/(1+t^2)\big),\qquad p(t)=(1,a(t))^t .
$$
Use the kernel $I$ of substitution $X_i\mapsto a(t_i)$ in the rational function field. It is prime and has a finite presentation by elimination. Introduce the parameters, the defining graph equations after clearing denominators, and an inverse for the product of the denominators. Eliminate the parameters and the inverse. The graph quotient is the polynomial ring in the parameters with that product inverted, which proves the kernel assertion. Specializing any three parameters to $0,1,-1$ verifies generic full rank, and the two-point tests follow in the same way. The coordinate field is $\mathbb Q(t_1,\ldots,t_9)$ since $t=a_2(t)/(1+a_1(t))$, with subscripts here denoting the two scalar coordinates.

The tensor product embeds in the rational function field on two independent parameter lists $T,U$ by localization. Its nine evaluation rows are $p(T_i)^t\otimes p(U_i)^t$. Their determinant is nonzero. In this particular rational expression specialize the nine pairs to $\{0,1,-1\}^2$. No displayed denominator vanishes. The matrix is a Kronecker square of the three rows $p(0)^t,p(1)^t,p(-1)^t$ whose determinant is $2$. The square has determinant $64$. The kernel over the rational function field is zero and the multiplied identity block is impossible.

Now (4) supplies $f_M$. Its pullback to the parameters is a nonzero rational function. Choose rational parameters avoiding its numerator, all collisions and the zeros of the chosen affine minor by the finite polynomial sample argument in §10. These give the asserted failure for grids bounded by $M$. The points are spherical and rational, so §§1–5 supply an unrestricted finite grid at the same color count. All of this last example is a uniform PA argument with integer and rational codes.
