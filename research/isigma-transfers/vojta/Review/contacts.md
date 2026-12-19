# An arithmetic check of the constant and the truncated local count

## VC-1. Statement and texts

**19 December 2026.** This check concerns the implication from the internal joint count and the logarithmic determinant estimates to the point predicate in the uniform search. In particular one list of distinct witnessed finite places of the actual point field must work at every precision. The constant may be prescribed with either sign in positive dimension. The calculation below also gives a second test of the full defect using the sign of a single algebraic expression.

I checked the following versions. Line references below use these versions.

| Source | SHA-256 |
| --- | --- |
| [vojta.tex](../vojta.tex) | `9b17d4d705cd41867a5fa164e8c955b56cb78ea3dd61c64bb5368be9c9a5b640` |
| [V2.tex](../V2.tex) | `48f8c9b223af036f45cc95d40406bd3cd42111ae82bc443df27faf5936850bff` |
| [V3.tex](../V3.tex) | `59b82ec91aa85422e9cef92d645abb56d60bf0d8b30809344fc3fa6226f7440f` |
| [V1.tex](../V1.tex) | `d9b81d03ee70755e5794c1d55e613794e23eba4aab45bd4214bf9e831efef322` |
| [V3-geometry.tex](../V3-geometry.tex) | `acd4cecf9752d7e5e3b6a0e4cfffcb19321b487801078a7fd9da2c330563cf85` |
| [V2-search.tex](../V2-search.tex) | `ac67b40899cdcc7393c414190cea927a2872b9245374f98512c56111477b9bd2` |

The earlier source is *The truncated Vojta inequality in Peano arithmetic*, release `vojta-v1.0.0`, revision `e7840896e74c6f10bdbd4f6178fe159bfa8a225e`, TeX SHA-256 `042e99e145e9643810f37d09e66b0eca848788cfb59f8d011d9267248b2dc12a`, located by [V3.S1](../V3-record.md). I compared the statement and presentation at lines 114–195, the descent and constant at 5664–5788 and the program at 5948–6081. I used the [feasibility notes](../FEASIBILITY.md), the [determinant inventory](../V1-record.md), the [arithmetic inventory](../V2-record.md), the [geometric inventory](../V3-record.md), and the original work on [heights and degrees](../V1-notes.md), [extraction](../V2-notes.md) and [prime and field choices](../V3-notes.md).

The following inputs are linked mathematical arguments. The present check uses the asserted existence of the determinant basis, the joint estimate in the auxiliary theory and the two-model search principle. It checks their applications here and the arithmetic joining them. Other reviews cover the [joint estimate](joint.md), [chart construction](projection.md), [degree choices](scales.md), [rank argument](histories.md) and [search](extraction.md). No external computational run or numerical library is required for this check.

I use the hypotheses of [the statement, lines 44–100](../vojta.tex). The field $K$, the smooth proper integral variety $X$, its reduced divisor $D$ with geometric normal crossings, the big bundle $A$, the exclusion data, the degree limit $r\ge1$ and the positive rational $\epsilon$ all vary. In particular $D$ can be empty and $X$ need not be geometrically integral. The height and support computations use the supplied finite presentations. Write $L=K_X+D$.

In [the presented pair, V2, lines 283–363](../V2.tex), $M$ is the number sort of a model of $\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters and $N$ satisfies the universal theorems of $I\Sigma_1$ in the language with primitive recursive definitions. The initial embedding preserves these definitions. Old integers are elements of $M$. Old lengths, even nonstandard ones, admit the list and naming rules of V2:tables. Each bounded test in the upper sort has a primitive recursive bit. The approximation arguments use universal bounds on these tests with arbitrary upper codes. Where a sum has upper length without an old bound, I give a numerical error budget or a finite support argument.

## VC-2. Logarithms and the actual precision test

