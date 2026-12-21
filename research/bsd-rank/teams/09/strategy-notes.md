# Working notes on strategy, contacts and finite prices

These are mathematical notes on the same finite input system. They explain the deductions and the places where a stronger interpretation would fail. The paper fragments contain the proofs. Logical strength stated below for a numerical implication is relative to the specified tables and the generic identities used to interpret their arguments.

## What BG actually permits

The source of BG (`games.tex`) has one important asymmetry. The positive game guesses an entire answering table whose domain consists only of the bounded opposing prefixes. An existential choice before two possible questions has one entry. An unrestricted answer following one of those questions can have a different entry. The number of possible distinct answers never enters the truth-table induction. One maximizes the count of *successful input indices* for which positive evidence can be put on one code. The induction argument uses the bounded domain of the opponent at the numerical corner. On a genuine cut restrict a purported solution to the smaller numerical opposing histories before collecting the leaf witnesses. The same argument would fail if the answer had to satisfy an unrecorded universal assertion over all arithmetic arguments.

For an approximate minimum the top price bit is true throughout. With $n=1+\lfloor(B-A)/\epsilon\rfloor$, only the interior $n-1$ bits can change, so $n+1$ entries per class suffice. Taking $A=-S$, $B=0$, $\epsilon=\alpha-e$ gives the extra depth budget $1+\lfloor S/(\alpha-e)\rfloor$. This works with the retained history because a restricted strategy must itself qualify at the successor. If the continuation rule were allowed to restart with new hidden requirements, the proof would not go through. A state with cost zero could point to an allowed state of cost $-1$ which is ineligible on restart. The subgame cannot be replaced by that restart.

For a concrete supplied tree there is a simpler finite calculation. Compare minima over all short prefixes at adjacent depths. Repeating an improvement by at least $\alpha-e$ at each step spends more than the entire budget. This selects one prefix of the tree and controls all its first responses. It gives no claim about cheaper records on unrelated trees.

The two threshold arguments for the price markers admit small savings. For integer penalties the upper probe at a marker $x$ is just $x-1$. The largest tested price index is always false. The number of variable coordinates in the monotone pair color is consequently the sum of the floors, and positive evidence for admission with strictly smaller price suffices. For continuously varying penalties use the endpoint $x$, select one additional homogeneous marker and make its value the first price parameter. The remaining markers have upper witnesses even at their endpoints. The example $x_0=2,x_1=3,F_q=q,\tau=1/4$ shows why an integer first parameter and later rational penalties cannot be interchanged with the same two markers.

The midpoint calculation of BG §5.4 uses a certificate that serves the selected level. A cost perturbation estimate does not transfer validity to that level. Zero costs and validity only at the stored midpoint give disjoint successful sets on consecutive dyadic grids. The earlier positive trial convention (`teams/09/strata-geometry.tex#L83`) already avoids both that issue and a nonpositive prefix predicate. The response theorem applies to every certified starting grid. Merely asserting that some grid answers every challenge does not make choosing a good grid a positive induction.

For variable players in §6 the finite type on a prefix records the set of terminal reports reached through the matching construction. Player identity at each prefix must agree, which follows by matching a completion when that identity is recorded. One can then take the smaller bounds whenever the winner moves and larger bounds otherwise. Only the cut-membership argument of BG 2.4 is needed at this point. For a whole submitted array at one position the maximum of its entries answers the cut test. There is no need to put all of the entries into the short cut-membership row. A later request to insert an element while preserving an earlier matching would be stronger than the list theorem.

## Why the price proof changed

The direct approach was to identify the selected optimizer of a whole pressure with an admissible earlier geometric competitor. The plateau in the symbol argument (`teams/09/measured-symbols.tex#L49`) gives its arithmetic price from one finite coordinate. That alone does not show that it has the same geometric price on a different restricted presentation. Nor does small rank displacement control an arbitrary degree. The goal here was to compare the pressure on the actual kernel using a certificate on the source and the image instead.

For a supermodular value $D$ additive on coordinate sums put

$$
 a(f)=D(S)-D(\Gamma f),\qquad
 b(f)=D(\ker f)+D(\operatorname{im} f)-D(\Gamma f).
$$

Both are nonnegative by the two projections. The decisive observation is that a linear witness $t v=h(w)$ with all right sides in the image gives a solution space of value at least

$$
 D(W)+D(\ker t)-a(h)-b(t).
$$

