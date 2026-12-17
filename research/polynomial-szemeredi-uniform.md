# Uniform polynomial Szemerédi in Peano arithmetic

## Statement

Write $\Lambda=\mathbb Z^r$, $P_0=0$, $P_i(n)=\sum_{b=1}^d p_{ib}n^b$ with $p_{ib}\in\Lambda$, and $0<\delta\le1$ rational. The arithmetic conclusion proved here is
$$
 \begin{gathered}
 \forall r,d,k,(p_{ib}),\delta\quad \exists H\ge1\quad
 \forall G,\alpha,A\\
 \left(|A|\ge\delta |G|\ \Longrightarrow\
       \exists x\in G\ \exists n\in[1,H]\
       \forall\,0\le i\le k\quad x+\alpha(P_i(n))\in A\right),
 \end{gathered}
 \tag{P}
$$
where $G$ ranges over finite abelian groups, $\alpha:\Lambda\to G$ over homomorphisms and $A$ over subsets. In particular the rank $r$ is a variable of the sentence.

Taking $r=kd$ and $p_{ib}=e_{ib}$ gives a **single** $H(d,k,\delta)$ independent of **all** the coefficients in $G$ and of $G$ itself. This includes moment corners in every degree at every positive rational density. On the other hand, reduction modulo $2N$ in each coordinate embeds $[N]^r$ with density loss $2^r$. Apply (P) at $\delta/2^r$ and require $N$ larger than every coordinate displacement for $1\le n\le H$. Two points of the box cannot then be joined by wrapping. This gives the finite box theorem. Rational coefficients with integral values can be handled by replacing the parameter by a common denominator times a new parameter. Several parameters can be specialized to powers of one parameter with distinct base-$(d+1)$ place values for monomials of individual degrees at most $d$. To require distinct points for distinct polynomials, first dilate the parameter past every nonzero integral root of a nonzero component of each difference. This last convention concerns the integer box conclusion. In arbitrary finite groups the assertion is exactly (P).

