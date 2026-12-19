# The finite degree plateau in the logarithmic determinant

Independent application check, 19 December 2026. The question is whether one can choose the degrees of all charts, the height bounds on their points and the tolerances on their coefficients in an order valid at arbitrary rank. This note covers Theorem V1:full and its application in Lemma V1:flag.

## Texts and scope

Line numbers below refer to the following TeX texts. SHA-256 is on the bytes inspected.

| ID | Text | SHA-256 |
| --- | --- | --- |
| VS1 | [V1](../V1.tex), especially 194–265, 485–546, 792–1318, 1399–1419 | 63d9fececd4465d6c38188db954ab3221e20aa4193c2e5fab5c7dbc0dd17f8ae |
| VS2 | [V2](../V2.tex), 61–74, 283–363 | 48f8c9b223af036f45cc95d40406bd3cd42111ae82bc443df27faf5936850bff |
| VS3 | [V3](../V3.tex), 14–46, 239–269, 1009–1032, 1105–1172, 1496–1572 | b41bd5cac9fbf075a758a2c1ad2d02112015e955b766bdac212faf02d2524b8c |
| VS4 | [PA paper](../../../../releases/vojta-v1.0.0/vojta.tex), 585–645 and 3888–4070, commit e7840896e74c6f10bdbd4f6178fe159bfa8a225e, blob bfaed28104f555fb128a9b1f68813d25292deb4b | 042e99e145e9643810f37d09e66b0eca848788cfb59f8d011d9267248b2dc12a |
| VS5 | [V1 working arguments](../V1-notes.md), sections on the two notions of genericity, the finite replacement and chart bounds | f144d60d4a8464dac0fb7791ac37eb9f861d4171a51523841d5791cf8b692540 |
| VS6 | [V1 inventory](../V1-record.md), C2–C11 and F2–F6 | a19cf7bf8dba2a036dd07013c2c98cc32a702950aaa77f44c1032139f3f5aee5 |

The original [feasibility note](../FEASIBILITY.md) singled out the small-coefficient relation test in VS4. The [pair construction](../V2-record.md) C2 and C7 and [joint-count record](../V3-record.md) C4–C6 describe the interfaces of VS2 and VS3. I checked their uses in VS1, including the placement of the degree choice in the joint-count proof. The underlying tensor obstruction and the general conservation theorem are separate inputs to this check.

Write $M$ for the lower model, $N$ for the upper and $H\in N$ for an integer above $M$. The list $z$ has length $m\in M$ and generates the rational germ $E$. Fix $Z\in M$, $Z\ge1$, with $h_2(z_j)\le ZH$ simultaneously. If the initial bound is read entry by entry one may use the maximizing argument of VS2, lines 357–362. For a spanning list $f$ of logarithmic differentials write $A$ for its matrix in the basis $dt$, $d=|t|$, $M_v(A)$ for the maximum absolute value of a maximal minor, $R_f$ for the union of the finite supports of the entries of $f$, and $s$ for the sum of binary logarithms of the finite primes in a set. For each old rational $0<\epsilon\le1$ we need
$$
 \sum_v\log_2 M_v(A)\le s(R_f)+\epsilon H .
$$
The empty determinant covers $d=0$.

## VS7. Why an adaptive sequence can be used

The PA choice in VS4 takes a longest tuple free of relations of old degree and coefficient height $o_M(H)$. At a fixed degree one can minimize the height by a bounded test in $N$, but the remaining quantifiers are an existential degree and universal precision in $M$. VS2 supplies no general table for those questions.

For an old integer $D$ and old rational $0<a\le1$ put
$$
 \mathcal A(x;D,a)\quad\Longleftrightarrow\quad
  P(x)\ne0\quad
  \big(0\ne P\in\mathbb Z^N[X],\ \deg P\le D,\
           \|P\|_\infty\le2^{aH}\big).
$$
The coefficient test for $a=b/c$ is $\|P\|_\infty^c\le2^{bH}$. One dense box of coefficient positions suffices, including zero entries above the total degree. This is a fixed primitive recursive test even when $D$ and the tuple length vary.

The following more general observation isolates what the construction must do. At an old degree $D_i$ require a record for each subtuple $x$ of $z$. For every omitted index $j$ take the first integral equation on $(x,z_j)$ minimizing coefficient maximum under the bounds $D_i,2^H$, or record failure if none exists. The equation must be formally nonzero. This is an upper bounded calculation. Let $c$ be the concatenated integral coefficient vectors and $B_c$ the maximum of their bit heights with empty maximum zero. The records can be of three kinds.

