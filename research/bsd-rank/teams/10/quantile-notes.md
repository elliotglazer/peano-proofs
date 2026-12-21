# Quantiles and the mixed active tests

Working mathematical notes, version 1, 20 December 2026.

## What has to be fixed

There are three distinct quantifiers in the change from the active register to a mixed one.

1. The first charts for the Gaussian search have to be fixed before the scales.
2. The active terms called for by the incidence argument appear to depend on a mixed cut $Z$. Their use could require new first charts.
3. An external challenge $D$ can itself be chosen after the other tests. Part of the task is to identify which such choices a given finite menu actually supports.

I use the normalized convention $a=|A|$, $b=|B|$, $r=|Z|$ and $f_Z(D)=|Z\cap D^\uparrow|$. External tests against a flag $U$ use $f_Z(D)-F_U(D)$ with $F_U(D)=\int_0^b|U_y\cap D|\,dy$. A change of $D$ to $Y$ in this expression costs at most
\[
 f_Z(D)-f_Z(Y)+b|Y:D|.
\]
This is exactly the worst extra cost over the full flag domain. The most severe instance is $Z=D^\uparrow$. The cost then equals $b\Delta(D,Y)$. Thus no uniform substitution of an arbitrary challenge into a single old name can do better in general.

## The finite active tree

My first attempt was to cover the near-maximizers of $f_Z(X)+\delta d(X)-\alpha|X|$ by rank quantiles. This fails even with two active dimensions. A line $D$ can be the unique maximizer for $Z=D^\uparrow$ and $\alpha=1/2$. As the physical degree scale grows, there are arbitrarily many very cheap distinct lines. The rank of each one is identical, while their pairwise distances are bounded away from zero.

Instead I looked at exactly where the incidence proof needs optimality. Except for the two extreme strike comparisons, all uses are gains against a bounded number of explicitly constructible children of the current tuple. There is no need to locate the maximizer. The sum of the tilted objectives increases by a fixed margin on each rejected tuple. Its upper bound is absolute in terms of the active numerical data. Every possible gain comparison can be prepared in advance. A walk selected later on the actual incidences either stops or exceeds the upper bound in a bounded number of steps.

There was a gap in the first form of that argument. Merely comparing finitely many points does not give a pressure upper certificate for the whole first small strip at $R$. I inserted a separate ordinary distance optimization at each new node, independent of $Z$. Its deficit controls the whole price gap by the triangle inequality. A total deficit $\tau/8$ costs only $\delta\tau/8$ in the sum of the incidence objectives because $\delta R\ge b$. This is the same inequality that makes the individual clamped terms short in the ordinary matrix model. The outer ends stay fixed. At the missing first side one pays the real positive tail, and the missing last side has zero weight in the degree calculation.

The original tree changes one coordinate per comparison. The improved tree changes all coordinates together for one external challenge. Put $D_i=P_i\cap D$ and $Q_i=P_i+D_{i+1}$ for $1\le i<k$. The identities that make this work are
\[
 \sum_{i<k}(d(Q_i)-d(P_i))\ge d(D)-d(D_1),\qquad
 b|D_1|+\sum_{i<k}\alpha_i(|Q_i|-|P_i|)
       =\theta\sum_{i=1}^k|D_i|.
\]
The analogous inequality for $f_Z$ followed by $f_Z(D_1)\le b|D_1|$ leaves a single edge test using only ranks and differences of the parent and child degrees. At the later evaluation no intersection degree and no degree of $D$ is used in this test. Preparation still uses its ordinary proxy and degree bound. This correction permits a finite list of chain entries to replace the adaptive intermediate names even for a completely unrelated mixed competitor.

## A transport issue

After a change of presentation the old operation label may disagree with the operation applied to its images. Order implies that the transported meet is below the new meet. This is exactly the wrong direction for treating the two as equal. The simultaneous edge bound absorbs the excess with coefficient $b-\theta$. The two-line example at the end of the batch calculation (`teams/10/quantile-batch.tex`) attains this coefficient exactly. It was suggested by enumerating all maps of the three binary lines into themselves, preserving both endpoint ranks. The coefficient is charged on the sum of the excesses, with no factor equal to the number of nodes.

In a genuine projection $\pi(X)=(J+(X\cap T))/J$, the entire issue is the dimension of the part of $J$ in the sum of the two restricted inputs that is missing from the sum of their intersections with $J$. This vanishes for plain intersection restriction or when both inputs contain $J$. For a general ordered lift, retaining a single complementary pair with small common part for each requested test also suffices. The complement needs only a rank reading.

## Two directions of the quantile argument

For an unperturbed expression I use both rank representatives in each occupied bin and both ends of each height cell. This costs $1/q$ for a cut, or $3/q$ integrated for a flag before multiplying by the number of leaves. On an ordered lift, the two bracket traces suffice. No grading of the subsequent expression is needed merely for its distance to a bracket. The positions of the lattice operations matter. If they are performed after lifting then one can apply the argument on each leaf and use contraction on the output. This takes just $2s(q+1)$ chart tests for cut leaves from $s$ chains. If they are performed before lifting, use the two finite lists of expressions.

