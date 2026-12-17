# The powered carrier in the Smith–Toda argument

**Local mathematical check · 17 December 2026.** This note supplements the [Smith–Toda paper](../../releases/v1.0.0/308.pdf), [§10.1, equations (39)–(41)](../../releases/v1.0.0/308.tex#L2941-L2986). It concerns the representatives before the two-layer quotient.

## ST-L1. Scope and disposition

The version of *Smith–Toda complexes at large primes and Peano arithmetic* used for this comparison has SHA-256 `b6ef009bccd5e7da84e1a9ffca5b54fad82ac40819d205854f084af547223b47`. The [assembly record](../integration.md) identifies that version. The [public TeX](../../releases/v1.0.0/308.tex) has updated links and SHA-256 `334d823f1557a429c545b9a7420d974d292e21caaaf4f74c4c2e4af135881d08`. The [local audit of the unsuspended leg](../../research/308-audit-unsuspended-lens-comparison-2026-12-17.md) names an earlier draft, Git blob `c0ca4da76dca70938364e7f639230da3c9bbedcb`. The issue is whether (41) compares the two actual powers over the same lens before Euler inversion. Equality in a localized ring or an agreement of abstract sphere dimensions would leave a genuine gap.

The following comparison uses the signed-word and positive free test lemmas of the current paper. It resolves that local issue. The specific supplemental notes leave some inputs outside their individual scope. I found no missing required premise in the assembled proof on those grounds. The conclusion of this check concerns the comparison and its uses. It does not independently reconstruct all of the underlying stable calculus or the variable-height proof.

## ST-L2. One ordinary source and its power

Fix $j\le a<n$, put $d=m_j=p^j-1$, $H=C_p$, and work first over $Y=S(4V)$ at join stage zero. Write $P=\mathbb F_p$ for the letter set. The common positive representative of §10.1 is
$$
f:F_1 K^{\wedge(d+1)}\longrightarrow M_p.
$$
Distinguish one $K$ in every letter, using the same order in each letter. Put
$$
R=F_P(K^{\wedge P}),\quad W=N(S^{w_j})=K^{\wedge(P\times[d])},
\qquad O=O_{s_j}.
$$
The order of factors is old slot first and letter second. $O$ is the ordinary signed word of weight $w_{j+1}-w_1$ and complex degree $pd$. Opposite words are denoted by bars. In particular $\bar W=F_{P\times[d]}S^0$. For $j=0$ both $W$ and $O$ can be empty, while $R$ is still present.

By the free smash formula in §6.3 the raw powered vertex on $RW$ is
$$
F(r,w)=\prod_{\alpha\in P} f(r_\alpha,w_\alpha),
$$
where the product denotes multiplication on the disjoint supports. The same vertex, constant in $Y$, is the uncorrected power in §10.1. For this coefficient the diagonal of the space carrying the original class is the diagonal of a point. The formula retains every coordinate of $r$. An extra ordinary stabilization before powering inserts the whole augmentation $\lambda_P$ on a new copy of $R$. Its interchange with the old one follows by pulling back along the double augmentation with a spare positive support, as in §6.3. An ordinary path uses a single interval in all letters. The map $F_P(\Delta_K)$ of (13) is absent.

## ST-L3. Compare the two endpoints on one word

Use the actual evaluations $\lambda_W$ of $W\bar W$ and $\lambda_O$ of $O\bar O$, including the opposite letters of $O$. For $\lambda_W$ this is the full augmentation on $P\times[d]$. Represent the twist in $\theta_{s_j}$ by $u$ on $W\bar O$ and its inverse by $v$ on $\bar W O$, over the same $Y$. Their twists are $dA$ and $-dA$ for $A=V_{\mathbb C}-\mathbb C^{p-1}$. With $u$ prescribed, multiplication by $u$ at the opposite twist is an isomorphism by the finite free-cell argument of §10.1. Choose $v$ as the preimage of the unit there. On the unreduced pair the unit is represented by $\lambda_W\lambda_O$. If the power uses another normalized $v$, its ratio with this choice is an ordinary unit of point value one. This is exactly the latitude in (41).

Retain one additional positive ordinary support wherever necessary and suppress its common evaluation. Use the word
$$
 R\,W_0\,\bar W\,O\,W_1\,\bar O .
$$
Here $W_0,W_1$ are two copies of $W$. The temporary ordinary factors $O,\bar O$ are compared as spheres on the free test and disappear before entering the $I$-graded algebra. On this word, pullback of the corrected power followed by the twist of (39) is represented by
$$
 F(r,w_0)\,v(\bar w,o)\,u(w_1,\bar o).
$$
Indeed multiplying by $v$ first permits cancellation of $W_0\bar W$ to give the ordinary input on $RO$. Pullback restores that product up to its comparison path. Multiplying by $u$ next permits cancellation of $O\bar O$. All products duplicate the same free parameter and the same point of $Y$. The inverse relation now gives
$$
 F(r,w_0)\,\lambda_W(w_1,\bar w)\,\lambda_O(o,\bar o).
$$
Pullback of the raw power keeping $W_1$ instead gives
$$
 F(r,w_1)\,\lambda_W(w_0,\bar w)\,\lambda_O(o,\bar o).
$$
Interchange $W_0,W_1$ by the complex rotation on their anti-diagonal in §4.3. It commutes with the permutation of letters and leaves the distinguished $R$ and the other factors untouched. This gives equality of the two pulled-back classes. Equivalently one may keep $W_0$ in the last expression and use the signed-word matching with $W_1$ paired off. The positive test comparison reflects equality on adjoining whole pairs. In particular this calculation compares maps on the powered source itself. At $s_j$ the Euler coordinate $m$ of the index triple in (11) is zero. If the geometric splitting uses the roof of §6.2, retain it on both sides and pull the same comparison back along it. No restriction of an evaluated pair to the apex is called for at this index.

## ST-L4. Restriction, uniformity and the quotient

On restriction to $H$ use the finite graph of the vertex labels $Y\to EG$ in §7.3. The graph prism is over $Y$ and respects the diagonals. Thus the products above can be calculated there in a common positive local target. The stable inverse relations and the endpoint rotation give equality on this finite test. With positive support the space of maps computes components, so finite search for a path terminates. Invariance of the Thom choice uses its naturality under **all** multipliers at a given prime. The transfer and inversion argument of §7.3 reflects equality of the original $G$ classes at the same stage. It supplies the free-resolution comparison on program classes. No choice of unrelated homotopies on successively larger skeleta is involved.

There are a fixed number of formal word factors. The $p d$ slots of $W$ belong to a single permuted color, and the local adjoints for an entire augmentation are applied at the individual prime. Restricting the comparison to $J_2\subset J_4$ restricts the same path. In (19) the unsuspended summand maps by $\iota$. Only the suspended summand needs the Euler null with $\operatorname{res} n_2=n_1\iota(c)$. Consequently the equality just proved passes through (19) and the inclusion of (37) without any new assertion about homotopies of the older $e'_j$. The zero-section restriction in (12) is required separately in (40) and in the projective-line calculation of §10.2.

## ST-L5. Other checks and the release claim

The older findings ST-F13–17 in [the first review](../308.md) are addressed by ST-R2–4 in [the second review](../308-recheck.md), the signed, cubical and detector reviews, and IA-A1–6 in [the assembly record](../integration.md). The later ST-32a–g entries distinguish their partial checks from the earlier arguments. For (29) the operative assertion is the all-weight comparison at negative residual orders in §8.2 and the module comparison of Appendix E, with the old comparison path retained in (24). Fixed-weight (23) alone would be inadequate. For (36) one uses the actual vertex of §8.2 and injectivity on the outgoing ray in the universal cube before evaluation. The first-layer injection (44) recovers only the reduction. The normalized ratios above act trivially on the square-zero kernel by (40) and (42).

These are the premises singled out by the six supplemental notes on the finite lens graph, paired corrections, the unsuspended leg, moving-weight vanishing, same-vertex descent and normalized units. They give reasons for further scrutiny without exhibiting a failed implication of ST-C1. The [review guide](smith-toda.md) identifies the checks for (1)–(2) to which this comparison is supplementary. The scope excludes an effective numerical prime cutoff and a TREE estimate. This is an informal mathematical assessment. No independent peer review or formal PA derivation is inferred.