* A missing equation, or an equation all of whose coefficients in the omitted variable vanish at $x$.
* A relation on $x$ of recorded old degree which has a surviving coefficient after substitution of entries of $c$. The coefficient bit heights after substitution are at most $C_i(1+B_c)$.
* A deduction of the desired bound with a chart error $\epsilon H/4$ and an additional error at most $C_i(1+B_c)$. The chart needs avoidance on $x$ at a recorded degree and a slope $a$ still to be specified. Its coefficient bit heights are at most $C_i(1+B_c)$ and must be at most $\mu(a)H$ with $\mu(a)>0$. The chart degree is available before choosing $a$.

One may enlarge $C_i\ge1$ over the whole stage. In the third case retain **the same structural data and height bound** when computing the degree and the later $\mu(a)$. No monotonicity of either function in the height bound is necessary. If the chart is empty take its tolerance to be one. A construction of the third record appears below.

To obtain these records, VS1 uses one exact germ of $(z,c)$ extending $E$ for a given candidate. It exists by V1:germ. This assertion uses the table of answers for exact dependence, since a dependence at this point has one old polynomial witness. Choose a transcendence basis $u$ of the subfield generated by $c$ as a subtuple of $c$. If $(x,u)$ is dependent, expand a nonzero equation over $\mathbb Q_M$ in powers of $x$ and clear the old denominators. At least one coefficient is a nonzero polynomial in $u$ and thus survives. Since $c$ is integral, the coefficients after substitution are integers. This produces the second kind. In the independent case, provided the first kind has failed, all omitted coordinates are algebraic over $\mathbb Q_M(x,c)$. The extension generated by $(z,c)$ is finite over $\mathbb Q_M(x,u)$ and also over $E(u)$. This permits the third kind. These arguments use the actual germ of the **minimizing** tables. Their complexity need not be bounded solely by $D_i$.

To justify the iteration, record the upper tables by names. Recompute the minimum by a bounded upper test. For the second kind check the equation, a surviving coefficient and its expressions. For the third check the finite identities, factorizations, derivatives, nonvanishings, basis and specialization data specified at VS1 1102–1124, 1207–1213 and 1267–1276. A calculation depending on rank may use a coded matrix, a bounded coefficient box or a finite list of arithmetic operations. Its checks are instances of fixed predicates on codes. In particular it requires no variable-length list of new formulas of the upper language. VS2 320–343 permits lower existential witnesses for the upper objects and assembles an upper list of old length from their names.

There is no requirement that the claim of genericity of a previously chosen germ be checked on a history. All further uses of an old record concern just its accepted identities and bounds. To extend any accepted prefix use its last degree and start again. Existence of a record for the next candidate follows by the one exact choice above. A lower $\Sigma^0_1$ induction on witnessed prefixes across the at most $2^m$ subtuples fills the stage. Take $D_{i+1}$ larger than $D_i$ and at least every degree requested in that stage. A second such induction starting with $D_0=1$ fills $m+1$ stages. Neither induction asks for a list of true answers to the small-coefficient dependence predicate.

## VS8. The third record

