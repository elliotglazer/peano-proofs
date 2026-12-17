# A7 test of Laurent selection at a general support prime

This review treats the deduction from paired coefficient identities and the cap actions to zero width, and the passage to ordinary fractions. It gives a second proof of the selection step by finite algebra, tests the valuation proof for arbitrary ordered value groups, and distinguishes the primes and fields in the support argument. There is no unresolved objection within this scope.

## PR-V01. Exact version and hypotheses

Line numbers below refer to the [A7 assembly](../../drafts/a7/pl4.tex). The following files occur in it with their recorded contents.

| Text | SHA-256 |
| --- | --- |
| [A7](../../drafts/a7/pl4.tex) | `54f31193a633f7bc67c7a50a367c93839d116e23fae25825c2e1a7e76daa8175` |
| [Arithmetic](../../drafts/g7/numbers.tex) | `55f6fc35c2c8211d744ab459ddd33fcdd88eaf40df443be2c8d8b160dd7cc1e0` |
| [Pins](../../drafts/g18/pins.tex) | `0023f5dae0530b4f8c8947a165d022a10d5fa271048086d52a1bc1b68e07f42c` |
| [Bars](../../drafts/cloud/10-cloud-calc.tex) | `81a5607e0a46dbe0bb794dcc2a0f08a489339eb15a9fc6723adaebeb1a7e6e99` |
| [Caps](../../drafts/cloud/09-cloud-cap.tex) | `ccafb05252bd573275c059ddf11c435d8c99c5463ab1f6d1d8aeeb21ad0ecfc8` |
| [Sweep](../../drafts/cloud/04-cloud-sweep.tex) | `8e3cd490f599017be4274030fc8ae98db2d7d2360d43452b01d31715e8267871` |
| [Width](../../drafts/cloud/02-cloud-width.tex) | `a23bd01b37e8ca409ad7d9bd97f5a793855f43f369ad84d84c2d81fc74db7fa4` |
| [Charge](../../drafts/g22/charge.tex) | `9e6420c8194add6927fe235dc7f5b8319ef2fd25250bb453982394ae1350e2d1` |
| [Polygon](../../drafts/g20/polygon.tex) | `70626ee7f708f7a3c47d2763ddbb11181b34aa4a9ebf82272790b3c79631c66a` |
| [Sew](../../drafts/g20/sew.tex) | `48e9940408d9fa1602ab9164539c82c4fd2f5d887eaf9f5d366be2e425ec28e2` |

The local inputs are the bar, diagonal and quotient calculations, the product and polygon identifications of the caps and the four conclusions of `cl:sweep`, lines 9802–9870. In particular the projective trace recurrence at 10146–10183 supplies all the polynomial word identities in a **single** parameter. The argument below concerns their use. For the local constructions and an earlier review see [sweeps](sweep.md), [support](support.md) and [adverse tests](examples.md). The leading coefficient used at the end is the coefficient at $-m$ of the **pair** with both orientations. Its bidegree is $(2m,-2m)$.

## PR-V02. How small the denominator test can be on field readings

Assume the series identities and exact matching of `pole:paired` (2863–2886) in a countable field $F$ of characteristic zero. Fix an algebraic coefficient field $k$ over $\mathbb Q$ in $F$. Let $T$ denote the four self zeroth coefficients of $03,12$ in order. In a matched reading the nine zeroth leg values are
\[
       L=((T_0,T_1,T_0),(T_2,T_3,T_1),(T_2,T_0,T_3)).
\]
Take as basic words on each bar $A,B,AB,AB^{-1},[A,B]$. The following are equivalent for such a reading.

1. Every nonzero polynomial $f$ over $\mathbb Q$ in four variables satisfies $f(T)+Q\ne0$ for every rational polynomial $Q$ in the basic word coefficients whose monomials have total index zero and at least one nonzero index.
2. The same system holds in the form of `pin:small` over $k$, with all nine legs, every tested word and all allowable mixed terms.
3. All readings are regular and $T$ is algebraically independent over $\mathbb Q$.

