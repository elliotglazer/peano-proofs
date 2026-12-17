# Scaling motions, tags and projection on the mark equations

17 December 2026 UTC. These are mathematical working notes. Some of the proposed mechanisms below fail. Only the specific supporting lemmas in [the cyclotomic text](../checks/cyclotomic.tex) have been through the accompanying [author check](../checks/cyclotomic.md). The ordinary and branch reductions have their own [scope](../checks/arithmetic.md). I use the group, packet and mask conventions of the four-level article identified in the [guide](../PROJECT.md).

## AR3-A01. What scaling a formal motion would buy

For one record put \(\alpha^k=v\), \(u\) an integer congruent to \(\alpha\) at the chosen place over the simulation prime \(\ell\), and \(\delta=u-\alpha\). Replacing the central translation by \(t^{s-1}\delta\) permits a word of \(s\) first-step motions with shifts \(\delta,t,\ldots,t\). With a formal variable \(t\), matching of the conjugated node offsets is done on masks with polynomial entries. Evaluating only after matching keeps each permutation constant in \(t\). In characteristic zero the scalar interpolation matrices then depend polynomially on \(t\). Their coefficients, to be discussed separately, need not be small at the target place.

Here is why a matrix congruence for \(\delta\) alone is insufficient. In the three-by-three group put \(e_{12}(a)=I+a E_{12}\), and use the analogous notation in the other two positions. The relation
\[
 e_{12}(\delta)e_{23}(j)e_{12}(-\delta)=e_{23}(j)e_{13}(\delta j)
\]
makes the permutation for the second motion depend on the formal offset \(\delta j\). Even if the matrix for the first motion is the identity modulo the place, the matrices for the second motion and its reverse at a different prefix are conjugated by *different permutations*. Reduction of scalar entries leaves those permutations unchanged. The constant coefficient of the full motion can be the identity when \(t=0\), without the coefficients of positive \(t\)-degree being zero modulo the place. This is the obstruction to a direct use of high radial derivatives below.

## AR3-A02. A finite reciprocal formula and positive slots

