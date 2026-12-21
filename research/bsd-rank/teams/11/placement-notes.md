# Research notes on the common ordinary placements

Proof (`teams/11/placement.tex`) · Author review (`teams/11/placement-review.md`) · Exact tests (`teams/11/placement-check.py`)

## Why the visible comparison leaves a real issue

Write $H(t)=\sup_X(d(X)-t|X|)$ for the call on a saturated interval. The comparison in 23/realization (`teams/23/realization.tex`) identifies the prices of regular endpoints and gives the sharp upper bound on the realized objective at any **visible** finite-degree cut. A maximizing cut after extension might have no such description. The useful question is whether the two realized least maximizers have the same generic value and can be approximated by cuts clear at the outer indices. If they can, the original comparison applies at the old source even after introducing new competitors.

A cheaper route I tried was to polarize the known old expectations at once. This only determines a conditional mean. There is already a two-dimensional obstruction. Take the four quarter-turns uniformly, choose independent $U_i$, and set $Q=\mathrm{diag}(2,0)$. For the relative reading $Z=U_1^\top U_2$ the row $[U_1,U_2]$ has, on conditioning on $Z$, mean Gram under $Q$ equal to $[I,Z]^\top[I,Z]$. Indeed the average of $U_1^\top Q U_1$ is $I$. Yet the first column has score zero or two with equal probability. Its expected call at one is $1/2$ and the call of the old score one is zero. The example is an obstruction at the moment level. It need not satisfy the geometric prefix comparison. The quaternionic version occurs in the rank manuscript (`rank.tex`) just after (12.14).

## Computing the unknown form

Give each active position $a$ its own independent augmented neutral blank $c$. Use $L_a=Z_{ca}Y_a$ and $F_a=U_cR_zL_a$. This order of multiplication keeps the new left rotation out of all commutation requirements with the original right action. In the product $F_a^\top F_b$ the two new left rotations contribute exactly the old edge $Z_{cd}$.

The trace test only needs the old block Gram $G$. Put $A=G_{aa},B=G_{bb},C=G_{ab}$. The square of the difference of inverse columns is represented by
\[
 P=\begin{pmatrix} A^{-1}&-A^{-1}CB^{-1}\\-B^{-1}C^\top A^{-1}&B^{-1}\end{pmatrix}.
\]
This is positive semidefinite since it is $KK^\top$ with $K=\binom{F_a^{-1}}{-F_b^{-1}}$. It annihilates the old Gram. On every box for $G$ the actual degree matrix before conditioning on the new orientation integrates $G$. Approximate $P$ on those boxes and independently from the boxes in the new reading. The cost of changing it is bounded by the operator error times the total trace. There is no inverse cell probability. This supplies the hypotheses of **b23:metric** in 23/proof (`teams/23/proof.tex`). Choosing its one reference in advance makes the resulting $Q$ common to all later finite lists. Its approximants converge under refinement by the inverse identity and the same trace bound.

The new frame events commute with the old labels and the section arrows by adjoining a genuinely independent blank, computing $U_c=U_e Z_{ec}$, and using faithfulness of tensoring by $e$. This identifies cuts in the ambient diagram. Equality in distribution alone would never justify restriction of a graph.

## A shorter slope calculation

I considered dominating an opposite product by positive widths involving $1/m$. That is legitimate at a sufficiently divisible later level but premature on the original integral grid. Instead let $J=2\theta(x)$ or $3\theta(x)$. For $W+lJ$ the positive and negative first moments are convex in $l$ by the exact pencil. Powers of the same two sections give injections on the negative half-ray into two copies of the value at $W$, and quotient maps from two copies on the positive half-ray.

The signs of the two first differences are then forced since boundedness on each half-ray excludes the offending affine lower line. The absolute change of the sum is at most the increment in the difference $H-K$, the degree. Moving by three and back by two gives $5g(x)$ at a single integral step. This applies on every reducing event before multiplication by the inverse probability of that event.

For the balanced product of $2n$ copies, replace a row $x_\ell$ by its difference from the first $x$ plus the correction in the cube identity. On a cell of oscillation $v$ the differences cost $O(nv^2)$ in total and the correction $O((1+nv)^2)$. Independent signs then test mean deviation in units of $\sqrt n$. It is essential that the negative half of the product may be held fixed in two independent redraws of the positive half. This avoids presupposing a duality formula on the new slope measures. Taking $v\le1/n$ works, because one can obtain actual degree equality on each fixed positive cell first and sum with the original masses at the end.

