# Ordinary mixed point evaluations in weak arithmetic

The article (`teams/16/sigma-receiver.tex`) starts from the unfilled presentations in `teams/16/pa-receiver.tex`. Its main application is a finite set of checks on an actual pair of widths. The individual ingredients admit proofs with \(\Sigma_1\) induction on numerical records. The existence of all the required old elliptic data on those records is still open here. The verification notes (`teams/16/sigma-receiver-review.md`) identify the precise inputs and tests.

## The order of choices that caused trouble

There are three different searches in the PA argument.

* The second point shift is made after controlling the reverse tail of every old bottom.
* The large-box reading of an induced section normally uses fullness and then a reverse-tail threshold on a fixed ordinary kernel.
* The station upper test uses the rank of a signed piece on scalar prefixes that can depend on later pressure optimizers. Its error carries the later price. A bound decreasing with the original width need not survive multiplication by that price.

Bounding the code of a matrix after it has been proposed answers a different question. On the standard lattice take the \(t-1\) equations \(2^t x_i=x_{i+1}\), normalize by \(R=t\), and use degree scale \(1/t\). The kernel is a primitive line of negative degree tending to \(-\log 2\), though the rank tends to zero. Each entry has \(O(t)\) bits and the normalized graph charge is bounded. A fixed early penalty loses almost the entire degree. This rules out a shortcut from a bound on the input dimensions, entry sizes and normalized charge to an early cutoff independent of the physical scale.

For a given cut there is an exact elementary penalty. If the Euclidean distortion is at most \(2^a\) in either direction and \(h(Z)\) is the base-two height of the primitive exterior vector, it suffices to add \((h(Z)+2an)\log(2)/t\) to the absolute twist. Every changed subspace has distance at least \(1/R\). This gives bounded comparisons after a proposal, also for the pressure with finitely many local penalties. The proof uses ib:height. It is useful when the whole successful history can be found by a positive search.

## The contact inequality

For two conditions \(B,P\subset A\), let \(\Lambda\) be the weighted length of the local failure to span, counting only one depth at any prime. For every \(Z\subset A\) the saturated sum with \(P\) has index at least the corresponding failure for \(Z\), less the cost of the generic defect in spanning \(A\). Relative to the test for \(B\), the local failure can drop by at most \(D[Z:B]\) and the generic defect grow by at most \([B:Z]\). Here \(D\) is the summed duration in degree units. Hence

\[
 d(Z)-d(B)\le 2b-d(P)-\Lambda+D|A/(B+P)|-d(B)+D\Delta(Z,B).
\]

The \(b\) here bounds subdegrees. The constant after removing the distance term is a check on the whole family of competitors, including candidates depending on the later data.

For a prefix \(A\) at the point and origin masks \(L,P_0\), the inclusion \(A/(A\cap L)\to V/L\) can have a real specialization defect. Its cost is bounded by

\[
 e=d(A+L)+d(A\cap L)-d(A)-d(L).
\]

This enters the new test with a positive sign. Substitution cancels the negative degree of \(A\cap L\) exactly. The full test, applied to \(A+L\), pays the remaining term. Thus this particular reverse-tail estimate needs only a full contact and prefix costs. The lower price of the terminal point itself still needs its own contact. Confusing these two uses would hide a genuine assumption.

For multiple point positions use the tensor of the maps \(P_i\to J_i=A_i/B_i\). If the same prime occurs several times take the sum of the depths once. The local Smith calculation is \(\min(\sum h_i,\sum a_i)\ge\sum\min(h_i,a_i)\) for the output exponents \(a_i\), allowing infinite exponents. Each contact error gets multiplied by the other interval ranks. The large ambient ranks multiply only the costs of the cheap prefix inputs. The origin comparison on the terminal piece has rank two when the depth is \(a_0-2d\). This separation avoids a circular choice of small depth numerators.

## Two finite transpositions

Write \(b,M\) now for the mass and moment of an unmarked box. On the tape \(T(v)\) define

\[
 E_v(s,a)=\min_Z\{s[K_v:Z]+a[Z:K_v]-d(Z)\}-Mv.
\]

This is a two-parameter quantity. An old upper price \(Mv+C\) gives \(E_v\le C\). The relation to the directed section pressure is \(E_v=s|K_v|-r_{v,s}(s+a)-Mv\). The reverse box has intended mass \(M\). For \(L<v\), use the two comparisons

\[
 \check r_{s,L}(\ell)\le r_{L,s}(s+a_0)+z_1,\qquad
 r_{v,s}(s+a)\le\check r_{s,v}(\ell+v)+z_2 .
\]

They are useful in this order. First prescribe the opposite penalty \(s+a_0\), take a lower rectangle coefficient \(\ell\) covering the required tests, and then prescribe \(\ell+v\) on the other side. The elementary secant bound on the reverse tape gives \(E_v(s,a)\ge E_L(s_0,a_0)-z\) for \(s\ge s_0\), with explicit rank errors in \(z\).

