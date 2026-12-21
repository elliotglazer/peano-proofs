# Coefficients, witnesses and induction

## A finite proof independent of continuation

Let $f_T(4+Z)=\sum_{i<K} b_{i,b}Z^i=\sum_{j<K}d_{j,T}(Z+3)^j$ with the cutoffs specified in the coefficient test. The direct idea of substituting $Z=0$ after bounding only the coefficients $j<J$ fails. The unrestricted part contains weights $3^j$. Even if every coefficient up to $K-1$ were below the threshold, the crude bound $3^K2^{-T}$ could be large since $K=\ell+T+4$. A genuine estimate is needed.

The useful linear functional takes a coefficient of a quotient. Put $m=K-J$. Modulo $Z^{m+1}$ multiply by $(1+Z/3)^{-J}$, extract $[Z^m]$ and divide by $(-1/3)^m\binom{K-1}m$. A monomial $(Z+3)^j$ for $j\ge J$ goes to zero because division leaves a polynomial of degree $<m$. A monomial $Z^i$ for $i\le m$ goes to

$$
(-3)^i\frac{(m)_i}{(K-1)_i},
$$

where each parenthesized power is falling. Thus the unknown high central coefficients disappear, while the weights at the starting center behave like a translation by at most $q=3m/(K-1)$. For $T=2J+5$ and $J=3(\ell+5)$ this is $(12\ell+72)/(7\ell+38)$, at most $31/18$ for $\ell\ge118$. The arithmetic test has $\ell\ge577$.

The elementary point count gives $|a_p|\le p$. Simply inserting this into the recursion with the triangle inequality loses the target $|a_n|\le n$. For $|a_p|\le p-1$ it suffices. For the endpoints $|a_p|=p$ normalize the signs and divide by $p^\nu$. The remaining recurrence has consecutive positive ratios in $[1/2,1]$ because $p\ge5$. The deletion of $2,3$ also removes all $n>1$ below $5$ and all progressions except $5,7$ modulo $6$.

After weighting the series, every contribution away from $1$ can be bounded by $n^{-3} e_m((31/18)L_h(z_n))$, with a common maximum over the given truncations. The polynomial identity for $e_m(L_h)$ in the article is an arithmetic substitute for exponentiating a logarithm. The coefficient recurrence has the constant supersolution $2$ in every positive degree. It gives $e_s(L_h(z_n))\le n$ exactly with no transcendental operations. Raising the weighted sum to the eighteenth power then bounds it by $n^{31}$. The desired summand is therefore bounded by $n^{-1-5/18}$, understood by comparing eighteenth powers.

A crude progression estimate could still cost too much. For $p=5/18$ the rational envelope

$$
r_a\ge a^{-p},\qquad r_n=r_{n-6}/(1+6p/n)
$$

is an upper bound for $n^{-p}$ because $(1-6/n)^5(1+5/(3n))^{18}\le1$. It has the exact telescoping increment $r_n/n=(3/5)(r_{n-6}-r_n)$. Starting at $2/3$ and $3/5$ gives $514/525$. The normalized sum has first contribution $1$ and is at least $11/525>1/64$. No error term from an infinite series enters. This is why the theorem survives arbitrary positive truncations, even wildly inconsistent choices across $i$.

The same functional permits other parameter choices. The two sufficient inequalities are $23m\le31(J-1)$ and $2^t\ge32\cdot3^J$. Taking $J=5c$, $t=8c+5$ uses $3^5=243<256$. The first inequality becomes $23\ell+238\le86c$. This gives a shorter search at a different precision for the same test. In particular, knowledge of exclusion only below the shorter cutoff suffices. Its last detected index already rules out every longer tuple.

## A second proof for a range of precisions

The following independent argument gives a weaker seed and records why consecutive precisions carry information even when only a local Euler series is available. It uses just the weaker $|a_n|\le n^2$, the same logarithm polynomials, and the original cutoffs.

First, if $b'\ge b$, then $|b_{k,b'}-b_{k,b}|\le2^{-b}$. To see this set $U=2^{2(k+b+3)}$, $H=2^{k+b+3}$ and $U'=4^{b'-b}U$. For $n\le U$, enlarging $h=U(b+2U+10)$ changes $L_h(z_n)$ by at most $2U2^{-2(b+2U+10)}$. Here $z_n^U\le1/2$ by the binomial theorem and $(1-z_n^2)^{-1}\le U$. For $k>0$ the increase of $L^k/k!$ is at most this change times $L_{\rm new}^{k-1}/(k-1)!\le n$. For $k=0$ there is no change. Thus the initial segment costs at most $4U^2 2^{-2(b+2U+10)}\le2^{-b-2}$. For each of the blocks $4^iU<n\le4^{i+1}U$,

$$
\left(\frac{L^k}{2^k k!}\right)^2
\le\frac{L^{2k}}{(2k)!}\le n\le(2^{i+1}H)^2 .
$$

The first inequality uses $\binom{2k}k\le4^k$. Multiplication by the bound $\sum n^{-2}\le1/(4^i U)$ for the block and summation give a total at most $4\cdot2^k/H=2^{-b-1}$. This proves the pairwise estimate using finite rational operations.

