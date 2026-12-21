# Working calculations on the active comparison

The two proofs are `teams/27/activation.tex` and `teams/27/packing.tex`. They take the hypotheses of b27a:base on one simultaneous list. They are meant to be used together with the review (`teams/27/activation-review.md`). The following calculations record the fragile steps and alternatives I checked.

## Where the phase enters

At the switched unmarked slot there is a real difference between the old packet description and a description by new sections. The old wall can have a nontrivial kernel. An integral combination of the new coordinates need not have the same kernel. Use the old wall to raise the width or to shorten an original packet. Use the new sections to define the pencil action. The commuting square for an old **module** map and the column test on the packet quotient let the two calculations meet. In the primal direction the rise is monic on the packet quotient by the single-column span formula. This is enough to pull the column test back from a larger width.

After activation a grade is a genuine interval of the new bundle. Generically it has the old calculation times the common factor $J_t$. Its degree uses the activated law $d_0+tM$, where $M$ is the frequency moment. A tempting shortcut is to verify strictness of a marker pencil by its alternating degree. A generically exact three-term complex can have matching positive torsion defects at the middle and final positions. For example take the column $(2,0)$ and row $(0,2)$ on free modules of ranks $1,2,1$ over the integers. Instead, within the positive domain, use the monomial row and its inverse. The degree comparison is now between two objects, with one effective torsion loss. At line zero it vanishes, and the inverse extends through the common pencils between $-t,0,t$. Basic marker pencils at a fixed level become shifts in these coordinates. The older chart is only used to establish the monomial isomorphism on the first box, before taking a grade.

The zero marker endpoint of a centered progression need not have an object. On the positive part let rank be $cx$. The row at offset $\delta$ is onto by the positive pencils, with kernel of length
\[
             nc(1+\delta)-c(n+\delta)=(n-1)c\delta .
\]
For $k$ disjoint scalar combinations of a step-$\delta$ pencil one kernel has length at most $c/k$. Multiplication by that combination bounds the length at the missing offset by $nc/k+(n-1)c\delta$. The rank assertion on a good window uses fixed nonzero scalars and their inverses in the rescaled arithmetic category. It would fail for arbitrary pairs of residue-class coefficients in a literal integral pencil. The final row being estimated is independent of both auxiliary parameters.

On an unrestricted twist the increment of the ambient degree is nonnegative on every whole square line. A negative increment would give subobjects of arbitrarily large degree in the same middle term by the pencil from the opposite twist. It is constant along every other whole square line by affinity and that sign. Thus at a fixed diagonal the unrestricted degree change is linear. Reading the mixed entries from the two signs on each grade now determines the whole linear form. The relevant readings are $|s|^2=\nu$ and all four values $s_i$, as well as the repeated-copy horizontal Gram. In particular replacing the activated degree by the raw tensor degree at line zero would discard a required moment.

## From grades to a quadratic