The lower rectangle argument only uses an upper bound on the opposite initial pressure. Keeping its given penalty removes the need to know when that pressure has converged to the hard constraint. In the coefficient version there is one further change. Start the lower step at

\[
 K_F\otimes G+\check T(s)\otimes X
\]

with \(X\subset G\cap(C_*\otimes Y)\). This stays inside the cylinder of the chosen section \(G\). Its initial objective has the additional term \((s-m_F)d(G)\). One must request enough cheapness compared with the actual focus moment. At the end intersect with the coefficient tests for \(G\). Modulo each small scalar kernel, the two conditions on separate factors give the tensor of the coefficient and reverse mask. This gives the desired projected upper comparison directly. There is no need for a section at the width of every slope.

A finite sum of corrected increments selects a step with nearly equal values at the low prices and at arbitrarily larger prices. Let \(Y\) be a near-minimizer at the larger prices. The high minus low differences multiply the two directed distances to \(K_v\). The quotient \(T(v)/Y\) has a small upper tail already at \(a\), and \(Y\) a small reverse tail at \(s\). This means the rank precision can be set after the price used to control the tail. Taking only one price would leave a term involving the number of missing kernel directions times that later price.

The scalar degree used here is the measured degree of that quotient. It need not equal the old limiting intercept. This is intentional. In the two comparisons above and below the marked cut the common scalar cancels against the lower test for the same bottom. The remaining trial needs an upper price. For an old trial \(Z\supset K_v\) use \((Z+Y)/Y\). Supermodularity and the reverse tail on \(Y\cap Z\) give the correct upper price up to the displayed small errors. Rank closeness alone could not have proved this.

## Why the larger width is needed

For the coefficient bottom of rank \(l\) the nominal section image at \(v\) misses

\[
 N(B,v-b)-N(B,v)
\]

of the intended rank \(lb\). Even a good bound \(b(-d(B))/(v-b)\) may be too large for the later station price. Choose two consecutive steps with widths \(v<W\), taking \(W\) after the station prices, the additional mesh requirement and the lower prices at \(v\). At \(W\) use a near-optimal scalar denominator \(Y_W\). At \(v\) take the exact inverse image \(Y_v=P^{-1}Y_W\) through the ordinary radix \(P\). This choice retains the same low-price bounds at \(v\), using the two-step sum and one scalar local test.

The main sign is in the complementary quotient. For \(S_x=T(x)/Y_x\) let \(F_W\) be the saturated section image and \(F_v\) its inverse image. The map

\[
 Q_v=(C_*\otimes S_v)/F_v\longrightarrow Q_W=(C_*\otimes S_W)/F_W
\]

is generically injective. Its remaining quotient has nonnegative degree. A lower bound \(k_Q\) on the local kernel length therefore gives

\[
 d(F_v)\ge d(F_W)-|C_*|\big(d(S_W)-d(S_v)\big)+k_Q.
\]

The needed term is \(k_Q\ge(|C_*|-l)M(W-v)-\eta\). It cancels the extra copies in the scalar gain. Trying to pull back a generic basis through the radix would require an upper bound on an inverse that can be ill-conditioned. Pulling back the true nominal image first and then changing its denominator could introduce a negatively priced intersection of very small rank. The two choices of denominator above avoid both problems.

For the local bound start far enough along the same radix tape and compose \(n\) increments. Enlarge the last denominator once by all required paths from the earlier section and scalar kernels. Pull that sum back along the chain. Every short arrow then fits into a square with the original one using a distinct radix on the vertical sides. For a square the bottom kernel length is at most the top kernel length plus the left cokernel and the right kernel lengths. On the long composite count cokernel length on the subbands using the vanishing depths. Only upper bounds on the projected section ranks at the last width are needed. The enlarged final denominator contributes its excess rank times the longest duration once, including when there are many subbands. This argument avoids assuming invariance of a completed induced subspace under arbitrary radices.

The price of the argument is the term \(D\Delta_W\) with \(D=O(nW)\) and \(\Delta_W=N(B,W-b)-N(B,W)\). This cannot simply be discarded. Along a sufficiently rapidly increasing finite list the preceding reverse-call drops bound \(\sum W\Delta_W\) by \(2b(-d(B))\). Include that budget in the selection of the two steps.

## A replacement when records change

For spectra varying across records, the hard reverse call may fail to match. An alternative is the bounded score

\[
 L_B(x,u)=\min_Z\{x[B:Z]+u[Z:B]-d(Z)\}.
\]

Its dependence on the reference is Lipschitz at the two displayed prices. The upper projected coefficient comparison uses a superspace \(B_1\supset B\) with \(H(C_*/B_1,-u)\) small. Such a superspace comes from a short list of doubled prices. It also has \(u[B_1:B]\) small. This last quantity pays for the leakage of an optimizer inside \(B_1\) when the actual tests still target \(B\).

