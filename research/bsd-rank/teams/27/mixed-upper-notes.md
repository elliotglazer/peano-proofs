# Mathematical notes on the upper pressure and the continued diagonal

Upper comparison (`teams/27/mixed-upper.tex`) · Repeated widths (`teams/27/mixed-repeated.tex`) · Author checks (`teams/27/mixed-upper-review.md`)

## Which uniform assertion is actually needed

The terminal estimate b27pt:end (`teams/27/period-terminal.tex`) is on a narrow vertical section interval \(A/B\), and its penalty refers to a high kernel \(R/B\). The next argument uses a cut on a tensor of that interval with an external line. A limiting description of the line's slope gives no identity of the two finite distance pressures on the two presentations. Also, the bottom of the tensor interval in the neutral array is a sum. Forgetting either face changes both the rank and the price.

Write \(N\) for the two-face bottom, \(R_*\) for the same expression with \(R\) in place of \(B\), and \(\alpha=\nu-h\), with \(h\) the positive external shift in the application. A useful exact calculation is

\[
 \begin{split}
 &\sup_{N\le K\le R_*}\{C_P(K)+\alpha |K/N|\}\\
 &\qquad=\sup_Y \{d(Y)-P(|Y|+|N|)
       +(P+\alpha)|Y\cap R_*|+(P-\alpha)|Y\cap N|\}.
 \end{split}
\]

The critical observation is that \((Y\cap R_*)+N\) moves \(Y\) by exactly the sum of its two directed failures. Its rank increment above \(N\) is the difference of the two intersection ranks. Thus the score displayed on the right equals the clamped rank bonus less the entire movement penalty. Conversely both bonuses are nonnegative and sum to \(2P\) at \(P\ge|\alpha|\), so the score is \(P\)-Lipschitz. The right side then dominates every pressure trial on the left.

I first used two extra margins at the containing top and at the bottom. That choice forces an auxiliary comparison between the price of the top at two different indices. The exact formula uses the same index throughout. After subtracting the bottom pressure, the one scalar difference is necessary and sufficient for the uniform assertion. One special kernel can meet the desired bound even if this uniform test fails. For instance take the zero kernel in the interval and a strictly positive bonus on a free neutral interval. The charge has only two old generic references. A single optimizer is enough for all later kernels at this pair of endpoints.

## The common face in two determinant inequalities

In an ordinary array let the horizontal factor be \(D/C\) of rank one. Its free quotient lattice gives a generic coordinate \(g\) of the external line and its quotient metric has degree \(h=d(D)-d(C)\). For \(A\otimes C+B\otimes D\le K\le A\otimes D\), pressure competitors grade through \(V\otimes C\) and \(V\otimes D\). The directions outside \(D\) cost at most \(-d(D)\) per unit of rank. This follows by grading each copy of \(W/D\). Inside \(D/C\) the sole change of degree is \(h\) times rank. The pressure of \(K\) is therefore at most

\[
       C_P(A\otimes C)+C_n(gK)+h|gK|.
\]

It looked necessary to recover the degree or at least the price of \(A\otimes C\). At the bottom, however, supermodularity gives the very same first summand. It costs only the difference between the price of \(B\otimes D\) and that of \(B\otimes C\). The lower estimate on the former uses a near witness at \(B\). The upper estimate on the latter uses coordinate projection onto any pivot set for \(B\), without dividing by its pivot minor. Missing one dimension in a copy of \(C\) loses at most \(-d(C)\), so displacement already covers the error. Subtracting cancels the first summand exactly. The one high reference and one vertical witness give b27mx:oldout (`teams/27/mixed-upper.tex`). A mismatch in external heights multiplies only the rank above the bottom.

The rank-one argument depends on unit rank per horizontal coordinate. A normalized sum of small grades with total rank one can have a proper nonzero subspace of smaller rank. A statement about the degree of that whole factor would then miss its upper tail. For example orthogonal lines of slopes \(h+1,h-1\) with equal multiplicities have mean \(h\), but the first line violates the slope bound at \(h\).

## The extra knot when only the horizontal faces are old

Separate-cylinder upper comparisons on a numerical tensor do not require the vertical endpoints to come from an ordinary coordinate table. I used a three-step horizontal flag and put the actual horizontal interval between a large positive and a large negative score. The two knots at each extreme suffice by b04:rgknots (`teams/04/reserve-grid.tex`). At the middle cluster the vertical bound has a positive-part term \(t(s-h)_+\), where \(t=|A/B|\). Using the chord between the extreme offsets can charge a cost comparable with the whole artificial gap. I inserted exactly one knot at \(h\).

