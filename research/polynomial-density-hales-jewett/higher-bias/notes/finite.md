# HB-N1. Retaining one table through a finite descent

Working arguments for the sections on bias, phases and layers. These are mathematical notes for the 17 December 2026 version. The full proofs are in [rank](../rank.tex), [phases](../phases.tex) and [grade](../grade.tex). H refers throughout to the proposed source identified in [PROJECT](../PROJECT.md). Everything below is an argument on ordinary number, coefficient and law tables. In particular taking a fresh countable choice at each step of a variable-length construction requires a separate reduction.

## N1.1. The dangerous use of bases

Suppose that $T(x,y,\ldots)$ has finite partition rank on countable free modules. A tempting proof is to take a basis for the space of all coefficient arrays on each slot set modulo the finite-rank arrays. This has two problems. Such a basis does not come as a numbered table on the vertex data. Also letting the base of the table grow by a new arbitrary choice at each arity need not give a single numerical assertion on which induction applies.

Work over a prime field. Fix one parameter table $D$. Allowed arrays are finite expressions in its entries, finite lists and finite scalar operations. The assertion that an expression has finite rank is
\[
 \exists r\ \forall n\ \text{there is a decomposition with at most }r
   \text{ products on the first }n\text{ sites}.
\]
Existence on each fixed box is a finite test. For a finite-rank expression $F$, one compact choice of all factor coefficients suffices. The point of the following elimination is to get back to the language over $D$, with no need to keep that choice for another application.

At the largest proper block $A$ being processed write the terms using exactly this block as $\sum_i b_i(A)c_i(A^c)$ with the $c_i$ an independent sublist of the complementary products. Take at most their number of evaluation rows giving independent scalar vectors. Any term outside the collection either splits $A$ upon restriction or comes from a strictly larger block. Such larger blocks have already been replaced by contractions of $F$, so their restrictions are still contractions. Solving the evaluation equations therefore expresses every $b_i$ as a sum of contractions plus products on smaller blocks of $A$. The $c_i$ are reused unchanged. In descending size one reaches only contractions, which are finite expressions in $F$. Contractions can use values on basis vectors alone, by finite expansion of their finitely supported inputs. A witness that the process succeeds can now be found by searching for a list of contractions giving equality at all coefficients. Neither the new number of terms nor the choice of these contractions needs an effective complexity bound.

Choose finite representative lists and extend them only as new forms occur. Independence modulo finite rank is absolute for the chosen forms, tested by the displayed predicate, so adding one auxiliary witness table later does not destroy independence. This matters when extracting the rank of the coefficient tensor of a particular partition. The contraction conversion itself can increase the number of products. Instead also expand an actual rank-$u$ witness in the same lists, adjoining its finitely many factors in one table. A single global bipartition contributes only if the target partition refines it and then contributes one product of the two smaller coefficient tensors. The rank bound on the target is exactly $u$ as an upper bound. Forget the witness immediately afterwards.

## N1.2. A finite stopping certificate for common factors

Fix a linear family of forms of arity $m$ and rank at most $u$ over $\mathbb F_p$. Repeat the step of appending a form not in the ideal with at least one factor from the earlier proper lists. This test is number-quantified by solvability of finite linear systems on each box. A selected expansion has a product with every factor new. Otherwise collecting by one earlier factor would have given ideal membership. By pigeonhole we may follow a subsequence for a single proper partition with $b$ blocks.

Retain from each designated step one new label per block. In the coefficient arrays the $i$th selected form restricted to these labels depends only on columns $1,\ldots,i$. Its monomial using column $i$ in all $b$ slots has nonzero coefficient. After the earlier columns are assigned arbitrarily, the conditional probability of nonzero is at least $(1-1/p)^b$. To see this first require the coefficient in the last variable to be nonzero, then avoid its unique possible root. Induct on $b$. The earlier vanishing tests use only earlier columns.

Consequently if $N$ steps survive, Walsh averaging over all linear combinations gives
\[
 p^{-u}\le p^{-N}\sum_{\lambda}
  {\rm bias}\bigg(\sum_i\lambda_i F_i\bigg)
  =\Pr(F_1=\cdots=F_N=0)
  \le \big(1-(1-1/p)^b\big)^N.
\]
The lower bound uses the original family being linear and the exact rank bound after coefficient extraction. Taking $N$ large for $b=m$ covers all possible $b$. This is a stopping argument on finite lists even for an infinite-dimensional family. Merely repeating a nonzero coefficient from an earlier step would give no exponential decay. Test B01 includes this control.

