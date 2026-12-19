# Two-ended word flags and the completed comparison for odd zeta values

## Claim and texts

In the cut of [Z](../Z.tex), lines 122–142, the graph in lines 696–1008 and its central output satisfy the two-subquotient comparison of S, Lemma 22.1, with the flag, relative length and image rules of S, Proposition 18.3. The conclusion is the simultaneous assertion of Z, Proposition `Z:compare`, including its use on the separate grades in lines 1555–1632. I find no outstanding defect in this application. The argument below makes explicit the common analytic frame for an arbitrary number of nested steps, the loss of digits at the truncations, and which comparisons survive completion.

The following SHA-256 values identify the texts. Public links point to the reading copies at the indicated revision.

| Text | SHA-256 |
| --- | --- |
| [Z](../Z.tex) | c811c1391708b5c1d1a11843f54cba673d106d79132d442b0d5b63ccbb35f407 |
| [Assembled paper](../odd-zeta.tex) | 45b2298f26fddc4c9448a939a5ddfb749d1e37c91563754919e33a6b2a4f7213 |
| [S, Schanuel and $\Sigma_1$ induction](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/schanuel-isigma1.tex) | acd258cebcf4a4400bda0e33648b5d07ade1e758849c26128e5218da2a998be9 |
| [P, Schanuel in PA](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/schanuel.tex) | bd3a30718b53e103273f59e3234aaaf2164d8ead927a45ea8d2290a91065b0d6 |
| [O, earlier odd zeta proof](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/oddzeta.tex) | 92aea5f052d06ef755d2476c663355f444a9ed86308d078d4b9264fee2138a2f |
| [M, completed Maxwell states](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/maxwell-pa.tex) | 60651181cc94369196b53f402d881974b91906363413a768c0b637663d99b9b3 |

The related [application record](../Z-record.md), [working notes](../Z-notes.md) and [feasibility study](../FEASIBILITY.md) give the earlier scope. I use the internal lemmas of S as proved there. In particular S 17653–17724 alone would leave the full word tensor uncovered. The needed statement is S 16242–16282, with S 13772–13795 and the construction in S 17790–17967 checked below. The ordinary comparison in O and the completion clarification M are background.

## 1. Truncation before specialization

Z 193–219 and 707–740 use the total length filtration on $W=D_m^{\otimes 2d}$ with a **separate** cutoff $m$ for each factor. The upper moving vector is $g^{-1}h'$ for $F^{-a}=g^{-1}W_{\le a}h'$. A test on a constant vector, or on a matrix acting on this upper vector followed by the inverse frame change, uses each end at most twice. Reversal with signs and shuffle therefore require words through $2m$ at each end. With $A=2^{2m+1}-1$, S 14658–14717 supplies a left inverse to the coefficient test through $4A^2$ in one variable. The residue proof there applies at the ordinary center $-1$ for the distinct punctures $0,1$. Taking the tensor of the left inverses gives total order at most $16dA^2<J_0$ for the $4d$ independent variables. This tests products of letter exponentials by the same shuffle identities.

Here are two checks on the extremes of the filtration.

* A vector component of multidegree $(b_i)$ can be detected by prefixing a fixed word of length $m-b_i$ in each factor. Extract its multilinear parameter coefficient at multidegree $(m,\ldots,m)$. The prefix maps are injective there and all other input multidegrees disappear. Consequently the common Laurent intersection of the moving flags is zero above $-2dm$. At the center taken first the upper lines would all agree.
* Put $h'=gx$ and consider $L(x)x^{-1}$. For a positive highest degree $j\le m-1$, choose a positive factor in a nonzero multidegree there. Commutation with the first letter forces a pure power in that factor by cancellation of initial letters. Commutation with both is impossible. Iterating $m-j$ times with fresh conjugation parameters gives a nonzero multilinear coefficient of degree $m$. No factor can have exceeded its cutoff at any intermediate stage, and the chosen multidegree remains distinct after each bracket. This contradicts loss $m-1$. Thus $L(x)=c(x)x$. The polynomial eigenvalue is constant by comparing leading degrees in the monic characteristic equation. All products contain the identity at parameter zero and span by multilinear extraction. This proves scalarity. The loss bound really matters. At loss $m$ a nonscalar left multiplication by a single letter passes, since its conjugate stays in one factor.

