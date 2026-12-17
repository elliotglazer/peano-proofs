# A downstream check of tensor prices, Fourier windows and the common draw

16 December 2026. I checked the uses of the number-field and sampled-field prices in “An arithmetic trip to a fixed fiber”, “Coefficients and parameter variation”, and “Arrays and conditioning” through “Compact histories and simultaneous choices”. The reviewed sections have SHA-256

* `bridge.tex` — `6fe4539e37783e3109eae11447eff3b3ca439bf257325ef482886286b445fece`
* `arrays.tex` — `45bb452656b3abe1580a447ac1c1697149703174a9800d44551c2720a1ac5f5c`

The comparison uses (P.1), “One law for all the tests”, “Hub limits and a continuity bound”, “Selected templates” and “Width and slopes after choosing the bands”. For the original selector issue see the [Astra calculation CV02–04](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/verification/reviews/crossvol.md). The one-variable formulas below use the manuscript's own price rules.

**PS-PA01. Which charge is used.** At block length $B$ take one price per packet at charge $\delta_B=B^{-1/2}$. For a dyadic replica count $n$ write $a=\sqrt n$ and take $a^{-1}P(T;az)$. In the bridge inequality use movement $ag$ before division by $a$. The bonus becomes $\lambda/2-\lambda^2\log(2)/(2g)$ with $\lambda=\delta_B/a$, and the geometric shortfall divides by $a$ by homogeneity. The original hub subtraction is $(ah+\delta_B/2)\log d$. Distances divide by $a$ and energies by $n$. Thus $\lambda^2\log |X|^{nB}=\log|X|$. The large centering shift of a temperature interval is already built into the binary midpoint of two wire products. Indeed the top temperatures interpolate from $(0,2t)$ and $(2t,0)$ to $(t,t)$ with bottoms $(0,2t)$. The companion is signed. Charging the interval's centering again as an explicit column score would violate the required bound $|s_j|\le VR$.

**PS-PA02. Danger from a high-level frame.** The replicated action is $\sum_g f_g P_g^{\otimes nB}$. Every permutation has operator norm one and finite-place entry maximum one. Thus the coefficient bounds use $\sum_g |f_g|$ at infinity and $\max_g |f_g|$ at a finite place, also for the inverse with its own coefficients. The radius in “A disk radius with no high-level height loss” uses the individual order $2^\ell$ and the two endpoint differences. The integrated slope charge for one occurrence is at most $2h(c)+h(c-p)+\ell\log 4+\log 2$ before substitution. The high-level monic equations affect the offset. For substitutions the nonconstant part to the $u$th power can contribute to bidegree $(i,j)$ only for $u\le i+j$. Across repetitions use the maximum slope because the indices add. Adding one at infinity pays for convolution with log offset $-2\log(1-e^{-1})$ per occurrence. Extract the mode order after this product. The combined Taylor allowance is $m_0=O_I(D_1)+O_k(1)$, with $\lambda D_1<2\eta_0\sqrt\rho$. A power $p$ uses $pb_\nu+a_\nu(i+pm_0)$. In particular $\lambda B_0\to0$ for each fixed $k,n$, even when $B_0=\int b_\nu$ includes heights of all frame coefficients.

**PS-PA03. Fourier changes and determinants.** For a repeated sample selector the Fourier change on just two copies of $\sum_j e_j^{\otimes3}$ leaves off-diagonal coefficients $\omega^{(s-r)j}/\mathcal N$. The manuscript first compresses this selector to a single copy at temperature zero while retaining every leaf flag at every site. Diagonal copying at zero and its adjoint cost zero. Moving the copies costs at most $\chi_B=\lambda\log\mathcal N\sum_t|t|$ in either direction, also after any hub operation. Now the Fourier changes on equations and outputs with the inverse on the remaining sample index turn $[s^i]V$ into its product with a rational cyclic shift. The projections in the other arms need no commutation with $V$.

The pivot minor after stripping gates is block triangular with determinant modulus $|\Delta_j|^{d_0}$. Invert this minor, then undo the pivot gates on the left. Their determinants have modulus one. Undoing the row correction restores $+\lambda\log|\Delta_j|$ in each stack normalized by $d_0$. Comparing two packets cancels these terms with stack signs $(+,-,-,+)$. With $q_jd_0$ rows the residual cost after normalization is at most $2(P/R)\chi_B\sum_j q_j\to0$, since $P$ has finite range and $\mathcal N$ is polynomial in $B$ at fixed $k,n$. For the two radii the local output rescaling has mean log cost $\lambda u\sum_{j<m}j/m=\lambda u(m-1)/2$. The initial frequency cancels on the input. The later independent upper arm leaves just the middle gap, with dimension fraction $1/P$.

