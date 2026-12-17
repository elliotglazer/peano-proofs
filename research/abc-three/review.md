# Reading the four-level argument against the prior proof

17 December 2026 UTC. Author check in advance of preparing the new manuscript. The comparison copy is [the 1.25.0 paper](../../releases/v1.25.0/abc.tex) SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`. I used the following notes in their original form.

Note | SHA-256
---|---
WT-P | `6137450b885d40677286c7dc9c348c04840c6166f67eb6c5b310133918c0953f`
WT-Q | `17786fe07327870d2b69e43f4a41cf0cca88acf1e247d5618d1261145cc18bf6`
QS | `d053dbf0ba362c1e7a90be35ac3c09c55663267faa46dcfbaa224bd08d0fcdad`
FL | `25e646b6e22a33a25bebd458fb339ba924ce819b88e8fdd3701e159bce4e8a9e`

## IA4-1. WT-P and §5

I also checked the integrated polarization section at `eaeb217b09bf1d7527c52c2116e3abfcb9438883067aeb80cc8e4043d9351b99`. There are two cutoffs in the graded module argument. For a row discarded in the filtration one has already spent at least \(qP\) of the total degree. Thus the estimate on the number of rows lost counts both missing and discarded rows. It suffices to use the rational positivity proof from §5 for the surviving rows. At the lower endpoint \(q=2\), the residual factor divided by \(n(q-1)\) is at least \(1-1/50-4/50=9/10\). The finite avoidance of primes applies simultaneously to all remaining row sets and the three values of the cap. The later changes over the rational function field preserve formal coefficient identities. Evaluation on field points alone would be insufficient.

For the shifted lift of an invariant of degree \(e\) the transpose has degree \(-e\). An input of degree below \(e\) on this side maps to zero. In degree \(e\), vanishing on positive-degree multiples is exactly what removes positive translations. Mapping only generators of degree \(e\) nontrivially and extending linearly over the source algebra therefore realizes the prescribed functional. This works separately for each required invariant with the same exceptional primes. The second lift of the two-part construction may be the constant 1.

The decomposition of the coefficient on \(S^c\) first maximizes the number of coordinates above \(B_1\) and then their weight. Translation reaching the selected pattern cannot lose weight there, or an earlier pattern would be present. The lifted difference has strictly smaller ordered data except at the cancelled coefficient. In the correction itself, the first factor uses at most \(2\Psi\), and the second can use the full degree through \(cnqP/2\). Indeed \(q_1\ge b'/(3s)\), \(q_2\ge3q/4\) and the omitted fraction is at most \(4\cdot10^{-12}/s^2\). Weight moved by the first factor is unclipped on the receiving channels. A loss \(h_i\) on the sending channel gives a strict increase \(\min(h_i,t_i-B')\) for \(h_i>0\). If every such loss is zero, a nontrivial second lift sends weight to a channel initially at most \(B_1\). This proves a strict increase for every new term.

Finally, in degree \(d\), at a minimal offending capped sum \(\phi\) with excess set \(S\), look at translation weight \(0<r\le e'=\phi-|S|B'\). A source for the chosen pattern at capped sum \(\phi-r\) must have capped sum at most \(\phi\), and the decrease must equal \(r\). A loss on \(S\) is then impossible. Hence the coefficient of the pattern on \(S\) is itself invariant, by the previously established bound in degree \(d-r\). For \(e'=0\) this is automatic. Each subtraction preserves lower degree equivariance. This verifies the induction without requiring a higher extension to agree with a previously chosen basis of generators.

An arbitrary extraction needs only the clipped bound \(b'P\). Good extractions cost at most \(aqP\). Since \(\rho\gamma q< b'+1\le2b'\), their total together is at most \(3\beta n b'P/2<\Psi\). The central action is literal Witt addition at the tested point. Multiplying by a translated monomial cannot reduce the capped sum. This checks the simultaneous decoder at both the target and the helpers, including the case with no exceptional coordinates.

## IA4-2. WT-Q01–04 and §§10–11

I checked the finite capped law with its terminal atom. Given the other weights \(Y\), the first slot contributes at most \(r^{g-Y}\) to the probability of the strict inequality. This still holds when \(g<Y\). The factor for each other slot is at most \(j/(j-1)\), and hence the product is \(s-1\), without an extra factor \(s\). The base degree after an \(e\)-th power has the form \(e((D+i)P+h)-W\), one possibility for each \(h\). Thus the upper progression has ratio \(\exp(-e/t)\). Counting the intermediate integers would be too expensive. The first exclusion adds precisely the same tail with \(e=1\) to its linear estimate. The two independent base counts give the required gap since
\[
  1.75+0.5-0.56+4/\tau+
             0.522(1.88+6/t)<2.672<2.68
\]
already at \(\tau=600\cdot256^2\), \(t\ge\tau\). The comparison counts reachable coefficients after the directional exclusions. Higher energy equations do vanish on the selected input list by triangularity.

The loss in contact from scaling the increments is \(c_{\rm der}P\). The actual rounding loss after multiplication by \(D\) is bounded by \(6D/E\). Using \(24N^2\le0.4\cdot 2^{4N}\), true at \(N=2\) and preserved by the ratio of successive terms, gives the remaining gain in units of \(\tau\) after paying \(\Delta\) of at least
\(4(0.69)-0.047-2.68+(1.75-0.4)/N>0.03\).
Restoring the two respective increment weights in a contributing monomial gives two degrees at least \(DP\) summing to \((2D+\Delta)P\). Their excess costs at most \(k\Delta P\) in total, since each normalized log size is at most one. Thus \(4AP\) from the digit rounding and the desired extra \(kP\) fit in the gain. The split at \(\theta_0^{kMP}\) in the second case of §11 consumes this last estimate through \(\deg f_\alpha\le k(D_d-1)P\). Neither the homogeneous elimination nor the choice of a short row needs separate upper bounds on the two degrees.

## IA4-3. FL-02–05 and §§4–9

With \(R=2^{80}s^6\), the reciprocal geometric constant and the mask ratio are respectively at most \(128\cdot10^{17}s^6\) and \(512\cdot10^{17}s^6\), both below \(R\). The last gap comparison of §8 works since
\(85\cdot 2^{24}R^6/(2^{18}R^4)=5440R^2\).
The packet ratio enters this comparison only under the logarithm. In the corrected interpolation itself the full ratio enters, but \(4 e^R n e^{-9X}<e^{-8X}\). This is uniform over the simulation primes and costs no power of the certificate prime.

I checked the large constants in the expansion by retaining \(U_s\le e^R\) and \(C_a\le e^{2R}\). The decreasing part of the leakage is at most \(e^{5R-2Y}\), \(Y=L_* /(64s)\ge B/(128R^2)\). The floor in the interpolation size is charged only on the skeleton, with at most \(500RX\) steps per direction. The reversed path reuses the length. Before buffering, a logarithmic size \(F=e^{-380X}H\) on a reduced pair gives \(R^3 F\) for one elementary shift and \(e^{2R}F\) through a word of length \(U_s\). Taking the inverse and conjugating the node offset still costs at most \(e^{5R}F\le e^{-370X}H\). A mismatched edge only uses the previously charged permutation. On an eligible edge the matching at the output is the inverse of that at the input, so even the arbitrarily completed indices respect the identity congruence.

The number of corrected layers per channel is at most \(e^{4R}X\). With \(m\nu\le3L_0qe^X\) and \(\log(2+m+S)\le 2e^{-370X}H\), the first term of the corrected row bound is at most \(180L_0qe^{-369X}H\). The second is at most \(2\gamma nq e^{-409X}H\). Together these are bounded by \(R^5qe^{-369X}H\). Multiplying by the layer count and \(nq/T\le e^R\) gives the advertised \(e^{8R}Xe^{-369X}\) charge in units of \(TH\). This uses the maximum over helpers at each place. A bound adding their separate heights would be inadequate. For the target the common prefactor is at most \(e^{2R+RB/32}\le\sqrt k\) with \(k=2^{RB}\). These estimates also explain why the old sufficient requirement \(k>2^{B^4}\) can be removed. The new formula for the helper height must occur in §6 as well as in §9.

## IA4-4. FL-06 and §§11–13

Here \(X=B2^{20RB}\) and \(64 RB=2^{590}s^{42}\). The strict integer gap \(X^3<2^{64RB}\) pays the factor \(\log 2>1/2\) on taking the first natural logarithm of \(T_4(590+168N)\). Thus the triple height exceeds \(2^{X^3}\) and the obstruction height \((C+1)\log c_0\) exceeds \(2^{X^2}\). The new counts give \(2^{6E}s<L,\ s^{20}<L,\ 12E^2A<L,\ k>L^{1000}\). These suffice for the lifted labels, the two row sizes, the order of the two matrices at infinity and the common Taylor certificate. The upper bound on the size of the short rows needs \(a_0\le b_0\), imposed by interchange before these choices. There is no dependence on the prime subsequently chosen for the derivative polynomial. The finite maximum and Fermat applications retain the maximum form of the cutoff.

This assessment covers the notes and section named above. It is a check by the author team, with the final full manuscript to be identified separately. It provides no claim at three exponentiations.

