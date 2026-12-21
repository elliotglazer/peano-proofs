# Working notes on a single price for the active upper inequality

All ranks below are additive dimensions, with the chosen normalization. A degree has the sign opposite to cost. Let $a,b$ denote the active and unmarked ambient ranks. A mixed predicate $Z$ has rank $r$ and incidence profile
$$
 f(D)=|Z\cap(D\otimes B)|.
$$
The initial problem was to dominate its degree after adding positive intersection rewards from arbitrary active predicates. The mixed predicate can be unrelated to the visible masks. The old strategy first converted the profile into a weighted active flag, then asked for unmarked strip inequalities on each of its steps. This raised a question about producing the whole upper bound from finite readings on the ordinary system.

## 1. A diagnostic example

An obstruction should preserve *all* ordinary rank data, even the exact lower sets of all product grids. The first attempt was to decrease cost just on the plane of invertible rational $2$ by $2$ matrices together with zero. That attempt destroys submodularity on one-dimensional extensions. The needed repair propagates the decrease to its entire lower and upper stars.

Use $U=B=\mathbb Q^2$. Let $L$ consist of the matrices with columns $(x,Jx)$ for a rotation $J^2=-1$. For $K=U\otimes B$ the following two costs coincide on every grid in $K$,
$$
 c_+(Y)=|Y|/2+1_{Y\ne0}-1_{Y=K},\qquad
 c_-(Y)=|Y|/2+1_{Y\not\le L}-1_{L\le Y}.
$$
Every nonzero proper grid contains a rank-one vector and misses some vector of $L$. The two indicators have the right submodular signs. The minus cost is zero on $L$, and the plus cost there is two. The top cost of $K$ is two in both systems, which is appropriate for a strip but gives no comparison with a neutral active ambient.

To obtain neutrality adjoin a single coordinate to $U$, giving $A$, and write bars for the quotient by $U$ or $K$. Set
$$
 c_A(X)=1_{X\cap U\ne0}+2|\bar X|-3\,1_{X=A},
 \quad
 c_B(H)=1_{|H|=1}/2.
$$
The full mixed cost is
$$
 c_\pm(W\cap K)+2|\bar W|+c_B(\bar W)-3\dim V(W),
 \quad
 V(W)=\{y\in B: A\otimes y\subset W\}.
$$
When replacing two cuts by their join and meet, the inside layer can gain rank at the expense of the outside. The inside increments are at most $3/2$, the outside increments at least $3/2$. This pays exactly for the discrepancy. The maximal cylinder term is supermodular before the minus sign. In an early estimate I overlooked the possibility that $V$ jumps by both dimensions at a single hyperplane extension. Binary subspace enumeration exposed this. A hyperplane defined by a rank-two functional need not contain any nonzero whole active cylinder. The safe absolute increment is $13/2$, so seven suffices as a common price cutoff.

On any product grid written $C\otimes B+D\otimes H$, $C\le D$, $\dim H=1$, the cost is
$$
 c_A(C)+c_A(D)+(\dim D-\dim C)c_B(H).
$$
In particular all grid values are ordinary. For the minus system and the mixed predicate $L$, the active strip $[0,U]$ at $u=-1/2$ with spectator strike zero misses by one. On the whole ambient the reward $2|X\cap U|$ and strike $3/2$ give active maximum zero and mixed value one. In contrast the plus cost is invariant under spectator signs and permutations, so a largest maximizing cut is a cylinder.

Both systems also have identical ordinary distance prices at every cylinder and every nonnegative price. Indeed for a proper nonzero $Y\le A$ the active minimum of $c_A(X)+p\Delta(X,Y)$ is $\min(c_A(Y),p)$. At distance at least two from the mixed cylinder nonnegativity suffices. The complete list of distance-one cases in the draft proves the matching lower bound. At $Y=U$ the added scalar cost $|X|/2$ separates the two systems. This explains why merely supplying all the single-copy *unshifted* distance measurements leaves a genuine gap.

