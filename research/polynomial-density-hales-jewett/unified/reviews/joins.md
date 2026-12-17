# Interfaces in the proof of polynomial density Hales–Jewett

## Scope

The section numbers refer to *Polynomial density Hales–Jewett in Peano arithmetic*, release source v1.39.0, SHA-256 `ce9cc2082dffb7a034c74e933d93c8f9595bad3813d3f8afef6b1f70f2c8e61c`. The version of the assembly program used for comparison has SHA-256 `1ce15aa4f6933a47a2297ed22666de8f05e1df5f74cf4edffdc5ac4fb698dfbf`. Line numbers below refer to that TeX source. The mathematical questions are whether the ordered string argument proves the arity increase in §4, whether the Gaussian and finite-field arguments in §§32–35 apply at arbitrary height, and which binary result is used in §§86–90. The checks concern the interfaces between the proofs. They do not give a new verification of each internal spectral estimate in Appendix H, or an independent bound on the description sizes in §88.

The ordered string argument needs no hypothesis about a binary alphabet on the old chart. The Gaussian argument needs the arbitrary-height covariance lemma, and the count argument needs the complete incidence law before taking sums. The assembled proofs make these distinctions. The general density theorem has no dependency on the binary dimension bound.

### Issues identified in the source above

1. In Appendix H.11 at lines 41976 and 41980 the two references to (J) must point to the equation with label `sq:eqJ` in H.9, line 41621. The change of equation numbering stops before H.11. The displayed matrix in H.9 and the reference in §89 already agree. The same correction applies to the transformation of the later part of the binary source in the assembly program.
2. At lines 14219–14225 require $\dim(S_C/\Gamma_C)=l$ for each binary sign class. One can use up to $l$ of the additional labels at a single slot. The bound $q^{R-l}$ in the next display uses precisely this dimension. The actual choice at lines 14274–14282 has this property. The upper bound $\dim S_C\le B+l$ alone would not imply it.
3. A useful addition after Lemma 4.3 is the finite schedule argument below. It restores the arithmetic detail of the earlier string proof without strengthening the stationarity assumption. In Appendix C, line 38910, the surjection $b:L\to\{0,1\}$ can be described as an example in degree two. The theorem there and its applications use arbitrary hierarchies.
4. The passage from the binary proof to a rank estimate presupposes bounds on the descriptions of the local rules and on the information specifying their programs. This is independent of the identity of the binary proof used. The scope of §88 and a sufficient restriction are discussed in the separate note *Binary squares and the finite rank argument*.

### Status in the revised source

The revised TeX source `dd24b8c6fcc65e30560ac45617561abc69cd59161cc23e9a9d916e6a3a44f112` resolves the three interface issues. Both occurrences in H.11 now point to the matrix in H.9. The quotient dimension is explicit before the local protection estimate in §33. The numerical schedule appears at the end of §4, and Appendix C presents the binary specialization as an example. The revision also imposes a fixed-description convention in §88 and supplies a separate inventory in §89. The rank estimates below are understood with this restriction. Further line references retain the numbering of the first source.

## The ordered string argument

### From a failed list to a stationary array

The proof begins with an extreme member $\mu$ of $\mathcal K_q$ chosen from the numerical list of §1. The prefix extension lemma in §1 gives an extreme extension at $q+N$ projecting to $\mu$ at **every** $q$-slice. Taking all these slices at once gives a liftable chart of law $\tau$ with index set $W_N$. The approximating canonical laws used to append marker segments need not project exactly. Only the original $\tau$ must have the exact marginals.

For a first failed list of length $m$ the successful preceding assertion tests every proper sublist and each singleton. With the accuracy $h$ of line 1994, a fixed marker $i$ costs at most $(n-i+1)h$ up to the product of preceding laws and at most $ih$ per factor in passing to the given old word. The sum is below $\epsilon_0$ for every preceding list. To force failure on the new list it is essential that the full template here still be an activation. A cell touching another segment is fixed, even when it also touches several active blocks. Pure active cells use precisely the surviving ancestor and offsets, and crossings with the first $q$ positions have value zero. This verifies the activation in the rooted setting.

For the sampling in Lemma 4.2, condition on the retained list $U$. A test of modulus at most one on the restricted law is a function of the independent exterior letters. For any disjoint list of further $s$-sets, its centered projections onto the separate letter sets are orthogonal. On any one such set, a particular prescription has probability $m^{-s}$, so the sum of the squared errors at the prescribed values is at most $m^s$. Averaging the disjoint lists proves the displayed bound. For a fixed finite pool one sums these errors over the finitely many requests including every exterior prescription **before** applying the ordinary finite subset Ramsey theorem to the means. The resulting distribution of the restricted law is invariant under increasing placements with common exteriors. Permuting two markers is not used.