Let \(Z\) minimize the displayed score at \(s=W-b,u\). Intersecting \(Z\) with \(B_1\) costs at most \(H(C_*/B_1,-u)\) in its objective. The intersection contains the whole part \(Z\cap B\). Its join with an optimizer of \(H(B_1,s)\) is almost as good at that strike. At \(W\) the additional term is at least \(b(|B|-[B:Z])\). Testing \(Z\) at the preceding prices bounds \((s-x)[B:Z]\) by the score increase. Thus one can telescope only a weighted sum of the scalar and coefficient scores, with a one-sided overlap test on consecutive records. The entire successful pair still uses the same ordinary matrices at each repeated occurrence.

If every accepted history has a positive coded extension with this overlap test, \(\Sigma_1\) induction on the existence of a history supplies all the pairs. There is no prior bound on the sizes of witnesses in this version. A conditional use of ib:protected is possible when the old record really qualifies on the replacement tuple for the same score program. Neither this criterion nor rs:main implies that the old elliptic data meet all extension tests. This is the specific logical distinction in the final theorem.

## Pure prefixes and signed matrices

A leakage test on every fine scalar grade bounds the intersection of a pure section with **every** scalar subspace of a coarse grade by the intended rank times that subspace's rank plus the sum of the leakages. This is one-sided. It supplies b28:dtpure even for prefixes selected after all the old tests. The first rank error still needs coarse leakage. A line on \((1,1)\) has the same two coordinate grades as the second coordinate line and is disjoint from it. The coarse comparison must be made on the whole coarse piece.

A jointly injective pair of matrices need not admit an injective scalar combination. For example, balance the two consecutive-coordinate projections \(\mathbb Q^{n+1}\to\mathbb Q^n\) by the two shifted inclusions \(\mathbb Q^n\to\mathbb Q^{n+1}\). Every member of the square pencil has a one-dimensional kernel. Its joint column is injective. This example is in the exact checks.

To repair this, for commuting forward maps \(a,b\) at neighboring powers put \(X_t=\ker(a+tb)\). A relation \(\sum_{t=0}^m b^m x_t=0\) implies \(\sum(-t)^j b^{2m}x_t=0\) for \(0\le j\le m\). The Vandermonde matrix gives \(\sum |b^{2m}X_t|\le |E_m|\). Apply this to both rows, bound the kernel killed by the four \(2m\)-th powers via words of length \(8m\), and repeat for a row contraction. The adjugate supplies the lower rank by the zero product. The extra powers need only be checked on the modeled pure coefficient grades, since one scalar contraction transfers using the actual first two vertices and their directed errors. This avoids extrapolating the entire receiving and price construction to those extra powers.

For the auxiliary shift choose a reverse width just below the opposite mass. The strict interior still has larger mass. Its kernels have rank zero at the exact rank law. Disjoint small profiles of total mass at least the auxiliary width kill the other factor. The lower rectangle comparison bounds a single finite penalty directly. After division by the large auxiliary width this controls both the auxiliary codimension price and the centered interval. The tests b16:sigsplit through b16:sigmatch pass these estimates through the pure graph prices of b12:igraph and b12:ilift when the ordinary pencil hypotheses hold. The earlier signed lower reading is a distinct input.

## A one-sided fixed width for the signed list

For each cell let \(h_i\) be the difference of its two half amplitudes, including the common factor \(e^{-x/2}\). Every nonzero prime-power lag exceeds the cell length. Also \(\int e^{x/2}h_i=0\). Hence \(K_S(h_i)=0\) exactly. Choose signs successively to make each new cross term in \(K_S(\sum\theta_i h_i)\) nonpositive up to rounding. Reverse all signs once to make the scalar cross term against \(g'\) nonpositive. For \(0\le z\le1\) use

\[
 G_z=\tfrac{17}{2} g'+\tfrac z2\sum_i\theta_i h_i.
\]

The scalar quadratic form is then at most \((17/2)^2 K_S(g')+\eta\) for every \(z\), with no rectangle bound on the prime sum. The two thresholds run over the two closed half-ranges. Each individually has exactly the normalized length \(1/8\) allowed in b27b:budget. Their ordering can be different on different cells. The occupancy has fixed rational mass and the angular signs \(\sigma_i\) are unchanged. The mixed scalar inequality is contradicted at \(17/2\), which is in either half selected by sg:main. This argument uses the prescribed lag weights and a one-sided upper error. It gives no simultaneous estimates if the prime weights are changed after the signs have been selected.

## Restoring the full weights

The half signs may depend on the full weights even when the geometric comparison retains only the first two powers. Compare averaged pair readings directly with the original signs. The integrand at a shift, before multiplication by \(w_{p,k}\), is bounded in absolute value by \(85g'(x)g'(x+y)\). An error in the pair mean costs only \(4g'(x)g'(x+y)\) per unit. Every overlap integral of this envelope without its coefficient is at most \(\sum_i M_i^2/16\). Hence a missing weight budget of 128 as in b07:u-main is paid by adding 680 to the coefficient of \(\sum_i M_i^2\) before choosing the list. The proof allows the actual fractions to be selected after the signs. It does require a bound known before the list and common fractions across the eight orientations. This argument does not justify deleting all squares on an arbitrary long support.
