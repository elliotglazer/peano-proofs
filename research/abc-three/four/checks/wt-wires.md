# Long wires and integral copying in the finite-place comparison

Mathematical note, 17 December 2026. The argument below gives a second derivation of [E, Lemma 8.2](../../../../releases/v1.24.0/erh.tex#L3978-L3992) from its unstrengthened inputs. Here E is Peano v1.24.0, TeX SHA-256 `546f1e86c112e5687145559323e3a6dc5e5b4f6db1f9a4b2a72e3d239e2441de`. This provides a separate check of the finite-place step used in §7 of the rational abc manuscript, assembly 02, TeX SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`. The argument is independent of E's parity construction. It still uses the geometric plane and the strict height obstruction (P.4) from [S, Peano v1.23.0](../../../../releases/v1.23.0/schanuel.tex#L2376-L2409), TeX SHA-256 `a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1`. The note changes neither manuscript. Claims and checks here have author review.

## WT-W01. Input and target

Work over one totally imaginary number field $K$, with all leg positions in $\mathbf Q^2$. Tensor products group the indices at each site. A local restriction applies one linear map at each site. Allow dimension-one legs, repeated positions, and regrouping. Write $\Delta_B(d)$ for a common basis index with $d$ values shared across a finite nonempty set $B$ of sites, and $W(B)$ for half the perimeter of its convex hull, counting a segment twice. Write $|a-b|$ for Euclidean distance. At a finite place $w$ let $F_w$ be the largest absolute value of an entry. At an infinite place use the Euclidean coefficient norm. Weights $n_w$ are local degrees divided by the field degree, so $\sum_{w\mid\infty}n_w=1$. Use natural logarithms. Define $s_b(c_i)=b\log\sum_i e^{c_i/b}$ for $b>0$ and $s_0(c_i)=\max_i c_i$. In sums omit zero arrays, whose log price is $-\infty$.

Take the fixed geometric price $H$ from [E, lines 13145–13182](../../../../releases/v1.24.0/erh.tex#L13145-L13182). It is translation invariant, adds on products, and satisfies $H(\Delta_B(d))=W(B)\log d$. Use just the following weak comparison, proved through [E, lines 13441–13647](../../../../releases/v1.24.0/erh.tex#L13441-L13647). For any nonzero $Z$ and finite menu $S$ of finite places including its denominators, there are functions $L_w$ on all arrays, $w\in S$, satisfying

1. $L_w$ is additive on products, gives $\log|c|_w$ on nonzero scalars and cannot increase under restrictions integral at $w$.
2. $\log F_w\le L_w\le H+\log F_w$ on nonzero arrays. On sums on $B$ use the upper inequality with $s_{W(B)+1}$.
3. The one required lower bound is
\[
  0\le \sum_{w\in S} n_w\big(L_w(Z)-H(Z)\big)
                         +\sum_{w\mid\infty}n_w\log F_w(Z). \tag{1}
\]

Indeed take a finite-place function attaining the power envelope $b_w$ at this $Z$ by the finite multiplicity grid there. At infinity use $b_w(Z)\le H(Z)+\log F_w(Z)$. Equation (1) follows from E's unstrengthened height sum. The functions can depend on $Z,S$. In particular we have yet to prove any equality on shared labels for these functions.

For a specified $Y\ne0$ and such an $S$ we will obtain (1) at $Y$ together with the **exact** $s_{W(B)}$ direct sum rule everywhere. The empty menu case is already (1), so assume $S\ne\varnothing$.

## WT-W02. Forcing all pairs by translation

For now specify $r\ge1$ pairs $a_i,b_i$ and put $d_i=b_i-a_i$. The pairs can have repetitions. Fix positive integers $m,R$ and let
\[
 Q=\{0,\ldots,R-1\}^r,\qquad M=R^r,\qquad
 t_q=\sum_{i=1}^r q_i d_i .
\]
Use one copy $Y_q$ of $Y$ translated by $t_q$ for each $q$. For each $i$ and $q\in Q$ with $q_i=0$, adjoin $m$ copies of the binary wire $D_{i,q}$ from $a_i+t_q$ to $a_i+t_q+Rd_i$. Apply the weak comparison to the product
\[
 Z=\prod_{q\in Q}Y_q\ 
       \prod_{i=1}^r\prod_{\substack{q\in Q\\q_i=0}}D_{i,q}^{\,m}.
\]
The menu $S$ suffices, since wires are integral. Even when translations agree, the factors have separate slots.

For the resulting $L_w$, put $\delta_w(D)=H(D)-L_w(D)\ge0$ for every binary wire. Write $D'_{i,q}$ for the short wire from $a_i+t_q$ to $b_i+t_q$. Contracting the $R$ short wires successively on a line gives its long wire. All contractions are integral and sum internal indices with multiplicity one for each surviving address. The geometric long price is exactly the sum of the short prices, even for $d_i=0$. Consequently
\[
 \delta_w(D_{i,q})\ \ge\
          \sum_{k=0}^{R-1}\delta_w(D'_{i,q+k e_i})\qquad(q_i=0),
\]
with $e_i$ the $i$-th coordinate vector. This is the direction needed for the argument.

Put
\[
 A_q=\sum_{w\in S}n_w\big(L_w(Y_q)-H(Y)\big)+
             \sum_{w\mid\infty}n_w\log F_w(Y),\qquad
 D_q=\sum_{i=1}^r\sum_{w\in S}n_w\delta_w(D'_{i,q}).
\]
Each $A_q\le B_0:=\sum_{w\in S\ \text{or}\ w\mid\infty}n_w\log F_w(Y)$ by the upper bounds. Each long binary wire has log norm $(\log 2)/2$ at infinity. There are $rM/R$ lines, each with $m$ copies. Thus (1) implies
\[
       \sum_{q\in Q}(A_q-mD_q)\ \ge\
                         -M\,\frac{m r\log 2}{2R}.
\]
Choose one $q$ with $A_q-mD_q\ge-\eta$, where $\eta=m r\log 2/(2R)$. Then $A_q\ge-\eta$ and $D_q\le (B_0+\eta)/m$.

Use $P_w(X)=L_w(X\text{ translated by }t_q)$, the **same** $q$ for every finite place. Translation invariance of $H$, $W$ and coefficient norms preserves all weak axioms. The loss in (1) at the original $Y$ is at most $\eta$. The defect of each original short wire at each $w$ is at most $(B_0+\eta)/(m\min_{w\in S} n_w)$. Taking $R=r m^2$ and $m$ arbitrarily large gives both bounds arbitrarily small for every fixed finite list.

Use compactness in the boxes $[\log F_w(X), H(X)+\log F_w(X)]$ over the countable rational placements of every nonzero $K$-array. All weak axioms, (1) at $Y$, and the exact pair equalities are closed in finite coordinates. Every finite sublist admits arbitrarily accurate solutions by the preceding construction, using an extra pair if needed. Thus there is one tuple $P_w$ satisfying all these conditions, in particular
\[
           P_w(\Delta_{\{a,b\}}(2))=|a-b|\log2
                   \quad(a,b\in\mathbf Q^2,\ w\in S). \tag{2}
\]
No function is required to attain a power envelope at every test. The comparison at the moving product $Z$ has served its purpose before this compact step.


## WT-W03. Convex motion before knowing direct sums

Fix $w$ and abbreviate $P=P_w$. For every nonempty finite $B$ let $u(B)=P(\Delta_B(2))/\log2$. Then $0\le u(B)\le W(B)$. Integral projection between labels of different sizes and the product identity give $P(\Delta_B(d))=u(B)\log d$. Indeed sandwich $d^n$ between neighboring powers of two and divide by $n$. In particular (2) gives exact prices on all two-site wires. Contracting a wire moves a leg of dimension $d$ at cost at most its travel distance times $\log d$. Applying this in both directions gives continuity, also for collisions of positions.

We verify that [E, joint convexity](../../../../releases/v1.24.0/erh.tex#L3880-L3961) needs no direct sum rule at this point. The claim is midpoint convexity under simultaneous leg motions. For one leg of dimension $l>1$ traveling distance $D>0$ let the endpoint prices be $p_0,p_1$. In power $n$ write the grouped leg of dimension $Q=l^n$ in the form $\sum_j U_j\otimes e_j$. On the ordered subsets of $\{1,\ldots,Q\}$ let $L_i,D_j$ insert and delete in the exterior basis, using the permutation sign, and giving zero if impossible. Then $D_jL_i+L_iD_j=\delta_{ij}I$, by cancellation for distinct indices and the two cases of membership otherwise. In degree $k$ write $R=\binom Qk$, $R_\pm=\binom Q{k\pm1}$. The identity expresses this power at the moving index $i$, times an $R$-wire between endpoints, as the sum over the two orders of these operators with coefficients $U_j$ summed over $j$. Their column and row slots stay at the first and second endpoints.

At the midpoint one order uses the leg at endpoint 1 and wires of sizes $R,R_+$ along the two successive halves. Apply $L_i$ at the midpoint, $D_j$ at endpoint 1. The other uses the leg at endpoint 0 and sizes $R_-,R$ with $D_j$ at endpoint 0, $L_i$ at the midpoint. All operations are integral. After subtraction of $D\log R$ and division by $n$, these bounds are
\[
    p_1+\frac D{2n}\log(R_+/R),\qquad
    p_0+\frac D{2n}\log(R_-/R).
\]
For $|c|\le D\log l$ choose $k$ by rounding $Q/(1+\exp(nc/D))$ into $[1,Q-1]$ within constant factors for both $k$ and $Q-k$. A rational estimate of the exponential within a factor two suffices since the two desired counts are at least $1/2$. The binomial ratios then give corrections $c/2+O(D/n)$ and $-c/2+O(D/n)$. Take $c=p_0-p_1$ using movement. The weak sum penalty for the two orders is bounded by $(W(B)+1)\log 2$ before division for a fixed set of sites $B$. This proves the one-leg claim.

Induct on the number of moving legs, separating the first and all the others. Write $p_{ij}$ for the four corners, first leg at choice $i$, remaining group at choice $j$, and $\Gamma=p_{01}+p_{10}-p_{00}-p_{11}$. Applying successive midpoint bounds gives
\[
       p_{\rm mid}\le(p_{00}+p_{11})/2+a\Gamma
                     \qquad (a=1/4).
\]
Given this bound for all tensors with this many moving legs, apply it to each of the two nonzero pieces of the exterior identity on the first grouped leg, leaving wire endpoints fixed. Other moving legs are grouped separately across the $n$ copies. Subtracting $D\log R$ and dividing by $n$ leaves each piece bounded at each corner by $p_{ij}$, by performing both operators at the marked endpoint with the original wire. Take $c=(p_{00}+p_{01}-p_{10}-p_{11})/2$, which is allowed by movement. For the first piece at $01$ we can instead start at $11$ and use an $R_+$ wire across the whole distance. For the second at $10$ use $00$ and $R_-$. This replaces one corner per piece by $p_{01}-\Gamma/2+O(D/n)$ or $p_{10}-\Gamma/2+O(D/n)$ respectively. Since the four coefficients are nonnegative and each replaced corner has coefficient $a$, folding and sending $n$ to infinity gives the bound with $a/2$, for either sign of $\Gamma$. Zero pieces are omitted. Iteration gives midpoint convexity. The inductions are on the number of legs and the halving count, using the fixed $P$ as table parameter. Trivial dimensions and stationary legs require no estimate.

Dyadic subdivision and movement now give convexity on rational segments. For a common label, the upper bound $W(B)$ stays constant along every translation line. A convex function bounded above on that whole line is constant, as seen by extrapolating any nonzero secant. Thus $u$ is translation invariant. It increases under inclusion by erasure. A point of the convex hull can be added at no cost by convexity and free local copying at existing points. For rational points, convex coefficients can be chosen rational by linear elimination. Thus $u$ depends only on the convex hull.

## WT-W04. Integral specialization and copying

Here is a version of [E, copying](../../../../releases/v1.24.0/erh.tex#L4437-L4511) with integer maps in the specialization step. This condition matters because $P$ allows only restrictions integral at the chosen finite place.

First suppose local maps have entries in $\mathbf Z[t,z,z^{-1}]$. Their product applied to a fixed array $X$ has no negative powers of $z$, and its $z^0$ coefficient is $D(t)Y$, where $D$ is a nonzero integer polynomial with lowest nonzero coefficient $\pm1$. Put $k=\operatorname{ord}_t D$. Then $P(Y)\le P(X)$. Indeed take the $\nu$-th power and extract $z^0 t^{k\nu}$. The result is $\pm Y^\nu$. At each of the $b$ sites group the local maps on all copies before expanding. With original absolute exponents bounded by $C$ in both variables, at most $(2C\nu+1)^{2b}$ products of integer coefficient matrices contribute. The weak sum inequality on these sites adds at most $(W(B)+1)2b\log(2C\nu+1)$. Divide by $\nu$ and let it increase. No inverses of integers at the finite place were used.

Suppose the same classical address with $d$ choices is present in a tensor $X$ throughout a nonempty set $I$. Adjoin copies of that address throughout $J\supset I$, retaining the old tensor, to obtain $X'$. We show
\[
                 P(X')-P(X)\le (u(J)-u(I))\log d. \tag{3}
\]
Take $n$ copies and set $D=d^n$, $M=(1+|J|)D$. Name the $D$ words of the address by the small grid $1,t,\ldots,t^{D-1}$; use the larger grid $1,t,\ldots,t^{M-1}$ for the common address $y$ of $\Delta_J(M)$. Work first over $\mathbf Q(t)$ and use a separate variable $z$. Write $x$ for the small-grid value read from the old words and $v(b)=(1,b,\ldots,b^{D-1})$. Choose $o\in I$. At $I\setminus\{o\}$ replace the diagonal address by $v(y-x/z)$, and at $J\setminus I$ by $v(zy)$. At $o$ map it into the sum of small-grid basis vectors indexed by $a$, with weight $\ell_y(a+x/z)$ at $a$, where $\ell_y$ is the polynomial of degree below $M$ which is 1 at $y$ and zero at the other large-grid values. All uses of $x$ are local. If several original legs meet at a site they remain available when applying the map.

Away from $o$ each product coordinate has degree at most $(|J|-1)(D-1)<M$ in the grid variable $y$. Summation over $y$ therefore substitutes $a+x/z$ in place of $y$, since interpolation agrees on every grid point. This leaves $v(a)$ and $v(x+za)$ respectively. Use the inverse small-grid Vandermonde matrices to give the basis vector at $a$ and, at $z^0$, the basis vector at $x$. These matrices are the Lagrange coefficient matrices, since a polynomial of degree below $D$ vanishing on all small-grid values is zero. Thus the output has no negative $z$ powers and its constant term is $(X')^n\Delta_I(D)$, with local copying on $I$ and regrouping. In particular the address $a$ supplies an independent diagonal.

Every denominator at every site is a product of differences $t^i-t^j$, $i\ne j$, coming from interpolation. Clear them by multiplying each local map by a common product for its entries. The resulting scalar polynomial has lowest coefficient $\pm1$. The two-variable specialization just proved gives
\[
      nP(X')+u(I)\log D\le nP(X)+u(J)\log M .
\]
Here $n$, and hence the degrees of the interpolators, stay fixed during the auxiliary $\nu$ limit. Now divide by $n$ and increase it to obtain (3). In particular, using $X=\Delta_A(2)$ and $I=A\cap J\ne\varnothing$ proves
\[
           u(A\cup J)+u(A\cap J)\le u(A)+u(J). \tag{4}
\]
Neither a bound on the characteristic in terms of $D$ nor a change of coefficient field is needed for this finite-place argument.


## WT-W05. From pairs to every diagonal

It remains to check that $u(B)=W(B)$. We need homogeneity only for the auxiliary function
\[
      u_0(B)=\lim_{\substack{t\downarrow0\\t\in\mathbf Q}}u(tB)/t.
\]
The quotient is increasing in $t$ by convexity and the zero value at coincidence. The limit is its infimum and is given by an arithmetic cut. It satisfies $0\le u_0\le u\le W$ and equality on pairs by (2). It preserves translation invariance, dependence only on convex hull, monotonicity, convexity and (4), and is homogeneous on rational dilations.

Write $B+C=\{b+c:b\in B,\ c\in C\}$. Apply midpoint convexity to the lists of all first and all second coordinates of pairs in $B\times C$. Repeated appearances of a label at one site are freely inserted and erased. Homogeneity gives
\[
                       u_0(B+C)\le u_0(B)+u_0(C).
\]
Adding a segment $\{0,v\}$ gives equality. Indeed the translates $B+\{jv,(j+1)v\}$ for $0\le j<m$ successively share at least $B+jv$ with the preceding union. By (4) and monotonicity, taking convex hulls at the end,
\[
 m|v|\le u_0(B+\{0,mv\})
       \le u_0(B)+m\big(u_0(B+\{0,v\})-u_0(B)\big).
\]
Divide by $m$ and let $m$ increase to obtain the reverse bound.

Now let $v_1,\ldots,v_s$ be the cyclic edge vectors of the convex hull of $B$, assumed two-dimensional since points and segments are settled. The convex hull of $B+(-B)$ is, up to translation, the sum of the segments with these vectors. Indeed an exposed face of a sum is the sum of the exposed faces in that direction. Its boundary vectors therefore merge the two cyclic lists by direction, adding parallel vectors. The polygon and its negative contribute exactly $v_j,-v_j$ for each $j$, and the sum of segments gives the same list. All vertices and the translation are rational. Consequently
\[
  2W(B)=\sum_j|v_j|=u_0(B+(-B))\le u_0(B)+u_0(-B)\le 2W(B).
\]
This forces $u_0(B)=u(B)=W(B)$ without assuming reflection symmetry of $P$. This variant of [S, lines 1754–1793](../../../../releases/v1.23.0/schanuel.tex#L1754-L1793) uses the upper bound supplied by $H$.

## WT-W06. Direct sums and arithmetic scope

For a direct sum of $l$ nonzero arrays at $B$, all sites carry the block label. In the $n$-th power retain a single type with multiplicities $n_i$ by integral projections, and permute factors at each site into a common order controlled by the block words. The retained tensor is equivalent by integral maps to the corresponding product times $\Delta_B(n!/\prod_i n_i!)$. Its price is
\[
                \sum_i n_iP(X_i)+W(B)\log(n!/\prod_i n_i!).
\]
The maximum of these prices bounds the powered direct sum below, and the maximum plus $(W(B)+1)l\log(n+1)$ bounds it above by the weak ordinary sum inequality, since the number of types is at most $(n+1)^l$. For $W(B)>0$ sum the exponentials of the displayed prices divided in the exponent by $W(B)$. The multinomial formula gives $(\sum_i\exp(P(X_i)/W(B)))^n$. Its log differs from the log of its largest term by at most $l\log(n+1)$. For zero width the maximum price is already $n\max_i P(X_i)$. Division by $n$ proves the exact direct sum law. Zero blocks can be removed and restored by integral coordinate maps. Folding the direct sum gives the stronger ordinary sum bound as well. Together with WT-W02 this proves the desired conclusion.

All claims use only countable tables at rational positions. In WT-W02 the test with $Z$ is a single call to the weak comparison, including when $M$ is of variable size. A finite list of exact closed conditions has arbitrarily close solutions for every tolerance. In the compact box test from [S, lines 1098–1135](../../../../releases/v1.23.0/schanuel.tex#L1098-L1135), impossibility would have a finite certificate of strict violations with positive margin, contradicting those approximations. The predicates of retention and arbitrarily long continuation use only number quantifiers relative to fixed tables. This constructs one tuple at all places of the finite menu, including menus of input length. No induction successively adjoining a new optimizing table is used. WT-W03–06 use that tuple as parameter for arithmetic inductions. For example, the coefficients in WT-W04 are obtained by multiplying finite lists of integer coefficient matrices, with exponents bounded in each variable for each fixed input. The cost of extracting the one coefficient is taken to zero for that input before increasing the word length. The construction asserts no uniform rate for this outer limit. Real positions, if desired, follow by movement and rational approximation. The rational abc application uses rational positions throughout.

## Stress checks

* The loss from the archimedean normalization in WT-W02 is $m r\log 2/(2R)$ per translated test. Using separate wires for each short step at the start would instead cost $m r\log 2/2$ and would not make the error small.
* The argument allows repeated directions and dependent direction vectors since each occurrence has its own tensor slot. A repeated lattice point in the plane does not identify its adjacent wires. Translation back uses a single $q$ found by averaging the **weighted sum**. Maximizing separate $q$'s for different factors would not justify (1).
* Even at a ramified place above two, the only specialization scalar to undo in WT-W04 is a sign. Substitution of ordinary integer grid values before denominator clearing would lose that guarantee.
* Taking the tangent in WT-W05 avoids assuming that a finite-place price is homogeneous in positions for a fixed charge. Translating the geometric input or scaling the charge are separate operations.
* The simultaneous assertion remains one lower inequality at a specified $Y$, with upper inequalities and all price rules on **every** array for the chosen tuple. This suffices for §7, including choosing an entire product as $Y$.