### Attached observations and the maximization in Lemma 4.3

Here $m\ge3$ has two distinct uses. Any two letters form a proper list, so the marginal law of the earlier array is the same at each letter. Later, the pair $\{0,1\}$ is still a proper list during doubling. With the former fact, successive elimination of the last varying marker proves the product law on each proper grid. Expanding the centered product in §4 gives
$$
d_{a,w,x,b}=\Pr_\eta\{(X_{w,x[b=j]})_j=a\}-\prod_j\mu(\{a_j\}).
$$
The sum of the squares is at least $c=\epsilon_0^2/|\mathcal H|$ by Cauchy–Schwarz. Joint stationarity makes the off-diagonal inner products in the averages defining $L_{w,x}$ constant. Coincident indices contribute at most the stated $4|\mathcal H|^2(1/s+1/s')$ to the squared difference. Thus one may change the lists used in a finite comparison. To establish stationarity of the augmented law, use the same auxiliary indices before the varying markers in every replica of the test. The coefficients $d$ are fixed given $\eta$, and independence of the earlier arrays gives the product identities given $\eta$ at every finite stage. Bounded convergence in $L^1$ gives the asserted identities for $\eta^+$. Its old marginal recovers $\eta$.

The maximization at lines 2177–2200 is over the joint law of the two laws. The prescribed first marginal, the conditional barycenter identities tested by monomials, and equality of the proper-grid marginals are closed conditions. The sum of squared conditional moments is a continuous test with a given summable tail. The replacement at the end of a chosen sort preserves the first marginal and the barycenter by conditioning. Its proper-grid assertion is the part requiring the competitor argument. Every surviving copy of the centered target has a different assignment on the new marked positions. All these assignments lie in the original proper list there, while the varying letters elsewhere lie in the original proper grid of the target. Their integral vanishes conditionally on both laws. This applies also to a product of tests involving many old words, since one observation carries their entire array.

For the arithmetic schedule suppose the modulus of the current integral exceeds a positive rational $\rho$, and $C\ge1$ bounds the common factor and each moving product. With $s$ placements Cauchy–Schwarz gives a second moment greater than $\rho^2/C^2$, and the diagonal contribution is at most $C^2/s$. Taking $s>C^4/\rho^2$ suffices to find a nonzero off-diagonal pairing. All products, conjugations and centerings use the same input laws. After $i$ competitors there are $2^i$ marked positions, each doubled once in the next step. This is induction on a numerical history. Lemma B.1 on compact families supplies the maximizers for all finite numbers of sorts in a single table. The comparison conditions once at a specified sort and never requires a succession of conditional laws indexed by the sorts.

Strict gain in any positively weighted moment would contradict maximality. Equality of the squared projections therefore gives the independence at placements using one position of the tested sort. The single maximizer tests all sorts, so restriction to one marker per sort followed by Ramsey extraction preserves the proper-column product identities on every finite list. Exhaustion gives entire columns.

### The bound given the incoming environment

Let $\xi_P$ be the restriction with all inserted positions at default. Insert $s$ positions, average $\sum_a d_{a,w,x,v}a_{a,w}$ over them and project to $\xi_P$. Each summand has the same projected mean. Inside this projection one can replace $a_{a,w}$ by the actual product of the centered tests. Indeed $\eta$ is recovered from the first law, and conditional on the whole pair the sampling law is $\Xi$. The barycenter assertion restores the original joint law of $\eta$ and the augmented sample. The average converges in $L^2$ to the attached observation at the default address. Its conditional mean given the full pair is at least $c$, by agreement at that address. Here one needs agreement of the law of the attached observation, without any assertion that the observation is deterministic. Contraction of the projection gives
$$
c\le \mathbb E\left[\sum_a d_{a,w,x,v}a_{a,w}\mid\xi_P\right]
\le |\mathcal H|\left(\delta+\Pr\{\max_a|a_{a,w}|\ge\delta\mid\xi_P\}\right).
$$
This proves the required incidence bound for $\delta=c/(2|\mathcal H|)$, independently of $N$.

### Return from the bundled law to words

The reusable hypotheses at lines 2420–2446 and 3624–3637 are singleton stationarity, the conditional sampling rule at restrictions, and independence of any proper set of entire columns. In particular the use of the line and incident-extension results on the new bundled law in §12 does not require a new maximization. The probe conditioning and column independence follow from the restriction lemma in §11. The ordinary order $P^-+v+Q$ still has reservoirs at the cut, and all the other positions form a countable response. Their labels are kept fixed in the transport of ordinary positions. The incoming restriction of the new law is measurable in the probe data restricted to $v=1$. Given $\xi_P$, the environment of $v$ and that of the further insertion are independent by the disjoint-block lemma of §5. The added observations at $v=1$ are sampled from the second restricted law. Projection therefore preserves the lower bound $\delta$ for each word. The survival argument retains $\tau$ at the old address.

For the trial amplification each successful projection has size $|c_0|^{1/(m-2)}$. It suffices that the conditional probability of a detecting trial be positive on the selection event. The squared error of the average after $s$ trials is at most $1/s$, and projecting to the full probe data gives the positive conditional mean there in the limit. No common positive probability bound over the incoming states is needed. For the diagonal expansion, $\sum_s t_s^{2/m}\le1$ gives a term at least $\gamma=\delta^{m/(m-2)}$ and hence a pairing at least
$$
\beta=\gamma^{1+1/(m-2)}
=\delta^{m(m-1)/(m-2)^2}\ge\delta^6.
$$
Bessel's bound leaves at most $\beta^{-2}$ candidate lines per test. Thus some line at that word is marked with probability at least $\delta\beta^2/|\mathcal H|$. The monomial property is asserted only on sets of lines marked together with positive probability, exactly as required by the positive coupling in §13.

The coupling uses all constant relations in the exponent box $[-2,2]^b$ to realize the needed character tests in a finite group. The larger box is needed because multiplying a Fourier term by $\chi_i$ tests $m-e_i$. The mean-zero hypothesis itself is used only on the smaller box $[-1,1]^b$. The retained coefficient has modulus at least $\delta\beta^3/(2|\mathcal H|)$, yielding the choice of $\kappa$ at line 6104. The common list of evaluations in Lemma 13.2 uses a bound independent of the group. Parseval controls all the indicated tests after the translations, then one common $t$ suffices on the first homogeneous restriction by the summed error bound. A further restriction makes the character values at $t$ agree to the prescribed tolerance. The two normalized tilts preserve the support of the liftable chart. Rounding on that finite space, then taking uniform marginal limits, produces two members of $\mathcal K_q$ with midpoint $\mu$ and separation at least $\kappa/2$ on one fixed test. This is the desired contradiction to extremality.

## Gaussian and finite-field alignment

### Why the covariance argument works at arbitrary height

First use the finest alphabet $\mathcal A=\widetilde L_1$ in every arity. The ancestor map on exteriors is surjective and commutes with composition of plain maps. Equality of observations within each fiber is a closed hereditary condition. This identifies the attainable one-word laws without dropping the older legality conditions.

In the preparation of Lemma 32.1 a failed test at stage $k$ adds at most $k$ directions and increases the sum of the first $k$ squared projection norms by more than $k^{-2}$. The sum is at most $k$. Thus $k^4$ new coordinates suffice, padding independently and excluding the padding from the search. For a local orthonormal list the Gaussian regression used in the limit is $Bz+T'$ with residual covariance $C-BB^*$. It is continuous in the covariances in the sense of Appendix F even at singular matrices. No rank stability of the full joint covariance is necessary.

At fixed final size $m$, in the array of $m$ successive columns of $n$ rows, the physical cell $D$ reads
$$
a_{\operatorname{pr}_{\rm row}D}(\operatorname{pr}_{\rm col}D),
\qquad a\in W_n(W_m).
$$
Here $W_n(W_m)$ denotes the row words with alphabet $W_m$ in every arity. Both projections have size at most $d$. A row block lifts separately in every column, and any cell meeting an unused row gets a common fixed letter. Projection to column support commutes with this lift even if one column or one row is met more than once. A constant row letter has the same covariance as the corresponding $m$-word by the column restriction. This is the canonical positive kernel with identity diagonal required by Lemma 17.1. It explains the need for the intervening arbitrary-height paragraph at lines 13421–13439.

For the resulting $C_{ab}=\sum_j(M_j)_{ab}E_j$, the coefficients $E_j$ are positive with sum $I$. Separate triangular Gram factorizations suffice, with no simultaneous diagonalization. The domination $M_j\ge c_j\mathbf J$, $c_j>0$, keeps the nullspace unchanged under $(1-t)M_j+t\mathbf J$ for $0<t<1$. A finite change of independent Gaussian blocks is therefore absolutely continuous. Keeping the old kernel of the other data given all lists preserves legality, the independent $Y$ law and the local triple laws by the conditional identity in §32. Exhaust the blocks and take $t$ to one. The new lists coincide by zero mean-square differences. Disintegration in each dimension at their common value uses the same local kernel and yields an attainable response law almost surely. Its barycenter is the given extreme law, proving the required conclusion.

### Frame changes, quotients and parity

The sign and count comparison of §33 requires finite scalar alternatives at each fixed $r$, as well as uniform maps and forms conditional on those data. The Fourier protection step would not follow from a mere bound on the number of arbitrary real scalars. At the sign application in §62 the phases take finitely many values at fixed $r$. The count models have only the indicated nullity and type data. In binary sign type the support may be empty, so one uses the observable density on the nonempty supports. A uniform map on an $l$-dimensional quotient to $K^r$ fails to be onto with probability at most $(q^r-1)q^{-l}$ by a union bound on the nonzero dual vectors. With $r\le R$ this gives the loss $q^{R-l}$. This explains the dimension qualification above. Transverse principal lists then have the same law for all classes of one role. Only finitely many protected character coefficients enter by Parseval.

The common map identifying bases in §33 uses the signed identity of Lemma 2.3 applied to relations on a homogeneous chart. Extending an additive character from the quotient image into the target is finite linear algebra over the prime field. Hence a multiplier pushed to one there gives the point mass at zero on the quotient. The role-separation part of Lemma 33.2 uses only canonical equivalences and that signed identity. Its use at line 15063 before constructing field laws is therefore legitimate. The later integration of foreign classes does require independence, supplied there by the repeated-row argument and the independent field blocks.

For the transform convention
$$
Z_i(u)=\sum_v k_{ij}(v)Z_j(u-v),\qquad
m_{ij}(\chi)=\sum_v k_{ij}(v)\chi(v),
$$
the field of a matrix $A$ satisfies
$$
q^{-n}\sum_{d,e}\psi(-d^*x+z^*e)Z_A(d,e)=\psi(z^*Ax).
$$
Thus the shifts $A+D_i$ use the difference $D_i-D_j$. The Lagrangian recipe later uses shifts $-D_i$. In the rectangular recipe the $i$-indicator is the $j$-indicator with $e$ replaced by $e+(T_i-T_j)x$, so the multiplier has exponent $-z^*(T_i-T_j)x$. Both conventions give $m_{ij}m_{jh}=m_{ih}$. The rectangular change uses the original slack labels before application of $B$. It requires no global injectivity of $B$. Injectivity on any fixed finite-dimensional span used in the marginal comparison holds with probability tending to one as the output dimension grows.

In §§34–35 the rectangular defect is target dimension minus source dimension. The linked parameters $0,1,1/2$ correspond to symmetric, alternating and Hermitian matrices. Alternating matrices have zero diagonal even in characteristic two. In the split quadratic case,
$$
j+\dim\pi L\equiv n,\qquad
\dim(S\cap L)\equiv m+\dim\pi S+\dim\pi L\pmod 2.
$$
The power exponent of the sum over $S$ therefore has parity $n+m+\dim\pi S$. The paired axis changes retain the possible parity change for the whole class. The passage from moments to laws in Lemma 35.2 records $K_0$ and the horizontal Lagrangian sum in the full incidence list before applying the joint determinacy lemma of Appendix G. Applying moment uniqueness directly to arbitrary sums of linked incidences would be unjustified.

### Which bounds are uniform

On each fixed list, separate the bounded-rank classes by expanding mixed moments in the common primitive matrix. A linear dependence across classes costs at most $q^{-\operatorname{rank}(D_a-D_b)}$ after the other pivots are fixed. In linked type every nonzero frequency on a cross compatibility equation contributes a mixed polar block of diverging prime-field rank. The surviving zero frequencies multiply the probability by $q^{-\sum_{a<b}k_a k_b}$, precisely the correction to the linked exponent $a_\eta(\sum_a k_a)$. Thus the limiting independence concerns the count blocks. It gives no independence from the responses.

A graph count in case (c) can be replaced on each fixed list by a kernel count in case (b). With $k$ independent input-output pivots, both models give the same probability $q^{-k\dim V}$ when the projections are independent. For each nonzero dependence among the projections, fixing all other choices bounds the exceptional fraction by the reciprocal of the size of a growing projected space. The number of pivot choices is at most $q^{k\dim V+O(1)}$. Rectangular moment determinacy and tightness on the discrete count ranges give the required total variation approximation. Intersecting with bounded-codimension prime-linear restrictions and then taking the field-linear core costs bounded codimension because the list of fields is fixed. This preserves divergence of the projected dimensions.

Only after obtaining the independent class models does §35 require a single bound on the number of principal evaluations per word. Finite distances are stabilized exactly on each successive fixed chart. In common bases the pivot sets of nested spaces are nested, so Hamming distances are bounded by the sum of the two codimensions over the intersection. The Hamming kernel $s^D$ is positive for $0<s<1$ by the two-point Gram construction. The distance lemma in §32 now gives a common bound. A linked Lagrangian has exactly one leading axis in each reverse-paired pair. The complement of the reference axes gives the required bounded vertical intersections. The rectangular case adjusts the horizontal size by boundedly many axes. The transition supports require bounds only for each fixed pair pattern. The second extraction keeps the supports and their linear relations at that scale. Conditioning on the old counts when coupling a replacement preserves the full response law throughout.

The uses of Theorem 35.3 are case (b) in §42, case (c) with the finite prime-field changes and prefactors in §73, and case (a) in §74. Section 75 takes the conditional coupling on a fixed record and uses only the deterministic geometry description of its count marginal. Uniform bounds are on the selected individual slots. The probability of selecting a suitable record need not be bounded below independently of chart size. The extra bounded-rank perturbation case of the earlier four-fillings criterion is not used in these applications.

## What Appendix H supplies

The general arity, alignment and count arguments above do not invoke the binary result. The quantitative application in §89 requires the particular proof of existence of $n$ with $P(u,n)$ for the symmetric model, loops included, and $M=K_0=1$. The difference is the ordinary integer matrix $\mathbf 1_I\mathbf 1_I^{\mathsf T}$, with the same exterior in the two words. Starting from $\forall n\,\neg P(u,n)$ for $u\ge1$ provides symmetric avoiding families in every size. Thus the preliminary reduction from the ordered model in H.13 can be omitted. The zero parameter is handled separately.

The probability section in the binary source, lines 1491–1801, and that of the string source, lines 191–501, coincide. The common text is Appendix A and is referenced in H.10. The group energy lemma labeled `ar:bsg` is the finite bounded-exponent statement with $\theta s^3$ additive quadruples and constants depending only on $\theta,e$. It is used in the Weyl and atomic arguments. Its proof involves only finite group counts and requires no higher-degree density assertion.

For the sampler, the transition from H.9 to H.11 replaces three blocks of size $r!$ by arbitrary finite lists of sizes $r!\ell_i$. The identity for the phase exponent becomes $\sum_j p_jD_{ij}-D_{ii}$ with $p_j=r!\ell_j$, so the divisibility requirement still holds. The order of limits fixes the lengths before passing to the matrix limits. For the extremal step the finite maximum of $J_N$ is bounded below by $(D-1)\delta_0^2$, and a maximizing indicator has density at least $\delta_0^2$. Thus $D=u^4+1$ gives $\delta/\sqrt D<\delta^2$ for the limiting maximizing density. At the final contradiction the separation parameter in (B6) is chosen first, then its window, then the permitted balance tolerance at that window. The lower pairing in (C1) must be independent of both window and tolerance.

The arithmetic accounting in §89 reuses only the numerical existence of successful finite searches for the sampler and the edit rule. Incorporating either auxiliary limit law in the final system would require a different accounting. With the stipulated charges the three rows cost $240,464,368$ levels, hence $496$ with the final reserve. These numerical additions rely on a valid local-description bound in §88. Quantifier rank of the terminal assertion alone cannot give the dimension estimate.

Lastly the cutoff is used in the stronger form $n<a_2$ at $u=2p$, where $p=\lceil1/\delta\rceil$. For $h=M\lceil K_0/M\rceil$ and $L=hn$ the retained inequalities give
$$
L(4p^2 2^{L^2}+1)<a_4\le N_0.
$$
For each logical word the normalized prescription indicators on $\lfloor N/L\rfloor$ disjoint lists have mean one and second moment at most $2^{L^2}$ in either cube. Cauchy–Schwarz gives loss less than $1/(2p)$. Because the exterior distribution is identical for every logical word, averaging fixes one list and one exterior with logical density at least $1/(2p)$. The symmetric pair lifts to a union of full parts, of size between $h$ and $L$ and divisible by $M$. The two orientations and all loops are changed on the same principal square.
