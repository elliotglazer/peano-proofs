# PA source and ordered limits in LW §§2–3

Proof (`teams/10/source-audit.tex`) · Review and source pins (`teams/10/source-audit-review.md`) · Elementary checks (`teams/10/check-source-audit.py`)

## Finding

The source for the initial old charts works on the **specified jointly arithmetic families**, subject to the ordinary comparison and lift theorems cited below. It does not assert a finite model of all heights. I found two ambiguous dependencies, a normalization issue and an unnecessary reliance on the general result about iterated limits. The supplement gives a narrower argument fixing them. It does not require any later receiving comparison.

- V10 Theorem 133.8, lines 4083ff., cites the numerical part of V10 Theorem 132.2. The full finite-place hypothesis of 132.2 already mentions the charged upper bound and continuation tests. Enter 133.8 with only the station recipe and the size and closure data. V10 Corollary 132.19 derives the estimates on those inputs. The first result in the supplement spells out the direction of the implication.
- The projected computations at the entrance are the two ordinary operations in 11/coherence.tex 2080–2089. Compute a generic solution, saturate its coordinate lattice and perform the finite local elimination. Its agreement with an extended specialized cut is a conclusion. In particular the matrix used for a charged graph can have log norm of order $K$. A test matrix acting after it in a matrix observation must have log norm $o(t)$ at fixed earlier arguments.
- LW Lemma 3.1 uses the endpoint bound $h\eta$ per coefficient. This is the raw full-color bound. After normalization the correct single-color bound is $h\eta/(Wd_0)$. Taking $W=1/8$ and $d_0=1$ shows that the raw estimate need not hold in probability units. The convergence assertion is unchanged at fixed data.
- At LW Theorem 3.8 the joint product filter suffices. The admissibility argument for $C/B_i^*$ can run before introducing any intermediate category of bundles. There is no need to select a cut over the full class of intermediate arithmetic names.

## Order of construction

Use one syntactic family of numerical instructions. At a finite demand the order of the choices is as follows.