Let \(\delta=C_p(D)-C_p(C)\). With middle mass \(m\) the two extreme offsets \(-p,p\) permit at most \((p-h)(pm+\delta)/(2p)\) for the first moment above \(h\). An alternative bound is the horizontal call at that knot less \(C_p(C)\). Use their minimum \(e\). The masses at \(p,-p\) are then \(e/(p-h)\) and \((hm+e-\delta)/(p+h)\). Place the remainder at \(h\). This interpolates all the required knots without a sign assumption on \(h\). The vertical penalty at \(R\) remains exactly \(\lambda\), independently of the artificial score gap.

The resulting price difference in b27mx:mixedout (`teams/27/mixed-upper.tex`) consists of \(tH_q+bC_p(D)-C_P(N)\). To lower-bound the last term I sorted the two pairs of endpoint optimizers by meet and join. Their total pressure objective cannot decrease. In the numerical containing presentation one must use attaining terms, or already ordered controlled near witnesses with their product rule. A general meet of controlled terms need not inherit their cutoff from rank alone. For attaining pairs both new terms still attain their respective objectives and hence have the required pressure control.

The upper comparisons on old horizontal faces in b27mx:horizontal (`teams/27/mixed-upper.tex`) are independent of the vertical ranks, except for their required errors. When \(D=W\) is the entire neutral horizontal space, the term with coefficient \(b=|B|\) is exactly zero. For proper \(D\), an absolute error at that face must be tested against the actual \(b\). This is a reason to prefer a primitive row quotient for a positive shift when such a presentation already occurs on the graph.

## Why two kinds of bottom images are needed

At the receiver, the diagonal uses the same narrow input in every box but can choose a different large bottom correction in each. At the terminal prime the one local comparison requires the actual joint image of one large bottom over the full period. These conditions do not give a common narrow lift. In dimension two take the diagonal for the bottom and the coordinate axes for two vanishing tests. Both adjusted kernels equal the whole space, whereas their unadjusted intersection plus the bottom is only the diagonal.

The sufficient comparison is in the opposite direction. For a fixed box continue the terminal bottom and the receiving correction along the remaining words to a common old width. The resulting sum has one image upper bound on the assigned inner piece. Sum these generic inequalities over disjoint pieces. No joint correction was selected. At the terminal width now subtract the actual joint bottom length, using b27pt:envelope (`teams/27/period-terminal.tex`). That subtraction needs the common image at the terminal width only. A word containing the terminal prime causes no inverse on a local slot, since the second path is used only in the generic tests. Repetitions that end at one vertex impose several tests on the same section there.

On the lower split the receiving cokernel is bounded above by comparing the top before taking its quotient by the bottom. The rank of one full period at a fixed old prime suffices when the scalar fine flag tests are available. Grade the intersection of its image with the cylinder of an arbitrary scalar subspace. At each step the rank is bounded by the measured coefficient cylinder on that grade and its directed leakage. This gives b27mr:all (`teams/27/mixed-repeated.tex`) for every profile restriction without a factor counting its later height mesh. It is a generic rank statement. Applying it directly to the intersection of two reductions would need an additional determinant comparison.

## Applying the estimate to the signed comparison

The graph price projection leaves a generic image term. Writing its missing and excess ranks as \(u,v'\), the kernel rank includes \(+u-v'\). Subtract that same signed quantity at the kernel coefficient before estimating it. Its remaining multipliers are \(p+T-\alpha\) and \(p-T+\alpha\). This permits a smaller target price \(p\le P\) when that reading is supplied. If the square commutes, the excess term vanishes. The single rank input is then one-sided on the difference between the section and receiving ranks.

The constant mass in the reflected construction can differ from the upper section width. The shift relative to the fixed mass is \(w-\mu+s_i\). Restoring the actual compensated price costs \((w-\mu)\nu_z\), canceled by the graph estimate. The station comparisons themselves must cover \(w+s_i\). Substitution of the smaller-width measurements would not justify that step. The bound on the moment error uses \(w\), even after the leading term has canceled.

The remaining issue is one simultaneous original supply. In particular all old phase and digit comparisons, the charged sections on the repeated widths, the actual mixed preimages and the aggregate station and point readings must be compatible on the requested menu. The calculations give the upper implication on such records. They do not create the original geometric measurement from the analytic signed list.
