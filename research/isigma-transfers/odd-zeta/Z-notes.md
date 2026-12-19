# Research notes on odd zeta values with restricted induction

The [first study](FEASIBILITY.md) is the original mathematical feasibility note of 19 December 2026. The present file continues it. The letters O, S and E refer to the three v1.28.0 manuscripts identified there. [The proof](Z.tex) and [the application record](Z-record.md) use the same editions. The project’s [earlier handoff](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/odd-zeta/READING.md) documents the PA argument and two further estimates. The present target is O, Theorem 1.1, including its explicit cutoff. The estimates for varying coefficients at fixed degree and the elementary tower in the two other articles are separate questions.

## I. The induction issue

The arithmetic assertion can use the graph of a primitive recursive computation. A failure consists of a finite trace with a successful input check and a failed cross product. The real inequality justifying exclusion is not needed in the induction scheme of the target theory. In weak second-order arithmetic one has tables of names for the real quantities, including the whole variable list of zeta values by the bound on a finite tail. The comparison of S uses a fixed number of external limit operations on prescribed lists. Merely finding a primitive recursive modulus for the tails of the period integrals would not deal with these other operations. Conversely, none of the successive dimension reductions for Schanuel is needed here. The flag is defined over a point.

There is a stronger tail statement that follows almost for free once the comparison works. Leave $R=\log_2 K$ a free integer and require $X\ge H$. In a saturated countermodel exclude $X$ nonstandard and $R>I_8(X)$. If no standard $b$ gives a proof for all $X\ge\max(b,H)$ and $R\ge F_8^{[b]}(X)$, add a constant for $b$, demand it exceed every standard numeral and use a countermodel with that bound. Any finite part uses only finitely many lower bounds on the numeral. In the resulting extension $R>I_8(X)$. Thus one may fix the number of iterates at level eight. No numerical estimate for this absolute integer follows from compactness. It is sufficient for the uniform statement that some standard integer works. The original explicit scale of O follows by a different argument on the bounded exceptional inputs, or by splitting directly at standard $X$. For those inputs ordinary truth is taken from the actual argument in O, with the constants of its §6.

## II. Conjugation on the roots

The direct proof with ordered frames in the first study is viable if one counts components by meridian orbits, keeps the ordered frame as a finite étale summand, and checks specialization of idempotents by their ranks. There is a shorter alternative that makes the required continuation maps especially easy to see.

Let $N=2^q$, and use *one* top precision, above every Smith allowance. Let $P$ be the group of maps
$$
 (j,a)\longmapsto (j+t,a+f(j)),\qquad j,a,t\in\mathbb Z/N,\quad f:(\mathbb Z/N)\longrightarrow\mathbb Z/N .
$$
Composition reads $f_{\gamma\delta}(j)=f_\delta(j)+f_\gamma(j+t_\delta)$. Its order is $N^{N+1}$. Denote its translation-in-$a$ subgroup by $B$, the cyclic shift by $x$, and the single-site increment at zero by $y$. The latter and its conjugates give all the generators $y_j$ of $B$. In $\mathbb F_2[B]$ the augmentation ideal has generators $Y_j=y_j-1$ with $Y_j^N=0$, since repeated squaring in characteristic two gives $y_j^N-1$. Every monomial of degree $N(N-1)+1$ contains one such power. The ideal extended to $\mathbb F_2[P]$ has exactly the same vanishing property, by moving the shifts to the right. Its quotient identifies the $B$-cosets, hence is the group algebra of the cyclic group. In that quotient the augmentation ideal dies at degree $N$. Therefore
$$
 \ker(\mathbb F_2[P]\to\mathbb F_2)^{N(N(N-1)+1)}=0.
$$
Here the exponent applies to the ideal. This direct exponent bound avoids induction on the existence of a center in arbitrary group presentations.

Substitute $x-1,y-1$ for the two letters of the length $m'=\max(m,N(N(N-1)+1))$ characteristic algebra, reducing coefficients modulo two. This is a ring map. The loop transports become actual basis elements of $\mathbb F_2[P]$, all distinct. Thus the long permutation cover in S §20 maps to the radical cover, with one pointed map for **each** point in the base fiber. It also maps to all the shorter word covers. The point is that all these maps can be conjugated at once. From the regular cover with chosen point take a loop from that point to the image of a prescribed lift. It realizes, on every radical label, the transported permutation because the conjugated maps are still maps of covers. A single map with a single chosen target point would not by itself identify the permutation on all labels.

