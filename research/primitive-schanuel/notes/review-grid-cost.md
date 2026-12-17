# Scoped adversarial review of the register estimates

I checked the arithmetic uniformity and quantitative bounds for X5–6, A1–A5, E4 and L1–4 in §9. I used the grid author record and the earlier grid and pad reviews for the local comparison rules and rechecked the uses listed below. The line references are to the module sources. This is a paper check. It does not certify a machine derivation.

| Source or receipt | SHA-256 |
|---|---|
| registers.tex | `4db61462a2e5a14baee6b53b83c85afcb6ac63f968bc336cebd596b86f176217` |
| energy.tex | `a15b747f0fa305e01085df1cd7d36939ae97eda0798b5f8e5a7c4945cee1eb04` |
| scale.tex | `de9aaa00027d725f0ead889fdb42d14f5723bd069052c312902fdb47680d92e7` |
| induction.tex | `09a0eca7ce774c9a9a246893a5def99f90bcb92e86f9352efc5005883f76813e` |
| logic.tex | `a382815870207a3f0f5241eb6bc55894a24ee93a3c582932f2549f47827b20cf` |
| record-grid.md | `dc3c4693b0301e9f93776f69eefc7e351ceb126e2c38f2b5d703b425c737d823` |
| review-grid.md | `ec22974f2c165489742c6588f927d3e1a263bad4f5911f8455fad5e808335989` |
| review-pad.md | `ff6885dd4eb0c4512217f1c515c5f974db394e8965f8ed5e71ea0352b7f1ca7e` |
| f.tex | `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7` |

## PS-GC01. Arithmetic dependence

I checked `registers.tex` 45–133 and 5242–5313 against `logic.tex` 59–124 and `induction.tex` 74–136. To break the construction one would need a new choice of limit or new truth test at each iteration of a loop of varying length. The following ordering suffices.

* Use a common countable diagram with its signs, including parameter families over the specified coefficients. For projection onto a nonempty closed convex constraint set, take the first $j$ constraints with strict slack tending to zero on dense candidates. Restrict to a ball known to contain the projection in its interior. The infima increase and approximate minimizers are Cauchy by the midpoint inequality applied to two candidates at the earlier tolerances. Projection of the original dense sequence now gives a dense sequence in the constrained space. All projections of this kind in one layer can use the same table.
* The heat input domain below has a single dense sequence. Finite recursions trace approximations numerically on it using contraction and backward tolerances. For a finite choice tree one can supply names on all branches before making the exact arithmetic comparisons on their scalar observations. The signed energies on compact exhaustions with the given orbit bounds are among these observations. They are not needed to compute a subsequent heat operation.
* Only numerical inequalities or traces with these fixed parameters enter induction. For a loop of length $m$ with successive accuracy requirements $a_i=F_{s+1}(a_{i+1})$, the maximum is bounded by $F_{s+2}(m+a_m+1)$. At the indicated fixed levels this stays in the cut for cut-bounded inputs. One must first have the simultaneous estimates over the queried lists. Pointwise estimates without uniformity could not support the induction. The size computations below address this issue. There is no rate requirement on the earlier fixed-data limits.

## PS-GC02. X5 and the sweep

In `registers.tex` 2346–2713 the moving base point creates two potential failures, loss of the flat and loss of the signed term. A strict excess in the finite difference test gives a sequence of rational pairs $(s,t)$ by arithmetic search. Include all rational positive multiples $mt$ eventually in range, generator exponentials, cylinder meshes and primitive tests on the same subsequence. Simultaneous dilation commutes with the generators, giving a single speed form on the translation flat. Projection to it and interpolation against the endpoints give the same translation displacement on $mv$ and its unitary images. Splitting parallel lines gives the exact square
$$
d(\pi C,mv)^2=m^2d_*^2-2m\langle\pi C,v_E\rangle+|\pi C|^2 .
$$
The zero direction is automatic. For $Q(A,B)$ the difference from $|\pi A+R_Bv_E|^2$ is positive semidefinite and zero at $B=0$, forcing the mixed term of the difference to vanish.

For the alternating terms the crossed pairs commute and the skew flow has period $4\pi$. With weights $\epsilon^{-1},\epsilon$ the horizontal Dirichlet integrals converge. The bounded vertical integrals contribute at most $O(\epsilon)$ to the two lower semicontinuity inequalities with opposite orientations. Subtracting the horizontal terms before sending $\epsilon$ to zero proves the signed convergence. This uses the same primitive on the two triangles and avoids a strong convergence premise on the vertical speeds. The translated caps cancel, and the product rule on the closed surface removes the line coordinate. The commutator sum is $\operatorname{diag}(1,-1)$ on wires. The comparison with $mv$ takes $t$ to zero at fixed $m$ before letting $m$ increase. The pointed limit is used only in proving this inequality.