Indeed impose the two graph constraints on an extra variable in the common image space. Their sum is the whole space and their intersection projects injectively to the solutions. In a sequence of witnesses subtract the value of the kernel of the projection back to the initial input. The extra kernel terms cancel in the needed direction. At the end use the graph of the input together with the answer, and add the free kernel of the matrix to be solved. This gives an upper bound on the lifting cost, with no norm choice of a section and no degree recovery at the intermediate cuts.

I first tried to compose the costs of arbitrary multivalued relations by summing their two prices. This can leave a term $D(A\cap K)+D(C)-D(A)-D(B)$ from the first ambiguity $A$, the second kernel $K$, and the later and composed ambiguities $B,C$. Its sign is unhelpful. Retaining all the witness variables and projecting only after the last solve avoids this step. Similarly the naive bound obtained by adding only the target bottom to a covering graph leaves an uncontrolled preimage price. Adding the entire preimage of the bottom in the first coordinate as well gives the cancellation in the covering row calculation (`teams/09/strategy-lifts.tex#L162`).

For $D=\mathsf C_n-\mathsf C_n(0)$ the graph calculation bounds the sum of the two preimage prices by $\mathsf C_n(A)+\mathsf C_n(D_{\rm bot})+E_n$. It also gives a lower bound by the single graph price. This is stronger for this purpose than an estimate on the change of one pressure measured on two unrelated products. For actual degree it bounds the loss of a presentation by the initial pencil losses. In both calculations the generic construction of the finite line extension (`teams/12/proof.tex#L197`) can be used as a list of linear solves. The degree correction in each solve is evaluated before the next one on the preceding solution space. The generic argument giving compatibility of the right sides is essential.

## Keeping the physical contacts

The cancellation for actual image degree is already present in the split contact proof (`teams/15/point-mixed.tex#L357`). In the zero-budget, independent case pass to the dual of the source quotient by the kernel, $U=(S/K)^\vee$. Its cost $d(S/K)$ may be smaller than $d(I)$. The difference is exactly the available cokernel budget in passing to $U$ on the local comparisons. The determinant lower estimate and this budget give the bound for $d(I)$ with no remaining loss on that map. This version only needs the split source and target with the old generic identifications. The other projection error vanishes on the full dyadic grid if one reserves the higher-order dyadic complement as in the complement argument (`teams/15/point-mixed.tex#L428`). If that complement is unavailable the earlier one-point estimate still applies with its explicit error.

The finite-pressure version uses a different inequality. For a dual competitor $W$ and the auxiliary sum $L$,

$$
 |\bar W\cap\bar L|_w-D_w|W\cap L|
 \ge D_w\bigl(|U|-\Delta(W,U)-|U\cap L|\bigr)
       -[\bar U:\bar L]_w .
$$

Initially I charged a full duration for the specialization difference and another duration for the generic overlap. The identity $|W|-2[W:U]=|U|-\Delta(W,U)$ pays for both with one duration. Thus the penalty required is the sum of the weighted durations. A budgeted shift costs the shift as well. On the complete dyadic list the sum is at most $\nu_+ D_+(H+B_0)$ by the single multiplication identity, independently of the power of two, the number of labels and the number of primes. This upper reserve can be fixed before the actual common lower-contact choice. The lower comparison still needs the fixed excluded list before the point multiple. Deleting the denominator primes afterwards could remove the entire contact.

Taking the dual pressure and the split graph lower test now gives a lower bound on the finite image pressure. This variant still pays the measured directed losses. The contraction estimates of the fixed two-matrix test (`teams/15/point-mixed.tex#L145`) bound these directly in the powered grids. Another option is the lifting bound on actual split degrees. The argument is useful when the joint trial has the determinant estimate on its one specified dual optimizer, or the original whole dual pressure, but no separate lower degree reading at a mixed image.

## A finite ordered probe calculation

At the original rectangle let $h$ be the degree without probes. With probes use $P(U,s,t,b,c)$, where $s,t$ are the two probe widths and $b,c$ the two real three-component cross rows. The hole in a direct derivation from affinity on individual square rays is that the bilinear coefficient could initially depend on $U$. In fact a nonprincipal minor with row set $(p,Y,Z)$ and column set $(r,Y,Z)$ gives such a term and vanishes identically on the split tests. The split values alone therefore do not settle it.