Use [V2-search, lines 165–215 and 249–274](../V2-search.tex), [V3, lines 14–187](../V3.tex) and [V2, lines 18–74, 283–363](../V2.tex). A monic irreducible field presentation, operations in the field and an identified complex embedding allow comparison of algebraic moduli by squaring. The bounds on rational annihilators and the disjoint root disks give a positive separation when a sign is nonzero. A sum or product of a coded number of algebraic entries has an annihilator by multiplication in the tensor of the monic algebras. For an inverse discard any zero factor in the annihilator before reversal. These constructions require the selected tuple of roots to annihilate the equations. They do not require that every independent choice from the root lists respect all relations among the inputs. A rational scale bound for a nonzero real algebraic number can therefore be computed for either that number or its reciprocal.

Write $v(t)=(t-1)/(t+1)$ and
\[
 P_s(t)=2\sum_{i<s}\frac{v(t)^{2i+1}}{2i+1}.
\]
For $1\le t\le2$ the absolute tail is at most $3\cdot9^{-s}/4$. In particular $2/3\le\log 2\le3/4$. The product rule used in the proof does not require a primitive recursive test for equality of real logarithmic values. Indeed for $1\le x\le y\le4$ put $\rho=3/5$. The geometric lower sum for the difference of the two $P_s$ is
\[
 (y-x)\frac{1+x}{x(1+y)}(1-v(x)^{2s})
 \ \ge\ \frac{y-x}{y}(1-\rho^{2s}),
\]
by factoring each difference of powers. The upper sum uses $(1+y)/(y(1+x))\le1/x$. These bounds apply at the same time to $bx,by$ when $1\le b\le2$ and $y\le2$, with the same outer endpoints. Thus the difference of the increments has absolute value at most $(y-x)^2+(y-x)\rho^{2s}$. Subdivision into $l$ equal pieces on $[1,a]$, for $1\le a\le2$, gives error $\le1/l+\rho^{2s}$ in the two-factor law. Crossing the dyadic boundary costs at most one further such error by using $2$ and $ab/2$. All dyadic exponents are signed integers detected by exact order comparisons. In particular a product less than one causes no change in the argument.

For $d'$ factors the error of the scaled sums is at most $2d'(1/l+\rho^{2s})$ before taking tails. This is an induction on exact algebraic inequalities for a list of partial products. For the inputs and the final product the tails cost at most $\sum (1+|m|)9^{-s}$ for their respective scaling exponents $m$. Choosing common $l,s$ from these integer data at a given requested rational accuracy proves the product law also for nonstandard lengths. Logs of inverses then follow by multiplication to one. Monotonicity follows from positivity on arguments exceeding one, using a positive first term when the dyadic exponent is zero. This derivation uses the algebraic part of V3:number before using its assertion about the product formula.

In the actual point program expand $m\log 2$ separately from each logarithm after dyadic scaling. Put $L_0=\sum_i|\lambda_i|$ for the resulting rational coefficient list. For the chosen $s$ the total error of replacing every logarithm by a rational within $2^{-s}$ of its algebraic partial sum is at most
\[
 L_0(2^{-s}+3\cdot9^{-s}/4)
 \ <\ 2^{-j}
 \qquad\text{if}\qquad
 2^s\ge4\cdot 2^j(1+L_0).
\]
One can take the binary length of the ceiling on the right. The same computation has a harmless default on invalid codes. On valid codes the expression before the last subtraction is independent of the prescribed integer $C$. Thus
\[
 q_j(C)-q_j(C-1)=-1,\qquad
 |q_j(C)-q_k(C)|\le 2^{-j}+2^{-k}.
\]
These are universal bounds for the outputs of primitive recursive definitions. Neither requires induction in the upper model on a statement quantifying over all precisions.

## VC-3. A single algebraic expression for the defect

