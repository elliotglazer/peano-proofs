# The signed 256-frequency integral and its fixed rational witness

**Application checked 19 December 2026.** The first conclusion of PG Theorem 1.5 is an ordinary inequality for precisely the restricted scalar used at [G2:end](../G2.tex). The earlier full calculation and its error proof apply unchanged. They suffice for this numerical dependency under the same computational assumptions. The inference to a single arithmetic proof at a fixed input is justified below. I found no numerical correction needed in G2. This check concerns the fixed comparison, conditional on the variable-parameter limit arguments giving G2:ordinary, G2:primebound and the limit in G2:probe.

## Texts and scope of the earlier verification

| Text | SHA-256 |
| --- | --- |
| [Main paper](../prime-gaps.tex), lines 45–85 | `0fccbdbfd4f1ec336ff441d7e73746287c8b74f856a348a7321de52ee540368e` |
| [G2](../G2.tex), in particular lines 1323–1357, 1419–1487, 1892–1955 and 2240–2454 | `bf33921d7ea52ec4a6fb22c6843d70c6f11dbf3eb48953dc4672cd17d35ec410` |
| [G2 computation entries C1 and C3](../G2-record.md#computations) | `7c1a6e0beaa7056319c835d738709af47684ad1caa1defb2797cb68ec99099b5` |
| [PG, release TeX][pg] | `ad8bad1621b2eb69ab259cace776b9589469a71bbcd8d87460bbbc650d5b26a6` |
| [PG release findings][review] | `871113a301c5a31d855a3bf86cf9d7c19e611e6c248273f7e7dbeacb1abfaac4` |
| [PG computational record][comp] | `d24b12691e36e9841a384995f70ae25b1019fb13aefa2aaeae38dabda5068bc3` |

All public citations use [commit `6edd00c8bd8b5f804e899241593ad09293353378`][pin]. The [release register][reg] points to the PG156 findings. The [edition register][ed] records `2c72b7d3506aa` as the historical identifier of `pg156-v1.0.0`. The bibliographical distinction matters here. The [findings][review] lines 5–23, 81–123 bind the tracked Protocol A author verdict of 17 December to PG156-1. The conditional W116 and the working W256 have different TeX hashes. W256 added the extended proof. PG156-1 additionally checks the powers on the actual vector lengths and orderings (F21) and preserves the reconstructed numerical parameters and arithmetic (F22). The earlier C12 statement about using only 192 frequencies concerns its historical draft.

I checked the [55-file manifest][manifest] against the files and their pinned Git blobs. The two release files, 31 research files besides the manifest and 22 scripts exhaust the three PG directories at this pin. Both reading copies agree byte for byte with their respective release files. The manifest digest is `3f7578e8a732c68eb8c9635088a89b9a7cdef21dc3c0587967956a96dd25e0ab`. The [additional exact check](numerical/RUN.md) reads the original ZIP by digest, verifies the 613-member set and all 612 inner pins, and compares the parameters actually used with all six blocks of `data/numbers.json`. The version comparison uses the contents in PG lines 5451–5473 and C1, including both new residual rows. The older title in the ZIP does not select the data.

The original [replay receipt][receipt] has digest `a50b8ed6e1795933d184ca92fbdee4b3a29e9e824d578a987747f0f7dbef1eaa`. I checked the one recorded Windows integer-width substitution against the original source as bytes. I also compared the ZIP's 512 archived centers and associated error fields with the paired input. All centers agree. Of the radii, 571 low and 1474 high changed by at most $2^{-73}$ and $5\cdot2^{-73}$ respectively. The comparison below uses the regenerated rows identified by the receipt, SHA-256 `70a40efd6959babb8fab35445b37cba072c219e745eae1835043e4c3dafd21a8`.

The [claim inventory][checks] N1–N2 and Z1–Z5, [calculations][comp] C1–C10, C21–C23 and C25–C33, and [live enclosure results][live] distinguish the mathematical stages.

* N1 uses Appendix G and the regenerated unmarked shell intervals. N2 uses H on the five deleted quantities. F11–F13 address the node scales, the interpolation error for a bounded residual and the signs before taking the nonnegative square. C23 checks the omission weights, charged rows and all 23023000 complex erased entries against the generated data.
* Z1–Z4 require the matching and change of center, marked-site and radial bounds and contraction error proof in I–L. The record includes the five coefficient tables, 768 phases, 24576 Fourier moments, 256 endpoint factors, 1918070 complex power coefficients, 125321216 power-vector entries, 295026688 packed entries and both ranges of radial balls. F14 and F15 correct the scale for the multiplier near zeros and apply the radial uncertainty to the exact interpolation coefficient. Z5 needs the separate absolute tail and the new frequency allowances.
* The [live results][live] lines 28–41 contain the final Z5 calculation. Lines 63–65 and the receipt's `endpoints` instead report the auxiliary checks with the source archive's error budgets. In particular `954975308723322911` is **not** the upper integer used in G2. The [offline arithmetic][offline] lines 12–29 and 47–56 and my separate check both start from previously computed enclosures. They cannot establish inclusion of the true integrals on their own.

The earlier reproduction is documented in [COMPUTATIONS.md][comp] lines 128–202 with the archive, commands, versions, flags, width change, negative checks and distinctions between complete comparisons and spot tests. The [live output][live] has SHA-256 `741b95ece7bde7c23c3f3d4fcc7c5b9f2708acda8c48e9494c3c7065baebc740`. The computational assumptions include correct outward ball operations, the stated rounding, explicit fused operations and gradual underflow. No native program was built, loaded or run in this check. Protocol A preserves unaffected evidence and requires rechecking changed applications. Here the same program inputs, enclosures, constants and target real inequality occur. The change of formal theory affects the application below. It does not call for new numerical enclosures.

## Equality of the two fixed scalar expressions

Write $T_0=10^{18}$. Use $Y=.2866$, $h=Y/3477$, $X'=3189h$, $\rho=.14825$ and $\delta=.000002$. PG lines 3297–3396, 3580–3594 and 4588–4609 use $B=\mathbf1_{\mathcal D}F$, $C=\mathbf1_{\mathcal D}U$, $G=F-B$, $Z=U-C$. The 34 omitted-coordinate integrals in $E$ are summed in the scalar product. Keep independent copies of the two erased variables. With $m_B,m_C,m_{BC}$ the squared norms of $B,C,B-C$, the scalar is
$$
 \mathfrak L=
 \mathcal P(G,Z)-\|\sqrt d\,EZ\|^2-D_{\rm int}
       -c_Bm_B-c_Cm_C-c_{BC}m_{BC},
 \qquad
 \mathcal P(J,K)=2\langle EJ,EK\rangle-\|\sqrt q\,EJ\|^2
                                     -\|\sqrt\varpi\,EK\|^2 .
$$
Combining the two multipliers of $(EZ)^2$ gives G2 exactly. The correction $d$ is added to $\varpi$ before multiplying by that square. The outer price vanishes through 3190. For inner $\ell\le3189$ use every prefix $3191\le b\le3477$ and round **each** price increment up at scale $T_0$. For $6492<\ell+b\le6520$ the increment is $(1/q_b-1/q_{b+1})\cdot .0618/w_*^{(b)}$, and for $6520<\ell+b\le6566$ replace $.0618$ by $.1088$. These are $1.0400-.9782$ and $1.3395-1.2307$ from the two replacements, with $1/q_{3478}=0$. Outside these cases the increment vanishes (PG 4612–4639, 4698–4722).

For the ordinary part, the only couplings to the last two entries are at the empty probes. Restriction to the deleted set gives the vector $(B,B-C)$ there. Thus $Q=P_{22}+\Pi P_{12}+P_{12}^t\Pi^t$ acts on it. Use $2B(B-C)=B^2+(B-C)^2-C^2$. This gives $(Q_{11}+Q_{12},-Q_{12},Q_{22}+Q_{12})$ for the three coefficients, with the positive numerators in PG 5496–5503. It fixes the sign of the mixed contribution even before applying upper bounds.

For the marked part (G2:probe, PG 5190–5207 and 10134–10235), each word uses distinct sites. Two words can coincide only via a partial matching of slots. A fixed matching on $l$ occupied sites has $34!/(34-l)!$ assignments even with repeated labels. The two original word denominators stay in place. If some slots become constants when moving the center of a word of length $m$, its $l'$ surviving sites leave $(34-l')!/(34-m)!$ extensions. Thus centering before matching gives the same integral as changing both the polynomial and site variables in Appendix I. The mean of the two mixed orders has their summed coefficient. The common diagonal translation has measure $\delta_0-\mathbf1_{\rho<s\le Y}\,ds/s$ since $Y<2\rho$. Both reflected copies on $Q=D$ count even for equal marks. On $P=S$ substitute $t=(S-Q)/2$ first. The auxiliary marked cutoff $.29325$ exceeds $Y$ on the required total support. PG 10170–10171 subtracts the pure $FF$ unmarked monomial once. Consequently one must **add** $\|F\|^2$ once to the signed Fourier computation to recover the full $D_{\rm int}$.

