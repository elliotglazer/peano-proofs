# Three tests for an additional scalar parameter

These are exploratory estimates on 17 December 2026. They concern the [four-site comparison](../four/modules/test.tex), the [line interpolation](../four/modules/transport.tex) and the [cyclotomic grid](../attempt/arrays/cyclotomic/records.tex). They are independent of the proofs of the arithmetic reductions. No new transport is assumed in those proofs.

## AX3-4. The issue at a rational denominator

Consider the three-by-three unitriangular group with entries $(x,y,z)$ in positions $12,23,13$. Put $e_x(u)=(u,0,0)$ and $e_y(v)=(0,v,0)$. Their commutator is $(0,0,uv)$. Suppose $\alpha$ has degree greater than one and an integer $a$ agrees with $\alpha$ at a chosen degree-one prime over $\ell$ to order two. With $\Delta=\alpha-a$ the word with $u=\ell$ and $v=\Delta/\ell$ has the correct central displacement. Both shifts have positive valuation there.

Take a buffer whose central offsets lie in $\mathbb Z+\mathbb Z\alpha$. Conjugating an $x$-offset $e_x(j)$ by $e_y(v)$ adds $-jv$ in the central entry. For an integer $j$ prime to $\ell$, the coefficient of $\alpha$ in this displacement is $-j/\ell$. It cannot be an allowed offset, by rational linear independence of $1,\alpha$. If one instead uses nodes $\ell j$, then the shift by $\ell$ is a shift by one in node units. The coefficient correction in the four-level proof required a parameter congruent to zero at the assigned prime. This example rules out those two particular uses of the correction. It imposes no general impossibility result on algebraic buffers.

There is a related formal test. In $\mathbb Z[B]$ put $I=(\ell,B-a)$. If every displacement along a simple edge belongs to $I$, the displacement at step $s$ in a word starting at the identity belongs to $I^s$. This follows by multiplication, since steps add in each cross term, and the same property holds under the terminating inverse. For $s\ge2$ the derivative at $B=a$ of any member of $I^s$ vanishes modulo $\ell$. Thus one cannot realize the formal central shift $B-a$ by this recipe. The test ceases to apply when the identity is only true after evaluation in an algebraic field, unless a degree bound lets one first lift the identity. The [polynomial-mask calculation](../attempt/price/notes/polynomial-masks.md) shows a similar issue after taking a Taylor approximation of a higher root.

## AX3-5. The effect of a shared index on one rank estimate

Suppose in the notation of the four-site comparison that, in addition to the helper label $i$, there is one of $N_0$ possible indices $t$ **shared across all $n$ channels**. Suppose that for each fixed $t$ the common-kernel and individual rank bounds there hold. Within each channel let the input dimension be $D b$, corresponding respectively to the address and the packet. Consider one pattern with $u$ common errors and $v$ individual errors, and suppose there are at most $M_0$ helper labels per $t$.

For any fixed $t$, each common error factors on the right through a quotient of dimension at most $Db\,e^{-\lambda B}$, by the intersection of its kernels over all $i$. Tensor the $u$ quotient maps and the identities on the other factors. For the resulting summands, the same upper bound on the rank of the product after taking this quotient follows from the ranks of the individual errors in the other $v$ factors. For a fixed $i$ multiply their ranks. For a stack add over its labels, or keep just the quotient dimension if this is smaller. On also summing over $t$, the horizontal rank is at most
$$
         (Db)^n N_0 e^{-\lambda B u}
                   \min\{1,M_0 e^{-\kappa Bv}\}.
$$
Here the factor is $N_0$ once. A separate $t$ selected independently in every channel would instead allow up to $N_0^n$ combinations. For $u+v>\beta n$, $\kappa=10J/\beta$, $M_0\le e^{JnB}$, $\log N_0\le\beta\lambda nB/16$ and $\log3\le\beta\lambda B/16$, summing the at most $3^n$ patterns still gives rank at most $(Db)^n e^{-3\beta\lambda nB/8}$. In the case $v>\beta n/2$ use $J\ge1$ and $\lambda,\beta\le1$.

A common change of input in all these maps for one fixed $t$ does not increase a rank bound. This must be a genuine common change across the relevant helper labels. No bound here supplies the second, vertical rank test or the missing map that informs the two outside sites of $t$.

## AX3-6. Why an interpolation tag is delicate

For an array polynomial of degree at most $d$ in $t$, a stack over $N>d$ nodes is sufficient to append the value at zero by a map at the stack site. If that array is multiplied by another polynomial to convey a tag, its degree must also be counted. For example suppose the first array spans every monomial of degrees zero through $d$ in its entries. If a tag supplies all selectors of the $N$ distinct, nonzero nodes, a putative map recovering the value at zero from the tagged evaluation vector fails even for scalars. With $d\ge1$ the polynomials $1,t$ suffice for this test. Applying the condition for $t$ to each selector forces the corresponding weight to be zero, and the condition for 1 cannot follow. This is an objection to universal scalar extrapolation. General matrix maps at a site may have additional structure.

One can omit $d$ nodes and use a polynomial of degree $N-d-1$ for the selectors on the remaining nodes. Taking cyclic translates of the omitted set makes each given node bad on a fraction $d/N$ of the translates. But the union of the bad supports over **all** the nodes is the entire set of translates for $d>0$. For the coordinate projections on these supports the common kernel is zero. Thus a claim about small rank for each label alone cannot justify the first rank bound in AX3-5. The geometry, rank estimates and price of communicating this parameter are still under investigation.
