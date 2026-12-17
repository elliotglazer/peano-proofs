# A check of the long-wire proof and an integer coefficient formula

## AQW-00. Assertion and dependencies

This is a supporting mathematical note dated 17 December 2026. It concerns [WT-W01–06](wt-wires.md), SHA-256 `bf029adfa65e567db7aba7dd40dd2f521a4489365626b3698f4f0d23a52bc246`. The target is the finite-place comparison [E 3978–3992](../../../../releases/v1.24.0/erh.tex#L3978-L3992) used by rational abc. I checked that proof and give an additional short, entirely integral construction for WT-W04. Source hashes and the application to [R 1918–1985](../../../../releases/v1.25.0/abc.tex#L1918-L1985) are given in [APQ-00 and APQ-15](ps-plane.md). This note is separate from those releases.

Use one totally imaginary field $K$, normalized local weights $n_w$ and the fixed geometric price $H$ on rational sites of [E 13145–13182](../../../../releases/v1.24.0/erh.tex#L13145-L13182). For nonzero $Y$ and a finite set $S$ of finite places including the denominators, the goal is a tuple of local prices with
\[
  P_w(X)\le H(X)+\log F_w(X)\quad\text{for every nonzero }X,
  \qquad
  \sum_{w\in S} n_w(P_w(Y)-H(Y))+
              \sum_{w\mid\infty}n_w\log F_w(Y)\ge0 .
\]
A local price must be additive on products, nonincreasing under local maps integral at $w$, give $\log|c|_w$ on nonzero scalars, and give the soft sum of parameter $W(B)$ on direct sums over nonempty finite site sets $B$. Here $W(B)$ is half the perimeter of the convex hull with each segment counted twice and a point counted zero. The function $F_w$ is the maximum entry norm at finite $w$ and the Euclidean coefficient norm at infinity.

The initial result [E 13441–13647](../../../../releases/v1.24.0/erh.tex#L13441-L13647) gives this comparison at any single nonzero $Z$, with the direct sum rule weakened to the ordinary sum upper bound of parameter $W(B)+1$. Take $L_w$ attaining $b_w$ at $Z$ for each finite place. The infinite-place terms in E 13635 are bounded above by the corresponding log norms. The finite table has $\log F_w\le L_w\le H+\log F_w$, with the scalar and integral-map rule on all entries. This is exactly WT-W01. It depends on the geometric plane and (P.4). The second route omits the parity argument and the angular cut bound after E 13648.

## AQW-01. Selecting one translation, WT-W02

For an ordered list of $r\ge1$ desired wire labels with endpoints $a_i,b_i$ put $d_i=b_i-a_i$. For $q\in\{0,\ldots,R-1\}^r$ set $t_q=\sum q_i d_i$. Use $Z$ equal to the product of all $Y+t_q$ (translation of the sites) and $m$ copies of each long binary wire from $a_i+t_q$ to $a_i+t_q+Rd_i$ for $q_i=0$. Distinct factors have distinct indices even when their positions coincide. Only these long wires are appended in this test.

For a binary wire $D$ set $\delta_w(D)=H(D)-L_w(D)\ge0$. Contracting a series of short wires from head to tail to obtain one long wire costs zero at a finite place. Each exterior address has exactly one choice of all internal indices. Thus the local value of the long wire is at most the sum of short values. The geometric value is exactly that sum because the displacements are all equal. Hence the defect of the long wire **dominates** the sum of the short defects. This direction remains true for $d_i=0$.

Let $A_q$ be the desired lower expression at $Y+t_q$ for $L_w$, and $D_q$ the weighted sum over all $i,w\in S$ of the defects of the short wires with both endpoints translated by $t_q$. Each $A_q\le B_0=\sum_{w\in S\text{ or }w\mid\infty}n_w\log F_w(Y)$. The upper bound for $Z$ on the left of the desired inequality is
\[
  \sum_q(A_q-mD_q) + m r R^{r-1}(\log2)/2 .
\]
Indeed each long wire has exactly two nonzero coefficients irrespective of length, and the archimedean weights sum to one. The lower expression at $Z$ is nonnegative by the weak comparison. Therefore at some common $q$,
\[
   A_q\ge -\eta,\qquad mD_q\le B_0+\eta,\qquad
                       \eta=mr(\log2)/(2R).
\]
Translate all local tables by this **same** $t_q$ and use them on the original positions. The geometric price and norms are translation invariant, so this preserves the weak axioms and both estimates. With $R=rm^2$, $\eta$ tends to zero and each short defect is bounded by $(B_0+\eta)/(m\min_{w\in S}n_w)$. The empty set case needs no choice. This procedure only needs an attaining tuple for the single product $Z$, with no constraint that such tuples agree across different values of $m$.

Every finite menu of pairs thus admits arbitrarily accurate solutions. All conditions are closed on the boxes $[\log F_w(X),H(X)+\log F_w(X)]$ indexed by the finite places and rationally placed nonzero $K$-arrays. The box calculation [S 1098–1135](../../../../releases/v1.23.0/schanuel.tex#L1098-L1135) gives one tuple satisfying the exact lower estimate at $Y$ and all pair equalities. If the list of pairs in a given finite test is empty, add any one pair before applying the construction. Matrix dimensions, the number of pairs and the number of places are input numbers. There is no induction adjoining an additional independent table at each step.

## AQW-02. Width before the sharp direct sum law, WT-W03

For one selected function $P$ put $u(B)=P(\Delta_B(2))/\log 2$ on nonempty finite rational lists, where $\Delta_B(d)$ is the shared index of size $d$ at the listed sites. Repeated sites can be inserted and deleted by integral basis maps. By the upper and lower bounds $0\le u(B)\le W(B)$. Sandwiched powers of two and integral inclusion and projection give $P(\Delta_B(d))=u(B)\log d$. By AQW-01 this is exact Euclidean distance times $\log d$ on pairs. Contracting either end gives leg movement with a uniform modulus on each fixed array.

For joint convexity [E 3880–3961](../../../../releases/v1.24.0/erh.tex#L3880-L3961) only requires integral creation and deletion operators, exact price on pair wires, and a bounded sum penalty at fixed sites, all now available. In particular the penalty per split is at most $(W(B)+1)\log2$ before dividing by power $n$. The exterior ratios $R_+/R=(Q-k)/(k+1)$ and $R_-/R=k/(Q-k+1)$ supply the two opposite half shifts with $O(1/n)$ error for fixed distance. The four-corner induction coefficients are $1/2-a,a,a,1/2-a$. Replacing one off-diagonal corner in each piece by its old value minus $\Gamma/2$ halves $a$, irrespective of the sign of $\Gamma$. All maps remain integral at places over two. Convexity and boundedness along a common translation line imply invariance of $u$ on that line. A rational convex-hull point can be added at zero charge by free local copies at existing sites and convex interpolation of that moving copy. This establishes the hull convention before any use of submodularity.

## AQW-03. A single integral selector in one formal variable

Here is an alternative to the rational-function interpolation in WT-W04. It uses the affine exponents of [S 1717–1742](../../../../releases/v1.23.0/schanuel.tex#L1717-L1742). All extra maps have coefficients in $\mathbb Z[t,t^{-1}]$.

**Leading coefficient rule.** Suppose a product of local Laurent-polynomial matrices with integral coefficients applied to $X$ has lowest nonzero term $\pm t^k Y$. Then $P(Y)\le P(X)$. In the $\nu$th tensor power the coefficient at $k\nu$ is exactly $(\pm1)^\nu Y^\nu$. This follows after applying the maps, so cancellations among terms with smaller exponents are allowed. Group each site's maps across the $\nu$ copies. If their original exponents had absolute value at most $C$, there are at most $(2C\nu+1)^{|B|}$ tuples of grouped exponents on the fixed sites $B$. The corresponding coefficient matrices are integral. The weak sum inequality costs at most $(W(B)+1)|B|\log(2C\nu+1)$, which vanishes on division by $\nu$. The leading sign is a unit at every place.

**Copying a common value.** Suppose an index $h\in\{0,\ldots,q-1\}$ is readable on the support of $X$ at $r\ge1$ sites $I$, and let $X'$ append that value at one more site $z$. If $z\in I$ local copying suffices. Otherwise set $J=I\cup\{z\}$, $a=r(q-1)$, $M=2a+1$, and supply $\Delta_J(M)$ with common address $j=0,\ldots,2a$. Retain the original indices. At the old sites create auxiliary labels $v_1,\ldots,v_r$ and at $z$ a label $g$, each in $\{0,\ldots,q-1\}$. Let
\[
 L_z=g,\qquad L_1=q-1-h+(r-1)v_1,\qquad
 L_i=q-1-v_i\quad(2\le i\le r).
\]
Their sum $L$ is between $0$ and $2a$. Write the integer polynomial
\[
 F(T)=\prod_{\substack{0\le b\le 2a\\ b\ne a}}(T-t^b)
                  =\sum_{j=0}^{2a} c_j(t)T^j .
\]
At each site use the entry $t^{jL_i}$, multiplying by $c_j(t)$ at just one site. Dropping the supplied address sums over $j$. The resulting coefficient is $F(t^L)$, which vanishes unless $L=a$. At $L=a$ it has leading term
\[
   (-1)^a t^{\,a(a-1)/2+a^2}.
\]
For $b<a$ the lowest term of $t^a-t^b$ is $-t^b$, and for $b>a$ it is $t^a$. This proves the unit assertion in every residue characteristic.

At the same time multiply each local map by $t$ raised to the corresponding summand of
\[
 U=K\left(g^2-h^2-2h\Big(\sum_{i\ge2}v_i-(r-1)v_1\Big)\right)
            +\sum_{i\ge2}v_i^2-(r-1)v_1^2,
 \qquad K=(r-1)(q-1)^2+1.
\]
These are local weights because every original site reads $h$. On the surviving support $L=a$ the large parenthesis equals $(g-h)^2$. For $g\ne h$ the weight is at least $K-(r-1)(q-1)^2=1$. For $g=h$ one has $\sum_{i\ge2}v_i=(r-1)v_1$, so $U=\sum_{i\ge2}(v_i-v_1)^2$. Thus $U=0$ exactly at $g=h$ and $v_1=\cdots=v_r$. The original value $h$ and this auxiliary common value can be chosen independently. The lowest term of the full output is therefore
\[
   (-1)^a t^{\,a(a-1)/2+a^2}\,X'\Delta_I(q).
\]
This includes $r=1$ with an empty sum of squares and $q=1$ with an empty product for $F$.

Apply the leading coefficient rule, then repeat the construction on $X^n$ with the address words grouped to size $q^n$. Specific exponents may depend arbitrarily on this $n$ because the inner limit over $\nu$ has already removed their overhead at that instance. The result is
\[
 nP(X')+n u(I)\log q
 \le nP(X)+u(J)\log(2r(q^n-1)+1).
\]
Division by $n$ gives $P(X')-P(X)\le(u(J)-u(I))\log q$. Iterate one site at a time for arbitrary $J\supseteq I$, using the enlarged set of readers at each step. The right sides telescope. For $X=\Delta_A(2)$ and $I=A\cap J\ne\varnothing$ this gives
\[
 u(A\cup J)+u(A\cap J)\le u(A)+u(J).
\]

**Negative test.** Merely using $K=1$ in this single-variable version gives a spurious leading row. Take $q=r=2$, $h=1$, $g=0$, $v_1=1$, $v_2=0$. Then $L=a=2$ and $U=1-1=0$, even though $g\ne h$. The strict $+1$ in the chosen bound on $K$ avoids this cancellation.


## AQW-04. Independent check of WT-W04 as written

The two-variable formula in WT-W04 also works. Its $z$-Laurent weights need not be nonnegative termwise. Their sum after the common $y$ index is the interpolation of a polynomial of degree at most $(|J|-1)(D-1)<M$ evaluated at $a+x/z$. This substitution sends $y-x/z$ to $a$ everywhere it occurs and $zy$ to $x+za$ at every new site. Thus only nonnegative powers of $z$ survive. The inverse Vandermonde matrices send $v(a)$ to the basis vector at $a$ and likewise the $z^0$ coefficient $v(x)$ to the basis vector at $x$. The old tensor is retained, so the sum over $a$ is an independent diagonal. A row at $o$ sees $x$ and emits the basis label $a$ using the displayed Lagrange weights. At the other old sites $x$ is already readable. Sites outside $I$ need no such read.

After clearing one common product of grid differences at each site, the remaining scalar multiplying the $z^0$ coefficient is a product of differences $t^i-t^j$. Its leading coefficient is a sign. Taking $z^0 t^{k\nu}$ in the $\nu$th power produces precisely the tensor power times this sign to power $\nu$. The number of grouped local coefficient choices is polynomial in $\nu$ at fixed input, as in AQW-03. No division by a residue-field difference is performed. In particular this argument and AQW-03 both tolerate a label alphabet larger than the residue characteristic.

## AQW-05. Sharp width and direct sums, WT-W05–06

Take the tangent $u_0(B)=\inf_{t>0,\ t\in\mathbb Q} u(tB)/t$. Convexity at coincidence gives the decreasing-scale limit and $0\le u_0\le u\le W$. The infimum has an arithmetic cut relative to the fixed price table. Homogeneity for rational dilations, convex-hull dependence and the intersecting-set inequality pass to the limit. Pair values are unchanged. For all lists of pairs in $B\times C$, simultaneous midpoint interpolation followed by the dilation by two gives $u_0(B+C)\le u_0(B)+u_0(C)$.

For adding a segment $\{0,v\}$, apply intersecting-set submodularity to successive translates of $B+\{0,v\}$ by $jv$. They overlap at least on $B+jv$ at each step. By taking convex hulls of their union one gets
\[
 m|v|\le u_0(B+\{0,mv\})\le
 u_0(B)+m\left(u_0(B+\{0,v\})-u_0(B)\right).
\]
Divide by $m$ and take large $m$ to get exact additivity on adding a segment. If $v_1,\ldots,v_s$ are the cyclic edge vectors of the polygon $\operatorname{conv}B$, the edge lists of $\operatorname{conv}(B+(-B))$ and of the sum of the segments $\{0,v_j\}$ agree after merging parallel directions. For each supporting direction the exposed face of a sum is the sum of its exposed faces, which proves this elementary polygon assertion. Both lists determine the same polygon up to a rational translation. Hence
\[
  2W(B)=\sum_j |v_j|=u_0(B+(-B))
             \le u_0(B)+u_0(-B)\le 2W(B).
\]
It follows that $u(B)=W(B)$ everywhere. Coincident and collinear cases were already covered by the pair and hull rules. Neither homogeneity nor reflection invariance of the original local price was presumed.

For a direct sum over $B$ the powered words of one type can be projected, reordered locally and paired with the shared permutation word. Integral maps perform all these operations in both directions. The exact type price is the sum of the corresponding product prices plus $W(B)$ times the log multinomial coefficient. Keeping a best type gives the lower bound. The sum of all types costs only $(W(B)+1)l\log(n+1)$ beyond the maximum in power $n$ with $l$ summands. For positive width the exponentiated sum of type prices in units of $W(B)$ is the multinomial expansion of $(\sum \exp(P(X_i)/W(B)))^n$. For zero width the maximum itself is $n\max_i P(X_i)$. Thus powers give the sharp direct sum rule in all cases. Folding by integral maps gives the corresponding ordinary sum bound. Zero summands are removed or inserted by the local inclusion and projection maps.

**Conclusion.** The long-wire argument gives the exact finite-place result using the unstrengthened envelope inequality at one product. It withstands repeated or dependent directions, trivial wires, and primes over two. Either formula for common-index copying gives the required intersecting-set bound. This evidence is an additional paper check and a separate proof of one implication. It does not replace the need to prove the geometric input and the original strict height obstruction.

## AQW-C01. Finite diagnostic for AQW-03

The proof is independent of computation. The optional exact diagnostic [check_integer_copy.py](check_integer_copy.py), SHA-256 `1db1869e31153ccd6c317ef43fff402a11d682e0b4aa0f143ba8b8cc8261f88c`, expands the selector as an integer polynomial in $T,t$, contracts the powers for each local row and checks all $q=1,\ldots,4$ and $r=1,\ldots,5$. It enumerates all $h,g,v_1,\ldots,v_r$, verifies the predicted first coefficient and absence of earlier terms, and tests reduction modulo $2,3,5$. It checks convolution at twice the leading order on one representative of each nonzero polynomial shift. For a fixed grid all rows with that same shift are identical because the surviving scalar is $F(t^a)$. The last test inserts the deliberately invalid multiplier from AQW-03.

From the directory containing the script run `python3 check_integer_copy.py`. Python 3.9.6 with the standard library gave

```text
20 grids, 25344 address rows, 200 selector entries
150 leading rows as predicted over Z and modulo 2, 3, 5
All leading two-copy coefficients agree
Negative control K=1 gives the predicted false row
```

The diagnostic concerns the integer identities only. It gives no assurance about the other inputs beyond the mathematical checks above.