Here is an independent check of the local coefficients in [V2-search, lines 217–274](../V2-search.tex). Let $F=K(x)$, $d=[F:\mathbb Q]$. The span test starts with the given copy of $K$ and at each step adds all products of a basis with the point coordinates. If the span stabilizes, it is the generated algebra and is a field since multiplication by each nonzero element injects it into itself. A strictly growing span can have at most $d$ increases. In particular the field used to count places really is the generated point field. Enlargements made to express a logarithmic differential below have no place in the normalization $d$.

For a nonzero tuple $\mathbf a=(a_i)$ in $F$ put $\mathfrak a=\sum_i a_i\mathcal O_F$. Compute its fractional ideal norm from an integer $c>0$ clearing denominators by
\[
        \operatorname N\mathfrak a=[\mathcal O_F:c\mathfrak a]/c^d.
\]
The index is independent of the chosen lattice basis, and multiplying $c$ by $k$ multiplies the index by $k^d$. Passing to a common denominator proves independence of $c$. Define the positive algebraic number
\[
 \mathscr H(\mathbf a)=
 \frac{\displaystyle\prod_{\sigma:F\hookrightarrow\mathbb C}
          \max_i\{\sigma(a_i)\overline{\sigma(a_i)}\}}
      {(\operatorname N\mathfrak a)^2}.
\]
The embeddings include each of a pair of complex conjugates. Zeros in an individual coordinate are allowed. At $w\mid p$, put $e_w=\operatorname{ord}_w p$, $f_w=[\kappa(w):\mathbb F_p]$. The finite-place contribution to $d\,h([\mathbf a])$ is
\[
 \sum_{w\text{ finite}} e_w f_w\log\max_i |a_i|_w
 =-\sum_{w\mid p,\ p\text{ prime}}
       f_w \min_{a_i\ne0}\operatorname{ord}_w a_i\,\log p
 =-\log\operatorname N\mathfrak a .
\]
This uses the ideal identity $\operatorname{ord}_w\mathfrak a=\min_{a_i\ne0}\operatorname{ord}_w a_i$, or equivalently the span of the localized generators in the discrete valuation ring. At infinity the logarithms of squared moduli multiply the height contribution by two. Hence
\[
                     2d\, h([\mathbf a])=\log\mathscr H(\mathbf a).
\]
A common nonzero scalar multiplies both numerator and denominator of $\mathscr H$ by the square of the absolute field norm of the scalar. This takes care also of changes in the frames presenting the two generated line bundles. Under further field extension the absolute values restrict and the local weights sum to the original weights. The formula is therefore consistent with evaluating the same tuples in a larger field.

For $B=L,A$ write $U_B=\mathscr H(\mathbf a_B)/\mathscr H(\mathbf b_B)$ for the two generating tuples for $B$. Write $\epsilon=c_1/c_2$ with $c_1,c_2>0$, and let
\[
 D_W=|\operatorname{Disc} F|\prod_{w\in W}\#\kappa(w),
 \qquad
 A_W=\frac{U_L^{c_2}}{D_W^{2c_2}U_A^{c_1}} .
\]
For every valid list the exact identity is
\[
                 \boxed{\ \Delta_C=\frac{\log A_W}{2dc_2}-C\ }.
\]
The expression has a single positive algebraic argument even with complex embeddings, negative finite valuations, or a height given as the difference of generated heights. The maximum at each embedding is chosen separately. There is no assumption that the product of these choices is rational. Integer powers, finite products and embedding comparisons are available under V3:number. A varying list induces a fixed primitive recursion on finite records.

