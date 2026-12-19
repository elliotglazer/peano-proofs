# One prime for the four-site test in the proof of Fermat's Last Theorem

Independent application check, 19 December 2026. This note concerns F-A02–04 and their uses in §5 of the [manuscript](../flt.tex). The claim checked is that the rational price supplied by E gives the four-site obstruction at **one** sufficiently large prime with accumulated error at most $(4m+3)\epsilon$. The argument below gives explicit choices for the precision and format bounds. No change of theorem or mathematical repair is required in the inspected text.

## P0. Versions and boundaries

Hashes are SHA-256 for UTF-8 text with LF. The release inputs of E and A below are from revision 6edd00c8bd8b5f804e899241593ad09293353378.

| Text | SHA-256 | Scope of the check |
|---|---|---|
| [F](../F.tex) | 7869596fc3f80f80b488067f0109975605633a54a72f1da7e7b643ab97ea51f7 | Lines 48–421, 424–442, 498–547, 780–875, 1084–1182 and 1184–1478. The last range contains all four-site calculations. |
| [Wrapper](../flt.tex) | d69446654f1879d80b3c1335346572bcfeeecacc0592678a5d8127784165b0ca | Scope in the abstract |
| [E, The extended Riemann hypothesis and Σ₁ induction, v1.28.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex) | 46ad9d4c40c49d5598a8083ad6f35f59177f28e33a7fcd6bec30dbf8ac2f0e0d | Finite comparisons, motion on the plane, norms and §12, especially the quantifiers, laws and normalization of Theorem 12.1 |
| [A, An explicit abc inequality in Peano arithmetic with four exponentiations, v1.28.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex) | 400e234a3984c40bd892b814810b85e19398d6308820e008369d948603ea906e | §§7–8, especially the separate horizontal and vertical cuts and deletion of the tested position |
| [Earlier E comparison review](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/isigma1-review/erh/05-adelic.md) | b98f18b919b0d2bc6f3c765cfceca4b52bec5939cdc0df3867f92e7caa409fd4 | AD-A to AD-C as context for E |
| [Application record](../F-record.md) | 8f0d701c8e7f2344fc17fd80971b1345d6c12b3ad7935a00ffde16d69bbb8fdb | F-A01–04 and subsequent consumers |
| [Working notes](../F-notes.md) | c61a35b1f7b2b0624dfc9f082b9bf150add11e1f610823cd6cb0b4ece399d40f | F-N2–3, prime and lift errors |
| [Feasibility study](../FEASIBILITY.md) | 9eed3231f016fe2672c3dd9acd89d714cf5ab53099f462ca2efc0c6f24c08349 | Earlier objection about errors growing with packet dimensions |

The inputs to this check are the internal comparison proof of E and the statements of F's decoder and transport estimates. I checked the use of each hypothesis at its consumer. This note does not independently rederive the existence of the geometric plane in E §§6–11, the entire polarization and interpolation arguments of F §§3–4, the construction of violating integer data in §§6–7 or the final passage to first-order arithmetic. Neither the conclusion of ERH nor any other assertion about zeta functions is used by this comparison.

## P1. Exactly which comparison is needed

Work in $\mathcal T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters. [E, Theorem 12.1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L8993-L9031) first fixes one geometric price $\mathcal H$. For a specified nonzero rational tensor $\mathcal B$, a rational charge $\theta>0$ and a finite set $S$ containing every denominator prime of $\mathcal B$, the local prices supplied for this demand satisfy

$$
P_v(Z)\le\mathcal H(Z)+\theta\log F_v(Z)\quad(v\in S,\ Z\ne0),\qquad
\sum_{v\in S}(\mathcal H(\mathcal B)-P_v(\mathcal B))\le\theta\log F_\infty(\mathcal B).
$$

All weights equal one over $\mathbb Q$. The finite norm is the entry maximum. At infinity the norm is Euclidean on the full entry list, as in [E, lines 6016–6023](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L6016-L6023). The second inequality holds at $\mathcal B$ alone. The first holds at every rational $Z$ with those same local prices. This suffices for all powers, projections and integral lifts used below.

I checked the following points in the [construction at the end of E §12](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L9548-L9681).

