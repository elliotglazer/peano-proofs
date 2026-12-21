# Working notes on the simultaneous lift

The source is the local I (`I.tex`), principally lines
27128–27230, with the height construction at 26243–26368 and the
change of degree at 32002–32022. The proof I want has to work with
a finite list inside a model of PA. This permits arbitrarily large
numerical lists and trees. It does not license transfinite iteration
of the operation of choosing the old maxima.

## Where minimization can change

Doubling an assigned bare register takes a centered point to its
tensor square at half the price unit and inverse square-root distance
scale. A product of centered points remains isometric because the
pair distances add in square. On the complete flag space a cut is
an indicator. The product of two cuts has score equal to their
logical conjunction, whereas a tensor of flags has score equal to
the sum. Thus one must carry points, and one must realize graph
cuts again at the new units. Requiring equality of the cut under
the point transition would be an extra, generally false, invariant.

Even if every old price were unchanged, it would still be possible
for the infimum of a problem to drop on a larger carrier. If the
chosen point becomes a reference in the next problem, separate
selections on the original carrier do not fix this. The source uses
stabilization in a long union. I first treated the replacement of a
single numerical variable in an arbitrary *finite dependent list*.

Write each requested minimum as $F_i=c_i+D_i(X_i)+\|X_i\|^2/2$,
where the correction depends on earlier free variables through
their points alone. Propagate bounds on the references and choose
independent boxes on the free variables. The bound
$F_i\ge c_i+\|X_i\|^2/2-A_i\|X_i\|$ makes every competitive
choice lie away from the upper faces. A finite backward recursion
gives positive weights with
$2\sum_{j>i}p_j L_j\le\eta p_i$, where $L_j$ bounds the absolute
value *throughout* the box at $j$.


I minimize this single scalar to a small mesh error on a stable
interval of the test penalty. If I vary variable $i$, the later
free points remain marked and I recompute their references.
Changing the carrier is allowed because the already named action
indices are disjoint from the private indices used in a candidate.
The reference on the earlier coordinates consists of repetitions
on later private bits. A transfer by a permutation moves the
challenge itself. It does not change the set of all challenges.
The accumulated change of earlier price terms is at most
$\rho\sum p_i$, fixed below $\eta\min p_i$. This is the reason for
reserving price error in each variable's *own* units. Bounding a
single error after passing to a large common carrier need not be
uniform.

## Spectators and the size of the finite group

A finite spectator placement can be repeated a numerical number
of times. Two disjoint placements on the repeated supply are an
independent renaming of two disjoint supplies in each copy.
The square-distance sum cancels the rescaling. Any two placements
are compared through one disjoint from both, giving a factor two
even for arbitrary permutations of the new copies. For the
selected variable, average with its disjointly renamed copy.
It sees the same list of references placed off both supports.
Strong convexity saves $d^2/8$. The objective comparison then
forces small displacement.

In the finite projection argument I initially used the first
successful number $j$ of bits for the named action. But the name
would then have a variable finite group, potentially changing at
every later precision. Take $J$ fixed in advance from the orbit
energy estimate. A small step at some $j<J$ gives the crossed
construction. For $V=v_j$ the list of swapped pairs
$V[A,B_l]\otimes V[A_l,B]$ has a split running mean, because
the two supports are disjoint and fixed as two lists. The
unswapped list has mean within $R/\sqrt r$ of $V$. Moving each
of the resulting factors while holding its companion fixed
gives the displacement bound for that factor. Each running
interpolation uses copies of a priced input with origins, giving
individual rough caps.


The larger $J$-bit orbit has energy no greater than distance
squared to any competitor split on a later carrier. Interchange
the block of bits with fresh ones on which that competitor is
repeated, moving the relevant spectator copies as well. The
old orbit is unchanged up to relabeling. Apply this also to the
successful split near $v_j$. Its distance controls $E_J-E_j$,
which in turn controls $d(v_j^+,v_J)^2$. This justifies naming
the whole group in every later request.

For a priced split product I needed a sharper estimate than the
two rough individual caps. Attach the product by the squared
distance penalty before moving any spectators. The accuracy
for this attachment depends on a prospective right endpoint,
and can be chosen before selecting the left endpoint. Split
the cap by lower witnesses for the two factors on the same
mesh. Raising the witnesses to a common multiplicity makes
their test penalties add. A small displacement required for
repositioning a reference is only an error in the final
distance calculation. Requiring this displacement to be tiny
compared to the price penalty would create a circular order
of choices.

## Level choices, closure and the tensor problem

An atom exactly on the chosen threshold can give two very
different cut representatives when two almost equal flags
are renamed. A metric approximation alone cannot license
that cut. I choose a band of width $w$ with bounded ratio
of price plus $\lambda$ times rank drop to width. Its rank
drop is at most $Cw/\lambda$. Move inwards by $\kappa w$
at both ends. A finer band inside gives the necessary price
on a normalized clip. Its distance to its upper indicator
can be made arbitrarily small using this inner subdivision.
Meanwhile the squared discrepancy under a renaming at
distance $\xi$ is at most
$2Cw/\lambda+\xi^2/(\kappa w)^2$. Indeed either score
belongs to the outer band or the scores differ by at least
the margin. This last bound is independent of the inner
subdivision. It can be sent backward through the whole
finite list before any penalty is set.