Fix the final $T=2J+5$, $K_*=\ell+T+4$, $b_*=T+3K_*+3$. Suppose every test at $j<J$ fails for $J-\ell-4\le t\le T$. At precision $t$ replace all starting coefficients by $b_{i,b_*}$ while retaining the original degree cutoff $K_t=\ell+t+4$. This changes any central coefficient by at most $4^{K_t}2^{-b_t}\le2^{-t-3}$. Hence each of these central coefficients has absolute value at most $2\cdot 2^{-t}$.

For $J\le k<K_*$ compare the polynomials at $t=k-\ell-4$ and $t+1$. They differ by exactly $b_{k,b_*}Z^k$. Summing the first $J$ central coefficient bounds yields

$$
 |b_{k,b_*}|\sum_{j<J}\binom{k}{j}3^{k-j}
 \le 3J2^{-t}.
$$

The sum is at least $4^k(1-k/(4J))\ge4^k/4$ by summing $j\binom{k}j3^{k-j}$ and using $K_*<3J$. Thus $|b_{k,b_*}|\le192J\,2^\ell8^{-k}$. The high central tail evaluated at $4$ costs at most

$$
 \sum_{J\le k<K_*}6^k|b_{k,b_*}|
 \le768J\,2^\ell(3/4)^J
 \le768J(7/8)^\ell <1/8.
$$

For the last comparison $(7/8)^6<1/2$, and $(\ell+5)(7/8)^\ell$ decreases for $\ell\ge2$. At $\ell=576$ the bound is already below $2^{-75}$. The low terms cost at most $1/32$, contradicting $b_{0,b_*}\ge1/4$. This alternative detects some success at a precision at most $T$. The quotient argument gives the stronger single-precision conclusion and does not require the pairwise estimate.

## Negative witnesses and induction

For an arbitrary coefficient index, success is a positive existential event. The statement that the index is first also contains a negative universal event. Searching increasing pairs of index and precision can return a nonminimal index. For example let $\mathsf V(1,0)$ hold and $\mathsf V(0,t)$ hold first at a large $t$. The existence of a small seed controls the domain of minimization but gives no witness bound for lower indices.

In the absence of a least success the predicate $\exists j,t\,[j+n\le k\land\mathsf V(j,t)]$ propagates from $0$ through $k$. This is legitimate $\Sigma_1$ induction without the hypothesis of nonminimality in the induction formula. A bounded table of answers to the alternative searches $A(m)\lor B(m)$ is even simpler. Taking the least recorded coefficient together with the seed forces a tuple answer there. No use of exclusion or negative vanishing assertions occurs. The digit construction in the article shows that passing from separate total answers to this conclusion is exactly as strong as $\mathrm B\Sigma_1$ for unrestricted elementary tests.

When some tasks can be unanswered, collecting the answers conditional on success uses a different principle. Maximize the number of tasks answered by one finite stage. This works in $\mathrm I\Sigma_1$ and induces finite comprehension for all $\Sigma_1$ questions on the given domain. A computable bound on such a stage for universal machine traces would decide the halting problem. The quantifier form is $\forall a\,\exists s\,\forall i<a\,\forall z$ followed by a bounded check, placing the statement at $\Pi_3$.

For minimization under an external graph of real answers the finite comprehension argument requires an arithmetic presentation of all comparisons in one stage. If jointly coded comparison arrays exist at every stage, the pair coloring argument stabilizes all comparison bits for every fixed finite table along one infinite subsequence. Once a table is specified, the code of the winning candidates can be read at a single sufficiently late row. The argument neither supplies the arrays from local feasibility nor permits a second automatic limit. In particular a choice depending on a new coordinate that grows with the stage need never stabilize.

## Exact consequences for arithmetic proofs

With a primitive recursive matrix, the match is $\Pi_2$ after universal closure. A proof in $\mathrm I\Sigma_1$ yields a primitive recursive witnessing term with a proof of its correctness in primitive recursive arithmetic. The actual numerical heights and precision need no independent search to prove totality once that witness has been extracted. Conversely a proposed primitive recursive bound without an internal verification supplies only a new universal claim.

There is a useful exact relative statement. Adding all true $\Pi_1$ sentences to $\mathrm I\Sigma_1$ proves a uniform match exactly when a primitive recursive bound exists on the standard inputs. For necessity, finitely many universal axioms are used. A witness extracted after discharging them produces either a match or an explicit violation of a used axiom. For sufficiency, the universally quantified bounded check using the proposed function is itself true $\Pi_1$ after computation coding. This also explains why adding ordinary growth and exclusion as true universal facts cannot circumvent the primitive recursive bound question. An input of form $\forall u\,\exists v\,Q(u,v)$ is different. Discharging it yields a $\Pi_3$ implication and extraction can depend on an oracle supplying the $v$'s.

The regulator comparison in the separate point-height argument can be combined with this statement under its standard-model hypotheses. In that setting existence of a primitive recursive $K(E)$ with $\mathcal R(E)\le K(E)|d_r|$ characterizes provability of the match after adjoining all true $\Pi_1$ sentences. It does not settle provability in the base fragment.