## Exact signed arithmetic and a separate check with rounded columns

In units of $T_0^{-1}$, PG 5554–5640 gives shell sums using a lower cross term and two upper costs. The unrestricted positive term is bounded below by
$$
 2094547830320567923-4050047471091288-1134989787143306791
 =955507995706169844 .
$$
The five bounds in PG 5760–5763 in units of $10^{-11}$ are $(273207,97232,228444,110175,8331)$ in order $m_B,m_C,m_{BC},S_F,S_U$. Apply PG 4761–4773, 5632–5640 and 5951–5974. For the prime loss put
$$
 x=34Y m_B S_F,\qquad y=34 X'm_C S_U,\qquad
 v=1.216m_B+1.466m_C+1.05m_{BC}
$$
using the indicated upper bounds. To test a cap $c$ on $v+2(\sqrt{x}+\sqrt{y})$, check $c\ge v$ and test $t=((c-v)/2)^2$ by $t\ge x+y$ and $(t-x-y)^2\ge4xy$. For the correction the bound is on the square itself, so test $t=c$ with $x=133000692806734/T_0$ and $y=m_C\cdot12167617920776337/T_0$. Both tests pass at the stated caps and fail if those caps are decreased by one unit with the same inputs. Multiplication by the ordinary coefficients gives the middle loss. In the order prime loss, ordinary loss, correction, the three upper integers are $19679649802718$, $302887000899400$, $135521313791279$.