This is a paper proof using arithmetical conservativity of $\mathsf{ACA}_0$ over PA. It gives no practical bound on $H$. The compact coloring step follows the idea in §3.5 of the Bergelson–Leibman paper cited below. Details are given here. Appendices A and B give arithmetic proofs of the two finite lemmas. The classical recurrence theorem is due to [Bergelson and Leibman](https://people.math.osu.edu/leibman.1/papers/psz.pdf). I use the finite formulation and the joint averaging idea in [the repository checkpoint, §§1 and 3](history/editions/c9800d9dd847-polynomial-szemeredi-pa.md.txt). I give the needed parts here, including the uniformity of the induction.

### How the rank enters

We will have a system $X$, a subgroup $D$ of the acting lattice, and a factor $Y$ over which translates in $D$ have finite approximations. The additional condition in this proof is on **the coefficients of the approximations**. They are bounded products of dual functions for subwords of a fixed finite word $V$ of directions. A simultaneous Cauchy–Schwarz argument controls all of them by the same box seminorm.

This lets us perform the polynomial estimate on one cube for a word extending $V$. Each step adjoining a complementary direction is a compact extension over the preceding corner factor, with coefficients of the required form. The rank increases by one. All the corner projections used in this recursion commute, so arbitrary finite chains are computed by composition of contractions from one table. A relative square is used locally at the end of a step, after the factors have been identified. We never have to compute a new sequence of cube measures on one relative square after another. Such an iteration to variable depth would require additional justification in $\mathsf{ACA}_0$.

## 1. Directional cubes and their dual functions

Work with real bounded functions on a probability system $X$ carrying the commuting action $T^a$, $a\in\Lambda$. Factors mean invariant closed function algebras, closed in $L^2$ on each bounded ball in sup norm. We also use the same letter for the associated closed $L^2$ subspace. Write $E_A$ for conditional expectation onto a factor $A$.

A word $V=(v_1,\ldots,v_l)$ is a finite list of nonzero lattice vectors with repetitions allowed. A subword is obtained by keeping any subset of positions in order. Write $C_V$ for the cube with tensor integrals
$$
 \int_{C_V}\prod_{\omega\in\{0,1\}^l} f_\omega(x_\omega)
 =
 \lim_B \mathbb E_{h\in B}\int_X
    \prod_\omega T^{\sum_i\omega_i h_i v_i} f_\omega .
\tag{1}
$$
Here $B$ ranges over integer boxes as their shortest side grows. For the empty word $C_\varnothing=X$. The linear joint-Cauchy lemma gives the $L^2$ limit of the averages before integration, uniformly in box starts. Indeed the actions of $\mathbb Z^l$ are $h\mapsto T^{\sum_i\omega_i h_i v_i}$. In the application the original system is a cylinder limit of finite actions, so a violation at one tolerance would select a bad pair of boxes for each proposed threshold. A control function bounding their coordinates and the finite lemma give a finite list of thresholds. One sufficiently late finite approximant preserves the finitely many strict violations of squared norms, contradicting that lemma. Bounded approximation extends this from cylinders to bounded $L^2$ names.

In particular $C_V$ is invariant under the diagonal action and under the shift by $T^{v_i}$ on either face $\omega_i=0$ or $\omega_i=1$, keeping the other face fixed. For the latter face reindex $h_i$, and for the former also use diagonal invariance. Forgetting a side by restricting to its zero face gives the smaller cube. Permuting the labeled sides gives the correspondingly permuted cube. Appending $w$ gives the relative square of $C_V$ over the invariants of diagonal $T^w$. To see this, keep the last interval fixed while taking the other side limits, then send the last length to infinity. Joint convergence identifies the iterated limit, and the last average is the mean ergodic projection. Thus for $l\ge1$
$$
 U^V_X(f)^{2^l}
 =\int_{C_V}\prod_\omega f(x_\omega)\ \ge0,
\qquad
 \lim_H\mathbb E_{1\le h\le H}
 U^V_X(f T^{hw} f)^{2^l}
 =U^{V,w}_X(f)^{2^{l+1}}.
\tag{2}
$$
Iterating (1) in two blocks also gives
$$
 U^{U}_{C_V}\left(\bigotimes_{\omega} f\right)^{2^{|U|}}
 =U^{V,U}_X(f)^{2^{|V|+|U|}}
\tag{3}
$$
for each nonempty word $U$, with diagonal actions on the left. Both sides use just the original cube table.

The dual function of bounded entries on the puncture of $C_V$ is
$$
 D_V(g_\omega:\omega\ne0)
   = E_{C_V}\left(\prod_{\omega\ne0} g_\omega(x_\omega)\ \middle|\ x_0\right),
\tag{4}
$$
viewed on $X$. The empty dual function is 1. Equivalently (4) is the unintegrated limit in (1) with entry 1 at the origin. Let $Z_V(X)$ be the factor generated by the dual functions for $V$. In particular $Z_\varnothing(X)$ consists of constants. Subwords give subfactors by the face identity.

### Products of dual functions

For $V\ne\varnothing$, let $c$ be any finite product of dual functions of subwords of $V$ with all entries bounded by 1. Then
$$
 \left|\int_X f c\right|\le U^V_X(f).
\tag{5}
$$
The bound is independent of the number of factors. Use independent increments $h_{ai}\in[H]$ in the finite averages for the $a$-th dual, one for each of its retained positions $i$. These products converge in $L^2$ by (4) and bounded telescoping. Each nonroot entry at a vertex $J$ in that factor has translation $\sum_{i\in J}h_{ai}v_i$.

For $i=1,\ldots,l$ in turn, translate the underlying point by $tv_i$, subtract $t$ from every $h_{ai}$ at that position and average over $t\in[B]$. For fixed $B$ the change in the average is $O(B/H)$ with a constant depending on the finite data, by the interval boundary estimate. Surviving entries with $i\in J$ are independent of $t$. Drop their product by Cauchy–Schwarz in all variables outside $t$. Squaring the remaining average creates two copies indexed by $t_i^0,t_i^1$, sharing the same $h_{ai}$. This permits the next change of variables, as previous translations commute with it. Every nonroot entry disappears in one of the steps. Letting $H$ grow at fixed $B$, the $2^l$-th power of the left side of (5) is bounded by
$$
 \mathbb E_{t_i^0,t_i^1\in[B]}\int_X
 \prod_{\omega} T^{\sum_i t_i^{\omega_i}v_i}f .
$$
Translate out the all-zero vertex. Conditional on the $t_i^0$, the differences $t_i^1-t_i^0$ are independent and uniform on translated intervals of length $B$. The uniformity in box starts in (1) gives (5) as $B\to\infty$.

It follows that for bounded $f$
$$
 E_{Z_V(X)} f=0 \quad\Longleftrightarrow\quad U^V_X(f)=0
 \qquad (V\ne\varnothing).
\tag{6}
$$
One direction pairs $f$ with the dual function having all entries $f$. The other follows from (5) and density of the linear span of products in the generated factor. Bounded continuous functions of finitely many bounded generators can be approximated uniformly by polynomials, and clipping gives dense lists at prescribed bounds.

### Restriction to a factor

If $A$ is any invariant factor of $X$, then
$$
 Z_V(A)=A\cap Z_V(X),\qquad E_A E_{Z_V(X)}=E_{Z_V(X)}E_A .
\tag{7}
$$
Indeed (4) for entries in $A$ gives the same function whether formed intrinsically or in $X$, by the unintegrated linear averages. Thus $Z_V(A)\subseteq A\cap Z_V(X)$. For bounded $f\in A$, the residual from its intrinsic projection has zero intrinsic $U^V$, hence also zero ambient $U^V$ by (1). By (6) it is orthogonal to $Z_V(X)$. Thus the ambient projection maps $A$ into itself and restricts there to the intrinsic one. Self-adjointness gives commutation. For the empty word the assertion is immediate. In particular all the projections $E_{Z_V(X)}$ commute, and the projection onto any finite intersection is their product.

## 2. Compact approximation with controlled coefficients

Let $A$ be a finite intersection of absolute factors $Z_U(X)$, allowing $A=X$. Fix a word $V$, a finitely generated subgroup $D\le\Lambda$, and put $Y=Z_V(A)$. We use the following condition $K(A,D,V)$. In the rank induction $D$ will be a direct summand, but intermediate sums may be nonprimitive.

For every bounded $f\in A$ and every rational $\eta>0$, there are finitely many fixed bounded functions $a_i\in A$ and a numerical bound $C$ such that, for each $s\in D$, one can find coefficients $c_{i,s}\in Y$ with
$$
\left\|T^s f-\sum_i a_i c_{i,s}\right\|_2<\eta .
\tag{8}
$$
Each $c_{i,s}$ is zero or a product of at most $C$ dual functions on the **original** $X$ of subwords of $V$, with all entries bounded by 1. The empty product is allowed. Fixed scalars are absorbed into the $a_i$. If entries initially have larger known bounds independent of $s$, normalize them and absorb the resulting fixed factors into the same list.

Here are the closure properties needed below.

1. For fixed $A,D,V$ the class of bounded $f$ satisfying (8) is invariant under translations, is closed under linear combinations and products, and is closed under bounded $L^2$ limits. For translations one may translate all entries in each dual function by (4). For products first clip approximants to the respective input bounds and approximate clipping by a polynomial on the known bounded range of each sum. This preserves the allowed form after expansion and gives a uniform sup-norm bound at most one more than the input bound. Then telescope products. The limit claim follows by approximating the input once and using isometry for every translate. In the coded interpretation the limit function already has a name, or a convergence modulus is supplied. No operation extracts an arbitrary limit from a program that merely converges.
2. If $W$ contains $V$ as a subword and $Y\subseteq Z_W(A)\subseteq A'\subseteq A$, the condition passes to $K(A',D,W)$. Indeed $Z_W(A')=Z_W(A)$ by (7). For $f\in A'$ project (8) onto $A'$. Its coefficients are already in $Y\subseteq A'$, so only the fixed $a_i$ change. Their replacements are $E_{A'}a_i$. The same products of ambient dual functions still work for $W$.
3. At fixed $A,V$ the condition for $D_1$ and $D_2$ implies it for $D_1+D_2$. Apply (8) for $D_1$ at tolerance $\eta/2$. Translate by an element of $D_2$, and approximate each of the $J$ fixed $a_i$ under $D_2$ at tolerance $\eta/(2(1+J))$. Products with the translated old coefficients are allowed and remain in $Y$. Passing to a finite-index enlargement uses a finite union of lists for coset representatives, with unused terms set to zero.

**Adding one direction.** Suppose $K(A,D,V)$ holds. Append to $V$ any word to make $W$, and let $w$ be nonzero. Set
$$
 A'=Z_{W,w}(A),\qquad Y'=Z_W(A)=Z_W(A').
$$
Then $K(A',\mathbb Zw,W)$ holds. To prove this, work on the intrinsic $W$-cube of $A$, with root $x$ and puncture denoted by $z$. A dual generator of $A'$ has the form
$$
 g(x)=E_{C_W(A)}\big(b(z)L(x,z)\mid x\big),
\tag{9}
$$
where $b$ is a bounded punctured tensor. In fact the tensor on the other half of the $(W,w)$-cube can be replaced by its bounded invariant projection $L$ under diagonal $T^w$ on the $W$-cube by the relative-square identity. Approximate $L$ in $L^2$ by a finite sum $\sum_i a_i(x)b_i(z)$ of bounded tensors. For every integer $n$ the translate $T^{nw}g$ is then approximated by
$$
 \sum_i a_i(x)\, E_{C_W(A)}\big(b_i(z)\,T^{nw} b(z)\mid x\big)
$$
with error at most $\|b\|_\infty$ times the error of the tensor approximation, since $L$ is invariant. Each coefficient is a dual function for $W$ with entries in $A$, so belongs to $Y'$ and agrees with the ambient dual function by (7) and its proof. Project the $a_i$ onto $A'$. The resulting approximation has form (8), and property 1 extends it from the generators to all bounded functions in $A'$. For $W$ empty, (9) is just an invariant function and the coefficients can all be 1.

Property 2 also gives $K(A',D,W)$, so property 3 gives $K(A',D',W)$ for the primitive saturation $D'$ of $D+\mathbb Zw$. The saturation has finite index over the sum and is a direct summand by integer row and column reduction. If $w$ lies in a complement of $D$ the rank increases by one.

## 3. The characteristic estimate on one absolute cube

Choose a complement $\Delta$ with $\Lambda=D\oplus\Delta$. Let $Z$ be the join of the factors $Z_{V,U}(A)$ over all finite words $U$ of nonzero directions of $\Delta$, including the empty word. For distinct polynomials $S_j\colon\mathbb Z\to\Delta$ vanishing at zero and bounded $f_j\in A$, suppose one marked $f_m$ is orthogonal to $Z$. Suppose first that $\Delta\ne0$. Fix $w_*\in\Delta\setminus\{0\}$ and put $V^+=(V,w_*)$. This is nonempty even at the initial node. We claim
$$
 \lim_{N\to\infty}\mathbb E_{1\le n\le N}
 U_X^{V^+}\left(\prod_j T^{S_j(n)} f_j\right)^{2^{|V^+|}}=0.
\tag{10}
$$
The averages on the left are scalar averages on $C_{V^+}$ with diagonal action and entries $F_j=\bigotimes_\omega f_j$. For every nonempty word $U$ of directions in $\Delta$, (3), (6) and (7) give $U_{C_{V^+}}^U(F_m)=0$, since $Z_{V^+,U}(A)\subseteq Z$. For a single slot the integrals are zero by orthogonality to $Z_{V^+}(A)$. The polynomial exhaustion technique (PET) proves (10) for several slots.

**PET calculation.** Normalize to 1-bounded entries. In any scalar integral with at least two distinct zero-constant exponents first choose an unmarked one of maximal degree of difference from the mark. Subtract it inside the integral and drop its unshifted function by Cauchy–Schwarz after averaging. This gives a norm average with the mark of maximal degree and with nonconstant exponents and differences.

At a nonlinear norm row use a lag correlation with a fresh variable $h$. Duplicate the nonlinear exponents at $n$ and $n+h$ and keep each linear exponent $an+c$ once, combining its functions as $F_iT^{ah}F_i$. Keep the unshifted marked nonlinear input. Subtract an unmarked exponent inside the resulting scalar integral, and drop its function by Cauchy–Schwarz. If a lower degree occurs, choose a least-degree exponent. When all degrees agree choose outside the marked leading class if possible. If there is only one leading class choose an exponent of maximal degree of difference from the mark. That degree is maximal among all differences by the triangle bound on degrees. Thus the mark stays maximal. All calculations are over the polynomial ring in the earlier lags, measuring degree in $n$. The fresh lag prevents a shifted nonlinear copy from colliding with an unshifted one. Duplication leaves the numbers of leading vector classes by degree unchanged, and subtraction strictly decreases that tuple in high-to-low lexicographic order. The fixed-width descending-tuple argument is numerical even when degree is an input. For a total descending path of a given program index the first coordinate would attain a minimum, and the tail gives a total path at shorter width. Induct on width for all such indices.

At the linear terminal, for distinct nonzero slopes $a_i$ the upper limiting $L^2$ norm is at most $2U^{U}(F_m)$ for the list
$$
 U=(a_m,\;(a_m-a_j)_{j\ne m}).
$$
Constants in the exponents merely translate the inputs. For one slope use mean ergodicity. For more slopes take a van der Corput correlation at lag $h$, remove an unmarked slope by subtraction and Cauchy–Schwarz, and apply the preceding norm bound. The marked input is $F_m T^{h a_m}F_m$ up to translation and the new list consists of the differences $a_m-a_j$, independent of $h$. Apply Jensen in $h$ and then (2) for the added direction $a_m$. The factor 2 in the squared van der Corput estimate and the factor 2 in the preceding bound give 2 after taking the square root. The tensor identities needed at this terminal use (1)–(3) only on the original cubes. The marked entries after translation, differentiation and multiplication are still tensors of repeated bounded functions.

For explicit numerical bookkeeping let $L$ be the number of nonlinear steps and $M_t$ the limsup of the norm of row $t$ after specializing its $t$ lags. For every finite window $H$ one has
$$
 M_t^2\le H^{-1}+2\mathbb E_{1\le h\le H}M_{t+1}.
$$
Indeed average the first $H$ translates at boundary cost at most $2H/N$, square by Jensen, and group the off-diagonal pairs by lag. All subtractions and mergers remain valid upon specialization even if a degree drops. At the terminal take the product of a formally nonzero component from each slope and slope difference. Off its zero set the terminal bound is zero by the hypothesis on the marked entry. A nonzero polynomial of total degree $e$ vanishes on at most an $e/H$ fraction of $[1,H]^L$, by induction using the univariate root bound on its last variable and the leading coefficient for the exceptions. Thus the average of $M_L$ over this box is at most $e/H$. If $M_0\ge\delta_0>0$, Jensen and the row inequality give averages of $M_t$ at least $\delta_t$ with $\delta_{t+1}=\delta_t^2/4$ once $H\ge\max_t 2/\delta_t^2$. Taking $H>e/\delta_L$ as well is impossible. This proves (10).

**Variable coefficients.** In all cases, for $c_n$ zero or a product of dual functions as in (8),
$$
 \lim_N \mathbb E_{1\le n\le N}
 \left|\int_X c_n\prod_j T^{S_j(n)} f_j\right|=0.
\tag{11}
$$
For $\Delta\ne0$ use (5) for $V^+$, Jensen and (10). Each coefficient still uses subwords of $V^+$, and the pointwise majorant in (5) works for every admissible choice. This controls absolute errors even for time-dependent coefficients at $V=\varnothing$. For $\Delta=0$ there is just one complementary exponent, zero, and $Z=Y$. The integrand in (11) has zero integral at each time by $c_n\in Y$ and orthogonality.

## 4. Induction on codimension

Write $\operatorname{Rec}(A)$ if for every $0\le f\le1$ of positive integral in $A$ and every finite family of $\Lambda$-valued polynomials $p_i$ vanishing at zero, including $p_0=0$,
$$
 \liminf_N\mathbb E_{1\le n\le N}\int\prod_i T^{p_i(n)} f>0.
$$
We prove
$$
 K(A,D,V),\quad \operatorname{Rec}\big(Z_V(A)\big)
 \quad\Longrightarrow\quad \operatorname{Rec}(A)
\tag{12}
$$
by induction on $\operatorname{rank}\Delta=r-\operatorname{rank}D$, for all words, direct summands, and finite intersections $A$ as in §2. The initial application is $A=X$, $D=0$, $V=\varnothing$. Then (8) holds identically and the base consists of constants.

First prove recurrence for $Z$ from §3. For $\Delta=0$ this is just the assumed recurrence of $Y=Z_V(A)$. Otherwise enumerate the nonzero directions in $\Delta$ in one infinite sequence $w_1,w_2,\ldots$ with each repeated infinitely often, for instance by successive finite boxes in a basis. Put $W_j=(V,w_1,\ldots,w_j)$ and $A_j=Z_{W_j}(A)$. Then $A_0=Y$ and the $A_j$ increase to $Z$, since every finite word in the complement occurs as a subword. At step $j+1$ the last paragraph of §2 gives $K(A_{j+1},D',W_j)$ with larger rank and $Z_{W_j}(A_{j+1})=A_j$. Also $A_{j+1}$ is still a finite intersection of absolute factors by (7). The smaller-codimension hypothesis proves recurrence of $A_{j+1}$ from recurrence of $A_j$.

Recurrence passes to the increasing join. For $0\le f\le1$ of positive integral on $Z$ choose $0<2a<\int f$ and put $u=\min(1,f/a)$. If the family size is $q$, take $b_j$ a ramp of $E_{A_j}u$ rising from 0 to 1 on $[1-1/(2q),1-1/(4q)]$. Since $E_{A_j}u\to u$ in $L^2$ and the limiting ramp has positive integral, some $b_j$ has positive integral. For the latter positivity one can multiply the limiting ramp by the nonzero positive part $(f-2a)_+$. Conditional on $A_j$, the product $\prod_i T^{p_i(n)}u$ has expectation at least $1/2$ wherever $\prod_i T^{p_i(n)} b_j>0$, by the union bound. Equivalently multiply by that product and integrate. Now $f\ge au$ and recurrence of $b_j$ give the claim.

To lift from $Z$ to $A$, separate $p_i=R_i+S_i$ in $D\oplus\Delta$ and list the distinct compact parts as $R_1,\dots,R_u$ and the distinct complementary parts as $S_1,\dots,S_s$, including zero in both lists. We can first discard duplicate polynomials. If $q$ is the original list length, its product dominates the $q$-th power of the distinct product, so Jensen on the point and time averages transfers a positive lower mean back to the full list. We may prove recurrence for the whole grid of sums $R_i+S_j$ because $0\le f\le1$. Write
$$
 F_n=\prod_{i=1}^u T^{R_i(n)}f,\qquad H_n=E_Z F_n .
$$
We claim
$$
 \lim_N\mathbb E_{1\le n\le N}\left(
 \int\prod_j T^{S_j(n)}F_n-\int\prod_j T^{S_j(n)}H_n
 \right)=0.
\tag{13}
$$
At arbitrary tolerance approximate $F_n$ uniformly in $n$ in $L^2$ by a finite sum of fixed bounded $A$-functions times coefficients in $Y$ as in (8). Multiply the approximants in (8) for $f$, using the polynomial clipping argument to keep the resulting sum bounded by 2 independently of the tolerance. For example clip each approximant by a polynomial within a sufficiently small $\xi$ of clipping to $[0,1]$, with $(1+\xi)^u\le 2$. Projecting the sum onto $Z$ leaves its coefficients unchanged. Telescope the two approximated products in (13) and expand. Each term has one marked fixed input $a_i-E_Za_i$ orthogonal to $Z$ and all other inputs fixed and bounded. The variable coefficient is a product of translated coefficients from (8), still covered by (11). Therefore every term tends to zero in absolute mean. The two initial approximation errors in (13) are bounded by the tolerance times a constant depending only on $s$. Sending the tolerance to zero proves (13). The bounds in (5) and (11) apply to every allowed choice of coefficients at each time. One can use them on each finite averaging interval without selecting an infinite sequence of witnesses.

## 5. A compact approximation over $Z$

We need a slightly more precise consequence of (8) over the enlarged base $Z$. The linear span of the functions
$$
 K*\phi(x)=E_{A\times_Z A}\big(K(x,x')\phi(x')\mid x\big)
$$
is dense in $L^2(A)$ when $\phi$ ranges over bounded functions and $K$ over bounded kernels invariant under the diagonal action of $D$. For a proof, suppose $u\in L^2(A)$ is orthogonal to all these functions. For a bounded $b$ write $L_b$ for the diagonal $D$-invariant projection of $b\otimes b$ on the relative square. It is bounded by $\|b\|_\infty^2$. For the truncation $u_B$ of $u$ to $[-B,B]$, the mean ergodic theorem on $D$ gives
$$
\lim_N\mathbb E_{s\in [-N,N]^{\operatorname{rank}D}}
 \|E_Z(b T^s u_B)\|_2^2
=\langle u_B,L_b*u_B\rangle.
$$
Here box coordinates are in a fixed basis of $D$. For rank zero the average is a single term. The right hand side tends to zero since $\langle u,L_b*u_B\rangle=0$ and $\|L_b*u_B\|_2\le\|b\|_\infty^2\|u\|_2$. The error of replacing $u_B$ by $u$ in the norm on the left is uniformly at most $\|b\|_\infty\|u-u_B\|_2$. Consequently the mean of $\|E_Z(bT^su)\|_2$ tends to zero. Now approximate $T^su$ by (8) over $Z$ at tolerance $\eta$, using a bounded truncation first and $Y\subseteq Z$. Pair with $T^su$. The averaged pairings of the approximants tend to zero by the preceding assertion for the finitely many $a_\ell$ and the common coefficient bound. Thus $\|u\|_2^2\le\eta\|u\|_2$, as required.

For a given $0\le f\le1$ and any $\tau>0$, choose $g=\sum_{\ell=1}^J K_\ell*\phi_\ell$ close to $f$ and bounded finite tensor approximations $L_\ell=\sum_r a_{\ell r}\otimes b_{\ell r}$ of $K_\ell$. Take a supplied rational $M_\ell$ bounding $|\phi_\ell|$ for each $\ell$. Such bounds are part of the dense lists, and the exact essential supremum is unnecessary. Put
$$
 G_s=\sum_{\ell,r}a_{\ell r}\,E_Z(b_{\ell r}T^s\phi_\ell),
\quad e_1=2E_Z|f-g|^2,\quad
e_2=2J\sum_\ell M_\ell^2
 E_Z^{\rm rel}|K_\ell-L_\ell|^2.
$$
Here $E_Z^{\rm rel}$ projects from the relative square to its common base. First choose $g$, then the approximations after $J$ is known, to ensure $\int(e_1+e_2)<\tau$. Invariance gives $T^s(K_\ell*\phi_\ell)=K_\ell*(T^s\phi_\ell)$. Conditional Cauchy–Schwarz gives for all $s\in D$
$$
 E_Z|T^sf-G_s|^2\le T^se_1+e_2.
\tag{14}
$$
In particular the error from approximating the kernel itself is unshifted. Indeed the contribution before summing over $\ell$ is $E_Z\left|(K_\ell-L_\ell)*(T^s\phi_\ell)\right|^2$. Jensen for the first-coordinate projection followed by $E_Z$ bounds this by $M_\ell^2 E_Z^{\rm rel}|K_\ell-L_\ell|^2$. The coefficient vectors of $G_s$ belong to one fixed bounded box.

## 6. Simultaneous compact returns over the larger factor

Choose positive rationals $a<\int f/4$ and $\epsilon$ with $3u\epsilon<a^u/2$. Choose (14) with $\tau$ so small that the following $Z$-function $b$ has positive integral. Use the product of a ramp of $E_Z f$ from 0 to 1 on $[a,2a]$ and decreasing ramps of $e_1,e_2$ from 1 to 0 on $[\epsilon^2/4,\epsilon^2/2]$. Indeed $\int b\ge\int f-2a-4\tau/\epsilon^2$. Fix a finite mesh on the box of coefficients in (14), fine enough that two coefficient vectors in one mesh neighborhood give linear combinations differing by at most $\epsilon$ in sup norm. Use the same mesh size with the translated $a_{\ell r}$.

If $d$ bounds the polynomial degrees, use the lattice $D^d\oplus\Delta^d$. For a lattice point $z=(z_b^D,z_b^\Delta)_{1\le b\le d}$ define
$$
 r_p(z)=\sum_b z_b^D p^b,\qquad
 s_p(z)=\sum_b z_b^\Delta p^b.
$$
Let $v_{ij}(m)$ have entries the degree-$b$ coefficients of $R_i,S_j$ times $m^b$. Thus $r_p(v_{ij}(m))=R_i(mp)$ and similarly for $S_j$. Use the finite polynomial van der Waerden theorem to choose a finite set $Q$ and $M\ge1$ such that every mesh coloring of $Q$ has a monochromatic grid $z+v_{ij}(m)$ in $Q$, $1\le m\le M$. Appendix A gives the arithmetic proof for these vector labels. The zero shift ensures that $z$ itself is present.

For fixed $p\ge1$ color a point $z'\in Q$ by the mesh neighborhood of the coefficient vector of $G_{r_p(z')}$ translated by $T^{s_p(z')}$. In detail, take products of the one-coordinate piecewise linear hat weights on the mesh. The weights are nonnegative, sum to 1, and have support within one step of their mesh point in each coordinate. Assign to an ordinary coloring the product of its selected weights over $z'\in Q$. Group these products by the first monochromatic certificate $(z,m)$ of the coloring, obtaining $Z$-weights $\lambda_{z,m}$ summing to 1. Let
$$
 B_p=\prod_{z'\in Q} T^{r_p(z')+s_p(z')} b
       \prod_{z'\in Q} T^{s_p(z')} b.
$$
Recurrence on $Z$ gives positive lower mean of $\int B_p$ since all the exponents are polynomials in $p$ vanishing at zero. Extra zero terms can be inserted.

On $B_p\lambda_{z,m}>0$, fix $j$ and compare $z+v_{ij}(m)$ with the point for which $R_i=0$ at the same $j$. Both complementary translations are $s_p(z)+S_j(mp)$. By (14) and the two families of cutoffs, both approximation errors in conditional $L^2$ over $Z$ are at most $\epsilon$. Their approximants differ by at most $\epsilon$ because their translated basis functions are identical and the mesh colors agree. The distance between the actual translates is therefore at most $3\epsilon$. Also the reference translate has conditional mean $>a$. Conditional Jensen on its $u$-th power and telescoping against the other translates give
$$
 T^{r_p(z)+s_p(z)+S_j(mp)}H_{mp}\ \ge\ a^u-3u\epsilon>a^u/2 .
$$
These implications are inequalities after multiplication by $B_p\lambda_{z,m}$, so no evaluation in individual fibers is needed. Multiplying over $j$, integrating and summing gives
$$
(a^u/2)^s\int B_p\le |Q|\sum_{m=1}^M
\int\prod_j T^{S_j(mp)}H_{mp}.
$$
Each $n\le MN$ occurs at most $M$ times in the sum over $p\le N$. Thus the projected integrals have positive lower Cesàro mean, with the passage from multiples of $M$ to all lengths by nonnegativity. Equation (13) finishes (12).

## 7. Uniform coding and the passage to PA

### Conditional expectation on the dense lists

The order of the projections matters. First we give the construction of one projection and then specify the tables used in the induction. Use real rational cylinder functions, identifying functions at squared distance zero without first deciding which atoms have mass zero. A fast name has errors at most $2^{-n}$ in $L^2$ at its $n$th approximation. With a supplied bound $B$, clip each approximant to $[-B,B]$. The product error on a bounded list is at most $\sum_i\|f_i-g_i\|_2\prod_{j\ne i}B_j$ if the two entries at each position have common bound $B_i$. This applies also on different coordinate copies by the marginal identities.

Suppose norms and a list of vectors are computable relative to $D$. For a fixed dense input $q$ enumerate the rational span $(y_i)$ and put $d^2=\inf_i\|q-y_i\|_2^2$. The strict test $d^2<a$ has a finite positive witness relative to $D$. Using the Turing jump $D'$ bracket $d^2$ and select vectors with excess squared distance below $2^{-2n-4}$. The inequality

$$
 \|y_i-y_j\|_2^2\le
 2(\|q-y_i\|_2^2-d^2)+2(\|q-y_j\|_2^2-d^2)
$$

follows by applying the parallelogram identity at their midpoint. The selected vectors have a fast limit after rounding the vector names to the same precision. Taking rational variations in each generating direction gives orthogonality of the residual, so the map is the orthogonal projection. A single jump suffices for all numerical indices and dense inputs. For later program names first approximate the **input** on this dense list and apply contraction. This avoids a fresh infimum over functions depending on such a program.

For a unital rational algebra of bounded functions, the closed span contains clipped functions and positive parts. On $[-B,B]$ the Bernstein approximation to an $L$-Lipschitz function has error at most $BL/\sqrt n$ by binomial variance. Apply this first to bounded algebra elements and then use Lipschitz continuity on names. Products of bounded elements of the closed span are obtained by clipping their approximants and using the product estimate. If $P$ is this projection and $f\le B$, put $h=(Pf-B)_+$. Then $\|h\|_2^2=\langle f-B,h\rangle\le0$. The lower bound follows in the same way, including positivity. For a bounded factor element $a$, testing against the dense algebra gives $P(af)=aPf$ by approximation. Thus $P(f^2)-(Pf)^2=P((f-Pf)^2)\ge0$ for bounded $f$. For nonnegative bounded $f$ and integer $u\ge1$, apply $P$ to the scalar inequality $x^u\ge y^u+u y^{u-1}(x-y)$ with $x=f$, $y=Pf$. The linear term vanishes by the module rule. The inequality for numbers follows by factoring $x^u-y^u$ and comparing each term of the quotient to $y^{u-1}$ on the two sides of $y$. It passes from cylinders to the bounded names by the product estimate. This proves the conditional rules used above without coding a partition into level sets of a general function.

### Order of construction

Here are the details of the comprehension budget. If the finite assertion fails, take the least coded counterexample for each time cutoff. Use the law of the periodic binary configuration $v\mapsto1_A(x+\alpha(v))$, $x$ uniform in its finite group. The nested dyadic cell procedure on the first finitely many cylinder probabilities, retaining cells visited at unboundedly many cutoffs, gives a limiting invariant cylinder code in $\mathrm{ACA}_0$. This is one construction on the countable lattice $\mathbb Z^r$. For the indicator $f$ of label 1 at the origin, $\int f\ge\delta$ and all the prescribed positive-time correlations are zero.

Use the following fixed sequence of arithmetical table constructions. Each item costs a fixed finite number of arithmetical comprehensions uniform in every listed number parameter. In particular the number of blocks does not depend on $r$.

1. On $X$ form one table of least Cauchy stages for translated rectangular linear averages on bounded cylinder tensors for **all** words $V$. The finite joint-Cauchy argument in Appendix B proves totality. The failure witnesses used to define a control function in that proof need not be collected as part of the table. Its defining Cauchy predicate itself is arithmetic on the cylinder data. This gives both the integrals on $C_V$ and the $L^2(X)$ names in (4). Any diagonal side limits on a previously formed cube used in (2) or (3) are identities between entries of this table. The tensor lists on these spaces are dense by their construction.
2. Form the projection tables for $Z_V(X)$ simultaneously. For each $V$ take the rational algebra of (4) on cylinder entries and project a dense list onto its closed span. One can enumerate rational linear combinations and use the infimum distance to choose successive near minimizers. The parallelogram identity makes these Cauchy with a prescribed rate once the errors of squared distances are small. This is an arithmetic least-stage construction on the previous table. Conditional expectation preserves bounds, as seen by testing against positive parts of violations in the closed algebra. Clipped approximants give dense lists at fixed rational bounds. To order the constructions in (7), first take $A=Z_U(X)$ for individual words $U$. Its projected cylinder lists at each rational bound are already available. For every pair $U,V$ use the same infimum-distance construction on the algebra of $V$-duals with inputs from those lists. These inputs are dense at fixed bounds by contractivity, and the dual is continuous there by telescoping. Thus the intrinsic projection used to prove pairwise commutation is available in one simultaneous arithmetic table, before any intersections are taken. More explicitly, take $A=Z_U(X)$ and denote this intrinsic projection for $V$ by $Q_V$. For a bounded projected cylinder $g$ on $A$ put $h=g-Q_Vg$. Its all-$h$ dual formed in $X$ agrees with the intrinsic one by uniform bounded approximation in the unintegrated box averages. Hence $\langle h,D_V(h,\ldots,h)\rangle=0$ for nonempty $V$. By (6) its **ambient** projection is zero, while $Q_Vg$ belongs to the ambient factor. This proves (7) on a dense list before using commutation to prepare any other factor. Having proved commutation, compute the projection for an intersection of $t$ factors by finite composition. To achieve error $\eta$, use error below $\eta/(t+1)$ on the initial input and at each projection, since the maps are contractions. The same intrinsic calculation on the resulting projected lists now applies at once to all finite intersections and all words $V$. By (7) its outcome is already the restriction of the ambient projection. Neither calculation iterates the infimum operation along the list of factors. For the intrinsic cubes $C_V(A)$ use the lifted tensor lists of $A$ and the ambient integrals (1). The invariant projection $L$ in (9) is the diagonal mean ergodic limit on this tensor space. Its table can be formed at once for all $A,W,w$. The mean ergodic split is into the closed span of generator differences and its fixed orthogonal complement. Averages of differences telescope, and limits are coded by the arithmetic Cauchy predicate on the given dense lists.
3. For every numerical tuple $(A,D,V,\Delta)$ as in §4 code the projection onto its join $Z$. On a bounded dense list use the increasing limit of projections $E_A E_{Z_{W_j}(X)}$. Their squared norms increase and the squared distance of two stages is the difference of these squared norms. Thus the joint Cauchy-stage table is arithmetical in item 2, even though both $j$ and the length of $V$ are unbounded. For $\Delta=0$ use $E_A E_{Z_V(X)}$ directly.
4. For all these numerical tuples form the relative squares $A\times_Z A$ used in §5. For tensors use $\int (a\otimes b)=\int E_Z a\,E_Z b$. Finite sums and products give all required inner products, and the two marginals give the usual error bounds under bounded approximation. For the relative square first use pairs of ambient cylinder atoms $C,C'$ with masses $\int E_Z1_C\,E_Z1_{C'}$. These masses are nonnegative and consistent under refinement and have the original marginals. Restrict the resulting tensor space to the closed span of tensors with entries in $A$. This avoids any requirement to find level-set partitions of general factor functions. The copies of a bounded $z\in Z$ agree, since the squared distance of the two copies is $2(\int z^2-\int(E_Z z)^2)=0$. Testing against first-coordinate or base functions gives

$$
 E_x(a\otimes b)=aE_Z b,\qquad
 E_Z^{\rm rel}(a\otimes b)=E_Z a\,E_Z b .
$$

Both maps are contractions on the ambient pair space. On the restricted tensors the first takes values in $A$ by the module rule. Thus the contractions and the conditional square in (14) require no new projection table. Form a joint table of diagonal $D$-invariant projections on bounded rational tensor lists by the box mean ergodic theorem as in item 2. For a diagonal invariant projection of a bounded tensor use the finite box averages themselves as approximants at the recorded Cauchy stages. They have a common sup bound. This gives bounded names for the kernel squares in (14), even when a general near minimizer for a closed subspace would have no such specified bound. Use one more joint table for projection onto the closed span of $L_b*\phi$, with $b,\phi$ in the bounded projected cylinder lists of $A$, by the infimum-distance construction. In §5 these countable tests suffice for $L_b$ and arbitrary bounded inputs by approximation. An orthogonal witness to failure of density can be taken by subtracting the span projection from a dense-list entry. Its truncations and all the pairings used there have names in the same tables. Thus (14) uses only finite choices from already coded lists. **None of these relative squares supplies a new ambient cube system to the induction.**

### A fixed bound on the tables

For specificity let $D_i$ be the $i$th Turing jump of the computable sets. Under the counterexample hypothesis the least-counterexample procedure is total. The following is one sufficient bound for building the names in items 1–4.

| Table | Data available |
| --- | --- |
| $D_1$ | Whether a given rational dyadic cell is visited after a prescribed numerical cutoff. |
| $D_2$ | Unbounded visits of the rational counterexample laws to the dyadic cells, hence fast limiting cylinder masses. |
| $D_3$ | Joint Cauchy stages from item 1, all absolute cube laws and all cylinder duals. |
| $D_4$ | All absolute projections and their finite compositions on cylinders. Thus all finite intersections have bounded dense lists at this level once (7) is established. |
| $D_5$ | The intrinsic projections for pairs and for finite intersections, the intrinsic invariant tables, the join limits of item 3 and the relative pair laws with both conditional maps. |
| $D_6$ | Diagonal invariant projections on all relative pairs, hence $L_b$ and all the listed contractions. |
| $D_7$ | Projections onto the countable spans of the listed $L_b*\phi$. |

At a Cauchy stage the failure test is existence of two later approximants at distance **strictly** above a rational tolerance, enumerable in the preceding table. The complementary weak estimate suffices by working at extra precision. For a mean ergodic table the split proving convergence and the Cauchy stage test each use the original list and norms. The latter tests actual finite averages and does not call the projection used to prove convergence. Likewise the $D_5$ argument proving commutation supplies a justification of the $D_4$ products, without being a subroutine in their evaluation. At an intersection of $t$ factors return a cylinder after each projection with error below $\eta/(t+1)$, so the length $t$ affects accuracy and running time only.

Join the finitely many tables into one oracle. Conditional projections on arbitrary fast names use contractivity on approximants. Bounded tensor products, dual functions and their finite products use the telescoping error bound from the marginals. For a kernel contraction, replacing the kernel by an $L^2$ approximant costs at most its error times the sup bound of the input, and replacing the input costs its $L^2$ error times the bound of the kernel. Conditional moments, polynomial clipping, ramps and mesh weights therefore have fast names relative to the same oracle. All statements use numerical program indices for such names. Bounds on functions can be imposed by zero $L^2$ norms of positive parts of violations, and factor membership by zero projection residual. Existence of approximants at a strict tolerance requires only ordinary number quantifiers over indices and numerical witnesses. The closure arguments for (8) use a finite collection of choices at each requested tolerance. The limsups of norm rows in §3 can be compared to rational thresholds directly by their defining arithmetic predicates.

Consequently (12) has one arithmetic induction formula, quantifying over numerical codes for finite intersections, words, direct summands, bounded names and finite families. The premise (8) is itself arithmetic in the oracle. Recurrence for a name amounts to a positive rational lower bound valid beyond a numerical stage. The subsidiary induction on $j$ uses that same oracle and all such names on $A_j$. The children use finite intersections from item 2, so the oracle is available **before** either induction. This is the reason a new conditional-projection table is unnecessary at each increment of rank. The treatment of indices can be made entirely syntactic. On an input name, produce the code of a machine which calls the input to the higher precision dictated by contractivity or the finite telescoping bound. Induction asserts totality at every requested precision for these codes. There is no assertion that the oracle lists all total machines.

For example, validity of a fast name is a universal-existential numerical test relative to the oracle, using totality and the pairwise weak Cauchy estimates. Once the names are valid, a strict error test has a finite witness and membership in a factor is a weak zero test. The quantifier pattern for (8) runs over an input and tolerance, one fixed list and bound, a translate, and a coefficient list with a finite error witness. Validity of the indicated names uses the same predicate throughout. In §5 the span over the listed kernels suffices because $L_b*\phi$ for general bounded $b,\phi$ follows by the product estimate and the two contractions. Thus orthogonality of the selected residual to $L_b*u_B$ uses no projection onto a span defined from the final oracle's own total programs.

Applying (12) at $D=0$ contradicts the zero correlations of the origin indicator. The uniform finite assertion is arithmetic. Arithmetical conservativity of $\mathrm{ACA}_0$ over PA therefore gives the informal PA result. See [AC-1 and the direct fixed-table alternative AC-2](../verification/conservation.md). The argument does not provide a formal derivation or an explicit numerical bound.

## Appendix A. The finite polynomial coloring lemma

Given any finite list $\mathcal P$ of zero-constant vector polynomials into $\mathbb Z^m$ and $q\ge1$, some box $[-B,B]^m$ has the following property. Every $q$-coloring has $x$ and $1\le t\le B$ with $x$ and all $x+P(t)$ in the box of the same color. The argument is a finite color-focusing proof, compare [Walters, §§2–3](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/walters.pdf#page=4).

Discard zero polynomials. The weight of the family is the tuple of numbers of distinct leading vectors at each degree, from highest to lowest. Use a fixed width equal to a bound on the degree and suppose the result known for smaller weights and arbitrary color counts. The empty family is trivial. Choose $p\in\mathcal P$ of least degree.

For $0\le j\le q$ obtain a bound $B$ that guarantees points $x_0,\dots,x_j$ and positive times $t_1,\dots,t_j$ of total sum at most $B$, such that all points below lie in the box and for all $l<k\le j$ and $P\in\mathcal P$,
$$
 \chi\big(x_k+P(t_{l+1}+\cdots+t_k)\big)=\chi(x_l).
$$
Start with $x_0=0$. Given the bound $B$ at $j-1$, take the reduced family
$$
 R_{P,N}(t)=P(t+N)-P(N)-p(t),
 \qquad 0\le N\le B,\quad P\in\mathcal P .
$$
It has smaller weight. All higher leading classes are unchanged, and at the least degree the class of $p$ drops while the other classes are translated injectively. Let $B'$ be the lower-weight bound for $q^{(2B+1)^m}$ colors. On the $B'$ box use the refined coloring $z\mapsto(\chi(z+y))_{y\in[-B,B]^m}$. It yields $z,t$ with the same refined color at all $z+R_{P,N}(t)$ as at $z$. For this calculation and the new chain it suffices to start with the larger box of radius
$$
 B+B'+\max_{1\le t\le B'}\|p(t)\|_\infty.
$$
Take the previous chain for the coloring $y\mapsto\chi(z+y)$ of the $B$ box. Translate its points by $z$ and append the point $z+x_{j-1}-p(t)$ and time $t$. For each $l\le j-1$ use $N=t_{l+1}+\cdots+t_{j-1}$, with the empty sum zero. The new point shifted by $P(N+t)$ equals
$$
 z+R_{P,N}(t)+x_{j-1}+P(N).
$$
Here $x_{j-1}+P(N)$ is in the old box, so refined equality and the old chain give the required color. The radius and time bounds follow from their definitions. At $j=q$ two of the $q+1$ points have the same color. The later point and the sum of the intervening times give the assertion.

This induction is arithmetic. If any families of degree at most $d$ fail for any color count in a given dimension, take the lexicographically least failing weight by minimizing its entries successively. The assertion that a given prefix has a failing completion is one arithmetic formula on finite codes, so numerical induction on the prefix length suffices even for variable $d$. The argument just given contradicts minimality.

## Appendix B. Finite joint Cauchy with rational arrays

This is a rational version of the finite lemma in §3.1 of the [scalar notes](history/editions/c9800d9dd847-polynomial-szemeredi-pa.md.txt), following [Zorin-Kranich’s reduction](https://arxiv.org/pdf/1111.7292#page=9). Let $T_0=1,T_1,\dots,T_j$ be commuting permutation actions of $\mathbb Z^m$ on a finite probability space whose positive rational weights are preserved by the actions. Use rational inputs $|f_i|\le1$ and write
$$
 A_B(u)=\mathbb E_{g\in B}\left(\prod_{i<j} T_i(g)f_i\right)T_j(g)u .
$$
Given rational $0<\varepsilon\le1$, a start $M\ge1$ and a numerical control function $F$, one can produce a finite list of thresholds $L\ge M$ independent of the finite system and its inputs. For one of them, all $A_B(f_j)$ for boxes of shortest side at least $L$ contained in $[-F(L),F(L)]^m$ are pairwise within $\varepsilon$ in $L^2$.

Take $j>0$ for the following steps. Fix $0<\gamma\le1$. For an integer $s\ge1$ let $\Sigma_s$ be the polytope of $|\sigma|\le1$ such that the array $(T_j(g)\sigma)_{\|g\|_\infty\le s}$ is within sup distance $\gamma$ of a single convex combination of arrays
$$
 \left(\prod_{i<j}T_i(g)b_i\right)_{\|g\|_\infty\le s}.
$$
The $b_i$ take values in a fixed symmetric rational mesh in $[-1,1]$ with entry error at most $\gamma/(4j)$. These polytopes are symmetric and shrink as $s$ increases. They contain the sup-norm ball of radius $\gamma$ since the convex hull contains zero.

**Inversion.** For $u\ne0$ set $b_0=A_B(u)f_0/\|u\|_\infty$, $b_i=f_i$ for $0<i<j$, and $D_i(h)=T_j(-h)T_i(h)$. Then
$$
 \sigma=\mathbb E_{h\in B}\prod_{i<j}D_i(h)b_i,\qquad
 \langle u,\sigma\rangle=\|A_B(u)\|_2^2/\|u\|_\infty .
$$
The identity follows by translating each pairing by $T_j(h)$. For $T_j(g)\sigma$ change the summation variable to $h-g$. This leaves the lower actions $T_i(g)$ and replaces $B$ by $B-g$. Restoring $B$ costs at most $2ms$ divided by the shortest side, by the boundary estimate in each coordinate. Rounding the $D_i(h)b_i$ to the mesh costs at most $\gamma/4$ by telescoping. Thus $\sigma\in\Sigma_s$ whenever the shortest side is at least $\lceil4ms/\gamma\rceil$.

**Decomposition.** Put
$$
 \delta=\varepsilon^2/1000,\quad \eta(C)=\varepsilon^2/(300C),\quad
 J=\lceil8/\delta^2\rceil,\quad C_J=1,\quad
 C_{i-1}=\max(C_i,4/\eta(C_i))\quad (i>1).
$$
For any scales $s_i\le S_i\le s_{i+1}$ there is an $i$ and a rational decomposition $f_j=w+u+v$ with
$$
 w\in C_i\Sigma_{S_i},\qquad
 \sup_{\sigma\in\Sigma_{s_i}}|\langle u,\sigma\rangle|\le\eta(C_i)/2,\qquad
 \|v\|_2\le\delta/2.
$$
The possible $w+u$ form a bounded rational polytope $P_i$. The polar cap on $u$ is given by the finitely many vertex tests and is bounded since all atom weights are positive and $\Sigma_{s_i}$ contains the indicated ball. Take a closest point $y_i$ to $f_j$ in $P_i$. If all the distances exceed $\delta/2$, then
$$
 \phi_i=\frac{f_j-y_i}{\langle f_j-y_i,f_j\rangle}
$$
has pairing 1 with $f_j$, norm at most $2/\delta$ and absolute pairing at most 1 on $P_i$. Indeed the residual pairing is maximized at $y_i$ by the segment from $y_i$ to any other point. Its value there is nonnegative since zero belongs to $P_i$. For $i<k$ the polar norm of $\phi_i$ at scale $s_k$ is at most $1/C_i\le\eta(C_k)/4$ by nesting. Hence $2\phi_i$ is in the polar cap of $P_k$, so $|\langle\phi_i,\phi_k\rangle|\le1/2$. This contradicts
$$
 J^2\le\left\|\sum_i\phi_i\right\|_2^2
 \le4J/\delta^2+J(J-1)/2<J^2.
$$

All these polytope steps can be done over the rationals. Linear inequalities can be projected by eliminating a coordinate between its upper and lower bounds. Vertices of a bounded rational polytope are obtained by solving full-rank sets of active constraints. Any point whose active constraints leave a direction can be split along that direction into two points with additional independent active constraints, so the listed vertices span the polytope by convex combinations. For the closest point, enumerate affine spans of nonempty subsets of vertices, project $f_j$ onto each by rational linear equations in the weighted inner product, and retain projections in the corresponding convex hull. One of these achieves the minimum. Indeed, starting from any point of a face, moving towards the affine projection either reaches the projection or reaches a proper face without increasing distance. Induct on dimension. These arguments also give rational witnesses to the mixture and decomposition tests.

On $\{|v|>C_i\}$ replace $u$ by zero and $v$ by $f_j-w$. The exceptional measure is at most $\delta^2/C_i^2$. The new bounds are $\|u\|_\infty\le3C_i$ and $\|v\|_2\le4\delta$. The change in polar norm is at most $(1+C_i)\delta^2/C_i^2+\delta^2/C_i$ by Cauchy–Schwarz on the old $v$ there. Hence the new polar norm is less than $2\eta(C_i)$. Inversion now gives $\|A_B(u)\|_2\le\varepsilon/6$ when the shortest side is at least $\lceil4ms_i/\gamma\rceil$, since otherwise the pairing would exceed $\varepsilon^2/(108C_i)>2\eta(C_i)$.

**Threshold recursion.** For $j=0$ take the single threshold $M$. Otherwise put $\gamma=\tau=\varepsilon/(12C_1)$ and $s_1=1$. For $1\le i\le J$ run the assertion at $j-1$ with tolerance $\tau$, the same $F$, and start $\max(M,1,\lceil4ms_i/\gamma\rceil)$. Let $S_i$ be the maximum of $s_i$ and the values $F(L)$ on that list. Set $s_{i+1}=S_i$. Return the concatenation of the lists.

At the successful decomposition index, $w/C_i$ has one mixture of lower-system products working simultaneously through $S_i$. Run the lower assertion on the disjoint union of weighted copies corresponding to the mixture, multiplying the old inputs on each copy by the selected lower inputs and discarding zero weights. Averaging back over copies contracts $L^2$. At the good threshold the structured difference costs at most $C_i(\tau+2\gamma)\le\varepsilon/4$, the two uniform errors at most $\varepsilon/3$, and the two residual errors at most $8\delta$. Their sum is less than $\varepsilon$. The recursion and proof are numerical inductions on $j$ relative to the same total $F$. All successful indices and decompositions can be different for different finite systems.