One may even verify a stronger sufficient test by an exact algebraic comparison. Write $A_W=2^m t$ with $1\le t<2$ and take $s$ to be the binary length of $4(1+|m|)$. Set
\[
        E_C=\frac{mP_s(2)+P_s(t)}{2dc_2}-C.
\]
Then $|E_C-\Delta_C|\le3(1+|m|)9^{-s}/(8dc_2)<1/8$. In particular
\[
   \Delta_{C-1}\le0\quad\Longrightarrow\quad E_C\le-5/8
       \quad\Longrightarrow\quad q_2(C)\le-1/4.
\]
Indeed the first premise gives $\Delta_C\le-1$, and the middle test implies $\Delta_C\le-1/2$. The sign test on $E_C$ is made by algebraic arithmetic. This proves a second way of obtaining the program's required bit on the **generic** list. There is no assertion that every list found by the actual search satisfies the stronger middle test. The program uses the weaker sufficient bit, which is enough for all precisions. No substitution for the issued algorithm is needed.


## VC-4. Natural and binary units in the joint assertion

I used [V3, lines 246–269 and 1496–1572](../V3.tex) and [V1, lines 14–23, 524–680 and 929–1014](../V1.tex). The prime sum in the joint assertion is the logarithm of a squarefree integer in the rational field, with one summand per rational prime even when several lines contribute. No contact list in $F$ has yet been produced at this step.

In the arithmetic passage use the thresholds for $(W+1,\delta/2,\sigma/2)$ and halve the resulting mark tolerance $\mu_0$. The following ranges check both directions of each test.

| Quantity divided by $H$ | True bound used to pass | Approximation error | Threshold | Consequence of a pass |
| --- | --- | --- | --- | --- |
| Point height | $W$ | $1/8$ | $W+1/2$ | $\le W+5/8<W+1$ |
| Mark height | $\mu_0/2$ | $\mu_0/8$ | $3\mu_0/4$ | $\le7\mu_0/8<\mu_0$ |
| Candidate log coefficient maximum | $\sigma/2$ | $\sigma/8$ | $3\sigma/4$ | $\le7\sigma/8<\sigma$ |
| Height sum less union weight | $\delta/2$ | $\delta/8$ | $3\delta/4$ | $\le7\delta/8<\delta$ |

The third row describes **which polynomials** must be tested for nonvanishing. The true stronger avoidance premise at $\sigma$ covers every polynomial admitted by the screen. Conversely every polynomial with log coefficient maximum at most $\sigma H/2$ is in the bounded list and passes the screen, so a successful test gives the avoidance in the relaxed theorem. The coefficient bound $4^{\lceil\sigma H\rceil}$ is sufficient by $\log2\ge2/3$. At each finite mark with primitive pair $(a,b)$ the equation $bY_i-a$ is among the avoided forms by $\mu\le\sigma$ and $D\ge1$. At infinity the corresponding dehomogenized form is a nonzero constant. Thus the marked integer values are nonzero, and trial division of their product is legitimate. Taking the distinct primes of the product counts a shared prime just once.

At the terminal application in V1 there is a nonempty coordinate list and each line has $d_i\ge2$ marks, including infinity. Each nonconstant separated entry has a finite zero or pole, and removal of unresolved marks retains infinity and a finite image. The height bound in bits already bounds the natural height since $\log2<1$. The degree in V3:joint is chosen before the coefficient tolerance. V1 can take a maximum of those degrees over its bounded terminal sizes before choosing $q_j$, and choose the chart tolerance $\mu$ only after taking $\sigma=q_j/2$. All these old bounds hold at the new height $H$ above the entire old sort. In particular for $q_j>0$ in the old rationals we have $q_jH$ above every old integer. If $\log A\le q_jH/2$, then
\[
                   \log_2 A\le 3q_jH/4.
\]
The gap $q_jH/4$ absorbs even two extra bits from rounding and including a leading bit. A natural error $\epsilon H/12$ is at most $\epsilon H/8$ in bits, inside the $\epsilon H/4$ allowance.