PG 10546–10610 and 12255–12290 use $b_\nu=2-\mathbf1_{\nu=0}$ for $0\le\nu<256$. Read the alternating low and high lines of [paired256.txt][paired] at index $2\nu$, nearest binary64 with ties to even. The four low and seven high error fields are nonnegative. The factor for nonzero difference frequencies is already in the contraction and is distinct from $b_\nu$. Write $M_L,M_H,R$ for the sums with weights $b_\nu$ of the two centers and the combined errors. The [independent sum](numerical/RUN.md) gives
$$
 (\lceil T_0M_L\rceil,\lceil T_0M_H\rceil,
 \lceil T_0(1.1R+511\cdot 10^{-12})\rceil)
 =(-45038951833186840,-759231783144,16087628109819).
$$
The additive charge occurs $1+2\cdot255=511$ times. For the omitted part the two totals rounded after summation are $679091$ and $243767$ in units of $10^{-12}$. Hence
$$
 T_0D_{\rm int}\le999999664309128360-45038951833186840
 -759231783144+16087628109819+922858000000
 =954976963730268195 .
$$
Subtracting this and the three losses yields $T_0\mathfrak L\ge72944011408252$.

A check using just the printed column ceilings is also possible. Their sum in [the live comparison][live] lines 37–38 is $14624651918023$. Applying the weakened factor $1.1$ to that sum would cost seven extra units. Instead use Proposition L.1's actual factor $1.01$ and additive $10^{-15}$ before weakening. The new error cap is
$$
 \left\lceil\frac{101}{100}\,14624651918023+511\cdot10^3\right\rceil
 =14770898948204.