On straight arcs, degree $j$ in the slopes at order $j$ uses only the constant coefficient of the common input. Interpolate through $J_0$ in each slope. Removing the scalar coefficient and dividing by $s$ repeatedly gives scalarity through $p-J_0$ digits from $p$ digits of tests. The same initial coefficient argument after extracting the first power applies to a Laurent vector. This handles Z 742–819 at internal ranks too.

## 2. A finite graph and the two cuts

P 14056–14091, 14249–14299 and S 14787–14900 allow the unit, split loop, central maps and upper graph line used at Z 835–854. Every imposed relation is rational on whole slots. In particular $t=\log(1+s^2)/\log(1+s)$ occurs in a moving line, with $t=s+O(s^2)$. Its inverse substitution is obtained one coefficient at a time. The restrictions giving active shifts at unchanged reference index precede clearing a common inverse Tate power.

For $r=m-1$, a tuple in the reduction at loss $r$ has an integral lift by the least-order pivot rule. In the $m$ upper-line factors at least one upper line survives in every convolution summand at this loss. Contracting all factors by $(-t,1)$ gives $\Delta^m y_i=0$ for $0\le i\le R_0-m$, where $y_i=T(t^i w)$ and $\Delta y_i=y_{i+1}-ty_i$. Expanding the shift $t+\Delta$ on this finite list gives
\[
 y_l=\sum_{a=0}^{\min(l,r)} {l\choose a}t^{l-a}(\Delta^a y)_0.
\]
Thus $y_{R_0}$ has order at least $R_0-r=D_0+1$ for each designated remainder. The derivatives through $r$ of $t^{R_0}u_1$ have the same lower bound. Hence the Taylor relations on slots identify their outputs modulo $t^{D_0}$ with $\sum C_a\partial_t^a u$, using exactly the basis lists of Z 884–922.

At current order $a$ the computation on each tested $f$ is
\[
 \sum_{l=0}^a(-1)^{a-l}{a\choose l}t^{a-l}T(t^l f)=a!C_a f .
\]
All listed multiples have the same loss test, and the frame and inverse are integral series. The matrix test loses $J_0$ digits. Augmentation on the empty tensor forces the same scalar on all summands and the common unit. Subtract its multiple of $\partial_t^a$ on the left. Differentiating the transported flag inserts at most one letter on either side and $ds/dt$ is a unit. The remaining terms therefore keep the tests at reduced precision. No derivative lands on an unknown output coefficient. After $m$ passes $D_0-mJ_0=m+1$ digits remain. For the constant lifts only the order-zero term contributes.

The upper witness projects to $\widetilde Q$ at $j_0=m-d$. All projections at $j_0-r=1-d$ belong to its span. The final intersection at $j_0$ and addition at $-d$ now give exactly the claimed flag. The order of operations is essential. Projecting the line $(1,s)$ onto its second coordinate gives the full Laurent line, whereas projecting its reduction gives zero. Z 945–954 and 1139–1156 reduce first. Distributing the convolution through central restrictions and quotients uses a basis adapted to a flag and one subspace at a time. The simultaneous graph before reduction and the preimages of the two subgroups afterwards give precisely the two allowed stages. Duplicate occurrences in the expanded expression and include the cold image target at the start.

## 3. A common analytic frame in arbitrary dimension

