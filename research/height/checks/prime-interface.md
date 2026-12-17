# Prime and null-profile inputs in the comparison

17 December 2026 UTC. Supplement to [HP-0 through HP-6](null-and-primes.md), checking the interfaces with calibration, the scalar-energy comparison and the two applications. The scope here is use of the field, prime and nullity results. The volume comparison itself and its local constructions are separate claims.

## HI-0. Versions

Module | SHA256
--- | ---
[cheb](../modules/cheb.tex) | `143057b27a515e12b393aa4821f60d7f6e266e64ae23b4fce7cb474142c8f633`
[null](../modules/null.tex) | `ad5ee284b017333ca4a990e7cc8a532609797ddb7effd369aaaac1ce8cfcea0e`
[joint](../modules/joint.tex) | `770b4512c5b5a31c5f216e8d54d0a2ab17c45e4f0976332f8faf5f1483bdd8fc`
[energy](../modules/energy.tex) | `17ee75c24cf7d2ae1601088dc4724165425f403e38393e120877ec63a56ee089`
[jets](../modules/jets.tex) | `c524acad2d059692de2c83908484e3261862c397519bfdf21945a980ba69ef62`
[calibration](../modules/calibration.tex) | `4fb89917d7900f851f8ceee3c26f538e2fce544d51bdd4c32d991217dfb55cca`
[hc-polar](../modules/hc-polar.tex) | `fc889a4a922a7626129b0f535705b670f917c04650b16520575c84e0e5242ea1`
[hc-rows](../modules/hc-rows.tex) | `52c48ad340f132ac2310f3fd8ae39f51d72342765714033b7900ab37c989e1d9`
[hc-graph](../modules/hc-graph.tex) | `4b5615090c31c31ee2daa909344ca17ada826b8b12be2d893187ebe00bd9e6e8`
[hc-markers](../modules/hc-markers.tex) | `7ede0da9a8821d0dfb3a89f5c660ad9d9bcfc938840c8e5012cbd82a8af110b8`
[sort](../modules/sort.tex) | `599851bdb9984ecc6d308859ba11c09879af549c432049db84d6ce75aa4e4df2`
[Prime and null-profile check](null-and-primes.md) | `fc487f2fcc43326ffa1f4accc72131e0843a8791d0b105d1001c01e88092888a`
Application manuscript `artin/interval.tex` | `7e0fa753f0a4e842ea3926a5d10ab95f62285905c1910ff6e1615205648de937`
Application manuscript `artin/checks/line-referee.md` | `0c28f1668f07044c4afbfb0b410c6dd88de37ab51b444e270ad4189a4a39c644`
Application manuscript `flt/rational.tex` | `c6141c3c7c5fc5408cfd45d611a13f59d1c6610ba82c15a6636435b07d190d9a`

The application manuscript versions identify downstream checks only. The formulas being tested are included below. None of these later applications is a premise of this comparison.

## HI-1. Scope of the sources

Use HP-0's versions of H and Peano ERH, and its two links to Alpöge project 14 for the per-element normalization and the primitive versus imprimitive comparison in HP-2 and HP-4. H §§1–3, lines 269–1827, contain the introduction, projective-line statement with its local conventions, and metric optimization. H §4, lines 1828–3022, introduces the tensor calculation and the directional measurements. The present modules need none of those statements as external inputs. In particular neither optimization over projective metrics nor a flag-height inequality is used. The additive valuation and the measure on frequencies in H §2.1 agree with those in `energy.tex`. Its labelled-slot conventions are those of H lines 11914–11931 and 12074–12102. The needed directed contact and archimedean formulas are proved in this work. The indicator-carry construction is that of H lines 14512–14595, with the changes in the analytic proof recorded in HP-3 through HP-5.

For a second check on the analytic qualifications, [Peano ERH](../../../releases/v1.24.0/erh.tex) lines 725–775 gives the differentiated Gaussian calculation, uniqueness of continuous functions with specified Fourier coefficients on a period, and inversion for a continuous absolutely integrable function with absolutely integrable transform. The periodized Gaussians and the compactly supported continuous overlap in logarithmic coordinates have exactly these properties, the latter with transform of decay $O((1+|t|)^{-2})$. Lines 827–896 give the compact-disk zero lists, finite products and contour calculus by arithmetic operations on their power series. Lines 1928–1967 give growth on the required disks, and lines 2020–2060 give the stronger Dedekind bound of HP-4 on radius $9/4$. The latter is used only on cyclotomic fields and $\mathbf Q$, never on a general ray-character product with deletions. This distinction suffices because the prime interval estimate needs only the weaker bound on radius $11/8$.

## HI-2. Prime ranges

Throughout the prime estimates the field, finite exceptional set and number of prescribed profiles are fixed before the large parameter. At a completely split prime `hg:interval` gives full weight one, since the identity has class size one. At any unramified prime it gives the place mass per group element, $\sum_{v\mid p}n_v\mathbf1_{\phi_v=\phi}$. In particular summing over the group gives weight one.