The second implies the first by the pin and repeated-variable rule. For the third implying the second, algebraic independence persists over $k$. In fact any alleged relation uses a finite extension $k_0$ obtained by adjoining its finitely many coefficients to $\mathbb Q$. On a basis of $k_0$, multiplication by the nonzero relation polynomial in four indeterminates has determinant a nonzero rational polynomial, as seen after passing to the rational function field. Its adjugate expresses that determinant as a multiple of the relation polynomial over $k_0$. This contradicts independence over $\mathbb Q$. Every allowed $f$ stays nonzero on replacing repeated entries by their four representatives. The nonzero-index terms each contain a negative index, so vanish. For the first implying the third, take $Q=0$ for independence, and apply PR-V03–PR-V06 for regularity.

This equivalence is restricted to **matched field readings**. It does not allow shrinking the localization on the triple product before matching. For instance take independent self constants on $03,12$ and impose $d_{03}=0$ in an unmatched constant reading. The monic equation for $z$ in `pin:chart` has a solution in an algebraic closure and $w=d-u-v+z+2$ then gives the required projective entries. The other bars may use ordinary independent constants and the same two monic equations. All tests in item 1 pass while the $03$ cuff polynomial $D$ of item 2 vanishes. Conversely even all nine ordinary tests alone fail to force regularity after matching, as [PR-X01](examples.md#pr-x01-full-constant-pin-data-can-admit-a-pole) demonstrates.

## PR-V03. Separating the nonzero modes

Work with just the fifteen basic series. Every further word is a polynomial in $u,v,w,z$ on its own bar (2591–2620). The formulas use $z=(uv+w-P_{AB^{-1}})/2$ and involve no division by a Laurent series. Consequently all further series will be regular once these fifteen are. With $m_i\ge0$ the individual pole bounds, the coefficient at $j$ of a product of any finite number of factors uses only choices satisfying
\[
             -m_i\le j_i\le j+\sum_{\ell\ne i}m_\ell,
             \qquad \sum_i j_i=j .
\]
This includes the zeroth coefficients of traces obtained from long words. Every bound is numerical and can depend on the actual geometric arguments. A general infinite family such as $\zeta s^{-m}$ for all $m\ge1$ would have no minimizing ratio for a fixed positive value of $\zeta$. No such family enters the selection.

Adjoin an indeterminate $r$ to $F$. Form
\[
 \beta_{g,j}=r^jb_{g,j},\qquad
 B=\mathbb Q[\beta_{g,j}]\subset F[r,r^{-1}],\qquad
 I=(\beta_{g,j}:j\ne0)\subset B,\qquad
 S=\{f(T):0\ne f\in\mathbb Q[t_0,t_1,t_2,t_3]\}.
\]
The $\beta$ satisfy every coefficient identity since each coefficient in a product acquires the same factor $r^j$. If $I$ met $S$, expand the finitely many multipliers in that ideal expression as rational polynomials in the $\beta$. Extract $[r^0]$ in the ambient Laurent polynomial ring. Each surviving monomial on the ideal side still has a distinguished nonzero index and total index zero. Moving it to the other side gives an excluded test in PR-V02(1). Thus $I\cap S=\varnothing$. Here $r$ is used as a grading device. Enlarging the coefficient algebra to the full ambient ring could invert a generator of $I$ and destroy the separation.

A further field check is available at this stage. In $A=S^{-1}B$ the quotient $A/IA$ contains the field $\mathbb Q(T)$ and is generated over it by the zeroth entries of the basic words. Modulo $IA$ the constant equations involve only zeroth entries, since any other product contributing there has a nonzero-index factor. On each bar the three letters $u,v,D$ are among the four matched constants. The extra generators reduce to $d,z$, since $w=d-u-v+z+2$ and $P_{AB^{-1}}=uv+w-2z$. The two monic relations
\[
            d^2=D,\qquad z^2-uvz+uv(u+v-2-d)=0
\]
give a spanning list of length at most $4^3=64$ over $\mathbb Q(T)$. This calculation places no bound on the transcendence degree of a later residue field containing ratios of the rescaled modes. No such bound is used.

## PR-V04. Arbitrary valuation groups, including infinitesimals

In A7, 2897–2938, the prime of $B$ containing $I$ and disjoint from $S$ is a **new** prime. It is unrelated to extending a chosen exterior support prime to an algebraic closure. Localize $B$ there and use `num:field` and `num:value` (410–467) on an algebraic closure of $\operatorname{Frac}(B)$. The new entries $\beta_{g,j}$ belong to this field. No inclusion of $F$ or separate choice of $r$ there is needed. In the valuation proof the greedy enumeration maintains properness of the extended maximal ideal. Failure of an adjunction persists under enlargement. For $a$ in the extended ideal adjoining the inverse of $1-a$ preserves properness by clearing a power of $1-a$. Thus if $u$ is excluded, the relation $1=\sum_{i=0}^d a_i u^i$ with all coefficients in the ideal gives a monic equation for $u^{-1}$ after division by $1-a_0$. Integral adjunction preserves properness by the finite adjugate argument, so $u^{-1}$ is present. This gives a total divisibility order and the required center. All nonzero rational constants are units. All elements of $S$ are units too, so the four representatives stay independent in the residue field.

If any polar entries are nonzero, list them as $a_i=\beta_{g_i,-n_i}$ with $n_i\ge1$. Their values are positive. Take $i$ with
\[
                n_i v(a_j)\ \ge\ n_jv(a_i)\qquad\text{for all }j .
\]
This is finite comparison by cross-products, using only that multiplication by a positive integer preserves and reflects order. A root $\lambda^{n_i}=a_i$ exists in the chosen field and satisfies $v(\lambda)>0$. For every polar term
\[
       n_i v(a_j\lambda^{-n_j})=n_i v(a_j)-n_j v(a_i)\ge0.
\]
For $h>0$, $\beta_{g,h}\lambda^h$ has positive value or is zero. The chosen polar coefficient becomes $1$. The zeroth coefficients are unchanged. Reduction of these individual entries is multiplicative on all the Laurent equations by the finite bounds of PR-V03. Writing $t=s^{-1}$ gives polynomials with at least one nonconstant entry. There is no evaluation of a series at a point in a topological field.

For a hostile order example use the lexicographic monomial valuation of $\mathbb Q(\xi,\zeta)$ with $v(\xi)=(1,0)$ and $v(\zeta)=(0,1)$. Use polar terms $\xi s^{-M}+\zeta s^{-1}$ for $M>1$ and positive coefficients all $\zeta$. The selection may use $\lambda=\zeta$ and gives polar values $(1,-M)$ and zero. The positive terms have values $(0,j+1)$, all strictly smaller than $v(\xi)$ no matter how large $j$ becomes. Thus a convergence argument based on cofinal growth would fail. The reduction uses only strict positivity and still works. The example tests the order operation alone.

## PR-V05. Independent finite proof of the selection and reduction

The following argument replaces the valuation in PR-V04. Keep $A=S^{-1}B$, with $IA$ proper, and the nonempty finite list $a_i=\beta_{g_i,-n_i}\ne0$. In an algebraic closure of $\operatorname{Frac}(A)$ take roots $\lambda_i^{n_i}=a_i$ and put
\[
                 C=A[\lambda_i:\text{all }i],\qquad
                 J=(\lambda_i:\text{all }i)\subset C.
\]
Here $C$ is a domain and finite over $A$ as a module, spanned by products of powers with exponents less than the respective $n_i$. Also $IC$ is proper. If $C=IC$, express those generators, including $1$, as a matrix over $IA$ times themselves. The adjugate of the identity minus the matrix gives a determinant congruent to $1$ modulo $IA$ annihilating $1$, impossible in the subring $A$ of $C$.

For some $i$ the ring
\[
                       C_i=C[\lambda_j/\lambda_i:\text{all }j]
\]
has $IC_i$ proper. Otherwise clear the powers of $\lambda_i$ in an expression for $1\in IC_i$ at each $i$. For an exponent $e_i\ge1$ at least the maximal total degree in the ratios appearing there, this gives
\[
                             \lambda_i^{e_i}\in I J^{e_i}.
\]
Indeed each term of degree $d$ in the ratios acquires $d$ numerator factors and $e_i-d$ copies of $\lambda_i$. Take $N=1+\sum_i(e_i-1)$. Every product of $N$ of the $\lambda_i$ uses one of them at least $e_i$ times, so $J^N=IJ^N$. On the finite list of generating monomials for $J^N$ the same matrix argument now gives a determinant congruent to $1$ modulo $IC$ annihilating a nonzero monomial. Since $C$ is a domain this contradicts properness of $IC$. This proves the claimed choice. No ascending chain condition on ideals is required.

In that $C_i$ the coefficients of the common rescaling are integral in the explicit sense
\[
             a_j\lambda_i^{-n_j}=(\lambda_j/\lambda_i)^{n_j}\in C_i,
             \qquad \beta_{g,h}\lambda_i^h\in C_i\quad(h\ge0).
\]
Take a maximal ideal containing $IC_i$ by `num:prime`. Every $\lambda_j$ vanishes there by its power relation. All positive modes therefore vanish, the selected polar one is $1$, and the four constant representatives are independent since $S$ consists of units. Again every identity can be reduced by its finite sums. This gives exactly the polynomial contradiction used in A7.

The roots in this proof come from one closure. The finite variable list of exponents in a contradiction can be obtained by boundedly many least-witness searches using the ring table. All matrices, including those for $J^N$, have finite numerical sizes. The only unbounded ring presentations involve fixed tables with arithmetic equality and finite polynomial expressions. Thus this second argument also applies when the input lengths and all the pole orders are model numbers, without a sequence of dependent field-table choices.

## PR-V06. The contradiction after the common reduction

Work over an algebraic closure of the residue field, in characteristic zero. The selected coefficient $1$ forces a nonconstant reading. In the reduced series only exponents $\le0$ remain, so products at degree zero use only constant terms. For the paired variables this is a conclusion after the common scaling. It cannot be assumed in a general unreduced Laurent reading.

I rechecked `pin:degree` and `pin:polynomial` (2733–2856) with the field just obtained. Write $x=d_{03}$, $y=d_{12}$, $Y=d_{45}$, and choose $X$ a formal power series square root of the reading on polygon $2$. The first three are polynomials by the expression for $d$. Each square has nonzero constant term, and the four squares there are independent over $\mathbb Q$. For each bar use $c=z/(ab)$, defined in the power series ring, with $c^2=w$ and $abc=z$. Only $x$ has nonzero linear coefficient in the first Fricke equation. Thus the hypotheses hold even if some of the other traces are only series.

For clarity, in a cubic
\[
             U^2+V^2+W^2-UVW=\alpha U+\beta V+\gamma W+\eta
\]
a pair of independent constants forces every pair independent, since the third is integral over either pair. The transformations permuting entries with their coefficients or replacing $W$ by $W'=UV+\gamma-W$ preserve the field generated by the constants and the monic conditions. In particular none can acquire zero constant. If $\gamma\ne0$, $W$ is polynomial and $UV$ is rational with polynomial square, so is polynomial by cancellation in a reduced fraction. If $\gamma=0$, direct expansion preserves the conditions on the squares and the triple product. With half-degrees $0<r\le s\le h$ measured from the squares, equality $s=h$ would leave $UVW$ strictly dominant. When $s<h$ the only possible balance is $h=r+s$. Then $WW'=U^2+V^2-\alpha U-\beta V-\eta$ gives $\deg W'\le2s-h<h$. This is descent on numerical doubled degrees. The half-degrees need no root extraction in a rational function field.

At a constant coordinate $U$, transcendence over the coefficient field ensures $4-U^2\ne0$ and the centered quadratic norm has nonzero right hand side, since multiplying by $4-U^2$ gives a polynomial of degree four in $U$ with leading coefficient one. When a linear term in $V,W$ is present, the other coordinate is polynomial by division of $VW$ and the rational-square argument. When those terms both vanish, a common square-free part for $V^2,W^2$ divides $VW$ and their nonzero constant norm, so is constant. Thus in either case the two linear factors of the translated norm over the algebraic closure are polynomials with constant nonzero product. Their coefficient matrix has full rank, forcing both coordinates constant.

On bar $03$ the right hand side is $x+2$, giving constancy of $x,y$. Over $\mathbb Q(y)$, $X(0),Y(0)$ remain independent since their squares and $y^2$ are independent. The second equation has right hand side $y+2$, so the same descent works. The last product trace satisfies a monic quadratic over constants. The domain of formal series admits only the constant roots of that split polynomial. Consequently the chosen nonconstant basic reading cannot exist. This completes PR-V02(1) implying (3) by either selection proof.

## PR-V07. Arbitrary exterior primes and a direct check on factors

At a fixed geometric input $l$ let $S_{\rm ext}$ denote the exterior ring of even symbols on all slots. Start with an arbitrary ordinary prime $\mathfrak p$ supporting $H^*G'_Z(l)$. It may be inhomogeneous. Parity totalization over the direct sum of all bidegrees commutes with cohomology since cycles and primitives have finite support and the differential shifts by a fixed degree. All multipliers to be localized are even. No fiber at $\mathfrak p$ is taken.

The length reduction of `cl:support` (11071–11200) uses two filtrations. On the original bar one first computes the internal cohomology over a field, then the first bar differential on those graded factors. If the result localized at $\mathfrak p$ were zero, the top length $j$ of a surviving finite cycle could be lowered. Its internal class is closed for the first bar differential. Clear the denominator of a primitive after localization, including any multiplier necessary for equality in the localization. Apply this exterior multiplier to the whole original cycle. The component of highest length uses the ordinary action, since higher components lower length. Subtract the full boundary of an internal cycle at length $j+1$ lifting the chosen primitive. This creates no length $j+1$ component. Remove the remaining internal boundary at $j$ in the same way. Iterating gives a multiplier outside $\mathfrak p$ killing the original class, impossible. On the graded tensor use the relative bar over the vertex symbol rings with a separate copy for each occurrence of a vertex. The same finite top-length argument with just the internal differential shows some relative string term survives. This argument does not presuppose a uniform length bound in any degree.

Here is a direct annihilator check for that string. Expand the vertex diagonals by their ordinary bars, leaving as inputs the graded cohomology factors with zero differential. The polynomial ring of vertex and exterior symbols, together with any indicated commuting extra actions, acts on cohomology of the term. For a vertex either incident action gives the same operator. Indeed on its two-sided bar the alternating sum of insertions of the even symbol in all gaps has boundary the difference of its endpoint actions. The internal adjacent products cancel by centrality in the vertex ring, with the other bars carrying the tensor differential signs. Thus each polynomial involving the two ends of a single input factor can act entirely on that factor when testing a cohomology class.

Choose a class $z$ in the cohomology of this term surviving inversion of $S_{\rm ext}\setminus\mathfrak p$. Extend its annihilator in the full symbol ring to a prime $\mathfrak q$ disjoint from those multipliers by `num:prime`. For each factor the contraction of $\mathfrak q$ to its incident ring supports the factor. Otherwise every entry in that factor of a finite cycle representing $z$ has some annihilator outside the contraction. Multiplying these finitely many elements gives one outside the contraction killing all those entries. Acting at this factor now kills the cycle itself, contradicting the choice of $\mathfrak q$. This proof uses only graded factors and the direct-sum bars for the diagonals. No finite generation or flatness of those factors is needed.

It follows that a polynomial acting locally nilpotently on any such factor belongs to $\mathfrak q$. The field $F$ for PR-V02 is the fraction field of the full symbol ring modulo $\mathfrak q$. It contains $k$ because the proper prime misses all its nonzero scalars. The kernel on $S_{\rm ext}$ is **contained in** $\mathfrak p$. Equality would be too strong. For example the module $k[t,t^{-1}]$ over $k[t]$ survives localization at $(t)$ although multiplication by $t$ is invertible and the fiber there vanishes. With the inverse $v$ adjoined to the symbols the relation $tv=1$ holds, and a prime in this enlarged support contracting into $(t)$ must contract to $(0)$. This is precisely the direction of containment needed for negative modes.

## PR-V08. Simultaneous application and the sewing map

At lines 11228–11291 and 11309–11447 the relevant symbols can be chosen **before** taking the prime of PR-V07. Their indexing and the effects of the localization are as follows.

* At each vertex the two ends of a match band agree by `cl:sweep`(3). The actions at neighboring vertices agree on the intervening Hom by placement at the fixed ends. On each polygon cut at an additional thin identity interval. The lifted data continue around to the same ends. The mate comparison at the short side and the two-end equalities around the long side identify the slot and match readings on the same Hom. This also locates the exterior action on the polygon factor.
* On the localized product term the two self insertions are $P_A$ and $P_B$ on opposite arguments and the exterior insertion is $P_{[A,B]}$ by rim balance. Paired orientation reversal preserves that list. The two arguments can have different pole bounds. Impose zero for each absent mode on its own argument. Their readings agree at the supporting prime by local nilpotence of each difference. If the commuting differences $D_i$ satisfy $D_i^{e_i}v=0$ in a finite list, every product of more than $\sum_i(e_i-1)$ of these differences kills $v$. This gives the polynomial comparison. Localization preserves each commuting locally nilpotent difference by acting on numerators.
* In the same graded factor include an inverse symbol for **every** denominator on the triple. These are honest commuting operators there by `cl:fractions` (10924–11060). For example localizing by a single target operator $L$ also inverts the source operator $R$ since $L^{-1}(L-R)$ is locally nilpotent, giving the geometric inverse on each element. A finite list uses its product, and the cone presentation for the whole list is a directed union on chains and boundary witnesses. The inverse relations hold in the enlarged prime, hence in $F$. The symbol set is countable, and selection of a prime uses finite polynomial expressions. No choice of a new prime for each denominator is allowed.
* Thus the coefficient identities, incidence matches and all the tests hold in a single $F$ with a common Laurent parameter. PR-V02 applies. Its separate ideal $I$ and multiplicative set $S$ were formed only after this field reading. The specialization in PR-V04 or PR-V05 does not have to specialize every class, inverse symbol or scalar of $F$. Those reductions need only the rational polynomial identities, matches, and independence of the four representatives.

Every polygon meets a product bar by the incidence table, so every negative exterior coefficient lies in $\mathfrak q$ and hence in $\mathfrak p$. If an exterior class were killed by no power of one such coefficient, its annihilator would extend to a supporting prime avoiding those powers. This contradiction proves elementwise local nilpotence. It neither asserts a uniform exponent nor bounds the number of nonzero modes on varying arguments.

For lines 11449–11551 add one width tuple at a time. At a positive component $m$ the coefficient $b$ at $-m$ is invertible up to shift in the quotient on **every** new object $z$, since the factorizations killed in the leading-coefficient calculation have smaller total width. An old $z$ already has $H^*D(a,z)=0$. Use the compatible-symbol test again on the pairing over $C$, now with the exterior field $k$. Include the inverse for $b$ on a nonzero quotient factor. Values of $b$ agree along the string by the two-end calculation on the original $C$ Homs. They are zero at the $G'_Z$ factor by the preceding paragraph and invertible on the other factor. This excludes the string and proves the claimed comparison by the quotient triangle. This formulation avoids the false free-letter inference recorded at [PR-L01](support.md#pr-l01-objection-to-crossing-a-free-quotient-letter-and-resolution). The induction on stages uses arithmetic exactness tests for finite chains and primitives. The whole bar is their directed union. The supporting prime was used to disprove a proposed nonzero class at one fixed stage.

Finally, on the actual empty page arguments the sweep series have no negative terms by 9862–9869, so each mixed monomial vanishes. Ordinary joint tests at this point include **all** the prescribed $k$-polynomials on the nine legs. In `ch:target` (18039–18178) the match coends retain the full arguments before passage to the vacuum factors. Width zero on $Y$ alone would not turn every match-band argument into the unit. The ordinary evaluation is justified on the empty page arguments, with the projections and retained slot balances taking the two length-zero representatives there. I checked 15974–16035, 19612–19679 and 19813–19825 for the corresponding ordinary collar and page fractions. The full nine-leg tests descend to the prescribed polygon tests by repetition and include the separate triple fractions. The final comparison at 20405–20439 maps the original two representatives forward, using the inverse of the width equivalence on the restricted side. The linear independence test is on their images. No injectivity of the original localization and no independence claim about a specialization at an arbitrary support prime enters that conclusion.