For each composite polynomial of degree $m_i$ the reduced inverse image of the terminal list of $a_i$ rational marks has degree $e_i$ with $e_i-2=m_i(a_i-2)$. The height comparison therefore changes the terminal coefficient to $e_i-2$ on the original variable. The extra contacts cost at most $(e_i-d_i)h_2(x_i)$ per line plus the recorded coefficient errors. The remaining coefficient is $d_i-2$. This uses a union bound on the *additional* contacts only. For the original marks the primitive local form outside the selected places forces at least $\log_2 p$ in the corrected sum at $p$ whenever at least one line meets a mark. This is the single deduction needed from the joint radical. A proof with one full charge for every marked line would not justify this cancellation.

## VC-5. Three local fields and descent of the determinant

Here $F$ is the actual point field. Let $J$ denote the simultaneous evaluated field containing the roots and row data used in the critical-point argument. A temporary larger field may be used for the approximate chart calculation. The length of the original list is old and the degree $[F:\mathbb Q_N]$ is at most $r[K:\mathbb Q]$. The adjunction degrees for the evaluated field $J$ have an old product bound. No variable integer size of a specialized coefficient enters the degree bound.

* For the good-prime approximation in [V3-geometry, lines 438–475](../V3-geometry.tex) use the **temporary** field's absolute ramification index $e'$ after adjoining monic roots. The initial residual has norm at most $p^{-1/e'}$, so $e'(k+1)$ squarings leave norm at most $p^{-2^{e'(k+1)}/e'}<2^{-k}$. The product test with the split coordinate annihilators identifies a solution among the old exact candidates already evaluated in $J$. The temporary field contributes no determinant or contact weight.
* In [V1, lines 267–391 and 1322–1333](../V1.tex) the rational logarithmic derivative of each vector on the full list uses **one** multiplier $\lambda_{p,j}$ at a prime. In [V3-geometry, lines 477–550](../V3-geometry.tex) restriction to the point field has rank $n$. Differentiation of the specialized coordinate equations puts its values in $F$ because the derivatives of the rational coefficients lie in $\mathbb Q_N$ and the roots are simple. The change of basis from the old tangent basis is made over $\mathbb Q_N$ and preserves rank. Thus one may select $n$ of these vectors over $F$ while retaining the multiplier property.
* At $u\mid w\mid p$ in $J/F/\mathbb Q_N$, the bound on the absolute degree of $J$ excludes all $p$ small enough to divide $e_u$, as well as the degree exceptions in V1:critical. The normalized orders $\operatorname{ord}_u(t_i)/e_u$ have residues. The same row matrix on all the vectors gives an integral column $\theta_u$ whose entries have these residues. Restriction to a selected local set of coordinates restricts this column, independently of the vector. It is important that the matrix be selected at a place before it is applied to the entire family of derivations.

Write the columns of the resulting matrix as
\[
 T_j=B_j+\frac{\lambda_{p,j}}p\theta_u,\qquad
                        B_j\in\mathcal O_u^n.
\]
By alternation,
\[
 p\det T=p\det B+
          \sum_{j=1}^n\lambda_{p,j}
              \det(B_1,\ldots,B_{j-1},\theta_u,B_{j+1},\ldots,B_n).
\]
Consequently $p\det T$ is integral. Off contact every $t_i$ is a unit in the selected chart, so $\theta_u$ has zero residue, making $p\det T$ lie in the maximal ideal. The full congruence modulo $p\mathcal O_u$ after multiplying the derivative formula by $p$ justifies integral $B_j$. Merely knowing residues for $pT_j$ modulo the maximal ideal would not give this assertion when $e_u>1$. For instance in a ramified discrete valuation ring with $p=\pi^2$ the columns $p^{-1}(1,0)^t$ and $p^{-1}(1,\pi)^t$ have proportional residues after multiplication by $p$, but $p$ times their determinant is $\pi/p$, which is not integral.

The frame gives $\det T=b\,a_w$ with $b$ a unit and $a_w=\xi_w(v_1,\ldots,v_n)\in F^\times$. The identity
\[
       \operatorname{ord}_u(p a_w)=
          e_{u/w}\big(e_w+\operatorname{ord}_w(a_w)\big)
\]
makes integrality descend to $F$. Strict positivity off contact makes the integer in parentheses at least one, even when the value in $J$ was only known to be positive. The weighted local bound is therefore
\[
 \frac{e_wf_w}d\log|a_w|_w
   =-\frac{\operatorname{ord}_w(a_w)}d\,\log\#\kappa(w)
   \le \frac{e_w-1+\mathbf1_{\rm contact}}d\,\log\#\kappa(w).
\]
Only the places of $F$ occur on the right. In particular no relative degree from $J$ and no count of the number of branches appears there.

At omitted finite primes the rational derivative condition bounds each value by $p$ in absolute value, because $\operatorname{ord}_p r_i$ and each multiplier are integral at $p$. The algebraic extension costs the old factor in V1:alglift, and $b^{-1}$ is bounded over the base. The omitted rational prime set is old finite, and the weights over each rational place sum to one. The weighted total of the positive parts is $O_M(1)$. At infinity the old multiplicity, $n!$, and unit bounds cost $O_M(1)$ in logarithms, and the variable term is at most $n\eta H\log2\le n\eta H$. Taking a fixed nonzero global fibre vector $\omega$ gives the local scalar $\omega(v_1,\ldots,v_n)/a_w$. Its numerator is a nonzero global number, whose weighted log sum is zero. This verifies the plus sign in $h_L(x)=\sum n_w\log|a_w|_w+O_M(1)$ in [V3-geometry, lines 552–620](../V3-geometry.tex).

Finally reduce the integral trace matrix of the **full integer ring** of $F$ modulo $p$. Reduction commutes with taking the trace of multiplication in the integral basis. The kernel of the map to the product of residue fields has dimension $\sum_{w\mid p}(e_w-1)f_w$ over $\mathbb F_p$. Products of its elements with arbitrary elements are nilpotent, so their multiplication matrices have trace zero. The trace pairing has nullity at least this dimension. Row reduction modulo $p$ followed by integer lifts of invertible operations gives that many rows divisible by $p$ without changing the determinant valuation. This proves
\[
             \sum_{w\mid p}(e_w-1)f_w\le
                      \operatorname{ord}_p|\operatorname{Disc} F|.
\]
The inequality allows wild primes. Using the discriminant of the given power order could enlarge the right side and would not prove the required claim. The integral basis step in V3:number, using the trace dual and the characteristic polynomial on every residue class, supplies the correct lattice.


## VC-6. What certifies a place

The point test at [V2-search, lines 217–247](../V2-search.tex) is inductive on finite data. A prime ideal may be represented by a lattice in the computed integer ring. Check stability under a basis, a proper nonzero lattice and the finite-field quotient by testing inverses of all nonzero residue classes. Equality of ideals is two inclusions of the generating lists by lattice reduction. Thus distinct codes for the same prime do not count twice. For an excluded prime in $K$, extension to the bad place of $F$ is tested by membership of the images of its generators, since a proper prime of the integer ring lying over the rational prime contracts to a maximal ideal. The proof may omit every rational prime underlying any fixed exclusion. This can only shorten a positive list, and the omitted contributions were separately bounded in VC-5.

For model witnesses check integrality of **every** affine coordinate, including localization variables, the model equations, the generic identification on the specified common piece and the reduction of all support generators. In the homogeneous option divide the point by a coordinate of least valuation and normalize each nonzero equation separately using a coefficient of least valuation. These choices each have unit ambiguity, harmless for vanishing of the reductions. The equations must all vanish. A zero equation imposes no condition.

At a good finite place the projective chart is selected by a maximal homogeneous coordinate and then a maximal defining function of a principal refinement. The unit-ideal cover identity makes the latter a unit, since all its multipliers evaluate integrally there. Thus evaluating the regular maps gives the integral lift or the primitive reduction. The two relations $h^a=\sum c_i q_i$ and $q_i^{a_i}=b_i h$ over the common refinement give both implications between $h$ reducing to zero and all the $q_i$ reducing to zero. This argument uses the fixed omission of denominators and, in the homogeneous case, of bad coefficient normalizations. Only the actual positive witnesses at remaining places enter the list. No negative oracle for lifts is built into the program.

A list containing all such selected good places in the generic argument is obtained from supports of nonzero values of the local Cartier equations in the old chart list. Include the other supports, discriminant and omitted primes from [V3-geometry, lines 576–589](../V3-geometry.tex) for the bounded height calculation. These supports are finite by the integral-ideal procedure at lines 128–187 of V3. A deterministic pass can retain only first occurrences of prime ideals and recompute the selected lifts with that prime as input. The result is one upper code for a list in the point field, prior to any choice of precision. The degree bound ensures an old bound on $d$. The number of primes in the list need not have an old bound.

### Direct checks of the normalization

Take $\alpha=(1+\sqrt5)/2$ and $F=\mathbb Q(\alpha)$. The power basis has discriminant five and therefore index one, as the square of the index divides five. The ideal $\mathfrak p=(\sqrt5)$ has norm five and $(5)=\mathfrak p^2$. For the tuple $(\sqrt5,5)$ the archimedean product of squared maxima is $25^2$ and the ideal norm is five. Hence $\mathscr H=25$ and the height is $(\log5)/2$. A local determinant scalar $1/\sqrt5$ would contribute $(\log5)/2$, the full tame ramification allowance, whereas $1/5$ contributes $\log5$, adding exactly one contact. These examples test the valuation identities independently of whether this small prime is omitted in an application.

Modulo eleven the polynomial $X^2-X-1$ has the two distinct roots $4,8$. Thus $(11,\alpha-4)$ and $(11,\alpha-8)$ are different places, both eligible when a chosen support equation at the point has value eleven. The representation $(11,\alpha+7)$ of the first gives no additional place. Grouping by rational prime here would lose a valid summand. This is precisely the distinction from the rational radical in VC-4.

For a test of coefficient normalization take the homogeneous equations $X(X-Z)$ and $5XZ$ on the projective line, with common generic support $[0:1]$. At the point $[6:1]$ and prime five the first equation reduces to zero. The second primitive equation is $XZ$ and reduces to one. A test using one common coefficient normalization for both equations would falsely report a contact. The model and homogeneous options can legitimately treat a vertical exceptional prime differently.

## VC-7. The old constant and the last disjunction

By [V3-geometry, lines 310–337 and 616–624](../V3-geometry.tex), there are old $c>0$ and old nonnegative bounds $B_0,B_1$ with
\[
 H\le c\,h_A+B_0,\qquad
 h_L-d(F)-N(\mathcal W)\le n\eta H+B_1.
\]
Take any old positive $\eta<\epsilon/(2cn)$ in positive dimension. An explicit sufficient margin for the old signed integer $C$ is
\[
     \frac{\epsilon}{2c}H>
              B_1+\frac{\epsilon B_0}{c}+|C|+1 .
\]
The right side and $2c/\epsilon$ are old and $H$ exceeds every old integer. Thus the upper list $\mathcal W$ satisfies $\Delta_{C-1}\le0$. The selected $\eta$ is old and admissible for V1:short. This choice neither requests an effective threshold in the height of the particular point nor adds a parameter to the program. The check for $H>M$ uses the degree bound and the old projective coordinate list. If all relevant heights were old bounded, the integer numerator and denominator bounds on every minimal-polynomial coefficient form one old finite bound. Initiality gives old coefficient codes. No projective coordinate ratio could then be transcendental at the injective evaluation, contrary to positive dimension. The upper estimate for $H$ uses the old independent ratios of sections, bounding the coordinates algebraic over those ratios. These are the two distinct uses of the geometric promises.

For $C$ as above the generic list gives
\[
                 q_2(C)=q_2(C-1)-1\le-3/4.
\]
It therefore contradicts the universal upper predicate $P(v,w)\land\forall W\,\neg J(v,w,W,C)$ at any point that avoids every old passing polynomial test. A test for a nonzero old class can use an extension point of unrestricted degree, by adjoining the inverse of its representative. For a passing point in the final open the prescribed degree restriction still applies to its own generated field. These are different uses of field extensions in [V2-search, lines 311–366](../V2-search.tex).

In dimension zero the affine coordinate domain is one finite field extension. Any embedding preserves the full integer lattice and the multiset of archimedean embeddings. The repetitions in a further extension divide out by the local degree formula. Hence $h_L-\epsilon h_A$ is the same for all points in the chosen chart. If $q$ is within $1/4$, then $C=\max(1,\lceil q\rceil+2)$ gives $\Delta_C\le -7/4$ with the empty list, as $d(F)\ge0$. Even the additional quarter of approximation leaves $q_2(C)\le-3/2$. There is no analogous guarantee for arbitrary prescribed negative constants in dimension zero.

The first transferred sentence in [V2-search, lines 368–402](../V2-search.tex) supplies a run and an extension point certifying nonemptiness of the output. The second has, after the universally quantified input, promise witness, run, output and proposed point, the disjunction
\[
    \exists q,W\quad
       (\neg R_*(u,a,q)\vee\neg S_*(u,t,z,C)
          \vee\neg P_*(u,z,w)\vee J_*(u,z,w,W,C)).
\]
Here $J_*$ contains a **positive** list check and one comparison of rationals. Every matrix is primitive recursive. If the promise witness is valid, the run is the chosen run and the point passes, only the last disjunct is possible. The one resulting $W$ satisfies for each $j$
\[
             q_j(C)\le q_2(C)+1/4+2^{-j}\le2^{-j}.
\]
The universally valid accuracy assertion supplies this implication in $I\Sigma_1$. There is no exchange of $\forall j$ with an existential list quantifier. Conversely a single failed finite stage supplies an actual list by evaluating the false instance of $\neg J$ on the point, because the positive point predicate and all required avoidance tests hold. This extraction is primitive recursive in the stage, augmented data and point. A uniform primitive recursive bound for the stage in the original input alone was not used.

## VC-8. Revisions and limits

I first read V2-search.tex `a76a80bd8f08fd5393bf43f753db4bc2998c537d1812569e6e391bca95f49aa1` and V3-geometry.tex `97206785f5fb7078fb82d020e8677c1f9faa442eb0346ce89317dbdf31195371`, then checked the revisions in the table. The changed clauses now explicitly leave the fresh point constant free of old diagram equations, retain the ground substitution terms when a stage fails, specify the model generator on a principal chart, and use the ramification index after the temporary roots in the approximation. These are consistent with VC-5 to VC-7. In particular for the last clause an index from the original point field could be too small for the claimed initial residual bound.

I also compared V1.tex `a4e1010b33b2f953951ad8e359517e5955b032d2a1b9c2b337f4c65dedb47c29` and V3.tex `f2141efb918b5f857729bea89096ce42dfa32aac03ace750c622d7e515ebc95a` to the versions in VC-1. In V1 the new uniform bounds for the supports and the plateau tolerances precede the short-vector theorem, now at lines 1340–1351. In V3 the revisions to the obstruction and jet calculations precede the final tests, now at lines 1550–1580. The short-vector multiplier, the order of the joint-count parameters and the thresholds used in VC-4 and VC-5 are unchanged.

I found no remaining gap in the applications checked here. The sign test in VC-3 is a supplemental derivation, and VC-5 and VC-6 include examples detecting weakened local tests. None changes the manuscript's algorithm. This note does not reprove the one-target obstruction, the determinant descent through all ranks, or the general conservation theorem. Their own records and the other application reviews remain necessary for the full theorem.
