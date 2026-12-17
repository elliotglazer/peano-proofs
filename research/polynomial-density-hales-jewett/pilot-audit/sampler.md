# HP-10–13. Simultaneous tests and the arithmetic search

[Guide](README.md) · [First text](../root/first/binary.tex) · [Single profile](persistence.md)

## HP-10. One surviving sequence, lines 670–727 and 887–915

Assume (10). Necessarily $\sigma\le1/2$ by the range. Choose $r_0\ge\max(M,K_0)$, so every displayed $r!j$ is allowed for $r\ge r_0$. At fixed $r,L$ let $X$ be the real average on that progression and $u=-1/2-\sigma/2$. From $\mathbb E X\ge u-(1+u)\mathbb P(X\le u)$ and the upper limit of the finite average of the expectations, the lower limiting probability of the bad test is at least $\sigma/4$. This is uniform in the test, although the index of eventual closeness need not be.

Extract one subsequence on which every finite bit condition has a limiting mass. A finite condition is a number, with all joint masses subject to the same finite Boolean identities. In the pseudometric of mass of symmetric difference, taking complements is an isometry and intersecting with a fixed event is a contraction. Finite unions of the first $j$ names form a Cauchy sequence because the masses are bounded monotone and for nested sets the mass difference is their distance. This gives the union as a name, and intersections follow by complement. There is no need for a probability on all subsets of an infinite cube, or even for the existence of a particular point in every positive event.

In this completion every tail union at the first step has mass at least $\sigma/4$. Taking the decreasing limit gives the same lower bound for $E_r$. Doing this twice gives it for $F$. Suppose the current named event $A$ has positive mass and is an intersection of $F$, finitely many $E_r$ and finitely many bit events. Because $A$ lies in each tail union of the $E_r$, the finite partial unions intersected with it have masses tending to its own mass. Some finite partial union has positive intersection, hence some one term does. This permits adding $E_r$ with arbitrarily large new $r$. For each retained $r$ apply the same argument to its tail union of bit events. At stage $j$, add one new $r$, then one larger $L$ for **every** selected $r$. Updating only the newest $r$ would be insufficient. The finite conjunction of all selected bits has positive limiting mass since it contains the current event, hence occurs in a sufficiently late law. Select a finite pair there. All earlier tests persist for this sequence from their selection stages onward. After scalar extraction of its moments the inequalities still hold because they are closed. The inner limit of (6) at each chosen $r$ has real part at most $u$ by the unbounded sequence of corresponding $L$'s. The outer limit then has the same bound. This contradicts HP-09. This step uses the existence of **both** limits for a single profile and no uniform rate.

## HP-11. Independent finite elimination argument, lines 729–774

For each trial $K$, iid sample $p$ vertices as the uniform finite model. Indices of samples inside this new list collide with probability at most $\binom K2/p$. Conditional on distinct list indices, the vertex values still have exactly the original iid law, including possible equality of values. Thus averaged moments differ by at most $2\binom K2/p$. Rounding complex coordinates inside the closed disk by mesh below $\eta/(8b_K)$ costs less than $\eta/4$ by telescoping at unit modulus. This gives the stated coordinatewise approximation by a convex combination, with **one common combination for all the coordinates**.

The paper's squared-distance minimization has an elementary rational alternative. For finite real moment vectors $x^j$ from the rational test grid set $y^j=x^j-a_0\mathbf1$. Test
\[
 \sum_j w_j y_i^j\le0 \quad(\text{all }i),\qquad
 -w_j\le0,\qquad -\sum_j w_j\le-1.
\]
Feasibility gives a weak convex combination after scaling to sum one. If infeasible, eliminate one variable at a time. Keep zero-coefficient rows and all pairs of opposite-sign rows scaled by positive rational factors and added to remove that variable. This is exact because every lower bound must be at most every upper bound, with a rational lift available even in a tie or a one-sided system. Track each new inequality as a nonnegative rational combination of the originals. Infeasibility yields $0\le-a$ with $a>0$. Its multipliers $p_i$ on the first family and $q_j$ on the second satisfy
\[
       \sum_i p_i y_i^j=q_j+a\ge a\quad(\text{all }j).
\]
Thus $p$ has positive sum, and normalizing it gives a rational probability strictly separating all columns above $a_0$. This proves termination of each trial by finite arithmetic alone. It also verifies the paper's derivative conclusion without a new compactness argument. If all trials were feasible, the rational witnesses at increasing $K$ would give (10) with $\sigma=\eta/2$. Hence some trial separates. The error of replacing the grid by the arbitrary finite pair is below $\eta/2$. For a larger requested $\eta$ use a smaller one below one.

## HP-12. A progression that defeats a weaker uniformity argument

