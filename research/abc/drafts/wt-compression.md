# A finite elimination with a single exponential degree bound

16 December 2026, Pacific time. Working proof, open for adversarial checking.

The source for the qualitative derivative ideal is the last-slot argument in OpenAI's Vojta manuscript, lines 3394–3532. I combine this with the reduction and coefficient extraction underlying Alpöge project 11, in particular `P/AbcPolynomialMethod/DerivativeIdealElimination`. An advantage of the combination is that a bound on the auxiliary prime is immaterial. Finite generator reductions can therefore be performed twice, with a simple polynomial filtration and no general theory of prime or maximal ideals.

## WT-C01. Statement and conventions

Work with two length-$s$ Witt vectors over $\mathbb F_p$, $s\ge2$. Write $x=(x_1,x_2)$ for the bases, $Y=(Y_1,\ldots,Y_m)$ for the other $m=2(s-1)$ slots, $w_i=p^{j_i}$ for their weights and $P=p^{s-1}$. Use the invariant Hasse operators $D^\alpha$ of `witt.tex`. Suppose $F\ne0$ is weighted homogeneous of degree at most $\gamma=2AP$, $A\ge1$ integral. For sufficiently large primes $p$, depending only on $s,A$, we claim
\[
  0\ne B(x^P)=\sum_{\mathrm{wt}(\alpha)\le 3sP} R_\alpha D^\alpha F,
 \qquad
 \deg B\le C,\quad \mathrm{wt}(R_\alpha)\le CP,
 \qquad C=(m+4)2A\,[m(2A+1)]^m .
\]
All polynomials here are over $\mathbb F_p$. For $A=s^6$ and $s\ge 2^{10}$ one can use $C\le L=2^{s^2}$ by taking binary logarithms and bounding each factor separately. The Hasse operators are the coefficients of Witt translation and compositions are linear combinations of operators of the summed weight. Applying an operator of weight $b$ to an identity in a derivative ideal increases the needed weight cutoff by at most $b$, by the product rule.

## WT-C02. Existence without a degree bound

Let $U$ be the list of $D^\alpha F$ of weight of differentiation at most $3(s-1)P$. Then $(U)$ contains a nonzero polynomial in the bases. In particular $(U)=1$ over $\mathbb F_p(x)[Y]$.

Here is the proof with the prime dependence specified. Prepare $2(s-1)+1$ factors starting with $a=2A$ and updating $a\leftarrow a(1+a)$. Take $p$ larger than their sum. In a current length $d\ge2$, let $P'=p^{d-1}$ and suppose the current nonzero polynomial has degree at most $aP'$. Eliminate its two last slots successively. For a slot $y$ with penultimate slot $z$, the first derivative for a penultimate increment is
\[
                    T=\partial_z-z^{p-1}\partial_y,\qquad T^p=\partial_y .
\]
Indeed adding an increment in the last two slots adds just by the length-two law there, by additivity of shift and the decomposition into pure slots. The displayed $T$ follows by taking the coefficient linear in the increment. Its $p$th iterate is a derivation by the binomial formula. Its values on the variables give the identity, since $-(p-1)!=1$ by inverse pairing in $\mathbb F_p^\times$.

If the current degree in $y$ is $r\le a<p$, its polynomial $G$ and $TG,\ldots,T^rG$ form a basis in $y$-degrees at most $r$ over the fraction field of the remaining slots. Otherwise the span up to the first dependence is stable under $T$, since $T$ preserves the coefficient field and satisfies the product rule there. This span contains all $\partial_y^iG$ for $0\le i\le r$, independent by their distinct degrees. The coefficient determinant is nonzero, is independent of $y$, and is in the ideal of those $T^jG$ by adding the other columns weighted by $y^i$ into the first. It has degree at most $(r+1)aP'$ and costs at most $aP'/p$ in additional derivative weight. The two eliminations together cost at most $P'$. The second does not reintroduce the first slot.

