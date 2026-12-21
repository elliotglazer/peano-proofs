# Working notes on finite point descent

## Why the two neighboring matrices matter

I started from the calculation in 12/point-descent.tex, specifically the mixed upper test on a translated interval. Three limit issues were entangled there. The degree on a kernel need not survive a rank-small change of representative. A penalty that works on one translate need not already work on the entire band. Finally the lower endpoint of the coefficient interval can have huge rank and degree even when the quotient has rank one. Estimating each occurrence of that endpoint before subtracting it can erase the desired signed term.

The change that simplified the receiving calculation was to test each signed matrix twice. At displacement $j$ and sign $\epsilon$ the target is
\[
 T_{\epsilon,j}=rd_S+md_P+r(j-2)(h_1M+h_2m)-4\epsilon rI.
\]
Adding the opposite sign at $j+4$ gives exactly the expected split degree on the two source copies. Thus if the forward graph costs $a$, the ordinary source degree is within $e_0$ from below, and the second kernel has an upper penalty test $T_{-\epsilon,j+4}+e'$ at $p'$, projection to the target gives
\[
 d(U_{\epsilon,j})\ge T_{\epsilon,j}-
 (e_0+a+e'+p'\Delta(\operatorname{im}G_{\epsilon,j},U_{-\epsilon,j+4})).
\]
The upper comparison on the first kernel is free to use another price $p$. This yields a representative gap directly in the receiving object. The price multiplying the rank gap is $p'$.

On the coefficient side I needed the reverse implication. Write $D=A/B$, $U=X/B$. Subtract at one common price $n$, so that $\phi(D)-\phi(U)=C_n(A)-C_n(X)$. An inverse relation bound for $G$ gives
\[
 C_n(X')\le C_n(B')+C_n(A)-d(X)+b_G^-+n\xi .
\]
This uses $X$ once as a competitor. It never asks whether a better choice exists near $X$. Lower tests move from $-4,0$ to upper tests at $0,4$. In the transformed version one can start with a lower bound on $\phi(U)$ and retain the entire difference on that scale. This is useful when the lower input comes from a contact and that comparison was already made on a split image.

## Rank choices and the patch calculation

An independent matrix-rank argument was needed because a pencil sequence exact on an open cone is not finite data before that cone has been constructed. The four entries at a split step have small common kernel by a cleared identity for four products of fifth powers. Any four scalar combinations $(1,j)G(1,j^2)^{\rm t}$ recover the entries by Vandermonde. I first tried to bound the sum of the kernel ranks by counting common intersections. This fails for abstract subspaces. An arbitrary number of lines in a plane have pairwise zero intersection.

The commuting products are what make the count work. Filter by kernels of successive products. The contribution on the $i$th grade lives in the kernel of candidate $i$. Intersect with the earlier fixed kernels in this recursive call, charging each move across $i-1$ factors. A later kernel loses at most another $(i-1)b$ on that grade. The part of the $j$th kernel after its own grade has rank at most $(j-1)b$ for the same reason. Four levels give $3|V|+n^4a+12n^5b$ for the sum. After expanding the scalar combinations there are at most sixteen commutators per exchange. Discrete ranks allow exact half rank when $n$ exceeds three times the single dimension and these defects vanish.

For consecutive exactness one can bypass the long choice list. In the earlier two-patch proof a nonterminal call requires two neighboring lifts, one lift of the difference, one powered row and one powered column. Keep the linear history. At each of the four nonterminal calls the three forward operations form the difference, the second right side and the pair tested by the column. The nine terminal contractions contribute one forward operation each, giving $21+4+4$. Starting on the full neighboring kernel gives an image-gap test on this fixed rectangle. If the available history misses $H$ and the final output misses by $\chi$, then the directed deficiency of the desired image in that kernel is at most $H+\chi$. The other directed error is the rank of the zero composite. I kept both estimates because the general lift inequality contains a domain defect when the input is the neighboring kernel. On this history it charges $3n(H+\chi)+n\,\operatorname{rk}(g_0g_1)$.

The Python check uses the genuine homogeneous Bezout polynomials and their adjugates from exits-checks.py. I chose deliberately noncanonical row lifts and covered points where one of the powers is zero. Taking an arbitrary lift through the desired signed matrix as a primitive step would have been circular.

## Grading and the size of the penalty

For the upper comparison a filtration of $S'$ gives grades $D_j$ and full preimage grades $X_j$. If $Y_j$ is the prescribed coefficient preimage, write $\gamma=\sum\Delta(X_j,Y_j\otimes D_j)$. A second flag on a given grade with weights $|t_i|\le L$ yields the price $n+L$. The key step is to compare the weighted individual ranks of the competitor with those of $X_j$ before Abel summation. Only the latter need prefix bounds. Summing by parts first loses an avoidable factor for the penalty.

