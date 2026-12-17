# Fresh labels, repeated anchors and the point where the hypotheses matter

17 December 2026. Development notes, written for this handoff. The display-level arguments here retain the failed tests and the hypotheses that repaired them. The scoped transfer theorem is in [short.tex](../short.tex). The earlier prompt to these tests was [the first star note](../../root/notes/stars-01.md), SHA-256 `81495c1e58cac9db00faa7d09dcdfb67537179a00f7aac2c597d9844aa015880`. In what follows $\mathrm e(t)=\exp(2\pi i t)$.

## HB-N01. An explicit signed functional with two exceptional positions

Can bounded character moments, consistent restrictions, exchangeability and repeated-anchor shift invariance on unmarked sites by themselves force all fixed pair characters to be one? The answer is negative. This is a statement about the strengths of the proposed premises. The functional need not be a product of actual star waves with integrable individual factors.

Take $G=\mathbb F_{11}^2$, $q(x,y)=xy/11$, $B((x,y),(u,v))=(xv+yu)/11$ and $R=\mathbb F_{11}\times\{0\}=R^\perp$. Put $S=\{0,1,-1,2,-2\}$. The ordinary and exceptional complex measures are
\[
 \mu(x,0)=\frac1{11}\sum_{a\in S}\mathrm e(-ax/11),
 \qquad
 d(x,1)=\frac1{11}\mathrm e(-5x/11),
\]
zero elsewhere. With the positive frequency convention their transforms in $x$ are $1_S(t)$ and $1_{\{5\}}(t)$. For $n$ sites and a prescribed symmetric binary pattern $X$, take the coefficient functional
\[
 L_X(F)=\sum_{1\le i<j\le n}
  \int F(z)\,\mathrm e(P_X(z))\,
         d(d z_i)\, d(d z_j)\!\!\!\prod_{\ell\ne i,j}\!\mu(d z_\ell).
\]
Here $d(d z_i)$ denotes summation with the complex measure named $d$. The pattern contributes $P_X=\sum X_{ii}q(z_i)+\sum_{i<j}X_{ij} B(z_i,z_j)$. For unconditioned moments average over the independent uniform bits. One may add the point mass at the all-zero list to normalize the constant moment to one. The assertions below concern the displayed term.

* This is equivariant under simultaneous permutations and changes under flips by the specified phase. In marginalizing an untested ordinary position, its $x$ coefficient from the exceptional labels is in $\{0,1,2\}$. Its transform is one there. An untested exceptional position has its loop and mutual edge contributing at most two, so its transform vanishes. Thus the restrictions are consistent even for fixed bit assignments.
* For an arbitrary product of star characters let $t_i$ be the extra frequency in $x_i$. To contribute, every exceptional position has to satisfy $t_i\in\{3,4,5\}$. At an ordinary position a frequency in this same set would give $3,4,5,6$ or $7$ after adding at most two, never in $S$. Thus there is at most one possible exceptional pair for any given character product. Its value has modulus at most one, independently of the number of sites and of the binary assignment. A bounded number of extra label projections is harmless by finite Fourier expansion.
* At most two labels lie outside $R$, and freely repeated generating anchors can therefore occur only inside $R$. Shifts by $R$ on otherwise untested positions are invisible. In fact such a shift is constant on the ordinary labels, and an undetected exceptional position still sums to zero. Forcing the edges from repeated ordinary labels adds exactly such shifts. The polynomial-in-tail-length argument cannot by itself distinguish the two exceptional labels.
* Take $F=\mathrm e(5B(z_1,z_2))-1$. In the term with the exceptional pair $1,2$, the fifth power cancels both exceptional frequencies precisely when the two loops and their mutual edge are all zero. All other terms vanish since an exceptional position is untested. The averaged value is $1/8$. This displays a test vanishing at the trivial phase whose moment is nonzero. It also works after specifying repeated marks at $(1,0)$ on additional sites. These have $\mu(1,0)\ne0$ by the nontrivial geometric sum of five eleventh roots. Each edge to a mark contributes an average $(1+\mathrm e(1/11))/2\ne0$ in the exceptional term. Alternatively prescribe these edges zero.
* The optional point mass is compatible with the uniform character bound since a nonzero contribution of the displayed functional requires a shift at each of two exceptional positions. With the point mass the uniform bound two always suffices. [Exact controls](../checks/stars.py) reduce integer powers modulo the eleventh cyclotomic relation. They are illustrative.

This example does not refute the theorem in the manuscript. It shows why a proof just at the level of signed partially supported label functionals would have needed an additional inference. The actual tensor proof uses inequalities on the individual slots. Another, different obstruction using genuine coupled waves and atomic cyclic projections appears in [the separate example](../../bridge-energy/obstruction.md), edition `b7071d3b925f541a06ba831fdf19757803d8435f83d1b286d36903f283c6f8b2`. That example is historical motivation for the distinction. Neither counterexample is a premise of the positive argument.

## HB-N02. Why the radical is the issue in a direct shift argument