Putting every degree equal to zero on all other words preserves every lower grid inequality by telescoping the degree factors over row and column prefixes. It also preserves permutation identities and ordinary unmarked semistability of all powers. A stronger exact grid input on the second power is different. Both lifts of $L$ have rank four and their intersection is the two-dimensional image of $(x,Jx,Jx,-x)$. The join of rank six must have cost zero. On meeting with a line cylinder and using ordinary grid equality, one finds a spectator cut of dimension two whose cost contribution forces at least two in a term that costs at most zero. This gives a small test of the strength of the word assumptions.

## 2. The exact scalar and the order of choices

Fix a nonnegative slope budget $L$ for the rest of the notes. Extreme active rewards have score $L(2|X\cap D|-|X|)$, including $D=0,A$. Every positive sum of intersection rewards at strike $s$ with $s\le L$ and $\sum l_i-s\le L$ is a convex combination of these. This normalization keeps the total coefficient bounded even when the number of named predicates grows.

Take the unmarked decreasing score list $z(y)$ in spectator mass coordinates and one decreasing active flag $U_y$. Set
$$
 G(U)=\int (d_A(U_y)+z(y)|U_y|)\,dy,\quad
 q_D(U)=L\left(\int |U_y|\,dy-r+2f(D)-2\int|U_y\cap D|\,dy\right).
$$
The proposed single number is
$$
 \Pi_L(Z)=\sup_U (G(U)-\sup_D q_D(U)).
$$
The maximum price controls incidence and rank in one direction. When $Z=P\otimes B$ the worst test is $P$ itself, since
$|P\cap D|-|X\cap D|\le |P|-|P\cap X|$.
Thus the quantity is exactly a sum of ordinary active distance prices, one per spectator score. For an unrelated $Z$ using a guessed active target in place of this supremum can miss a later charge.

The dual lower envelope is over ordinary probability tests $\pi$ on references,
$$
 \int H_{A,2L\sum\pi_D|\cdot\cap D|}(L-z(y))\,dy
                 -2L\sum_D\pi_D f(D)+Lr.
$$
For a given test independent active near witnesses can be sorted by meet and join. The total degree and each incidence can only increase, with rank moving toward the larger unmarked scores. Thus taking one *flag* still gives the weighted optimum. The immediate inequality is that $\Pi_L$ is at most this envelope.

A direct minimization over the probabilities would iterate a universal assertion about an unknown upper optimum. The repair uses the finite traversal and weighted tests of the local Horizons manuscript. Carry a rational value $v<G(U)-B_*$ for the lower target $B_*$. Only $q_D(U)-v$ enters the later decisions. Clip the search by taking $|v|\le R=2Lab+2$ on weighted replies. This costs nothing because $q_D$ already lies in $[-2Lab,2Lab]$. No bound on the absolute cost of an arbitrary active witness occurs. A witness passing all these tests within $\tau$ proves the lower estimate for $\Pi_L$.

There is a purely lattice midpoint calculation. For two chains, the successive intersections form a grid of nonnegative masses by second differences. The join for a lower set has the sum of its masses by modularity. Interleaving two flags and sorting gives exactly the average on each cell, with no common coordinates needed for a third cut. Incidence with any third cut obeys the required inequality by the comparisons themselves. Energy is
$\int 2y|U_y|\,dy+v^2$.
It drops by one quarter of the squared distance. A separation of the losses by more than $\tau/2$ gives a decrease greater than $\tau^2/(16K^2)$ with $K=1+3L(1+a)$.

With $C=b^2a+R^2$, choose
$$
 h=1+\lfloor16CK^2/\tau^2\rfloor,\qquad
 N=1+\lceil16hR/\tau\rceil .
$$
The tree asks for simultaneous replies on lists of length at most $h$. At a leaf use the positive parts of cumulative deficits for the weights, rounding to denominator $N$ and spending at most $\tau/8$ on the weighted score. A power of two at least $64hR^2/\tau^2$ bounds the number of rounds. The weighted square sum makes the mean pass every leaf test. If no one flag passed the full domain, obtaining a rejecting test after each left child and supplying it to the right child would make the energy negative at the root. Every step uses positive evidence. With enclosed ranks the extra strict margins and an energy table at known accuracy are sufficient. This is the reverse inequality without an assumption about coding a minimizer, even for internal list sizes.