The dyadic secant minima for the speed penalty use a common convex domain. The squared distance between minimizers is bounded by $k^2$ times the increase of the minimum by strong convexity. The convolution with endpoint atoms replaces the two missing half-line integrals exactly. Since $A_0=4C_0$, the sweep stays in the constant-density part on radius $\lceil C_0 k\rceil$, giving $c=-T/(2A_0+2)$. For the positive form $N$, the other coordinate is bounded by $2N(e_j)+2N(1,-1)$. Thus the trace is at most $16t(\eta+M_1^2/k)$ and the integrated pairing at most $8(k\eta+M_1^2)$. Both tails at that radius are less than one at $k\ge\Lambda(V)$. Adding the two profile replacement costs, dividing by $|c|$ and taking the parallel comparison fits the factor $2^{64}(A_0+1)^5$. For shifted comparisons include the reciprocal residual width $1/(T-s)$ in the sweep size for $s<T$. At $s=T$ use the exact cap.

## PS-GC03. X6 and A4

The earlier `energy.tex` at `a822c5abab9ebd424f4d538bf2eaca2b31a28f310a9b64601eb92337a1cea444` allowed an overreading of submean transfer. The revised lines 1783–1788 explicitly require the submean inequality in the approximating bundles for that assertion. I rechecked `registers.tex` 983–1037 and 2754–2776. Finite bands have finite monodromy and admit the sampled closed inequality, with the fixed orbit barycenter for the cusp cutoff and integrable tails. For the infinite pad use the output lower bound on each fixed retained band by (X.3), and only then the supremum over retained bands. This needs no commutation of arbitrary restriction with the disk center. The vertical action on both columns commutes with the common horizontal transporters. Hence the horizontal comparison can use that submean inequality. The same argument supplies the common local speed bounds for passage to heat.

In lines 2715–2923 the last clamp gives the bound $\exp((2C+5)k)$ regardless of the iteration count. Phase invariance, tensorized unitary mixing and the swap test give a pair of Maxwell states. Images of the Maxwell dense sequence under the clamp therefore suffice for the single heat and clamp table. At fixed $k$ use $t=kr^{3/5}$ and the fixed time horizon in the disk limit. The approximation in the heat argument is taken for the indicated initial fields, with the common Lipschitz bound. Applying contraction on the closure provides all further heat calls.

For the recurrence the distance bound doubles with an additive $4(A_1+1)$ per call. The column bound increases by at most the rule $(m+1)Q+512m/r+Y_*$ per extension. These give $L_*,Q_*$ as displayed. Summing the half-average inequality at the first distinguished slot costs at most $2^{-m}A_1+2(Z_*+4/r+\gamma_*)$ beyond its old bound. Compare the second slot via the actual edge $\mathcal R(S)$ at cost $Z_*+2\gamma_*$ and two more shifts. Thus the factor $4p+1$ covers the initial replacement and all extension costs. With $d_*=1/(64(p+1)(m+4))$ the total shift $(1+p(m+2))d_*$ is below $1/8$. This is inside the margin for the clip to $[1/4,3/4]$.

For clarity take $p=20(P+2)$, half forward and half backward, and use the distinguished positions $(0,1),(1,0)$ on the central antidiagonal. The chosen $m$ absorbs the term $p2^{-m}A_1$. The set of successful $a\le k$ is arithmetical on one simultaneous list. If every cut value succeeds its maximum is outside the cut by successor closure. This suffices for the single path, with a common finite mesh and the conjugate reversed comparison. It supplies no assertion of a uniform rate of the disk limit.

## PS-GC04. A2, A3 and A5

