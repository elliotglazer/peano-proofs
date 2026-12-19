# Local character sums, moving poles and squarefree completion

## Claim and scope

For every prime and every nontrivial additive character, the normalized Kloosterman sums $K_r$ of ranks $2,3,4$ have bounds $2,3,4$ on units. The mixed sum, including the principal multiplicative character, has bound $27\sqrt p$. The product of four normalized kernels of `G1:K` with arbitrary adjoints, unit parameters and distinct finite poles has entry bound $10^9/\sqrt p$ if **either** endpoint avoids all four poles. The local calculation below gives $864000/\sqrt p$ for those entries and $866860/\sqrt p$ for the analogous entries of the completed matrices. No bound of this size on the block with both endpoints exceptional is required.

The principal texts and their SHA-256 digests are

| Text | SHA-256 |
|---|---|
| [PG, pg156-v1.0.0][pg] | `ad8bad1621b2eb69ab259cace776b9589469a71bbcd8d87460bbbc650d5b26a6` |
| [G1](../G1.tex) | `f7e36c93708badb5677f96daf6a73340c63ad6ec5d59ed8a314a36a92afce628` |
| [G2](../G2.tex) | `bf33921d7ea52ec4a6fb22c6843d70c6f11dbf3eb48953dc4672cd17d35ec410` |
| [Assembled argument](../prime-gaps.tex) | `0fccbdbfd4f1ec336ff441d7e73746287c8b74f856a348a7321de52ee540368e` |

From `G1:kl` through `G1:completion` this version agrees with the earlier G1 draft `ba268f992bb3191ce8461352278ef7f06542a2f6b3bbff9adfc56c784dfaaad6` with the character conventions now made explicit immediately before `G1:kl`. The location keys below use the TeX labels. Compare [the original rank and kernel argument][local], [the integer tests][test], [the change of pole][pole], [the geometric record](../G1-record.md) G1-I through G1-L and [the sieve record](../G2-record.md) G2-04 and G2-05.

The geometric inputs used here are the two-term formula `G1:curves`, the injection and lissity criterion `G1:spec`, the radius lemma `G1:real`, and the bounds `G1:boundary` and `G1:weights` over $T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters. The check starts from those statements. It covers their applications to the three estimates, the universal sign tests and the ensuing local estimates in G2.

## The sign and radius in the rank calculation

Write $S_r(t;Q)$ for the **unsigned** sum with nonzero variables of product $t$, over $Q=q^n$. The trace extension of $\psi$ is nontrivial even if $p\mid n$, since the trace polynomial is nonzero of degree less than $Q$ and its image is $\mathbb F_q$-linear. The inverse translation character on the Artin–Schreier covering cancels the minus in geometric Frobenius translation. The remaining minus comes from $H_c^1$. In `G1:kl` the two missing sections in $x$ are $0,\infty$ for every parameter $t$. For $t\ne0$ the new twist is purely wild of break one at zero, the old system tame there. The other Swan conductor is one. Hence there are no coinvariants and the first dimension is $r$, including generically. The fibre trace is
$$
 -\sum_{x\ne0} B_{r-1}(x;Q)\psi_Q(t/x)
 =(-1)^{r-1}S_r(t;Q)=B_r(t;Q).
$$
Thus $K_r=q^{(1-r)/2}S_r$ without a sign.

Here and in the convolution argument, identities of traces on all positive powers give identities of signed dimensions. Move negative terms to the opposite sides and realize products by tensor products. Newton's coefficient identities through the larger dimension give equal determinants $\det(1-zF)$, whose degrees are the dimensions since Frobenius is invertible. This also works before the dimensions are bounded by fixed constants, without a simultaneous choice of distinct eigenvalue names. The determinant comparisons are in characteristic zero.