1. The preliminary sum inequality with parameter $W+1$ is strengthened before use. The extra term from $k$ independent binary diagonals in the power-cut inequality is $(k/2)\log 2$. In the application to $\mathcal B\prod_{i=1}^l L_i^a$ the infinite entry norm contributes $(al/2)\log 2$ in addition to $\log F_\infty(\mathcal B)$. It cancels the extra term. Each remaining finite binary deficit is nonnegative, so the comparison at one tensor forces all prescribed binary values simultaneously to the requested accuracy. The finite levels on the cuts are fixed before taking a finite product of closed feasibility conditions. This uses induction on a fixed $\Pi^0_1$ predicate.
2. With integer diagonal prices fixed by powers of two, a type with $j$ copies of the first summand has multiplicity $\binom nj$. The overhead for combining the types is at most $(W+1)\log(n+1)$, which disappears after division by $n$. The resulting direct sum law uses $W$, the semiperimeter. Coincident legs are grouped. The joint midpoint comparison of [E, lines 4461–4548](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L4461-L4548) uses integer exterior creation and deletion matrices, so finite-place restrictions suffice. It is applicable even to the two collapsed placements of P5.
3. In descent, maximizing on $\mathcal B$ among the places above each rational prime dominates the weighted mean at $\mathcal B$. Every price considered already has the upper bound on every rational array. Rational positions divided by $\theta$ remain rational. Multiplying prices by $\theta$ restores the geometric price and width by homogeneity and gives the scalar law of charge $\theta$. This verifies F:adelic without requiring any price simultaneously optimal on different tensors.

The one-sided comparison with a geometric residue price at the end of E is insufficient for the lower bound at $W_*$. F avoids that deduction by working throughout with a rational local price.

## P2. Rational arrays before the auxiliary prime

At every helper prime $\ell$, every factor $R_{ij}$ is integral by F:transportlemma, including the factors for the other labels. All probes are integral. Use $\mathcal B=U'$, and duplicate the $\ell$ block of $U$ at $M$. The duplication is a map at that one site since the mask maps are common. Its difference from the required block has entries in $\ell^{b_{\rm sim}}$ by multiplication of the congruences. The difference is itself given by the identity minus a composite at $M$, so its geometric price is at most $\mathcal H(U')$. Its local norm bound follows separately from the congruences.

Put $a'=\min_{\ell\in I} b_{\rm sim}\log\ell$ and $\Lambda=\sum_v\log^+F_v(U')$. The entry bounds and the number of entries give $\Lambda\le4h+5XH\le5h$. The $5XH$ is essential when replacing the maximum norm at infinity by the Euclidean norm. The lower comparison at $U'$ and folding the two terms at $\ell$ give