For the resulting polynomial $H$ on the shorter tuple $Z$, write $H=\sum_I Z^I H_I(Z)^p$ with $0\le I_i<p$. In the increment ring modulo the individual $\Xi_i^p$, the monomials $(Z+\Xi)^I$ in the Witt sum form a basis over the old variables. Indeed the coordinate differences $(Z+\Xi)_i-Z_i$ are triangular in $\Xi$ with diagonal one and zero constant term. They and their inverse preserve the truncation ideal by Frobenius. Translation by the ordinary coordinates $Z_i$ after this change gives an invertible triangular matrix on the bounded monomial list. Since $H_I(Z+\Xi)^p=H_I(Z)^p$ in this quotient, each $H_I^p$ lies in the ideal of derivatives of $H$ with weight through $2(P'-1)$. Choose a nonzero one. Its root has weight at most $aP'/p$ with the updated factor $a$. Continue at length $d-1$. Raising the resulting identity to the $p$th power replaces $(D^\beta H_I)^p$ by $D^{p\beta}(H_I^p)$, using coefficient extraction. The cost at one length is at most $3P'$, plus $p$ times the shorter cost. At length one the polynomial already uses the bases. This proves the assertion. The huge factors used in choosing $p$ have no further role in the desired degree bounds.

## WT-C03. Two finite reductions

Let $k$ be an infinite field inside $k'$, and let $E$ be the $k'$-span of a list of $b$ polynomials in $d$ variables over $k'$. Write $E^j$ for the span of $j$-fold products and $E^0=k'$. The following reduction uses only $k$-linear changes of the list. If $b>d$, express some polynomial dependence of the list over $k'$ by counting. Products of powers with each exponent at most $D$ number $(D+1)^b$ and have degree at most $Dbr$ for a common degree bound $r$. For large $D$ they are dependent by the upper dimension bound $(1+Dbr)^d$. For a nonzero relation of degree $h\ge1$, choose scalars $c_1,\ldots,c_{b-1}$ in $k$ for which its top part at $(c_1,\ldots,c_{b-1},1)$ is nonzero. Dehomogenizing the top part preserves nonvanishing as a polynomial, and the grid of $h+1$ distinct values per variable suffices by the univariate root bound.

Replace the list $e_i$ by $e_i-c_i e_b$ for $i<b$ and drop $e_b$. Substitution into the dependence gives a monic relation for $e_b$ after division by its scalar leading coefficient. All terms have total degree at most $h$ in the new generators together with $e_b$. Thus the reduced span $E'$ satisfies
\[
                  E^h\subseteq E'E^{h-1}+\sum_{j<h}E^j .
\]
Repeating to at most $d$ entries gives the same assertion for an integer $n\ge1$ in place of $h$. Indeed relations with indices $h,h'$ compose with index $h+h'-1$. Apply the first relation repeatedly to obtain $h'$ factors from its reduced span on all terms still of that full length, then apply the second. For an initially short list use $n=1$. When all original entries are $z$ times polynomials independent of $z$, retaining the term of $z$-degree $n$ removes all shorter products. This observation will be used in the second reduction.

## WT-C04. An eliminant of high multiplicity

Put $k=\mathbb F_p(t)$ for one dummy indeterminate, $k'=k(x)$, $R=k[x,Y]$ and let $J$ in $R$ be generated by derivatives of $F$ through $(3s-2)P$. Let $\tau$ be Witt translation by increments of bases zero and other slots $\Theta_i$, fixing all coefficients and the bases. It extends to $k'[Y,z]$, fixing $z$. By homogeneity and the zero law, $\tau Y_i=\Theta_i+$ terms of strictly smaller $\Theta$-weight. The simultaneous weight in the old and increment slots is unchanged. For each $u\in U$ the coefficients of $\tau u$ through $\Theta$-weight $P$ belong to $J$, by composition.

Set $g=(2A+1)P$, $a_i=g/w_i$. Apply WT-C03 to the following list over $k'$ in $m+1$ variables $Y,z$,
\[
                   Y_1^{a_1},\ldots,Y_m^{a_m},\quad zu\ (u\in U).
\]
Eliminating only trailing entries gives $Y_i^{a_i}+zv_i$ and $zv_0$, with $v_i,v_0$ all $k$-linear combinations of $U$. Keep the index $n$ in WT-C03. Work first over $k'[Y,\Theta,z]$ modulo the ideal $I$ of
\[
             G_i=\Theta_i^{a_i}+z\tau v_i,\qquad G_0=z\tau v_0 .
\]
For $b\ge0$ let $\mathcal F_b$ be the $k'[Y]$-module spanned by
\[
       \Theta^\beta \prod_{j=1}^h z\tau u_j,\qquad
       u_j\in U,\qquad \mathrm{wt}(\beta)+gh\le b .
\]
These modules are multiplicatively filtered. Their union is the whole ring since $1=\sum A_u u$ over $k'[Y]$ gives $z=\sum(\tau A_u)z\tau u$. Modulo $I$, we have $\tau E\subseteq\mathcal F_g$ and $\tau E'\subseteq\mathcal F_{g-1}$ for the two spans, using $\tau(Y_i^{a_i})-\Theta_i^{a_i}$ of smaller $\Theta$-weight. Hence $(\tau E)^n\subseteq\mathcal F_{ng-1}$ in the quotient.

If $b\ge(n+m)g$, each term of assigned weight exactly $b$ has at least $n$ blocks of the types $z\tau u$, $\Theta_i^{a_i}$ by division with remainder in each exponent. Replace the latter by $\tau(Y_i^{a_i})$ modulo smaller assigned weight. The previous inclusion then shows that $\mathcal F_b$ modulo $I$ equals $\mathcal F_{b-1}$ modulo $I$. Consequently a finite list, including 1, generates the quotient as a $k'[Y]$-module. Express multiplication by $z$ on these generators by a square matrix. Taking the adjugate of $z$ times identity minus the matrix gives a monic polynomial in $z$ annihilating 1 modulo $I$. Clear denominators in this polynomial and its ideal representation. We obtain
\[
     M(z)\in R[z]\cap (G_0,G_1,\ldots,G_m)R[\Theta,z]
\]
with nonzero leading coefficient in $k[x]$.

Now take the quotient by $G_1,\ldots,G_m$ alone over $R[z]$. It is free on the monomials $\Theta^\beta$, $\beta_i<a_i$. To see this replace $\Theta_i^{a_i}$ by $-z\tau v_i$. Each replacement lowers $\Theta$-weight since $\gamma<g$ and does not raise the simultaneous weight in old slots and increments. Reduction is unique by induction on $\Theta$-weight. If two different indices are available the indicated blocks are disjoint, and replacing both in the two orders gives the same expression before further reduction. The linear normal form therefore kills every monomial multiple of each relation, as required.

Write $D=\prod_i a_i$, and take $N(z)$ the determinant of multiplication by $G_0$ in this free quotient. It divides $M^D$, since there $M$ is a multiple of $G_0$. In particular $N$ is nonzero and its leading $z$-coefficient $R_*$ lies in $k[x]$ by additivity of degree in $Y$ on nonzero products. Column $\beta$, row $\beta'$ has old-slot weight at most $\gamma+\mathrm{wt}(\beta)-\mathrm{wt}(\beta')$. Summing along a permutation gives $\deg R_*\le\gamma D$.