* Summing in $t\ne0$ gives $(-1)^{r-1}(-1)^r=-1$, so the total Swan conductor is one. For the twist by $\psi_Q(-st)$ the Fourier sum is $-Q B_{r-1}(1/s;Q)-1$, since the inner sum before the cohomological minus is $Q\mathbf1_{x=1/s}-1$. Choose $r+1$ distinct nonzero $s$ after one constant extension. The corresponding characters on the last upper group at one are distinct by the break of their differences. At most $r$ inverse characters occur there. As total Swan one precludes higher breaks, the remaining choice makes the whole rank have break one at infinity. Signed dimensions on the right give $-(r-1)-1=-r$, so the original system is tame at zero.
* Changing all signs gives the companion $V'=[(-1)^r]^*V$. Multiplicative Parseval gives $((Q-2)Q^r+1)/(Q-1)=Q^r-\sum_{i=0}^{r-1}Q^i$ for the tensor trace sum, since the principal Gauss sum is $-1$ and the other squared moduli are $Q$. The tensor Swan sum is $r-1$. After extending constants to separate geometric factors, integral Swan conductors leave a unique wild factor $W$ of rank $d$. The tame cross terms contribute $2(r-d)$. On each positive upper group the invariant dimension of $W\otimes W'$ is at most that of $\operatorname{End}W$ by Cauchy on finite multiplicities, since scaling preserves the upper filtration. The frame sequence gives $h_c^1(\operatorname{End}W)\ge d+1-1=d$ by the tame centralizer and the scalars, and $h_c^2=1$ by simplicity. Hence $r-1\ge2(r-d)+d-1$, forcing $d=r$.
* The companion gives reality of point polynomials on the sum by Newton's identities. The two radii are the same by parameter scaling. The positive base $q^r$ in the tensor trace sum must occur in $H_c^2$ by the determinant comparison. This group has dimension at most one by simplicity. Removing the top twist $q$ gives the product of the radii $q^{r-1}$. The point trace bound after normalization is therefore $r$.
* At $t=0$ the defining family is still lisse on the same twice-punctured line. Specialization injects the old one-dimensional $H_c^1$ into the zero-invariants. For $r>1$ global invariants vanish, so the frame sequence and $h_c^1(V)=1$ give exactly one invariant at zero and none at infinity. A nontrivial tame eigencharacter on wild invariants has finite prime-to-$p$ order by the Frobenius power permutation. After extending constants a nonprincipal Kummer twist cancels it. The resulting invariant injects into a one-dimensional first group, of eigenvalue modulus $q^{r/2}$ by the product of $r$ nonprincipal Gauss sums over this new ground field. This exceeds the boundary bound $q^{(r-1)/2}$. Thus the tame action at zero has a single unipotent block, and there are no wild invariants at infinity.

For $p=2,3$ use $(p-1)^{r-1}p^{(1-r)/2}\le r$ directly. The mixed sum has at most one term of modulus at most nine, and four distinct finite poles do not exist. Hence all remaining geometric uses can take $\ell=2$, $p>3$.

## The mixed sum

In `G1:K` let $K=V_3/p$. The first pullback by $a/(1-t)^3$ is restriction along a cyclic geometric cube cover in the coordinate $1/(1-t)$. The sum of translates of a simple submodule spans the original simple module, hence the restriction is semisimple. The cube of the single unipotent block at the new infinity is still a single block in characteristic zero. This forces simplicity, preserved upon further puncturing. At $t=0$ the Kummer twist has scalar inertia, whereas the second argument $at/(1-t)^3$ has a simple zero and gives genuinely unipotent inertia. A nonzero map from the twisted first system to the second would be injective, hence an isomorphism by equal ranks. Thus the tensor with the second dual has no coinvariants. Its trace gives the required conjugation since the radii are one. Choose the Kummer character with trace $\kappa(t)$, using the action on $w^m=t$ for $m\mid p-1$. Geometric Frobenius multiplies $w$ by $t^{-(Q-1)/m}$, so the rank-one action $\chi$ has trace $\kappa(N_{Q/p}t)$ with $\kappa(u)=\chi(u^{-(p-1)/m})$. This makes the convention valid even when $\ell\mid m$.

Only $t=1$ contributes Swan. Both pole orders are three and tame, so the tensor bound is $3\cdot3+3\cdot3=18$. The second argument has order two at infinity, a zero. The rank-nine tensor on the three-punctured line therefore has $h_c^1\le9+18=27$ and the weight bound applies.

## Moving poles and a sharper conductor estimate

In a fractional linear coordinate $x=\gamma(b)$ the matrix entry at $(b,b')$ is $p^{-1/2}K_3(a/(x-y))$ for $y=\gamma(b')$, with $a\ne0$. Set it to zero on the diagonal and at either pole index. Translate each coordinate so that the image of the original infinity is zero. In a full affine coordinate the Fourier eigenvalue at frequency $k$ of the kernel $p^{-1/2}K_3(a/v)$, zero at $v=0$, is obtained with phase $\psi(-kv)$. For $k\ne0$ adjoining $x_4=-kv$ gives $K_4(-ka)$, and summing the three free unit variables at $k=0$ gives $-p^{-3/2}$. Thus the counting-measure norm is at most four, also after compression. Since $\overline{K_3(t)}=K_3(-t)$ the transpose and conjugation together restore the kernel. A change of additive character by a unit $c$ simply multiplies the ternary argument by $c^3$.