For a countable array with positive bias, dense low-rank first slices supply a bounded-codimension subspace by a fourth-power Fourier average. At density $\theta$ use threshold $\theta^{3/2}/2$, with at most $4/\theta^2$ characters and a discarded contribution at most $\theta^4/4$. Uniformly pad the defining equations at all finite levels. Simultaneous choices of a decomposition on a basis of the joint kernel amount to one closed system of linear equations, since there is now a common finite factor list. A basis can be obtained by keeping a maximal independent sublist of the images of the standard vectors under the defining equations and correcting all other vectors in the kernel direction. This proves finiteness with no countable basis outside the given modules.

To force a **uniform** bound from finiteness use the contraction language again. If finite examples of unbounded ranks persisted, keep their restrictions on finite lists of vectors, extending so that arbitrarily large ranks are still possible. For any scheduled expression in contractions at list positions, a witness of failure in each sufficiently large rank example exists. Adjoin it to the lists before taking a common table with unbounded rank realizations. Dependent lists are permitted because bias increases under every linear pullback. Each finite contraction candidate is eventually contradicted. The limiting table would have positive bias and hence a contraction expression by the finite-rank argument, impossible. This explains why finiteness alone on increasing coordinate boxes would not have been sufficient.

## N1.3. Avoiding an iteration of invariant-limit choices

Consider the scalar phase $F(v)$ of a Boolean sum of degree at most $m$ on a separately exchangeable array. Failure of weak Følner convergence gives differences of two arms with a fixed invariant scalar test. Choose successively sparser supports. At step $j$ both arms are far enough out in every count and nearly invariant under all earlier count translations. Use the signed half-difference by sampling a sign and then one arm. Denote the signed invariant average by $H_j$. At total count bound $s_i$ for an earlier step and minimum new count $R_i$ the cost of averaging the earlier positions inside the enlarged union is at most $\sqrt{2}s_i/\sqrt{R_i}$, by the overlap probability for two independent placements. The translation costs at most twice the total variation.

For fixed new set $A$ and earlier residual set $B$ the degree drops in
\[
 \xi_j F(A\cup B)\overline{F(B)}
   =\xi_j F(A)\prod_{\varnothing\ne I\subseteq B}
            e\left(\sum_{\varnothing\ne J\subseteq A} a_{I\cup J}\right).
\]
Thus the pairing with the new invariant scalar $\xi_j F(A)$ at the lower degree approximates $\mathbb E H_j\overline{H_i}$. This orientation is important. By the norm of $\sum_i H_i$, length $\lceil 8M/\epsilon^2\rceil$ with all initial real pairings at least $\epsilon$ gives some $j$ with $M$ positive earlier pairings above $\epsilon^2/4$. Take both errors together below $\epsilon^2/8$. Starting at degree zero one obtains the recurrence in Theorem hg:15.1. After $k$ selected sets the coefficient on $I$ is a single sum over nonempty subsets of each selected set. The scalar in the next step multiplies the latest sign by the preceding phase on the latest set. This is still a finite sum of tests on the original law. The induction does not produce a tower of invariant fields.

For the subsequent unsigned coupling, the same identity first gives $h\overline{F(v)}$. In draft 01 I used $h F(v)$ for this raw coupling, an incorrect sign. For $F(v)=i^{|v|^2}$ the invariant mean is $(1+i)/2$. At a singleton the raw coupling gives $(1-i)/2$, while $hF(v)=(-1+i)/2$. Negate the lower array and conjugate the scalar, then multiply by $h/\overline h$ if $h\ne0$. This preserves its unit modulus, keeps it invariant and recovers $hF(v)$. At zero use multiplier one. The correction precedes every use of the unsigned coupling, including the top-entry bias test. See test B02 and the separate third-root example identified in the ledger.

## N1.4. Repetition lengths and the order of limits

The top-phase bound from an alternating box on independent fair subsets has entries which are differences of independent fair bits. Replication permits any fixed number of copies of each original vertex, with the original finite pattern on **all** transversals. This follows by repeated Jensen, giving lower probability $\theta^{l^b}$ for $l$ copies in each of $b$ slots before discarding collisions, when the original success fraction is $\theta$. Conditional positivity follows by applying the same argument on the invariant zero event of a required replication. For compact-valued entries take all finite basic neighborhoods together, then use continuity of the test at the original pattern. This permits lengths chosen after the coefficient being tested.