In lines 2924–3278 a direct estimate of the shifted square on the whole presenting band could lose a factor proportional to its width. Instead signed exchange gives $6W(2D(x,y)+D(y,x)+e)$ as an upper bound for a square on a width $W$ cap. Thus replacement costs at most $\sqrt{24W\delta}$ in distance. In a difference of two shifted squares the terms $h^2\log|X|$ cancel exactly. The two length changes cost at most $4\delta$. Keeping the actual higher outputs $w,b'$ of $(a,b+s),(b,b)$ then gives
$$
d(a,b)^2\ge d(w-s,b')^2+2s(D_s(a,b)-D(b,b)).
$$
This gives (N.2) even without a local upper bound on the shifted defect. On the mesh $z_i=(a-ih)\vee b$, the same inequality gives the lower comparison and Monge gives the upper one. Summing both orders after splitting through the common join gives the asserted bound $2^{40}(V+1)(q\sqrt e+1/q)$. Taking $q=\lceil e^{-1/4}\rceil$ fits $2^{42}(V+1)e^{1/4}$. A nonnegative concave chord deficit of height $D$ has integral at least $TD/2$. This yields the uniform profile estimate. For unit caps and $x\ge y$ with $x$ pure the two lower clips give $D_s(x,y)=(1-s)\ell(x)-\ell(y\wedge c_{1-s})$ to the stated errors. The upper clips give the counterpart when $y$ is pure.

I checked the localization summation separately. For $p=n+2$ the maximum of $p^8\exp(-p/(128v))$ occurs at $1024v$. This absorbs the polynomial in the single step error, and the remaining geometric series fits $2^{4300}v^{10}\exp(-n/(128v))$. Each update of $\Lambda$ fits six exponentials. Two lists of at most 32 updates therefore fit 384 exponentials. These are bounds after the fixed-data limits.

In lines 3280–3541 the interior disk error is at most $12R\sqrt E$ from the two translation terms and a final average. Pullback comparison costs $24R\sqrt E$. On the logarithmic grid of $q+1$ points the nearest negative contribution is bounded in magnitude by $(k^{3/2}+\log 2)/(q+1)$ on a hole. The two lists of remaining distances are bounded below by $j/(2q)$ on each side. Summing by the logarithm integral gives the lower bound $-6$ for the potential. Its value at zero bounds the outer mass by $6/(\log(R-1)+6)<\epsilon/2$. Thus $z$ and $1-\bar z$ can use the same dyadic shear except on the allowed fraction.

There is no need to assume saturation for this first disk comparison. Monge and the splitting estimate give lower bounds for the two differences of opposite squares. The disk bounds their sum from above. Sum opposite **squared** side errors before using a root or the chord estimate. This gives saturation and the missing-corner length needed for the subsequent restricted comparison. The two omitted grades and the reverse arrows by length are checked also in PS-ER01 of `review-pad.md`. If $2^pg$ and $2^pg^{-1}$ are integral then the Smith entries of $2^pg$ divide $2^{2p}$. Thus at most $p$ digits of shift are needed. Six units on each end over at most $2P$ layers give radius $2+12P$.

## PS-GC05. E4 and the rank-two estimate

I checked the fixed-data meromorphic comparison and scalar loop in lines 3729–4306. At height at least $3/4$ nontranslations at level four have $|c|\ge4$ and move into height at most $1/(16\Im\tau)$. Translations have step at least four. This gives embedded disks of radius $1/4$. The exterior Laurent area argument bounds $|a_2|$ by two, hence the normalized log derivative by eight on the half disk. The $2^{14}$ steps of size $2^{-12}$ contribute at most $128$ in log derivative variation after rescaling. This fits the vertex derivative range. For $B_0=2^{2^{16}}$ and $C_1=2^{18}$ one has $96B_0^2\,2^{-C_1}\le1/2$.

The input principal powers have normalization $\rho^{j-D}$, the output powers $\rho^{-i}$. Cauchy on the output patch separated from the input pole bounds the intermediate map, and undoing the input normalization contracts. The finite group algebra has fixed size in the multiplicity and block limits. The prescribed positive interval for $\lambda D$ is fixed before the realization is refined. Thus shrinking an error in this realization changes no grid parameter. The initial raw energy is at most $(k^2/2)(8\pi/4)H=\pi k^2H$. The holes and cusp modification fit the additive one. The tangent calculation requires the rank bound on the difference from the identity between opposite caps. A determinant calculation for that difference would fail at a singular map. The determinant comparison uses the invertible action itself.

For $R_0=Tk\sqrt{r/2}$ and $\xi\sqrt r\le\lambda D<2\xi\sqrt r$, the two leakage terms after division by $R_0$ fit $2^{46}WC'(\xi+1/k)$ per step. Three occurrences of $2^{14}$ steps, doubling for the first moment, and the baseline comparison fit $2^{72}W(C+2^{17})(\xi+1/k)$. The separate known-component exchange fits $16\sqrt{\sigma+W/r}$. Multiplication by $\pm2i$ has real determinant four, giving valuation two and loss at most $4/r$ in the tangent estimate with both readings.

The fourth-moment argument needs fourth norms only between $b,E,Ub,UE$. With $M=2^{12}W^2$, $\alpha=g^{1/3}/4$ and $L=16M g^{-2/3}$, the tail bound
$$
8Lg+16\alpha M^2+8M^4/(\alpha^3L^2)
$$
is at most $134M^2g^{1/3}$. This leaves room for the endpoint changes inside $2^{10}M^2g^{1/3}$, including the case $g=0$ by decreasing the upper bound. The unknown $P$ needs only a second moment. The complementary upper estimate uses (N.1) divided by $T^2$, fitting $2^{44}W^3r^{-1/4}$. These checks give the stated (N.4) error.

## PS-GC06. Simultaneous scalar budget

In lines 4308–4491 set $v=F_1^{[512]}(u)$ and $w=F_1^{[6]}(v)$. The 384 updates in ordinary exponential units leave slack for the other scalar parameters. The theta term $(100B)^{100}\le2^{300v}$ at height $2^v$ puts $D_B$ within $F_1^{[3]}(v)$. The path formulas give $L_*\le2^{v^3}$ and $Q_*\le2^{v^4}r^{-3/5}$. At $r\ge w$ the quantities $Q_*,Z_*,L_*r^{-1/4}$ are at most $2^{-v}$, and $\rho\le2^{-v/4}$ gives $\gamma_*\le2^{-v/8}$. With the initial geometric term these prove the terminal inequality for the chosen $m$.

For $B_v(e)=2^{512}(v+1)^{64}e^{1/16}$, iterating at most 256 times multiplies the initial coefficient to a power less than two and replaces $2^v$ in the exponent of $2^{-2^v}$ by at least $2^v/16^{256}$. The result stays below $2^{-v}$. The disk error is first made smaller than $2^{-2^v}$ at this same $w$. The path arity may exceed $x$, which explains the initial extra exponential. The common mesh has residual width at least $T/q$ at nonterminal indices and comparisons on it run in parallel. Even counting pastes on all rectangles, $L=2^{40}(x+1)^8$ dominates the stage counts. The forward and backward bound $F_3^{[2L+2]}(u)\le F_4^{[2]}(u)\le F_5(u)$ follows by reserving the initial iterations from one.

## PS-GC07. L1–4 and the joint flag budget

I checked lines 4494–5167. The later-value maximum restores monotonicity with loss $4/r$ independently of $m$. The sum over the grids divided by $m$ is at most $v(4P+1)/m$, leaving room in $1/v$ for the endpoint errors at $m\ge100v^3$. Also $\log(v)/r<|J|/(3m)$ by $m\le r^{1/4}$ and the lower bound on $r$. The kernel formula cancels the common determinant shift. Opposite sides and diagonal translation via row zero compare all increments, using the sweep with the common dilation included in the localization size.

In the activation test put $M\le k^{1-\beta-2\delta}$ and $B_1\le k^\delta$. On radius $b=s/(4MB_1)$ the logarithm gives $|M\mu\log q/(ks)|\le1/(4k)$. In the two-ended maximum principle the coefficient four beats the growth coefficient $2\sqrt2$. At the primitive root $B_1\mid M$ cancels the carry. The additional term is bounded by $64k^{-\delta}$. The projected entropy error is at most $D_0/(T\sqrt r)$ on each of at most $1+2/\delta$ blocks.

One bookkeeping detail matters for the auxiliary application with $a'=1/(100v^3)$. The interval $[a'/2,a']$ has both width and lower endpoint $a'/2$. Use a local size at least $200v^3$, keeping the requested reciprocal precision $100v^3$. Enlarge the lower requirement on $m$ with this size. Lines 4745–4760 and 5131–5146 allow the enlargement. It fits the stated bound. Using $100v^3$ as the only size for this step would miss the factor two.

For the common-frame test the diagonal sandwich exponents and both triangular conjugators are included before selecting the midpoint. Singular values tending to zero in a matched shear incur no reciprocal singular-value charge, since the scaling is undone by simultaneous invariance. The real log determinant and covolume terms must be kept until the actual differences are taken. In the band interchange there are three adjacent switches. The old quotient $b_-$ is cold on the first two and the old subgroup $a_+$ is hot on the last. Thus each reverse comparison follows by the cap and conservation. The counts of duplicated occurrences, interchanges and block shears fit $F_1^{[6]}(v)$ per list. The action is controlled in normalized rank and multiplicity. The two passes through the $F_6$ requirements fit the two $F_7$ applications per list and the given $F_8^{[b_1]}$ budget.

**Disposition.** I found no remaining unqualified analytic premise or quantitative obstruction in these specific uses, with the explicit submean hypothesis in the listed energy source and the local size convention above. This check relies on the underlying fixed-data constructions and the comparison lemmas recorded in the cited receipts. It covers their use here and the numerical propagation through §9.