In every row with $\mathrm{wt}(\beta')\le P$, every entry belongs to $J[z]$. This holds before reduction for the columns $G_0\Theta^\beta$, and each subtracted multiple of $G_i$ has the same property by the low-weight coefficients of $\tau v_i$ and $g>P$. Thus $R_*\in J^\rho$ with
\[
        \rho=\#\{\beta:\mathrm{wt}(\beta)\le P\}
          \ \ge\ \prod_i \frac P{m w_i}.
\]
All these exponents already satisfy $\beta_i<a_i$. The bound follows by putting $\beta_i\le P/(m w_i)$ independently. In particular
\[
                \deg R_*\le 2AP\,[m(2A+1)]^m \rho .
\]

## WT-C05. Removing the multiplicity

Apply WT-C03 over $k$ to $z$ times the displayed generators of $J$ in $m+3$ variables $x,Y,z$. The top $z$-degree observation gives $J^{h_0+j}\subseteq (J')^j$ for every $j\ge0$, with $h_0=n'-1$ for the new reduction index $n'$ and $J'$ generated by at most $m+3$ $k$-linear combinations of the original generators. Indeed $J^{n'}=J'J^{n'-1}$ can be used repeatedly. Take a power $q$ of $p$ greater than $h_0+\rho$ and $l=\lfloor (m+4)q/\rho\rfloor$. Since $l\rho\ge h_0+(m+3)q$, we have
\[
  R_*^l\in(J')^{(m+3)q}\subseteq
  (G_\alpha(x^q,Y^q):G_\alpha=D^\alpha F,\ \mathrm{wt}(\alpha)\le(3s-2)P).
\]
Every such product has $q$ copies of some reduced generator, and its $q$th power is a $k$-linear combination of the indicated polynomials since the original derivatives are over $\mathbb F_p$.

Choose one residue class of the exponent tuples modulo $q$ on which the left side has a nonzero term. Project onto these exponents and send $\beta+q\nu$ to $\nu$ for the chosen least residues $\beta$. This linear map commutes with multiplication by $G_\alpha(x^q,Y^q)$ if that multiplier is changed to $G_\alpha(x,Y)$ on the output side. We obtain a nonzero base polynomial of degree at most $l\deg R_*/q\le CP$ in $J$. No extraction of coefficient roots in $k$ has occurred. Clear $t$ denominators and take a coefficient of $t$ with nonzero left side. This gives membership over $\mathbb F_p$.

Retain a nonzero homogeneous part, possible since $F$ and its derivatives are homogeneous. Choose a componentwise maximal pair $r$ among residues modulo $P$ of its occurring base exponents. Apply the Hasse derivative in just these base directions with index $r$. On the left, expansion by Frobenius shows that the only surviving terms have residues exactly $r$ and each simply loses $r$ from its exponent. The result is nonzero of the form $B(x^P)$. On the right, derivative weight rises by at most $2(P-1)$, giving the asserted bound. Retaining only the matching homogeneous part in the identity bounds all multiplier degrees as claimed.

Every ideal inclusion here admits a proof by finite coefficient combinations. Spans and modules may be read as predicates on coefficient lists. The needed witnesses in a finite family of such predicates can be combined by induction on the length of the family. Rational functions are pairs of polynomial lists with a nonzero denominator and equality by cross multiplication. These observations also apply to the filtration stabilization, the matrix on a generating family, and coefficient extraction with arities and weights variable in PA.