On a rational basis flag all second grades have dimension one. Tensoring by the corresponding line adds exactly its slope per rank. Thus one can even keep
\[
     \sum_i s_i(|X_{ji}|-h r_{ji})
\]
as a signed measured correction. This gives a one-mesh comparison when $L\gamma$ is controlled. The issue with a mesh-only argument is that the Gram lengths, hence $L$, may become known too late. A separate refinement or the direct measured ranks deals with that issue when available.

An alternative smooths the weights by decreasing block means. The shortest projected vectors need only a rational Gram inverse trace bound and integral basis completion by gcd operations. A box argument on each consecutive segment gives $\lambda_i\le5u(\prod_{a=i}^k\lambda_a)^{1/u}$. Take the longest prefix of maximal mean and repeat. Every suffix of a selected block has average at least the block average. This proves $t_i-s_i\le\theta\log(5N)$ on the entire list, and equal total sums bound the positive excess in the other direction. These choices require only comparisons of integral powers of rational squared lengths. The resulting charge includes the full ambient factor $|C|$. It must be checked when the tape before taking the quotient is large.

The grade of a kernel always lies in the graded kernel for a filtered map. Equality requires a rank comparison. If $u_j$ bounds directed errors from the graded input conditions, the symmetric error is at most $\sum |Y_j||D_j|-|X|+2\sum u_j$. This follows from $\Delta(P,Q)=|Q|-|P|+2[P:Q]$ and needs only the total rank of $X$. For an existential presentation, a witness at a later filtration step may project to the current step. I recorded a one-dimensional counterexample and required a witness at the relevant step before using this argument for a projected system.

## The failed rank-small shortcut and its correction

The new four-neighbor argument of 16/extrema.tex is enough to choose one penalty at a fixed index under exact generic spanning and the stated transport and tensor rules. The remaining arithmetic issue is choosing that index itself. For ordinary coordinates a projected Gram bound on the lower slopes of $Y$ and upper slopes of $V/Y$ gives an explicit price at which $C_n(Y)=d(Y)$.

A test with a single tilted vector in a two-coordinate block gives a rank-small obstruction, but it can simultaneously create a huge tail in the next object. I replaced it by the longer primitive vector $(1,b,\ldots,b^N)$, $b=2^N$, in the second summand of $\mathbb Z^{N-1}\oplus\mathbb Z^{N+1}$. The next map reads $x_{i+1}-b x_i$ into an orthogonal target of basis length $1/(b+1)$. Take both the rank unit and the slope scale to be $1/N$. All the next slopes are at most $2$. The incoming inclusion and outgoing map are integer contractions with total graph loss at most $\log(2)/N$. Deleting the long generator still improves the normalized degree by at least $\log 2$ at distance $1/N$. Thus even the neighboring tails and vanishing graph costs do not compensate for this particular missing rank.

For $D_-\to D\to D_+$ the correct middle quantity is
\[
 d(X)+N(J,0)=d(B)+d(Y)+H(J,0),
 \qquad Y=\ker g\cap\operatorname{im}f,\quad J=\ker g/Y .
\]
The upper pressure differs from this by at most the four outside tails and graph costs, plus a measured composite correction if $gf\ne0$. A lower bound follows by inserting any subspace of $J$ into the actual preimage. The long-vector example attains the obstruction on $J$. In a comparison where the saturated image is already priced the form with $H(J,0)$ is often preferable.

## Two distinct pencil losses

For a generic exact sequence the signed defect is incoming minus outgoing. To obtain the incoming bound at a physical quotient row, first subtract the row loss on the discarded target from the ambient outgoing loss. The discarded loss is bounded below by the negative of the ambient forward graph cost. Now compare the two middle kernels by the critical map. Its difference $\alpha$ can be negative by at most the forward graph cost of the doubled map. The other middle difference $\beta$ satisfies $\alpha+\beta=2\eta_2$. The exact formulas
\[
   l_J=l_R+\eta_1-\alpha,\qquad r_J=r_R+\beta-\eta_3
\]
give separate upper bounds. To pass to an induced pencil I used the four matched values for the three vertices and the actual middle image. The terms proportional to rank cancel separately on the two sides, leaving the frequency multiplier on each original loss. The remaining costs in a transformed system are just the measured differences of image and kernel from the proposed middle cut and the two endpoint ranks, multiplied by the common price.

All of this concerns a supplied finite arithmetic diagram. Extracting such a simultaneous diagram uniformly in the curve, with its physical contact and translated grade estimates, is a separate issue. The companion finite-contact.tex works on the coefficient and mixed-price part of that issue.