For the bad mixed plane in section 1, at budget $3/2$ the optimal price expression has value $-1$. The flag which takes the active plane for one unit of mass then zero has no incidence penalty and integrated degree $-1$. The two weights $2/3$ on that plane and $1/3$ at zero certify the matching upper bound. The least required addition to the active upper inequality is exactly one. This pinpoints what is missing from tests of individual cylinders.

## 3. Encoding a probability test by one moving subspace

The first idea was to take a direct sum of targets with multiplicities. The obstruction is already visible for two opposite preferences. The maximum in the ordinary sum can pick two different optimizing cuts, making the ordinary upper comparison too weak. The missing term measures agreement of the copies.

Use two registers of $N$ copies, the two pure summands and the graphs of the identity, diagonal matrix with entries $1,\ldots,N$, and cyclic permutation. For the cut $W$ let $P$ be its rank outside the sum of its two pure parts and let $R_g=|W|-2|W\cap\Gamma_g|+P$. The extra $P$ corrects for an arbitrary relation. Writing $A_1,A_2$ for its pure parts gives $R_g\ge\Delta(gA_1,A_2)$. All penalties vanish on a repeated cut. With $J=P+\sum_g R_g$ both invariance defects on the first pure part are bounded by $J$.

Intersect the first pure part with its first $N-1$ positive diagonal translates. The rank loss at each step is at most $J/2$, since the current intersection lies in the immediately preceding translate. Inverse powers recover the individual components by Vandermonde inversion. Under cyclic permutation the sum of successive component distances is at most $NJ$. Comparing both paths around the cycle gives a common cut $X$ with
$\Delta(W,X^{2N})\le N(N+1)J$.
Use it only to compare ranks. For degree, project $W$ to its successive axis grades $W_i$. Their total degree is an upper bound and $\sum\Delta(W_i,X)$ is at most the previous distance. Changing from the block score to the averaged score through $X$ costs at most $2LN(N+1)J$.

This gives an exact agreement penalty $M=2LN(N+1)$ independent of any height of $X$. Its generic expansion has one moving coefficient $2L$, two coefficients $4M$, three coefficients $2M$, and scalar rank coefficient $-L-7M$. It fits the old mixed comparison with reserved local terms at the given ordinary coordinates. The further cut is the actual repetition of $Z$. The only ordinary approximation needed in this argument is on the designated active references. There is an alternative when the ordinary measurements accept a changing menu. Apply them directly on $Z$ with at most $h$ distinct references and total coefficient $2L$. This avoids both the agreement penalties and the repeated-term lower certificate.

## 4. Bounding the ordinary product without a tilted tensor theorem

For a complete unmarked spectator flag let $m_i$ be the successive degree increments per unit of rank and $z_i$ the assigned slopes. Grading any mixed competitor on this flag gives active projections, and the degree bound follows from one full-prefix grid cell at each step. Subtract the bottom cylinder *before* changing the coefficients. On the strip $P\le Q$ the positive excess
$$
 T_\kappa=w\sum_i(m_i-z_i-\kappa)_+
$$
is multiplied by $|Q|-|P|$. It is therefore paid only once over a whole partition. The rational example above realizes the entire error for every spectator flag and every $0\le\kappa\le1/2$.

In ordinary adelic coordinates one can refine the spectator slope flag from the top down. At a remaining prefix $W$ inside a semistable step of slope $z$, the average degree is at most $K_0z$. Apply the integer-box argument to $W^*$ and use the kernel of the small covector $f$ for the next prefix. The line quotient has degree $h(f)$, since the norm of a vector of value one is the reciprocal of the dual norm. This gives upper increment
$$
 z+\frac{\log(2\dim B)+\log|\Delta_F|/[F:\mathbb Q]}{2K_0}
$$
up to arbitrary strict slack, on every step. The active factor dimension is absent. The refinement is chosen once before seeing the mixed predicate. In particular all weighted tests in the selector use the same factor and metric.

I checked separately how to select an exact ordinary slope flag without repeatedly maximizing an unbounded numbered family. A finite-height lattice of height $h$ admits no long list whose successive terms strictly beat all depth $h(h+1)/2$ meet and join expressions in the preceding terms at their respective strikes. At decreasing strikes a block leads either to many joins strictly improving inside an interval of smaller height, or to a meet strictly improving the first term at a smaller rank. This gives the bound $(F_h-1)^2$, $F_0=1$ and $F_h=(1+F_{h-1})^h$, after the two monotone subsequence tests. If a finite supporting list did not exist, a checked prefix of this many strict improvements could be extended once more. No primitive recursive bound on the codes of maximizers follows. Continuous ranks cannot be treated by rounding this argument.