The trial starts from fixed labels on marks generating $J$ with many copies. Restoring independent incident edges gives independent subset-sum shifts of full support on $J$. Averaging over uniformly chosen positions then permits the insertion of prescribed $J$ shifts at otherwise indistinguishable sites. If a moment with a fixed target polynomial $\Phi$ were known unchanged by independent Haar shifts on $K=J^\perp$ on arbitrarily many extra sites, the restored law on **those sites** would have full support $J+K$. For $J\cap K=0$ this is all of $G$, but the sites carrying $\Phi$ are distinguished. One cannot insert $K$ shifts there merely by using an exchangeable test on the extras. With $J\cap K\ne0$ even the extras only see $J+K=(J\cap K)^\perp$. The example HB-N01 realizes the latter difficulty exactly.

A related shortcut would be to note that a signed functional vanishes on assignments with more than a fixed number of labels outside some $K$. For a fixed $w\in K^\perp$ the expansion of $\prod_i(1+(\chi_w(z_i)-1))$ on $n$ unmarked sites is polynomial in $n$ of bounded degree in the binomial basis. Boundedness forces that polynomial to be constant. The inference gives the insertion of a $K^\perp$ shift on an unmarked site. It says nothing about its Fourier coefficients after an additional arbitrary offset on this same site. Multiplying first by arbitrary shifts consumes that position as a mark. The distinction is present even in consistent tables for all binary assignments.

## HB-N03. The positive replacement

Write the ambient group as the product of the $k$ slot groups. For a totally isotropic $L$ the right absolute-summation test at counting exponents $1/2$ is
\[
      |U|^2\le\prod_i|\pi_i U|\quad(U\le L).
\]
For $L$ of size $\sqrt{|K|}$ violating this, the absolute norm bound can grow exponentially in the number of slots being sampled. For instance inside three hyperbolic planes over $\mathbb F_2$ take
\[
      L=\{((x,y),(x,z),(x,y+z)):x,y,z\in\mathbb F_2\}.
\]
The signed sum of the refinements $xy/2$ vanishes there, as does the polar. The slice $x=0$ has order four while the three projections have order two, yielding $16>8$. Frequency concentrations along these slices are precisely what a bound on individual cyclic projections rules out.

The successful operation is to maximize $|L\cap\prod U_i|^2/\prod|U_i|$ over coordinate boxes, breaking ties by the largest volume. In the quotient the inequalities are **strict** on every nonzero subgroup. If the full box was ineligible, at least one proper coordinate remains. A first projection to these quotient labels, followed by common shifts on $L^\perp$, retains the original value. Taking absolute values at this stage now gains a power of a cyclic maximum. The proof in DB1 works for each translated tuple, including translations left over after a change in the common shift law. One cannot take all absolute values before this regrouping. The finite example above and the exhaustive small controls in [diffuse.py](../checks/diffuse.py) also show the role of the tie rule.

If $L=L^\perp$ and the counting tests hold, absolute sums on $L$ are bounded. A misplaced target $b$ makes $L\cap b^\perp$ proper. A nontrivial additive restriction $q|_L$ makes $L\cap\ker q$ proper. Flipping fresh target edges or loops damps every exception by a factor $\rho<1$. Testing a short randomly placed prefix in a longer word then costs $O(s/n)$ with an explicit constant and leaves just the smaller subgroup. This is DB3–DB4. In a special case of signed copies of one wave, $\ell(a)=2q(a)-B(a,a)$ is additive. If the signed sum of the labels is zero and their signed diagonal pairing vanishes, the signed loop has order dividing two and a fair binary loop kills it exactly. The general damping argument avoids needing this simplification.

## HB-N04. How the finite proof shortened

The first full version [diffuse.tex](../diffuse.tex) applied the entire [finite interval and transfer lemma](../drafts/01-flags.tex), followed by inversion over the subgroup lattice. This remains a route to the diffuse result. Its independent check is [HB-F01–05](flags-audit.md). For the diffuse theorem a weaker input suffices. After projecting to a bad marked tuple, all isotropic $L$ are already small by DB1–DB4. It therefore suffices to prove the asserted smallness simultaneously for **every** $L$. At the non-one nodes of the interpolation grid one can replace a fixed number of shifts by uniform shifts on a strictly larger support. Freeze all other shifts as old translates. This allows direct induction on the smaller annihilator. The number of nodes and absolute interpolation coefficients are independent of the length of the averaged word. Only the frequent-coset estimate pays the number of words, **after** choosing the length and before taking the unused reserve. This is [the DB6 fragment](../direct.tex).

An alternative trial expanded all $t$ prescribed labels at the outset and handled every surviving non-isotropic relation by direct suppression. This would have required an error per word of order $|K|^{-t}$. Since $t$ itself depends on the diffuseness prefix $s$, such a deduction would allow the acceptable threshold on $d(s)$ to decrease with $s$, a requirement absent from the application. The interpolation proof was chosen to keep the threshold independent of $s$.