For the field $E'$ obtained above, choose $u'$ among $u$ so that $(t,u')$ is a transcendence basis of $E'$. The change determinant
$$
 \gamma=\frac{\bigwedge dt_i\wedge\bigwedge d\log u'_j}
                    {\bigwedge dx_i\wedge\bigwedge du_j}
$$
is common to every minor. Add to infinity the supports of the $f_i$, nonzero maximal minors, $\gamma$ and nonzero $x_i$, giving $S$. For each defining function $b$, record an integral bound $c_b$ with
$$
 h_2(b)\le c_b(1+\max_j h_2(z_j)+B_c).
$$
The usual addition and product estimates in VS1 550–574 provide this by counting the two arguments at each rational operation, with an additional bit for addition. The height of a lower constant is charged explicitly. Since $B_c\le H$ by the cap on the minimizing search and $s(\operatorname{supp} b)\le2h_2(b)$, one valid choice is
$$
 W=\max\left(1,Z,2(Z+2)\sum_b c_b\right).
$$
It covers both $s(S)$ and the heights of the $x_i$, even before the smaller bound $B_c\le a_iH$ becomes available. In particular no chart parameter has to be readjusted when $a_i$ is finally fixed.

For each nonzero maximal minor set $w=(f_I,u')$. Its logarithmic wedge coefficient is $\gamma\det A_I\ne0$. It is a transcendence basis by the differential calculation of VS1 243–251. For each $b$ use an equation $\sum_{\nu=0}^l P_\nu(w)b^\nu=0$ with integral old coefficients and both endpoints nonzero polynomials. Include the original wedge and all replacements of a single slot $w_j$ by a derivative $R(w)$ of either endpoint, including order zero, for which $\partial_jR\ne0$. The ratio of determinants is $w_j\partial_jR(w)/R(w)$.

At a prime of $S\setminus R_f$, discard the supports of $u'$ and the old initial segment covering coefficient and factorial exceptions. The cost of the discarded primes is at most $2|u'|B_c+O_M(1)$. Choose a maximizing $I$. All $w_j$ are units. Some $b$ has nonzero order, so the equation or its reciprocal forces an endpoint to vanish modulo this prime. Differentiation at the exponents of a top monomial gives a unit, hence there is a first derivative order giving a unit and a preceding $R$ of positive valuation. Its evaluation is nonzero by the recorded checks. The replacement gains at least $\log_2 p$ even when the changed slot belongs to $u'$. The same calculation covers a prime introduced only by $\gamma$. Outside $S$ both $M_v(A)$ and $|\gamma|_v$ are one, and the product formula cancels $\gamma$ over $S$. This proves the sign and the single coefficient of $s(S)-s(R_f)$ in V1:paid.

For V1:reduction use V1:critical on the full list over $\mathbb Q_M(x,u)$, and subsequently at each smaller base. Local maxima are compared over one place of a common extension at a time, with no cost at a finite prime above the old degree threshold. The extra valuation congruence of V1:critical is not used here. The ordinary determinant of a linear change of $x$ is the same on the two sides. With $U$ the last variable retain the logarithmic derivatives of leading coefficients in $\mathbb Q_M(u)$. The identity
$$
 d\log a\wedge d\log b=(d\log a-d\log b)\wedge d\log(b-a)
$$
for two distinct monic linear factors in $U$ removes one occurrence of $U$. With one remaining factor $U-\alpha$, wedging against the full base makes its $d\alpha$ contribution zero. At a root of a monic $P$ the Taylor estimate V1:root gives the required bound from the normalized derivatives of $P$. Perform the corresponding monic change in $U$ before the chart on the base, preserving precisely the product in the Jacobian. All residual coefficients and all coefficients of the prepared charts are rational functions of $u$ with old descriptions. Their heights cost at most an old multiple of $1+B_c$. When a different residual factor is chosen at each place its positive log sum is bounded by the **sum** of the finitely many residual heights. Include this sum, all finite numerical exceptions and the previous support cost in one $C_i$. If there are no $x$ slots this estimate terminates the argument directly.

Thus the two displayed reductions in VS1 give
$$
 \sum_v\log_2 M_v(A)+s(S)-s(R_f)
       \le\sum_{v\in S}\log_2\max_{g\in\mathcal F}|J_g(x)|_v
                 + C_i(1+B_c).
$$
The right sum is zero for the empty determinant. Otherwise V1:generated is needed exactly with this record's $W$, structural data and error $\epsilon/4$.

## VS9. The inner order of choices

Let $\epsilon'=\epsilon/4$. Three dependencies in VS1 792–1014 are important.

1. Removing a generator leaves every existing residual occurrence once. In the affine cases the additional charts are separated. For the monic case the critical-value polynomial has degree at most $d_0-1$ for a removed generator of level $d_0$. Normalizing a derivative and clearing powers of its common denominator uses scalings in the new variable and a monic substitution of smaller level, or a shear. Outside the active subtuple, slots are paired with their individual logarithmic derivatives. Thus a child's structural size depends only on its parent and one new slot. With the nondecreasing bound $F$ of VS1 862–881, $K=F^{[d_*+1]}(s)$ and $T=(U+1)(1+K)^{d_*+1}$ bound the sizes along a path and the number of removals, respectively. This is iteration of one fixed primitive recursive function. It does not rely on well-foundedness of arbitrary descending words.

2. Compute the point-height and place-weight bounds through $T$ steps with initial chart coefficient bound $H$. The chosen integer lies in $[B,B(1+2^{\lfloor\eta H\rfloor})]$ where $\eta=\epsilon'/(16(T+1))$. The archimedean increase of the modulus $B$ costs at most the largest normalized coefficient height plus an old term from the number of coefficients. The finite cost before this increase is at most $s(S)$ plus the sum of those coefficient heights. Thus the recurrence of VS1 898–927 can charge all point heights, evaluated endpoint coefficients and new support weights. The new integer is a fresh **coordinate**. It is never inserted as a constant in the next chart word. The formal coefficients of the charts remain bounded by an old multiple of $1+\mu H$ when the initial coefficient bound is $\mu H$.

3. At any separated stage the monic maps $R_i$ have positive degree $m_i$. Their distinct final rational marks include infinity and at least one finite mark, so VS3 applies with $r\ge1$ and all mark counts $a_i\ge2$. The reduced preimage degree $e_i$ satisfies $e_i-2=m_i(a_i-2)$ because the total finite ramification is $m_i-1$. The extra preimages cost at most $(e_i-d_i)h_2(x_i)$ plus the coefficient errors. Subtracting gives $d_i-2$ on the original heights. In estimating the separated Jacobians, a contact at a prime outside $S$ gives at least $\log_2 p$ after the correction by the maximum coefficient norm. At a prime lying on several lines one still needs only a single such contribution. Thus subtracting the outside terms leaves the coefficient of $s(S)$ equal to one.

In VS3 the degree recursion begins with $(2r+1)A$ and iterates $v\mapsto v(1+v)$ exactly $2r(s-1)$ times. The parameters $A,s$ use the point-height bound, the mark counts and error, all already available. The small coefficient exponent $\sigma$ first constrains the choice after that recursion. The final rational screens replace $(W,\delta,\sigma)$ by $(W+1,\delta/2,\sigma/2)$. They preserve the independence of the degree from $\sigma$. Take the maximum of the resulting degrees over the finitely bounded terminal formats, with $\delta=\epsilon'/12$. In positive dimension the bit error is less than $\epsilon'H/4$ since $\log 2>1/2$. Zero dimension does not call VS3.

Pull these degrees back through the separated polynomials and every interpolation, including the finite nonvanishing lists. Write $D'_j$ for the resulting degree at step $j$. These pullbacks have nonzero formal numerators by dominance, and the height after clearing coefficients is at most $E(1+\mu H+qH)$ for a test with coefficient allowance $qH$ in bits. Both $E$ and the combined coefficient error multiplier $C$ are old. At this point the degree $D'_0$ is fixed.

Only now give a starting slope $a'_0=a$. Use the following forward recursion, where $n_*$ bounds the intermediate dimensions.
$$
 N_j=(D'_j+1)^{n_*+1},\qquad
 b_j=\min(a'_j/2,\eta/(16N_j)),\qquad
 q_j=b_j/(8E),\qquad a'_{j+1}=q_j.
$$
Ask VS3 for its terminal tolerances at $\sigma=q_j/2$ and let $\theta$ be their minimum and one. Choose $\mu\le1$ with $E\mu\le\min b_j/8$, $C\mu\le\epsilon'/16$ and $C\mu\le\theta/4$. The associated threshold is old. For example, include all the returned $H_0$ and, for every $j$, the ceilings of
$$
 \frac{8E}{b_j},\quad \frac{16C}{\epsilon'},\quad
 \frac{4C}{\theta},\quad
 \frac{16(D'_j+2N_j+1)}{\eta}.
$$
These suffice for the following comparisons in addition to the elementary height estimates of VS1. The cleared bit height is below $3b_jH/8$. The mark heights in natural logarithms are below $\theta H$ because even the bit heights are at most $C(1+\mu H)$. A nonzero polynomial of natural log coefficient bound $\sigma H$ has bit bound below $q_jH$. At the next interpolation each candidate equation on the old tuple and the fresh coordinate survives as a polynomial in that coordinate. Its nonzero coefficient is protected by the preceding test on the old tuple. The logarithm to base two of the number of discarded candidates, when positive, is at most
$$
 \log_2 D'_j+2N_j+b_jHN_j<\eta H/8-1.
$$
This is strictly below $\lfloor\eta H\rfloor$. A full progression therefore supplies a passing integer. At the terminal stage the same coefficient comparison gives all the required tests without adjoining a new integer. The errors $\epsilon'H/4+T\eta H+C(1+\mu H)$ are strictly below $\epsilon'H$. The lengths of the degree and tolerance arrays are bounded in $M$. The upper searches for the new coordinates are bounded in $N$.

## VS10. The outer tolerances and the plateau

For a second-kind record write its relation degree into the forward array. For a third-kind record write the $D'_0$ just computed. At level $i$ take maxima as in VS7. Once the whole degree history is present, set $a_{m+1}=1$. In reverse order evaluate the third-kind tolerances at $a=a_{i+1}$ using the corresponding saved parameters. Let $\mu_i$ be the minimum of one and these numbers. A concrete choice is
$$
 \tau_i=\min(a_{i+1},\mu_i,\epsilon/2),\qquad
 a_i=\tau_i/(8C_i).
$$
This is a strict increase of the $a_i$ in forward order. All bounds on height ratios in VS9, the corresponding lower thresholds on $H$ and the ceilings of $8C_i/\tau_i$ have one maximum in $M$ because the records and the reverse calculation are coded there. This uniform maximum is the reason the argument can absorb all the additive constants, even at nonstandard $m$. The assertion $H>M$ means that $H$ exceeds this maximum.

The largest cardinality passing $\mathcal A(x;D_i,a_i)$ is a nonincreasing integer in $[0,m]$. It is the maximum of a bounded list of tests in $N$, with the empty set available. Among the $m+1$ transitions at least one preserves this integer. The index of a tie and the index set of a maximizing subtuple at the stronger test are old by initiality, since they are bounded by $m$ and $2^m$. There is no requirement that the maximizing sets be nested.

At a tie take a maximizing $x$ for the stronger test. Each enlargement by an omitted coordinate fails the weaker test, so the tables minimized over the large box satisfy $B_c\le a_i H$. A nonzero polynomial in the table has a formally nonzero coefficient in the omitted variable. If it became the zero polynomial on inserting $x$, that coefficient polynomial would give a forbidden relation on $x$. This excludes the first kind of record. For the other two kinds
$$
 C_i(1+B_c)\le C_i+\tau_iH/8<\tau_iH/4 .
$$
The second kind contradicts the stronger test because its surviving coefficient makes its equation nonzero and its degree was included in $D_{i+1}$. In the third kind the stronger test covers this chart with its required coefficient tolerance. Substitution in the bound of VS8 cancels $s(S)$ and gives an error at most $\epsilon H/4+\epsilon H/8$. This proves the desired estimate. For empty $x$ omit the chart sum and use $-s(S)\le0$. When there are no omitted coordinates, $c$ is empty, with $B_c=0$, and the same alternatives apply.

The gain in VS1 1399–1419 consumes precisely the union of the supports. At each eligible prime the single multiplier-one vector gives a determinant factor $p$. The primes above an old $B$ with all orders divisible by $p$ cost at most $2\sum h_2(f_i)/B$. Choose this $B$ after fixing the common old bound for the sum divided by $H$, and omit the initial primes at cost $O_M(1)$. The coefficient one in the determinant estimate is therefore sufficient for the asserted one-sided $o_M(H)$ bound on the full cost.

## VS11. Findings and optional wording

The dependence on degrees of a germ built from the minimizing coefficients is real. Bounding those degrees from the original relation degrees alone would leave a gap. The accepted-history argument instead computes the actual requirements at each stage. A second danger is applying a larger common height parameter while retaining degrees computed for smaller individual parameters. The proof works with the individual records at both calls. For clarity one can replace “a lower integer bound on the height ratios” in VS1 1219 by the explicit hypothesis
$$
 Z\in M,\qquad Z\ge1,\qquad \max_j h_2(z_j)\le ZH .
$$
After the sentence about individual records at VS1 1266 one can insert the following TeX.

~~~tex
Retain the same structural bounds and the same $W$ for the
degree and the subsequent tolerance of each record, taking
$W\ge Z$. Take the maximum of the resulting degrees.
~~~

The explicit reverse choice in VS10 is one instance of the existing inequalities at VS1 1291–1294. These are clarifications. I found no unresolved mathematical step in this determinant application with the stated inputs. This review does not establish the separate internal proofs of the joint count, the general logic of the search or the subsequent rank descent. All comparisons above are symbolic. No external computation or sampled case is used as evidence for the universal assertion.