The following obstruction is to the tempting proposal to take a **single long uniform progression** $s,2s,\ldots,Ls$ independently of the matrices. Even $s$ a large factorial does not fix it. Let vertices be $0,1$ with equal probabilities. Set $D=sL$, write $\mathrm i^2=-1$, and take
\[
 W(u,v)=(-1)^{uv}\exp(-5\pi\mathrm i/D^2),\qquad
 v(u)=\mathrm i^u\exp\bigl(\pi\mathrm i(3/D-5/(2D^2))\bigr).
\]
For the count $m$ of sampled ones the unrotated product is $\mathrm i^{m^2}$. Its expectation is $(1+\mathrm i)/2$ because the parity is fair for every positive sample size. Combining the two rotations gives
\[
  t_{sj}=\tfrac{1+\mathrm i}{2}\exp(\pi\mathrm i\,u(j/L)),\qquad
    u(x)=3x-5x^2/2 .
\]
Thus the real part is $-\cos(\pi(u(x)-3/4))/\sqrt2$. Put $z=u-3/4$. On $[0,1]$ one has $|z|\le3/4$ and direct integration of the polynomial gives
\[
 \int_0^1 z^2=1/16,\qquad \int_0^1 z^4=1403/80640.
\]
The elementary bounds $3<\pi<\sqrt{10}$ follow from the alternating cosine series at $3/2$ and $\sqrt{10}/2$, respectively, through degrees six and eight, and strict decrease up to 2. For $|y|\le3\pi/4$ one has $y^2<6$. The alternating estimate through degree six gives $\cos y\ge1-y^2/2+y^4/30$. The integral of $\cos(\pi z)$ is therefore at least
\[
  1-\frac5{16}+\frac{81}{30}\frac{1403}{80640}.
\]
The right-endpoint average differs from the integral of the real part by at most $6/L$, using derivative bound 12 and integrating the error on each interval. Since $\sqrt2<99/70$, for **all** $s\ge1$ and $L\ge1024$ this gives
\[
   \frac1L\sum_{j=1}^L\Re t_{sj}
     \ \le\ -\frac{130133}{253440} < -\frac{51}{100}.
\]
The margin also admits rational disk approximations for every fixed $s,L$. This control shows that the infimum cannot be inserted inside the two limits in (6). It poses no problem for the actual finite sampler, which can mix sizes in other ways. [pilot.py](pilot.py) checks the polynomial moments and rational comparison exactly.

## HP-13. PA implementation, lines 797–915

I interpreted all “fixed” integers of HP-06–11 as numbers of an arbitrary model of PA. No argument bounds the support size or the eventual index by a standard numeral. The grid, affine eliminations, finite probability sums, rational conditional probabilities and the search trial given $K$ use ordinary finite arithmetic. The comparison at an irrational score or phase belongs only in the proof of termination. Equality, ordering, eventual closeness or infinite order of named phases are arithmetical tests. Division by a nonzero scalar can use the first positive rational lower bound on its modulus. Finite sums and products use accumulated error bounds. Elementary exponentials and square roots need only the series and bisection stated in the paper. The cyclic list of roots used in finite Fourier orthogonality has the distinctness and degree bound of lines 824–838. Every character calculation used above reduces either to those coordinate geometric sums, the expanded positive character combinations in HP-06, or group translation. No structure theorem on an infinite compact group is used.

For the simultaneous compactness steps, test arbitrarily late occurrences of **any** finite tuple of dyadic conditions by one predicate in the given sequences. Refine to smaller cells on the first $l$ coordinates, breaking boundary ties by a fixed convention. A cell visited arbitrarily late has an arbitrarily often visited child, since otherwise one could take a finite maximum of their last-occurrence bounds. This argument uses induction for the fixed formula and remains valid when the number of children is internally large. The resulting index sequence and limits are arithmetical relative to that one predicate. Monotone limits and upper limits can similarly use rational cuts. For an internally finite list of convergent coordinates, simultaneous error estimates follow by taking a finite maximum of individual thresholds at precision divided by the list length. The same rule applies to positive class weights and separation minima. One may therefore retain all labels of positive limiting weight, including arbitrarily small such weights.

All group sizes, support indices, products and label relations remain numbers. The maximization in HP-06 ranges over a **number predicate** on a bounded interval. The subsequent compactness steps apply a fixed number of times to whole arrays, including the finite but variable label and character lists. In HP-10 the limiting bit algebra is one table indexed by finite conjunctions or finite Boolean formulas. For a countable union, take the first partial union such that every later mass differs by less than the requested tolerance. This is one predicate relative to the preceding names. The finite partial union itself is approximated to the remaining tolerance by distributing the error among the named entries. The definitions of $E_r,F$ need just four such countable layers. The subsequent recursion tests positive mass of finite intersections of names from these fixed layers. It never adds a new layer for each chosen index. These are precisely the distinctions permitting substitution of a fixed list of defining formulas into induction on the lengths of the state lists. The resulting PA claim concerns the rational inequalities and primitive tests with the quantifiers at HP-01. It does not assert a primitive recursive bound on the sampler search.