The coefficient on a compatible cut can be recovered by upper estimates only, provided both signs are represented on the **same** small cells. Fix the cross block and take simultaneous approximations $s_J$ with arbitrarily small squared error on a larger diagonal. For $C=\pm v^2$ compare to $C'_J=\pm(v'_J)^2$ with $v'_J$ a reference row. In both signs an upper correction is
\[
        E_J=\xi(v'_J)^2+(1+1/\xi)(v-v'_J)^2 .
\]
At the larger diagonal, moving the strike by $-ng(C'_J)$ cancels the known semistable reference translate. The remaining call increase is bounded by $n\int g(E_J)$ plus a partition-dependent fixed constant.

Choose $\xi$, then the regular partition, then $n$. The two secants bound the increment at unit change by convexity. This avoids a uniform bound on the starting calls as the partition changes. It also works for a projected kernel defined by a fixed system of equations when all vertices are shifted in the unrestricted variables together.

For the mixed second difference use $D=pv^{\mathsf T}$ and the expansion of the call at
$(A+\sigma hp^2,B',(\theta/h)v^2)$. The residual term is $\sigma\theta q$ for the **left** derivative $q$ in $p^2$. Along the mixed row the pairs are $(-2,18),(-1,19),(0,20)$. Hence $-36+38=2$ and
\[
 F(B)-2F(B-D)+F(B-2D)=2q,\qquad F=-d .
\]
The pure steps cost only their second differences. At a finite level the residual matrix $h\left(\begin{smallmatrix}3&-2\\-2&3\end{smallmatrix}\right)$ is positive. Shear while retaining the mixed pencil coordinate and count sections in that coordinate. This is also the calculation for amplification with determinant $(\delta-q_*)P_0-\delta q_*k^2n^2$. The two shears require no uniform choice of finite level for all positive $h$ simultaneously.

A single signed comparison of the full ungraded mixed coefficient does not settle the cost on the selected packet. Take the actual ordered successive grades and form $q_{X,J}=Q_{X+F_1}-Q_{X+F_0}$. For $T\subset X$ compare $X+F_0$ and $T+F_1$ in the degree inequality. Their intersection contains $T+F_0$. Multiplying the cross direction by $n$ and taking the leading coefficient gives $0\preceq q_{X,J}\preceq q_{T,J}$. The simplex density at the distinguished pair **before** dividing by $\nu a+c$ is proportional to $a+c/\nu$. The division therefore leaves a factor $1/\nu$.

At $a=1,c=b$ and threshold $b(T-2u)$ divide the one-pair formula by $mb$. This gives exactly $(T-2u)\,dm/(m\nu)$. The pure tests on this measure do not determine the sign of the cross term. The ordered test of b07:f-sign (`teams/07/phase.tex`) gives $\int_J s_j\,d\kappa_T$ with the positive matching. Apply b25:cell (`teams/25/proof.tex`) before summing grades. Since the sum of the left hand quantities telescopes, arbitrarily accurate partitions give equality. Applying the nonnegative deficit argument after this cancellation controls any finite join at the same centers. For the first-prime problem the external cut $X[x\cdot g]$ includes the whole digit factor. Paying an individual bound separately for every label would exceed the required normalized cost.

## Return and application to the second prime

The width descent has an auxiliary integer $n$ that must tend to infinity. The degrees along the whole progression need not be bounded independently of $n$. Only the endpoint costs and the individual second differences are used. At endpoints the pairs move together and conservation applies. In the interior the flat leading response is affine on squares, so the second differences depend on the unchanged marker blocks only. This gives a common $M_0$ before $n$. After fixing $n$, the projected lifting equations need only admit the simultaneous unrestricted shifts. The error in their moment difference can then be made arbitrarily small. Thus the final corank is bounded by a fixed constant over $n^2$ for a condition independent of $n$. No small-rank contribution is discarded in a degree estimate.

Use separate changes of center for prices and for rank comparisons. The price map on the vertical marker is fixed before any horizontal cut is selected. The rank comparison sends the same packet configuration from the ordinary end to the shifted one with discrepancy $O(k/j)$ for $k$ moved markers. Each later use fixes its equations, counting all repeated occurrences, before increasing $j$. One may include both crossing orders and the specialization of the saturation of a generic constraint. A small loss at the generic level alone gives no reason for the specialization of a sum of packets to equal the sum after specialization.

At the selected comparison threshold use the local covering inequalities on the local cone. Its equality with the specialization follows from the two simultaneous rank estimates and containment. For the upper grid one consequently needs no equality for the specialization of the larger sum. Keep the ordinary bracket matrix
\[
       (U_0H_1^q-U_1H_0^q)^{3nK/100}
\]
on the whole diagram, at its original scale $K$. At a presentation $G$ the image of $(G,H_TG)$ is an integral graph isomorphic to the source image, since $H_T$ acts on the containing sums and the diagram commutes. Its reduction is that graph. Computing its kernel locally avoids losing a factor of the $q$-adic length at large powers. Undo only the vertical rank comparison before replacing the vertical labels. The bracket stays fixed on the horizontal spectator, even if its local kernel is nonfree. Apply the horizontal equality of projected lengths only after replacement. The loss of $10^{-170}$ per ambient length becomes $10^{-88}$ using the two lower rank fractions. The final bound is strictly below $.006$.

## First-prime scores

For an arbitrary generic interval, use the width increment at the prime whose radix defines the identification. A long interval realizes the whole loss. Grading its kernel gives inclusions in the kernels on the grades. Their individual upper bounds add to the very length already obtained, giving equality for all. For stable intervals the same increment is read at the other prime. Transport by the first radix is invertible there and identifies these kernels for every starting width. Repetition therefore gives exact additivity. The depth error after repetition is at most $2\nu_+h\log(p)/k$ per rank. The subband partition contributes at most the mesh times the increment. These two parameters can be chosen separately. The width price for arbitrary subquotients uses **one** cumulative exponent. Summing a new upper-depth allowance at every small width step would spoil the comparison.

At each vertical label choose nested complements solely to compute the product ranks of the bins. A score upper level has an intrinsic expression as the sum of principal rectangles tensored with their word coefficients. These coefficients increase as any depth decreases. They remain neutral through the prescribed joins and permutations.

The crossing permutes the torsion labels by one common automorphism on each sector. The balanced reading there preserves the partition of the words. Thus crossing compatibility follows directly on the sums, without requiring a compatible complement at the two ends.

There is a second issue about order. For the unshifted score $F$, the low-frequency input levels contain the fresh word readings and no detector cut. Their normalized costs are at most $vB_0$ for fixed shapes. Choose the upper-piece constants, the requested probe and mesh data, the receiving width, the low shapes, then $v$. The output flag on the tape has arbitrarily small integrated cost by this construction. Mere neutrality of the tape assures nonnegativity of costs, and does not imply that the output flag has zero cost.

Afterwards the controlled shift is a genuine permutation on each summand of $Z$. It fixes each reading by equivariance on the enlarged domain, since the controlling word is fixed. This argument allows arbitrary dependence on that word. The horizontal decomposition is direct generically and on the required windows. No global integral splitting into these horizontal summands is necessary. The translated levels of $J$ specialize term by term since the two-chain rectangle scores agree in rank and local length on every summand. For $V\cap[J\ge t]$ only generic stability and the sharp increment on its filtration are needed. For sorting, with local target $Y$ and preimage $R_Y$ in the shifted window, minimize the charge by the call
\[
       |Y|-2\sup_U(d_{R_Y}(U)+(T/2)|U|).
\]
The preimage commutes with tensor and the call uses convolution with a neutral factor. This controls fresh-register averaging with the same numerical cost. A full-word Gaussian flag used only at the final addition can be replaced by a finite rounding in the second moment norm at an error absorbed by increasing the averaging count.

## Packing without a finite-lattice identification

The selected tensor construction may realize several occurrences using one common reference. It is insufficient to approximate a single rank table, form ordinary tensor powers of that approximation and assume all mixed lattice words still have the same ranks. Another tempting move is to assume interval extrema on the sublattice generated by the inputs. Finite generation of a subspace lattice need not give a finite lattice.

The useful replacement is projection of one test $W$ onto many cuts in the occupied sublattice at once. Near-maximize $|W\wedge U|-s|U|$ there at $s=j/m$. Supermodularity with any $A\le Y$ in the same lattice shows that the meet with $A$ loses at most the original optimization error relative to $A$. The forward difference of the constrained supremum over $A\le Y$ is bounded by $|U\wedge Y|/m$ plus that error. Summing gives the simultaneous lower bounds on meets. The backward difference at the full space gives the reverse rank bound. In particular every objective of the form
\[
              a|W|-\sum_i b_i |W\wedge Y_i|,\qquad b_i\ge0,
\]
has the same infimum on occupied words as on the full term lattice. This is the exact conclusion required to keep a center independent of the fresh probe.

Sort near optimizers of the exponential objective $D_z$ on a common mesh. The objective sum can only drop under insertion sorting, so each sorted term loses at most $h^6$ on the entire lattice. At neighboring strikes the derivative is bounded above and below by positive multiples of interval rank. Thus the centered grade charges satisfy $g(U)\ge-e^{-m}(2Bh^5+Ch)$ even for intermediate cuts that vary with the mesh. The full masses tend to one. This uniform estimate is needed inside the entropy inequality, where the clipped density cuts have no fixed term in the limiting diagram.

A score bound on the input list is not sufficient for the moment bound used to choose the small trial weight. Use near optimality again to bound the rank outside the join of the input levels at $z-h$, and the missing part of the meet at $z+h$, by $h^5/c$ with $c$ fixed before varying the mesh. Integrate the two tails to recover the previous moment bound. For a probe of weight $s$, the two chains satisfy the same rank comparison outside their mutual translates by $sM+h$. There are only $O(h^{-2})$ pairs of score bins. After grading the second center one can clip to $[-sM,sM]$ with vanishing first moment error. Randomized rounding leaves a fixed finite alphabet independent of the mesh. All these estimates are for fixed $s>0$ while refining $h$, also when $s$ is a parameter of the arithmetic model.

One further arithmetic diagonal on that mesh suffices for all words in the rounded diagram. Ordered chains in the limit are represented by actual ordered chains by taking successive joins. Energy at a budget can use a supremum on encoded chains with a near choice at the selected budget. The remaining comparisons are finite valuation inequalities. The product law is used on the pair of each occupied input and the occupied center with the two-entry probe lattice. No common distributive law for all the occupied input flags was used.

## The trace test after reviewing the repeated placements

The extra trace calculation (`teams/27/trace.tex`) isolates the amount of real comparison needed for one axis. The first proof assumed the entire repeated-copy real table on $H$ with its semistability. I rechecked where this is actually used. The signed unrestricted pencil calculation gives an ambient positive form before inserting the measured coordinates. Its diagonal horizontal block on each grade is the rank of that grade times the same unmeasured $G$. Only the section extension and separated tensor evaluation enter here.

On a regular partition take bounded rational approximations $z_J$ to $s=\sqrt\nu\,\gamma$ in squared mean. The signed units in the law give
$\int ss^{\mathsf T}=(\int\nu)I_4/4$ by averaging the four orthonormal right translates at a single $\gamma$. Put $N=\int\nu$. The aggregate mixed test on position $i$ asks for
\[
      B_i=\sum_J M_J(\lambda,\mu_i(z_J))\ge N-o(1).
\]
A trace upper bound of four on the measured horizontal singleton squares is then saturated. In fact
\[
 0\le\sum_J M_J(\lambda-\mu_i(z_J))
    =N-2B_i+\operatorname{tr}\left(G_{ii}\sum_Jm_J z_J z_J^{\mathsf T}\right)
   \longrightarrow 0.
\]
Thus two occurrences have vanishing total squared difference on $z_J$. Their difference Gram is positive, and testing it on $\sum_J m_Jz_J z_J^{\mathsf T}$ detects its trace. All corresponding positions therefore coincide, including on the opposite tensor used to establish semistability. Applying Cauchy–Schwarz on the grades through any earlier endpoint recovers the full mixed measurement there. No lower bound on the mass of that grade is needed.

Taking differences of the desired coefficients before returning to the cumulative slots gives
\[
 B_i=\sum_{j,a}(z_{j,a}-z_{j+1,a})M_{S_j}(\lambda,\mu_{ia}).
\]
Hence the upper estimate on the negative double square is needed only at the sign of that difference, with zero coefficients deleted. Each endpoint measurement can use the precision $\eta/(1+\sum |z_{j,a}-z_{j+1,a}|)$ after cancellation of the pure terms. No bounded variation hypothesis on the list of $z_j$ enters. With one known horizontal Gram and a pure reading for the row $z_j-z_{j+1}$, even a single negative double square on that combined row suffices at an endpoint. This uses the corresponding recovery and a common preimage of the actual earlier term.

The argument determines the shared horizontal block $K$ only up to a real comparison. Full spherical Haar measure forces $K=I$ because the computed norm agrees with $|s|$ on the full support. For the circle normalizer a positive matrix with diagonal blocks $I_2$ and off-diagonal blocks $I_2/2$ has the required norm on both circles. Thus a real comparison or a separate symmetry is still needed in that case. Neither the order of a quaternionic path nor the independence of different axes is inferred from these scalar data.
