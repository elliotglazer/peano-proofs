# Research notes on the signed kernels and their limits

The proof (`teams/11/kernel-audit-proof.tex`) treats the two remaining geometric inputs in the earlier comparison (`teams/11/input-audit-proof.tex`) at lines 884–1091. I started with R (11.23), then traced the actual signed matrices through V §59. The key step is the separate affine law for the kernels on the two split coordinates. It yields a paired degree test even without constructing a mixed family on a slot.

## How much complementary information is sufficient?

At a split width $L$ let $G_\epsilon$ be one of the two matrices of V (59.1), $K_\epsilon(L)$ its kernel in two copies at $L$, and $h_\epsilon(L)$ its degree. Let $D=2A+2B$ with $A=2x^2$ and $B=2y^2$. The matrices are adjugates with zero products. The four patch contractions in V 59.2 give a lift only after multiplying by a power on each axis. Global strictness follows from the two eliminations in V 59.3, including the lift of the discrepancy in the preceding kernel. The product of a surjection and an injection on a generic vector space alone would say nothing about the actual norm of the image.

In the abelian calculus of II 24.17 these identities give

$$h_\epsilon(L)+h_{-\epsilon}(L+D)=2d(L).$$

This is slightly short of the required complementarity at $L=0$. Applying twice gives a two-step difference along $D$. A parity component is invisible to that difference. For example, for the equations on integers $i,j$ take split degree zero and both values of $h$ equal to $(-1)^{\lfloor i/2\rfloor}$. They satisfy both shifted identities and are constant in $j$. Yet their sum at zero is two. This is an obstruction to a scalar inference from only those equations. It does not give a bundle counterexample.

The missing comparison can be done on the kernels themselves. Along each axis, use the basic pencil on all split terms and on the previous term of the periodic complex. Exactness on the last kernel follows by lifting the argument through the previous split term. Consequently $h$ is separately affine on $0\le i,j\le6$. Its restriction to $tD$ is quadratic on four values. Equal differences between the even and odd pairs two steps apart kill the quadratic coefficient. This gives the sum formula in **b11ka:sum**. The overlapping rectangles needed for the two lifts use $-6$ through $30$ and $-6$ through $50$ in units $A,B$. No choice of a very small square step on the output grid enters this test.

The split degrees are $d_0+ia+jb$ with $a=2r_y M(S)$ and $b=2r_y|S|n_y$. Solving for the two unknown kernel degrees using their sum and their difference gives the induced formulas with $A_S=(h_-(0)-h_+(0))/(8r_y)$. This gives the exact induced comparison before we know a phase integral. The exact restriction formula then comes from the same lifting argument. At a zero grade neither the difference nor the lift required division.

I also checked the width-one step. An ordinary degree-one line does not admit the desired generating pair. The pair of degree two on the row divided by two, with each section squared, has width one on the original row. Thus the relation between $-2(x+y)^2$ and the positive square reading needs just the progressions through $-2,-1,0,1$ on that divided grid. This also identifies the extracted $A_S$ with the cross term used in later unrestricted growth at marker offsets.

## Why a coherent image can be used here

For a line between a generating split sum and a receiving split sum, taking the coherent image in V 45.2 makes a bundle. A coherent bundle injection can have a torsion cokernel. In particular just identifying that image generically with the line does not identify its degree. For comparison, the identity on the generic coordinates of an ordinary line going to the line shifted up by one is integral and can miss one unit of degree.

An approach I considered was to impose all local equations $f_\alpha^n(1-a l_\alpha)$ from a containing column $a$ and its local inverses $l_\alpha$. Their vanishing gives a face cycle from $f_\alpha^n q_\alpha l_\alpha$ where $q_\alpha$ splits the generating row. The delay of V 45.2 then puts the cycle in the image of the generating sum. This would give the saturation by exhibiting the entire image as a kernel.

A shorter argument uses the chosen presentation itself. The generating row factors into generating pencil rows and the receiving column into pencil columns. Include these intermediate terms and the backward step at a row in the finite extension. The row is a cover. The column has successive bundle cokernels and therefore a bundle cokernel. This proves saturation, including compatibility with translated presentations and the unrestricted generator pullbacks. One still needs positive lower witnesses when working near the neutral pair boundary. The small-step bounds in X 140.5 apply there. I only use the fixed rectangle after the individual links have become unrestricted. Its large negative coordinates could leave the neutral pair domain earlier.

## Calibration order