Start with a unit point mass at a good input $u$ in the original coordinate. After the first matrix and scaling by $\sqrt p$ the vector is the pullback trace off $u$ and the first pole, zero at both deleted indices. Its rank, Swan sum and error norm are $(3,1,0)$. In the next chart the current pole becomes infinity. The preceding system $F$ is lisse there, because the only possible old singularities are the input, previous poles and original infinity. Compression drops the current pole. It need not have been a zero of the old vector. In the affine chart exclude $S$, comprising zero and the images of $u$ and the old poles, and put $s=|S|\le5$. Write $Y=\mathbb A^1-S$, $G(v)=K(a/v)$ and $H_x(y)=F(y)\otimes G(x-y)$ on $Y-\{x\}$.

For each finite $x$, including a generic point, nonzero coinvariants would give a surjection $F\to G(x-\cdot)^\vee$. The target remains geometrically simple on this open. A connected finite étale covering remains connected after algebraically closed constant extension, since a separating idempotent with its two inequations would descend as a solution of finitely many polynomial equations by the zero theorem. Removing finitely many points preserves connectedness on these smooth covers. Thus the images at every finite level are unchanged, which suffices also for stable subspaces by closedness. The target has nontrivial unipotent inertia at infinity, excluding a quotient of $F$.

Put $r=\operatorname{rank}F$, $b=\operatorname{Sw}F$ summed over the punctures. Off $S$, the moving point and the old punctures are disjoint. The rank is $3r$ and total Swan is exactly $3b+r$ by separation of ramification. Therefore the lisse system $A$ of first groups has rank
$$
 d=3sr+3b+r .
$$
For $x\in S$ the domain is $Y$ and the Swan sum $b_x$ is at most $3b+r$ by the tensor inequality. Thus the individual first dimension is $3(s-1)r+b_x\le d-3r$. No specialization through colliding sections is used. The calculation concerns geometric opens even if $p=5$ and $S$ contains every rational affine point.

Write $T_n$ for the sum of point traces over the extension of degree $n$. For every extension, $x=y+v$ gives
$$
 T_n(Y,F)T_n(\mathbb G_m,G)=-T_n(Y,A)+\sum_{x\in S}T_n(Y,H_x).
$$
All exceptional values are rational. Apply the determinant comparison before normalization, using $\chi_c(\mathbb G_m,G)=-1$. It gives
$$
 (1-s)d-\operatorname{Sw}A
 =(1-s)r-b+\sum_{x\in S}\bigl(3(1-s)r-b_x\bigr),
 \qquad
 \operatorname{Sw}A=(4-3s)b+\sum b_x\le4b+sr.
$$
This sharper estimate implies the bound of [PG §8.2][test]. The companion convolution has the same estimates. Its traces over all extensions are conjugates by the fibre formula. For $H_x$ the inputs have upper radius one and companions, so `G1:weights` bounds the individual sum divided by $\sqrt p$ by the first dimension. The normalized system $A/\sqrt p$ has upper radius one, using the weight bound over each residue field. The scalar is an $\ell$-adic unit. Carry the cohomological minus as a sign of the vector, separate from the constant twist on systems.

Set the new trace vector to zero at the exclusions, retaining the discrepancies in a Euclidean error of norm $E'$. For previous norm $E$ we have
$$
 E'\le4E+\sqrt s\,d,\qquad
 d+\operatorname{Sw}A+E'\le60(r+b+E)
$$
by $d\le16r+3b$, $\sqrt5<9/4$. Off the deleted indices the trace identity gives the convolution exactly. The only possible new finite singularity in original coordinates is the new pole. Three applications give $4\cdot60^3=864000$ for rank plus error. Divide by $\sqrt p$ and use the reversed adjoint product for a good output. In particular the larger constant $10^9$ works with independent adjoints.

## Completing the matrix with its diagonal