The simultaneous sign average suffices. Differentiating the polynomial identity of affinity along $(p+\lambda u)^2$ yields $\partial_s\partial_{b,u}=0$ on $P$ and $\partial_{b,u}^2P=-2\partial_s\partial_{u^2}P$. Together with the second probe and the split rule this yields

$$
 P^e=(s+t)h-\partial_{b^2}h-\partial_{c^2}h-2T_U(b,c).
$$

To control $h$ use the six square basis directions and a remote cube of side $L$. The original derivatives there are bounded by comparing two diagonal split points with the same rank. Interpolating each scaled derivative bounds every nonlinear coefficient of $h$ by $90B\,3^6/L$. For $T$ test both relative signs with cross rows $Nu,Nw$ after moving far enough up a diagonal that the tests are interior. Nondecrease in an original direction gives bounds of order $1/N^2$ on the derivative of $T$. Interpolating from fifteen shifts on that diagonal back to zero costs at most $2^{15}-1$. Choose the cross scale first, then the remote widths, then $L$.

The remaining comparison with the ordinary point only needs $v=Z-\mu$. The centered horizontal upper and the positive derivative give $g(v,v)$ arbitrarily small. Test the upper values at cross rows $Y,\pm Mv$ against the split with both probe widths two. The added squares cancel those cross entries. Its put bound comes from one earlier split. This controls $T(Y,v)$ to order $1/M$ plus the small centered error multiplied by $M$. It avoids a proof that every unspecified cross direction is positive. The order of the parameters is $M$, the required derivative tolerances, $N$, the shifts, $L$, and finally the input tolerances from a finite linear elimination. The ordered sign sum gives $28h(U)-64H_Y-2H_\mu-8\sigma j_q$ at the actual offsets. The coefficient 64 consists of 56 from the original increment and 8 from the square of the first cross entry.

One must still justify nondecrease at the requested places. The joint injection of the pencil does not ensure that an individual section is injective. A diagonal operator with eigenvalues $0,\ldots,L-1$ and the identity give a kernel of dimension one in every tested difference. The sum bound by the original rank is sharp. The finite replacement (`teams/09/strategy-monotone.tex`) uses the same integer combinations as the existing generic Vandermonde bound, with their small kernels and cokernels paid by split tails. The relevant pressure estimate for a quotient of a mixed object uses the generating sum, and for a subobject it uses the containing sum. At the larger probe split the original three axes can still be coupled. This is why the relative put estimate is needed on the actual containing parent. Using a fresh intrinsic pressure at that image could change the claimed bound.

## The optimizer and its own history

Let $X$ be the full preimage, $W$ the optimizer at $q$, and $Y=(W\cap A)+B$. From an upper pressure comparison at $p$ and a lower one at $q$,

$$
 (q-p)\Delta(W,X)\le e_++e_-+\tau .
$$

This also bounds the displacement of $Y$. The trial degree of $W$ is already a single pressure coordinate. Two applications of supermodularity keep every later pressure at $Y$ within the same errors plus the two endpoint drops and $p\Delta(W,X)$. Hence the optimizer can be placed in the original interval when the application accepts a lower certificate valid at all penalties. To retain exact incidences one still uses the literal old $X$. Directed local lengths move by at most duration times the rank distance, including after quotient by the common bottom. The mixed expressions and all their prices therefore use the same word and the same original coefficient assignment.

The monomial inverse in the old vertical coordinates preserves the upper profile by the full rank fractions. It need not preserve the new packet bottom. For the later adjustment it is especially unsafe to restrict that inverse directly to the enlarged top. Use $A^0\otimes Z$ first, then identify the two intervals by inclusion. The extra inverse cost is precisely the rectangle defect at the common pressure, bounded by the endpoint readings. When one physical reference occurs at all positions, an ordinary map acting on a single position preserves the other cylinders by tensoring its action with the identity there. This verifies that limited case of reuse. A product of operators both reading the shared reference requires its actual product tests.

Finally the strategy computation has two possible orders. A numbered trial with all original operations admits evaluation of an unbounded syntax response from a bounded opposing prefix using total positive computations. Alternatively one can expand an entire finite menu of old argument codes and use a joint diagram with the earlier identifications, if the supply theorem covers that expanded menu. The latter expansion can use bounded rounded reports to determine later branches. Neither order makes a later measurement true merely because it was true on a different branch. Full extension to the arithmetic BSD inputs still requires one compatible original family at the selected phase with the stated split, pressure and local operations and the admissible choice order.