I give the details behind Z 1366–1447. Apply S 14658–14696 individually to each cleared numerator and denominator, including the minors used in lifting and division. A product of transport entries and inverse entries is a row on tensor and dual systems. The substitutions in $s$ have rational connections ordinary at zero. The order cutoff $8(a'+1)^3(e'+1)$ therefore applies before changing to the flat Betti gauge. There is no zero test on arbitrary analytic constants. Z 967–1007 bounds the expanded ranks and degrees in $I$ independently of the pivot decisions.

On a disk of radius $r'=\exp(-O_I(K^\gamma))$ geometric majorants bound these functions by $M=\exp(O_I(K^\gamma))$. If $f$ has order $a$, then on the half disk
\[
 |s^{-a}f(s)-[s^a]f|\le 2M(r')^{-a}|s|/r'.
\]
The nonzero leading coefficients have reciprocal bounded by $\exp(O_I(K^\gamma))$. A common smaller radius of the same type therefore suffices for every division. The punctured disk has constant ranks. Pivot matrices at $|s|=e^{-S}$ and their inverses cost at most $\exp(O_I(S))$, as required for active common frames in S 14157–14207. Dormant replacement costs $\exp(-S+O_I(K^\gamma+\log K))\le e^{-S/2}$ in flat coordinates. S 14210–14226 permits this before the first subquotient. Full active stability in S 14228–14241 is stronger and is used only near zero.

For a regular extension take a least-order maximal minor in each nonempty step. Write its graph basis as $B_i(s)$ and its pivot-row selector as $P_i$, so $P_i B_i(s)=1$. The ratios have nonnegative order. The frame and its derivative are bounded by $\exp(O_I(K^\gamma))$ on a smaller disk. Nesting extends to zero by the vanishing inclusions in these frames. On the punctured disk horizontal differentiation lowers by at most one, using local pivot lifts for sums or quotients and constant maps for restrictions. The inclusions for the derivatives extend by continuity in the graph frames.

To obtain a single adapted frame let $D$ be the constant change into flat orthonormal gauge coordinates, including the central comparison. It and its inverse have norm at most $K^{O_I(1)}$. Take orthonormal layer vectors $u$ at zero in descending order of index. They can be chosen by ordinary orthogonalization of the image under $D$ of a rational nested basis at zero. Each initial block has smallest singular value at least the reciprocal inverse norm of the whole basis matrix, bounded below by $K^{-O_I(1)}$ by rational minors and the bound for $D^{-1}$. This controls all positive pivots. For each vector of index $i$ take the column
\[
                  E_u(s)=D B_i(s)P_iD^{-1}u.
\]
It takes value $u$ at zero. On $s=e^{-S/2}z$, $|z|\le1$, the resulting square matrix satisfies
\[
 \|E-E(0)\|+\|\partial_z E\|\le
 \epsilon=\exp(-S/2+O_I(K^\gamma+\log K)).
\]
All rank factors are included here. Thus the columns are independent and each initial collection through a layer spans its step, by dimension. This works with repeated steps and empty layers.

Use the constant Hermitian sign $J$ with sign $(-1)^i$ on the original orthonormal layer of index $i$. Every leading block of $E^*JE$ differs from its diagonal sign matrix by at most $3\epsilon<1/4$. For a new column $v$ and matrix $U$ of preceding **original** columns, subtract
\[
                 U(U^*JU)^{-1}U^*Jv .
\]
The inverse has norm at most $4/3$ and the correction to the diagonal pivot is $O(\epsilon^2)$. Normalize by the square root of the absolute pivot. Differentiating the formula, with $(A^{-1})'=-A^{-1}A'A^{-1}$ for real partial derivatives, costs $O_I(\epsilon)$ uniformly. This avoids a recurrence of inverse-norm estimates along an unbounded flag. The new matrix is signed orthonormal and tempered on the disk.

Its $(0,1)$ derivatives stay in the same step, its $(1,0)$ derivatives drop at most one. Differentiation of signed orthogonality removes all nonadjacent blocks. Opposite signs give $R\,dz+R^*\,d\bar z$ on adjacent blocks, with the lower index first in the ordered pair. Thus $W_{i,-i}$ uses exactly the increasing-first-index orientation of S 7630–7667 and 12105–12125. The integral of the sum of squared coefficients is $O_I(1)$ over the full list. Consequently the normalized signed energy is $o_I(1/K)$. For speed at most $e^{CK}$, $C\in I$, put $q'=e^{-(C+2)K}$. S 13527–13546 gives distance at most
\[
 9q'e^{CK}+\sqrt{\log(2/q')\,o_I(1/K)/\pi}=o_I(1)