The final price is the lower closure of the selected nominal
prices. For finite height one can approximate simultaneously
in distance and price, also on a finite chain by clipping,
choosing indicators and sorting. Lower semicontinuity forces
each sorted price to converge since sorting cannot increase
their sum. Thus weak grid inequalities suffice. A cheaper
approximation to a product need not be a split approximation.
To get exact tensor addition on states, I included three
squared-distance problems on a split reference and its
factors. Their values add by the split objective comparison,
so $E_n(x\otimes y)=E_n(x)+E_n(y)$ for
$E_n(x)=\inf_z(h(z)+n d(x,z)^2/2)$. A uniform bound on
these values forces competitors to converge to the target at
speed $O(n^{-1/2})$. This recovers the full extended-real
height by increasing $n$.

At a fixed Gaussian threshold, use the ambient comparison for
$tH+d(-,Gx)^2/2$, then include one lifted local reference
in the price. Scaling the competitor to infinity gives a
support inequality involving the two pairings. The conditional
mean from the Gaussian pair law integrates to the density
times the covariance, giving the threshold lower bound.
The integral of the upper excess is zero. A positive excess
would persist on a whole threshold interval by lower
semicontinuity. The same argument for the local charge
uses continuity and the two integrable Gaussian tails.

## Repricing and the second selection

The degree realization can decrease the old price. The direction
of this inequality suffices for old cost upper bounds, but leaves
a problem for an already chosen minimizer. A first attempt was
to carry the finite lower witnesses through the lift. Their
auxiliary lengths, score ranges and test supports can escape as
the penalty tends to zero. Passing their upper caps to a limit
does not pass the lower witness. Another attempt was exact
successive lexicographic minimization on all marked diagrams.
A procedure with a new real optimum used as an oracle for
the next feasibility predicate has no fixed arithmetic
complexity from that description.


The repair uses a separate mark for each precision and records
only a rational ceiling at that precision. If the least feasible
mesh ceiling is $b$, any candidate feasible with the *earlier*
record has objective at least $b-\eta$. All later choices
only require this mark with its recorded upper bound. In a
final proposed cheaper system one forgets later marks, includes
the cheaper point as a new input and applies the first lift.
It gives a realization satisfying exactly those earlier
observations, since they involve the centered operations and
the original cap numbers. The candidate now has a Gaussian
tail, so it is eligible in the original compact search. This
compares against all old ambient competitors after the degree
change. It does not require passing a single lower witness
through the limit.

The compact search itself uses a universal table of distances
between named expressions with bounds on every term. On each
bounded generic term put a finite chain for every requested
mesh, with nearby step flag and the exact two-chain identities
on named chains. The membership of a weak level is not
imposed by a closed condition at a varying atom. Approximation
in the metric suffices. A ramp value $u$ loses at least
$u(1-u)$ when its slope doubles at fixed weak threshold, so
the decreasing ramp limit is an indicator. For local
observations use the bounded-window cylinders of
b10:teval (`teams/10/translation.tex`). The full local spaces
are retained outside the tight part as metric spaces.
Branches on disjoint registers use the same evaluation for
conditional convolution.

I use the original action names on factor labels and add a
fresh group by reapplying the first lift to an affirmative
table. The orbit objective lower bound is a closed family of
comparisons with all finite running interpolations. The
finite orbit estimate shows that these give comparison with
the true mean. At a projection choice I take a mesh minimum
over two marked factors first. The actual projection in the
next lifted space has bounded component costs by convexity
and tensor equality and may be substituted at that prefix.
Consequently the old pair is still close to the projection.
This is why groups for a requested precision can be fixed
while all subsequent symbols remain free.


Every additional arithmetic stage names only a finite
declaration of symbols and inequalities. Its validity uses
the same predicate that all levels of the compact feasibility
tree are nonempty. PA induction proves existence of any
finite record of these choices. The paths showing individual
extensions are discarded. The whole union has a path by
the same tree criterion. One final lift gives the wanted
Gaussian factors. The chosen state spaces are the metric
closure of the marked expressions within this last lift.

A final precaution is that admissibility of an alternative
price $P$ does not by itself assert strong convexity.
For a given competitor I adjoin its proposed cap and the
old minimizer cap, and keep the entire earlier list. On
the fixed generated system I can select an arithmetic price
by b08:price (`teams/08/realization.tex`) and relax by b08:register.
All its finite bounds are admissible with the former list.
The mesh comparison therefore fixes its minimum, allowing
the strong convexity inequality on the individual competitor.
This gives the additional squared-distance term in the
proof. It also justifies multiplying a proposed cap by
an integer in the Moreau calculation. Applied to an indicator
competitor and the old minimizing ray, the Gaussian pair
calculation recovers exactly the price of every threshold.
Pointwise agreement cannot be deduced from agreement of
layer integrals alone.

For the application to b11r:layers (`teams/11/realization.tex`),
the preservation of the local test lattices and exact new
degree on each finite grid provide the admissibility of the
alternative price. Thus the proof covers old flags, including
ones of infinite previous price. It does not exclude a
competitor in some wholly new metric extension. Additional
input is required if one wants all old prices on unassigned
ambient cuts or arbitrary new arrows. The common assumption
on the original mixed products is also substantial. A
collection of disconnected numerical examples passing their
own variable tests would not prove it.

