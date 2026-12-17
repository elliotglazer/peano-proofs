# Review of the linear Corollary 18

Scope on 17 December 2026 UTC. I read the [insert](../editor/cor18.tex), SHA-256 `4585be543df41dd57aaede183e130c8fe745651a60f1745e915cd66b08e9d1b3`, and [assembly](../editor/double.tex), SHA-256 `f62c3702351ef10e8240c88f0fdfda40e36446397fa2504ad50f4b876fac18c2`, especially lines 924–988. I checked the new inputs and calculations independently of [the accompanying arithmetic checks](../editor/check.py), SHA-256 `fb407265048a31a66837ff7e9c842397fa17d3991f7466a4956d4f7b82726e02`. The [shorter proposal's record](../short/VERIFICATION.md) identifies the unchanged Astra Corollaries 2 and 17, equation (26) and the three-dimensional transfer.

## HE1. Seven labels

[King Tat Wong, arXiv:2612.19123v2](https://arxiv.org/abs/2612.19123v2), §§2.2–2.3, 5, 6.1–6.3, Appendix A. The source TeX and ancillary file have the digests in [the data inventory](../review/eight-proof/SOURCES.md). I use the first profile's radial lower bound, Theorem 6.1, and its fixed matrix tests. The density conclusion alone would not imply the needed estimate for periodic tables with some unit collisions.

For a class of proportion \(\rho>0\) the mass at frequency \(|m|/L\) is \(|\widehat{1_S}(m)|^2/\rho\) before combining equal radii. The mass at zero is \(\rho\). In the [separate calculation](../review/eight-proof/eight.tex) §§2–3, summing the class measures with weights \(\rho\) and mapping \(\xi\mapsto2\pi\xi\) gives its measure \(\nu\). The same weighted sum converts Wong's conditional \(U^\ell\) into the centred-label Gram matrix and \(G^\ell\) into the sum over all labels.

I checked the two uses of avoidance in Proposition 5.5. Dropping the centre leaves a pair at unit distance with uniform location and direction, so \(0\le Z_{ij}(t^*_{ij})\le\eta\). For the extra shell,
\[
 |U^\ell_{i*}|\le (2\ell+1)\rho^{-1}\mathbb E[1_S(x)\int g_*\,d\sigma]=(2\ell+1)\eta .
\]
This uses \(0\le g_i\le1\) and the projection kernel in §2.3. Pairing \(G^\ell-U^\ell\succeq0\) with \(W_\ell\succeq0\) bounds the pairing on the ordinary indices by \(\langle W_\ell,G^\ell\rangle+2\sum_i |(W_\ell)_{i*} U^\ell_{i*}|\), because the subtracted diagonal product is nonnegative. The degree-zero Gram test, triangle equalities, supplies and the Boolean inequalities are unchanged. No additional factor \(1/\rho\) occurs.

Using [the certificate](../review/eight-proof/eight.json), I enumerated each subset of the vertices of every finite row and summed its vertex and internal pair coefficients in listed order. Of 20,740 assignments only `SHELL` with both sites occupied has a negative value, \(-1\). The unit pair of `mirror-1-112` has coefficient \(+2\), retained in the profile. Counting the upper triangle of \(T\) with off-diagonal multiplicity two gave absolute sum 8535561 in units \(10^{-7}\). The last rows of \(W_\ell\) excluding their diagonal gave absolute sums 273957182, 10607616, 10689431, 2242729, 28422, 14051 in those units at \(\ell=1,2,3,4,6,7\). Weighting each by \(2(2\ell+1)\) contributes 1941000910. After the shell and edge weights the total is exactly \(89.1793355403414954389<90\).

The ratio in §6.2 is \(57/400\), with \(\Phi+\lambda=2145419368868126429/2143750000000000000>1\). Thus summing the inequality with weights \(\rho\) gives agreement strictly above \(1/252000\), uniformly sufficient for the infimum in [HL] Theorem 1(2)–(3) at \(u=252000\). Since \(1024u<2^{32}\), the order and height bound is \(2^{2^{448}}\). Explicitly specifying seven labels and uniform location modulo the periods at the start of this case would help readers.

## HE2. Four dimensions and above

In (26) the ordered counts at the simplex are 20 vertex pairs and 10 radial pairs. Subtraction gives unit coefficient \(7/5-20/50=1\) and radial coefficient \(10/50=1/5\). The centre and vertices can be obtained by centring \(e_i/\sqrt2\) in dimension five and choosing an orthonormal algebraic basis of the sum-zero space. The match count gives the local minimum \(-1/25\). The second pair contributes \(-7/16\) to the profile. This gives \(H(0)=13/16\), \(g=1/3600\), \(g/a=1/5040\).

I checked all 144 transformed coefficients by exact interpolation. For each of the six rows evaluate at \(Z=0,\ldots,23\) using coefficients \((-1)^j/(2^j j!\prod_{t<j}(n+2t))\), then expand \(\sum_{j=0}^{23}\Delta^j Q(0)\binom Zj\) by forward differences. The normalized minima occur at indices \(23,1,7,21,23,22\), with floors \(242,20,1141,2452,6028,8822\) in millionths. The combined multiplier at index \(j>0\) lies in \([9/16,6/5]\), validating the alternating bound. Using both endpoints 22 and 23 for each component in the energy gave upper bounds with floors \(2669059,670137,7386666,3563416,1689611\) in billionths in the stated order. The large-\(x\) error is \(1911/40000<1/20\).

For dimension five \(11B_5=.99\). The two parity starts have \(1-B_6q_6=53/9800\) and \(1-B_7^2q_7^2=14565581/215129600\). The convex tangent argument in HS-A3 of the shorter record applies without change. The gap and size calculations use \(81r^{d-2}<81\cdot2^{(d-2)/2}<2^{d/2+6}\). At four the exponent in Corollary 17 is \(96\cdot2^{27}\cdot29<2^{39}\). Above four the bound on the double logarithm is below 128 up to \(d=127\), then below \(d\) by \(\log_2d\le d/8\).

## HE3. Verdict

The title, abstract, planar bound and Corollary 17 survive unchanged. Squaring positive quantities checks the first five counts and \(q_7>q_6+2\). The increments increase thereafter. Vertex deletion preserves the induced and coordinate assertions, proving the exact linear count. The exponential count before deletion exceeds the shorter proposal at every \(d\ge3\), by checking three directly and \(3r^{(d-2)/2}>4\) thereafter. I find no blocking problem. This version has the simpler displayed chromatic number and the stronger proof. The shorter version requires substantially less outside material.

