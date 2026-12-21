# Research notes on the signed level 243 calculation

## The two cubic characters

The extended-type calculation in [Breuil, Conrad, Diamond and Taylor, §3.4](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=21) suggests separating the first cubic mark from the second. Their [§4.6](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=29) motivates retaining the Frobenius relation together with inertia. These are comparisons with the classical problem. The proofs here compute the finite actions and the sign directly.

In an element with bottom left \(3c\) normalize both diagonal residues to one. The first mark is \(b+c\). On its kernel the trace half is \(1+3l^2\) modulo nine, where \(l=(b-c)/2\). This converts multiplication to \(l+l'+3ll'(l+l')\). Choosing representatives \(s=0,\pm1\) removes the carry exactly. With representatives \(0,1,2\) the calculation at \(1+1\) would instead report a spurious carry. Thus the possible second coordinates can be written \((l-s)/3+js\). Multiplication by a diagonal unit induces the same quadratic sign on both marks. Fricke inverts the first and fixes the second.

The change \(z\mapsto z/9\) exposes two further cyclic steps. On the old kernel impose \(b=0\bmod3\), then \(b/3=0\bmod3\). This avoids a projector of degree nine from the upper level and avoids assuming the terminal subgroup normal in the full three-line group. At each step the projector to the invertible part of \(T_s^2\) is safe. The operator \(T_s\) itself interchanges the cyclic characters, a reason to defer its eigenvalue test.

## Why both signs survive old projections

For a free cyclic regular representation over the residue field, write \(u=\delta-1\). The top and bottom pieces of the \(u\)-filtration have the same operators as the invariant piece. On the middle piece conjugation by an operator acting by inversion inserts a minus sign. At the first step this affects both \(T_s\) and Fricke. At the second step it affects \(T_s\) alone. For a fixed good list \(\lambda\), write \(\lambda^\star\) for its quadratic twist. If \(A\) denotes the character at exponent one, the final zero-norm character of sign \(v\) is
\[
  2 A_{\lambda,v}+A_{\lambda^\star,-v}
     +2 A_{\lambda^\star,v}+A_{\lambda,-v}.
\]
One initial sign therefore feeds both final signs.

A computation of residue dimensions on the whole space would lose the old type. Reduction of the old projector can be meaningless at a cubic or even at the \(Y\)-eigenprojection at two. Instead the equality above holds as an ordinary character identity of the old finite group. On elements of order prime to three use all integral eigenprojections. On the other elements all the participating traces vanish by the section and crossed-homomorphism calculation at each of the three levels. Only then evaluate the characteristic-zero identity on the old projector.

With full labels modulo eight the raw extension of Fricke on induction squares to the central scalar \(3^{-1}\). Using \(\chi(3)^{-1}\) before the final twist produces an involution. The same factor comes from pushing the translation \(a/16\) across a matrix congruent to \(\operatorname{diag}(1,3)\), which replaces \(a\) by \(3a\). This also checks the normalization when retaining a primitive cubic \(Y\)-eigenvalue.

## Determining the sign on the leaves

Use \(i^2=-1,\ \pi^4=3,\ \beta=\pi^2,\ \delta^3=3g\). The character index \(j\) is chosen so \(2^{1+j}g\equiv\pm1\bmod9\). This makes \(T_*=(2^{1+j}g)^{-1/3}\) a rational local root. At the leaves over \(\pm1\) use \(\upsilon^3=2\) and \(\kappa=-i\upsilon T_*^2\). Changing \(\upsilon\) changes the Kummer coordinates. One must include the corresponding change of the ordinate normalization \(\gamma_{r_0}\).

For \(r_0=\pm i\), set \(b=i\beta r_0^3=\pm\beta\). With \(x=a-1\) at \(S=r_0\), \(X=x/b\), \(R=(1+a^3)/2\), solve
\[
 X=(1+bX)^4(1+bX/2)^{-1}R^{-2j}.
\]
The terms through \(b^3\) give \(X=1+b/2-2jb^3\bmod b^4\).
This yields
\[
 -\frac{X+bX^2+X^3}{16R}=-2+(1-j)b^3\bmod b^4.
\]
Dividing by \(-2\), the ansatz \(1+bt\) for a cube root gives \(t^3+t=(j-1)/2\) on the residue field. Choose \(t=j-1\). The resulting \(\gamma_{r_0}\) has factor \(-\upsilon\), while at zero the factor is \(-1/\upsilon\).

On \(S,H\) a simultaneous infinitesimal multiplier \(1+v\beta\) and its inverse shift \(H/(1-S^2)\) by the multiplier \(1-v\beta/(1-r_0^2)\) to first order. Under relative inertia the powers of \(\upsilon\) just computed cancel this shift. For \(\Theta=\tau\phi^{-1}w\) the correction from the term \((j-1)i r_0^3\beta\) cancels the shift instead. Omitting that term would leave an unwanted translation for two of the three indices.

Pullback on divisor classes sends a point to its inverse geometric image under the correspondence. At the independent labels this is decisive. The marked-line quotient sends normalized coordinates to their cubes with row correction \(\operatorname{diag}(1/3,1)\). The adjugate has correction \(\operatorname{diag}(1,1/3)\), agreeing with coefficient Frobenius. Consequently \(\Theta\) returns each sheet and induces \(X\mapsto iX,\ Y\mapsto-Y\). Cubing this sends \(X\) to \(-iX^3\).

On \(Y^3+Y=cX^2\), each \(\sigma\) translates \(Y\) by \(-ic\). The difference from the inverse translate has \(X\)-coordinate \(iX^3\). This forces the minus sign in
\[
 \sigma-\sigma^{-1}=[-1]\tau F_C\mathfrak w^{-1}.
\]
The unramified deck correction used to define the trace representation is exactly the correction in the normalized Fricke involution. The sign required for the short equation is therefore \(-\bar g\).

## Integral passage

The argument for the dual uses an identity on the smooth ambient formal group. Cancelling Frobenius on a finite nonreduced coordinate ring would be invalid. Compute the transpose of dual Frobenius from the diagonal terms of the triple coproduct and cancel before restricting. The resulting equality \(V=-F\mathfrak w^{-2}\) becomes \(V'=-F'\) on the normalized sign. Transposition gives the same third sign on the dual.

There are two different uses of the factor three in the tower. One spare digit removes the graph slopes in characteristic zero. On the special fiber multiplication by three then removes the contributions of the outside and old components and the graph. It does not follow that the original special subgroup is entirely supported on the new leaves. For the latter passage the equal-order interval in the descent theorem gives a surjection after multiplication from the higher filtration term onto the desired block. Its pullback is injective and factors through the new leaf subgroup. Dualizing reverses injectivity and surjectivity, enough for both tests. All layers use the same auxiliary quotient.