1. On the old selected lists use the strict even columns, their actual placements and the connected frame. For a regular cut the two restriction projections need only split and commute at the limit. Recovery of meet and join then follows by degree equality. On the graph one applies both the source and target restrictions.
2. At a fixed division entry take the entire earlier finite diagram, including perturbations of the one-mark widths. The common scalar acts on all old preimages. The lower frequency bound may shrink with the denominator at this step. The repetition comparison needs $n b_n\to0$ in X 140.11. Multiplying a bare $o(1)$ error by $n$ would not suffice.
3. After obtaining the one-mark lines, use the same linked factors and their exact translated comparisons. Form each cokernel at a fixed link shift while varying the subdivision in the injectivity test. The old frame, its repetitions, each common translate, the complementary label and the left probes are all retained. The measured real pairing with a multi-axis vector needs the full right invariance on the linked table. Right-averaged invariance alone leaves the ambiguity exhibited in AX lines 600–620.
4. Choose the central coefficient rows on the horizontal orbit. A later selector can depend on the entire outer index and its permitted numerical trace. The horizontal orbit in every such comparison is the original one. At fixed row precision the denominators are just numerical inputs of the earlier evaluator. Keep every generator in the word with coefficient zero allowed. A denominator increase then entails no corresponding increase in the number of output factors.
5. Identify the signed kernels before varying the row precision, on the generator product and its double. For the final row limit only the split output grids have to be admissible. The two relaxed limiting kernel degrees dominate the measured degrees. Both before and after, the sum is computed entirely on the split grid and takes the same value. Both inequalities are therefore equalities. This is a complementary recovery calculation independent of any lower convergence estimate at a newly chosen coarse label.

## The early and late representatives

There are three kinds of representatives in this argument.

* A clear horizontal relation at each inner index is used to prove rank identities. After the two cutoffs its inner rank class agrees with the regular horizontal presentation, including at the endpoints. This says nothing about its degree in clear coordinates.
* For the unadjusted degree take the horizontal relation in its actual shifted structure. The rank expression is a representative of the limiting kernel, so its upper bound follows directly. This is sufficient until the auxiliary adjustment.
* After induction the very expression with zero output must give a lower estimate too. The degree of a recovering relation is bounded above by the sum of its kernel and projected-image degrees. The two separate relaxed upper bounds add to the graph degree by the strict split calculation. This proves recovery on the expression with precisely the witnesses used in the grade comparison.

In applying the middle cutoffs, a threshold fixed in $j$ at a large value depending on $s$ can discard positive rank in the inner quotient. Instead let it grow slowly in $j$, tracking the limiting discarded moment. The omitted rank goes to zero there. The omitted absolute moment need go to zero only in the outer passage.

## A padding estimate allowing very negative raw degrees

At a vertical entry with auxiliary factor $Q_\ell$ let $u_\ell,d_\ell$ be the actual unadjusted solution rank and degree. The equations still separate on the vertical entries with the horizontal factor held fixed. The padded degree is

$$\sum_\ell (|Q_\ell|d_\ell+u_\ell d(Q_\ell)).$$

This calculation does not use a common tensor identification for the factors on different entries. Suppose $1-\eta\le |Q_\ell|\le1$ and $|d(Q_\ell)|\le V\eta$. The upper estimate with cost just $V\eta\sum u_\ell$ can fail badly. With one degree $-N^2$, rank one, auxiliary rank $1-1/N$ and zero auxiliary degree, the increase is $N$. Keeping $(1-\eta)\sum d_\ell$ as the first upper term leaves only positive degrees to control. Their sum is at most the upper call at zero of the unadjusted source pair. This yields **b11ka:pad** without any lower bound on the unadjusted solution.

When the unadjusted graphs already recover on a selector, **b11ka:exact** proves the stronger statement. The total absolute contribution of entry degrees is at most twice the upper call minus the original total. This makes the whole adjustment error small on that selector. The periodic formula excludes any limiting degree gain afterwards. Thus the stronger uninduced equality used in XIII 195.11 can also be justified on the specified lists.

Finally keep $u_s$, the actual kernel rank, in the coefficient of the common shift $c_s$. Replacing it by the limiting $r_y$ before subtracting would cost $(u_s-r_y)c_s M(S)$ and can fail even for $u_s-r_y=1/s$. The late-profile proof first selects the tilt, then the coarse accuracy using the complete shift coefficients, then the slope cap and the fine mesh. The signed comparison here uses that order unchanged.
