# Mathematical working notes on the ordinary output

These notes concern the lower comparison at positive order. The proof (`teams/11/landing-audit-proof.tex`) records the arguments. [The edits](landing-audit-edits.md) give line-specific substitutions. I used the frozen twelfth revision for all EQ references.

## Following one axis through the constructions

The potential failure is the passage from a positive mass estimate in the selected real system to a choice in the original arithmetic. I separated four objects that can otherwise be mistaken for a point on the equation.

* A box on the augmented blank and an old blank–active box determine a summand. A pair of matrices in the support gives a uniform score estimate on that summand.
* The marked column on the auxiliary curve is obtained by evaluating a degree-four linear system. It acts on the common starting fiber at parameter zero. Its entries need not be scalars.
* The retained coordinate on the target curve is a signed grid from a strict quotient on the linked product. The return from that grid is a positive call on one horizontal position. Its optimizer need not be a line.
* The point in the conclusion is one of the fixed zeros of a binary form on the target curve. This is the first point in the deduction whose ordinary coordinates have to pass the rationality test. The proof of that test uses a local equation on the same cut at its preselected prime.

The common blank is needed in the variance calculation, where the error against a unary indicator is bounded by the square root of twice its mass divided by the repetition count. Thereafter every product uses separate blank factors. Conditioning once on a shared blank and then multiplying conditional masses without introducing separate copies would be unjustified. In particular one cannot replace the old event by an independently sampled matrix with the same law.

## Cell boundaries and mass

A largest half-open cell can have a support value on an excluded boundary. The diameter estimate still holds on the closure, but a literal claim that this value lies in the event requires another step. Take larger external coordinate bounds, avoiding walls forced by the entry bounds. For the internal continuity faces of the chosen cells, take strips with total probability below one quarter of the chosen joint mass. There is a box strictly inside the original faces retaining more than three quarters of the joint mass. Subdivision in that smaller box supplies a support value in the original cells. The full original box still supplies the integrally split measurement.

At mesh $h$ and repetition $q$, a sufficient one-sided absolute error on the normalized inner product rank is $(3\tau/4)^q/2$. In units before unary success multiply by the corresponding product floor, for example $(p/4)^q$. Conditioning is done after the rank requests at that mesh. There need be no positive lower bound as $h$ shrinks. Even Lebesgue measure on a line gives an example of a nested sequence of such cells with masses tending to zero and no final atom. A diagonal that attempts to choose one fixed source element in every cell has no justification. The actual calculation only asks for finitely prescribed positive summands with their ranks and degrees.

For degree the earlier recovered joint preimages are essential. Exact integral splitting in the limiting word gives equality in the total degree of meet plus join. Supermodularity at the earlier indices gives the opposite inequality to upper relaxation on each part, forcing both recoveries. This argument is made on the original cells. On a graph one must project on both endpoints, and an interval uses preimages above the bottom. The separate pure replacement estimates still impose their own accuracy order.

## Why an auxiliary elliptic column cannot simply be read as a target point

The anti-diagonal calculation of XI 147.14 uses five torsion arguments. At the parameter equal to a grid argument, the diagonal section vanishes at that argument. A naive division by its coordinate there is invalid. In the section module vanishing along the diagonal gives a regular quotient and a different entry open generates the canonical section. On the scalar degree-four basis the evaluation row is $(s^2,st,t^2,z)$, and its entries generate one. For any tuple $b$ satisfying the proportionality equations, multiplying by a Bezout row yields $b_j=H_j\sum u_i b_i$ even at infinity. In the homogeneous frame there, $s=0,t=1,z=0$.

The curve of these columns is $M:y^2=x^3-x$. The neutral test with two positions has one label on $M$ and one on $E$. The link removes the old and test $M$ coordinates. The commuting second pencil section identifies successive shifts of the retained $E$ grid. The elementary domain inequality is
\[
 n(x-a)^2+w b^2-(-n x^2+(n/2)a^2+w b^2)
       =(n/2)(2x-a)^2 .
\]
With $n>4|w|$ the test sum is strictly positive, so one can take the lower diagonal slightly smaller. The extrapolated polynomial rank at test sum zero never has to be realized as an evaluation there. Keeping the normalized rank $2l$ before dividing by that rank, the two signed readings in AX have difference $8r_y p_y(z)$. Thus they identify the cross entry at the same occurrences, with no target point asserted to arise as a scalar coordinate of the auxiliary matrix.

## The single-position call and a test at a jump

Directly projecting a good witness from a product could destroy the degree bound. The positive quantity retained at the end of the return is instead the modified call after canceling a neutral spectator. At the detector word even the weaker call lower bound in Section 9 implies $|Y|\ge 2\alpha_0 W$. Therefore the estimate threshold $\alpha_0 W$ with error $\alpha_0W/4$ works for choosing a word. All nonzero signed words satisfy the center and Gram bounds of XIII 184.1. A passing alternative word thus works on the same axis.

