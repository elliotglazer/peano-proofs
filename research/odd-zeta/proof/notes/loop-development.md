# Ordinary-loop construction

17 December 2026 UTC. Initial calculation and changes of approach. See the actual manuscript for the full hypotheses.

## OZ-04. Avoiding tangential end points

The ordinary path $-1\to\pm i$ was an early candidate. The power series distribution relation
$$
 \mathrm{Li}_n(i)+\mathrm{Li}_n(-i)=2^{1-n}\mathrm{Li}_n(-1)
$$
holds for $n\ge2$. Correcting base point terms while identifying arithmetic markings at the two fourth roots would require handling two moving lower periods. The alternative path from a tangent at 0 to $-1$ has a simpler period interpretation but introduces a boundary condition absent from the ordinary cover of PS §11. The following calculation uses equal ordinary endpoints instead.

In the convention $\gamma\delta$ traverses $\delta$ first, let $x,y$ be positive meridians of 0,1 at $-1$ with the stem of $y$ in the upper half-plane. Substitute
$$
      X=\begin{pmatrix}0&0\\0&T\end{pmatrix},\qquad
      Y=\begin{pmatrix}0&1\\0&0\end{pmatrix}
$$
in $dP=(X\,dz/z+Y\,dz/(z-1))P$. The upper right entry is integration of $e^{T\int dz/z}\,dz/(z-1)$. For $x$ the outward and return segments have opposite orientations and the latter carries $e^{\tau T}$, with $\tau=2\pi i$. Thus the logarithm of $x$ has upper right entry
$\tau T \int_0^1 t^T\,dt/(1+t)$. For $y$ that entry is $\tau e^{-\tau T/2}$ in both the matrix and its logarithm. On tensors the centered $n$-th moment is the upper right coefficient multiplied by $2^n n!$, which yields $(2^n-2)n!\,\tau\zeta(n)$ on the first logarithm for odd $n\ge3$. This also exhibits why the left or right order of the logarithmic letters matters.

The first version used Lie powers $(\operatorname{ad}\log x)^j\log y$ for the pure columns. One can instead use $(\log y)(\log x)^j$ and work with the whole word subspace on which total exponent moments except the first vanish. The latter is a split linear condition over $\mathbb Q$ on both realizations and homogeneous for length on the de Rham side. The logarithms are truncated algebra polynomials. To recover one pure column at index $n$ use $j=n$ and divide by $2^n n!$. The ambient systems use independent copies for different $n$.

## OZ-05. Finite characters

Lift a loop to $r^N=z$ for $N=2^q$. At the base point put $r_j=\exp(2\pi i(j+1/2)/N)$ and mark an $N$th root of $1-r_j$ using the principal logarithm on the right half-plane for the argument $1-r_j$. The continuation initially at $j$ changes this root by $B_\gamma(j)$ turns in $\mathbb Z/N$. It ends at $j+m_\gamma$, where $m_\gamma$ is exponent about 0. For $x$ all these changes vanish. For $y$ only $j=0$ contributes one, by the direction of the upper stem. The integer moment is
$$
     \sum_j (-2j-1)^n B_\gamma(j)\pmod N.
$$
It is exactly the reduction of the centered linear functional of the truncated loop ring. Use the integer binomial formula for all moment comparisons before reducing. Formal exponentials with factorial denominators inside $\mathbb Z/N$ need not define any operation.

If $\sigma$ is cyclotomic $u$ and sends the chosen root at $j$ to that at $j'$ plus $c(j')$ turns, then $j'+1/2=u(j+1/2)\pmod N$, written integrally modulo $2N$ after doubling. The array changes by multiplication by $u$ plus $c(j'+u m)-c(j')$. On the indicated word subspace its effect after the first winding projection is
$$
    \begin{pmatrix}u&0\\u v_n&u^{n+1}\end{pmatrix},
   \qquad v_n=2n\sum_j(-2j-1)^{n-1}c(j).
$$
Only the first binomial term survives. The product of the $1-r_j$ is 2, so on a cyclotomic kernel moving the fourth root of 2 every sum here after dividing out $2n$ is 2 modulo 4. Even $n$ have the same formula but correspond to a cyclotomic coboundary. In particular one **must** test this apparent contradiction before relying on the construction for odd $n$. The distinction is the sign behavior of weights $(−2j−1)^{n−1}$ modulo 4. For odd $n$ they are 1, for even $n$ they are both signs and the product test fails.

The finite cover $r^N=z,\ s^N=1-r$ need not be a quotient of a low length characteristic cover. Instead use the finite ordered frame cover of their disjoint union. Conjugating the marked arrows in both finite fibers still gives one simultaneous loop, as witnessed by the component decomposition of the ordered frame cover. This prevents a hidden assumption about the nilpotence length of the finite permutation group.

## OZ-06. Rank and scalar estimates

For $g=(u,v)$ and $X=(T,Z)$ with $Xg=(Tu,Z_n+T^n v_n)$ use right translation on polynomials in weights $1,n$. Each $Z_n$ contributes one two-column system. A common positive Tate power turns every monomial substitution into a homogeneous map from tensor powers of the word systems. The denominator-free form of the inverse evaluation is
$$
       Q(T,Z)=T^d P(T^{-1},(-Z_n/T^n)_n).
$$
For ordinary degree at most $H$ take $d=(2k+1)H$. An ordinary degree filtration on these variables would fail to be invariant under translation, whereas the weighted degree is preserved.

A first plan adapted the rank induction of PS §16, using a weighted monomial triangle and finite-precision interpolation. Its effective version would need the small-sheet branch, the obstruction to a small section and large lists of repeated arithmetic calls. The shorter observation in the companion calculation is that the desired bound can depend arbitrarily primitively recursively on the coefficient data. At $K$ large even relative to $H$, a single rational active line is available at the central point. Give it weight $m$ far exceeding rank times the reference cost. The scalar projection nearly kills this line under a hypothetical small value. After changing the line by a controlled amount, the entire marked evaluation argument applies without any sheet. The resulting monomial space is obtained by restriction to the homogeneous word subspace, then by projection. For the forcing step the active line can be lifted once to the full product of words. A fixed comparison of the reference gauges at this exact central call handles both operations.