For the measured old predicate language with rational shifts one cannot infer the small covector inequality. Three distinct line shifts of weight one in a rational plane give degree three on the top and at most one on any line. A fixed flag still gives an exact additive allowance $T_0$. In a different approach use the area construction on the incidence profile of the mixed predicate against rational spectator cuts. Retain the local flags for which a common basis is available on each induced interval. On each block of omitted increments $c_i$ the discrepancy from replacing projected ranks by their mean is bounded by the active width times the sum of $(c_i-\bar c_{\rm block})_+$. Replacing the block means by a single global mean here can underestimate the loss. For blocks $(1,0,0)$ and $(-1,0,0)$ the two positive spreads add to $4/3$ and the global spread is one. The safe global bound is
$$
 \frac1m\sum_{i<j}|c_i-c_j|.
$$
Split the absolute differences at all thresholds. The coefficient within all blocks is $\sum n_j(1-n_j/m_j)$, at most $n(1-n/m)$ by the square mean inequality. Omitted places are paid separately. This leaves all generic rewards on the spectator as well as on the active side.

## 5. Index changes and other repairs

A finite old degree at index $n$ need only obey
$d_{n+S}(X)+d_{n+S}(Y)\le d_n(X\cap Y)+d_n(X+Y)$.
Sequential sorting would pay for every comparator and could exhaust a large index. Two nested chains suffice at each merge. Concatenate the first with the reverse of the second. Each cell of their grid now carries a cyclic interval of ones. Compare opposite positions and apply the same operation to each half. The larger half is either full or the smaller half is empty on that cell. This sorts in $\log_2 m$ parallel layers for total length $m$ a power of two. Each layer needs one index change. Only the two chains being merged need the lower-set grid, even if the original witnesses do not belong to a distributive sublattice.

Let $p=\lceil\log_2 m\rceil$ for the initial spectator mesh and $k$ the binary logarithm of the number of weighted rounds. Initial sorting with zero padding followed by the leaf and outer midpoint merges costs
$$
 J=S\binom{p+k+h+1}{2}.
$$
The bound counts a path. Both children use the same range of indices. On the old language with a rational spectator of dimension $b$, the separate projection charge is $J_0=(b-1)S$. The resulting flag at $n$ controls the mixed degree at $n+J+J_0$. To work at the same index first raise whole near optimizers with bounded certificate. Raising the cost of an arbitrary chosen mixed predicate directly would require a bound the construction does not have.

Two further repairs are useful with different inputs. Cheap ordinary spectator sign graphs allow simultaneous splitting by pairing each translated cut with its sign change and taking meet and join. One can measure a graph at one higher distance price and pay endpoint tails. This avoids an arbitrary mixed price query. If pure unmarked powers have the needed exact no-positive-subdegree bound and active ranks have a gap, a second descent works after measuring the flags through first rank descents. The second accuracy pays the previously unknown heights on agreeing descents. The fraction of changes is bounded by the sum of the two rank errors divided by the active rank unit. That division prevents an unrestricted use on continuous ranks. The one-flag selector avoids this issue given the actual weighted comparisons.

## 6. Scope of the active return

The ordinary-coordinate argument starts with the same height-controlled references and congruence tests as the mixed pressure result. It covers unrelated competitors satisfying these tests, in particular without taking an ordinary approximation of the competitor itself. It does not show that an arbitrary new paid local predicate has an ordinary name. The old rational-copy argument needs the actual ordinary projections and window bounds on that numbered tape. Neither construction identifies a second independently measured register with such a rational sum of copies.

The sharp deficit and the plane example make the order of implication testable. Separate finite readings, all grid equalities at the first product, and every first-copy cylinder distance price leave room for a positive deficit. The stronger sufficient measurements in the draft each close a stated case. The converse formula for the price is a characterization and cannot itself stand in for the ordinary measurements in those proofs.
