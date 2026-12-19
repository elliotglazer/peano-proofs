# Integral lifts and the nonperfect symplectic case

## An explicit test on each residue label

In [§5, Central extensions and presentations](../transfer.tex), write $C_i=\mathbb Z^{X^i}$, $h=|X|$, and $\partial:C_2\to C_1$ for the exponent boundary. Choose the sign $\rho=-\partial_3:C_3\to C_2$ so that $\rho(x,y,z)$ is the left side minus the right side of the cocycle equation. This matches `RankThree/PerfectCover/HopfFormula` 19–61 at `a41915e0ff87cecea74bdae2913db9b498a39c90`. Put
$$
 T\mathbf e_x=\sum_z c(x,z),\qquad S c(x,y)=\sum_z(x,y,z).
$$
Summation gives identities **before** taking any quotient,
$$
 \partial T=hI,\qquad T\partial+\rho S=hI.
$$
In particular an integral vector $w\in C_2$ is a sum of rows exactly when $\partial w=0$ and $w=\rho k\bmod h$ for a vector $k$ with entries in $[0,h)$. For sufficiency take $d=(w-\rho k)/h$. Then $\partial d=0$ over the integers and
$$
 w=\rho(k+Sd),\qquad
 \|k+Sd\|_1\le\|w\|_1+5h^3(h-1).
$$
Indeed $\|Sd\|_1=h\|d\|_1$ and every row has norm at most four. Thus the finite search through $h^{h^3}$ possibilities gives a bound on the **expanded** integral derivation as well.

The discrepancy from computing cycles modulo $h$ can be specified exactly. Put $L=\partial C_2$, so $C_1/L=X_{\rm ab}$ by $\mathbf e_x+\mathbf e_y=\mathbf e_{xy}$. Let $D=C_2/\rho C_3$. There is a split sequence
$$
 0\longrightarrow M(X)\longrightarrow
 \ker\bigl(\partial:D/hD\to C_1/hC_1\bigr)
 \xrightarrow{\ \beta\ } X_{\rm ab}\longrightarrow 0,
 \qquad \beta(r)=\partial r/h\bmod L .
$$
Here $M(X)$ denotes integral cycles modulo boundaries, included by reduction. The bound above proves injectivity. Changing $r$ by a row or a multiple of $h$ preserves $\beta$. The section is $b\bmod L\mapsto Tb\bmod hD$ by the two identities. In particular $r-T(\partial r/h)$ is an integral cycle, with the original residue class precisely when $\beta(r)=0$. For $X=S_6$ the extra summand has order two.

More generally use the shifted label $(r-e,x)$ in $P$, where $e=c(1,1)$ and all coordinates of $r$ are in $[0,h)$. It belongs to $P'$ exactly when
$$
 b=(\partial r+\mathbf e_x-\mathbf e_1)/h
 \quad\text{is integral and has trivial image in }X_{\rm ab}.
$$
Necessity follows by writing a product of commutators in the letters, whose integral exponent vector vanishes. Indeed the central coordinate of two representatives of the same label differs by a row sum plus $h$ times an integral vector. Conversely take $z=r-Tb$. This retains the residue, and expanding $z-e$ into signed defects followed by $[x]$ gives an integral word of zero exponent vector for the prescribed label. The shift agrees with the normalized twist at `HopfFormula` 305–324, 441–449. The length is at most
$$
 3\|z\|_1+4\ \le\ 12h^2(h-1)+10
$$
since $\|Tb\|_1\le3\|r\|_1+2$. For a multiplication check the cycle difference is $z_1+z_2+c(x,y)-e-z_3$, of norm at most $12h^2(h-1)+8$. Apply the first bound to it. This gives uniform finite traces for saving and evaluating representatives even on a nonperfect base. For $h=1$ the identity has the empty word. The relabelling rule permutes the coordinates and commutes with both sums. No action on a chosen abstract decomposition of a multiplier is presumed.

## The marked group above $A_6$