For `G1:completion` and [PG Appendix A][inc] put $d=b'-b$, $C\ne0$, and let the omitted value in $R_{E,j}(b)=\psi(C/(Ej+E^2b))$ be zero. On the diagonal only $E\ne0$, $j\ne-Eb$ survive. Thus
$$
 D_{h,\nu}(b,b)=p(p\mathbf1_{h=0}-1)\mathbf1_{\nu=0}
                  -p\mathbf1_{h=\nu b}+1.
$$
For $d\ne0$ put $u=j+Eb,\ v=j+Eb'$. Then $E=(v-u)/d$ and $j=(b'u-bv)/d$. The order $\overline{R(b)}R(b')$ gives the phase
$$
 \alpha u+\beta v-\frac{Cd}{uv},\qquad
 \alpha=(\nu b'-h)/d,\quad\beta=(h-\nu b)/d.
$$
The domain is $uv\ne0$, $u\ne v$. On completing it, the product of the three arguments is $-Cd\alpha\beta=C(h-\nu b)(h-\nu b')/d$. Exactly one zero coefficient gives the complete value one, by summing that variable first. Two zero coefficients give $1-p$. Hence the auxiliary convention $K_3(0)=1/p$ and subtraction $-p\mathbf1_{h=\nu=0}$ account for both cases. Removing $u=v$ subtracts the circulant
$$
 F(d)=\sum_{u\ne0}\psi(-Cd/u^2+\nu u).
$$
Include $d=0$ in this matrix. Summing first in $d$ selects at most two roots at every Fourier frequency, so $\|F\|\le2p$.

For $\nu\ne0$ take $c=h/\nu$, $\gamma(b)=1/(\nu(h-\nu b))$, $a=-C$. Then $\gamma(b)-\gamma(b')=-d/((h-\nu b)(h-\nu b'))$. Write $W$ for the kernel with this chart and $e_c$ for the coordinate vector. The exact matrix identity is
$$
 D_{h,\nu}=p^{3/2}W-F+P_c-p e_ce_c^*,\qquad
 P_c(b,b')=\mathbf1_{b\ne b'}\mathbf1_{b=c\ \mathrm{or}\ b'=c}.
$$
Indeed $F(0)=-1$. The squared sum of the entries of $P_c$ is $2(p-1)$, and the diagonal at $c$ is $1-p$. For $\nu=0,\ h\ne0$ take the full affine kernel with $a=-Ch^2$. The identity reduces to $D=p^{3/2}W-F$ since $F(0)=p-1$. At $(h,\nu)=(0,0)$ the diagonal is $(p-1)^2$, the other entries have modulus at most $2(p-1)$, and the absolute row and column sums are at most $3(p-1)^2$.

Thus for nonzero frequency, $\max |D_{h,\nu}|\le4p$ and $M=p^{-3/2}D_{h,\nu}$ satisfies
$$
 \|M-W\|\le4/\sqrt p,\qquad \|M\|\le7.
$$
The product difference for four factors, including any adjoints, has norm at most $4(7^3+7^2\cdot4+7\cdot4^2+4^3)/\sqrt p=2860/\sqrt p$ by telescoping. This gives the stated completed entry estimate at the required endpoints. For squarefree $q$, Chinese remaindering multiplies $C,h,\nu$ by the **same** unit $(q/p)^{-1}$, preserving centers. The tensor norm inequalities follow by acting one coordinate at a time. Thus the two local frequency cases yield $O(7^{\omega(q)}(q,h,\nu)^{1/2})$ for the normalized norm and $O(4^{\omega(q)}q^{-1/2}(q,h,\nu))$ for the maximum entry. Modulus one uses the empty product.

In [G2](../G2.tex) `G2:dist`, the four translates are by $0,al_1,bl_2,al_1+bl_2$. On the primitive part [PG A.2][shift] first sets a matrix to zero at a simultaneous local zero. A zero second coordinate alone uses the norm. For coinciding translates use the norm too. For distinct shifts but repeated or undefined centers the projection $R_p$ is the identity. Otherwise the product minus $R_p W_p R_p$ has only entries with at least one good endpoint. For a fixed index $u$, the bad conditions are the affine equations $\nu_i=0$, $h_i=u\nu_i$ or $h_i\nu_j=h_j\nu_i$. The last linear part is nonzero since the shifts differ modulo $p$. This covers both off-diagonal blocks and includes $p=2,3$. It does not impose simultaneous good endpoints in all coordinates. The common frequency divisor is separated first on the nonprimitive part.

## Other local uses in the distribution argument

For [PG C.2][two], the local sum of $\psi(A/u+Bu)$ over units is $\sqrt p K_2(AB)$ when $AB\ne0$, by taking the variables $Bu,A/u$. It is $-1$ with one zero and $p-1$ with two. These are precisely the gcd weights used in `G2:dist`, including the separate zero second frequency.

In [PG F.2][angular] use probability measure on units and write $m=p-1$. The map $(r,b)\mapsto r^2b^3$ is onto by $(w^{-1},w)$. Thus the transition has $\rho=\omega^3$, $\nu=\kappa\omega^{-2}$, and, up to a unit phase,
$$
 C_\omega^{J,L}(\kappa)=m^{-2}\sum_{t,z\ne0,\ t\ne1}
 \kappa(t)\overline{\omega(z(1-t)^3)}J(z)\overline{L(tz)}.
$$
With $J=L=K_3$ the sum over $t$ at fixed $a=z(1-t)^3$ is the mixed sum. Parseval gives $\sum_\omega|C_\omega(\kappa)|^2\le729p/m^2=O(p^{-1})$. At fixed output use $t'=1/t,\ z'=tz$. Since $z'(1-t')^3=-z(1-t)^3/t^2$,
$$
 C_\omega^{J,L}(\nu\omega^2)
   =\overline{\omega(-1)}\,\overline{C_{\bar\omega}^{L,J}(\nu)} .
$$
Both margins follow with identical constants. The mean $-1/(pm)$ instead of either kernel suffices directly by trivial estimation. At a prime with $i=v_p(G)>0$ the substitution $s=r(1-p^iz)$ on units modulo $p^{i+1}$ has total mass $p^{-i}$. The character on $1-p^iz$ is additive since $2i\ge i+1$. The unit average against $\bar\omega^3$ has modulus at most $\sqrt p/m$ unless $\omega^3=1$, with at most three exceptions. The local kernel product has bounded squared mean, so Cauchy gives the stated $O(p^{-i})$ sum over $\omega$ even after maximizing in $\kappa$. At $p=2$ the $i=0$ sum is empty and $\sum_{i\ge1}p^{-i}=1$ restores the whole diagonal mass.

In [PG F.10][three] divide the three-variable complete sum by $q$. At a prime with three nonzero local frequencies the argument is multiplied by $h_1h_2h_3/(q/p)^3$. For $j\ge1$ vanishing local frequencies, solving for one such variable gives $(-1)^{3-j}(p-1)^{j-1}/p$. In particular a globally zero coordinate gives zero after subtracting the mean. These are the local inputs of G2 at the retained divisor.

## Integer signs and result

Let $m=p(p-1)$. Write every character value as a power of a common root of order $m$. The three nonnegative tests in [PG §8.2][test] can use the polynomials
$$
 r^2p^{r-1}-|S_r|^2,\qquad 27^2p^5-|U|^2,\qquad
 10^{18}p^{11}-|V|^2,
$$
where $U$ uses two unsigned ternary sums in the mixed expression and $V$ uses four in the matrix product, with the same exclusions, characters and conjugations. Indeed the normalizing powers before squaring are $p^{-2}$ and $p^{-6}$ respectively. In the integral group ring of the cyclic group, conjugation negates exponents. For coefficient norm $B>0$, all values have modulus at most $B$ and the nonzero values have product of modulus at least one by the first nonvanishing coefficient from the constant end of the circulant characteristic polynomial. Therefore a nonzero value has modulus at least $B^{1-m}$. If $B=0$ the value is zero. Finite approximations as in `G1:K` separate the remaining signs including exact equality. The integer tests and their counterexample histories are primitive recursive uniformly in the character and matrix tables.

This is precisely the $\Pi^0_1$ premise of `G2:transfer` and of the final proof in the assembled argument. The local steps use the fixed number of families and bounded input ranks required in G1. They need no numerical experiment or extra published estimate. I found no remaining mathematical gap in these applications and no necessary TeX correction. The earlier geometric constructions, the subsequent global distribution and sieve estimates and the conservation theorem have separate proofs outside this local check.

[pg]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex
[local]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L2153-L2468
[test]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L2660-L2742
[pole]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/prime-gaps-156/notes/curves.md#5-the-change-of-pole
[inc]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L6077-L6130
[shift]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L6151-L6259
[two]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L7095-L7118
[angular]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L8271-L8358
[three]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex#L8877-L8952