I first considered choosing the exact finite optimizer and using its rank. On $0<L$ of rank one take $F_i(L)=-1/i$, $F_i(0)=0$. The suprema converge and the rank of every exact finite optimizer is zero. The greatest optimum at the limit has rank one. This rules out the proposed shortcut.

There is a useful quantitative replacement. If $X$ maximizes $F$ and has greatest rank $x$, let $H_a$ be the supremum after adding $|\cdot|/a$. Let $Y$ be within $u$ of the perturbed supremum at $2a$. The meet at zero and join at that perturbation give
\[
 |X\setminus Y|\le 2au
\]
in directed rank notation. Testing $Y$ again at $a$ gives
\[
 |Y|-x\le 2(a(H_a-H)-x)+2au .
\]
Adding twice the first bound gives the symmetric estimate. The first error term decreases to zero by the rank formula at the jump. Hence one can choose one perturbation for each whole finite list, even of nonstandard length, using arithmetic collection on the already supplied supremum names. Degree recovery of this approximation is unnecessary for reading the signs. The exact inequalities use the limiting prefixes with their recovered degrees.

## Where a proper packet can be almost full

At width $w$ the depth used in propagation can be $w(1-18\delta)$, so $w>5a$ is unavailable. For widths $7L$ and depths $2L$ each of the two naive test maps has target dimension $L$. Their joint dual kernel has dimension at least $5L$. The correct jet dimension is $2L$. Taking the physical scale to infinity leaves this defect visible.

The single section before XIII 182.8 covers the entire proper interval. At a branch point take $u=2l$. The functions $(x-\gamma)^j$ and $(x-\gamma)^j y$ for $j<l$ cost at most $u+1$ and have distinct leading orders. At the origin use the pole-order basis down through $M-u+1$. The endpoint $M=u$ would include pole order one, which the basis lacks, and $V_0$ still contains constants. The actual schedule stops at $w_k-a>W-b_0>0$. Full endpoints of flags elsewhere are whole spaces by definition. These are different issues. R 61117, 61250–61256 and XIII 702–713 already distinguish the section map and the shallow equation pair. The calculation strengthens the lower rank statement to equality in the arithmetic category and supplies the positive margin at the actual endpoint.

## Width and divisor choices

Taking rank fractions to fixed absolute error independent of $j$ can miss the early thresholds $\kappa_j$. They are very small but are already rational numbers of the ground model. Use error at most $\kappa_j/4$ and threshold $3\kappa_j/2$. The true passing value is at least $5\kappa_j/4$ while every earlier estimate rejected at true value below $7\kappa_j/4$. This changes $256$ to $512$ in the ratio estimate, leaving the bound $\omega/32$. The minimization is on rational strike values, and the first tie is harmless. One never has to decide an equality between a true rank and a threshold at a finite source.

The polynomial step has depth $K$. Over each abscissa of multiplicity $e$ it has two weights $e$ or a single weight $2e$ at a branch point. Lost degree contributes twice that amount at $O$. Without this term the claimed injection by the column of isolators could fail, for instance at a constant affine polynomial. The full geometric list is needed at this point. By contrast the ordinary point-row and rigidified translation theorem starts from a rational point. The hypotheses at EQ 3788–3790 and 23109–23111 should be qualified in that sense. An abscissa $2$ on $y^2=x^3-x$ has two irrational ordinates. Rational abscissas alone do not suffice. The existing choice of the first irrational coordinate and of a degree-three pencil in the ordinate case handles this possibility.

Once the scalar test at the extra prime rules out nonrational labels, the packet intersection margin on each candidate is at least $(1/2-\zeta)\theta n$. This identifies a unique point on the word. The proof never needs an equality between a special fiber image and a saturation of a generic image.

## Reading the resulting tuple in PA

The rational candidates are found by the rational root theorem, keeping both ordinates when present. The point at infinity is allowed throughout the height comparison. The two-marker relation takes the difference of the same ordinary label on independent factors. The lower height inequality at a single coordinate excludes torsion and infinity. Applying it to a sum or difference excludes repeated abscissas. For every nonzero integer relation the inequality gives a contradiction, so the original bounded relation test accepts the tuple.

There is a second finite test on this one list. Its precision includes the largest binary size of a sum or difference of two listed points. This absorbs the changing common approximation to $\log 2$ in ML 2.15. A pivot of $G_l-I$ then suffices for the emitted tuple, since the center scale has a large absolute floor. This calculation does not give a bound independent of the input list. The stronger uniform height box in EQ Section 5 uses the separate census estimates.