1. Take the finite diagram, all earlier parameters, the fields and their bases, labels, controls, graph levels, row operations, conjugates, histories, powers and comparisons. Complete all common rectangles. Include all places above the rational primes through the relevant discriminants and an extra terminal prime.
2. Fix the auxiliary height-width parameter $u$ giving $W'=u\log 2+h\sum_{p\in S}\log p$. The terminal prime is counted once in this sum. Take $n=k!$, the repetition count, and then physical time. The limits are evaluated first in time, then repetitions and then $k$. The search integer called $N$ in LW §3 comes earlier than these three choices.
3. Apply the ordinary comparison and charged calculation to the whole replicated pattern. At width $w>h\log 2$ the debit at the terminal prime is $\rho\omega(W'-w)$ using all its places. Descend to each actual lower field before the closed selection. This removes dependence on an arbitrary upper field from the estimates that will be retained. Obtain one marked state system with its Gaussian embedding and ambient windows.
4. For the first-chart rule first use large widths, then the slot offset on the state diagrams. The ramp of length $1/N$ and thickness $W(N-1)$ needs this step. Its mass fits $W$ even when the direct small-width predicate hypothesis fails. At a given $q,L,N$ take one working register covering the earlier generator list and all possible scales. The small-box price still uses the small field. The auxiliary point changes live in that field. No later comparison requires identifying independently formed Gaussian joins over two fields.
5. Use the original two charts and their prices for the entire strict comparison. The first minimizer is the one obtained before the scale is sampled. The second component uses its full minimizing lift prior to restriction. Compute the old relaxed prices and take old price-attaining representatives. Any subtraction involving a join takes place here.
6. On the second component alone take the degree extension with the old references, their raw specializations and the sector summands of the unit. Use generators of the **new** degree clipped to the interval for the numerical optimization. The old clamps are used for choosing representatives of old prices.
7. At fixed $q$ take all occurrence indices together. Use one lower endpoint for each required quotient by joining the representatives of its predecessors. Then use the ordered filter $q,L,(N,s)$, outside inward. Only the averaged quotient symbols have to be admissible on this entire product.

## Detailed checks and rejected shortcuts

**A fixed source numbering.** For $n=k!$ take $M_n=n^{2k}$. For $R=A/B$ and $k\ge A,B,g$, $nR\mid n^2$, hence $(nR)^g\mid M_n$. For $g=0$ replicate the constant scalar block $M_n$ times. Replicating the entire pattern keeps $m_n/M_n$ fixed, and the physical normalization $2U^2=n^3M_nN$ cancels exactly against $Nm_n$. The coefficient and carry estimates require $\log(2M_n)/n\to0$. The dimension estimate $o(t)$ is taken at fixed $n,N$ and graph levels. This avoids an estimate on individually chosen heights of an increasing number of replicas.

**A shift does not authorize a free test.** If $K\sim tU$ then the shear with off-diagonal entry $2^K$ has log operator norm at least $K\log2$. It fits the charged input $G$. A permutation has norm one in both directions. The extra closure rows in the supplement can bound the sum of log dimensions by $t/h_0$ on selected witnesses. They cannot give the growing shear a vanishing cost. No uncharged use of that shear is needed for the source argument.

**Precision.** The parameters of 16/motion.tex are $a=e^{-x-\ell}$ and $b=e^{-x}$. Thus $\lim k_p/n>h+Db/\log p$ agrees exactly with the LW expression. The common digit cutoff may be chosen with a strict margin and then enlarged on any fixed list.

**Normalization.** Put $c=(Wd)^{-1/2}$. The normalized state's cost is $c^2h(f)$. Its ambient lift has score scale $c$, its centered norm is $c\sigma$ for old norm $\sigma$, and the reparametrized height of a unit indicator is $cH(U)$. Consequently the lifted level price at $s$ becomes
\[
 c H([Gf\ge s/c])
     =c\,h(f)\phi_\sigma(s/c)
     =c^2 h(f)\phi_{c\sigma}(s).
\]
To apply the same local test at a new duration $D$ use the old duration $D/c$ with length unit $c$. At the high join there is a further metric change $1/\Lambda$ and grade $R_0/|C|$. A common field and one common triple suffice on each component. No expansion inside a given local metric space is assumed.

**Price approximation and local identification.** With $P\le C$ choose $Y\to P$ in rank with converging old price. The inequality $h(Y\cap C)\le h(Y)+h(C)-h(Y+C)$ and lower semicontinuity give price convergence of the clamped old approximants. After extension the parallel calculation uses supermodularity of degree, as in the proof of the numerical-domain lemma. A finite-price representative of a support may lose degree. For example on the Boolean lattice over $j$ atoms with rank $1/j$ per atom let the degree be zero at both endpoints and $-1$ elsewhere. The degree is supermodular. The first atom represents the zero rank class, yet its degree is $-1$ throughout. Its best penalized value at fixed $p$ is $\max(-p/j,-1)$, tending to zero. For the application one only needs the degree lower bound and the local distance bound $D\Delta$ on specialization.

**Tail calculation.** At each component all subcuts of the original array have degree at most zero. For $Q=C/B$ this gives $H_Q(0)\le-d(B)$ and $P_Q(0)\le-d(C)$. These bounds vanish after the inner limits at fixed exhaustion parameter. Averaging $q^m$ copies at grade $q^{-m}$ retains the bounds on the means. The rank after the inner limits is $\rho_Xw_X$ even when $WR^g$ diverges as $q$ increases. Both calls are decreasing on nonnegative thresholds. This suffices for V2 Theorem 24.21 on the product.

**Why a separate ordered-limit argument helps.** For slope $j/i$ of mass $1/j$ the positive call at a fixed threshold tends to $1/i$ on every inner row. The product is admissible although no row is. The approximate-prefix lemma trims such rows by sorting strict numerical near-maximizers at $t_i,-t_i$, with $t_i\to\infty$. Each discarded rank is at most $(B+\epsilon)/t_i$. Their two wrong-side calls at zero are at most $\epsilon$, while the middle interval's two calls at $t_i$ are also at most $\epsilon$. The proof supplies uniform inequalities at all positive thresholds. For already row-admissible data the single-penalty lemma identifies the optimum in the inner class with the limit of the elementary component optima.

## Scope

This is an interface audit and a proof of the simultaneous selection and passage described above. Its PA interpretation relies on the fixed arithmetic presentation in 09/proof.tex, including bounded decisions and arithmetic diagonal selection. The stronger statement that all upper arrays, all optimizer costs and all later references have a common finite ordinary realization is neither assumed nor obtained. The underlying ordinary pressure, charged comparison, Gaussian lift, strict comparison, residual geometry and degree extension still enter by their named results. I did not reprove those results or an unrestricted theorem about arbitrary nonstandard towers. No weaker induction bound for the full argument is claimed.