For a single irrational entry choose the first $m-1$ replication lengths so large that the probability of a zero in their product is below half the bound. Now keep these lengths fixed. The remaining nonzero products are finitely many nonzero integers and no such multiple of the phase is integral. The final characteristic functions all tend to zero as the last length increases. A silent simultaneous-length choice would require undesired uniform approximation of irrational rotations. For rational entries the separate prime powers are bounded by the necessary probability that at least one of $m-1$ uniform residues has sufficiently high valuation. Hence one common finite modulus suffices.

For exchangeable rows of residues with nonzero-indicator parameter $p$, replacing fair bits by uniform residues at length $l$ costs at most
\[
  (1-(1-\rho)p)^l-(1-p)^l
  \le \min(lp,\exp(-(1-\rho)lp)).
\]
The conditional parameter need only be independent of the length in this particular role. Averaging over $N$ dyadic lengths costs $O_Q(1/N)$ uniformly in other lengths and their laws. This allows one finite comparison for all the slots. The first part of the sum before $lp>1$ is at most two and the rest is bounded by $\sum_{j\ge0}\exp(-(1-\rho)2^j)$. The choice $p=1/l$ after seeing the length would instead leave a positive error as $l$ grows. Test B02 compares the two regimes.

## N1.5. What survives the switch to symmetric factors

Over a prime field first treat expressions over the original finite tables, hence one countable language for the entire stabilization. For exact identities thin to decide each fixed bound on exceptional vertices. For polynomial-size errors thin to decide every rational exponent. For arbitrary tolerance and a common output rank first thin the inner examples for each proposed bound so all expression errors converge, then thin the outer index to decide which limiting errors vanish. That uses two stages irrespective of the degree. A nonzero coefficient need only have positive limiting inner support at each remaining outer index. There is no need for a uniform lower bound on that support as the outer index grows.

Pin the complement in the support of a nonzero coefficient. In the power-error regime an identity of error at most $n^{-\delta}$ and support exceeding $n^{-\delta/4}$ give a restricted error at most $n^{-3\delta/4}$ before $O(1/n)$ collisions. In the exact regime search for a minimum exceptional set of the fixed bounded size, avoid it and then avoid the pinned vertices. The resulting expression is among those already stabilized. In all cases restricting a symmetric function leaves a symmetric function of the unused slots.

The independent representatives in this argument have two parts. Symmetric ones are independent modulo proper products. The others are independent modulo both proper products and all symmetric germs together. The pinning rule rules out every nonsymmetric coefficient at maximal block size. Group all maximal decorated blocks before descending on the complementary slots. Their coefficient is forced by uniqueness, hence symmetric on the remaining slots. Permuting the labels with their blocks now gives each decorated partition exactly once. Dividing the sum of its permutations by a factorial would not be justified over a residue ring.

At a prime power expand into common lists lifted from the prime field by reducing, subtracting and dividing a remainder by $p$. Independence lifts by reducing a relation and dividing the scalar coefficients. If only $p^j F$ has the required block bound, the coefficients of $F$ outside the allowed indices are divisible by $p^{e-j}$ modulo $p^e$. This proves the block bound for $F$ at the necessary smaller modulus. At a nonsplit quotient, for instance $\mathbb Z/4\to\mathbb Z/2$, a correction for a character is made by lifting the expression as integers into a chosen preimage of the generator and using that generator's full order for the count periods. A homomorphic section would fail even in this two-step example.

The bound on the top shapes yields a numerical tree of all possible character children, with child thresholds equal to the parent's threshold divided by a finite group order. A compact law maximizing the number of successful nodes makes each active failed node genuinely infeasible. Otherwise on a positive event choose its witnesses, mark all its descendants failed, fill their forced inputs, symmetrize and pass to a compact limit. The score strictly improves. The active failure test itself uses only closed formula feasibility. This avoids imposing a positive invariant mean as a closed condition on a variable law. Following a successful path and then minimizing the tuple of layer sizes in descending order are numerical recursions on one given law and a fixed predicate. This produces the joint law of all independent layer sums used in the covariance step.