The ordinary polynomial \(A_D(t)=\sum_{i<D}(1-t)^i\) satisfies
\[
           t A_D(t)=1-(1-t)^D.
\]
On helpers take \(t\equiv1\bmod\ell^a\) and a second variable with value \(s'=(1-t)^D/t\). The expression \(A_D(t)+s'\) then inverts \(t\), and \(s'\) has valuation at least \(Da\). A movement with \(V=t\delta\) can be read at a helper using
\[
                   \chi=\alpha+V(A_D(t)+s').
\]
The target uses \(V=t=s'=0\). With ordinary monomials only, the high degrees in \(t\) could conceivably be paid for by powers of the small base of \(V\). In fact each term in bidegree \(t^i V^j\) after this substitution has \(i\le Dj\). Taylor transfer of base powers beyond a given jet order would introduce ordinary \(V'\)-factors of high valuation at the chosen place.

This argument fails for a Witt coordinate. Already in length two, the top slot of the product \(V R\) contains \(V_1 R_0^p\), with no factor of \(V_0\). In length \(s\) there is a term \(V_{s-1}R_0^P\), \(P=p^{s-1}\). Raising it to the \(h\)-th power can give large \(t\)-degree proportional to \(DhP\) with no base powers of \(V\) available for the proposed payment. Replacing the inverse by the Fermat power \(t^{p-2}\) at nonzero points only establishes a scalar identity at the points. That substitution does not establish agreement through the required Witt jet order.

## AR3-A03. Homogeneous coordinates and two-row shears

One can transport \((T,W)=(\delta^s,\delta^{s+1})\) by words of \(s\) small factors. A rational decoder would read \(W/T\). After clearing denominators a polynomial decoder has an extra factor \(T_0^d\). Multiplication by this factor on formal radial power series sends a coefficient of index \(i\) to the coefficient of index \(i+d\), so a long jet may absorb this loss. However the ordinary target value of \(T\) is zero. Recovering a nonzero answer now requires a radial coefficient with index at least \(d\).

I considered two first rows in an upper unitriangular group with the same tail, with no entries joining the first two rows. The shear
\[
                (T,W)\longmapsto(T,W+\delta T)
\]
on the row vectors commutes with simultaneous unit scaling. If the central coordinate of \(T\) is zero, this loses the top Witt slot of the slope. Indeed changing \(\delta\) by an element of \(I_{s-1}\), the ideal of the last slot, changes only noncentral first-row entries, each by an element of \(I_{s-1}\). In the quotient by the right normalizing subgroup every such change is invisible. More explicitly the quotient of the two matrices on the right is a matrix with these changes as its first-row entries, since there is no transition between the two rows. An operation independent of the slope cannot later recover the distinction by these input indices alone. Starting with a unit central coordinate instead requires controlling the full displacement.

A related scalar test uses the matrix \(R(t+u)\) on coefficients in a nilpotent variable \(u\). Its multiplication operator is block triangular with \(R^{[j-h]}(t)\) at row \(j\), column \(h\) for \(0\le h\le j\), using Hasse derivatives. Extrapolating \(t\) to zero at the middle site leaves all the positive derivatives at zero. Selecting row zero avoids these terms but cannot read the positive derivative needed after clearing \(T_0^d\). The permutation calculation in AR3-A01 prevents a general assertion that the extra coefficients are zero modulo the simulation prime.

## AR3-A04. Small values on one side of interpolation

Here is a height tradeoff with a precise algebraic statement. Take a nonzero integral target \(z_*\) and a Laurent evaluation vector \((z^j)_{-d\le j\le d}\). Replace the entry at \(j=0\) by 1 and each other entry by
\[
     \begin{cases}
        (z-z_*)z^{j-1}, & j>0,\\
        z^{j+1}-z_* z^j, & j<0 .
     \end{cases}
\]
The two triangular blocks have diagonal entries \(1\) and \(-z_*\), respectively, in increasing order of absolute exponent after the constant. Hence the change is invertible over the ground field and after any reduction avoiding \(z_*\). At \(z=z_*\) all the nonconstant entries vanish. At a root of unity every entry is integral and every infinite norm is at most \(1+|z_*|\). The same statement on products of evaluation vectors follows by tensoring, paying each log bound once per parameter.

This can exchange a cost proportional to the degree times the target height for a cost proportional to the number of variables times the target height. The latter is still a cost at every helper position in a long tensor word. For example, if \(m\) positions are used, a helper contribution of order \(H\) leads to an upper-bound term of order \(mH\), against an available saving of scale \(TH\). Choosing \(T\) much bigger than \(m\) creates a second problem when exterior index sizes grow at least linearly in \(T\). The four-site bound charges a wire to communicate those indices, whereas the price gain from recovering a position is only \(e_{\rm gap}\log m\). Exact membership of the target difference in the helper stack by the interpolation lemma does not by itself remove the repeated height charge.

## AR3-A05. Why projection on the whole family is difficult

A potential short route was to discover one ordinary row annihilating the difference matrix on every parameter, with a nonzero target entry and weighted degree at most \(kT/16\). An ambient Frobenius trace calculation suggests assigning exponent \(P_j=P/p^j\) to slot \(j\). If the equations in these slots have degrees of scale \(k p^j\), multiplying by their \((P_j-1)\)-st powers would cost only order \(kP\) per equation before taking the trace. The issue is descent. The powered equation in slot \(j\) need not belong to the lower projected ideal because it contains earlier variables raised only to \(P_j\), below their own assigned exponents.

For example, the sum of \([x]\) and \([1]\) in length two has second slot
\[
          C_p(x)=\frac{x^p+1-(x+1)^p}{p}\pmod p .
\]
Every power \(1,\ldots,p-1\) occurs. Its coefficient in degree \(i\) is \(-\binom{p-1}{i-1}/i\) modulo \(p\), nonzero by the binomial formula. A projection retaining the exponent class \(p-1\) in the earlier variable need not kill a multiple of this term. The same issue occurs for derivatives along the algebraic curve of Teichmüller lifts.

There is now a stronger obstruction. The [last section](../cyclotomic/projection.tex) of the cyclotomic calculation rules out the proposed ordinary row on the full Laurent family for legitimate shifted representatives. The key step was to separate auxiliary freedom from the three marked products. Removing the free variables by highest translation coefficients leaves a regular function in a graded ring of the combined marks. The regularity proof needs the combined factors \(G_i\), since using separate quotient records and assuming that the union of pairwise intersections is harmless would require justification. The proof gives separate cancellations at \(g_\nu\) and at \(x_1,x_2\), and charges the actual height of a power quotient when evaluating at a rational section. These details and the scope of the obstruction are in [AR3-Y06–08](../checks/cyclotomic.md). A smaller family might still be useful, but it would need to support the exact interpolation at the target as well as the residue-field identities.