There is an independent computation of the whole derived table in the exceptional case of `RankThree/GF2n/Tim79a34GriessSpS6` 17–67, 186–215 and `Tim79aCitedSp42` 11–26, used at `Tim79aFrontierFinal` 143–145. Suppose $X=D\rtimes\langle\sigma\rangle$ with $D$ perfect and $\sigma$ generating a cyclic complement. In this paragraph $D$ denotes the normal subgroup. Use the maps $u_D:U_D\to D$, $u_X:U_X\to X$ of §5. Writing $\alpha$ for conjugation by $\sigma$ and $\widehat\alpha$ for its lift to $U_D$, one has over $D$
$$
 U_X\simeq U_D/N,\qquad
 M(X)\simeq M(D)/N,\qquad
 N=\langle\widehat\alpha(m)m^{-1}:m\in M(D)\rangle.
$$

Let $H$ be the inverse image of $D$ in $P_X$ and $Z=\ker(P_X\to X)$. Then $H=H'Z$ and $P_X/H'$ is central-by-cyclic, hence abelian. Thus $U_X=H'$ is perfect. Evaluation of the $D$-letters in $H$ maps $U_D$ onto $U_X$ and $M(D)$ onto $M(X)$. Conjugation by a lift of $\sigma$ agrees on this map with substitution by $\alpha$, since the letter discrepancies are central and the exponent vectors zero. Hence $N$ dies. Conversely $(U_D/N)\rtimes\langle\sigma\rangle$ with action induced by $\widehat\alpha$ is a central extension of $X$. Its derived group is $U_D/N$. Evaluation from $U_X$ onto this derived group composed with the first map is the quotient of $U_D$, by uniqueness over $D$. This proves both identifications. All evaluations use [the maps on the saved words](../T12/Universal.md#1-the-image-on-a-possibly-nonperfect-group).

Take $D=A_6$, $\sigma=(12)$. In $M(D)\simeq C_6$ the lifted commutator of $(123),(456)$ generates the order-three subgroup. Its cube is one and its image in the [determinant cocycle extension](../T13/section.tex) is $8\bmod3$. Thus $\widehat\alpha$ inverts that subgroup and fixes the unique involution. It follows that $M(S_6)=C_2$ and $U_{S_6}$ is the perfect double cover over the specified $A_6$. In every stem double cover of $S_6$ the derived image has order $2|A_6|$, so evaluation identifies it over $A_6$. This carries the lift-square calculation for the product of disjoint transpositions in [Universal §7](../T12/Universal.md) with its given projection.

The restriction matters. Let $\Gamma=(U_D/N)\rtimes\langle\sigma\rangle$ above, with kernel $\langle z\rangle$ of order two. Pull it back along the reduction $C_4\to C_2$ using the sign map $\Gamma\to C_2$, then divide by $\langle(z,2)\rangle$ in the pullback. The subgroup $U_D/N$ embedded with second coordinate zero still injects and contains the order-two kernel, so this too is a stem double cover. The square of a lift of $(12)$ has changed from one to $z$. Hence a marked isomorphism of the full extensions would be false. The consumer tests the product inside the common perfect preimage, with involutory lifts imposed separately.

## Transport through the exceptional central four

For the second example in §5 use the prefix `LocalAnalysis/StandardType/GGTablePThreeTableZ`. At `Hopf` 33–42, 104–132 the given $\theta:H/Z(H)\simeq R$ and surjectivity of $u_R:H\to R$ already force $Z(H)=\ker u_R$ by order, since $\ker u_R\le Z(H)$. Thus, with $u_R=\theta_0\nu$, the map $\kappa=\lambda_p U_{\theta\theta_0^{-1}}$ carries the prescribed projection $\theta\nu$. Its kernel is the characteristic central two-part by [Universal §8](../T12/Universal.md). No prescribed generator of the central three is part of this comparison.

For `Cover` 148–207 let $\delta$ be the given automorphism of order three on $H$. It descends to $\delta'$ on the target, nontrivially by perfection and central displacement. Every fixed point of $\delta'$ has a $\delta$-stable fiber of size one or four, hence a fixed lift by counting orbits. Thus $\kappa$ maps the fixed groups onto each other, even when $q=2$. For the marked component $J$ of the first fixed group, `Centre` 18–35 gives $|Z(J)|\mid3$. Hence $J\cap\ker\kappa=1$, and mapping its subnormal chain into the second fixed group gives the component with exactly the same marking as in `Transport` 68–103. In particular the center comparison is on an isomorphic copy of $J$, even in the parameter with a nontrivial discarded four.
