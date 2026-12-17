# 164. Monochromatic finite sums and products in PA

## Result and method

**Claim at the level of an informal proof.** PA proves the following single sentence. For all positive integers $r,m,q,D$ and integers $R\ge2$ there is $N$ such that each map $[N]\to[r]$ admits $m$ positive multiples $a_1,\ldots,a_m$ of $q$ with

$$
a_1>R,\qquad
a_d>R\left(\sum_{j<d}a_j+\prod_{j<d}a_j\right)^D\quad(2\le d\le m)
$$

and all their nonempty subset sums and nonempty subset products in **one** color class of $[N]$. The two subset maps are injective and their images intersect exactly in the singletons. Here $[n]=\{1,\ldots,n\}$. One may round real separation requirements up to integers before using this sentence.

I give a reduction of the proof in [*Monochromatic finite sums and products in the positive integers*, §§2–8](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/build/sections) (denoted H) to arithmetic. The sentence above is its finite-interval corollary with integer parameters. I use H as a guide to the construction. I prove the calculations used here, including those with the same conclusions as in H. The argument also includes proofs of the versions of the inverse, distribution, concatenation and recurrence results used below. The cited preprints indicate origins and points of comparison. The [verification record](../verification/164.md) gives the applications, changes from earlier drafts and checks of the arithmetic uniformity. This is an informal paper argument. The use of finite concatenation and the quantitative inverse theorem is also suggested by [Yao Xu's guide to the Lean project](https://github.com/cadamcat/hindman-sums-products-lean4/blob/main/docs/mathematics.md).

Section 1 reduces the theorem to two finite estimates. Sections 2–5 obtain the first by sampling divisors and approximating color classes. Sections 7–11 obtain the second by forcing simultaneous returns for those approximations. Section 6 supplies the common tools from higher-order Fourier analysis. Its inverse argument is used in §5 and in the density input to §7. Its distribution argument is used in §§7 and 10. The finite word argument of §8 is independent of those tools.

The logical rules throughout are important.

* Use PA on finite tables. An eventual estimate is a formula with rational precision, an integer threshold and universal quantification over larger sizes and all permitted **finite** data. A fixed finite list may have arbitrary coded length. One takes a maximum of thresholds by arithmetic induction. Constants need no recursive rate specified in the statement.
* For the one compactness argument below work in $\mathsf{ACA}_0$. Induction on a variable height will always have a fixed arithmetic formula, possibly with **already chosen** set parameters. In particular we never iterate the construction of a convergent subsequence by an input number of jumps. The conclusion is arithmetical, so [AC-1](../verification/conservation.md) gives the PA claim. The same note supplies the finite coding convention AC-2. Alternatively every model of PA expands to a model of $\mathsf{ACA}_0$ by taking the sets definable with number parameters. For each comprehension or induction instance, substituting those definitions gives an arithmetic formula to which the PA axioms apply. Here is why this expansion also gives the implication between provability statements. If PA does not prove the arithmetic conclusion, PA with its negation is consistent. Add constants successively as existential witnesses, each fresh implication preserving consistency by generalizing away the fresh constant in any purported finite contradiction. Enumerate all sentences in this enlarged language, interleaving witness introductions with consistent decisions, choosing the negation when the affirmative choice is inconsistent. Form the model of closed terms modulo provable equality in the resulting complete theory. The truth induction for existentials uses the witnesses. This gives a PA model of the negation. Its definable-set expansion satisfies every axiom used here, contradicting soundness of the two-sorted argument. This last passage concerns ordinary proofs and models in the metatheory.
* The nilsequences used here may be filtered polynomial. In an adapted rational nilpotent group of degree at most $s$, the log is a polynomial whose coefficient of degree $j>0$ lies in $\mathfrak g_j$. We take $G_0=G_1=G$. The observable is Lipschitz. Complexity bounds control a finite list of rational presentations and the sup and Lipschitz norms. There is **no** bound on the orbit coefficients. Products, changes of progression index, and clipped sums work in the same degree. Below I detail the numerical coding and which inverse and distribution results suffice. This convention avoids needing a uniform linearization theorem.

## 1. The two estimates that suffice

Use the following conventions, as in H §2. For nonempty index sets $T<U$ means $\max T<\min U$. Subscripts on lists denote products. A block is $B=T\cup\{i\}$ with $\varnothing\ne T<i$. Write

$$
\mathcal E_B=\{P\cup\{j\}:\varnothing\ne P<T<j<i\}.
$$

A chain has $T_1<\cdots<T_m<i_1<\cdots<i_m$. All earlier blocks belong to the later block's $\mathcal E$.

There is a number $n(m,r)$ such that for any $x_1,\ldots,x_n$ all nonempty subproducts of some chain of block products are monochromatic, provided all subset products are colored. Here is a PA proof. Inside a sufficiently long interval obtain a list of length $h$ whose subset-sum colors depend only on the first participating index. Induct on $h$. Take a monochromatic progression $x,x+d,\ldots,x+Ld$ by finite van der Waerden, with $L$ sufficient for $h-1$. Put $x$ first and use the induction on the coloring of $d,2d,\ldots,Ld$. Take $h=r(m-1)+1$ and thin to $m$ matching singleton colors. Write $F$ for this interval bound. By successive finite Ramsey for sizes $1$ to $2F$ thin the index set of products to $2F$ indices on which color depends only on size. Apply the sum result to the colors of sizes $2u$ for $u\in[F]$. For the resulting sizes $2u_j$, use $2u_j-1$ successive indices for each tail, then $m$ pivots. This proves the assertion. The elementary finite Ramsey induction and a finite proof of van der Waerden (also a consequence of the word argument below) suffice.

For specificity, finite Ramsey for $d$-subsets with $c$ colors and desired size $u$ follows by induction on $d$. At $d=1$ use $c(u-1)+1$ points. For $d>1$ choose $v$ sufficient for $d-1,c,u$. Select $v$ points in increasing order, keeping an unused reservoir to their right. Each time fix the color of every newly completed $(d-1)$-subset extended by one point of the reservoir, thinning it by a factor at most $c$ per subset by pigeonhole. At most $2^v$ thinnings are needed per selection. A sufficient initial size follows by starting at $1$ and iterating $z\mapsto 1+c^{2^v}z$ backwards through $v$ selections. The $(d-1)$-subset colors are defined even at the final point. On the homogeneous $u$ points for those colors each $d$-tuple reads the color of its first $d-1$ entries. Vacuous subset sizes need no thinning.

For a large integer $w$ put $W=\prod_{p\le w}p$ over primes. The variables $t_i$ are independent with laws

$$
\mu_i(y)=Z_i^{-1}y^{-1}1_{X_i\le y<X_i^2,\ (y,W)=1}.
$$

The scales $h_i,M$ are $w$-smooth multiples of $W^w$, $h_B\le M$, $h_A/h_B\in W^w\mathbb N$ for $A\in\mathcal E_B$. The interval length $H_i$ is divisible by $M$ and dominates every fixed power of $2+M+\prod_{j<i} X_j$. Likewise $\log X_i$ dominates powers of $H_i$. Domination of powers means that for each fixed integer $D'$ the ratio to the $D'$-th power tends to infinity. In a uniform estimate a single large integer $A$ may demand $w\ge A$ and each of the indicated dominations with exponent and ratio at least $A$. This gives an arithmetic quantifier for passing to increasingly separated finite instances. Powers of two suffice for $X_i$. In particular every fixed positive rational multiplier poses only finitely many denominator conditions. Set

$$
\nu_B(y)=\mathbb E_{\sigma=t_T}\sigma 1_{\sigma\mid y}.
$$

Every occurrence of a weight gets independent sampling when expanded. Models $S_{B,a,c}$ have values in $[0,1]$ and on each interval $[kH_i,(k+1)H_i)$ and residue modulo $M$ are nilsequences in the progression index, with the finite codes of §6. Only finitely many cells will be read. Elsewhere extend by zero on whole unused cells.

We will prove the following estimates with ordinary eventual quantifiers, allowing any finite coloring table long enough to include the arguments used. The order of choices is part of the estimates.

1. **Prediction.** Fix $m\ge2$. There is $s=s(m)$. For any $n,r$, finite lists $\mathcal B\subset\mathbb Q_{>0}^n$, $\mathcal A\subset\mathbb Q_{>0}$ containing all $b_B$, and rational $0<\tau<1/4$, $\eta>0$, one can choose the scales and models of degree $\le s$ with one complexity bound independent of $w$ and of the coloring. For each $B,a,c$ the probability of
   $\chi(h_Bat_B)=c$ and $S_{B,a,c}(t_B)\le2\tau$ is at most $3\tau+\eta$.
   For each chain, $b\in\mathcal B$, color $c$, put $c_d=h_{B_d}b_{B_d}$, $f_d(y)=1_{\chi(c_d y)=c}$, $S_d=S_{B_d,b_{B_d},c}$, $\nu_d=\nu_{B_d}$ and
   $L_J(z)=\sum_{j\in J}(c_j/c_{\max J})z_j$. Let $U(z)$ indicate that all nonempty subset products of $(c_jz_j)$ have color $c$. Then, writing $z(t)_d=t_{B_d}$,

$$
\left|
\mathbb E_{z\sim\otimes_d\mu_{i_d}}
U(z)\prod_d \nu_d(z_d)
\prod_{|J|\ge2}(f_{\max J}\nu_{\max J})(L_J(z))
-
\mathbb E_t U(z(t))\prod_{|J|\ge2}S_{\max J}(L_J(z(t)))
\right|\le\eta.
\tag{1}
$$

2. **Alignment.** For $n,r,s$ choose the two lists and $\delta>0$ **before** the tolerances and model complexity. For any subsequently fixed complexity and $\tau>0$, eventually with probability at least $\delta$ there is a single $b\in\mathcal B$ such that for every block $B$, color $c$ and $D'\subseteq\mathcal E_B$ we have

$$
S_{B,b_B,c}(t_B)>2\tau
\quad\Longrightarrow\quad
S_{B,b_B,c}\left(t_B+\sum_{A\in D'}\frac{h_A b_A}{h_B b_B}t_A\right)>\tau.
\tag{2}
$$

An arbitrarily small loss in the final $\delta$ is included in this statement. It suffices to prove alignment for finite instances with all the separation ratios tending to infinity, uniformly for the master choices below.

**Deduction.** Fix $n,s$, then the lists and $\delta$. Let $C$ count calibration events, $K$ count chain, scale and color choices. Choose $C(3\tau+\eta)<\delta/2$ and $K\eta<\delta\tau^{2^m}/4$. On good calibration and alignment, apply chain selection to $x_i=h_i b_i t_i$ for a witnessing $b$. The centers in this chain exceed $2\tau$, hence all shifted factors exceed $\tau$. Summing the right-hand model counts in (1) gives at least $\delta\tau^{2^m}/2$. Some left-hand weighted count is positive. A tuple in its support gives $a_d=c_dz_d$, with all the required colors. The $c_d$ are divisible by $q$ eventually since $h_{B_d}$ is a multiple of $W^w$. Separation follows from $X_{i_d}\le a_d\le C_0 M X_{i_d}^2$ and scale domination. Cancel common summands or factors to see injectivity. At equal greatest index $j$ a sum is less than $2a_j$ and a nonsingleton product at least $2a_j$. At different greatest indices separation decides the comparison.

All this uses a finite $N$. Pick one sufficiently late $w$, take the maximum over the finitely many master sublists of the integer arguments of all product masks, calibration events and sum factors on their finite supports, and enlarge to include all subset products in the selection. Extend a given coloring by a dummy color from $[r]$ elsewhere for auxiliary calculations. This maximum is independent of the coloring. The case $m=1$ just requires a sufficiently large multiple of $q$.

A uniform generator for the least admissible $N$ may simply test $N=1,2,\ldots$. For each candidate test all $r^N$ maps and all tuples in $[N]^m$ with the stated predicates, reading a color only after range checks. This is a bounded test at every candidate. The existence argument supplies termination. We give no practical bound on the search length.

## 2. Arithmetic sampling without prime distribution limits

We prove the sampling estimates needed here. Compared with H §3 the residue laws of the prime variables satisfy a weaker conclusion, which matters when the number of prime slots and the moduli vary.

**Prime majorant.** For every sufficiently large integer $Y$, the number of primes in $[Y,2Y)$ is $\gg Y/\log Y$. Indeed, central binomial coefficients give $\vartheta(x)=\sum_{p\le x}\log p\le2x\log 2+O(\log^2 x)$ by repeated halving. In $\log{2Y\choose Y}\ge 2Y\log 2-\log(2Y+1)$ all terms from prime powers with exponent $\ge2$ cost $O(\sqrt Y\log^2 Y)$, and primes in $(2Y/3,Y]$ give no first-power term. Subtract the bound for $\vartheta(2Y/3)$ to obtain the claim. Consequently the harmonic mass diverges when consecutive dyadic ranges are added.

For $Q\le\sqrt Y$ and a reduced residue, the number of these primes in the class is $\ll Y/(\phi(Q)\log Y)$. Here is the needed upper sieve. Put $X=Y/Q$, $z=\lfloor X^{1/8}\rfloor$. Index by squarefree $d\le z$ coprime to $Q$. Put $G=\sum_d 1/\phi(d)$, $y_l=\mu(l)/(\phi(l)G)$ with $\mu$ the Möbius function and $\lambda_d=d\sum_{d\mid l}\mu(l/d)y_l$. Then $\lambda_1=1$, $|\lambda_d|\le d$. Count all integers in the class weighted by $(\sum_{d\mid n}\lambda_d)^2$. The main term is

$$
X\sum_{d,e}\lambda_d\lambda_e/[d,e]
=X\sum_l\phi(l)y_l^2=X/G
$$

by expanding the gcd and inverting. The error is $O(z^4)$. Grouping reciprocals by radical gives $G\ge\sum_{n\le z,(n,Q)=1}1/n\ge(\phi(Q)/Q)\sum_{n\le z}1/n$, the last inequality by removing primes one at a time. This proves the bound. All logarithms in these order estimates can be bounded by finite harmonic sums or rational approximations.

Thus one harmonic prime in a dyadic interval has law modulo $Q$ **dominated by an absolute constant times** uniform on units. The same holds for a mixture of such intervals. For $k$ independent slots one pays a single factor $C^k$ for the entire joint CRT law. We will apply this only to nonnegative excesses or small exceptional probabilities.

**Scales.** Use a master size $N_0$ to be specified in §5 below. Set $h_j=W^{w2^{N_0-j}}$. The first differing index decides a ratio of products. For the finitely many nonzero polynomial tests in §3 below choose $e_0$ so that for independent uniform units modulo $W^{e_0}$ the probability of $p^{e_0}\mid D$ for some test and some $p\le w$ is $\le1/w$. This uses only finite arithmetic. In one variable of degree $d$ with some coefficient of valuation $<a$, choose $b$ with $d/\phi(p^b)$ small. Values in $d+1$ distinct classes modulo $p^b$ cannot all vanish modulo $p^e$ for $e>a+b{d+1\choose 2}$, by the Vandermonde determinant. For several variables first bound the probability that a chosen nonzero coefficient vanishes modulo $p^a$ by induction. The one-variable argument is then uniform on the complement. Take a maximum over primes and tests.

Choose $M$ a power of $W$ absorbing all the smooth bounds including $W^{e_0+1}h_Ba\mid M$ when these multipliers are integral. At gap $l$ set

$$
V_l=2+M+\prod_{j<l}X_j^2,\qquad Q_l=W^{e_0}\prod_{w<p\le V_l}p .
$$

Take a prime pool consisting of complete dyadic intervals from $P_l^-\ge\max(Q_l^2,wV_l^w)$ up to $P_l^+$ with harmonic mass $S_l\ge wV_l^w$. Use probability $1/(pS_l)$. Take $R_l\ge w(P_l^++V_l)^w$ a common multiple of $M$, the earlier gap lengths and $M|D(\mathbf p)|$ for every required nonzero value in this pool. Take $X_l$ a power of two with $\log X_l\ge wR_l^w$. All these choices are by arithmetic induction. The maximal atom bound $1/(P_l^-S_l)$ and the polynomial grid root bound handle exact coincidences and zero values. The prime majorant transfers the $e_0$ bound with a fixed factor. All constants may depend on fixed lists.

Two independent nonzero polynomial values on disjoint prime tuples have relatively prime parts above $w$ with probability $1-o(1)$, uniformly over the dyadic ranges. This is the rough coprimality argument in H §3. First omit variables not occurring. Constant nonzero polynomials have no prime factors above $w$ eventually. Otherwise take a variable of largest endpoint in each polynomial. A common prime dividing a leading coefficient divides that coefficient and the other polynomial, so induction on the total number of variables discards this event. Write $Y_0$ for the smaller of these two main endpoints. For $w<p\le\sqrt {Y_0}$ the two root tests off the leading-coefficient exceptions cost $O(p^{-2})$ by the majorant. The tuple with endpoint $Y_0$ has a nonzero value of size $Y_0^{O(1)}$ so only $O(1)$ larger prime divisors. At the other endpoint $Y\ge Y_0$, test each by the same majorant if $p\le\sqrt Y$, and otherwise by bounding the number of integers in each root class by $Y/p+1$, at cost $O(\log Y/\sqrt Y)$. Exact zeros have vanishing probability. This also works after conditioning on any events of probability tending to one.

**Base law and divisor moments.** Write $\theta_W=\phi(W)/W$, put $X=X_i$ and take $k$ coprime to $W$. A class modulo $k$ restricted to $W$-units splits into $\phi(W)$ classes modulo $kW$, by the inverses given by the Euclidean algorithm. Each has interval count equal to length divided by the modulus up to one. Multiplying the resulting prefix count by the final reciprocal and adding the preceding counts times successive decreases of the reciprocals gives, for $1\le A<B$,
$$
\sum_{\substack{A\le y<B\\ y\equiv a\bmod k\\(y,W)=1}}\frac1y
 =\frac{\theta_W}{k}\log(B/A)+O(\phi(W)/A).
$$
In particular $Z_i=\theta_W\log X+O(\phi(W)/X)$ and each residue probability differs from $1/k$ by $O(W/(X\log X))$. The joint error in total mass is bounded by the sum of the coordinate bounds, each multiplied by its number of classes, by telescoping product laws.

Use the sum of absolute masses as the norm of a signed finite measure. Translation through $h\in W\mathbb Z$ costs twice the original mass between $X$ and $\min(X+|h|,X^2)$, with the upper endpoint omitted. Indeed one may assume $h\ge0$ by translation invariance, and on the overlap the new reciprocal is larger. Thus for $|h|\le X$ the cost is $O(|h|/(X\log X))$. For $k\le X$ the mass of $kY$ with $Y\sim\mu_i$ agrees exactly with $k1_{k\mid y}\mu_i(y)$ on the overlap. Their difference in norm is the sum of the two $W$-unit reciprocal sums on $[X/k,X)$ and $[X^2/k,X^2)$ divided by $Z_i$. This is $O((\log(2k)+Wk/X)/\log X)$. Averaging at $k=\sigma$ gives the product law for $t_B$, as $\sigma\le\prod_{j<i} X_j^2$. Jointly for disjoint blocks the same conclusion follows by telescoping, since their joint law is a product and each comparison measure has mass $1+o(1)$.

Here is the precise weighted calculation used repeatedly. Take $q'$ homogeneous rows with independent divisor draws bounded by $V$, with at most $b$ raw variables each. Require all rows primitive modulo every $w<p\le V$ on a prime-only domain. Pairs have rank two there except possibly when a fixed nonzero polynomial from a finite list in the prime slots vanishes modulo $p$. Denominators are units at these primes. The slots come from gaps with $V_l\ge V$. Base variables, given slots, are jointly uniform modulo the product of the drawn divisors with error $o(V^{-q'})$. On **any** prime-only event $E$ in the domain,

$$
\mathbb E 1_E\prod_u\nu_u(\ell_u)=\mathbb P(E)+o(1).
\tag{3}
$$

Indeed replacing the base law costs $o(1)$. The normalized kernel count factors as $\prod_p\alpha_p$ and each factor is at least one by homogeneity. Write $a_u$ for the valuations, $A,B$ for the largest two (use zeros if missing). For $B=0$ the factor equals one. Otherwise bound $\alpha_p-1$ by $\beta_p=p^{\sum a_u-A-B}-1$ except on a polynomial exception, when use $p^{\sum a_u-A}-1$. This is surjectivity of one primitive row or two rows with a unit minor. Drop $1_E$ from the **upper bound** $\prod(1+\beta_p)-1$ and apply the prime majorant to the entire nonnegative quantity. More explicitly, for each prime the expected normalized product is $p^{\sum a_u}$ divided by the order of the image of the map to the row residue groups. That image has order at most $p^{\sum a_u}$ and at least $p^A$. An invertible minor in the two largest rows makes those two coordinates jointly onto by solving first modulo $p^A$ and projecting one coordinate to the smaller modulus. Define $\beta_p$ by these valuation formulas and the polynomial exceptions on **all** prime-slot values. The majorization is needed only on $E$, whereas nonnegativity holds everywhere.

One can also dominate each harmonic divisor draw by a constant times a finite product law. At $w<p\le X_i^2$ take independent geometric valuations with tail $p^{-a}$, capped above $\log_2 X_i^2$. For an integer in the support this gives probability $y^{-1}\prod_{w<p\le X_i^2}(1-1/p)$. The elementary estimate $\prod_{p\le x}(1-1/p)^{-1}\ll\log(2x)$ follows by comparing with exponents $1+1/\lceil\log x\rceil$. The latter product is at most $1+\lceil\log x\rceil$ by summing the power series over integers and integral comparison. The log of the ratio is bounded since $\sum_{p\le x}(\log p)/p\ll\log(2x)$ by the preceding dyadic upper bound. Finite truncations suffice throughout. This proves domination by an absolute constant for each draw.

Under these product laws the mass at valuation $a$ of a divisor is at most $(a+1)^b p^{-a}$. A polynomial exception has probability $O(1/p)$ on uniform unit slots for sufficiently large $w$. Summing the bound for $\beta_p$ cancels all powers except $p^{-A-B}$ in the good case and $p^{-A}$ on the exception, times fixed polynomial factors in $A,B$. Thus $\mathbb E\beta_p=O(p^{-2})$. Independence across primes under the dominating law bounds the true expected excess by a fixed constant times $\prod_{w<p\le V}(1+C'p^{-2})-1=O(1/w)$. This proves (3) without replacing the probability of $E$ itself by a uniform probability. In particular the cancellation with a centered row $\nu-1$ survives. This is the only joint CRT estimate needed. To see the summability explicitly, at fixed $A\ge B\ge1$ there are at most $(A+1)^{q'}$ valuation vectors. For an individual divisor the weak compositions of its valuation among its factors account for the polynomial factor. The good contribution is therefore bounded by a sum of $(A+1)^{(b+1)q'}p^{-A-B}$ over $A\ge B\ge1$, and the other by the same sum with $O(p^{-A-1})$. Both are $O_{b,q'}(p^{-2})$ by comparison after extracting $p^{-2}$ with a fixed polynomial times a geometric series of ratio $1/2$. The geometric tail bound also follows by splitting at twice the exponent times a sufficiently large absolute constant and summing ratios there. Only finite truncations are needed.

## 3. Reducing the count to a single test

I give the finite argument, based on H §4, to specify precisely what is used from (3). Let $\max T_m<l<i_1$. Write $V=V_l$, $R'=R_l$. In the average on the left of (1) allow an arbitrary real factor bounded by one on each monomial $\prod_{j\in J}z_j$, and functions $g_J$ bounded in absolute value by $1+\nu_{\max J}$ on $L_J$, including singleton rows. Fix a target nonsingleton $*$, with anchor $a_*=\max *$, and write $\mathcal C$ for the resulting correlation. Then for each fixed integer $J_0\ge1$,

$$
|\mathcal C|\le o(1)+C_m
\left|\mathbb E_{\mathbf p,y,u}\prod_{\omega\subseteq[d]}
g_*\left(y+M_{\mathbf p}\sum_{j\in\omega}(u_j^1-u_j^0)\right)\right|^{2^{-(2^m-1+d)}}.
\tag{4}
$$

Here $1\le d<(2^m-1)2^{2^m-1}$, $M_{\mathbf p}=M|D(\mathbf p)|_{>w}$ with the subscript denoting the prime part above $w$, $\mathbf p$ is a fixed number of gap-$l$ slots conditioned on a good event of probability $1-o(1)$, $y$ has law $\mu_{i_{a_*}}$, and the independent shifts given the slots are uniform on $[0,\lfloor R'/(J_0M_{\mathbf p})\rfloor)$. The constant, order and polynomial templates can be chosen before **any** master size or tolerance is known.

All squares below use this finite inequality. For outer data $x$ and fresh data $v$ with its conditional law, if $|b(x)|\le\Omega(x)$, then
$$
\left|\mathbb E_x b(x)\mathbb E_{v\mid x} H(x,v)\right|^2
 \le(\mathbb E_x\Omega(x))\,
 \mathbb E_{x,v,v'}\Omega(x)H(x,v)\overline{H(x,v')}.
$$
The two fresh samples are conditionally independent and all outer data are shared. This follows by squaring against the density $\Omega$ and setting the ratio to zero where that density vanishes. We use real functions in (4). Products of weights on distinct rows have bounded means after expansion by (3), so this iteration also absorbs the earlier $o(1)$ errors.

Here are details of the reduction.

* Inserting $p$ in a pivot by averaging $z\mapsto pz$ changes a $V^{O(1)}$-bounded average by $o(1)$. By the dilation calculation the new density is $S_l^{-1}\sum_{p\text{ in pool}}1_{p\mid z}$ up to negligible endpoint errors. Counting modulo $p$ and $pp'$ gives mean $1+o(V^{-A})$ and variance $\le1/S_l+o(V^{-A})$ for every fixed $A$. Fixed prime multipliers of size $(P_l^++V)^{O(1)}$ are harmless in the endpoint comparisons.
* Write a row as $\ell_I(z)=\sum_j(c_j/c_{a(I)})A_{Ij}z_j$, where $A$ consists of monomials in the slots or zeros and $a(I)$ is its final column on the support. Start with indicator vectors. For a mask on $U$, insert $p$ at a target coordinate outside $U$ if one exists. Otherwise divide one target coordinate $u$ by $p$ and multiply another by $p$, retaining $p1_{p\mid z_u}$ by the dilation identity. The mask stays fixed. Rows changing by a scalar have unchanged divisor bounds, since the pool primes exceed all drawn divisors. Use as outside density the product of **one** weight $1+\nu$ for each such row, dividing the corresponding functions by their bounds. Cauchy–Schwarz outside the new prime average removes the mask with prefactor bounded by (3). The two new branches share all old slots and have independent new slots $p,p'$. In the division case the diagonal costs $O(V^{O_m(1)}\sum p/(pS_l)^2)=o(1)$. Off it absorb $pp'1_{pp'\mid z_u}$ by dilation. The two coordinate multipliers become $(p',p)$ and $(p,p')$. Scalar rows combine into a single new function under the same bound, and so do the two copies of each remaining mask. Other rows double. Keep one target branch, with its original function. Explicitly, divide the invariant factors by $1+\nu$ on their original rows inside the prime average and put their product of weights outside it, together with the mask being removed. After the square a scalar row with weight $W_R=1+\nu_{a(R)}$ contributes
$$
 t\longmapsto \frac{g_R(\alpha_p t)g_R(\alpha_{p'}t)}{W_R(t)}
$$
after any absorption, where $\alpha_p,\alpha_{p'}$ are the resulting scalar multipliers. For a singleton on the divided coordinate they are $p',p$. The bound is still $W_R(t)$ by coprimality with all divisor draws. A nonsingleton target always has two differently affected columns. The surviving masks are bounded functions of scalar multiples of their own original monomials for fixed slots, and hence can again be combined on those monomials.
* Every pair of different parent rows stays symbolically nonparallel by specializing fresh slots to one. The descendants of a doubled row differ in relative exponents on the support. Each slot belongs to at most one column of a row. Thus (3) applies, with anchor a unit and a nonzero minor polynomial as exception test. After absorption the crude $V^{O_m(1)}$ bound allows the negligible coincidences to be restored. There are $2^m-1$ squares. The resulting row count is $d+1$.
* For each nontarget row $I$ take an integer-polynomial vector $w_I$ killed by $A_I$ and no other row over the rational function field. Do the same for $*$, calling this vector $w_0$. Combine a cleared kernel basis with successive powers of a trial integer and avoid the roots of the product of all nonzero responses. Put $d_I=A_*w_I$, $D=\prod_{I\ne *} d_I$. Remove repeats, zero responses that were symbolically nonzero, and the small-prime exceptions for $D$. For these last deletions use (3) on the old rows, since their exceptional probability need only tend to zero. Use the normalized remaining law. The translations

$$
v_{I,j}= M_{\mathbf p}\frac{c_{a_*}}{c_j}\frac{w_{I,j}}{d_I},
\qquad v_{0,j}=M\frac{c_{a_*}}{c_j}w_{0,j}
$$

belong to $W\mathbb Z$ by the smooth divisibilities and are polynomially bounded in $P_l^++V$. The response of the target to $v_I$ is $M_{\mathbf p}$ and to $v_0$ is zero. Each other intended nonzero response is a unit modulo relevant primes except on one of the fixed polynomial tests, by the displayed formulas. In fact writing $D=\varepsilon S|D|_{>w}$ for its sign and smooth part gives
$$
 v_{I,j}=\varepsilon\,\frac{M/c_j}{S}\,c_{a_*}w_{I,j}\frac{D}{d_I}.
$$
The deletion ensures $S\mid W^{e_0-1}$, and $M/c_j$ is divisible by $W^{e_0+1}$. A response in row $K$ equals $M_{\mathbf p}(c_{a_*}/c_{a(K)}) (A_Kw_I)/d_I$, so possible rough prime exceptions lie among divisors of $D\cdot (A_Kw_I)$ for nonzero responses. The corresponding response to $v_0$ equals $M(c_{a_*}/c_{a(K)}) A_K w_0$. To obtain deterministic kernel directions one can use the basis $A_{I,j} e_k-A_{I,k} e_j$ over $k\ne j$ for a nonzero column $j$. The product of the other row responses on its successive-power combination has degree at most $d(m-2)$ in the trial integer. Thus $1+d(m-2)$ trials suffice even at $m=2$. The same argument with the target row produces $w_0$.

Translate $z$ by $\sum_I v_I u_I$ with shifts of the specified length. The error after the crude weight bound is $o(1)$. For each $I$ square outside $u_I$, taking the weights of its current copies as the outside density. This drops the functions on $I$, retains their weights once and duplicates $u_I$ and the remaining factors. A base row is distinguished on $z$, copies of that row on a duplicate shift with nonzero response. Thus (3) bounds every prefactor. After $d$ squares the target product $G$ is a cube with vertices $\ell_*(z)+M_{\mathbf p}\sum_I u_I^{\omega_I}$. Its majorant $B$ is the corresponding product of $1+\nu$. The additional product $\Psi$ has $t=d2^{d-1}$ weights. Average it over $z\mapsto z+v_0u_0$ with $u_0$ uniform on $[0,R')$, leaving $G$ fixed. Denote that average by $H'$. In $B(H')^j$ for $j=0,1,2$, copies in different new branches are distinguished by the nonzero response to $v_0$. All interval lengths dominate powers of $V$, hence the residue errors meet (3). Expansion gives means $2^{2^d+jt}+o(1)$, so $\mathbb E B(H'-2^t)^2=o(1)$. Weighted Cauchy–Schwarz drops the extra product at the cost of a constant. At step $I$ a copy of row $K$ has argument
$$
 \ell_K(z)+\sum_Q\ell_K(v_Q)u_Q^{\eta_Q}
$$
where a processed direction has two possible superscripts and a later one has only one variable. Row $I$ has zero response to its own shift. Squaring as above therefore leaves one weight for every assignment of superscripts except on its own direction. Two copies of the same row differ on a processed shift with a nonzero response. Pair that shift column with the common anchor column to get the required minor. After averaging $v_0u_0$ and squaring its average, collisions of copies agreeing in every old superscript are separated by the two $u_0$ columns. The error in replacing $H'$ by $2^t$ is bounded by $(\mathbb E B)^{1/2}(\mathbb E B(H'-2^t)^2)^{1/2}$. Thus the final cube has no remaining weight other than the original functions at its vertices.

Finally the base vertex is $kz_{a_*}+h$ with $k$ a monomial in the pool slots and $W\mid h$. Conditional on the other pivots, its mass is $k1_{y\equiv h\bmod k}\mu_{i_{a_*}}(y)$ up to an error smaller than every fixed inverse power of $V$. Indeed the harmonic endpoint cost is $O(\log(2k)/\log X_{i_{a_*}})$ plus the translation and residue errors, which are negligible since $h$ involves only earlier pivots and shifts. The coefficient of any other participating pivot in $h$ is coprime to $k$, by disjoint slots and smooth factors. Its residue is uniform with negligible relative error. Averaging removes the class restriction. This proves (4), including its asserted dependence on $m$. For the class estimate itself, under $y=kx+h$ on its support the new mass is $k/((y-h)Z_{i_{a_*}})$ and the unit condition is unchanged. A change of endpoints by $|h|$ costs $O((|h|+k)W/(X_{i_{a_*}}\log X_{i_{a_*}}))$ by counting raw integers in one class. The interior relative change of reciprocal is $O(|h|/X_{i_{a_*}})$. At $h=0$ use the dilation calculation. These errors are uniform over the earlier pivots. At any participating nonanchor pivot the law modulo $k$ has total error $O(kW/(X_{i_j}\log X_{i_j}))$. Even after multiplication by $k$ this beats any fixed inverse power of $V$ since $l<i_j$ and $k$ is a fixed product of gap-$l$ primes. The remaining vertex arguments depend on this pivot only through $y$, leaving the unconditional root law in (4).

## 4. Bounded replacements and testing at a chosen precision

At $B=T\cup\{i\}$ use all dual tests from (4) with this target block and, for every $\max T<l<i$, also order $s+1$ with $M_{\mathbf p}=M$. A dual test is the expectation over shifts and slots of the product on the **nonempty** vertices in (4), with separate functions bounded in absolute value by $1+\nu_B$, allowed to depend on the slots, and an optional prime-only factor bounded by one. Denote it by $\mathcal D(y)$. Allow any prescribed finite list of $J_0$'s. Write $\nu=\nu_B$.

For fixed $b$, arbitrary tests at this block and $A=2^{2^{d_*}-1}$ where $d_*$ bounds all their orders, we prove the following estimates corresponding to H §5.

$$
\mathbb E_{\mu_i}(\nu-1)\mathcal D_1\cdots\mathcal D_b=o(1),
\qquad
\mathbb E_{\mu_i}(1+\nu)|\mathcal D|^b\le2A^b+o(1).
\tag{5}
$$

To see that (3) suffices, expand independent replicas. For each nonroot vertex $\omega$ in replica $q$ translate $y$ by $a_0M_q v$ and the replica's $u_j^1$ by $a_j v$, choosing integers so $a_0\ne0$ and $a_0+\sum_{j\in\omega'}a_j$ vanishes exactly for $\omega'=\omega$. Use a length the integer square root of the shift length in that replica. The crude bound uses the **common tail** $2+M+\prod_{j\in T}X_j^2$, even for different gaps. The translations are negligible and their lengths dominate powers of this bound. Eliminate nonroot rows by the same weighted squares. All rows have coefficient one at $y$. Distinct base rows differ on original shifts and duplicates on a response equal to a fixed nonzero integer times one replica modulus. This includes root copies. Thus (3) applies and the main terms cancel because of the centered roots. For the second assertion take independent replicas of the positive majorants in the original coordinates and expand, with no squares. For example choose $a_j=2^{j-1}$ and $a_0=-\sum_{j\in\omega}2^{j-1}$. On the root and on every other replica the response is $a_0 M_q$. On a vertex $\omega'$ of this replica it is $M_q(a_0+\sum_{j\in\omega'}a_j)$. Thus no minor requires a difference of two moduli from different gaps. The bounded prime-only factor is outside each fresh shift average. After the last square at least one centered root remains, with no other factor on the same row. Expanding all factors, the main term is the result of setting each $\nu$ to $1$ on the same prime-only event. This gives zero. For no replicas the centered estimate follows from (3) alone.

Clip at $K=2A$. For an integer $p\ge1$ the $p$-th power of the error in the weighted $L^p$ norm is at most $K^{p-b}(2A^b+o(1))$ for $b>p$. Choose $b$ for the requested precision, then take $w$ sufficiently large. Hölder and telescoping transfer the first assertion to clipped tests at any fixed precision.

Given $\rho=\nu 1_{\chi(h_Bay)=c}$, obtain a table $0\le F\le1$ with

$$
|\langle\rho-F,\mathcal D\rangle_{\mu_i}|\le\xi
\tag{6}
$$

for any prescribed $\xi>0$ and all the selected tests eventually. Indeed take a finite mesh of their input intervals, fine enough using the crude finite Lipschitz bound of the products at this $w$. Finite linear-programming duality for the signed clipped tests bounds the optimum by $\sup_G\langle\nu-1,G_+\rangle$ over convex combinations $G$ of these signed tests, since the support function of $[0,1]^{\operatorname{supp}\mu_i}$ is $\langle1,G_+\rangle$. Approximate the positive part on $[-K,K]$ by a Bernstein polynomial (the binomial variance gives error at most $2K/\sqrt b$ at degree $b$). Expand convex powers and use (5) at the accuracy set by the coefficient sum. Undo clipping and the mesh loss. Everything is numerical, including duality by finite elimination. In particular the precision is chosen **before** the moment orders in this argument. Extend $F$ by zero outside the support of $\mu_i$. There is no request for simultaneous accuracy at all precisions.

To verify the optimization step, fix a trial upper bound $u$ and write down $\langle\rho-F,D\rangle_{\mu_i}\le u$ for each signed clipped mesh test $D$, together with $0\le F\le1$. In a finite system of linear inequalities eliminate a variable by pairing each lower bound with each upper bound, keeping inequalities independent of it. The converse uses any point between the largest lower and least upper bound, with one-sided choices allowed. Hence inconsistency yields a nonnegative weighted sum of the old inequalities with zero variable coefficients and a false constant inequality. The box alone is consistent, so some test coefficients are positive. Normalize their sum to one. Their combination $G$ must then satisfy
$$
 \langle\rho,G\rangle_{\mu_i} - \sup_{0\le F\le1}\langle F,G\rangle_{\mu_i}>u.
$$
Indeed the box terms give an upper bound on the supremum being subtracted. That supremum is attained by the sign cutoff, while $0\le\rho\le\nu$ gives $\langle\rho,G\rangle\le\langle\nu,G_+\rangle$. This proves the stated upper bound directly. All mesh variables and trial bounds may be rational, so reversing the eliminations yields a rational table whenever feasible.

A useful consequence is that (6) can also control pairings against **all** models at a preassigned complexity on $R_l$ intervals and residues modulo $M$, including a Lipschitz cutoff of a model. Here is the missing-corner argument. In a rational filtered group use the subgroup of vertex arrays generated on the upper faces $I$ by $G_{|I|}$ (including the entire cube at $I=\varnothing$). In increasing inclusion order its face parameters are recovered successively from vertex values. Closure follows since commutators occur on unions, in level at least the cardinality of the union. Log-polynomial orbit cubes belong to it by expanding the Boolean variables. Integer vertices give lattice face parameters by the same successive recovery, hence its compact quotient embeds in the product of vertex quotients. On an $(s+1)$-cube the root is determined by all other vertices. Reflect all coordinates to put the unknown at the top (reflection preserves the group by splitting a face into a lower-order full face and an inverse upper face). For the difference of two representatives with matching known cosets, all proper face parameters are in the lattice. The top parameter is trivial, so the last vertex also matches.

There is a uniform modulus of this reconstruction for each presentation by compactness, or by checking pairs on compact representative boxes using real closed field elimination as detailed in §6. Partition each nonroot coordinate by a fine finite net with a deterministic tie rule. On joint bins the root observable varies by at most a prescribed $\epsilon$. Thus it is approximated by a finite sum of products of single-vertex indicators with bounded total coefficient sum, rounding sample values to a mesh. There are finitely many such recipes. On each piece tag the inputs by the recipe used there. Summing the tagged products realizes the approximation on cubes staying in one piece. Use the extra order $s+1$ test with large $J_0$. The strips within $(s+1)R_l/J_0$ of endpoints cost $O_s(1/J_0)+o(1)$ in $(1+\nu)\mu_i$ by counting modulo $\sigma W$ in each full interval, using $\sigma W=o(R_l)$ uniformly, and discarding the two partial intervals. First choose $\epsilon$, then $J_0$ for the coefficient sum and then $\xi$ in (6). This proves the testing assertion at any prescribed precision **without** a dependence on the number of pieces. Explicitly a term indexed by a recipe and a list of nonroot bins is the product, over nonroot vertices, of the tests for that recipe tag and the corresponding bin. All entries of this product agree with their single-piece meanings on a cube staying in its piece. On the remaining cubes the absolute error is bounded by the sup norm plus the finite coefficient sum, which explains why the boundary tolerance is chosen after that sum.

## 5. Prediction by a finite energy argument

### The inverse implication on one scale

For $h$ bounded by one and a cube in (4), fix a gap $l$ and $J_0$. For any $\gamma>0$, a cube average of absolute value greater than $\gamma+O_d(1/J_0)$ forces positive correlation $\ge\kappa$ of $h$ with a real model $V$ of sup norm at most one on that gap. Both $\kappa>0$ and its complexity bound depend only on $d,J_0,\gamma$. We require this eventually, after the fixed master parameters have been given. The degree bound needs only $d$.

To prove it, discard partial intervals and use the original mass of each remaining interval-residue cell, normalized, and uniform conditional law inside. This costs $o(1)$. Periodize in the cell group $G=\mathbb Z/(R_l/M)\mathbb Z$. Only boundary strips can wrap, costing $O_d(1/J_0)+o(1)$. The increments have joint density at most $(2J_0)^d$ on powers of $H_{\mathbf p}=(M_{\mathbf p}/M)G$. This follows from divisibility and the lengths in (4). Insert a uniform direction shifting the root alone to drop the increment density by Cauchy–Schwarz. For each nonempty vertex choose a participating increment and shift it by $-a$ while shifting the root by $a\in H_{\mathbf p}$. Squaring removes that vertex and its copies. These $k=2^d$ squares bound the cell average in absolute value by $(2J_0)^d\|h\|_{U^k_{H_{\mathbf p}}}$, with root on $G$. Thus an average over cells and slots of the $2^k$-th powers is bounded below in terms of the stated data by Jensen.

Here is a finite special case of [Kravitz–Kuca–Leng, §6](https://arxiv.org/pdf/2407.08636v3). For a real 1-bounded function let the box mean in a list of subgroups be the average product over a uniform root and one independent uniform increment from each subgroup. These means are nonnegative for a nonempty list by the last square. Suppose a slot $i$ supplies $a\ge1$ identical directions $H_i$. Average its box mean in $i$, fixing by multiplicative differencing all directions independent of that slot. Denote the resulting 1-bounded function by $f$ and this average by $b$. Then the average box mean with two fresh slots, $a-1$ copies of each $H_{i_0},H_{i_1}$ and one $H_{i_0}+H_{i_1}$, is at least $b^{2^{2a-1}}$.

Indeed factor out $f(x)$ and square in $x$. The two copies have first increments $h_0,h_1$ and disjoint lists of $a-1$ remaining increments. Conditional on the slots and $h_0,h_1$, this is a box inner product in $2a-2$ directions with root $f(x+h_0)f(x+h_1)$ and mixed vertices filled by ones. Box Cauchy–Schwarz bounds it by the root box norm. For the subgroup version, take a uniform background point and add a sum of independent subgroup points, one per direction with two independent choices indexed by the vertex bits. The all-zero vertex is uniform and independent of the differences. Ordinary box Cauchy–Schwarz conditional on the background point and Hölder over that point give the assertion even for overlapping subgroups. Raise to $2^{2a-2}$ and use Jensen. Translate $x$ by $-h_0$. The difference $h_1-h_0$ is uniform in the sum subgroup. For $a=1$ the initial square alone gives the assertion. The argument averages over all previously fixed data by Jensen.

By §2 that sum subgroup is $G$ except on a set of probability $o(1)$, which costs $o(1)$ immediately since all functions are bounded. Replace it now. Each step reduces by one the multiplicity on the descendants of one slot and adds one full direction. Starting at $k$ this requires $2^k-1$ steps. We obtain a fixed positive lower bound for the cell average of $\|h\|_{U^t(G)}^{2^t}$, $t=2^k-1$. Thus a positive mass of cells has norm above a fixed positive threshold.

On each such cell extend the function periodically to $L$ consecutive periods. The normalized interval cube mean differs from its cyclic counterpart by $O_t(1/L)$. Translating the root and all increments by independent residues gives the cyclic mean, and changes the integer cube domain in at most $O_t(|G|(L|G|)^t)$ tuples by checking each boundary vertex and its $t$ neighbors. The domain has size $\ge(L|G|)^{t+1}/(t+1)!$. Now choose $L$ and apply the quantitative interval inverse theorem discussed in §6, then take a period with large correlation and translate back. By phase rotation and real part, with slack for approximation, obtain a positive pairing on that cell. Use zero on the other cells. This proves the implication after restoring the weights. Take $s$ at least three and at least the maximum $2^{2^d}-2$ over the finite list of orders in (4).

### Choosing the two gaps without a Hilbert space limit

Choose $\zeta>0$ so small that (4) at cube error $3\zeta$ costs less than $\eta/(4(2^m-m-1))$ in each of the two telescopings. Choose $J_0$ so that every wrapping term is below $\zeta$, then apply the inverse implication with $\gamma=\zeta$. Choose a common rational $\lambda>0$ smaller than all its correlation bounds and than $\eta/4$. Take a bin size $\beta=1/b$ with $6\beta<\lambda^2$.

Use finite Ramsey to choose $N_0$ sufficient to thin to $2n$ indices for the following colorings. For every allowable tail size $u\le n-1$ color each ordered $(u+2)$-subset $(T,l,i)$ by a vector of energy bins in $[0,1]$, one entry for each $(a,c)$. Their count was fixed before $N_0$. The actual colorings will depend on $w$.

For each $F=F_{B,a,c}$ and permitted gap $l$ use the energy rounded down to the grid with spacing $\beta=1/b$,

$$
 E_{T,l,i,a,c}(C)=\max\big\{ k/b: 0\le k\le b,\ \exists S,\ 1-\|F-S\|_{L^2(\mu_i)}^2\ge k/b\big\},
$$

where $k$ is integral and $S$ ranges over coded $[0,1]$ models of complexity at most $C$ at this gap. Use nested lists of presentations containing constants. Existence of a witness is an arithmetic predicate. The finite maximum exists and has a witness, since the constant zero model admits $k=0$. Every achievable energy is at most this maximum plus $\beta$. Refinement from $R_k$ to $R_l$ for $l<k$ preserves the model, since $R_l\mid R_k$ and an index translation is free.

Fix a piecewise linear cutoff $\psi$ equal to one up through $2\tau$ and zero from $3\tau$ on. Let $P$ be the total number of energies over the master data. Choose a ladder $C_0,\ldots,C_L$ with $L>P/\beta$ such that at the next size one can form

$$
\operatorname{clip}_{[0,1]}(S\pm\lambda V)
$$

for any preceding $S$ and any witness $V$ of the inverse implication, or $V=\psi(S)$. Products and Lipschitz composition give this by arithmetic recursion. All sizes are chosen independently of $w$ and $F$. **Now** prescribe the tests and accuracy in §4 for $\psi(S)$ up to the final size with error $<\eta/4$ and for (4) with error $\le\zeta$. Obtain $F$ on the master system. No test order depends on the resulting table.

At this $w$ some common $j<L$ has every rounded energy increment $\le\beta$, since their sum over steps and coordinates is at most $P$. Color by the grid values at $C_j$ and thin as above. Call the resulting indices $k_1<j_1<\cdots<k_n<j_n$, and keep the $j_u$ with $H_u=R_{k_u}$. For a selected block anchored at $j_u$ take a coarse $S$ witnessing the grid value at $k_u,C_j$. Whenever a selected padding gap $l$ is after its tail and at most $k_u$, the grid values at $l,C_j$ and $k_u,C_j$ agree. Indeed the subsets with identical tail and pivot, and the two intervening gap choices, received the same color. Any energy at $l,C_{j+1}$ is therefore at most the achieved coarse energy plus $2\beta$. But a pairing $|\langle F-S,V\rangle|>\lambda$ at that gap would improve the energy by more than $\lambda^2$, using the signed clipped update, since $\|V\|_2\le1$ and clipping cannot increase squared error. This proves small correlation at **all** required gaps.

For calibration, use the product law, bound the indicator by $\psi(S)$, replace $\rho$ by $F$ by §4 and then $F$ by $S$ by the preceding energy argument. The final pairing is at most $3\tau$. For (1), keep the product masks and singleton weights. Telescope $\rho$ to $F$ on nonsingletons using (4) and (6), taking the padding gap immediately before the chain's first pivot. It is after all the tails. Then telescope $F$ to $S$ using (4), the inverse implication and the small correlations at that same gap. All surrounding rows meet the bounds even when the target difference is unbounded in the first telescoping. Use the joint product law on the bounded remaining integrand. The slack absorbs the finitely many eventual errors. This completes prediction.

## 6. Uniform arithmetic of the nilsequence inputs

We now prove the two analytic assertions used in this argument. For the inverse theorem and the distribution estimate, the order and the presentation data are numerical variables. Existence of a finite bound in ordinary mathematics alone would give no such inference to PA.

### Presentations, operations and tests

Use finite-dimensional nilpotent Lie algebras over the rationals with a flag of rational subspaces satisfying the bracket inclusions. Exponential coordinates mean the vector space with the truncated BCH law. These are polynomial calculations. One can verify the universal identities by multiplying the exponential and logarithm series in the free associative algebra through weight $s$ and collecting commutators. Equivalently use ordered monomials in the enveloping algebra, swapping an adjacent inversion by $YX=XY+[Y,X]$. Termination uses length and inversions, the overlap of two swaps on three letters resolves by Jacobi, and weights above $s$ can be discarded for the truncated identities. This also gives faithful unipotent matrices, by multiplication on ordered monomials of weight at most $s$, since a Lie algebra element applied to $1$ is itself. All weights are positive, using a basis adapted to the filtration. The exponential convention for a rational subgroup is restriction to the subalgebra.

For the bracket-polynomial assertion, retain only terms of weight at most $s$ in those matrices. For $Z(t)=\log(\exp X\exp(tY))$, multiplication of the finite series gives
$$
 Y=\exp(-Z)\frac{d}{dt}\exp Z
  =\sum_{j=0}^{s-1}\frac{(-1)^j}{(j+1)!}(\operatorname{ad} Z)^j Z'.
$$
For the last equality one can expand $\exp(-uZ)Z'\exp(uZ)$ and integrate the powers of $u$ from $0$ to $1$ coefficient by coefficient. Its series is the indicated alternating adjoint series before integration, by differentiating in $u$, and the integral equals the middle expression by the product rule for powers. The operator multiplying $Z'$ has constant term identity and the rest raises weight. Its inverse is a finite geometric sum. Starting at $Z(0)=X$, compare coefficients in $t$ to conclude that each is a rational bracket expression in $X,Y$. The matrix model is faithful on the Lie algebra because the ordered degree-one letters are independent. In the ordered reduction, different paths of swaps commute on disjoint pairs, and the difference at an overlap is the Jacobi sum after shorter reductions. Induction on length and inversions gives unique normal forms, also after discarding excessive weights since brackets cannot lower total weight. Consequently associativity and inverse follow from matrix multiplication and each mixed term contains a bracket. This supplies the required finite group identities at variable $s$.

Use second-kind coordinates given by an ordered product of exponentials in an adapted basis refining a central flag. Conversion is triangular polynomial with unit diagonal. For a lattice presentation the integer points in these coordinates are the lattice. With more general rational subgroups and quotients one can obtain such coordinates by finite operations. In log coordinates the lattice is between $D\mathbb Z^a$ and $D^{-1}\mathbb Z^a$ for a common $D$ by the two polynomial substitutions. For a rational subalgebra, a rational conjugate, or a quotient by a rational ideal, clear denominators again in a rational basis. For the quotient the lower inclusion follows by a rational linear section. To compute lattice data one can use a sufficiently fine **group** grid containing the given lattice and a sufficiently coarse subgroup grid contained in it. For example, in filtered rational coordinates take denominators successively in increasing weight to absorb all products from smaller weights for the fine grid, and scale all basis vectors by a sufficiently divisible integer for the coarse grid. The resulting index is finite by triangular reduction. Membership in an intersection uses the ambient chart, and images are generated by the images of the original generators. In the latter case enumerate the finite cosets of the contained grid by left multiplication by generators. For a central flag project the lattice to the first coordinate, take a generator of its discrete additive image and a lift, then continue in the kernel. A lift can be reduced by the coarse kernel grid, so the operation is a finite search. This gives the desired ordered lattice basis. This construction also proves that a rational subgroup has compact image and gives finite representative lists for rational points with a fixed denominator bound.

Fundamental boxes reduce by successively taking integer parts. Left and right translation in log or ordered coordinates are triangular with diagonal one. Thus the normalized integral of a continuous test on the quotient is the ordinary box integral. Invariance follows by translating a fundamental box, cutting it by the finitely many adjoining right translates, then translating back. The boundaries are polynomial images of box faces and have arbitrarily small grid content by the Lipschitz bound on the bounded charts. All integrations of continuous functions here can be done by Riemann sums with the chart moduli. In particular there is no use of a general Haar measure theorem.

One can use the following completely numerical convention for Lipschitz observables. On compact representative boxes use a finite atlas of small coordinate neighborhoods and smaller neighborhoods covering the quotient. Only finitely many lattice translates meet the boxes enlarged by a fixed margin, by the polynomial inverse bounds. Quotient points may be embedded in a finite Euclidean space by the chart cutoffs and the cutoff times each chart coordinate. Use piecewise linear tents supported in the charts and equal to one on the smaller neighborhoods. This gives a semialgebraic metric with upper and lower local coordinate bounds. For separated pairs there is a positive minimum by compactness of the boxes. All bounds can be found by real algebraic elimination or subdivision. For comparisons with a right-invariant word or chain metric, a word of small total coordinate length moves a bounded representative by at most a constant times that length, summing the single-letter bounds up to the first exit from the enlarged box. Conversely near representatives are joined by the ordered coordinates of their quotient, with linear cost by polynomial bounds. This proves the needed comparisons including the quotient by the lattice. No solution of a distance-minimizing problem is required.

Take finite nets, rational sample values and Lipschitz extensions by minima of cones, with clipping, or normalized tent partitions. On each fixed presentation these approximate every bounded Lipschitz observable uniformly with a controlled Lipschitz bound. For example with mesh $h$, sample error $\le h$, and original bound $B$, use slope $B$ in the cone formula. The uniform error is $\le(2B+1)h$. Products and the clipped operations in §5 can be included as finite formulas. Real algebraic orbit coefficients and semialgebraic observables suffice for the model tables. On a fixed finite sample arbitrary coefficients can be approximated by rational ones to any needed precision by the polynomial law, reducing after evaluation in local charts. The precision may depend on the sample. The complexity does not charge coefficient height or the mesh of an observable. It charges the group data and norm bounds. These choices explain why finite menu bounds do not impose any hidden uniform rate on orbit coefficients.

One implementation of a presentation bound $C$ takes codes of length at most $C$ for the rational Lie bracket data, adapted basis and flag, and bounds both observable norms by $C$. Consistency uses finite tests of the bracket identities, flags and ordered law. For integer grids, closure and inversion are integral-binomial-coefficient tests on the polynomial formulas. On compact chart boxes the finitely many overlap identifications and norm bounds on semialgebraic observables are real algebraic formulas. Formulas may have arbitrary finite length. Use [the algebraic arithmetic and elimination arguments](../verification/algebra.md) for these checks. The finite list in a complexity bound is a list of **presentations**. For a sample of fixed finite size, existence of model values is a single arithmetic statement quantifying over finite codes of the observable formulas and algebraic coefficients on its pieces. It needs no bound on their code lengths and no decidability claim about an unrestricted orbit search. Appending test pieces, increasing a norm bound or making a finite product of presentations can always be included at a larger $C$ chosen before any orbit coefficients are specified.

Here are some further coding details for both proofs. Algebraic tests use sign determination over the real algebraic numbers (the ordinary polynomial remainder and sign-table proof of real closed field elimination is an induction on the variables and degrees). The same finite algebraic compactness bounds work on real boxes in $\mathsf{ACA}_0$. A continuous elementary computation or integral on a compact chart may instead be coded by a rational approximation procedure with an error bound, relative to its parameters. Addition, products and composition carry bounds. A nonzero divisor has a rational lower bound witness. Circle exponentials use reduction to a compact interval and the ordinary Taylor remainder. Finite Fourier transforms can alternatively use algebraic roots of unity. Comparisons of named scalars, including equality, are fixed arithmetic formulas on names. A variable finite calculation using such comparisons has a finite trace. Store the outcomes of discontinuous choices such as nearest integers as numbers and check each on the continuous expression using the earlier recorded numbers. This avoids a truth predicate for formulas of unbounded depth. No computability of a uniform test for equality of reals is presumed. In a proof requiring an integral or a Lipschitz function on a continuum, the compact chart formulas have approximation names with explicit moduli. Universal estimates pass from dense grids. Arbitrary test functions in a conclusion about discrepancy can be reduced to the preceding coded net tests, allowing fixed slack. In particular all recursions below may use induction on the existence of finite numerical data or approximation procedures. This keeps the induction formulas arithmetic.

### The inverse theorem and its arithmetic content

We use the strategy of [Manners, *Quantitative bounds in the inverse theorem for the Gowers norms over cyclic groups*, v2](https://arxiv.org/pdf/1811.00718v2), referred to as M in this section. We only need a **positive** correlation with bounds depending on numerical parameters. I give the argument for that version, with some changes. In particular we can fill the directions of cubes by finite convolutions, allow a larger prime-power extension in the algebraic step, and use an autocorrelation in place of the partition of unity in M §5.4. This permits a direct check of how the parameter bounds are obtained.

For each $s\ge1$ and rational $\alpha>0$, for all sufficiently large primes $P$, a complex 1-bounded table on $\mathbb Z/P$ with $U^{s+1}$ norm at least $\alpha$ has correlation of size at least $\kappa>0$ with a 1-bounded degree-$s$ nilsequence. Correlation here means the absolute value of the average of the product. Both $\kappa$ and the complexity bound depend only on $s,\alpha$. On a finite group $(\mathbb Z/P^b)^a$ an orbit will mean an adapted group polynomial on $\mathbb Z^a$ periodic modulo the lattice, with period $P^b$ in each variable. The observable is on the quotient. This convention works under affine substitutions by integer matrices, as well as products, conjugation and translation.

To deduce the interval form of order $t=s+1$ on an interval of length $n$, extend by zero to a prime $4n<P<8n$, which exists for large $n$ by §2. A cyclic cube wholly in the interval lifts uniquely to an integer cube by lifting its root and its edge differences. Parallel edges agree as integers since their differences have size $<2n$. At least $n^{t+1}/(t+1)!$ integer cubes are in the interval by counting nonnegative increments. A normalized interval mean $\ge\alpha^{2^t}$ thus gives a fixed positive cyclic mean. Restricting the correlation back to the interval only improves its magnitude.

The bound to prove has the following order, with the order $s$ itself a number variable. For each $s,\alpha$ choose a prime cutoff, a bound on the presentation and test, and a positive rational correlation bound. They must work for every subsequent prime and every admissible table. In the additive step the corresponding bounds must also work for every exponent $b\ge1$ at once. Actual orbit coefficients, witnesses of lattice membership and the table on the individual group are chosen **after** the prime and exponent. Their sizes do not enter the presentation bound. We keep track below of three possible sources of dependence on the input table, namely the number of direction enlargements, the change of period and the correlation passed to the next inverse theorem.

#### Exact additive identities on cubes

Work on $H=(\mathbb Z/P^b)^a$, $a,b\ge1$, writing $e(u)=\exp(2\pi i u)$. A $k$-cube has uniform independent base and increments, and vertices $c_\omega=x+\sum_{i\in\omega}h_i$ for $\omega\subseteq[k]$. Write $\partial^k g(c)=\sum_\omega(-1)^{|\omega|}g(c_\omega)$, including $\partial^0 g(x)=g(x)$. An $A$-cube has all its vertices in $A\subset H$. Fractions of exceptional cubes always have the **whole** cube space as denominator. A list of functions in levels $0,1,\ldots$ is denoted by $f_j$ with vector values. Write $D(k,t)$ for an identity for a function $g$ of the form

$$
\partial^k g(c)=\sum_\omega(-1)^{|\omega|}\sum_{j<t} b_j(c,\omega)\cdot f_j(c_\omega)
$$

with integer coefficients of bounded size. Thus $D(k,0)$ is exact vanishing. A hierarchy requires $D(j+1,j)$ for every function at level $j$. Bounds may grow by arbitrary finite operations on the parameters. They are independent of $P,b$ and the scalar values.

Here is the additive assertion used below. If a partially defined function with rational values on $H$ has $\partial^{s+1}g=0$ on a fraction $\rho>0$ of all cubes, it agrees on a positive fraction of $H$ with a *nil-polynomial* $F(r(x))$. This means $r(x)$ are bounded representatives of an orbit in a degree-$s$ group and $F$ is a polynomial in ordered coordinates of weighted degree $\le s$, with **unrestricted coefficients**. The bounds on group, representatives, fraction and prime threshold depend only on $a,s,\rho$. Inputs with real algebraic scalars also work. We prove this assertion in stages.

#### From many identities to a hierarchy

Here are details of the finite covering step, following M §2. A cube system through dimension $k$ has nonempty vertex set, is closed under faces, permutations and reflections, and has an extension parameter $\sigma$ if every retained cube below dimension $k$ extends in a proportion at least $\sigma$ of the next increments. In particular the vertex density is at least $\sigma$ when $k>0$.

* The good top cubes of density $\rho$ in the assertion contain the top layer of such a system with $\sigma>0$ depending only on $k,\rho$. Start with their faces and repeatedly delete cubes with too few extensions, together with all cofaces, respecting symmetries. A deleted $j$-face with fewer than $\sigma|H|$ extensions accounts for at most $O_k(\sigma)|H|^{k-j}$ deleted top cubes, since one more increment must extend it. Sum over at most $|H|^{j+1}$ faces in each dimension and take $\sigma$ small.
* For exclusions of sufficiently small density in each dimension one can obtain a system with parameter arbitrarily close to one, losing arbitrarily little density. First symmetrize exclusions. Working downwards, mark cubes excluded or having a fraction $>\theta$ of extensions outside the good set one dimension higher. Define the good set in this dimension to exclude both the marked cubes and cubes with a fraction $>\theta$ of marked translates, translating all vertices together. The latter condition is translation invariant. Each of the two tests costs at most a factor $1/\theta$ on the preceding exceptional density by averaging. At the top use just the exclusions and translate test. Keep cubes all of whose faces, including themselves, are good. In a new extension each new face is either a translate of an old face or extends one, so the extension loss is $O_k(\theta)$. First fix $\theta$, then take the original exclusions small enough. Intersecting this system with an existing one costs at most the same extension loss.
* Such a system of parameter $\sigma$ can be split, with arbitrarily small vertex loss, into boundedly many systems of parameter $\ge\sigma/2$ whose edge graphs have a uniform positive lower bound on cut sizes for cuts with both sides of size $\ge\sigma |H|/4$. Indeed, in a connected component with such a cut of size $<h|H|^2$, exclude the crossing edges and use the preceding construction, taking $h$ sufficiently small. Keep total vertex loss $<\sigma/8$ and total parameter loss $<\sigma/2$. Each cut then increases the number of components, and there are at most $2/\sigma$. One may specify all the per-step losses beforehand. A cube belongs to a single component by its edges.

Within any final component, any two vertices can be joined with a probability bounded below using independent uniform intermediate vertices of $H$ and one of a bounded list of lengths. To see this, start at the first vertex with its neighborhood, of size at least $\sigma|H|/2$. If at least $\sigma|H|/4$ vertices in the component are still unreached, the cut estimate adds at least $h|H|/2$ vertices with $\ge h|H|/2$ neighbors already reached. If fewer remain, all have at least $\sigma|H|/4$ neighbors reached. Each round preserves a positive lower probability bound by conditioning on the last intermediate vertex, pigeonholing the previous path length. There are boundedly many rounds.

For a function on one such component with vanishing order $k$ derivatives in the system, form an extension to $H$ agreeing everywhere on the component. The aim is $D(k,k-1)$ except on an arbitrarily small fraction, using a bounded list of functions of order one lower. For $k=1$ the function is constant. Otherwise use a menu of shifts including zero first and independent uniform shifts after it. At $x$ take the value at the first $x+a$ lying in the component, or zero in case of failure. For a random cube with this base shift available, perturb each increment by a choice from a **fresh** independent menu to build a retained cube based at $x+a$. Conditional failure in each step is at most $(1-\sigma/2)^L$ for menu size $L$. At each original vertex $y$ join its chosen translate to the corresponding perturbed vertex by a path as above. Use independent further menus of shifts of $y$ for the intermediate vertices, trying each permitted length sufficiently often. All endpoint offsets are in finite lists obtained from the earlier menus. Thus the probability of any failure is arbitrarily small and some fixed menus work for all but the requested fraction of cubes.

Subtract the zero derivative on the retained cube. Each remaining difference is a sum of edge differences $g(y+u)-g(y+v)$ along a path. The function of $y$ for each such pair of offsets has its own system through dimension $k-1$, retaining exactly the cubes whose two translates by $u,v$ form a retained cube one dimension higher. Its order $k-1$ derivative vanishes there. It inherits the extension bound by permuting directions. Omit empty systems. In particular, for each original vertex $y$ the endpoint offsets are genuine menu entries or sums of such entries, since the original increments cancel on subtracting $y$.

Repeat on these lower systems after splitting as above. If vertices are lost in splitting, discard cubes using them at the corresponding vertex. Their fraction is bounded by the sum of the losses times the number of vertices. At each stage the list to be split is already bounded, so the new losses can be made sufficiently small. Combine the lists of extensions, allowing zero coefficients for unused entries. This is induction on $k$ with a prescribed total error and gives a hierarchy on $H$ and $D(s+1,s)$ for the extension, with all identities true off a union of arbitrarily small prescribed densities. The extension agrees with the original function on a set of density bounded below **before** specifying these errors, by choosing a single large starting component. The menus can all be found by finite search.

We now work on a set $A$ of density close to one. Require for each identity that at every root in $A$ the probability over all increments of an $A$-cube failing it be $\le\epsilon$, where $\epsilon>0$ is sufficiently small in terms of $s$ only. This follows from the preceding conclusion by Markov's inequality, using the **sum** of the exceptional fractions and losing as little of $H$ as desired. Level zero functions are then constant on $A$ by comparing any two vertices with a common third one. In subsequent steps we may shrink $A$ by a prescribed small amount. This never increases the probability of failures at any remaining root. Thus an identity obtained with sufficiently small total failure can be installed as a new rootwise identity. The smallness of $\epsilon$ and the required minimum density depend only on the order and are uniform in the size of the hierarchy.

Concretely one can prescribe a budget for the sum of failure probabilities at a node of the construction, first spending at most one fourth on the top menu failures. After the number of child systems is bounded, require their aggregate splitting loss multiplied by $2^k$ to be below another fourth. Each child domain is a set of vertices in the original group, so charging a deletion uses the uniform marginal of an original vertex, irrespective of the menu entry selected. Divide the rest between the surviving child components. At the initial split the number of components is at most $2/\sigma$ and every nonempty component has size at least $\sigma|H|/2$ from its edge extensions. Thus the initial agreement is fixed before these budgets. Choosing the total failure smaller than $\epsilon$ times the desired root loss gives the asserted simultaneous rootwise conclusion without a later factor depending on hierarchy dimension.

#### Gluing, rank reduction and extension of identities

Here is a qualitative version of the reduction in M §§3.2, 3.4–3.6. It includes the bookkeeping for faces that can occur **outside** a starting cube system. We want $D(k,t)$, $k\ge t\ge1$, with the coefficients at the top level $r=t-1$ satisfying the compatibility rules below. All error requests are positive rationals. We use two alternatives.

* Obtain the stated identity or compatibility on $A$-cubes outside an arbitrarily small requested fraction, with bounded integer coefficients.
* Find some $0\le R<t$ and bounded integer combination $\phi=v\cdot f_{\le R}$ with $v_R\ne0$ and $\partial^R\phi=0$ on a fraction $\nu>0$ of all cubes, each of them an $A$-cube. Call this a relation of level $R$. The lower bound on $\nu$ may depend on the error request and the current bounds.

The following elementary observation finds relations. Suppose that on a positive fraction of $k$-cubes one has a fixed linear identity involving functions at vertices $|\omega|\le R$. To isolate a vertex $\omega$, use translations of the cube parameters by independent uniform multiples of the vectors which increase just $h_i$ for $i\in\omega$, and of $(-j,1,\ldots,1)$ for $|\omega|<j\le R$. Each other form is fixed by at least one of these $R$ directions. The target changes by a unit multiple at each step since $P>k$. The probability that the identity holds at all corners of this parallelepiped is at least the original fraction raised to $2^R$, by repeated squaring along each direction. Alternating leaves an exact order-$R$ identity for the function at the chosen vertex on uniform cubes, with all required vertices in $A$ if the original identities were on $A$-cubes. When $R=0$ the observation is immediate. A version we also use allows arbitrary terms on a lower face and terms only of size $|\omega|\le R$ on the opposite upper face. For a target on the upper face, the direction increasing that face's increment already kills the whole lower face.

Use **normal form** for $D(k,t)$, with $b_j(c,\omega)=0$ if $|\omega|>j$. To do this at level $j$, subtract multiples of the indicator of the lower face $\{\omega:\omega\subseteq I\}$ in decreasing order of $|I|>j$ to kill the entry at $I$. Its contribution is a derivative of $f_j$ of order $|I|$, expressible in lower levels by splitting into $(j+1)$-faces. This is done downwards in $j$. Denote the linear transformation on that level by $N_j$. It preserves alternating sums over faces of dimension $k-j$, since each such face meets a subtracted face in an empty or positive-dimensional face. These sums determine the result, by using faces with $j$ fixed coordinates and summing over parallel faces to get all upper faces with $\le j$ fixed coordinates, then descending on vertex size. This operation requires lower identities on faces. If these hold outside an arbitrarily small fraction of $A$-cubes in their dimensions, the total loss is arbitrarily small by the uniform face marginals.

Glue two cubes $c^0,c^1$ along the common upper face in direction $i$, taking the two lower faces as the new cube $c$. In other words the three parallel faces have offsets $0,u,v$ in the direction $i$, the inputs use $(0,v),(u,v)$ and the output $(0,u)$. Sample the base, other increments, $u,v$ independently. Subtract the two derivative identities in normal form. Unless there is a relation, the coefficient vectors agree on the shared upper face outside an arbitrarily small fraction of triples of valid inputs. Indeed if failures are frequent, fix all coefficients by pigeonholing and take the highest differing level $R$. Terms on the common face then involve only vertices $|\omega|\le R$. Use the preceding isolation argument with the common-face offset $v$ to kill **both** external faces, then the other participating coordinates and the size directions on that face. Explicitly use base shift $-j$, shift $+1$ in $v$ and in all other face increments for the size-$j$ test. A differing coefficient yields a relation. The successful gluing gives an identity on $c$. If $c$ already has a normal identity, its top vector must agree with $N_{t-1}$ of the joined lower-face vectors, again up to arbitrarily small exceptional fraction or a relation. Subtract the two normal identities, fix all coefficients and isolate a differing vertex with $R=t-1$. These are the two compatibility rules. All pigeonholings here are over bounded integer tables.

For clarity we explain how to make the rootwise identities valid on all but an arbitrarily small fraction of $A$-cubes, or get a relation. Process the hierarchy levels in increasing order and then the desired function. At the current step all required lower identities are available to any prescribed accuracy, or already gave a relation in a lower level. Given an $A$-cube choose one independent uniform auxiliary offset in each direction. Split the cube into $2^k$ cubes, each going from one original vertex to the auxiliary offsets in all directions. For any original cube these small cubes have uniform increments at their respective roots. With probability at least $1/2$ they are all $A$-cubes with valid identities. Indeed each extra vertex is uniform, and one uses the rootwise assumption and a union bound, taking $1-\mu(A)$ and $\epsilon$ sufficiently small in terms of $k$.

Reassemble by the preceding gluing in a fixed order. In the unconditional average over original cubes and auxiliary offsets every intermediate cube is uniform and every gluing triple has the displayed uniform law. In an unglued coordinate the current increment is the auxiliary offset minus either zero or the original increment, and the translated base remains independently uniform. Thus except for arbitrarily small total loss all needed normalizations and gluings work or there is a relation.

More explicitly at each reassembly step fix one bounded identity per cube wherever one has been obtained, apply the shared-face test to this table, and install the new identity whenever some successful gluing exists. Previously fixed choices need only be valid, regardless of which offsets generated them. The failure bound for the final $A$-cubes is at most twice the sum of the error budgets, since on a failing cube at least half the auxiliary choices would have to incur such an error. The number of gluings is fixed and coefficient sizes grow by finite sums and products independent of these budgets. This proves the extension claim. Apply the two compatibility rules also to the resulting top table.

We explain why a relation allows one to decrease the integer

$$
I=\sum_{j<t}(j+1)\dim f_j .
$$

A relation at $R=0$ gives an exact dependence among constants. For $R>0$ we will obtain $D(R,R)$ for $\phi$ to any specified total accuracy or a new relation of strictly smaller level. In this process we can call the preceding extension argument afresh for all $f_j$, $j\le R$, to whatever accuracy is needed. Any relation it produces has level $<R$. Thus $\phi$ has $D(R+1,R)$ to arbitrary accuracy, by splitting higher derivatives into faces. Start with the positive fraction $\nu$ on which $\partial^R\phi=0$.

First, a translation rule. If $D(R,R)$ holds on a set $U$ of $A$-cubes, it can be made to hold on all $A$-cubes having a fraction at least $\alpha>0$ of translates in $U$, except for a requested small fraction or with a lower relation. Indeed put the translate on the upper face of an $(R+1)$-cube, combine its identity with $D(R+1,R)$ and normalize the resulting coefficient array. The left side is the derivative on the lower face alone. If an upper coefficient is nonzero frequently, fix the table and isolate a highest-level nonzero term there, using the lower-face version of the observation. Otherwise the identity is on the lower face alone. Choose all exceptional fractions here smaller than the desired loss times $\alpha$ divided by the number of tests. This also shows that if $D(R,R)$ holds on a set with a fixed positive proportion of roots for each increment tuple in $V\subset H^R$, then it holds on the $A$-cubes with directions in $V$ up to an arbitrarily small total loss. Initially take $V$ to be the directions having at least $\nu/2$ good roots. Then $\mu(V)\ge\nu/2$.

Next, holding all directions except one fixed, replace each fiber $B\subset H$ of $V$ by

$$
\{u:\#\{v:v,v-u\in B\}\ge\gamma|H|\}.
$$

The same conclusion holds for the new direction set. For each new tuple at least half of all roots admit at least $\gamma|H|/2$ gluings in the old directions with all vertices in $A$. In fact for each representation $u=v-(v-u)$, all three faces have vertices in $A$ with probability $\ge1-3\cdot2^{R-1}(1-\mu(A))$ over the root. Thus the expected fraction of unusable representations is below $1/4$, and at least half the roots retain half the representations. Apply the shared-face rule, then the translation rule. In detail, if old losses and gluing exceptions sum to $\xi$ counting the two inputs separately, the fraction of all tuples that are new tuples with fewer than $1/4$ successful roots is at most $8\xi/\gamma$ by counting triples. Omitting them and using translation with $\alpha=1/4$ costs arbitrarily little.

Here is a useful simplification of the growth argument of M §3.6. For any fixed $a_0>0$ and sufficiently large $P$, a bounded number of these fiber operations takes **every** fiber of density $\ge a_0$ to all of $H$, for a suitable fixed $\gamma>0$. For $B$ of density $d\ge a_0$, every nonconstant character has Fourier coefficient on $1_B$ of magnitude $\le(1-c a_0^2)d$ for an absolute $c>0$. Its values are uniform on roots of unity of order $\ge P$, so an arc of length $a_0/4$ in turns contains at most half of $B$ even when centered at the phase of the coefficient. Start at $q_0=1_B$ and use $q_{j+1}(x)=\mathbb E_y q_j(y)q_j(y-x)$. By Parseval $q_j\ge d^{2^j}/2$ everywhere for a bounded $j\ge1$, since the sum of nonconstant Fourier contributions is at most $d((1-ca_0^2)d)^{2^j-2}$. Outside the iterated fiber $q_j\le(2^j-1)\gamma$ by induction, separating pairs in the preceding fiber from pairs with one point outside it. Choose $\gamma$ small enough. Now take $a_0=\nu/2^{R+1}$ and saturate the coordinates one at a time. After the first coordinate the resulting set contains $H$ times a set of density at least $\nu/4$, by taking fibers of density at least $\nu/4$. Continue on the remaining coordinates, halving the guaranteed density at each step. Monotonicity gives the full direction set at the end. All steps, thresholds and the number of calls to the translation rule are fixed before choosing the small working errors. This proves the desired $D(R,R)$ or yields a lower relation.

Here are explicit choices for this part of the parameter order. Suppose $P\ge4/a_0$. At most $(a_0/4+1/P)|H|$ points have their character in the indicated arc, since the order of the character is a power of $P$. At least half of $B$ therefore costs $1-\cos(2\pi x)\ge8\|x\|_{\mathbb R/\mathbb Z}^2\ge a_0^2/8$ in the direction of the Fourier coefficient. One may take $c=1/32$. Choose

$$
 J=2+\lceil128/a_0^3\rceil,\qquad
 \gamma=2^{-J-2}a_0^{\,2^J}.
$$

Then $(1-ca_0^2)^{2^J-2}\le a_0/2$, by bounding its reciprocal below by $1+(2^J-2)ca_0^2$. The nonconstant contribution at $J$ is thus at most $d^{2^J}/2$, whereas $(2^J-1)\gamma<d^{2^J}/2$. Use $RJ$ direction operations. For a desired loss $e$ at one operation, require old loss and gluing loss each at most $\gamma e/128$, and allow $e/2$ for the translation back from the successful roots. The preceding estimate gives total cost at most $8(3\gamma e/128)/\gamma+e/2<e$. Read these requests backwards through the $RJ$ operations and then the initial translation with threshold $\nu/2$. Neither $J$ nor $\gamma$ depends on these later accuracies. If at any point a new relation replaces the task, its smaller level is the induction parameter. Its density bound may be smaller and supplies a new schedule at that lower level only.

If the new identity has compatible normal top coefficients, the cocycle calculation below gives a bounded integer vector $\lambda(x)$ for which subtracting $\lambda(x)\cdot f_{R-1}(x)$ from $\phi(x)$ leaves a function $\phi_0$ with $D(R,R-1)$, off an arbitrarily small fraction. Indeed the normalized top cancels. If compatibility fails the relation has lower level. Thus by descending $R$ we reach a dependence among constants or obtain such a $\phi_0$. In the latter case shrink $A$ slightly to install its rootwise identity.

Apply the two compatibility tests to the normalized $D(R,R)$ table after the last translation, with all lower identities requested to the necessary accuracy. For $\ell=1$ take the integer version of $\lambda$ below. In the derivative of $\phi-\lambda\cdot f_{R-1}$ the raw top array is $b-\lambda(c_\cdot)$. Its normal form is zero. Normalizing uses only derivatives of the lower functions on a bounded number of faces and hence an arbitrarily small additional loss. Now put $a=v_{R,j}\ne0$ and replace every surviving function through level $R$ by $\widetilde f=f/a$, also setting $\widetilde\phi_0=\phi_0/a$. The deleted function is
$$
f_{R,j}=\widetilde\phi_0+\lambda\cdot\widetilde f_{R-1}
      -\sum_{(i,l)\ne(R,j)}v_{i,l}\widetilde f_{i,l}.
$$
This pointwise substitution uses only bounded integer coefficients. The relations for the surviving functions through level $R$ scale together. Their right sides did not involve the deleted function. In higher identities use the displayed substitution and multiply coefficients on unchanged old terms through level $R$ by $a$. At $R=0$ use the exact relation of constants, with no new function. In either case the integer $I$ has decreased.

Consequently for $D(k,t)$, $k\ge t\ge1$, one can obtain both compatibility rules with arbitrarily small loss on $A$-cubes after modifying the hierarchy. Choose a total allowed vertex loss and divide it over at most $I$ rank reductions. A failed compatibility or extension gives a relation. Its level can drop at most $t$ times before a rank reduction. On each new call use the original rootwise hypotheses for the current hierarchy. The required prime thresholds and the coefficient bounds can be carried in these nested integer inductions, taking maxima over the bounded intermediate data. This argument uses no rate of decay in the hierarchy dimension.

#### The cocycle calculation

We supply details of the version of M §3.3 used here. For $r=t-1$, $\ell=k-r\ge1$, suppose the normal top coefficients $b$ obey the two compatibility rules on triples of $A$-cubes, outside an arbitrarily small fraction. Fill missing entries by zero, charging all triples involving them to the loss. We claim that up to an arbitrarily small final exception on $A$-cubes,

$$
 b(c,\cdot)=N_r(\lambda(c_\cdot)),\qquad
 \partial^\ell\lambda\in\mathbb Z^d\quad\text{on all cubes of }H,
$$

where $d=\dim f_r$ and $\lambda:H\to\mathbb Q^d$ is bounded in terms of the coefficient bound, dimension and order. In particular $N_r(\lambda(c_\cdot))$ is integral on every cube, by the determining face sums. For $\ell=1$ subtract $\lambda(0)$ so that $\lambda$ itself is integral, as required in the rank reduction.

Fix an $\ell$-face and take the alternating sum of $b$ on it, using signs from its free coordinates only. The compatibility rules give three identities. The sum on a common face is the same from either cube. On an external face it agrees between the input using it and the output. If the gluing direction is free in the face, the output sum is the first input sum minus the second. This follows by cancellation of the shared terms and the face-sum property of $N_r$.

Thus, up to arbitrarily small loss, this sum is a function only of the restricted cube and the set of free coordinates. Here are details for possible exceptional completions. Two independent completions of an $\ell$-cube at a specified face are compared through a third independent list of the $r$ extra increments, changing one increment at a time and adjusting the base to preserve the face. In a change fixing a lower face use the external-face rule, and for a fixed upper face use the common-face rule. Conditional on the first two completions being given $A$-cubes, every extra vertex required along both paths either is an old vertex or involves a fresh uniform increment. The union bound ensures probability $\ge1/2$ that all the required cubes are $A$-cubes. Before conditioning, each comparison triple has the uniform gluing law. Hence the fraction of pairs of $A$-completions disagreeing is at most twice the sum of the triple losses. Every restricted $A$-cube has a fraction at least $1/2$ of its completions in $A$ by the same vertex count. Taking a most frequent value therefore loses arbitrarily little. Opposite choices of a fixed coordinate agree up to arbitrarily small loss by comparing the upper face of the output with the lower face of the second input. In this comparison one fixes the restricted cube and chooses the other offsets freely, with the same positive proportion of $A$-completions. Finally the third identity passes to triples of $\ell$-cubes by adjoining the same random remaining increments to all three. This gives a function $\rho$ for each set of free coordinates, with

$$
\rho(c)=\rho(c^0)-\rho(c^1)
$$

on triples of $A$-cubes of dimension $\ell$ up to arbitrarily small loss.

We solve this last equation by finite linear algebra. Choose a small $\theta>0$ in terms of $k$. Exclude $A$-cubes $c$ having a fraction $>\theta$ of faulty triples in some direction with $c$ as output and all three cubes in $A$. The excluded fraction is arbitrarily small. Use the near-full system construction above to avoid them. Let $S$ be the intersection of its top layer with the $A$-cubes. For each $c\in S$ and direction $i$ the proportion of auxiliary offsets giving two inputs in $S$ and the exact equation is at least $1-\eta$, where $\eta=O_k(\theta+1-\mu(A))$ can be made a sufficiently small constant. Indeed the opposite faces of $c$ belong to the system and each has almost all extensions.

Write $A'$ for $A$ intersected with the system's vertex set and $D$ for $\partial^\ell$ from functions on $A'$ to functions on $S$. Let $\sigma$ average a function on $S$, extended by zero, over increments at each root in $A'$. Let $T_i$ average the difference of its two input values over the just specified good offsets for each output, normalizing by their number. Then $T_i$ fixes $\rho$ and the image of $D$. With no restrictions the product of these averaging operators in all directions equals $D\sigma$, by expanding the $2^\ell$ choices of external vertex with their signs and independent uniform new increments. With the restrictions,

$$
\left\|T_1\cdots T_\ell-D\sigma\right\|_{\infty\to\infty}\le O_k(\eta)<1/2.
$$

Indeed in the unrestricted expansion starting at $c\in S$ the first bad choice has conditional probability $\le\eta$ at each step on each branch, and conditioning an average of a difference costs at most $4\eta$ times the sup bound. Write $L$ for this difference of operators. The matrix $1-L$ is invertible and preserves the image of $D$, hence its inverse preserves that image as well. Since $(1-L)\rho=D\sigma\rho$, we have $\rho=D\lambda$ on $S$ with rational $\lambda$. Normalize $\lambda$ to have mean zero on $A'$ and extend it by zero. At each root in $A'$ the probability of leaving $S$ is $O_k(\eta)$, by successive extension and a union bound on vertices outside $A$. Averaging the unrestricted derivative gives $\lambda(x)$ and omitting cubes outside $S$ costs $O_k(\eta)\|\lambda\|_\infty$. Hence $\|\lambda\|_\infty\le 2\|\rho\|_\infty$. In particular one may require $2^{k+1} k\eta<1/2$, as coupling a branch with unrestricted choices up to its first bad offset costs at most $2\ell\eta$ on a unit input, with $2^\ell$ branches. Shrink the original upper bound on the hole $1-\mu(A)$ and then the near-full extension loss if necessary, using only $k$ for this fixed test.

For completeness, a function $p$ into any of the abelian coefficient groups used here with $\partial^j p=0$ except on a sufficiently small constant fraction $\epsilon'$ of all cubes agrees with a function having $\partial^j=0$ everywhere at every root where at least half the cubes pass. Predict its root value from the other vertices by solving the derivative equation. For two uniform independent increment lists at a fixed root, subdivide the cube of the second list using the first as auxiliary offsets. Alternating cancellation expresses its derivative as the alternating sum of the derivatives on the small cubes going from each vertex to the auxiliary offsets. All small cubes other than the one at the root are uniform unconditionally on the two lists. Hence the predictions agree with probability $\ge1-2^j\epsilon'$. Choose a most frequent prediction at each root, which agrees with $p$ at the stated roots. At any fixed cube use fresh auxiliary offsets. The predictions at its vertices alternate to zero by the same cancellation and all are the most frequent ones with positive probability if $2^{2j}\epsilon'<1$. This proves the assertion.

Apply this to $\lambda\bmod\mathbb Z^d$. Every root in the chosen domain has more than half its cubes in $S$. Off the domain take bounded representatives of the corrected function. Thus the required integrality holds everywhere. For any two choices of the free coordinates, the resulting $\lambda$'s have the same $\partial^k$ on all but an arbitrarily small fraction of $A$-cubes by summing their face identities over the parallel faces with the outer signs. The same correction argument on their difference over $\mathbb Q^d$ shows it agrees with a constant on all but an arbitrarily small fraction of $A$. Indeed all but that fraction have more than half their cubes passing, and an everywhere vanishing real derivative forces constancy by averaging over increments at each root. Consequently a single $\lambda$ works, discarding the error sets for all faces. The determining sums give the claimed normal form. All small final errors in this calculation can be prescribed, since the only fixed losses from $1-\mu(A)$ enter tests requiring a fixed positive proportion or a contraction. To make this last distinction quantitative, at a root in $A$ the chance of leaving $A$ is at most $(2^k-1)(1-\mu(A))$, chosen smaller than $1/4$. If the derivative on $A$-cubes fails on absolute mass $\xi$, the roots in $A$ missing the half-success test have absolute mass at most $4\xi$. Choose the fixed hole and the failure budgets small enough for the global correction test as well. The fixed hole therefore imposes no lower bound on the final error inside $A$.

#### Realizing the hierarchy by polynomial orbits

We detail the algebraic step in place of M §4's particular extension bound. With the rootwise hypotheses, $D(s+1,t)$ for $0\le t\le s$ gives agreement with a degree-$s$ nil-polynomial on $A$ except for any prescribed small fraction. Induct on $(s,t)$ in lexicographic order. For $t=0$ extend the function by zero off $A$. The rootwise bound and the density of $A$ allow the correction argument just given, making the function constant on $A$. For $t>0$ first apply rank reduction and compatibility, writing $r=t-1$, $h=s+1-t$. We obtain a bounded vector $\lambda$ with $\partial^{h+1}\lambda$ integral everywhere, and the top coefficients are $N_r(\lambda(c_\cdot))$ up to arbitrarily small loss. By the smaller-degree assertion each component of $f_r$ agrees with a nil-polynomial of degree $r$ outside a prescribed small fraction of $A$. At $r=0$ these are constants. Remove the exceptional vertices.

We need two constructions for a single such component $F(r_0(x))$ and corresponding scalar $\lambda$. Let $G,\Gamma$ be its group and lattice. With $z$ in ordered coordinates, write

$$
 F(yz)=\sum_{\beta} F_\beta(y){z\choose\beta}
$$

where the binomial means the product of coordinate binomials, $w(\beta)\le r$ is weighted degree, $F_0=F$, and $F_\beta$ has weight $\le r-w(\beta)$. These statements follow by triangular multiplication and ordinary interpolation. The functions $F_\beta(r_0(x))$ in levels $r-w(\beta)$ form a hierarchy with exact identities on **every** cube. Here are details.

On any cube lift the orbit at integer arguments to a group cube. Its ordered coordinates of weight $i$ have Boolean degree at most $i$ by expansion. Conversely such arrays are exactly the upper-face group of §4, by factoring out faces in order of increasing size. We can choose this lift bounded, by successively reducing its face factors modulo the lattice of their level. Right multiplication by a lattice element on the face does not change earlier vertices and preserves the quotient array. Thus $r_0(c_\omega)\gamma_\omega$ form a group cube with bounded lattice elements $\gamma_\omega$. The order $r-w(\beta)+1$ derivative of $F_\beta$ on this lift vanishes. Moreover
$F_\beta(y\gamma)-F_\beta(y)$
is a bounded integer combination of the $F_{\beta'}(y)$ for $w(\beta')>w(\beta)$, by substituting $\gamma z$ for $z$. Translation preserves the highest weighted part of each coordinate polynomial, and the binomials evaluated on lattice arguments are integers. This proves the hierarchy assertion independently of the coefficients of $F$.

For the second construction put $W$ equal to the space of polynomials in $z$ of weight $\le r$, with the preceding binomial basis, and $V=W^*$ with its dual basis. Denote evaluation by $\operatorname{ev}_z$. Use the action

$$
 (g\cdot v)(J)=v(z\mapsto J(gz))
$$

so that $g\cdot\operatorname{ev}_z=\operatorname{ev}_{gz}$. Take the semidirect product

$$
 (g,v)(g',v')=(gg',v+g\cdot v')
$$

and give the dual coordinate at $\beta$ weight $h+w(\beta)$. This is a filtered group of degree $\le h+r=s$. Indeed the action of a level-$i$ element minus the identity raises dual weights by at least $i$, by the same substitution. It has the lattice $\Gamma\ltimes\Upsilon$ with $\Upsilon$ the integer dual grid. Its displayed coordinates have the same triangular and polynomial properties as ordered coordinates. More generally a triangular weighted polynomial law with unit additive leading terms and mixed corrections of weight at most the output weight has the rational group presentation used here when the coefficients are rational. Translation acts faithfully on the finite space of polynomials of bounded weight by unitriangular matrices. The tangent matrices form the rational Lie algebra by differentiating commutators. For any group element the finite matrix powers extend polynomially to real powers within the group, since membership is given by the polynomial formula for the matrix in terms of the image of the origin, and the identities hold at all integers. Their derivative gives the finite matrix logarithm in the tangent space. Its coordinates in the tangent basis are triangular with diagonal one, by differentiating the powers in the group coordinates. This identifies the group with that algebra by polynomial substitutions. For an integer grid lattice use as ordered generators the group elements with one unit coordinate. Real powers and ordered products give another weighted triangular polynomial change, integral with integral inverse on integer points by successive reduction. Thus passage to ordered coordinates preserves the lattice convention and weight bounds. The same argument applies to the other coefficient groups below.

Write $m=P^b$. Let $p$ be the lifted polynomial for $r_0$ on $\mathbb Z^a$. We may arrange $p(0)=1$ by first choosing the right lattice translate with $p(0)=r_0(0)$, then translating on the left and adjusting $F$. Lift $\lambda\bmod1$ to an ordinary polynomial $l$ on $\mathbb Z^a$ of degree $\le h$ by lifting its binomial coefficients. Indeed vanishing differences give the Newton formula on the nonnegative grid, then on all integers by the same difference recurrences.

We use the following denominator check. The map $p(x)^{-1}$ followed by evaluation in $V$ need not have period $m$ modulo $\Upsilon$. For example take $p(x)=x/P$ in the additive real line with lattice $\mathbb Z$, and allow weight two in $W$. Then $\binom{-x/P}{2}$ changes by $1+x/P$ under $x\mapsto x+P$. Even for a shift by $P^2$, multiplying this evaluation coordinate at $x=1$ by the corresponding change of $l(x)=x/P$ gives $P\binom{-1/P}{2}=(P+1)/(2P)$, still nonintegral. We allow a larger period. There is a bounded integer $C$ such that

$$
 \operatorname{ev}_{p(x)^{-1}}\in P^{-Cb}\Upsilon\qquad (x\in\mathbb Z^a).
$$

Work with $P>s$, $m=P^b$ and $D_0=0$, $D_i=1+iD_{i-1}$. All binomial coefficients of every coordinate of $p$ of weight $i$ have denominators dividing $P^{bD_i}$. Indeed the mixed part of the ordered multiplication law at weight $i$ is an integer-valued polynomial in lower coordinates of ordinary degree at most $i$. An integer-valued polynomial of degree at most $i$ has integral binomial expansion by finite differences. On arguments in $P^{-bD}\mathbb Z$ it takes values in $P^{-ibD}\mathbb Z$. To see this, in $\binom{u/P^{bD}}j$ every prime power in $j!$ cancels by counting multiples of that power among the $j$ consecutive factors with step $P^{bD}$, a unit at every prime dividing $j!$.

The periodicity test can itself be run on a finite box. For each input axis $\ell$, the coordinates of $p(x)^{-1}p(x+m e_\ell)$ are polynomials of ordinary degree at most the group degree. They take integral values on the integer grid if and only if all their binomial coefficients are integral, checked by the finite differences at zero. Sufficiency holds also at negative integers since $\binom{-n}{j}=(-1)^j\binom{n+j-1}{j}$ for $n>0$.

For a nonconstant multi-index $\beta$ choose any axis $\ell$ with $\beta_\ell>0$. In $p(x+m e_\ell)=p(x)\gamma(x)$ the coordinates of $\gamma(x)$ are integral. By induction the difference of the weight-$i$ coordinate and every binomial coefficient of that difference have denominators dividing $P^{biD_{i-1}}$. If the coordinate has binomial coefficients $c_\beta$, then the coefficient of the difference at $\beta-e_\ell$ is
$$
m c_\beta+\sum_{j=2}^i\binom mj c_{\beta+(j-1)e_\ell}.
$$
All the $\binom mj$ in this sum are multiples of $m$, since $j<P$. Divide by $m$ and descend on total degree. The constant coefficient is zero by $p(0)=1$, proving the induction. Each polynomial $z\mapsto\binom{z^{-1}}{\beta}$ in ordered coordinates has degree at most $r$ and is integer-valued on the integral grid. We may therefore use $C=rD_r$ in the inverse evaluation bound. The same difference calculation for $l$ gives denominator dividing $m$ for every nonconstant coefficient. A shift by $P^{(C+1)b}$ in one coordinate now changes $l$ by an integer multiple of $P^{Cb}$. This proves the required period, also for $r=0$.

It follows that

$$
 x\longmapsto (p(x),l(x)\operatorname{ev}_1)
$$

is an adapted polynomial periodic modulo the new lattice with period $m'=P^{(C+1)b}$. Indeed the vector part in the left inverse times the translated value is the difference of $l$ times $\operatorname{ev}_{p(x)^{-1}}$, and that difference is divisible by $P^{Cb}$. The scalar constant of $l$ is irrelevant. Use $H'=(\mathbb Z/m')^a$. On it choose bounded representatives $(r_0(x),v(x))$ with $v(x)(1)=\lambda(x)$, where the $1$ evaluated here is the constant polynomial. Here and below tables on $H$ in expressions on $H'$ are pulled back by the reduction map. This is possible by right lattice translations, first in $G$, then in the constant dual coordinate by an integer, then in the higher dual coordinates by triangular reduction. In particular all bounds are independent of the size of the original lift.

The nil-polynomial $g'(x)=v(x)(F)$ has $D(s+1,t)$ on $H'$ with the desired scalar top coefficient $N_r(\lambda(c_\cdot))$ multiplying $F(r_0(c_\omega))$. To see this, choose a bounded cube lift by right factors $(\gamma_\omega,\psi_\omega)$ as above. Its constant dual coordinate is a Boolean polynomial of degree $\le h$. We may require this coordinate to be precisely $\lambda(c_\cdot)-N_r(\lambda(c_\cdot))$. This too has Boolean degree $\le h$ because its alternating sums on faces of dimension $h+1$ vanish, and the needed change is an integer array of this degree. Multiply on the right by that array times $\operatorname{ev}_1$, a lattice cube by the weight $h$. Now the lifted derivative of the vector coordinate evaluated at $F$ vanishes. Subtracting the lift gives at each vertex the correction

$$
 -\psi_\omega(z\mapsto F(r_0(c_\omega)z))
 = N_r(\lambda(c_\cdot))(\omega)F(r_0(c_\omega))
   -\sum_{\beta\ne0}(\psi_\omega)_\beta F_\beta(r_0(c_\omega)).
$$

This gives exactly the claimed cancellation with bounded lower coefficients.

Take the same enlarged period for every component, lifting all old tables by projection. Subtract the sum of the $g'$ from $g$. At the remaining vertices $F(r_0(x))$ agrees with its designated old level-$r$ function. Thus all level-$r$ terms cancel. Combine the old levels below $r$ with the $F_\beta(r_0(x))$ for $\beta\ne0$ in their indicated lower levels. In this hierarchy the difference has $D(s+1,t-1)$ except for the prescribed small fraction. This uses the exclusion of the exceptional **cubes** in the cocycle conclusion as well as the exceptional vertices. Shrink the vertex set to install the rootwise bound and apply induction at the same degree with fewer levels. Adding back the $g'$ gives a nil-polynomial on $H'$, using a direct product. Averaging translations by the kernel of $H'\to H$ gives one translate with at most the same exceptional fraction on the standard representatives $[0,m)^a$ of $H$.

We explain the restriction to these representatives, since simply restricting a periodic lift could lose the smaller period. Use $U$ the group of polynomials $\mathbb R^a\to G$ with coordinate of weight $i$ of degree $\le i$, for the new group $G$. Let $U_j$ require degree $\le i-j$ in that coordinate, with negative degree meaning zero. Pointwise multiplication is triangular on coefficients. Integer-valuedness in lattice coordinates on $\mathbb Z^a$ means integral binomial coefficients. Write $T_v p(z)=p(z+v)$. With the first coordinates of weight one use the group

$$
 (u,p)(v,q)=(u+v,(T_vp)q),\qquad p,q\in U_1 .
$$

Give the coefficient of index $\beta$ at target weight $i$ weight $i-|\beta|$. Substitution proves the filtered laws, since translating by a fixed vector lowers degree in the difference. The integer lattice uses $\mathbb Z^a$ and the integer-valued maps in $U_1$.

Let $Q$ be the translated lifted polynomial on the larger group, with bounded representatives $r_1(x)$ and scalar polynomial $F_1$. Write $Q(mu)=B(u)p_0(u)$ in $U$, where $p_0$ is integer-valued on integer inputs and $B$ has bounded coefficients. Reduce on the right in order of increasing **target** weight using the binomial basis. Then

$$
 x\longmapsto (u,(T_u p_0)p_0^{-1}),\qquad u=x/m
$$

is a homomorphism into the displayed group and is periodic modulo its lattice with period $m$. For $x\in[0,m)^a$ reduce the second component to a bounded $q$ by right multiplication in $U_1$. Thus $q(0)\Gamma=p_0(u)\Gamma$. Multiply it further on the right by the constant lattice element $q(0)^{-1}B(u)^{-1}r_1(x)$, which is bounded. Now the scalar polynomial $(u,q)\mapsto F_1(B(u)q(0))$ gives exactly the required values and has weighted degree $\le s$. This proves restriction with bounds independent of both periods. To see the degree bound directly, each weight-$i$ coordinate of $(T_u p_0)p_0^{-1}$ is polynomial of total degree at most $i$ in $(u,z)$ and vanishes at $u=0$. Its degree in $z$ is at most $i-1$, and the coefficient of $\binom z\beta$ has degree at most $i-|\beta|$ in $u$. For integral $u$ the lattice test follows by pointwise multiplication. None of the coefficients of $p_0$ enters the group presentation.

Here is one explicit choice of tolerances for the induction. Fix the original maximum order $n=s+1$. Choose a common lower density $1-\delta_n$ and root error bound $\epsilon_n$ satisfying the strict inequalities above for all orders through $n$. Carry a rational margin $m_0>0$ with $\mu(A)\ge1-\delta_n+m_0$, starting for example with $m_0=\delta_n/2$ by the initial Markov step. Measure all losses in the entire group. At a call with $t>0$ and requested error $\alpha$, put $u=\min(m_0,\alpha)/8$. Allow at most $u/(I+1)$ per rank reduction, with $I$ the initial rank. Once the dimension $d$ of the surviving top vector is bounded, apply the smaller-degree assertion to each component on the same domain with margin $m_0/2$ and error $u/(d+1)$. The union of all component exceptions costs at most $u$. Request the exceptional cube fraction in the top cancellation below $u\epsilon_n/2$, so restoring the rootwise bound for this identity costs at most another $u$ by Markov. Inherited identities are unchanged on retained cubes. The domain for $(s,t-1)$ still has margin $m_0/2$ after pullback to the larger group. Give this last call error $\alpha/2$. The loss is at most $3u+\alpha/2<\alpha$. All period exponents $b$ and hierarchy bounds are universally quantified before the recursive calls. This proves the arithmetic induction on $(s,t)$ and then the additive assertion by taking the exceptions smaller than the initial agreement fraction.

#### Recovering correlation

Here is the analytic deduction in finite form, using M §§5.1, 5.2 and 5.5. Work on $H=\mathbb Z/P$. With $\Delta_h f(x)=f(x)\overline{f(x+h)}$ put $S_j f(h_1,\ldots,h_j)=\mathbb E_x\Delta_{h_1}\cdots\Delta_{h_j}f(x)$. Induct on $s$ in the inverse assertion. For $s=1$ use $\|f\|_{U^2}^4=\sum_\xi|\widehat f(\xi)|^4$ and Parseval. A character is a circle orbit. For $s\ge2$ write $S_s f(x,y)$ with $x\in H^{s-1}$ and $y\in H$. In $y$ its Fourier coefficients are nonnegative, since it is an autocorrelation, and sum to at most one. Their squared sum averaged over $x$ is $\|f\|_{U^{s+1}}^{2^{s+1}}$. Thus for a positive fraction of $x$ we can choose a frequency $\kappa(x)\in P^{-1}\mathbb Z/\mathbb Z$ with coefficient at least a fixed positive quantity.

This frequency table has vanishing additive $s$-derivative on a positive fraction of all cubes in $H^{s-1}$. To see this take $R_y(x)=e(y\kappa(x))$ on the selected set and zero elsewhere. We need the following finite inequality for 1-bounded $R$ and $k_\omega$,

$$
 \left|\mathbb E_{z,x}R(x)\prod_{\omega\subseteq[s-1]}k_\omega(z+\omega\cdot x)\right|^{2^{2^{s-1}}}
 \le \|R\|_{U^s(H^{s-1})}.
$$

For each $\eta$ in turn apply Cauchy–Schwarz conditioning on $u=z+\eta\cdot x$. This squares the bound and replaces $k_\eta(u)$ by the conjugate conditional mean of the other factors. It is now an average over $s$ summands of $u$ of a product of 1-bounded functions each omitting at least one summand. Indeed take $z+(1-\eta)\cdot x$ and $(2\eta_i-1)x_i$ as summands. $R$ omits the first and each other vertex omits a summand in a differing coordinate. After all replacements expand independently. Write $x=\sum_{i=1}^s x_i$ with uniform vector summands. In the expansion at $\omega$ write the summands of $z+\omega\cdot x$ as $z_{\omega,i}+\omega\cdot x_i$ with $\sum_i z_{\omega,i}=z$. Conditional on these scalar splittings of $z$, every new factor omits one $x_i$. Successive Cauchy–Schwarz in these $s$ variables leaves the $U^s$ bound, proving the inequality.

Apply it for each $y$ with $R=\overline{R_y}$ and the vertex factors from $S_{s-1}(\Delta_y f)$. The average pairing is bounded below by the frequency selection, so by Jensen $\mathbb E_y\|R_y\|_{U^s}^{2^s}$ is bounded below. Orthogonality gives precisely the fraction of cubes with all frequencies defined and their **alternating** sum zero. Lift frequencies to $[0,1)$ and add independent uniform corrections from $\{-1,0,1\}$. Colliding vertices cost $O_s(1/P)$, and on a good cube with distinct vertices at least one of the $3^{2^s}$ assignments kills the integer derivative. Fix a successful table. Apply the additive assertion to obtain a nil-polynomial $\varphi(x)=F(r(x))$ matching the lifted frequencies on a fixed positive fraction.

We now encode the phase $e(y\varphi(x))$ on this set. The following construction gives a common orbit and a **finite** list of 1-bounded Lipschitz tests, with one test equal to that phase for all $y$ at each such $x$. Enlarge $G$ to $G'=\mathbb R\times G$ with first coordinate of weight one. Take $W$ the space of polynomials on $G'$ of weighted degree $\le s$, with the integer binomial lattice. Write

$$
 P u F(g)=F_0(u,g)+F_1(u,g)
$$

where $F_1$ has integer binomial coefficients and $F_0$ has bounded coefficients. For $z\in G'$ use $T_z w(a)=w(za)$, so $T_{z'}T_z=T_{zz'}$. On pairs $(z,w)$ with $w$ of degree $\le s-1$ take

$$
 (z,w)(z',w')=(zz',T_{z'}w+w').
$$

A coefficient of weight $j$ in the polynomial has group weight $s-j$. This is the same triangular calculation as before. The homomorphism $z\mapsto(z,T_zF_1-F_1)$ is filtered since a level-$i$ translation lowers weighted degree by $i$ in the difference. It respects the lattices. Apply it to the quotient orbit with representatives $z=(y/P,r(x))$, choosing any integer representative of $y$.

Take a finite list of tents $T(g)$ with plateaus covering the bounded representative box for $r(x)$. Each support lies strictly inside a shifted unit box in ordered coordinates, and therefore meets each right-lattice orbit at most once. Set $D(u)=(1-|u|)_+$. For each tent use the quotient observable

$$
 \sum_{a=(j,\gamma)\in\mathbb Z\times\Gamma}
 D(u+j)\,T(g\gamma)\,e\big(F_0(za)+w(a)\big),\qquad z=(u,g).
$$

Right lattice translation reindexes the sum and adds integers in the phase. It is 1-bounded because the $D$ translates sum to one. On compact representative boxes only a bounded finite list of terms can occur and all have bounded Lipschitz constants. At a matching $x$ choose a tent equal to one at $r(x)$. Then $\gamma=1$, and on the given lift $w(a)=F_1(za)-F_1(a)$, so the surviving phases are $e((y+jP)\varphi(x))=e(y\varphi(x))$. This proves the assertion, with the order of translation in the semidirect product explicit.

One resulting nilsequence $B(x,y)$ works on a fixed positive fraction of $x$. Use $\widehat a(\xi)=\mathbb E_y a(y)e(-\xi y)$ in the last variable. Outside this set one autocorrelation keeps every contribution nonnegative, because

$$
 \mathbb E_{x,y,v} S_s f(x,y)\overline{B(x,v+y)}B(x,v)
 =
 \mathbb E_x\sum_\xi \widehat{S_s f}(x,\xi)|\widehat B(x,\xi)|^2
$$

where both transforms are in the last variable. Hence for some fixed $v$ the pairing of $S_s f$ with the product $C(x,y)=\overline{B(x,v+y)}B(x,v)$ is bounded below in magnitude. This uses no assertion about exceptional paths between nearby points and no partition of unity.

Write the $s$ increments as $b_i+t$ with a common uniform $t$. Fix $b$ by averaging, and group the vertices by cardinality. We obtain a positive lower bound on the absolute average of

$$
 f(z)g(t)\prod_{j=1}^s K_j(z+jt),
 \qquad g(t)=C(b_1+t,\ldots,b_s+t),
$$

with $K_j$ 1-bounded. Eliminate $K_j$ by Cauchy–Schwarz along translations $(z,t)\mapsto(z+u_j,t-u_j/j)$ in turn. This bounds below

$$
 \mathbb E_{\mathbf u} S_s f(\mathbf u)\, S_s g(-u_1,-u_2/2,\ldots,-u_s/s).
$$

One can replace the denominator $a$ in an argument $-u/a$ by $ka$ at the cost of replacing $g$ by a product of $k$ translates and raising the lower bound to the power $k$, for positive $k$ prime to $P$. Fix the other increments. The two correlations in this coordinate have nonnegative Fourier coefficients $p_\xi,q_\xi$ each summing to at most one. The average is $\sum p_\xi q_{a\xi}$, whose $k$-th power is bounded by $\sum p_\xi(q^{*k})_{ka\xi}$, by Jensen and retaining the equal-frequency summands. The convolution is obtained by multiplying independent translates of $g$ and averaging their shifts. Jensen over the fixed increments and then selection of the shifts gives the claim.

Make all denominators $s!$ and absorb the common minus sign and division into the argument of the resulting nilsequence $g_1$. Now $\mathbb E_{\mathbf u}S_s f(\mathbf u)S_s g_1(\mathbf u)=\mathbb E_v\|f(\cdot)g_1(\cdot+v)\|_{U^s}^{2^s}$. Fix one shift and apply the smaller-order assertion, then multiply the resulting test by the shifted $g_1$. This proves the inverse assertion.

**The correlation bound in the last induction.** For $0<\alpha\le1$ and $s\ge2$ put $\tau=\alpha^{2^{s+1}}/2$. On at least a fraction $\tau$ of the $x$ the sum of squares of the nonnegative Fourier coefficients in $y$ is at least $\tau$, since this sum lies in $[0,1]$ and has average at least $2\tau$. Their sum is at most one, so we can take the selected coefficient at least $\tau$. The first pairing above is at least $\tau^2$. The Cauchy–Schwarz exponent and Jensen give a fraction of good frequency cubes at least

$$
 \beta=(\tau^2)^{\,2^{2^{s-1}}\,2^s}.
$$

At most $4^s/P$ of the cubes have a repeated vertex, since each difference of distinct vertex labels involves some independent uniform increment with coefficient $\pm1$. For $P>2\cdot4^s/\beta$ the lifted additive problem thus has input density $\beta/(2\cdot3^{2^s})$. Let $\sigma$ be its guaranteed matching fraction and $M_0$ a bound on the number of tests in the phase encoding. These are bounded-output data for $s,\alpha$. One test matches on a fraction at least $\sigma/M_0$ and its Fourier coefficient there at the selected frequency has modulus one. Autocorrelation therefore gives a pairing of size at least $\zeta=\tau\sigma/M_0$. After the $s$ eliminations and the denominator changes we may take the lower bound

$$
 \zeta^{\,2^s\prod_{i=1}^s (s!/i)}
$$

for the final average of $U^s$ powers. This rational number also suffices as the norm threshold in the smaller-order call. Products and substitutions use a number of factors fixed by $s$. In particular the second analytic invocation has parameters fixed by the bounds of the first, independently of the chosen $v,b$ or prime.

One may run the entire induction on algebraic complex tables. The lifted frequencies are rational, so all choices of coefficients, representatives and tents in the additive construction and phase encoding can be rational, giving roots of unity in the exponentials on the finite table. The smaller-order invocation can therefore be exact. Alternatively approximation of its 1-bounded input to within $\epsilon$ changes its cube average by at most $2^s\epsilon$ and the final pairing by at most $\epsilon$. The frequency and additive stages use exact tables, finite matrix inverses and integer parts, and all chosen loss bounds may be rational. The groups above depend on numerical presentation bounds and dimensions, with no dependence on $P$ or the coefficients of a nil-polynomial. The chart approximation at the start of this section therefore gives the models of §5 with slack. For precision about the induction, a bounded-output assertion here has the form “for each numerical input bound and rational error there is an output bound and prime threshold that work for all larger primes, all admitted exponents $b$ and all admissible finite tables.” Success, exceptional counts, and the alternative of a relation with a bounded positive reciprocal density all have fixed arithmetic definitions. A smaller-order assertion is used with parameters in a bounded range after the preceding bounds are chosen, so one can take a finite maximum of its witnesses. In the direction argument the number of steps is fixed from the *initial* relation density before requesting accuracies for individual steps, and a newly found relation restarts with strictly smaller level. This justifies the inductions on order, hierarchy level, rank and relation level even when the cube order is a variable.

More explicitly, a finite output code may include bounded representatives for every argument of the finite group, the rational presentation, the polynomial lift, its binomial period tests, and the observable evaluated on the representatives. In the inverse argument rational frequencies are lifted to rationals, the linear systems for $\lambda$ are rational, and all the polynomial and lattice reductions of this data keep rational coordinates. Tents in the phase encoding can use rational boxes and rational heights. A value of its exponential at a rational phase $a/b$ is the indicated power of the primitive $b$-th root of unity in the given orientation. At each order a finite product of such formulas is still a numerical expression. For unrestricted complex input one can equally first replace a table by a rational complex table in the unit disk to sup error $\epsilon$. A product of $2^{s+1}$ factors changes by at most $2^{s+1}\epsilon$. Use the bounded-output result at $\alpha/2$ and then take $\epsilon$ small enough for both the norm margin in powers and half the resulting correlation bound. This choice is made from $s,\alpha$ before the size of the input table. Sections 4 and 5 require only the algebraically coded version with the chart approximations.

### Quantitative distribution

We give the needed strength of the distribution argument following [Green–Tao, Theorems 2.9, 7.1](https://arxiv.org/pdf/0709.3562v6) and their [expanded correction, especially §§2, 3 and 5](https://arxiv.org/pdf/1311.6170v3). For a rational filtered presentation, $d$ variables and fixed positive discrepancy from the quotient integral for a 1-bounded test of bounded Lipschitz norm on $[L]^d$, there is a nonzero horizontal character $\xi$ from a bounded list, with

$$
 L^{|I|}\|\alpha_I\|_{\mathbb R/\mathbb Z}\le C
 \quad (|I|>0),\qquad
 \xi(P(x))=\sum_I\alpha_I {x\choose I}.
 \tag{7}
$$

Here $P$ is an adapted polynomial, and a horizontal character is a real linear functional on log coordinates killing brackets and integral on the lattice. In particular it is rational. All bounds may depend on the presentation, dimension, degree, discrepancy and Lipschitz bound. We only require the conclusion for sufficiently large $L$. We may freely use ordinary monomial coefficients by multiplying $\xi$ by a bounded integer. In either direction a change of basis uses only rational coefficients and terms of degree at least that of the new coefficient.

#### Three elementary estimates

**Estimate 1.** An affine sequence on a torus with a fixed positive discrepancy for a bounded Lipschitz test has a bounded nonzero frequency $k$ for which the slope $\alpha$ satisfies $\|k\cdot\alpha\|\ll1/L$, where $\|\cdot\|$ here denotes distance to an integer. Indeed a finite Fourier approximation to fixed accuracy follows by convolving with the product of the one-dimensional Fejér kernels $M^{-1}|\sum_{j=0}^{M-1}e(jx)|^2$. Their mass is one by expansion and their mass outside any prescribed neighborhood of zero tends to zero by the geometric sum bound. A nonconstant term has a large average and the same bound proves the estimate. The same proof works with $L$ replaced by a length comparable to $L$.

**Estimate 2.** For $L$ sufficiently large in terms of $D,\rho$, suppose $\|p(n)\|\le\epsilon'$ for a polynomial $p$ of degree $\le D$ on at least $\rho L$ points of $[L]$, where $\epsilon'$ is small enough in terms of $D,\rho$. A bounded positive integer multiple of each degree-$j$ coefficient is within $O_{D,\rho}(\epsilon' L^{-j})$ of an integer, including the constant. For a linear polynomial two good points at bounded distance $q$ give $\|q p_1\|\le2\epsilon'$. Write this norm as $a$. If $a>0$, the number of good indices is at most $(La+3)(2q\epsilon'/a+1)$ by counting intervals around integers after multiplication by $q$. This gives $a\ll_\rho\epsilon'/L$, then the constant estimate at one good index. For higher degree, positive proportions of positive increments $u$ have a positive fraction of pairs $n,n+u$ both good by counting. Apply induction to $p(n+u)-p(n)$ and pigeonhole the multiplier on its degree-$(D-1)$ coefficient $Du p_D$. The linear estimate in $u$ gives the claim for $p_D$. Multiply through and remove the leading term at cost $O_{D,\rho}(\epsilon')$ on $[L]$, then apply induction again. At each step choose the original smallness and length thresholds to meet the finitely many requirements.

**Estimate 3.** Suppose $\alpha,\zeta$ are bounded real vectors and for a positive fraction of $u\in[L]$,

$$
 \|\gamma+\beta u+\zeta\cdot\{u\alpha\}\|\le C/L,
$$

where braces denote coordinate fractional parts. Then either some bounded nonzero $k$ satisfies $\|k\cdot\alpha\|\ll1/L$, or some bounded positive integer $q$ satisfies $|q\zeta-l|\ll1/L$ for a bounded integer vector $l$.

To see the third estimate, the torus sequence $(u\alpha,u\beta)$ has a fixed discrepancy. In a fundamental cube the indicated points lie near a bounded list of affine hyperplanes, each with coefficient one in the last variable. For detail, take a fixed small width, put a tent equal to one on the inner half of each strip and zero outside it, and include tents at the boundaries of the fundamental cube. The maximum is periodic, bounded Lipschitz and has arbitrarily small integral for sufficiently small fixed width by slicing. The first estimate gives $\|l\cdot\alpha+q\beta\|\ll 1/L$. If $q=0$ we are done, so take $q>0$. Write $q\beta=-l\cdot\alpha+b+u_0$ for an integer $b$ and $|u_0|\ll1/L$. Put $v=q\zeta-l$ and $a=|v|$. Then on the good indices

$$
 \|q\gamma+u u_0+v\cdot\{u\alpha\}\|\ll1/L .
$$

Consequently $L|u_0|\ll a+1/L$ by counting the bounded number of strips $\|q\gamma+u u_0\|\le O(a+1/L)$ in the linear variable. If $La$ is bounded we have the second alternative. Otherwise divide the last strip condition with the $v$ term by $a$. In $(\{u\alpha\},u/L)$ it gives a bounded number of strips of thickness $O(1/(La))$ with bounded slopes and unit normal component in the first vector of variables. The number is bounded because $L|u_0|$ and $a$ were bounded before division. Thus when $La$ exceeds a sufficiently large **fixed** bound these points again force discrepancy by the same tents. Apply the Fourier calculation to the slope $(\alpha,1/L)$. Terms depending only on the last coordinate have exactly zero average for bounded nonzero frequencies once $L$ is large. Hence a nonzero frequency in the first coordinates gives the first alternative.

#### One variable

We prove (7) by induction on filtration degree $s$, then on $\dim\mathfrak g_2-\dim[\mathfrak g,\mathfrak g]$. A point is immediate and degree one is the torus estimate. Normalize the orbit $g(n)$ so $g(0)=1$ by right lattice translation and a bounded left translation absorbed in the test. Put $a=g(1)$ and write $g(n)=a^n g_2(n)$ with $g_2(n)\in G_2$. This holds since the projection to $G/G_2$ is linear. Choose coordinates on this quotient with lattice $\mathbb Z^m$. We can first arrange that the projection $\alpha$ of $a$ is in $[0,1)^m$ by right multiplication of $g(n)$ by $\gamma^n$ for a fixed lattice element $\gamma$. Neither operation alters horizontal nonconstant coefficients modulo integers.

Average the test vertically on the central torus $G_s/(G_s\cap\Gamma)$ by the finite Fourier approximation above. More explicitly the component of frequency $\lambda$ is the integral of $F(zy)e(-\lambda(z))$ in $z$ on this torus. It is Lipschitz with controlled bound and transforms under vertical translation by its character. One of finitely many components still gives a fixed discrepancy. Frequency zero descends to $G/G_s$ where the degree drops. This includes the case $G_s=1$. Otherwise rename the component $F$. It has integral zero and $|\sum_{n=1}^L F(g(n)\Gamma)|\gg L$. Expanding the absolute square gives $\gg L$ positive shifts $u$ with

$$
 \left|\sum_{n=1}^{L-u} F(g(n+u)\Gamma)\overline{F(g(n)\Gamma)}\right|\gg L.
$$

In particular $L-u\gg L$.

Use the relative square $K$ with level $j\ge1$ consisting of $(x,y)\in G_j^2$ with $xy^{-1}\in G_{j+1}$. Here $K=K_1$, with lattice $K\cap\Gamma^2$. In logs the level condition is that the coordinates agree modulo $\mathfrak g_{j+1}$, giving the bracket inclusions directly. Its last level is the diagonal $G_s$. Write $a^u=b_u\gamma_u$ with $\gamma_u\in\Gamma$ and $b_u$ bounded, projecting to $\{u\alpha\}$. In $K$ take

$$
 (b_u^{-1}g(n+u)\gamma_u^{-1},g(n)).
$$

The first entry is $\gamma_u a^n g_2(n+u)\gamma_u^{-1}$. Its log coefficient at positive degree $j$ agrees with that of the second entry modulo $\mathfrak g_{j+1}$, since conjugation raises levels in the difference and translating the argument of $g_2$ lowers polynomial degree in the difference. Both constant terms project to zero modulo $G_2$. Thus this is an adapted orbit. The test $F(b_u x\Gamma)\overline{F(y\Gamma)}$ has integral zero by varying the first central coordinate and is invariant under the last diagonal level. On the quotient by that level apply the lower-degree assertion. Its horizontal character lifts to one on $K$ and a single choice works for a positive proportion of shifts. Write it as

$$
 \eta_1(y)+\eta_2(xy^{-1}).
$$

These are its restrictions to the diagonal and to the first copy of $G_2$ respectively. The first kills $[G,G]$, and the second kills $[G,G_2]$ by commuting the two subgroups. Both are integral on their respective lattices.

Write $A_j,B_j$ for the binomial coefficients of $\eta_1(g(n))$ and $\eta_2(g_2(n))$. In the latter $B_0=B_1=0$ since $g_2(0)=g_2(1)=1$. Modulo $[G,G_2]$ all commutators are central. Applying the character to the displayed orbit therefore gives

$$
 \eta_1(g(n))+\eta_2(g_2(n+u))-\eta_2(g_2(n))
       +n\,\eta_2([\gamma_u,a]),
$$

with commutator convention $xyx^{-1}y^{-1}$. The commutator pairing followed by $\eta_2$ is an alternating bilinear form on $G/G_2$, integral on pairs of lattice basis elements. Since $\gamma_u$ projects to $u\alpha-\{u\alpha\}$, the last coefficient is $\zeta\cdot\{u\alpha\}$ for $\zeta=M\alpha$ and a fixed integral skew matrix $M$. Thus (7) on the relative square gives for the selected $u$

$$
 \left\|A_j+\sum_{l>j} B_l {u\choose l-j}
           +1_{j=1}\zeta\cdot\{u\alpha\}\right\|\ll L^{-j}
 \qquad(1\le j\le s).
$$

Apply estimate 2 at $j\ge2$. After multiplying by a bounded integer, $A_j$ for $j\ge2$ and $B_j$ for $j\ge3$ are within $O(L^{-j})$ of integers. In the equation for $j=1$ this clears the terms with $l\ge3$ up to $O(1/L)$. Use estimate 3 with the same multiplier included in $\zeta$. The first alternative gives (7) through $G/G_2$. The second does too if $M\ne0$, by taking a nonzero row of the integer multiple of $M$. When $M=0$ use estimate 2 again to obtain the same bounds also for $A_1,B_2$. If $\eta_1\ne0$ this already gives (7).

It remains that $\eta_2\ne0$ and $\eta_2$ kills $[G,G]$. Only **here** refine the filtration by intersecting levels $j\ge2$ with its kernel, keeping $G_1=G$. This preserves the bracket inclusions and drops the second induction index. Extend $\eta_2$ to a rational functional on the whole Lie algebra killing brackets. For every $j\ge2$ with $B_j\ne0$ choose a fixed rational $V_j\in\mathfrak g_j$ on which it is one. This is possible since the binomial coefficient of $\log g_2$ in degree $j$ lies in that level. Write $B_j=b_j+\epsilon_j$ with bounded-denominator $b_j$ and $|\epsilon_j|\ll L^{-j}$. Form the orbit

$$
 g'(n)=
 \left(\prod_j \exp(-\epsilon_j{n\choose j}V_j)\right)
 g(n)
 \left(\prod_j \exp(-b_j{n\choose j}V_j)\right).
$$

It is adapted to the old filtration by multiplication. Applying the extended functional leaves a polynomial of degree at most one, so it is adapted to the new filtration.

In reconstructing $g(n)$ the left factor is bounded and varies by $O(1/L)$ per step. The right factor modulo $\Gamma$ has bounded period and a bounded list of rational representatives. Indeed the rational elements with the displayed denominator bounds and $\Gamma$ lie in a fixed fine discrete group grid, containing $\Gamma$ with finite index. The action on the finite coset set by left multiplication gives a common exponent, and the binomial coefficients are periodic modulo it with period dividing the exponent times $s!$. Apply this permutation calculation to the entire ordered word, including its inverse if needed, before reducing a representative modulo the lattice. Subdivide into short intervals of fixed positive relative length and residue classes of this period. Freeze the left factor and replace the right factor by the fixed representative $\sigma$ on each piece. The test on $G/(\sigma\Gamma\sigma^{-1})$ obtained by inserting these factors has the same integral as the original by change of variables, with controlled norm. On one piece a fixed discrepancy persists. Apply the induction on the new filtration to $g'$ in the progression index. Its nonzero horizontal character is integral on the original lattice too because it kills commutators. Undo the bounded progression step and translate back by the origin of size $O(L)$, clearing bounded denominators. A degree $j$ error $O(L^{-j})$ contributes $O(L^{-i})$ in degree $i\le j$. The slow factors have the same coefficient bounds under the character, and the rational ones contribute only bounded denominators. This proves (7) in the remaining case. In particular the coset calculation is valid for a product even when the lattice is not normal. If $A$ is a rational element in the fine grid, the left action of $A^{\binom n j}$ on the coset set depends on the binomial coefficient modulo the exponent. Apply the permutations in word order to the lattice coset. One cannot multiply arbitrary representatives of separately reduced right factors to infer a period.

#### Boxes and several parameters

For an equal-side $d$-cube use all directions $v\in[B]^d$ with a large **fixed** $B$. For each $v$ an orbit on some line $x+nv$, $1\le n\le \lfloor cL/B\rfloor$, still has a fixed discrepancy. Indeed averaging over $x\in[L]^d$ costs $O_d(c)$ on boundary strips, using the orbit formula also outside the box. Fix $c$ sufficiently small first. The one-variable character list is independent of $B$. Choose $B$ so large that one character works for more than $s B^{d-1}$ directions. In descending order of degree $j$, higher terms already have integral monomial coefficients up to errors $O(L^{-i})$ in degree $i$, after a common bounded multiplication. Upon restriction to any of the selected lines these contribute integers up to $O_B(L^{-j})$ to degree $j$. Hence the homogeneous part of degree $j$ evaluated at each selected $v$ is within $O_B(L^{-j})$ of an integer. The evaluation matrix has full column rank, since a nonzero polynomial of degree $\le s$ vanishes at most $s B^{d-1}$ times on this grid, by variable induction. Clear a nonsingular minor and continue. This proves (7) with a bounded multiple of that character, even though the line origins can vary.

For boxes in $[-CZ,CZ]^d$ with all sides $\ge cZ$, tile by equal cubes of a sufficiently small fixed fraction of $Z$ and discard the boundary strips. Discrepancy persists on some cube. Translate back as above. Thus each nonconstant monomial coefficient of degree $j$ is within $O(Z^{-j})$ of an integer for a nonzero character from a bounded list. For log polynomials of ordinary degree $D\ge1$ without a specified filtration, take the lower-central term $\lceil j/D\rceil$ at level $j\ge1$. The resulting finite filtration makes the polynomial adapted, since all levels through $D$ equal the whole group. Constant polynomials use $D=1$.

This argument gives the constants by arithmetic induction. The relative square can increase dimension only when the first induction index drops. All rational presentations and choices of subspaces or lattice translates at a step range over finite lists once the bounds at the preceding steps are given. The scalar recurrences, interpolation and Fourier estimates use finite sums and the compact chart bounds already described. The induction assertion can use algebraic orbit coefficients and coded tests. For example after a vertical integration one can approximate the new test by a net test to a fraction of the retained discrepancy before invoking the induction hypothesis. For the maps on quotients used here the normalized box integrals are respected by projection, by first integrating out the coordinates of the rational normal subgroup in a basis adapted to it, or by the explicit tiling argument of §11 with the weighted expanding boxes. No dependence on orbit coefficient height enters any list of characters.

For the finite arithmetic reading, a discrepancy with a prescribed positive margin can be approximated from a chart grid to a small fraction of that margin. At each vertical frequency the integrand has a common Lipschitz bound in the torus variable, since the central action is polynomial on bounded representatives and the frequencies are bounded. Its Riemann sum on mesh $h$ thus has error at most a constant times $h$. A compact factor in the variable of a test can likewise be frozen on a finite chart net and the sample values rounded. These approximations preserve the fixed discrepancies after decreasing them by a chosen factor. The descent uses one lower-order result at this smaller rational error on one of a finite list of presentations. It requires no exact decision for the value of an arbitrary quotient integral. For the equal-box step the single-variable list is fixed by this reduced error and the input norm bounds. Only then is $B$ chosen, and the length threshold can be increased again to make all restricted lines long enough. Thus a single horizontal character really does work on the spanning collection of directions.

### The density input for §7

Here is a short deduction of finite Szemerédi from the inverse result just proved. The only color theorem used is finite van der Waerden, proved independently in §8.

For any degree bound, tolerance and minimum length $B$, a sufficiently long interval can be partitioned except for an arbitrarily small prescribed fraction into progressions of length $\ge B$ on which a given scalar polynomial varies modulo one by less than the tolerance. The threshold is independent of its coefficients. Induct on degree $j$, the constant case being immediate. Choose a length $L'$ sufficient for degree $j-1$ with half the tolerance and half the allowed exceptional fraction. For leading coefficient $\beta$, there is a bounded $q>0$ with $\|q^j\beta\|$ as small as desired in terms of $L'$ and the tolerance. Color $n$ by fine bins of $\{\beta n^j\}$, take a monochromatic $(j+1)$-term progression of step $t$ and difference $j$ times. This makes $\|j!t^j\beta\|$ small and we take $q=j!t$. Concretely for target error $\eta$ on $q^j\beta$ use bin width less than $\eta/(2^j(j!)^{j-1})$, since differencing costs at most $2^j$ times the bin width and the extra multiplier is $(j!)^{j-1}$. Split by residues modulo $q$ into lengths $L'$, losing at most $qL'$ points. In each new index the leading term is an integer polynomial up to the allowed small error, so the lower-degree assertion applies.

The same partition conclusion holds for a nilsequence of bounded complexity, with variation now in the usual absolute value. Process the ordered group coordinates in increasing weight, each time subdividing the progressions as above. If a coordinate polynomial has small variation modulo one, choose lifts in a single short real interval inside $[-1,2]$. The subtracted integers form a polynomial of degree no greater than the coordinate's weight on this progression. Indeed the next-order difference is integral and has magnitude less than one if the interval is sufficiently short. Newton interpolation covers short progressions too. Right multiply by the corresponding negative integer powers of the coordinate generator. The previous coordinates are unchanged, the current one has the chosen lifts, and later coordinates are still polynomials of the required degree by the weighted multiplication law. At the end use the compact chart modulus. Divide the allowed losses over the coordinates and choose intermediate length requirements backwards.

Now if $A\subset[N]$ has density $d\ge\alpha>0$ and no nontrivial $k$-term progression, $k\ge3$, work modulo a prime $4N<P<8N$, $P>k$. The average of $\prod_{j=0}^{k-1}1_A(x+jt)$ over $x,t$ is at most $1/P$, since consecutive differences for a progression inside $[N]$ agree as integers and a negative step can be reversed. For $d1_{[N]}$ in place of $1_A$ the average is bounded below in terms of $k,\alpha$, by taking small positive steps. Telescope and use Cauchy–Schwarz to bound below the $U^{k-1}$ norm of $f=1_A-d1_{[N]}$. Indeed for a target at $i$ use the $k-1$ shifts $(-ju,u)$ for $j\ne i$, each fixing the factor at $j$ and moving the target by a uniform increment.

The inverse theorem gives a 1-bounded nilsequence of bounded complexity with absolute average pairing against $f$ on $[N]$ at least $\kappa>0$, depending only on $k,\alpha$. Apply the partition with arbitrary minimum length $B$ and variation and loss each below $\kappa/10$. The sum over pieces of the absolute density deviations from $d$, weighted by their fractions of $[N]$, is at least $4\kappa/5$ by freezing the nilsequence on each piece. The signed sum has magnitude at most $\kappa/10$. Thus some progression has density at least $d+\kappa/4$. Iterate with length requirements chosen backwards through more than $4/\kappa$ steps. Density cannot exceed one, proving the result. Lengths one and two are immediate.

## 7. Removing a rough step

We prove the uniform rough step estimate corresponding to H §6. Take $w\to\infty$ and impose fixed bounds on the sup norms and Lipschitz constants of all tests. Let $t$ range in $[S,2S)$ in a fixed class prime to $W$ modulo a smooth multiple $L$ of $W$, with $S/L\to\infty$. Let $Z$ dominate powers of $S$. For bounded joint log degree in $(t,x)$ and a fixed presentation, comparing a box average of a bounded Lipschitz test of $P_t(x)$ with any one class modulo $t$ in that box gives arbitrarily small error for all but an arbitrarily small proportion of $t$. The box lies in $[-CZ,CZ]^d$ with sides at least $cZ$. Class, box and test may be selected **after** $t$.

To prove this, use a bad-progression predicate. For fixed numerical bounds and a positive discrepancy, require that for every $H,A$ there exist a **single finite instance** with $w,S\ge A$, $Z\ge A S^A$ and $H$ consecutive indices of a progression $t_z=t_0+mz$ in $[S,2S)$ of smooth step, all prime to $W$, each with a witnessing discrepancy. Allow joint log polynomial dependence on $(z,x)$. The predicate is arithmetic by §6, using integer endpoints and coded observables. Failure of the comparison implies it by finite Szemerédi on a fixed length block of indices of the given class with positive exceptional density. The bounded increment in block coordinates is smooth for large $w$. Van der Waerden similarly permits thinning by any fixed number of colors. If fixed data are drawn from a finite list one choice works for unbounded $H,A$, since otherwise one takes a maximum of the failing requirements. This observation avoids a subsequence construction within the dimension induction.

At a bad index at least one of the unrestricted and restricted averages differs from Haar by half the discrepancy. Apply (7) with step $p_z=1$ or $t_z$ and offset $b_z\in[0,p_z)^d$, using the box consequence at scale $Z/p_z$. Thin to one horizontal character $\xi$. Write $\xi(P_z(x))=\sum_I\theta_I(z)x^I$. Descend in positive spatial degree $e=|I|$. Higher coefficients, once replaced by integers with errors $O(Z^{-|J|})$, contribute integers and errors $O((p_z/Z)^e)$ after substitution $x=p_zv+b_z$. Thus $\|t_z^e\theta_I(z)\|_{\mathbb R/\mathbb Z}\ll(S/Z)^e$, multiplying through by $t_z^e$ when the detected step was one.

For detail, let $q$ bound the degree of $(t_0+mz)^e\theta_I(z)$, and take a retained progression of length $H>2q+1$. Interpolate the nearest integers at $q+1$ well-spaced **integer** nodes $z_j$ by a polynomial $R(z)$ in the unscaled variable. By Lagrange interpolation every coefficient in $y$ of
$$
 R((H-1)y)-(t_0+m(H-1)y)^e\theta_I((H-1)y)
$$
is $O_q((S/Z)^e)$. In the unscaled variable the denominator of $R$ divides $D_H=\prod_{i<j}|z_i-z_j|$. Choose the original separation threshold only after the retained and preliminary thinning lengths are prescribed, with $w$ larger than these lengths. Thus the prime factors of $D_H$ are smooth. At $-t_0/m$ its first $e$ Taylor data, starting with the value, have size at most $O_q((S/Z)^e(1+2S)^q)$. Nonzero derivatives there have size at least $1/(D_H m^q)$, so they vanish for sufficiently large $A$ at fixed $H$. At each integer index $R$ is within $O_q((S/Z)^e)$ of an integer, so is integral by the same denominator gap. Exact division by $(t_0+mz)^e$ gives a polynomial $m_I$ with smooth denominators. It takes integer values on the progression by roughness of $t_z$ and approximates $\theta_I$ within $O_q(Z^{-e})$ there. The last constant is independent of $H$.

Thin also on a partition of the fractional constant term into intervals of length $<2^{-\deg\theta_0-2}$. The next-order difference of the floors is an integer of modulus less than one. Hence a polynomial $m_0$ of bounded degree agrees with the floors. Put $m_z(x)=\sum m_I(z)x^I$, $a_z=\xi(P_z)-m_z$. The latter is bounded and varies at speed $O(1/Z)$ on the box. Choose a rational log vector $V$ with $\xi(\exp V)=1$ and fixed $K$ with $\exp(KV)$ in the lattice. Then

$$
Q_z(x)=\exp(-a_z(x)V)P_z(x)\exp(-m_z(x)V)
$$

is jointly log polynomial of bounded degree in the smaller rational group $\ker\xi$. Freeze the slow left factor in the reconstruction of $P_z$ on a bounded subdivision of the box. Split further by $x\bmod K$. The right coset then uses a fixed representative $\sigma_j=\exp(jV)$, $0\le j<K$. The weights of these pieces under the two samplings agree to $o(1)$ by interval counting and $(K,t_z)=1$. Thus a fixed fraction of the discrepancy survives on at least one piece for each $z$. Thin to common residue $u$ and $j$ and write $x=u+Ky$. The new quotient lattice is $\ker\xi\cap\sigma_j\Gamma\sigma_j^{-1}$, the scales are comparable to $Z/K$, and the new test has a uniform chart Lipschitz bound. All limits on degrees, test sizes and character choices are independent of $H$. Only the thresholds for the rational equalities used $H$. This gives the bad predicate in smaller dimension, impossible by arithmetic induction starting with a point.

When removing a single factor $t$ from a step $qt$, apply this result to $x=a+qy$ with $q,a$ held fixed as $t$ varies. The fine class becomes one class modulo $t$ without any coprimality between $q$ and $t$. Use scale $Z/q$. This is the exact form needed below.

## 8. A finite recurrence argument for the words

The transformations used below act on real coordinates of weights $1,\ldots,s$, adding to every coordinate of weight $j$ a polynomial of **weighted degree less than $j$**. Call such a map a shear. It is inverted in increasing weight. Ordinary translations on extra coordinates of weight one are allowed. Inverse substitution on the space of polynomials of weight at most $s$ is faithful. Each resulting operator minus the identity drops weight by at least one.

We give the needed finite recurrence from scratch, using the induction in [Zorin-Kranich, Theorem 3.3](https://arxiv.org/pdf/1206.0287v4). Take abstract generators $1+X_i$ in the free associative algebra with words of length $>s$ zero, over the rationals. They specialize to every finite list of the preceding operators. Inverse and integer powers use finite binomial formulas. For a list of words $f(n)$ in powers of the generators by integer polynomials vanishing at zero, and $c$ colors, we want a **finite** list of $(n,J)$, $n>0$ and $J$ a word, such that some $J$ and all $f(n)J$ have the same color. The coloring need only be given on the finitely many entries used. This will give choices independent of the dimension of the space acted on.

First prove the right multiplication assertion with $J f(n)$. Work with polynomial word expressions equal to one at zero whose coefficients at length $i$ have degree $\le Di$, where $D$ initially bounds the exponent degrees. This class is closed under the operations below. Ignore identity expressions. The type of $f$ is the smallest nonzero length in $f-1$, then the highest polynomial degree in that length. Order types by increasing length, and within each length by decreasing degree. The signature is the vector of coefficients of this degree at this length. Form the vector of counts of **distinct signatures** at each type.

Take $h$ of last occupied type. For finite lists of integers $m\ge0$ and words $b$, form the child family

$$
b h(n)^{-1} f(n+m) f(m)^{-1} b^{-1}.
\tag{8}
$$

For a preceding type the signature is unchanged. At the type of $h$ the signature of $h$ is subtracted, with equal signatures disappearing at this type. This follows by retaining the least word length, where multiplication adds coefficients, conjugation does nothing and translating $n$ preserves the leading coefficient. Hence the count vector decreases lexicographically. The dimension of the vector is bounded by $\sum_{i\le s}Di$ throughout. Lexicographic induction with this variable finite length is arithmetic. For a nonempty set of bad vectors given by the fixed arithmetic predicate of failure of the finite assertion, minimize successive coordinates with a bad extension, by number induction on prefix length. This yields a least one.

Here is the induction step including the coloring data. Build finite menus of $(n_j,s_j)$ for $j=1,\ldots,c$ in increasing order. In (8) use all sums $m$ of earlier $n$ choices, including zero, and all

$$
b=s_{j-1}\cdots s_1 h(n_1)^{-1}\cdots h(n_{j-1})^{-1}
$$

from prior menus. Use the induction hypothesis for the child family with the color enlarged to the vector of colors after right multiplication by each suffix $b f(m)$. Include the empty suffix if needed. This determines the menu, uniformly for any starting point by left translating the table. For the empty family take step one and identity jump.

Now choose **backwards** starting with $y_c=1$, taking a successful menu choice for the child comparison at $y_j$ and setting $y_{j-1}=y_js_j$. Put $x_0=y_0$, $x_j=y_0h(n_1)^{-1}\cdots h(n_j)^{-1}$. For $i<j$ take $m=\sum_{a=i+1}^{j-1}n_a$. Since $y_js_j b=x_{j-1}$, appending the suffix $b f(m)$ gives exactly

$$
\operatorname{col}\big(x_j f(n_j+m)\big)
=\operatorname{col}\big(x_{j-1} f(m)\big)
=\operatorname{col}(x_i)
$$

by induction on $j-i$. Two of the $c+1$ points have the same color. Their interval sum and the later point give the required pair. All possibilities use finite menus, so one may enumerate the consulted words and resulting pairs before seeing the coloring. Equal words in the truncated algebra are identified. Inverting the expressions and the color arguments proves the left multiplication version. This also proves finite van der Waerden by translations, shifting the finite set into a long enough positive interval.

### Building the scale lists

We construct the menus by working backwards as in H §8. A target is a block $B$ with $\mathcal E_B\ne\varnothing$. For each pivot $i$ and pair $e=(U,A)$ where $U=C\cup\{i\}$ and $A\in\mathcal E_U$, there will be a shear $L_e$. At current scale $b$ a letter $(e,\gamma)$ means $L_e^{q_0\gamma b_A/b_U}$ for rational $\gamma$. Denominators will be cleared last. A palette $C_{B,a}$ consists of $r$ bits on the state. A comparison of leading index $a$ and word $w$ requires equality of $C_{B,a b_B}$ at the center and at its image by $w[b]$.

Set $p_\ell=2^{n-\ell}$, $p_I=\sum_{\ell\in I}p_\ell$ in this paragraph. When processing target $T_0\cup\{i\}$ multiply the scale coordinates before $i$ by $k^{p_\ell}$, coordinate $i$ by $k^{-p_{T_0}}$, and later ones by one. Call the multiplier $\kappa(k)$. The target product is unchanged. Every letter at this pivot is inflated by multiplying its exponent by $k^{p_A-p_C+p_{T_0}}$ with **positive** exponent of $k$, since the first index of $A$ precedes $C$. Thus $w[b\kappa(k)]=I_k(w)[b]$ for this inflation.

Plan pivots in decreasing order and execute in increasing order. For each possible tuple $d$ of cumulative later multipliers require at the end of pivot $i$ the comparisons of leading index $d_B$ and words

$$
\prod_{A\in D'}((B,A),d_A/d_B),\qquad D'\subseteq\mathcal E_B
\tag{9}
$$

in fixed order, for every target there. Work backwards within the pivot through its ordered targets. At update $j$ apply the finite recurrence to all its inflated words for this target, using a distinct generator for each old letter. The color records all currently required leading palettes for the target at the translated center. This yields alternatives $(k,J)$ independent of incoming scale, obtaining the comparisons at the jumped center $J[b]x$ with the updated scale. For each earlier target with required pair $(a,w)$ include predecessor comparisons of leading index $a\kappa_B(k)$ and words $J$ and $I_k(w)J$ for every alternative. Both equalities through the old center imply the required new equality. A jump may move all the earlier targets.

Starting at all ones, enumerate the finite paths. Take $\mathcal B$ to contain final scales and $\mathcal A$ all leading palette indices consulted at their actual scales and all requisite products. Choose $q_0$ clearing all rational exponents $\gamma b_A/b_U$ along these paths. This just specializes the generators. If each $L_e$ also adds one to an integer slot $v_e$, enumerate every slot visited from zero, including the cumulative jumps and ends of terminal words. Add zero. Write $Q_i,V_i$ for positive upper bounds on the number of complete alternatives and the number of slots, uniform over incoming scales. These numbers depend only on $n,r,s$.

## 9. The joint orbit and the marginal tests

Fix a pivot $i$ with targets. Write $p=t_i$, $L_0=MW^w$. For a pair $e=(U,A)$ with $U=C\cup\{i\}$, define

$$
q_e=\frac{h_A}{q_0h_U} t_A,\quad
0\le r_e<L_0,\quad t_Cr_e\equiv q_e\pmod {L_0},\quad
\Delta_e=(q_e-t_Cr_e)/M,\quad s(v)=\sum_e v_e r_e .
$$

Then $W\mid q_e,r_e$ and $W^w\mid\Delta_e$ for large $w$. In particular every fixed positive integer eventually divides each $\Delta_e$. The identity underlying (9) is $t_C(p+m r_e)+m M\Delta_e=t_Cp+m q_e$.

Partition the pivot range into intervals of length $R'=M\lfloor\sqrt{H_i}/M\rfloor$ and condition on a whole interval, a residue of $p$ modulo $M$, and earlier variables. Write $p=p_*+M\ell$, $0\le\ell<L=R'/M$. The conditional law is uniform up to $o(1)$. For a target $B=T\cup\{i\}$ write $t=t_T$ and $r_v=t(p+s(v))\bmod M$. For every slot and all required indices $u$ on its own pairs the arguments

$$
t(p+s(v))+M\sum_{e=(B,A)} u_e\Delta_e
$$

are in one $H_i$-interval for this target throughout the small pivot interval, outside probability $o(1)$. Indeed all extra shifts are bounded by fixed powers of $M+\prod_{\ell'<i}X_{\ell'}^2$ and thus $o(R')$. In a dyadic range $[Y,2Y)$ there are $O(Yt/H_i+1)$ boundary preimages with neighborhoods of size $O(R')$. Counting units and comparing dyadic weights costs $O(t(R'+W)/H_i+(R'+W)/Y)$. Discard also the partial pivot intervals.

Store for each $B,a,c,v$ the **whole** array

$$
u\longmapsto g\left((t(p+s(v))-r_v)/M+\sum_{e=(B,A)}u_e\Delta_e\right)
\tag{10}
$$

where $g$ is the model's adapted group polynomial for that interval and residue, with its fixed index origin incorporated. Its observable is stored separately. Only a fixed finite set of evaluations has to agree with the original model. The extension outside this set is by the chosen formula.

Here is the change from H's linear-orbit convention. The array Lie algebra consists of polynomials in $u$, coefficient of total degree $b$ in $\mathfrak g_b$. At filtration level $j$ require this coefficient to be in $\mathfrak g_{\max(j,b)}$. This gives $K_0=K_1$, degree at most $s$ and the bracket inclusions, since $\max(j,b)+\max(k,d)\ge\max(j+k,b+d)$. The lattice consists of arrays taking lattice values at integer arguments. It is tested in ordered coordinates by integer binomial coefficients, has bounded denominators in log coordinates by finite interpolation and contains a sufficiently divisible integer grid there. Integer shifts of the input preserve group and lattice, and evaluation at a fixed integer argument is a quotient map induced by a homomorphism. By expansion the coefficient of $\ell^j u^I$ in the log of (10) belongs to $\mathfrak g_{j+|I|}$, as needed. Thus the joint array state $Y(\ell)$ is an adapted **polynomial** orbit on a product $K/\Lambda$ in a fixed finite list. Group factors by target. Let $S_e$ shift the own input $u_e$ by one in every array of its target.

### Face invariance in probability

Use cubes $\ell_0+\sum\omega_j\ell_j$ of dimension $a\le s+1$ in any one target marginal. For each fixed integer $d$, boxes of side comparable to $L$ inside $[-CL,CL]^{a+1}$ with each coordinate in a prescribed class modulo $d$, and fixed Lipschitz bounds, the discrepancy under applying $S_e$ on a chosen upper codimension-one face tends to zero in probability over conditionings, uniformly for these tests and boxes. Here is the proof, including the order of sampling.

Expose variables outside $T$ among the earlier variables, residues modulo $L_0$ and dyadics $[S_j,2S_j)$ inside $T$, the pivot residue $r_0$ modulo $M$, and a bin $[Q,Q+t_{\rm lo}R')$ for **$tp$**, with $t_{\rm lo}=\prod_{j\in T}S_j$. Do not fix the exact pivot interval yet. All $r_e$ and slots are fixed. For the target's own pairs $q_e$ is fixed in full because $A\cap T=\varnothing$. The residues $r_*=tr_0\bmod M$ and $r_v$ are fixed. Discard bins close to a model boundary by the preceding estimate with an enlarged constant. Also discard bins whose preimage for some possible tail reaches outside $[X_i+2R',X_i^2-2R']$. Since $t/t_{\rm lo}\in[1,2^{|T|}]$, this costs $O_n(1/\log X_i)+o(1)$ by harmonic sampling. The target formulas are now fixed across the exposure. The conditional law of the remaining tail variables is bounded by a constant times independent uniform laws on their dyadic residue intervals. Before the product bin this follows by a factor two per dyadic. Its preimage for fixed $t$ has length between $2^{-|T|}R'$ and $R'$ and unnormalized pivot mass

$$
(1+o(1))M^{-1}\log(1+t_{\rm lo}R'/Q),
$$

independent of $t$ to relative error $o(1)$ by summation over a progression of step $M$. More precisely the absolute error is $O(t/Q)$, hence the relative error is $O_n(M/R')$. For this one target the discard is measurable from the exposed data. The estimates $|tp-Q|\le t_{\rm lo}R'$ and $|p_*-p|\le R'$ put every needed argument within $O_{n,C}(t_{\rm lo}R')$ of $Q$ for every consistent tail and origin. Estimate failure under the independent product law before applying the domination bound. There is no further conditioning here on a selected origin or on the other targets passing their tests.

Write $Y_*=\lfloor Q/M\rfloor$. Change variables to

$$
x_0=(t(p_*+M\ell_0)-r_*)/M-Y_*,\qquad x_j=t\ell_j\ (j>0).
$$

These are boxes at scale $Z=t_{\rm lo}R'/M$ in a class modulo $dt$. The actual small interval origin now enters the **box and class**. The input of $g$ at vertex $\omega$ is

$$
x_0+\sum_j\omega_j x_j+Y_*+
(r_*+t s(v)-r_v)/M+
\sum_{e=(B,A)}u_e(q_e-tr_e)/M.
$$

Its array log coefficients are jointly polynomial in $x$ and the tail factors whose bins and residues were exposed, of bounded degree. This remains true for the polynomial models, by substitution into (10).

Remove the factors of $t$ in order. With one factor $t_j$ to remove and remaining product $t'$ after removal, the retained base residue satisfies $M(x_0+Y_*)+r_*\equiv0\bmod t'$ and the increment residues are zero modulo $t'$. Combine with each possible class modulo $d$. Since $t'$ is prime to $M,d$ eventually, these are representatives modulo $dt'$ independent of $t_j$. Apply §7 at scale $Z/(dt')$ which dominates powers of $S_j$, with $S_j/L_0\to\infty$. This is uniform in the actual endpoints and compatible finer class. The fixed finite union over $d$-residues and the preceding domination prove the comparison in probability, also for the transformed test. After all removals, $S_e$ on the face $\omega_j=1$ amounts exactly to translating $x_j$ by $\Delta_e$. This preserves the remaining residue and costs $O((|\Delta_e|+d)/Z)=o(1)$ at the boundary. This proves the assertion for every fixed modulus, before any period of the joint orbit has been chosen. Specifically the retained base class modulo $t'$ is $-Y_*-M^{-1}r_*$, with the inverse computed modulo $t'$. If $t'=1$ this condition is empty. For a fixed joint residue modulo $d$ and all other tail factors fixed, one obtains a single retained vector $a'\bmod dt'$ independent of $t_j$. Writing $x=a'+dt'y$, a compatible fine class then specifies one class of $y\bmod t_j$ by literal division, even when $t_j$ shares a prime factor with $t'$. The union over the at most $d^{a+1}$ possible residue choices costs only a fixed factor, where the exponent uses the cube dimension. This comparison is an assertion about each target separately. A final finite union bound handles the simultaneous requirements.

## 10. One subsequence for the whole filtration descent

Fix an incoming scale. We claim that outside a set of conditionings of probability tending to zero, for at least a $1/(2Q_i)$ fraction of the uniform conditional pivot values there is a slot $v$ and an allowed output scale $b'$ giving all terminal implications (2) at $p+s(v)$, simultaneously with each possible future multiplier $d$ applied to $b'$.

In the finite comparisons of §§7 and 9, each discrepancy is between two finite weighted tables of points in the same compact quotient or a finite product of such quotients. List their points, with repetitions permitted, as $y_1,\ldots,y_b$. For a real test bounded by $A$ and of Lipschitz constant at most $C$, the possible values are exactly the vectors
$$
|v_i|\le A,\qquad |v_i-v_j|\le C\,d(y_i,y_j).
$$
Sufficiency follows by clipping $\min_i(v_i+C\,d(y,y_i))$ to $[-A,A]$. For complex tests against these real signed differences of measures take a rotated real part in the direction of the discrepancy. This is a real test with the same bounds. Thus the absolute discrepancy supremum is given by two finite linear optimizations. With the semialgebraic metrics and the algebraic finite-stage data, its comparison with any rational threshold is an arithmetic test by real closed field elimination. All endpoints of a box of integers can be taken integral, and with prescribed rational bounds there are finitely many choices at that stage. Hence enforcing the first $j$ estimates uses only one arithmetic predicate on finite data as $j$ varies.

If this fails, choose finite bad instances at increasing scales with bad conditioning mass bounded below. At stage $j$ enforce on a bad conditioning the first $j$ face tests of §9, including all fixed moduli, rational box bounds, Lipschitz bounds and accuracies in a numerical enumeration. Indeed let the mass of bad conditionings be at least $\rho>0$ on arbitrarily separated instances. Require each of the first $j$ tests to fail on mass less than $\rho/(4j)$, and the boundary discard to cost less than $\rho/4$. These eventual requirements have a common arithmetic definition by the finite criterion just given, using integral box endpoints. For each $j$ we can thus take the least witnesses for a finite instance of separation at least $j$ and one bad conditioning passing all $j$ tests. The model complexity and tolerance are fixed before $j$ varies. Pass to a recurring joint presentation from the finite list, including the assignment of factors to slots. The resulting data sequence is obtained by arithmetic comprehension and least choices. Denote by $P_L(b)$ the joint polynomial lift from (10), before any pointwise lattice reduction, with $L\to\infty$ the local index length.

The following precaution makes the use of compactness conservative. At each stage form a countable list of bounded scalar data by **one uniform arithmetic rule**. Include values of every stored observable on dense rational chart grids. Also include the bounded transform $x/(1+|x|)$ of every algebraic scalar read by any finite sequence of rational coordinate operations on the input polynomials and $L$. Include comparisons, integer parts, nearest integers, reductions to the lattice and residues modulo every fixed positive integer. Use formal straight-line programs, with default values on invalid instructions and algebraic sign determination on the finite stage data. A finite polynomial substitution of any degree, a Taylor extraction, and any specified finite sequence of the descent operations below can be unrolled into these operations. This rule is total and needs no jump depending on the length of a program.

Select **one** subsequence on which all these entries converge. For example at depth $j$ partition the first $j$ entries into refining dyadic bins of mesh $\le 2^{-j}$. The predicate that a finite bin has arbitrarily late occurrences is arithmetic in the original table. Form it once, then recursively choose a child with this property and increasing sample indices. The moduli on the selected sequence and all the limits are coded together. Lipschitz bounds and finite nets give uniform convergence of the observables. Every transformed scalar has a limit in the extended line, and each finite-valued entry stabilizes. Subsequent inductions use only this table and sequence as set parameters.

Normalize $P_L$ by right lattice reduction at zero and remove its bounded constant on the left. In the current filtration $H_\bullet$, initially the joint filtration, write the normalized polynomial as

$$
Q_L(b)=\prod_{j=1}^s a_{j,L}^{\binom bj},\qquad a_{j,L}\in H_j.
$$

Indeed after stripping earlier terms the polynomial is identity at $0,\ldots,j-1$, and the $j$-th difference of its log at zero gives its log value at $j$ in level $j$. After the last step the residual log vanishes at $s+1$ consecutive integers and has degree at most $s$. If a nonzero rational homomorphism $\xi:H_j\to\mathbb R$ killing $H_{j+1}$ and $[H_a,H_{j-a}]$ for $0<a<j$ has

$$
L^j\|\xi(a_{j,L})\|_{\mathbb R/\mathbb Z}
$$

failing to tend to infinity, this expression is **bounded eventually on the same sequence**, by the table. Write $\xi(a_{j,L})=m_L+\epsilon_L$ with nearest integer $m_L$. For rational $V\in\mathfrak h_j$ with $\xi(\exp V)=1$ replace $Q_L$ by

$$
\exp(-\epsilon_L\textstyle\binom bj V)\ Q_L(b)\
\exp(-m_L\textstyle\binom bj V).
$$

Lower Taylor factors are unchanged. At order $j$ commuting past them introduces only level $j+1$ errors, so the new coefficient is in the kernel. Replace level $j$ by its intersection with that kernel, also level zero when $j=1$. The annihilation conditions preserve all bracket inclusions. Thus $\sum_{j=1}^s\dim H_j$ drops. Choosing the least offending rational data when needed, this is arithmetic induction on an integer with a fixed table parameter, including the assertion that no offending rational character exists. Each tested expression after any finite past history was already available in the original list.

To make that induction literal, let $\mathcal H$ be a proposed finite history of rational choices and $k$ the stage on the selected sequence. Evaluate its displayed substitutions with tie rules as a finite program, without first asking whether any prior choice was offending. Write $L_k$ for the stage length and $a^{\mathcal H}_{j,k}$ for the resulting Taylor coefficient. For an admissible candidate the test is
$$
 \exists C\in\mathbb N\ \forall N\ \exists k\ge N\quad
 L_k^j\|\xi(a^{\mathcal H}_{j,k})\|_{\mathbb R/\mathbb Z}\le C.
$$
The test and the matrix conditions defining admissibility use the same formulas for all histories. To check a least-choice history, check this predicate and its failure for smaller admissible codes at each prefix. Terminality is another number quantifier. Induction on the permitted history length now uses one arithmetic assertion, allowing earlier termination. After fixing a history, its compactified scalar had been recorded before that selection. Recurrence below $C$ bounds its limit by $C/(1+C)$ and hence bounds the untransformed nonnegative quantity eventually. The signed errors, integer parts and every later required residue are covered by the same program list.

At termination all the displayed quantities diverge for all such nonzero rational characters, including every nonzero rational multiple. The removed left factors converge on $b=L\beta$ locally uniformly, with bounded derivatives in $\beta$, to a map $h(\beta)$, since each $L^j\epsilon_L$ is bounded and converges. Right factors are accumulated in reverse order without passing them through the left factors. They are powers of finitely many rational points. Together with the lattice they lie in a fixed fine discrete group grid as in §6. Its action on the finite set of right-lattice cosets gives a finite permutation group of exponent dividing some $a$. The binomials $\binom bj$ modulo $a$ have period $a s!$ by Vandermonde's identity. Each $m_L\bmod a$ stabilizes by the table. Thus for some fixed period $d_0$ and rational $\sigma_r$ we have, on integer inputs,

$$
P_L(b)\Lambda=h_L(b)Q_L(b)\sigma_{b\bmod d_0}\Lambda,\qquad h_L(L\beta)\longrightarrow h(\beta).
\tag{11}
$$

### Local laws

Write $C^q(H_\bullet)$ for the upper-face group from §4. For each $q\le s+1$, the cubes of $Q_L$ equidistribute on this group modulo its intersection with $(\sigma_r\Lambda\sigma_r^{-1})^{\{0,1\}^q}$, on boxes of fixed positive relative sides and bounded relative location, including fixed congruence restrictions. Indeed the Boolean expansion of Taylor order $j$ uses faces $D$ with $|D|\le j$, and its polynomial on a face uses precisely the increment variables in $D$ with positive exponents. Thus it lies in the cube group and is polynomial in ordinary log coordinates, as allowed in the box version of (7). If (7) gives an obstruction, one nonzero horizontal character $\chi$ recurs infinitely often from a finite list. Take the largest $j\ge1$ for which $\xi=\chi_D|_{H_j}$ is nonzero on some such face, where $\chi_D(y)$ denotes evaluation on $y$ placed on that face. This is rational and kills $H_{j+1}$. It kills $[H_a,H_{j-a}]$ since $D$ can be covered by two subfaces' defining index sets of sizes at most $a,j-a$ and the array commutator lies on their union. In the scalar polynomial the coefficient of

$$
b_0^{j-|D|}\prod_{k\in D}b_k
\quad\text{equals}\quad
\xi(a_{j,L})/(j-|D|)! .
$$

Higher Taylor orders vanish under $\chi$, lower ones have insufficient degree, and no other face has this increment support. Fixed progression substitutions multiply the top coefficient by a fixed nonzero integer. This contradicts the diverging quantities for rational multiples. This proof includes $q=0$.

In (11) take the base residue $r$ and increment residues zero modulo $d_0$. Fix rational $0<\beta<1$, $0<\alpha<1$ and positive constants $c,C$. Use boxes of sides between $c\alpha L$ and $C\alpha L$, whose base variable stays within $C\alpha L$ of $L\beta$ and whose increments stay within $C\alpha L$ of zero. Denote the average of a bounded Lipschitz cube test $F$ by $A_L(F)$, and write $I_{\beta,r}^{[q]}(F)$ for its normalized integral on

$$
h(\beta)^{\rm diag} C^q(H_\bullet)
\sigma_r^{\rm diag}\Lambda^{\{0,1\}^q}/\Lambda^{\{0,1\}^q}.
\tag{12}
$$

For every rational $\epsilon>0$ we have, eventually and uniformly over those boxes,
$$
 \left|A_L(F)-I_{\beta,r}^{[q]}(F)\right|\le C_F'\alpha+\epsilon .
$$
All vertices have residue $r$. Freezing the slow factor at $h(\beta)$ costs at most $C_F'\alpha+o(1)$ by its derivative bound and the compact chart bounds for left translation. The constant depends on the fixed presentation, slow factor, $C,q$ and test bounds, independently of $\alpha$. The frozen test pulls back to a Lipschitz test on the rational cube quotient, so the preceding equidistribution applies at this fixed $\alpha$. One cannot assume the original averages have a limit for arbitrary moving endpoints at fixed $\alpha$. Even $P_L(b)=b/L$ on the circle with the distance to zero as test gives different averages for the rescaled intervals $[\beta,\beta+\alpha)$ and $[\beta,\beta+2\alpha)$ when $0<\beta<\beta+2\alpha<1/2$.

To get the point law on the whole interval, subdivide $[0,1]$ into fixed equal intervals, take their rational midpoints and count the $d_0$ residue classes in each interval. Let the mesh decrease after the length estimate. The integrals have the modulus of continuity supplied by the charts and $h$, so the resulting midpoint sums converge to the average of the $q=0$ laws over $r$ and $\beta\in[0,1]$.

For a test pulled back from one target and its translate by the upper codimension-one face shift $S$, the two empirical averages differ by at most $\epsilon$ eventually, by §9 and the sequence selection. Use the bound above for both tests. Their local integral difference is at most $(C_F'+C_{F\circ S}')\alpha+3\epsilon$, since the tests secured before (11) include the fixed modulus $d_0$. This holds for every small fixed rational $\alpha,\epsilon$, proving invariance of the projected local cube integral. The projected supports are preserved setwise, since a tent supported near a point of one support disjoint from the other would distinguish the integrals. Each nonempty relative open set has positive mass by a coordinate chart of the covering group.

## 11. From the marginal laws to a positive probability

Fix $\beta,r$ as above and project to a target, writing $J_i=\pi(H_i)$, $J=J_1$, and for now $h,\sigma,\Lambda$ for the projected elements and lattice. Projection of the face generators gives exactly $C^q(J_\bullet)$. The projected point coset is preserved by the shift automorphism $S=S_e$ by considering constant cubes. Take $c\in J$ with $S(h\sigma)\Lambda=hc\sigma\Lambda$. On this coset $S$ is represented in $J$ coordinates by $y\mapsto c\Phi(y)$ where

$$
\Phi(y)=c^{-1}h^{-1}S(h)S(y)S(h)^{-1}hc .
$$

Here $\Phi$ restricts to an automorphism of $J$. To see this, near $1$ the quotient condition forces $c\Phi(y)\in J$ for $y\in J$. Indeed a rational subgroup orbit is embedded by its compact fundamental box. In a compact ambient neighborhood its full preimage is a finite union of translates of the subgroup, by writing subgroup elements in compact representatives times its stabilizing lattice. Only the translate through the given point is needed in a smaller neighborhood. Thus the differential sends $\mathfrak j$ into itself and is injective. Exponentiating gives equality. The identical local observation applies to rational cube groups. All the lifts at a fixed rational position can be chosen together by arithmetic operations. For the base point $c$, try the finitely many possible lattice translates on a compact representative box and use the group formula to determine $c$. Thus the finite choices do not require a scheme for choosing sets.

For $U\in\mathfrak j_i$ put $\exp(tU)$ on the face with the first $i$ coordinates one in an $(i+1)$-cube. Apply the affine action on the last upper face. At zero the resulting array lies in the cube group, so for small $t$ it belongs there by the preceding local observation and (12). Remove the constant $c$ face on the left, then remove the original cube on the left. Only the top vertex remains, with value $\exp(-tU)\Phi(\exp(tU))$ in $J_{i+1}$. Its linear coefficient gives

$$
(\Phi_*-1)\mathfrak j_i\subseteq\mathfrak j_{i+1}.
$$

In coordinates adapted to the filtration give a complement of level $i+1$ in level $i$ weight $i$. Then $D(Y)=\log(c\Phi(\exp Y))-Y$ has weighted degree strictly below each output weight. This follows from the last inclusion and the presence of at least one constant $\log c$ in each BCH correction. Lift by $T(u)=u+R D(\pi_*u)$, where $R$ is a filtration-preserving linear section, obtained by lifting an adapted basis. This is a shear on the **joint** log space $\mathfrak h$ realizing $S_e$ on the target projection. It can change other components. Adjoin the translation adding one at slot $e$ to obtain the $L_e$ of §8.

Normalized volume on the boxes $|u_{i,j}|\le E^i$ changes by $o(1)$ under any fixed finite list of shears. Each displacement is $O(E^{i-1})$, and triangular translation preserves volume. Under $\Theta(u)=h(\beta)\exp(u)\sigma_r\Lambda$ in the joint space these boxes tend to the point integral of (12). To see this directly, tile the log space by right translates of a bounded fundamental region for $H\cap\sigma_r\Lambda\sigma_r^{-1}$. If a tile meets the box, its other points are left translates of the meeting point by a fixed bounded set, hence by BCH within $O(E^{i-1})$ in coordinate $i$. Boundary tiles therefore have vanishing relative volume. Complete tiles have identical normalized integrals. This argument applies to any fixed continuous test, also after any one of the finitely many word jumps. It uses only bounded-box integration and the displayed boundary estimate. For a shear $U$ the image of the box of radius parameter $E$ lies in the coordinatewise enlargement to $E^i+C E^{i-1}$ at level $i$. It has the same volume, by successively translating the last coordinates and integrating in the earlier ones. Thus its symmetric difference with the original box has relative volume $O(1/E)$ by summing the strip fractions. This proves the integral assertion for each $f\circ\Theta\circ U$ separately. The jump $U$ need not descend through the lattice.

Let $\mathcal R_{B,a,c;v,u}(y)$ be the limiting observable at slot $v$ evaluated on its component array of the joint state $y$ at input $u$. Give $(z,v)$ the palette of indicators $\mathcal R_{B,a,c;v,0}(\Theta(z))>3\tau/2$ over colors. Unused slots may be filled arbitrarily. Apply §8 from every $(z,0)$. At the jumped center with slot $v$ the own letters in (9) commute on the target arrays. For the chosen output $b'$, future multiplier $d$, and subset $D'$, let

$$
a=b'_Bd_B,\qquad m_{(B,A)}=q_0(b'_A/b'_B)(d_A/d_B)1_{A\in D'}
$$

and put the other slot increments zero. The two readings compared are $\mathcal R_{B,a,c;v,0}(y)$ and $\mathcal R_{B,a,c;v+m,m}(y)$ at the jumped state $y$. In the prelimit on an actual orbit the translated argument is

$$
t(p+s(v+m))+M\sum_e m_e\Delta_e
=t(p+s(v))+\sum_e m_e q_e.
$$

The last sum gives precisely the desired offsets with final scale $b'd$. This interpretation is needed only for terminal own letters.

To avoid any boundary-of-event assumption, for a comparison of readings $A,B'$ use the maximum of a ramp equal to one on $A\le3\tau/2$ and zero on $A\ge7\tau/4$, and a ramp equal to one on $B'\ge3\tau/2$ and zero on $B'\le5\tau/4$, interpolating linearly. Take the minimum over all required comparisons for an option $o$, giving a continuous function $f_o$ of the joint state, independent of the lifts. At every starting point at least one option has value one **at its own jumped point**, by the palette equality. Integrate the sum of these jumped tests over the expanding boxes and use the previous paragraph separately for each jump. Hence $\sum_o\int f_o\ge1$ and $\int\max_o f_o\ge1/Q_i$ on this coset. The last inequality uses a test independent of $\beta,r$ so it passes to the point mixture, with no choice of a measurable family of lifts.

By the point law and uniform convergence of the stored observables, the actual conditional uniform mass of successful options with a slot is eventually greater than $1/(2Q_i)$. Indeed positive ramp value implies either limiting center $<7\tau/4$ or limiting translated value $>5\tau/4$, and the observables differ by less than $\tau/4$ eventually. This contradicts the bad sequence of §10. The harmonic version has lower bound $1/(3Q_i)$ off conditioning sets of probability $o(1)$.

Finally let $E$ be an earlier path event with a fixed incoming scale and let $P_i(x)$ denote success at pivot value $x$ for some allowed scale outcome and every future multiplier. Integrating gives

$$
\mathbb P(E)/(3Q_i)-o(1)\le\sum_v\mathbb P(E,P_i(p+s(v))).
$$

Conditional only on the earlier variables $s(v)$ is fixed, a multiple of $W$ and of size $O(M^2)$. The raw harmonic translation bound of §2 replaces it by zero, uniformly even for rare $E$. Thus the extension probability is at least $\mathbb P(E)/(3Q_i V_i)-o(1)$. Select the first successful outcome, partition paths and proceed through the pivots. All earlier implications persist by the future lists. Here each preceding path decision is determined by earlier raw variables because its success requirement included every later multiplier. Conditional on them $p$ still has law $\mu_i$. Writing $e_0'$ for the uniform translation error, replacing $p+s(v)$ by $p$ in a summand costs at most $e_0'\mathbb P(E)$ and in particular at most $e_0'$. Summing over the finite partition can therefore use one common separation threshold. No conditioning on a later chosen slot or multiplier is made. Taking

$$
\delta=\frac12\prod_{i\text{ with targets}}(3Q_i V_i)^{-1}
$$

proves (2). This is independent of the complexity and $\tau$, as required.

The only joint limit selection in §§8–11 was the single arithmetic table in §10. The passage from the supposed failures to a sequence takes place **after** the numerical parameters are fixed, and the contradiction establishes the uniform estimate for the finite tables. The remaining deductions of §1 are arithmetic. Conservativity now gives the stated single PA theorem.