$$
\exp((\mathcal H(U)-\mathcal H(U'))/w)\ \ge\ e^{-uz}-e^{-z},
\quad u=\Lambda/(\#I\,a'),\quad z=\theta a'/w .
$$

The geometric price stays fixed when varying the positive rational charge, so continuity applies to this scalar inequality. Its right side is positive for $u<1$ and $z>0$, excluding $U=0$. Taking $z=\log(1/u)/(1-u)$ gives the entropy numerator $-u\log u-(1-u)\log(1-u)$ divided by $1-u$, with value zero in the case $u=0$ by arbitrarily large $z$. Since $b_{\rm sim}\ge e^{-10X}T/2$ and $\#I\ge e^{512X}$, we have $u\le10e^{-102X}$. With $m\le2e^{100X}$ and $w\le e^X$, the loss times $m$ is at most $40(1+102X)e^{-X}<1$.

For $X_l$ choose the smaller probe in entry maximum separately at each place. At infinity the tie convention and the size hypothesis give $E_\infty=X_l$. Distinct position tags give the exact entry maximum at finite places. The Euclidean correction at infinity is at most $(\log m+10mXH)/2\le\zeta h/8$. Together with the costs of $U$ and $W_*$ this leaves $-\zeta h/2$ in the total log norm. The two positive sums are at most $(3+\zeta/2)h$. Selecting a single inserted block of $(U')^{\otimes l}$ gives the nonzero $Z_v$ by a map at $M$, hence $\mathcal H(Z_v)\le lH_0+1$.

For F:menu it suffices to maximize over the finite exceptional list and infinity. Beyond it the nonzero norm contributions are all zero in logarithms. With $\sigma=\zeta/2$ and $\alpha=\sigma/(2(\sigma+20))$ the weighted sum of the low-part norm exponents is at most $-(1-\alpha)\sigma h+20\alpha h=-\sigma h/2$, including the infinite term. If $1+3u<2^\alpha$ in F:menu, the high part of the $j$th power has geometric saving at least $\delta j$ for some positive rational $\delta$ independent of $j$. One rational charge works for all exceptional places by their common bound on $\log F_v(X_l)-a_v$. Apply P1 just to $X_l$ with this charge. At these prices the low and high parts of every power obey the upper bounds, giving a total excess at most $2\#S\,w\log2/j$ over the weighted norm inequality. Take $j>4\#S\,w\log2/(\theta\sigma h)$. This contradicts P1 and proves F:coupon for $l=m,m-1$. No choice of a family of prices parametrized by the later auxiliary prime enters the argument.

To verify F:ref, the input address wire has dimension $D^n$, and the two mask wires have dimensions $m_-^n,m_+^n$. At $M$ the address controls the whole matrix creating the helper label, output address and probe with its columns. Only the row goes onward at cost $\lvert MT_0\rvert\log r$. This gives the stated upper bound for $H_0$ since $\log(r/d)\le n$. For $W_*$ move $L,M$ jointly to ordinate $v$. The wire upper bound $g(v)$ is even. At zero the equal fibres allow sending indices of sizes $(D/m_-)^n,(D/m_+)^n$ out to the two endpoints. With the masks these recover the full invertible matrix of dimension $D^n$. Its price is $s_A n\log D$ by invertible local maps, and subtracting the costs of the two transmissions gives $g(0)$. Thus the actual convex geometric price $f$ satisfies $f(0)=g(0)$. The secant from $-u$ to zero is bounded below by $(g(0)-g(-u))/u$, which tends to zero through rational $u>0$. This gives $f(t)\ge f(0)$, and the loss from $g(t)$ is at most $5eX$ by the two mask-size bounds and F:detours.

## P3. A precision and format bound fixed before the prime

Here $e$ denotes the excess $w-s_A$ in F §5, distinct from the base of natural logarithms. The parameters in F:scale give $R=2^{152}$ and $W_0<s^3=2^{36}$. Consequently $\lambda^{-1}<2^{55}$, $\beta^{-1}<2^{68}$, $\kappa<2^{82}$, $C_{\rm mask}<2^{139}$ by minimality on the grid, and $c_0^{-1}<2^{137}$. Also $\gamma^{-1}<2^{17}L_{\rm deg}^{30}$, so

$$
\log C_{\rm dim}
\le 2^{36}(114+80s^2)\log 2 <2^{67}<R.
$$

The other elementary scales give $t^{-1}\le200R^2$, $e^{-1}\le 6(200R^2)^2\le2^{18}R^4$, and $w,s_A,\lvert MT_0\rvert\le4R$. The bound $\alpha_0^{-1}\le82\exp R$ and $2^{\alpha_0}-1\ge\alpha_0\log2$ give $L_c\le9R^2$. Thus F:gap holds with the stronger numerical margin

$$
\Gamma\ge n(85eB-16R^2)\ge(85\cdot2^6-16)nR^2=5424nR^2.
$$

The other two inequalities in F:gap follow from $\beta\lambda>2^{-123}$, $B=2^{24}R^6$ and $G_0<2R$. We may take

$$
\epsilon=1/(4m+4),\qquad W'=4R,\qquad
D'=m(4n+3)+4+2nsW_0,\qquad \theta=W'D'+2 .
$$

To check the entry bound, require $p$ larger than $m,n,D,d,r,m_-,m_+,\#I+1,1+L_0q$ and all preceding algebraic thresholds. Then $b,d_V\le p^{sW_0}$. A single $W_i$ has at most $p^{4n}$ entries. The stack tag and the two probe indices cost at most three further exponents. In $X_l$ the position tag costs one. The test adds two copies of the tested index and the eventual copy to $L$ adds one more. The extra packet indices cost at most $2nsW_0$, with the original row slot replaced by a slot of size $d$. The rectangle has at most $p^{2n+1+2nsW_0}$ entries, unchanged under grouping. Its two collapsed widths are $2\lambda_h$ and $2t$. These estimates cover every comparison with the canonical lift. We never compare the lift of the large rational tensor used to choose $p$, or changes of lift inside the powers used for copying.

## P4. Simultaneous prime selection and arbitrary lifts

Form the single demand $\mathcal B=U\otimes W_*\otimes X_m\otimes X_{m-1}$. The four factors are nonzero. Increase the threshold to exclude the denominators and a selected nonzero numerator in each, and impose $p>(W'/\epsilon)^{W'}$. If the entries of $\mathcal B$ are $a_j/d_0$ for $1\le j\le N$ with $d_0>0$, then

$$
\sum_v\log^+F_v(\mathcal B)\le \log(d_0 N\max_j\lvert a_j\rvert)\le d_0 N\max_j\lvert a_j\rvert=:B_1.
$$

Thus $1+\lfloor\theta B_1/\epsilon\rfloor$ primes above the threshold suffice. From an integer bound $b_0$ use the first prime divisor of $b_0!+1$ and update the bound to that prime. The recursion has fixed input length and uses bounded trial division at each stage. Adjoin the denominator places of $\mathcal B$ and use P1. At each chosen prime the four factors have norm one, so their deficits $\mathcal H(Z_i)-P_p(Z_i)$ are nonnegative. They add to the deficit at $\mathcal B$. The upper inequality at the other places and the lower inequality at $\mathcal B$ give

$$
\sum_{\text{chosen }p}\sum_i\big(\mathcal H(Z_i)-P_p(Z_i)\big)\le\theta B_1.
$$

At least one prime therefore has the sum of its four deficits at most $\epsilon$. The finite choice is justified by the sign rule of F:finite, even at nonstandard length. The polynomial certificate is available at every prime in this list. It need only be obtained at the selected one.

Fix that prime and its rational price. For two $p$-integral lifts $X_1,X_2$ of the same nonzero residue array, extraction of a unit gives $P_p(X_i)\ge0$. The coordinate terms of $X_1-X_2$ have prices at most $-\theta\log p$ by scalar multiplication and local creation of basis vectors. Folding at most $p^{D'}$ such terms at width $W\le W'$ gives $P_p(X_1-X_2)\le-2\log p$. Fold in both directions. The ambiguity is zero at width zero and otherwise is bounded by

$$
W\log(1+p^{-2/W})\le W'p^{-1/W'}<\epsilon .
$$

This proves the two-unit initial error, one deficit and one lift change. In any expression made of sums, integral local maps and products, evaluation on the rational lifts gives an integral lift of the result. Changing it to the canonical lift costs at most one $\epsilon$ for a nonzero result. A zero result in an upper estimate needs no comparison. There is no term in this bound for the number of matrix entries, compositions or summands in the expression.

## P5. The two projections and exact copying

For the rectangle $\mathcal E$ take one canonical lift at both collapsed placements. Factor each reduced matrix over $\mathbb F_p$ through an identity of its corresponding rank, and lift the two factors. This gives upper prices $2\lambda_h\log r_h+\epsilon$ and $2t\log r_v+\epsilon$ at those placements. Joint convexity for the **same** rational array averages these costs, including the errors. No rank of a characteristic-zero lift is assumed.

On the horizontal cut, for a pattern of $u$ common-kernel and $v$ individual-rank errors the bound using the quotient by the intersection of the kernels is $(Db)^n\exp(-\lambda Bu)$. The bound by summing per label has the additional factor $N_{\rm lab}\exp(-\kappa Bv)$. Take their minimum. When $u+v>\beta n$, either $u\ge\beta n/2$ or this additional factor is at most $2\exp(-4JX)$. The at most $3^n$ patterns cost less than half the available logarithmic saving. On the vertical cut it is crucial to revert to the unsplit discrepancies. At fixed label and addresses, the channel block belongs to the span of the $m_-+m_+$ sections. The same tensor product of spans contains all discrepancy subsets for this label. Hence

$$
\log r_h\le n\log(Db)-\beta\lambda X/4,\qquad t\log r_v\le c_0X.
$$

As $\lambda_h\beta\lambda/4=25c_0$, at least $20c_0X$ remains after both projections. The mask and packet moves, inserting the probe only at $M$, sending the row and applying the decoder form one composite. The decoder is the same for all labels with the given output masks, as required since its site cannot read the label at $M$. The surviving input outside the rectangle is exactly $C_{\rm id}$ at the target and zero on the helpers. The main cost after the moves is $P_{\rm id}+G_0n\log(d_V/b)+\lvert MT_0\rvert\log(r/d)$ before savings, giving F:err with the second lift ambiguity and one net saving $c_0X$.

For copying a common label $x$ at $A,M$ to $L$, start on the canonical rational lift. The two wire variables $i,j$ have ranges $1,\ldots,l$ and $1,\ldots,2l$. Retain the old addresses. The requested outputs $i,y=j-i,j-x$ are filtered by local weights $x^2+2xi,y^2,-2xj$. Their sum is $(x-y)^2$. These are integer filter labels, so no congruence or cancellation modulo $p$ is involved. In power $d$ a zero total forces $x=y$ in every factor. The unique $j=i+x$ then leaves one free $l$-wire per factor from $A$ to $M$. The number of weight triples is bounded by $(8l^2d+1)^2$. For $a$ grouped copies use the alphabet of size $l^a$, first choosing $a$ to make $\lvert LM\rvert\log2/a$ arbitrarily small, then $d$ to control $2w'\log(8l^{2a}d+1)/(ad)$. All powers are taken on the rational lift at the fixed price. Copying the original supported array commutes with its canonical lift. This gives the exact F:copy inequality without any power-dependent ambiguity.

## P6. The error coefficient at one price

Use F's common baseline $Z=(m-1)H_0+P_{\rm id}+s_A\log m$ and put $A_0=n(\lvert MT_0\rvert+s_A\log C_{\rm dim})$. The upper estimates use only the canonical lifts of the immediate inputs in each row. All numbers in the last column multiply $\epsilon$.

| Output | Main comparison | Error coefficient |
|---|---|---:|
| $U,W_*,X_m,X_{m-1}$ separately | Two-sided estimate relative to $\mathcal H$ from P4 | $2$ |
| Rectangle and either acted error | One averaged rank comparison, then one change after the full composite | $1$, then $2$ |
| $Y$ | $h_p(Y)\le Z+L_c+A_0$ up to the error. Start from $X_m$ and supply the $m$-wire and $d_V^n$-wire. | $2+1$ |
| Fixed test position $j$ and true position $a=j$ | $U^{\otimes(m-1)}\otimes(\operatorname{Act}(C)-C_{\rm id})$ on lifts | $2(m-1)+2$ |
| Fixed test position $j$ and $a\ne j$ | $X_{m-1}\otimes\operatorname{Act}(U)$ on lifts | $2+2$ |
| $Y-Y_*$ | Fold the $2m$ preceding expressions on rational lifts and compare the resulting lift once | $\max(2m,4)+1=2m+1$ |
| Lower estimate at $Y_*$ | After exact copying compare one direct sum of products with the copied canonical lift | $2(m-1)+2+1=2m+1$ |
| Upper estimate at $Y_*$ | Subtract the lifts of $Y$ and $Y-Y_*$ and change the lift of the result once | $\max(3,2m+1)+1=2m+2$ |

For the off-diagonal row, deleting $j$ leaves exactly the other $m-1$ possible values of the true position, each once. The position tag is relabelled at $M$ by the increasing bijection. This is a fixed local permutation for each summand in the bound. The operation forming $Y$ itself needs $j$ only at $A,T_0$. The soft sum on the $2m$ terms adds $w\log(2m)$ to the maximum of their prices. Relative to $Z$ this leaves $e\log m+w\log2-c_0X\le(w+e)\log2$. The upper bound on $Y_*$ is therefore

$$
h_p(Y_*)\le Z+L_c+A_0+(2w+e)\log2+(2m+2)\epsilon .
$$

For the lower bound the test and true positions agree. The common label can be copied from $A,M$ to $L$ for at most $(e/10)\log m$. Every block now has the same price on the product lift, and all four sites carry the tag. The direct sum adds $w\log m$. By F:ref the loss on $W_*$ with its $d$-wire is at most $5eX$ in the geometric price, and the $b^n$-wire contributes its exact value. Hence

$$
h_p(Y_*)\ge Z-5eX+(9e/10)\log m-(2m+1)\epsilon
          \ge Z+85eX-(2m+1)\epsilon .
$$

Subtracting gives $\Gamma\le(4m+3)\epsilon$. The term $s_A n\log b$ cancels **at this prime**, before any change of price or format. The choices in P3 give $(4m+3)\epsilon<1<\Gamma$. This proves the contradiction.

## Findings

The potentially invalid steps would be to infer a two-sided comparison from E's one-sided residue price, to use arbitrary lifts of unrelated ranks in the midpoint comparison, or to charge one ambiguity per product entry, packet position or copying power. F avoids all three. P3–P6 give a direct uniform calculation for the question left open in the feasibility study. The margin and choices in P3 can be inserted after F:gap if an explicit precision is desired. The manuscript's existential choice of a rational precision already suffices.

No unresolved mathematical gap was found within P1–P6. This is a review of the specified application, with the other internal results at the boundary stated in P0. The inequalities and generators above use no essential numerical run or software output.