\]
to the filling on the half disk.

## 4. Completion and the two disk tests

S 9034–9048 retains the kernel on low digits then quotients out high digits. Canonical restriction contracts. Enlarging an ambient presentation need not preserve caps and successive restrictions need not compose as literal maps. For a localized complex Maxwell state of rank $d'$ the defect in S 13807–13829 is $d'\log(1+|z|^2)/(Nr)$ for $z\ne0$, using $2d'$ real wires. This calculation takes place on the pad before band restriction.

For a completed Maxwell state, S 9447–9558 instead estimates the individual finite tests from above. At shift $3i$ and true cap radius $n>4i$ the comparator splits the shear into two translations. The carry probability per coordinate is at most $2^{-i}$. The first translation uses the shifted cold tail of one core, the second the hot tail of the other, always leaving the other actual capped restriction in place. The error is bounded by the entropy term plus twice each core error, uniformly in $n$. Pass to the pad at fixed $i$, then increase $i$. The two successive high and low clamps with localized Maxwell stops preserve mixing and yield localized approximations. This gives the required upper speed bound for fixed tests without asserting an unrestricted length identity on the completion. In particular Z 1487–1496 avoids the issue in [I32-6](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/verification/induction.md).

Fill boundary columns separately, including the two resolving endpoints. Meet the signed column with the first corner, use the conjugate orientation by the real label change $\operatorname{diag}(1,-1)$, and combine the projected active parts and fixed dormant parts as in S 14071–14096, 14135–14155. A filled meet maps below both factors, a filled join above them. The computed lengths are constant to the allowed error by the regular ranks. The filled lengths have the same values by harmonic averaging, giving the reverse comparisons. Use S 13548–13573 and 14300–14345 for reflection and endpoint control. This only propagates the indicated arrows and lengths. It does not move arbitrary intersections through filling or impose Maxwell identities on restricted bands.

The half disk of radius $e^{-S/2}/2$ contains $|s|\le e^{-4S/5}$. The estimate on $|s|=e^{-S}$ now compares with the sampled first subquotient. For $|s|\le e^{-C'K}$ the regular flag moves by at most $\exp(-C'K+O_I(K^\gamma+\log K))$. Taking $C'$ greater by two than the full stability exponent yields the second oscillation test in S 16273–16281. The calculations hold simultaneously on each prescribed finite family.

## 5. Range, quantifiers and output

In S 15943–15954 and 16225–16241 take $k=K=2^R$, multiplicity $N=1$, $r=\rho=r_0=R\log 2$ and $S=K^\beta$. The replica normalization $R$ of S is $K\sqrt{r_0}$, unrelated to the binary exponent of Z. The radical precision $2^q$ is separate. The cap width $T=1/2$ gives length divisor $Tr_0$ in S 13798–13803. Section 22 distances differ by the constant $T$ from unit-width signal distances.

The following checks on Z 1158–1364 and 1498–1544 are needed even with the disk estimates.