* `calibration.tex` lines 243–247 takes $x=\exp((\log G)^3)$ and the interval $(x,2x]$. Its main term $x/e$ dominates $O_E(x^{11/12})$.
* `hc-markers.tex` lines 268–296 and 314–334 use $\xi=\exp(-(\log G)^3)$ and $u$ of size $(\log G)^8$ or $G^6$. At $x=e^u$, even on the middle half of the proposed interval in $\log p$, the ratio of the error to the main term is $O_E(\exp(-u/12+(\log G)^3))$, which tends to zero. The auxiliary intervals of relative width $1/\log x$ are larger than required by the estimate. The selected $p_0$ has log size $(\log G)^3(1+o(1))$, so the moving exclusion of $p_0$ requires no change in constants. One prime is used for a run of $e$ slots. Traversing the $e$ places over that split prime gives all prime ideals above it exactly once, and the intervening ideal-class representatives remove any requirement that a prime ideal be principal.
* `hc-polar.tex` lines 98–108 and 187–195 need $NG^2$ distinct split primes in $[Q,2Q]$, $Q=\exp(G^3)$. Dividing the log sum by $\log(2Q)$ gives more than this many for large $G$. The auxiliary prime with log size $G^6(1+o(1))$ is outside the interval then.
* `hc-rows.tex` lines 62–77, 147–156 and 192–220 apply `hg:interval` on $[\rho s/b_0,s/l]$ with $\rho=e^\delta$. The difference from $s(1/l-1/b_0)$ in its length is $O(\delta s)$ uniformly for sufficiently small $\delta$ since the pieces were fixed first. The map $\phi\mapsto\phi^{-1}\sigma$ permutes the labels. Hence the main term for the profile $f$ is $sR(f)/e$, using the reciprocal length of each piece. The same argument summed over the group gives $O(\delta s+s^{11/12})$ for the log sum of primes leaving a piece. Only a fixed finite list of line-coincidence profiles is possible, so the constants are independent of the shortest line on a later band.
* `hc-graph.tex` lines 78–156 use `hg:reciprocal` with lower endpoint at least $e^G/b_+$ and no bound on the upper endpoint. For fixed old label $\sigma$ and current $g$ the required element is $\sigma g^{-1}$. The error is $O_E((b_+e^{-G})^{1/12})$ per old band, uniformly for every frequency of its current band. The integral over the current bands is $R_{il}/c_l$. Summation over the $O(G)$ distinct old types preserves negligibility. For the separate reduction error, summing over the group and using the polylogarithmic log lengths gives $O(G^{-189}(\log G)^{O(1)})$. No bound uniform in the degree of a changing field is needed.

## HI-3. Discriminant and nullity

The power bases of `hg:different` give the unramified and uniformizer bases used in `jets.tex` lines 276–303. At a slot $(g,p^s u)$ the component of `hj:contact` is $(g^{-1}v,\mathrm{Fr}^{-s}\bar g)$. Thus a second slot at shift $s+j$ has contact precisely for $g'g^{-1}\in\Phi_v^j I_v$. With the higher frequency denoted by $t$, the discount $p^{-(s+j)}dR(u)$ equals $dR(t)$. The unequal-frequency contact in `hj:pairs` therefore uses $(\log p)/|I_v|$ and counts each such pair once. For equal shifts the sum over inertia and ordered labels counts each pair twice. This gives exactly the two coefficients used in `null.tex` lines 103–147. In `hj:different` the trace matrix is $U^{\mathsf t}U$, so the log valuation of the determinant of $U$ is $e\delta_v/2$. In the parameter comparison the derivative valuation is $\delta_v$, by `hg:different` over the unramified subfield. These statements include wild ramification.

The definition `ha:W` uses half the constant $\log(2\pi\exp(1))$ on $R(f^2)$ and sums the label counts in both $B$ and $R$. In conjunction with `hjc:kernel` this gives the single-piece term $\tfrac12(g(Y)-g(X)-g(Y-X)-(\gamma+\log(2\pi))(Y-X))$ where $g(x)=x\log x$. The same-label and conjugate-label pair terms each have coefficient $-1/2$ on the respective inverse-distance and inverse-sum integrals. At every embedding complex conjugation acts by left translation and has no fixed label. Thus every quotient and constant in HP-3 matches the written definition.

The scalar use in the Artin interval calculation takes $E=E_0(\zeta_\ell)$ with odd $\ell$ unramified in $E_0=M(i)$. It uses `nu:null` at fixed $\ell$, integer height scale, descent length and assignment list. In particular its test supported on just one lift of a label is allowed. The carry is supported away from that interval on each conjugate label until at least $(\ell-1)u_-$, and the uniform error per lift is proportional to $Z^2/\ell$ for common maximum $Z$. The cutoff is removed before allowing the other parameters to vary. In descent to $M$ the equal-frequency sum over $I_v\cap\operatorname{Gal}(E/M)$ is the relative different even when $M$ has real embeddings. It cancels precisely $(D_E-D_M)R(q^2)/(2[E:M])$ in the normalized bound. These are the hypotheses rechecked in AL-2 through AL-4 of the application manuscript.

For the rational application over $\mathbf Q(i)$ the discriminant is $-4$, so $\delta_v=\log 2$ above two and zero elsewhere, with $\sum_v n_v\delta_v=\log 2$. For one row of order $2$ on $[1,2)$ with rational flags the correction in `hj:different` is $\delta_v\int_1^2 4\,du/(2u^2)=\delta_v$. For two identical leaves of weight $1/2$ the packet term is $4A_\Gamma(d)+eD_E$ by `ha:W`, since $R(d^2)=e/2$. After division by $e$ this cancels the local different cost. The interaction of the two conjugate labels is nonpositive, as required for the upper bound by dropping it. That application does not use any null profile.

I found no additional hypothesis or outstanding mismatch in these checks. The final use of the volume estimate depends on the full argument for `hd:volume`, outside this check.
