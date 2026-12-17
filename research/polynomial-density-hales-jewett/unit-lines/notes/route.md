# From sparse packet support to common unit lines

## UL-01. Reducing the law of the marked graph

Suppose a separately exchangeable bipartite graph has a mark at each vertex. A decisive constraint is the support bound conditional on the marks. On $n$ by $t$ vertices every positive graph probability is at least $W^{-n-t}$. This says more than an entropy estimate and can be used before any limit in the column count.

Use an invariant directing table $\mathcal G$ containing the right marks and empirical averages of left marked rows. Given $\mathcal G$ the marked rows are iid by symmetrizing a finite list, with replacement error at most $\binom k2/n$ on $k$ rows. No abstract ergodic decomposition is needed. Marginal left marks have deterministic law $\rho$, so given $\mathcal G$ and their own marks the rows have the product of the kernels $p_\eta$. Let $S_t(\eta)$ count the positive atoms of the first $t$ bits. Refining the conditioning by $\mathcal G$ can destroy possible arrays. It cannot restore one of zero probability because the original support is measurable in precisely the selected marks. Thus almost surely
\[
 \prod_{i=1}^n S_t(\eta_i)\le W^{n+t}.
\]
If $S_t(\eta)>\lfloor W\rfloor$ on positive $\rho$ mass at any such directing value, then drawing all $n$ marks there has positive chance. Taking $n$ so large that $(1+\lfloor W\rfloor)^n>W^{n+t}$ rules this out. This step is pointwise in the base. No uniform success probability or rational gap below the next integer is needed.

The conditional one-column marginal is $1/W$ by the edge and two-edge path probabilities. Every nonzero prefix atom therefore has mass at most $1/W$. The probability of the all-zero prefix tends to zero by the same path calculation along a sampled row. It follows that $\lfloor W\rfloor/W=1$. The number of positive prefixes can only increase with length and is bounded by $W$, hence stabilizes. Every positive prefix after stabilization has a unique extension, with unchanged mass. The all-zero extension has zero mass, so each of the surviving rows carries mass $1/W$. No measurability of a space of partitions is needed. The bit indicating that two columns share their class is $W$ times the probability of two specified ones. Marked four-cycles make these bits independent of the left mark, via an elementary constant-inner-product test. Any row ordering or class names drop out. Swapping sides removes the right marks too. A finite injection versus independent sampling on right vertices gives the tag law by the class frequency second moment.

Two hazards. Merely averaging the support bound before retaining marks would not give the necessary conditional claim. A graph over an unobserved common coin could have distinct supported arrays after projection to visible marks. This is why the joining calculation must express the graph law using only those marks. Also one-site probabilities alone would allow mixtures with unequal classes. The two-edge path and the marked four-cycle do different jobs.

## UL-02. Removing infinite-dimensional choices

Write $C$ for the positive comparison kernel at a fixed old observation. The trace notation for even powers means a cyclic integral. Only powers $2,4,6$ are needed. Their averaged traces are $W$, so
\[
 \mathbb E\|C^3-C\|_{\rm HS}^2=0.
\]
Apply the injective operator $I+C$ to $C^2-C$, using positivity to infer projection. Bessel bounds the rank by an explicit bound for the squared integral of the kernel, and Gram–Schmidt on images of cylinder tests supplies a measurable basis without a compact-operator theorem.

For equality-pattern kernels $Q_\pi$ all statements can likewise use four blocks and finite matrix tests. Incompatible adjacent partitions on a block give $\|Q_\pi Q_\tau\|_{\rm HS}=0$. The one-part two-site projection has symmetric range and overlapping copies commute. Slicing the latter equality gives commuting Hermitian parts of the slices. To avoid an input-dependent ladder of spectral projection choices, test existence of length-$k$ orthonormal lists of common eigenvectors by arbitrarily accurate rational points for one finite polynomial system in a bounded box. Such a test has a fixed arithmetic form. Any maximal list extends if its complement is nonzero, by induction on the prefix of Hermitian matrices having one common eigenvector in that complement. The previous joint eigenspace is invariant, so one Rayleigh maximum suffices for the induction step. Both inductions concern predicates on numbers. Measurable selection then comes from one bounded-box test for all dimensions.

## UL-03. Substitution and phase checks

With the inner product linear in its second argument, $K_i=\prod_{r\ge2} A_{r,i}$, the two products are $H_i\overline H_h$ and $\overline K_i K_h$. Pull the outside conjugation of the transverse joining into its factors to obtain $C_{ih}=\mathbb E[\overline Z_i Z_h\mid\text{role}]$ with $Z_i=H_{i,j_0}\prod_{j\ne l,j_0}\overline K_{i,j}$. This fixes the orientation of the comparison kernel. The equality kernels in the final basis have the opposite display convention for vector coordinates, $z_p(x)\overline{z_p(y)}$, as required for the operator $f\mapsto\int C(x,y)f(y)$.

The old data $Y$ retain all $v$ roles at the fixed values of $B\setminus\{v\}$. The mark retains the full axes in the environment. At the trial application fix $b=d=1$ in sample observations only. Use the one-probe law, with no other probe positions, and include the indicated dense intervals and all old leaf slots among the old variables. This makes $Y$ exactly the full column at $i=0$ for that application. Allowing extra free values of $b,d$ in $Y$ would change the conditioning. Erasing $b,d$ from the environment is a later argument, after the existence of a witness in this specified conditional law.
