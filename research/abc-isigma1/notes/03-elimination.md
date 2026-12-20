# 3. Bounds for the two eliminations at variable length

20 December 2026 · Coefficient identities

The relevant older arguments are [A §10](../../../releases/v1.28.0/abc4.tex#L3188-L3843), [F §6](../../../releases/flt-isigma1-v1.0.0/flt.tex#L1518-L1838) and [the earlier elimination check](../../isigma-transfers/flt/Review/elimination.md). That check is for $s=4096$. The present question concerns a single computation with $s$ supplied by the input. Here are the details needed to pass from that calculation to an arbitrary $s=2^{4N}$.

## Weighted count

After the two changes of coordinates for the marks and the $e$th power operation, weight is at most $(2s+1)2AP$. Energy is at most $s$ times this. These bounds index the entire input and equation arrays before deciding which energy cutoff works. An equation of energy $i$ uses only columns of energy at least $i$. For the second set of conditions, the first set has already forced all missing marked terms to vanish. A row at a position unreachable from surviving marked terms adds nothing. The weights for the row argument are powers of $1-1/t$ with $t=\tau P$. Consequently testing the cumulative surplus uses ordinary integer counts, even though it is established via estimates on reals.

The full geometric law is dispensable. For slot $j$ use the first $R'$ exponents and place the remaining mass at $R'=(2s+1)2AP+4t^2+1$. The true mean of this list is $q_j(1-q_j^{R'})/(1-q_j)$. Summing the loss in the weighted mean gives at most
$$
 \sum_{j=1}^{s-1}p^j+\frac{t^2}{R'}\sum_{j=1}^{s-1}\frac1{j^2p^j}
 \le 2P+\frac{2t^2}{R'} < 3P .
$$
For $j>1$ truncating the geometric list only decreases the moment bounded by $j/(j-1)$. To see it directly, the endpoint term is $(r^{(j-1)p^j})^{R'}$. The omitted portion of the finite geometric quotient has this term multiplied by $(1-r^{jp^j})/(1-r^{(j-1)p^j})\ge1$. The endpoint never contributes to a reachable monomial. The normalized number of base monomials in the source is bounded below by $2AP+1-2\mu$, with $\mu$ the mean for one vector. The sum of the three exclusions is at most $3((D+i_0)P-\mu+T'_0)$. The $e=1$ tail in $T'_0$ pays for replacing the first positive part by its linear term. There is no extra exclusion of powers $<0$.

Subtracting the bounds leaves the sufficient condition
$$
 (DP+3i_0P+3T'_0-\mu)/t < 2.68 .
$$
After charging $1/\tau$ for the ceiling and $3/\tau$ for the mean, the surplus in this inequality is at least $0.00864-7.132/\tau$. At the smallest $\tau=39321600$ this is $84932873/9830400000$. Its dependence on $P$ has disappeared. This is independent of the later reserve in [the prime-power calculation](02-saving.md).

## A descending computation and a return computation

The first elimination only needs a nonzero relation after clearing base denominators. Compute the bound list $a_0=2A$, $a_{j+1}=a_j(1+a_j)$ for exactly $2(s-1)$ updates before specifying the prime. Use $p$ greater than its sum. At length $d$ a polynomial of degree $a p^{d-1}$ has degree at most $a$ in the last slot. The derivation $\partial_z-z^{p-1}\partial_y$ on the last two slots has $p$th iterate $\partial_y$. The rank argument works because $a<p$. For $G=y^p$ it would fail. At that length the two determinants use fewer than $p$ differentiations of weight $p^{d-2}$ in all. After both removals the coefficient extraction in the short variables uses weight at most
$$
 2(p-1)\sum_{i=0}^{d-2}p^i=2(p^{d-1}-1).
$$
The downward list stores the short polynomial and a representation of its $p$th power. In the short polynomial the degree has divided by $p$, so the same bounds in units of the new largest weight apply. The return list starts at the polynomial in the two base variables and substitutes the saved identities in reverse order. Raising to the $p$th power sends derivative coefficient $\beta$ to coefficient $p\beta$. Differentiating a multiplier uses the product rule with its own increment indices, all included in the coefficient trace. At length $d$ the cost is at most $3p^{d-1}+p\cdot3(d-2)p^{d-2}$. The induction is on the existence of a verified prefix of a list. In particular there is no induction on the statement that some polynomial belongs to the ideal for all primes past an unspecified threshold.

## Which determinant gives the degree

The first determinant bounds are far too large to fix the number of digits. Over $k'=\mathbb F_p(t)(x_1,x_2)$ one localizes only in the bases. Reduce the list of $Y_i^{a_i},zu$ as in the paper, with $a_i=g/w_i$ in this second calculation. The first $m$ entries remain, since the list is shortened from its end and stops at $m+1$. The changes of generators use constants in $\mathbb F_p(t)$. For an algebraic relation of top degree $h$, its top homogeneous part stays nonzero at last coordinate one because that coordinate's exponent is determined by the other exponents. The $h+1$ distinct powers $1,t,\ldots,t^h$ per coordinate give a finite search.

In the quotient by **all** the translated relations, use the assigned weight counting $z\sigma u$ as $g$. The first reduction index $n'$ gives a strict decrease starting at $(n'+m)g$. A representation $1=\sum A_u u$ from the first elimination gives the assigned bound $g+\max\deg_\Theta(\sigma A_u)$ for $z$. Adding this to $(n'+m)g-1$ suffices for the table of multiplication by $z$. Its spanning list may be redundant. Apply the adjugate identity to the list itself, which includes one. Clearing the denominators of this identity gives $M(z)=\sum_{i=0}^m H_iG_i$ with nonzero leading coefficient in the bases.

For the quotient by $G_1,\ldots,G_m$ **alone**, use the genuine monomial basis. Every basis monomial has weight at most $W=\sum(g-w_i)$. The second table need only reach $W+g+\max\deg_\Theta H_i$. This covers the previous identity times any basis monomial, including every replacement of a term in $H_0$ subsequently multiplied by $G_0$ of weight less than $g$. It gives the finite matrix identity $T(G_0)T(H_0)=M I$. This explicit cutoff from the earlier check has been incorporated in the present paper. It is valid also when all the list lengths are nonstandard.

Each row of weight at most $P$ contributes a derivative factor. The number $u$ of such rows satisfies $u\ge\prod P/(mw_i)$ and $D'=\prod_i(g/w_i)$, so $D'/u\le[m(2A+1)]^m$. The power projection uses $q'=p^{h+u+1}$ and an occupied exponent class modulo $q'$. The original derivative polynomials have coefficients in the prime field. Projection therefore commutes with moving their Frobenius powers outside the coefficient extraction. Taking roots of coefficients in $\mathbb F_p(t)$ would be invalid in general. The final two base derivatives cost at most $2(P-1)$, leaving the result inside weight $3sP$. The degree factor delivered to the height calculation is at most $(6s^5)^{2s+1}\le L$ by [the variable estimate](01-parameters.md).