Using the long cover as a moving seed would be a serious error. Its truncation can lie above the outer cut. Use only the existing lengths at the analytic gates and take the long cover for the comparison of *central* fibers in the finite field tables. A sufficiently large word cover appears here in a purely algebraic way. Its degree is allowed in the fixed data, with no effect on the number of sheets specified by the packets. Fixing its pointing under the embeddings would have been unjustified.

The arriving index $j'$ is essential. The action on a radical label sends $(j,a)$ to $(j',ua+c(j'))$. Conjugation of a loop gives
$$
 B_{\gamma'}(j')=uB_\gamma(j)+c(j'+um_\gamma)-c(j').
$$
The positive sign on the transported endpoint forces the positive sign in the centered moment shift. For a loop with $m_\gamma=1$, the difference in the moment at order $n$ is a binomial expansion of
$(-2j-1+2u)^n-(-2j-1)^n$. There is no factor of $1/n!$ left modulo two. The restriction on the winding moments kills all powers of $m_\gamma$ other than the first. The matrices can be computed once at width $q$ and reduced for every shorter grade. This bypasses compatibility questions about choosing fresh principal roots at each of many levels.

## III. A single parameter for the word requests

S §19 generates the transverse flags over a variable chart. Its general proof approximates multiplication by base coordinates using logarithmic arc ratios. In the present problem the whole chart is a rational point and there is no base coordinate to approximate. Put
$$
 t=\frac{\log(1+s^2)}{\log(1+s)}=s+O(s^2).
$$
Every input on the arcs is a vector over $\mathbb Q[[t]]$. Use the upper graph line $(1,t)$ alone. Taylor expansion of a transported line through degree $l$ uses the first $l$ terms of the inverse substitution $s=s(t)$, found successively because the linear coefficient is one. The restrictions on outputs consist of rational relations on entire copies of the word tensor, a common augmentation, and membership of tuples in shifted steps of the moving flags. In particular there is no arithmetic map that reads a coefficient in an individual de Rham word.

Let $r=m-1$ be the loss and $R=D_0+m$ the truncation for a requested jet of precision $D_0$. For basis columns $e_i$ and for each divided remainder $g$ use the slots
$$
 y_j(u)=T(t^j u),\quad 0\le j\le R,\quad
 \Delta y_j=y_{j+1}-t y_j .
$$
Use $m$ copies of the graph line and the single-jump flag. The contraction by $(-t,1)$ on each copy kills the leading factor in every term except a term below the required single jump. This forces $\Delta^m y_j=0$. Thus
$$
 y_l=\sum_{a=0}^{\min(l,r)}\binom la t^{l-a}(\Delta^a y)_0 .
$$
In particular $y_R\in t^{D_0+1}$, and the coefficients $C_a e_i=(\Delta^a y(e_i))_0/a!$ give the common operator $\sum_{a=0}^r C_a\partial_t^a$ on the entire prescribed list modulo $t^{D_0}$. To relate a vector $v$ to the slots impose
$$
 T(v)=\sum_{i,l<R} c_{il}\,y_l(e_i)+y_R(g),\qquad
 v=\sum_{i,l<R} c_{il}\,t^l e_i+t^R g.
$$
Only the numbers $c_{il}$ occur on the map side. Separate witnesses $g$ are permitted for all discrepancies. The equalities act between whole copies. In the two sides of the last display $T$ is just projection of an integral lift of a graph column to the indicated slot.

For each moving line $f(s)$ put the $t^j f$ on the list for $0\le j\le r$. The $a$-fold commutator with $t$ of an operator of order $a$ reads $a!C_a$ on $f$, using precisely these tested multiples. Differentiation in $t$ still lowers a moving step by at most one, since $ds/dt$ is a unit. After scalarity and the augmentation test, subtract the common derivative with its coefficient on the left. The step test and every augmentation remain valid. Repeat at reduced precision, always computing on the original inputs. For a fixed lift of the desired line all derivatives of positive order vanish. The same scalar at order zero on the entire sum is essential. Independent scalars per monomial could enlarge the line to the entire support of the input polynomial.

The word truncation must be strictly larger than the loss. Separate slopes at the two ends are also essential. For example, if only one end moves then right multiplication by a letter can satisfy a loss-one line test without being scalar. The finite rank argument treats the original arc parameter $s$ and a common matrix with coefficients in $s$, obtained by substituting $t=t(s)$. These substitutions are independent of the slopes.

## IV. Numerical checks that affect the proof

* A monomial with exponent $2D$ in a zeta variable occurs on multiplying $P_0(t,x)P_0(-t,x)$. Using only $\prod a_n$ in place of $\prod a_n^2$ in the normalizer could leave a denominator. For $P_0=x_3^D$ the factor in the denominator is $a_3^{2D}$.
* For a constant polynomial the natural convention $D\ge1$ keeps the normalization positive. For $k=0$, the shift subgroup has rank zero and the interpolation is ordinary cyclotomic interpolation. The auxiliary word factors and the single line still exist.
* For a basis matrix $L'$ of the output lattice, its image modulo two need not have the same rank as the abstract quotient. For example the coordinate inclusion of $2\mathbb Z$ has zero image modulo two. The determinant applied to a joint source grade is $\det(e_i)_i\det L'$. Count its valuation twice for the two real copies.
* A uniform packet choice requires $q_*+1$ packets and every grade at once. The height budget charges each rational call, never an integer lift of a test row modulo $2^w$. The latter would have the wrong size for the initial format. The shift $u^{d+M_0}$ acts on both target and source. Dropping it on just the target changes the transported row.
* On the measured output the row extracting the sum of coefficients of pure powers of $T$ has norm at most $\sqrt{d+1}K^{-(C_0-1)d}$ if the scalar gauge is $K^{-C_0d}$. This is a local comparison after evaluation. Its reference step may be at zero, because the source has no positive reference step once twists are suppressed. Keeping $C_0d$ as in O gives the more conservative bound $2B_0+4C_0d$. The actual target in the arithmetic image operation is cold.

The main new proofs are the finite shift-group calculation and the one-parameter difference calculation. The arithmetic comparison and the conservation argument are used from the linked project texts. The source and findings record describes the scope of the checks.

## V. Sign, precision and remainder tests

At width $N=32$, take $n=3$. In $yx$ the rightmost loop acts first. The second increment occurs only at the label $j=31$, so the moment is $(-63)^3\equiv1\pmod {32}$. Reversing the order gives the label $0$ and moment $(-1)^3\equiv31$. To test the conjugation formula, take $u=3$, $j'=3j+1$ and the formal endpoint correction $c(j')=\mathbf1_{j'=0}$. For the loop $x$ the conjugated increment is $\mathbf1_{j'=29}-\mathbf1_{j'=0}$. Its moment is
$$
 (-59)^3-(-1)^3\equiv 5^3+1\equiv30\pmod {32}.
$$
Changing the sign gives $2$. Putting the correction at the departing index $j=0$ would put its support at $j'=1$ and give $3^3-(-3)^3\equiv22$. This calculation tests a permutation identity. It requires no Galois automorphism realizing the trial permutation.

For loss one the equation $\Delta^2 y=0$ gives
$$
 y_2=2ty_1-t^2 y_0,\qquad y_3=3t^2y_1-2t^3 y_0.
$$
With $y_0=0$, $y_1=1$ the second output has order exactly two. This is why a remainder at index $R$ may be discarded only after allowing the loss $m-1$. The congruences for the commutators use all multiples on the original prescribed list.

The small circle estimate in the first study is superseded by the estimate in the proof of the period formula. For a circle of radius $e^{-A}$ with $A\ge8$ there are **two** missing radial tails, and the returning stem has angular displacement. An upper bound for a single tail in degree $j$ is
$$
 \int_A^\infty e^{-v}(v+2\pi)^j\,dv/j!
 =e^{-A}\sum_{\ell=0}^j(A+2\pi)^\ell/\ell!.
$$
The circle costs at most $4\pi e^{-A}(A+2\pi)^j/j!$. Since $A+2\pi\le2A$, a bound covering both tails and the circle for every $j\le m$ is $(16+2(m+1))2^m e^{-A}A^m$. The one term $A^{m+1}/(m+1)!$ in the exponential gives a sufficient cutoff $A>(16+2(m+1))2^m(m+1)!\,2^p$ at precision $2^{-p}$. The use of this larger expression preserves the original argument with a simultaneous modulus for the entire word table.

