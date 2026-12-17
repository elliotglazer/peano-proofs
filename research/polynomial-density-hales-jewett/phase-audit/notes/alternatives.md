# PA-05 · Finite variations and alternatives

17 December 2026 UTC. These variants extend the bound of [pa:sign](../sign.tex), supplement the small-chart test [pr:recover](../../phase-root/strength.tex), and explain the one-site calculation after [pb:uniform](../../phase-bias/stability.tex). They are original research notes. The assembled article can use its own recovery proof independently.

## Averaged hypothesis for the realness estimate

In pa:sign one may assume just \(\Re\mathbb E_{i,F}b_i(F)\le\lambda+1/R\), with a slightly larger constant. Here \(b_i\) is the uniform size mean on one interval of a deterministic unit product with \(F(\varnothing)=1\), \(t=2^{-d}\), \(a=1-2t\), \(\lambda=-a\), \(b=1-4t\). By pa:negative the mean positive excess over \(\lambda\) is at most \(19/R\). Thus in the uniform pair law \(i<j\), \(\Re\mathbb E b_j\le\lambda+38/R\). The pair-product lower bound is unchanged. In the notation of pa:contact this gives
\[
  \Re\mathbb E Y\ge a-(5+72t)/R,\qquad
        (1-2t)(5+72t)\le 12
\]
by completing a square. Using the same bounds on \(\mathbb E |Y|^2\) and \(\mathbb E|X|^2\) gives \(\mathbb E|Y-a|^2\le72/R\) and \(16t^2\mathbb E(\operatorname{Im}u)^2\le128/R\). Hence the realness loss for the uniform upper half of indices is at most \(200/(Rt^2)\), so the choice \(R\ge256/(t^2\tau)\) still suffices. The upper half also has average positive real excess at most \(38/R\). Taking a maximum of \(k\) independently sampled indices costs at most an additional factor \(k\) before the elementary size-translation correction. This variant dispenses with deleting intervals. The article version with deletions gives the sharper stated constant under a per-interval assumption.

## Recovering moduli without a resampling test

For every physical support \(I\), write \(u_I=L_I(0,1)\) for a disk number after trace normalization. Use the following conditional rounding independently for the different supports. Put \(\rho_I=(1+|u_I|^2)/2\), which is at least \(|u_I|\). With probability \(\rho_I\) use the chord split of \(u_I/\rho_I\) in pa:finite, otherwise choose uniformly from \(1,-1,i,-i\). The rounded unit value \(Y_I\) has conditional expectation \(u_I\) and second moment of modulus at most \(\rho_I\), where second moment here is the expectation of the square without complex conjugation. Everything is exact on Gaussian rational inputs.

For any group of supports let \(X\) be their product of rounded values and \(z\) the product of the \(u_I\). Given the underlying data,
\[
 |\mathbb E X^2|\le\prod_I\rho_I\le(1+|z|^2)/2,\qquad
 \mathbb E(\operatorname{Im}X)^2\ge (1-|z|^2)/4,
\]
using \((1+x)(1+y)\le 2(1+xy)\) on \([0,1]^2\). Thus
\[
 1-|\Re z|\le (1-|z|^2)+(\operatorname{Im}z)^2
             \le 5\mathbb E(\operatorname{Im}X)^2 .
\]
This last conclusion would not follow from arbitrary diameter rounding. For instance, rounding a mean zero to two real signs always gives zero imaginary part.

Apply this at each logical support \(D\) after grouping the physical supports by the blocks they meet. Write \(w=2^d,p=k^d\), as in pr:recover, and suppose the tests in pr:real hold with tolerance \(e\). Inverting subset products for the unit factors gives \(\mathbb E(\operatorname{Im} X_D)^2\le w^2e\). Round the *means* to \(\sigma_D=\operatorname{sign}\Re z_D\), using \(+1\) at zero. Then \(\mathbb E(1-\sigma_D\Re X_D)\le5w^2e\). Comparing sign products with real parts by the squared distance identity and telescoping, the mean cost per nonempty subset of blocks is at most \(5p^2w^2e\). The uniform test over all subsets including zero, with the gap in pw:gap, now gives full-rank failure probability at most
\[
      6w^3p^2e+2w\,2^{-k}.
\]
For common diagonal averages \(m_D\ge|z_D|\) the Fourier product for the selected full-rank sign mask is at least \(\prod_D |\Re z_D|\). Its expected loss is at most \(5p w^2e\). Together the losses are bounded by \(11w^3p^2e+2w\,2^{-k}\), within the tolerance in pr:fourier under the stated \(e,k\). This proof uses a particular rounding and does not prove the unrestricted statement pr:recover about an already prescribed arbitrary rounding. The article's one-support resampling and basis-replacement method proves that stronger assertion directly.

Another possible disk version uses multiplicative subset inversion with conjugation in place of division. If \(U(X)=\prod_{J\subseteq X}v_J\) with disk values, \(v_\varnothing=1\), multiply \(U(X)\) or its conjugate over \(X\subseteq D\) according to the parity of \(|D|-|X|\). The result is \(v_D\) times a real factor in \([0,1]\), as the other exponents occur equally often with their conjugates. Therefore
\[
 1-|\Re v_D|\le 2^{|D|}\sum_{X\subseteq D}(1-|\Re U(X)|).
\]
Indeed attach to each factor the sign of its real part. The product inequality \(1-\Re\prod_j a_j\le N\sum_j(1-\Re a_j)\) for \(N\) disk numbers follows by the independent chord decomposition, telescoping the unit product and applying squared Cauchy–Schwarz.

## Why the one-site condition changes the loss

Let \(\nu\) be the mixing law of the negative endpoint, \(u\) uniform on the labels and \(h=\nu-u\). A simultaneous invertible change of labels leaves \(T_I\) unchanged. Averaging in that change leaves only one scalar in \(\mathbb E h\), namely \(\alpha=\mathbb E h(0)\). The one-site comparison bounds \(\alpha\) linearly. For a test \(g\) of modulus at most one on \(n\) labels, a preliminary expansion used \(w_\theta=u+\theta h\) on \(0\le\theta<1\). The second derivative of \(\mathbb E_{w_\theta^{\otimes n}}g\) is its pairing with twice the sum over distinct unordered pairs of products of the centered scores \(h(v_i)/w_\theta(v_i)\). Orthogonality of different pairs gives the bound
\[
 2\sqrt{\binom n2}\sum_v h(v)^2/w_\theta(v)
    \le \frac{2\sqrt{\binom n2}}{1-\theta}\sum_v h(v)^2/t .
\]
The Taylor remainder weight \(1-\theta\) cancels the denominator. The [finite telescoping proof](../linear.tex) improves this to \(\sqrt2(n-1)\sum_v h(v)^2/t\), requires no calculus and treats zero coordinates of \(\nu\) directly. Perturbing two distinct nonzero labels in opposite directions preserves the first moment condition and exhibits the linear order in the two-site excess.