**PS-PA04. Larger powers at fixed hub.** Set $d_{\rm hub}=qd_0$. Gathering the cloud at $(R,0)$ gives rank at most $d_{\rm hub}^p$, leaving a geometric upper residual per copy of at most $RV+(\lambda Vk)^2(\log d_0+V)/R$. Conversely balanced pivot words form a direct sum at all sites by the retained flags. Their number is at least $q^p/(p+1)^q$, so the lost hub term is at most $hq\log(p+1)/p$. Here $p$ tends to infinity before $h$. The Frobenius conversion costs at most $(\lambda p/2)\log d_{\rm hub}$, precisely the extra hub subtraction. These estimates avoid a loss proportional to the column alphabet.

At $h+2g$ choose a maximizing coefficient along a subsequence attaining the limsup, before drawing the place. Move only the data legs of dimension $d_0^p$ on each side. Translation leaves the block indices and flags displaced by $g$ and the signed term $2g\log(d_0/d_{\rm hub})\le0$. Thus $m_p/p\le E_h-E_{h+2g}+2gV+o(1)$. On the full joint law the integrated shortfall per copy is bounded above by

$$
2m_p/p+\tfrac{\lambda}{2}\log q+
 \frac{\lambda^2\log 2}{2g}\log d_0+
 \lambda B_0+\lambda(i/p+m_0)VH .
$$

The finite log maxima enter with a plus sign in this upper estimate. At $g=\sqrt\rho$ the third term is at most $Vg$. The last is at most $(D_{\rm prob}+V)VRH/S$. This recovers the stated deficit before any packet restriction.

For $a_\nu<S/2$ the surviving large-index decay is at least $\lambda S i/4$ before division by $p$. The maximizing index is $O(p)$ at fixed data, so $p^2$ equally spaced samples give no lower alias. Every upper alias starts at index at least $p^2$. The ordinary sum parameter $W+\lambda$ is fixed throughout this extraction. Polynomially many sectors and the Fourier sum cost $O(\log p)$, and the geometric tail vanishes. The inner Poisson density is at least $(e-1)/(e+1)>1/3$. Apply the lower-limit bound to the nonnegative shortfall in $p$, then to the absolute error in $h$. This order removes $E_h-E_{h+2g}$ without convergence rates.

**PS-PA05. Moving embeddings and common successes.** Adjoin the lifts before selecting the law, taking all prolongations of each packet. Cut off every nonzero element and its inverse with summable losses and retain closed charts. A limiting tuple then still defines an embedding. The finite frame data have local charts at that tuple. At the input lifts the principal part is fixed, and differentiating the individual factors before pulling back their pole divisors controls collisions. The first $\lfloor cD_1\rfloor$ derivatives have combined rank fraction at most $C_k(c+1/D_1)$. After clipping at $A$, pick $c$ small, then the relative chart distance $q'$ so that $\lambda D_1(C_k+c\log q')<-2A-1$. This works uniformly in the replica level after the block limit since $\lambda D_1\ge\eta_0\sqrt\rho>0$. Only explicit template expressions require this continuity.

Conditioning the joint draw on mass at least $\delta/2$ costs $2/\delta$ once. For a single normalized stack volume the limiting failure bound is at most

$$
\frac{4VH}{\delta S}+
\frac{2^{32} V^{10}P}{\tau\delta}(1/k+H/S)
\le \frac{2^{40}V^{14} k^{1+\alpha'}}{\tau S^2},
$$

using $P\le 2V^2k/S$, $1/k\le H/S$ and $H\le\delta k^{\alpha'}$. Each fixed replica bit has limiting lower success probability at least $1/2$ after the finite union bound. The recurrence mass of a prefix splits over its children, and $R(w0^j)\le\mu(w0^j)-\inf_{c\ge j}\mu(w0^c)\to0$. Successive positive-mass extensions therefore give unbounded successful indices on one history. The cloud event of probability tending to one is intersected with each fixed positive prefix. This avoids summing probabilities over replica indices or assigning a price at a single prescribed limit embedding.

I found no unresolved price or limit-order objection in these passages. This check treats the disk, energy and realization lemmas as internal inputs. It does not assess the final dimension argument or constitute formal verification.