* The triangular comparison and inverse only increase length. Scaling length $j$ by $K^{-j}$ preserves their bounds. The central graded quotient and a rational graded splitting control the induced norm in both directions by taking least-norm lifts. A real output admits the real part of a complex Betti lift. At central restriction one may begin with $\widetilde Q$ in the active lifts and use homogeneous lifts in the reference flag. Rational bases, twists and the scalar target are fixed before choosing the band. S 14243–14298, 14452–14482 allow radius $2+12P'$ enlarged by $b+2$ for each gauge change of exponent bound $b$. Include the powers of the common-frame calculation of S 14190–14199.
* The number of grades is in $I$ since $w\ge\tau_0 R/2$. The two fixed arithmetic stages include all row-grade pairs. Expanding a tree of arities and length at most $v\in I$ costs at most $(v+1)^{v+2}$ occurrences. Thus the actual groups, including anchors, have $O_I(1)$ generators and total log order $O_I(r_0)$. Smith losses sum on a chain, allowing $q=O_I(r_0)$. By S 15291–15367 each analytic cover of truncation $n$ has binary log degree at most $q(2^{n+1}-2)$. The larger cover for simultaneous central markings occurs only in fixed offsets, independent of blocks and replicas. For $z_0=1+c_0s^b$ on the sampled circle, the pole $(a-z_0)/(1-z_0)$ for $a=0,-1$ and its difference from one have magnitude comparable to $e^{bS}$ within factors in $I$. Fixed excursions have at least 32 step units of clearance. These are the separate motion and offset checks for S 15956–15989.
* Retain all prolongations of each prescribed action over $E$. Given the mass bound in Z 591–603, the distinct-call budget $O_I((1+r_0)^2)$ fits $\delta K^{1-8\lambda}$. With $\alpha'=1-6\lambda$ and $\gamma=1-4\lambda$ the minima of $\beta-\gamma$, $1-\beta$, $2\beta-1-\alpha'$ are $9\lambda/4$, $5\lambda/4$, $5\lambda/2$ respectively. The interval has width $\lambda/2$. These satisfy S 16255–16269 strictly.
* Prescribe the arithmetic maps and label identifications before sampling. Include the regular fields for every trial in the joint list of S 12284–12310, 14577–14645. Finite tests and nets at the chosen embedding admit a common subsequent replica threshold by S 12653–12673 and the count selection in S 17284–17526. No error is summed over trial midpoints. The finite masks use S 237–250, and the outer estimates use S 453–536. Taking sums over the expanded occurrences uses the uniform bound first and closure of $I$, with no induction on an external cut predicate.

At each evaluation one grid supplies every copy of the source before subdivision. Physical length $d+\alpha$ and additional twist $M_0$ give common shift $d+M_0$ in both indices and gauge exponent, cancelling in the size formula. Keep this character in $p_l A_\sigma=u^{d+M_0}\rho(g_\sigma)p_l$ on both copies. The scalar target has the same character, so $e_*\rho(g_i)=e_i$ identifies the specified images on every grade. The actual reduced lattice coordinate map $p_l$ can have kernel.

Finally $h(F)=m$, $h(G)=-D_*$ and the scaled covolume is $K^{-D_*}I_0$. The source size is consequently $2B_0q_*+2\eta_0(m+D_*)-2\log I_0/r_0+o_I(1)$. A post-selection perturbation of size $e^{-K^2/2}$ meets full stability. It leaves every arithmetic instruction fixed. With positive active step killed, $e_*$ maps to the scalar at indices $(0,16d)$ with norm at most $\sqrt{d+1}K^{-15d}$. S 14400–14450 bounds each source grade by the sum of its row images plus joint kernel cost. At each destination the sum of the grade images is bounded **above** by the full image size. The joint determinant uses the actual lattice matrix on each copy, giving the charge in Z 1608–1620 even for a shorter final grade. The remaining inequality $2\lambda m\le64dq_*+o_I(1)$ is impossible.

This check requires no change to the conclusion or indices of Z. The common-frame construction in §3 supplies details of the short signed elimination step at Z 1424–1432. The radical transport, the proof of the packet mass bound, and the original internal metric theorems are inputs to this application check. No separate computation or further assumption about completion is needed.