For positive additions one can keep the old lower bracket and apply the AE comparison to the late join with the upper bracket. This recovers a two-sided estimate even if the added spaces are unrelated to every preselected chain. The lower comparison on the late flag is then unnecessary. The sign of this perturbation matters. Intersecting a nearly full subspace with a small fixed plane can give any line in the plane, even though the upper estimate and the lower comparison on the whole space are both exact.

The individual level problem is separate. The identity lift on a plane already has flags whose integrated distance goes to zero and whose levels at a fixed atom are arbitrary fresh lines. Either use the integral, retain an estimate for the reference rank drop in a band, or choose a nearby threshold. A finite height grid of selectable endpoints works even for several tests needing the same threshold.

## Three ordinary witnesses per tested strip

The strip comparison is of special interest because it still seems to require a lower transfer witness for every ordinary spectator slope. The ordinary function of $z$ is $\widehat J_q(x-z)$. It is increasing, convex and $a$-Lipschitz. After clamping, the bound on $[-S,S]$ is affine on each side of $t$. Thus transferring just at $-S,t,S$ controls the whole interval by convex interpolation. It is important to interpolate the ordinary function before replacing it by actual active calls. An interpolation of the desired active function in the other direction would give the wrong bound.

Outside the interval, the negative side uses monotonicity and the positive side uses the Lipschitz constant. Writing $\widehat H$ for the ordinary spectator call and $v$ for the clipped score gives
\[
 \int v=\widehat H(-S)-bS-\widehat H(S),\qquad
 \int(v-t)_+=\widehat H(t)-\widehat H(S).
\]
The extra $\widehat H(S)$ cost has coefficient $a-|Q|$. Summing over adjacent pairs of the terminal chain costs at most $a$ times the call error at the selected strikes and $(kn-1)a$ times the maximum of the positive tail and the lower endpoint excess. This calculation tolerates different ordinary comparison lists at different arguments. They must each have the indicated estimates with the same actual spectator.

The agreement construction can use $P,Q$ exactly once each. Moving the scalar strike into the probability weights would unnecessarily increase the replication count. For $m$ hidden copies use $R_P\oplus R_Q$ twice. The normalized mixed overlap target is $(b|P|+|Y|)/2$ for $P^\uparrow\le Y\le Q^\uparrow$. A directed cover of $P^m$ by $R_P$ and of $Q^m$ by $R_Q$ gives the required overlap for every such $Y$. Both terms have the same direction. Only at the three active witnesses is a reverse incidence needed, and the sum of the two signed differences suffices. The coefficient budget is $62q$ for the agreement version. If literal old names are available the two generic terms suffice without agreement copies.

## Other orders of selection

For a fixed finite roster of ordinary weighted calls, choose one ordinary maximizing flag for each grid probability row. Its objective after removing the constant uses neither $Z$ nor the mixed readings. At a given instance the centered coordinate losses subtract the weighted loss, cancelling all degrees. A bounded iteration chooses a word in the fixed flags, and sorting all of its cells gives the answer. This can be performed beforehand on a grid of possible incidence vectors. The energy calculation of the unrestricted selector is unnecessary for this finite roster. The count of prepared words is independent of the number of spectator slopes. Their actual lengths may still be large.

A different finite list works in the arrangement model of the coupling argument (`teams/10/eligible-coupling.tex`). For a fixed $W$ the functions $f_i(D)-\xi(D)$ can be tested on a probability grid of the arrangements. Keep a single rejecting row at every grid point with a strict violation. This gives a finite roster that works for every later mixture. On a numbered domain a largest number of distinct positively witnessed grid points exists by existential induction. This is a non-effective existence proof for an unbounded domain. It gives no uniform elementary bound on the descriptions of the rows. An effective bounded numerical roster allows a direct search instead.

These two reductions have opposite dependencies. The first chooses active optimizers from a list of challenges. The second can choose challenges given fixed active answers and mixed arrangements. Using each as a premise for the other without an independent bound would create a circular definition. The tree construction avoids that circle when the external menu is fixed independently.

## Remaining application

The constructive result relevant to the upper direction combines the finite tree (`teams/10/quantile-tree.tex`), the simultaneous update (`teams/10/quantile-batch.tex`), the three-strike calculation (`teams/10/quantile-strips.tex`) and the copy measurement (`teams/10/quantile-copies.tex`). It leaves a bounded collection of ordinary product and lower active tests on the same realized positions. Ordinary coordinates can supply the active search boxes and short descriptions. The existence of the earlier joint price and grading data on every indicated register is a separate premise. In particular an initially unknown family of active cuts with bounded cost and unrestricted directions is not thereby reduced to preselected chains. The precise failures and their scope are recorded in the examples (`teams/10/quantile-obstruction.tex`).