$$
Even charging the four tail ceilings separately as $(679091+1+221377+22391)10^6$, the resulting upper integer $954975647003106580$ is below the one used by G2. This also explains why the separate ceilings in the intermediate tables need not literally add to the displayed final totals.

## From the ordinary bound to one derivation

The input from PG 219–239 is the real inequality for (15.1). The separate PA conclusion and Corollary 1.4's conditional N3 at 192 frequencies play no role. The formal bridge uses the rational generator of PG 5174–5284 on the restricted expression itself. In particular $S_F,S_U$ with their face denominators are only devices for the ordinary upper bounds. They must not enter this generator.

To check the mesh argument, keep all components, including the unused inclusion–exclusion entries, under the side's volume constraint. This gives $143300$ per side even with the independent erased coordinates. At a listed tied value read the entire tie. After substituting the line variables, decide every constant comparison with the assigned strictness before applying a strip bound. Denominators on the admitted pieces have positive rational lower bounds $\delta,\rho,.01,1$ for component, translation and profile factors respectively. On an accepted cube the Lipschitz bound $L_0$ controls the oscillation in sup norm. The Taylor error uses $B a_0^{m+1}/(m+1)!$ with $B$ already including the exponential bound. For a proper wall of normal $b$, the union of crossing cubes lies in a strip of volume at most $2^{1-m}\|b\|_1/\|b\|_\infty\le 2^{1-m}d'$ by slicing along a largest coefficient. Charging $2B$ there and twice the accepted-cube error elsewhere gives
$$
 0\le\mathfrak L-l(m)
 \le 2^{-m}\sum_{\rm pieces}
   (2L_0+4Bd'h'+B\,3^{\lceil 2a_0\rceil}).
$$
Indeed $2^{m+1}a_0^{m+1}/(m+1)!\le e^{2a_0}$. PG Lemma 15.3 uses the center-zero polynomial with the norm restored. Its bounds (PG 5338–5447) give fewer than $2^{2^{29}}$ pieces and less than $2^{7000000}$ per summand, with $2^{29}+7000000+17<2^{30}$. Thus $m=2^{30}$ costs less than $10^{-5}$ and
$$
 T_0 l(m)>62944011408252>50000000000000=T_0/20000 .
$$

This is one true test of a standard rational algorithm. A complete evaluation comprises finite lists of integer operations after clearing positive denominators. For this fixed input a derivation can use the defining equations on each numeral and concatenate the finite derivations, or introduce the accepting trace existentially by its bounded check. The argument establishes the existence of the derivation in $\mathsf I\Sigma_1$ without expanding a grid of $2^{2^{30}}$ divisions per axis. Only the lower direction $l(m)\le\mathfrak L$ is needed inside the limiting comparison. The numerical inference therefore requires no internal assertion of soundness for the native arithmetic, no inference of $\mathsf I\Sigma_1$ provability from PA provability, and no search depending on $x$. With the fixed error $1/40000$ in G2:eventual the remaining lower bound is strictly positive for every sufficiently large $x$.

The claim checked here retains the assumptions on the original computation and the separately proved uniform estimates. No unresolved numerical premise appeared beyond the documented implementation assumptions. A new choice of profiles, correction, masks, line conventions or error budgets would require rechecking the affected enclosures.

[pin]: https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378
[reg]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/verification/releases.md#L7
[ed]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/verification/public/revisions.md#L349-L353
[pg]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex
[review]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/REVIEW.md
[comp]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/COMPUTATIONS.md
[manifest]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/SHA256SUMS
[receipt]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/receipt.json
[checks]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/CHECKS.md
[live]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/enclosure-output.txt
[offline]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/offline-output.txt
[paired]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/data/paired256.txt
