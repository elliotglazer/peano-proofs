# Where the fourth exponential enters

[Overview](README.md) · [Working contract and first test](TESTS.md) · [Limitations of alternatives](LIMITS.md) · [Ledger](CHECKS.md)

## T3H-04. Read the proof backwards

The starting point is the [released four-level paper](../../../releases/v1.28.0/abc4.tex), abbreviated R32. Its Theorem 4.1 **excludes** an arrangement of two large integer matrices, a stack of small auxiliary matrices and simultaneous polynomial tests over arbitrarily large prime fields. Given a violation of the numerical bound, §§10–12 **produce** that arrangement. The conditional calculations successfully produce related arrangements with far fewer variables. Theorem 4.1 only excludes the original kind.

Here is the common structure. Write $H=\log c$, $H'$ for the rescaled height used in the obstruction and $T$ for its amplification order. A *label* is a tuple specifying where to test the polynomials. A *helper* is an auxiliary matrix with a label at a simulation prime $\ell$. Write $r,d_{\rm mat}$ for the matrix row and column counts. We use $d$ for an integer formed from marked prime powers further below.

* The two target matrices $S_1,S_2$ have full column rank, disjoint row supports and $\|S_1\|_v\le\|S_2\|_v$ at each infinite place. The maximum-entry norm at a place is $\|\cdot\|_v$, with $|\ell|_v=\ell^{-1}$ above $\ell$. Local weights are $n_v=[K_v:\mathbb Q_v]/[K:\mathbb Q]$ with the place of $\mathbb Q$ understood by restriction. They sum to one over each rational place. For $h=TH'$ the desired saving is $\sum_v n_v\min_i\log\|S_i\|_v\le-\zeta h$. The choice between the matrices can change with $v$.
* A small integral matrix $D_\ell$ agrees to high precision with **the difference** $D_*=S_1-S_2$ at a designated place above $\ell$. The label agreement at this place and the equality of all record equations at the helper serve different purposes.
* At a later certificate prime $p$ use the length-$s$ Witt ring $W_s(\mathbb F_p)$ and $P=p^{s-1}$. A scalar polynomial in the slots gives slot $j$ degree $p^j$ and energy $jp^j$, with $0\le j<s$. A jet retains the terms of the indicated weight after **Witt addition** of formal increments. [R32 Lemmas 3.2 and 3.4](../../../releases/v1.28.0/abc4.tex#L527-L613) track degree, energy and the least weight under substitution. A $d_{\rm mat}\times r$ matrix $G$ of such polynomials, of degree at most $C_*TP$, gives on jets through weight $\rho TP$
  $$
  G S_1=I_{d_{\rm mat}}\quad\text{at the target},\qquad
  G D_\ell=0\quad\text{at every helper}.
  $$
  The matrix may vary with $p$ and the chosen place over $p$. It must work for all the helpers and all columns together. In the branch case impose each block of these identities at its corresponding center. In the two conditional contracts the arithmetic family of $p$ is unbounded and splits completely in $K$. The identities are required at **every** place over every such $p$, with one $G$ for that place.

The practical comparison is [R32 Theorem 4.1 and Lemma 4.2](../../../releases/v1.28.0/abc4.tex#L643-L744) against the [basic](../attempt/arrays/modules/target.tex) and [branch](../attempt/arrays/branch/target.tex) definitions. The two latter texts make this impossibility an assumption.

## T3H-05. Savings already in R32

The [five-level paper](../../../releases/v1.25.0/abc.tex#L674-L723) took the fraction $\beta$ of fully unrestricted channels proportional to the much smaller jet aperture. In R32 [Proposition 5.3](../../../releases/v1.28.0/abc4.tex#L1103-L1133) bounds a *capped* sum of weights after replacing one polynomial by a polynomial in $n$ channels. In the notation of that proposition, a monomial from degree $d_0$ satisfies

$$
 \sum_j\min\{b'P,w_j\}\ \ge\ \min\{d_0,\Psi\},
 \qquad \Psi=10^{-12}n b'P/s^2.
$$

Here $w_j$ is its weight in channel $j$. Set $C=L^{30}, C_*=C+4,\rho=\zeta=L^{-50}$, $\gamma=10^{-4}/(4C_*)$, $q=\lfloor T/(\gamma n)\rfloor$, $b'=\lfloor\rho\gamma q\rfloor$, $\beta=10^{-13}/s^2$ and $a_{\rm jet}=\beta\rho\gamma/4$. The aperture on a good channel is $a_{\rm jet}qP$. Even $\beta n$ arbitrary channels and all good ones together extract at most

$$
 n a_{\rm jet}qP+\beta n b'P\le \tfrac32\beta n b'P<\Psi .
$$

This is the key inequality in [Lemma 5.5](../../../releases/v1.28.0/abc4.tex#L1475-L1529). The cutoffs satisfy $\Psi\le\rho TP$. A jet error of weight greater than $\rho TP$ cannot affect these extractions. The aperture is very small, but the tolerated fraction now costs only a power of $s$. In [§9](../../../releases/v1.28.0/abc4.tex#L2972-L3186) the choice of the rank scale $B$ can absorb $\log C_{\rm dim}$, with $C_{\rm dim}=(8s^2/a_{\rm jet})^{\binom{s+2}{3}}$. The [repair](../../../releases/v1.28.0/abc4.tex#L1773-L1818) still pays the full dimension ratio times a small boundary fraction. Keep the [release qualification](../../../verification/four-level.md) on which costs became logarithmic.

The second saving is in the [contact count](../four/wt-stronger.md) and [R32 Proposition 10.1](../../../releases/v1.28.0/abc4.tex#L3197-L3250). The Witt length changed from [the old $2^{10^5 N}$](../../../releases/v1.25.0/abc.tex#L2903-L2910) to $s=2^{4N}$. Put

$$
 L=2^{s^2},\quad \tau=600s^2,\quad
 D=\lceil\tau(\log s+7/4)\rceil,\quad
 \Lambda=2.68\tau,\quad A=D+\Lambda/2.
$$

For sufficiently large $p$ the auxiliary form $F$ has weight $2AP$. Its invariant derivatives $F_\alpha$ through $3sP$ admit a homogeneous elimination identity

$$
 B_{\rm el}(x_1^P,x_2^P)=\sum_\alpha R_\alpha(X)F_\alpha(X),
 \qquad B_{\rm el}\ne0,\quad \deg B_{\rm el}=L,\quad \deg R_\alpha\le LP .
$$

Here $X$ denotes the two Witt variables and $x_i$ their bases. Both the multipliers and the binary form have a predetermined bound. Qualitative existence without that bound would lose the numerical comparison.

**The remaining expense.** [R32 (11.2)–(11.3)](../../../releases/v1.28.0/abc4.tex#L3848-L3881) uses $R_0=2^{80}s^6,\ B_0=2^{24}R_0^6,\ k_0=2^{R_0 B_0},\ Q_0=k_0^2,\ n_0=k_0^{20},\ X_0=n_0B_0$. The small labels are [base-$\theta$ digits](../../../releases/v1.28.0/abc4.tex#L3995-L4052), with $\log\theta$ close to $H/k_0$. Encoding a value of log size $H$ this way costs about $k_0$ digits. The target movement needs a large $k_0$ to pay the [height of the path](../../../releases/v1.28.0/abc4.tex#L2080-L2112). In this setup $R_0B_0=2^{168N+584}$ and even $X_0$ is exponential in a polynomial in $s$. The sufficient requirement $H>2^{X_0^3}$ at the arithmetic application explains the four-level threshold for $c$. It is a sufficient scale for that argument, not a lower bound for the problem.

## T3H-06. What the arithmetic reduction removes

The proposed three-level scales in [the basic construction](../attempt/arrays/checks/partial.tex#L1325-L1362) are

$$
 R=2^{140}s^{20},\quad B=2^{24}R^6,\quad Q=64s^2,\quad
 n=Q^{60},\quad X=nB=2^{1224+960N}.
$$

Now $X$ is polynomial in $s$. The inequality $X^2+1<2^{2100N+4000}$ implies $H>2^{X^2}$ under the hypothetical violation, since $\log 2>1/2$. Thus $H'=(C+1)H,\ T=\lceil H'\rceil$ leave room for $e^{O(X)}$ auxiliary costs of the sizes specified below. This estimate by itself gives no new obstruction.

**Contact gain.** At $x=(a,b)$, with $a\le b$, group powers of the primes in the three marks $x_1,x_2,x_1+x_2$. For an exponent $v>0$ let $j'=\max(1,\lfloor v/s\rfloor)$, $e=\lfloor v/j'\rfloor$. Group by mark and $e$, taking $g_\nu$ to be the product of the corresponding prime powers of exponents $j'$. The at most $6s$ groups are pairwise coprime. Put

$$
 M_\nu(x)=g_\nu^{e_\nu}y'_\nu,\quad
 b_\nu=\max(0,(e_\nu-1)D-3s(3s+1)),\quad
 d=\prod_\nu g_\nu^{b_\nu},\quad w_v=\log\max(1,|v|)/H,\quad D_d=\log d/H.
$$

The [grouping calculation](../attempt/arrays/checks/partial.tex#L1363-L1416) gives $D_d>D(w_a+w_b)+\Lambda+0.03\tau$. In each derivative, after restoring the two increment degrees, each vector has weight at least $DP$ and their total is $(2D+\Lambda)P$. The excess $\Lambda$ is charged once since $w_a,w_b\le1$. Division by a single $g_\nu^{b_\nu}$ comes from contact through the increment cutoff in Proposition 10.1. The equation $\sum_\nu q_\nu\prod_{\mu\ne\nu}g_\mu^{b_\mu}=1$ combines these divisions on the jets. The helper must retain these exact record equations.

**One linear modulus.** Choose $w'_1 b-w'_2 a=1$ and for $j=0,\ldots,L$ put

$$
 t=b+ja,\qquad u=-w'_2-jw'_1,\qquad ux+t w'=(1,-j).
$$

For each $p>L$, some $B_{\rm el}(1,-j)\ne0$ by univariate root count. Form the finitely many candidate fields first and take a common unbounded family of split primes. One fixed $j$ works on an unbounded subfamily, by the arithmetic argument in [the proof of the representative proposition](../attempt/arrays/checks/partial.tex#L1644-L1706). The helper lists can then be fixed before taking a final prime.

Retain residues and quotients modulo $t$ of just $du^L$ and $x_i^{2^h}$ for $i=1,2$ and $0\le h\le s^2$. This is a list of $2s^2+3$ expressions. Recording both members of each division, the marked data, $x$ and $w'$ takes fewer than $5s^2$ integers. [The construction](../attempt/arrays/checks/partial.tex#L1417-L1512) replaces the long list of rows in R32. The use of $du^L$ as **one** record for division is essential.

**Small roots.** Encode each recorded integer $v$ by $Z_{v,1}^k+Z_{v,2}$ with target $(v^{1/k},0)$, using the real odd root. Give the first variable weight $\omega_v=s^{-10}\max(1,\lceil s^{10}w_v\rceil)$ and the second weight one. On Witt variables multiply these weights by the slot degree. Write $U=Z_0^P$ componentwise. [The reduction of each multiplier](../attempt/arrays/checks/partial.tex#L1592-L1643) is

$$
 d(U)u(U)^L R_\alpha(x(Z))\equiv A_\alpha+t(U)C_\alpha,
 \qquad \deg_\omega A_\alpha\le6s^2 kP .
$$

The congruence is on jets through weight $P/2$. Full $kP$ blocks of the first base exponent become $x_i(U)-U_{x_i,2}$. The binary list handles all remaining powers through $L$. The gain $0.03\tau=18s^2$ pays for rounding and this cost. The actual [first derivative term bound](../attempt/arrays/checks/partial.tex#L1526-L1540) saves $17s^2$ before the multiplier. The second representative may have much higher degree. The resulting $F_a,F_b$ agree on these jets with common nonzero target value, $\deg_\omega F_a\le k(D_0-1/4)P,\ \deg_\omega F_b\le kCP$, energies at most $CP$, and $m_0(U)\mid F_b$, where $m_0=td,\ D_0=1+D_d$. If all the low derivatives vanish at the target, the nonzero value is provided by $d(\bar z_*) B_{\rm el}(1,-j)$.

## T3H-07. The two quantitative contracts

Use the same $Q,n,X,H',T$ above. Each contract has $f\le Q$, $\log r\le H'$, $b_{\rm sim}=\lfloor e^{-10X}T\rfloor$. The following are bounds or choices in the two arithmetic constructions. Use the full [basic definition](../attempt/arrays/modules/target.tex) or [branch definition](../attempt/arrays/branch/target.tex) when stating the problem to be solved.

| Quantity | Basic | Branch |
|---|---|---|
| $k$ | $3^{RB}$ | $3^{200X}$ |
| $[K:\mathbb Q]$ | $\le k^Q<e^{X/10}$ | $\le k^Q\le e^{220QX}$ |
| Label parts | one | $k^l$, $l$ nonzero records |
| $\log(r/d_{\rm mat})$ | $\le6QRB$ | $\le100Q\log L<n$ |
| Chosen number of helpers | $\lceil e^{901X}\rceil$ | $\lceil e^{1500QX}\rceil$ |
| Range of $\log\ell/H'$ | $(e^{-400X},e^{-399X}]$ | $(e^{-800X},e^{-799X}]$ |

In each case $\ell\equiv2\bmod3$. At an unramified degree-one place $\mathfrak l$ over it, the label agrees modulo $\mathfrak l^s$ and the matrix agrees modulo $\mathfrak l^{b_{\rm sim}}$. Helper $\log^+$ sizes are at most $e^{-390X}H'$ for labels and $e^{-150X}h$ for matrices. The target label at each embedding has $\log^+$ size at most $2H'/k$ and the larger target matrix at most $3h$. The basic definition permits a range of helper counts, from $e^{900X}$ to $e^{999X}$.

* **Basic.** Lift the marked and division integers to small integers $\widehat v$ satisfying all relations, then set the pair equal to $(a_v,\widehat v-a_v^k)$ where $a_v$ represents $v^{1/k}$ at the chosen precision. This gives small rational helper coordinates. The place exists by adjoining real cube roots successively, since cubing is bijective on the nonzero residues and the primes dividing nonzero records are excluded. See [places and splitting](../attempt/arrays/checks/partial.tex#L326-L463) and [simulations](../attempt/arrays/checks/partial.tex#L1837-L1959).
* **Branch.** For $v\ne0$ choose $\eta_v\in\{1,\ldots,k\}$ and $M=k!$. Use $v=M^{-k}X_v^k C_v+E_v$ with target $(X_v,B_v,C_v,E_v)=(\eta_v v^{1/k},\eta_v^k,(M/\eta_v)^k,0)$ and $B_v C_v=M^k$. At zero use $E_v$ alone. At a helper replace the root by $a_v$ and use the corresponding residual. Clearing $m_0$ gives the integral $m=M^{k(1+\sum b_\nu)}m_0$. Weight $X_v$ as before and the other variables by $k/L^2$. [Ordinary selectors on all centers](../attempt/arrays/checks/branch.tex#L1800-L1856) use coprime powers of distinct linear factors, so $k^l$ occurs in the columns as well as in the row bound. A different motion for each part must preserve the shared decoding and price estimates. The small value of the ratio does not prove that fact.

For the basic contract set $J=\lfloor\rho T\rfloor,\ j_0=\lfloor J/2\rfloor$. The rows of each [ordinary jet matrix](../attempt/arrays/checks/partial.tex#L1733-L1836) are the Taylor coefficients of $h_\bullet(z+u)(z+u)^I$ in $u$, using $h_a=1,\ h_b=m_0^{T-2J}$ and the indicated weighted row ranges. At the target take orders through $j_0$. At a helper use orders through $J$ and combine columns using integer representatives of translation by **target minus helper** modulo the required prime power. At least $T-3J$ constant factors of $m_0(z_*)$ divide every entry of $S_2$. The first block has smaller archimedean cost, giving the saving in T3H-04. The [single certificate](../attempt/arrays/checks/partial.tex#L1960-L2085) raises agreement by a truncated binomial, moves full base powers to the ordinary variables by Taylor expansion through $2J$, and normalizes the target jet. For the truncation, more than $2J$ factors of the difference $U-Z'$ force either too much Witt increment weight or ordinary order above $J$. Ordinary branch selectors are included in the [branch certificate](../attempt/arrays/checks/branch.tex#L2027-L2163). No new field or mask rank conclusion is part of either calculation.

Read [AR3-C01–08](../attempt/arrays/checks/arithmetic.md) for the original author checks. The next question is the [simultaneous transport and comparison](TESTS.md), or a substitute meeting the same end conditions.