The two old pure strict prefixes at a unary test are now the same event upstairs. Their common outer clear approximants let the comparison in 29/w-spectators (`teams/29/w-spectators.tex`) recognize the actual downstairs prefix as visible. At strikes with atoms the least prefix is needed. Giving away the whole equality level would not identify the same optimizer under passage to the cylinder. For each test $2e_i,2(e_i+e_j)$ one gets the reverse second moment bound by integrating the old call inequality and the conditional cross moment by the old degree equality. This rules out the quarter-turn example and gives $Q=I$ by the uniform inverse bound.

## The two choices in order

The first option I investigated was a common block diagonal cocycle. It is sound if the phase inputs are already available. Write $U_i=[X_i,Y_i]$ in two column blocks. The pair identities give $X_i^\top Y_j=0$ and $X_i^\top X_j$ orthogonal, so $X_iX_i^\top=X_jX_j^\top$. On independent copies equality of each projection entry forces its variance to be zero. These are fixed complementary spans. Only after choosing bases in them do the two square unary actions make sense. On an old measuring summand compute each using a fresh paired spectator. Commutativity on that summand, plus independence from the old occurrences in the product where used, is enough. Integrate errors over all summands before dividing by the full mass $p^q$ of a selected product.

The original operator construction in 24/horizontal (`teams/24/horizontal.tex`) uses the angular choice. Thus I pursued two ordered selections. The hard point is the second maximizing search. Selection uses a tensor with a **single** reference $B$ shared between both copies. A numbered cut in the old ambient $PB$ close in rank to a selected one need not itself be selected or recover its degree. Even naming every finite PP operation on a dense list does not solve this since a limiting rank representative may gain degree.

I used the first selected system at fixed outer indices before the outer shrinkings. At each source the programs on $PB$ permit structural operations, and an extra instruction to maximize a tilted call on the **whole** ambient at a differentiability point inside a specified interval. Whole ambient calls with references care only about the rank accuracy of earlier terms. The optimizer instruction produces a genuine constant selected output. This is the reason one can iterate a finite list of instructions under a fixed evaluator. Evaluating a new rank closure and its degree at every intermediate instruction would give a variable number of formula levels.

At the limiting selected system, use this instruction with weight $2p$ at a numbered reference within $p^{-2}$ of the given rational cut and strike within $1/p$ of $p$. Its objective differs from that of the true distance penalty, in the comparison of two cuts, by at most $(2+|PB|)/p$. This gives simultaneous rank and degree density by upper semicontinuity. The directed endpoint penalties then recover the interval values, and the two secants on either side recover both extreme optimizers. The construction in 23/separate (`teams/23/separate.tex`) gives a related order on jointly named parents.

## Aligning the measurements

An old vertical choice is diagonal in the inner displacement. A moving horizontal factor has two uses. For neutral rank comparison one can move it to a clear cylinder and transfer a preimage through the intersection of presenting upper endpoints. For the degrees of the two actual kernels one must retain the original representatives, translated line and all, until after evaluating the composite. Replacing the price by that of a clear cylinder would skip precisely the recovery problem.

Write $M(S)$ for the given vertical moment and $r_y,d_y$ for the horizontal base normalization. The two slot kernel degrees have a common part
\[
 r_y d(S)+|S|d_y-2r_y(M(S)+|S|n_y)
\]
and a signed part $-4\epsilon r_y A_S$. Exactness gives this before any phase formula. The two **upper** inequalities from the unrestricted measurements impose opposite inequalities on $A_S$. This recovers the phase average and then the grade statement by subtracting endpoint identities. Keeping the unit of every upper error until dividing by $4r_y|D|$ avoids an implicit assumption of a uniform lower bound on all positive grade ranks.

For the two prime comparisons I retained powers as words among the old ordinary and passive tests. Extrapolating continuity of a single fixed power through unbounded exponents could fail even for complex unit scalars. The prescribed size and support control is used before the choices. Beyond the present assertion the final comparisons still require the analytic ordinary input and the corresponding numeric lists. The exact scope is at **b11f:input** of the proof (`teams/11/placement.tex`).
