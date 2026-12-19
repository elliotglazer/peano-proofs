# Four distribution estimates at the terminal levels for gap 156

## Claim and sources

I checked the deduction of `G2:young` and `G2:dist` in $T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters, conditional on the complete sums `G1:K`, the small-conductor input of `G2:small` and the analytic rules in `G2:ground`. The estimates are used for the finite convolutions and logarithmically bounded twists of the prime comparison. Each requested rational loss is fixed in the proof. The comparison uses the coprime mean throughout.

Here are the SHA-256 identifiers for the versions read. Line references below refer to these copies.

* [Main manuscript](../prime-gaps.tex) `0fccbdbfd4f1ec336ff441d7e73746287c8b74f856a348a7321de52ee540368e`
* [Complete sums](../G1.tex), especially lines 2924–2934, 3065–3089, 3115–3121 and 3219–3285, `792ecde78ee83371e0e863d1e1447fdbc64c00a6b01d9b66aa09abe1d4012578`
* [Hybrid sieve and distribution](../G2.tex), lines 372–1287 and applications in `G2:prime`, `bf33921d7ea52ec4a6fb22c6843d70c6f11dbf3eb48953dc4672cd17d35ec410`
* [PG, sections 10–11, §14 and Appendices A–F](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex) `ad8bad1621b2eb69ab259cace776b9589469a71bbcd8d87460bbbc650d5b26a6`

**Result.** The applications and strict exponent tests hold. The revised hybrid display includes the two bounded factors that were missing from its original wording. The smallest margin for the period choice before division by eight is one millionth. The decisive small losses elsewhere use the unrounded scales. I give a reduction of the row checks to inequalities and a few endpoint substitutions. This avoids assuming that a numerical verifier succeeds. The underlying cohomological construction, proof of small-conductor cancellation, final sieve integrals and conservation step are separate questions.

## Complete sums and the incidence estimate

The two signs in the definitions of $B_r,K_r$ cancel. For $d=b'-b\ne0$ the change $u=j+Eb,\ v=j+Eb'$ has determinant a unit up to sign. In the complete correlation the phase becomes
\[
  (\nu b'-h)u/d+(h-\nu b)v/d-Cd/(uv).
\]
When both coefficients are nonzero their product times $-Cd$ is $C(h-\nu b)(h-\nu b')/d$. With one or both zero the completed sum on units is respectively $1$ or $1-p$. The excluded diagonal $u=v$ is a circulant in $d$ whose Fourier multiplier has modulus at most $2p$ because the equation for $u^{-2}$ has at most two roots. Temporarily including $d=0$ here costs $O(p)$ in norm. Away from $(h,\nu)=(0,0)$ the actual diagonal is $O(p)$ and at the pole the off-diagonal correction to the completed first term has squared mass at most $2p$.

For $\nu\ne0$ use $\gamma(b)=1/(\nu(h-\nu b))$, so the main kernel is $p^{-1/2}K_3(-C/(\gamma(b)-\gamma(b')))$ off the pole and diagonal. For $\nu=0,\ h\ne0$ the coordinate is $b$ with parameter $-Ch^2$. On the whole affine line the multiplier for parameter $a$ at $k\ne0$ is $K_4(-ka)$ by setting the fourth variable to $-k(x-y)$, and at zero it is $-p^{-3/2}$. Thus even after restriction the operator norm is bounded. The normalized residual has norm $O(p^{-1/2})$, so in a product of four matrices every term with at least one residual has entries of that size. For the pure product `G1:K`(3) covers independent adjoints and **either** good endpoint. At the joint zero frequency absolute row and column sums of the unnormalized matrix are $O(p^2)$. The Chinese remainder map scales $C,h,\nu$ by the same local unit. This proves both the gcd losses in `G2:dist` and the center convention in PG A.1.

Here are the checks where replacing either endpoint by both, or a support by its containing interval, would cause difficulty.

1. In PG A.2 the two averages of shifts have cardinalities comparable to $T_1T_2/a_i^2$ for periods $a_1,a_2\le U\le\min(T_1,T_2)$. Count second coordinates before the sheared first ones. The successive squared norms thus cost $a_1/U$ and $(a_2/U)^{1/2}$ on equal shifts. Write $P=a_1a_2$ and $Q=q/P$ for the residual factors. At primes where the four shifts are distinct split $W_p$ as $(W_p-R_pW_pR_p)+R_pW_pR_p$, taking $R_p$ to project on the centers or to be the identity at a degeneracy. The two cross blocks need the either-endpoint bound. For a fixed vector index the second term requires an affine line condition in the two frequencies, up to bounded multiplicity. The determinant of two distinct translated vectors has nonzero linear part. For the projected primes of product $d$, grouping the equations on the second coordinate alone into $d_1$ gives relative count
\[
   \ll x^{o(1)}(1/d_1+1/T_2)(d_1/d+1/T_1)
   \ll x^{o(1)}(1/d+1/U).
\]
For $d>U$ use the projected squared norm, since both endpoints are projected. For $d\le U$ use the entry estimate $\ll x^{o(1)}\sqrt{ds/Q}$ with the column bound at $P$, where $s$ collects coincident shifts. If $s=s_1s_2$ is assigned by the last shift involved, each relative count is $O((1/s_i+a_i/U)^2)$. Large $s_i\ge U/a_i$ give the respective diagonal costs by the norm bound, and otherwise $s_1^{-1}s_2^{-1/2}$ absorbs $s^{1/8}$. With common frequency divisor $e\le U$, the area factor $e^{-2}$ absorbs the fixed norm $\sqrt e$ and the at most $e$-fold worsening of the gain on $q/e$ using the column bound at $\operatorname{lcm}(e,P)$. For $e>U$ deletion of the origin gives $O(e^{-2}+1/(eU))$ before the norm loss. This is $O(1/U)$ after it. These arguments yield the last gain $((1+Z/P)/\sqrt{q/P}+1/U)^{1/4}$, with fixed divisor powers allowed.

2. In PG A.3, after $d=we,\ y=w\lambda,\ e=sE,\ \lambda=svu$, the full part $v$ on primes of $m$ gives $g=(m,v)$ and $q=m/g$. The mask $(k+Bw/f,g)=1$ survives the cancellation. At $q$ the index $(k+Bw/f)/(vu)$ and all column restrictions are independent of $E,j$ after separation. For a prescribed congruence of indices modulo $r\mid q$, the determinant $u'k-uk'$ lies in one class and is $O(L'K)$ because the shear cancels. At each value there are $O(1+K\gcd(u,u')/L')$ solutions. At fixed $u$ the first summand costs $O(N/\Delta)=O(K)$ by the actual support bound and the second $O(K\tau(|u|))$ by summation over divisors of $u$. Symmetry gives the required column estimate because $L'K=YN/(fvs\Delta)\le YN/(g\Delta)$. Here a nonempty block forces $K,L'\gg1$. The Fourier cutoffs here need only a fixed number of derivatives, with fourth-power decay in each dual box dimension more than paying for the area growth.

## The hybrid bound and the size of the recursive losses

Use $W_*=2QkT_1N,\ F=Q^2kT_1$. In PG D.1 the sliding log interval isolates $O(1+M/T_1)$ integers of size $\ll M$. Orthogonality modulo $k$ leaves progressions of length $O(1+M/(kT_1))$, and the Gauss transform on the variable coprime modulus samples fractions separated by $Q^{-2}$. After integrating, the cost is $O(F+M)$. Fixing a shorter variable of length $A\le O(\sqrt N)$ costs $O(AF+N)$ by Cauchy. Hence $\mathcal B(2)$ holds. A global norm maximizer is unnecessary since testing the Gram form on rational nets supplies a vector at $9/10$ of the norm. The deleted row and column proportions in the prime lift can each be made $\le1/32$, even after excluding primes of $k$, because a candidate interval $[P,CP]$ with $P\ge C_0\log W_*$ has $\gg P/\log P$ primes and each integer in question removes at most $(\log W_*)/\log P$. The retained norm is at least $9/10-2/\sqrt{32}>1/2$ in relative units. The map $(a,b)\mapsto(pa,b)$ preserves reduced pairs on the retained columns.

**From $\mathcal A(\lambda)$, $1<\lambda\le3/2$.** In PG D.2–D.5 the conductor on the larger unequal prime power is unchanged by the smaller twist. Equal powers contribute only through the local descent exponents. Removing the common cosets gives separate families at $R_i,K_i$, with two residual tests, coprimality and primitivity. Inversion on the reduction kernels has total variation at most $\tau(fh)$, and each fixed row determines its cosets. The only unrestricted exponents from the other row are on prescribed prime support. Their count at size $\le R$ is bounded for every $\theta>0$ by $R^\theta\prod_{p\mid m}(1-p^{-\theta})^{-1}$. This is subpower in $Rm$ by splitting at a fixed prime cutoff.

On $2F<N<F^2$ put $Y=F^2/N$. The subtraction includes the endpoint $ab/(a,b)^2=Y$. The two residues at $1/2$ have identical reduced columns and omitted Euler factors since the three reflected multipliers there equal one. For the extra poles at conductor one the paired polar term has the form $(b(1+i\tau)-b(1-i\tau))/(2i\tau)$, a derivative average on the segment. A separate equality decision on continuously varying times is therefore unnecessary. The $O(N)$ bound up to subpowers follows by integration of $(1+|\tau|)^{-2}$. In the gamma quotient pair numerator and reciprocal gamma at equal absolute imaginary part for exponential cancellation. At $|t|>2(1+|\Im s|)$ pair same-sign arguments for the derivative estimate. Their difference is $O_\sigma(1+|\Im s|)$, the intervening segment stays away from the real axis, and two derivatives after smooth localization to size $U$ give the $L^1$ Fourier cost $U^{2\sigma-1}$ times a fixed polynomial in $1+|\Im s|$. The cutoff constants can depend on the chosen line.

For $P=Q^2fhU/(B_1B_2r^2)$ we have $PD\ll F$ since $fhD\mid rk$, and $R_i^2K_iU=P B_{3-i}/A_i\le P$. Apart from losses, PG (ratblock) bounds a height $H$ by
\[
  (N/P)(P^2/(NH))^\sigma D^{2\max(0,\sigma-1)}(P+H^\lambda).
\]
At $H\le P^2/N$ and $\sigma=\delta$ the length term after absorbing the $\delta$-power is at most $(N/F)Y^\lambda(P/F)^{2\lambda-1}$. At $P^2/N<H\le Y$ and $\sigma=1/2-\delta$ use $\sqrt{N/H}P\le N$ and $\sqrt N Y^{\lambda-1/2}=(N/F)Y^\lambda$. The shifted short bound $N^\delta(F+Y^\lambda)$ fits since $N>2F$. At $H=2^jY>Y$ the exact two terms for $\sigma=2$ are
\[
 (P/F)^4D^2 N2^{-2j}
   +(P/F)^3D^2 (N/F)Y^\lambda 2^{-j(2-\lambda)}.
\]
In [G2](../G2.tex) lines 604–611 these prefactors are now present. The previous version `25d31129488ab7e65713eb76461de77d06c487b8f3bf0e4396a4eb562fea6687` omitted them in an equality. Each is $O(1)$ by $PD\ll F,D\ge1$. The height loss with exponent $\eta<1/8$ leaves ratio at most $2^{-3/8}$. The length term is $\le N$ when $N\ge F^{2-1/\lambda}$. Lifting to at least $4F^{2-1/\lambda}$ and using the initial estimate if the lifted height reaches $F^2$ gives $\mathcal B(2-1/\lambda)$.

**From $\mathcal B(\nu)$, $1<\nu\le2$.** PG D.6–D.9 uses one dyadic box of reduced pairs at a time. This matters since the cross products must be $O(N)$ for ratio spacing. Retain the unit mask when a fixed character is replaced by its primitive inducer. For $N\le QkT_1$ the spacing gives $F+QN\ll F$. Otherwise assume $F\ge4N$, put $J=N/(QkT_1)$ and $P=N^2/F$. A required primitive row has $rs=q>Q/2>J$. Off the diagonal the common product $g$ still requires $(q,g)=1$ after cancellation. Inverting with $d\mid g$ and taking $a\mid g^\infty$, the constant cutoff in the complementary sum must be $rsD\le J$, $D=da$. The sum at fixed $D$ is then multiplied by $\sum_{d\mid(D,g)}\mu(d)=\mathbf1_{D=1}$. This cancels the low-row residue including on the diagonal, where the zero complementary sum still leaves the negative constant. The common-prime correction in PG (rateuler) follows by multiplying by $\delta_p^{-1}$ exactly at duplicated primes. The remaining masks separate before Cauchy.

In PG (ratcost), put $M=N/g$. After removing $F/N$, the coefficient of $P^\nu$ is
\[
  (gH/d)(A/h)\big(dh/(g^2raH^2)\big)^\nu .
\]
For $H\le1$ and $rsD\le J$ use $H\ge d/(2g)$, giving at most $2^{2\nu-1}(dra)^{-\nu}$. Outside this cutoff $A=H^{13},h=1$ gives $H^{14-2\nu}g^{1-2\nu}d^{\nu-1}(ra)^{-\nu}\le1$. For $H>1$ use $HA/h\ll W_*^{O(\delta)}$ and $h\ll H$. This gives at most $(g/d)(d/(g^2raH))^\nu\le1$ aside from that loss. In all cases the coefficient of $M$ is at most $O(g)$ up to the same loss. The weight at $H\le1$ contains $|T_1 z|^{13+i\Im v}$ at the origin, which has the eight continuous derivatives required. On the larger annuli use $h=\max(1,H/B_0)$ and rapid decay for $B_0>H$. The Fourier tail costs $2^{-j(8-\nu-\eta)}$. Enlarging time until $F'=\max(F,4N^{2-1/\nu})$ ensures $(N^2/F')^\nu\le N$.

**An explicit way to allocate the inductive losses.** Write $W$ for the original $W_*$. In the first direction the prime lift gives a new base $W_1\ll W^6$ since $F\le W^2$ and the lifted height is $O((N+F^{4/3})\log W)$. The new parameters satisfy $R_i K_i=Qfh/r\le Qk$. Thus every incoming base is $\ll W_1^5 2^j\ll W^{30}2^j$ by $Y\le W_1^4$, with $j=0$ below the tail. In the second direction the time enlargement gives $W_1\ll W^3$. For the high part,
\[
    SKU M=(d/g)(N/Q)M(h/H).
\]
Here $K=krD,\ U=T_1h,\ H=J/(graS)$ in the relabeled parameters. For $H>1$ or inside the cutoff this is $O(N^2)$, and outside use $ras\ll M/(Qk)$ on the support, giving $H\gg1/T_1$. Thus even on a time tail the base is $\ll W_1^3 2^j$. For the low rows $skrT_1\le JkT_1\le N$ suffices. These estimates allow any incoming loss $\eta<\min(1/8,\epsilon_{\rm out}/120)$, reserving the balance for $\delta$, divisor powers and dyadic summation. The two geometric tails are uniform with this one choice. One can first set a fixed even $j\ge2/\varepsilon$, then choose the losses backwards from $\varepsilon/2$. The recurrence $2-(1+1/i)^{-1}=1+1/(i+1)$ gives $\mathcal A(1+1/j)$ with $N^{1/j}\le W^{\varepsilon/2}$. This supplies each fixed instance in $T$ without induction on sentences asserting estimates.

## Bilinear estimates and the one-millionth test

For the first range (G2 lines 785–824, PG §11), the divisor bound on reduced progressions follows by merging small prime factors until all but one group have size above $x^{.1}$. A largest small-group divisor count to a fixed power then dominates the original weight up to a constant. Summing over multiples of its group $e\le x^{.2}$ costs $O(x/(eq))$ since $eq\le x^{.81}$. The harmonic divisor sums are fixed log powers by $\tau^J\le\tau_{2^J}$. The larger modulus in the terminal diagonal still gives $eq\le x^{.89}$.

At conductor $d\asymp H$, $q=vd$ squarefree, both coefficient sequences retain the $v$ mask. The elementary pointwise bound
\[
   v/\varphi(v)\le\sum_{e\le v}\tau(e)/e\le (1+\log v)^2
\]
also applies to $d$. Thus Cauchy and the integer sieve without time cost, for each fixed $v$, at most
\[
  \frac{L^{O(1)}}{vH}\sqrt{MN(H^2+M)(H^2+N)}
  \ll \frac{xL^{O(1)}}v
      (H^{-1}+M^{-1/2}+N^{-1/2}+Hx^{-1/2}).
\]
Use this above $L^D$ after choosing $D$, then set the small-conductor saving to pay for $d\le L^D$. The latter applies because one component of a fixed convolution of total length $\gg x^\lambda$ has length at least $x^{\lambda/(2r)}$ eventually, where $r$ bounds the number of factors. For the Möbius component the large supported-divisor tail is bounded by $M^{-1/4}\prod_{p\mid v}(1-p^{-1/2})^{-1}\le M^{-1/4}\tau(v)^2$. Twists of size at most $L^C$ have variation $O(L^C)$ on each fixed-ratio box. Extra primes above $Z_0=\exp(L^{1/3})$ cost a fixed log power times $N\sum_{p\mid j}1/p\ll NL^{O(1)}/Z_0$. Finally use weighted Cauchy with the crude progression bound at twice the divisor exponent. This order of choices is compatible with `G2:prime`, where the Fourier cutoff and number of boxes have been fixed before the requested savings.

### Existence of the simultaneous divisors

For G2 lines 825–986 use PG §11 and B.1–B.3. The least offending tail has mass $\le.3798$ by the floors. If none exists, maximality of the prefix of mass $\le.3475$ gives the same $3v$ lower bound on smaller mass for each remaining prime exponent $v\ge\delta$. In either case the remaining mass is at least $.146058$. The recursion sending $v$ to the first part when the residual target is $\ge2v$ leaves at least $v-\delta$ selected below $v$ in that case, and more than $v$ in the complement otherwise. This gives density of both pieces, which is stronger than existence of one divisor near each target.

At capacities $D=\gamma+2-4t-.000017,\ E=4t-2-.000001$ we have $D\ge.296501$ and $E\ge.103431$. For mass $w\le.3475$ the portion above $.100$ is at most $.2965$, and a selection covering $w-D$ from the rest can be taken of size at most $\max(.100,2(.3475-D))<E$. If $w>.3475$ each member exceeds $.048686$. For a singleton first list the smallest second-list member exceeds $(.525858-.14825-.200)/3>.14825+.200-.296501$. Otherwise try the larger of two first-list members or the two smallest of three. Both trials fit on C since $E\ge.131551$. In a failed trial let $u\le v$ be the two list minima. Allocate $v$ to $r/d$ and if necessary put $u$ there or into $j$. In the last case $u\le v<w-D$ and $u+v>E$. For $E\le2(.1798)/3$ one has $E+u-v\le2(.1798)/3$. For larger $E$ the two-member failure gives $u<.1798-E$ and $v>E-u$, proving the same inequality. Failure of $t-\gamma\ge u+(2t-1)/2+.000040$ would therefore give $D+v>.5-.000060-2(.1798)/3>.3798$, impossible.

After moving the small primes the width change is $O(L^{-1/3})=o(1)$ outside the discarded family. This holds uniformly by the positive divisor-product average in B.1. Choose $d$ once for each $r$ at fixed scales. The coprime-mean term uses $R\le Nx^{-10\epsilon}$. For the dispersion square a common prime of the two $j$'s gives at most two admissible difference classes modulo that prime by coherence. The diagonal and overlaps together, divided by $xN/R$, cost $L^{O(1)}(R/N+1/Z_0)$. In the disjoint part the constant Fourier terms cancel before absolute values. The coloring recovers the ordered pair from $sv$, paying a fixed divisor power. The second square has $y=(h_1v_2-h_2v_1)/v_0$ with $v_0=(v_1,v_2)$. At zero use divisor multiplicity to gain $H/V\ll x^{-5\epsilon}$. Off zero there are at most $O(H^2)$ values and the fiber step $(v_1/v_0,v_2/v_0)$ gives maximum $O(1+Hv_0/V)=O(v_0)$. Thus squared mass is $O(v_0H^2)$. It is this support count, independently of the containing interval $O(HV/v_0)$, that allows the incidence bound since $\Delta H^2/N\ll x^{-20\epsilon}$.

### Independent endpoint calculation for PG B.4–B.5

Measure exponents in millionths, writing $T$ for the row level, $a_*$ for its threshold reduced by two on C in this calculation only. Let $z=t-525000,\ y'=\gamma-400000,\ d_0=4z-y'$. Use the projected $\sigma,c,\beta\in[0,2]$ of PG (bilq) and keep $\xi=[v_0],G=[g]$ exact. Substitution of $H,\Delta,V$ in the two nontrivial squared costs gives the bounds
\[
 -100000+2d_0+12,\qquad
 E=5d_0+10\sigma+\tfrac32(c+\beta)+\max(c,\beta-\xi)-\tfrac52\xi-\tfrac32G .
\]
On C4 and C5 the actual threshold gives $d_0\le-112$ and $E\le-532$. On the other rows put
\[
 A=4T-1700000-a_*,\quad e=5A+68,\quad y_0=a_*-400000,\quad z_0=T+2-525000.
\]
Then $E\le e-5(y'-y_0)-5\xi/2-3G/2$ and $[U]\ge99999+3E/5-G/10$ since $11c/10+\beta/10-3\max(c,\beta-\xi)/5\ge-1$. Use the trivial norm at $E<-1$. Otherwise the rounded bounds simplify to
\[
\begin{aligned}
 G_+&=46+\lceil10A/3\rceil,&q_-&=399898-2A-\lceil10A/3\rceil,\\
 U_-&=99998-\lceil G_+/10\rceil,&j_-&=1699986-3T,\\
 L_1&=99960-2A,&L_2&=99892-7A .
\end{aligned}
\]
Here $A=3433$ on P, lies in $[1693,3474]$ on S by monotonicity of the threshold correction, and is $1554,1162,770$ on C1–3.

* Lines 1, 4 and 5 of PG (powertable) are minimized at $A=3474$. There $(q_-,U_-,L_1,L_2,e)=(381370,98835,93012,75574,17438)$, giving $93024,29083,73280$. Both expressions on line 3 simplify to $59$. On line 2 the bound $T\le532481$ on P and S gives $381370-200000-8(7483)-12=121494$. On C1–3 direct substitution gives $128478,121352,114227$.
* Line 6 equals $8599276-16T-47A$. On P it is $24197$, on C it is $30,22,14$, and on S the floor in the definition of $A$ makes it at least one. The pairs $(527288,3461)$ and $(532317,1749)$ on S18 and S79 extend the check to equality.
* For line 7 set $h_0=2T-10^6$ and $u_+=\min(83299,\max(179800/3,2179801-4T))$. The four differences are
\[
 99957-2A-u_+,\quad1600023-3T+2A,\quad
 1099883-2T-7A,\quad600090-T-u_++7A.
\]
The first is at least $9710$, the second at least $5966$ with equality at S81, and the third at least $10603$. For the fourth replace $u_+$ by the uncapped maximum. On the constant piece $T\le532481$ suffices even on discarding $7A$. On the sloping piece the lower bound is $-1579711+3(525858)+7(1693)=9714$.
* For line 8 use $j_+=T-a_*+4$. The four differences in PG (late) are $(31067,70242,17185,82550)$, $(29547,68306,22257,74414)$ and $(28027,66370,27329,66278)$ on C1–3. In particular the fills in B.5 apply after allowing the width on both pieces.

The last two lines certify the periods before deleting the repeated copy of $v_0$ and the primes of $g$. Afterwards $[P]\ge L_1+L_2-4-\xi-G$, $P\mid q$ on the residual modulus $q=m_0/g$. In $[q]-2[Z]\ge-8z-2y'-12+\xi+G$ the positive terms exactly pay for these deletions. The term $8(e-E)$ covers $2(y'-y_0)$. For the individual periods $[U]-L_i-2^{i-1}E\ge59/5$, using $e-E\ge3G/2$ to pay for $G/10$. The other two tests are $[U]>4E$ and $[q]-[P]>8E$. These yield the required savings even when $-1\le E<0$.

For the rounding error write $\eta_0=10^6\epsilon=10^{-9}$, with $\epsilon=10^{-15}$. In multiples of $\eta_0$, apart from uniform $o(1)$ in millionths, the errors of $\sigma,H,\Delta,V$ are $12,13,46,18$. Here $46=2\cdot13+20$ and $18=13+5$. Thus for $q,Z,J_*,U$ they are $76,77,77,122$ and for the last two costs $38+26+77=141$ and $114+26+77+46=263$. The fills have strict slack, so the extra loss in $[P]$ is only $o(1)$. The worst error in $[q]+[P]-2[Z]-8E$ is $(76+154+2104)\eta_0+o(1)=2334\eta_0+o(1)$. Consequently $(1-2334\eta_0)/8>1/16$ in millionths before the vanishing error. Use the unprojected $-20\epsilon$ on the support term. After the common $x^\epsilon$ and aggregate remaining subpower cost below $x^\epsilon$, that term still saves at least $18\epsilon$ in ordinary units. Fixed square roots and logarithmic sums preserve a positive power on the disjoint nonzero terms.

## One smooth factor

For G2 lines 987–1036, PG C.1–C.3, write $n=\log_xN$. The coprime average differs from the integral divided by $q$ by $O(x^{o(1)}/q)$ on units by divisor inversion. After completing the common variable, condition on $c_a/m$ modulo $a=r(j,j')$. The extensions are independent since $q/a,q'/a,a$ are pairwise coprime. The bounds $O(x^{o(1)}a/Q)$ on one centered conditional mean and $O(x^{o(1)}N/Q)$ on the average absolute value of the other give relative cost $x^{o(1)}R/N$ after the gcd sum. In the nonconstant modes with both frequencies nonzero use rank two at unit pairs and the elementary sums at the remaining primes. A zero second frequency costs $(k,b_0)$, so summation of the decay majorants gives $\sqrt{b_0}+N/b_0$ up to subpowers, uniformly even for small scales.

When $n>t+\epsilon$ variation suffices. Otherwise in the long case $n\ge2t-.659$ the selected $j$ gives $\rho=\log_xR\le2t-.659998$. In the second family the tail at $.057$ is $\le.4022$ jointly, and below that point the joint bound $.5732-3v$ gives density. Hence $R/N$ saves at least $.000998$ in exponent and $r[j,j']\ll x^{.660+o(1)}$, so the completed term gains since $3(.660)/2=.990$.

For short L let $h=2t-1$, $\eta=.000008$. On S the increasing thresholds give $a\le.428231$ and $t\le.532483$. On C, substituting the five rows gives the smallest $I-3t=-1.248670$ at C1, where $I=1-a-\zeta$. Thus $.350\le n\le.424$. The capacity split of PG C.1 uses $D=n-h-.000017,\ B=t-n-.000001$. If $B\le.149$, $D\ge.309760$ covers the portion above $.100$, and otherwise every member fits in $B$. For $w\le.3475$ the partial sum argument works since $B-2(.3475-D)=1.304965+n-3t>0$. For a heavier reserve use the first list if $B\ge.1798$ and the partial sum if $B<2(.3798)/5$. In between, $D\ge.286899$ by taking the maximum of $I-h-.000017$ and $1-t-.000018-.1798$ on each row. A single member covering $w-D$ suffices, or all have size below $w/4$ and the smallest two fit together and cover $w-D$ since each exceeds $.048686$. The attained bounds $\rho\ge n-3\epsilon-\eta$ and $b=\log_x\Delta\le n-h-\eta-20\epsilon$ give $H\Delta/N\le x^{-16\epsilon}$ apart from dyadic constants. The entry alternative gives savings before $O(\epsilon)$ of at least
\[
   5+4(n-3t)-9\eta\ge.005248,\qquad n-3h-4\eta\ge.102636 .
\]

For short O write $F=.149050,\ J=.125400,\ D=t-F-J$. The large-prime allocations fit since the first list above $.068$ has joint size at most $.2$ and the second has at most two such members, the smaller at most $.1$. Below $.068$ the already allocated mass is $\le 2\max(.2,.2866-1.5v)-v<t-3v$ while $v\ge\delta$, precluding failure. Put $b=D-e_1,\ \rho=b+F-e_2$ with $0\le e_i\le.000002$. Then $c=2t-\rho-b=F+2J+2e_1+e_2$ and $\rho-b-h\ge.002628$. The norm alternative gives
\[
  \rho-h-c/2\ge.101458,\qquad
  \rho+b-h-3c/2=1-5J-5F/2-5e_1-5e_2/2\ge.000360 .
\]
Thus the short estimates permit the incidence support and the derivative losses simultaneously.

## Three smooth factors

G2 lines 1037–1287 use PG E and F. A determinant zero modulo a prime power on reduced pairs is a unit-proportionality relation, since some coordinate is a unit. Its indicator kernel is a sum of all-ones blocks. The primitive character form on the unit block is bounded by $\varphi(u)$ times this full kernel, and congruence by the diagonal Kloosterman weights preserves the order. Set aside the actual zero determinant before taking the complementary divisor $Gv,\ G\mid d^\infty,\ (v,d)=1$. The strata $j,k$ in F.1 allow common primes with $n=v/(jk)$. The valuation constraints are local modulo $p^{1+v_p(G)}$.

For $p\mid d_0=d/\operatorname{rad}(G)$ the map $(r,b)\mapsto r^2b^3$ is onto with section $w\mapsto(w^{-1},w)$. At fixed input character apply Parseval on $a=z(1-t)^3$. The inner character sum divided by $p-1$ is $O(p^{-1/2})$ by `G1:K`(2), including trivial input. At fixed output $\nu=\kappa\omega^{-2}$ the factor $\omega^2(t)$ changes the Fourier argument to $z(1-t)^3/t^2$. Under $(t,z)\mapsto(1/t,tz)$ the natural new argument is its negative, a scalar phase after transformation. Interchanging the kernels and conjugating gives the same estimate. One local mean suffices trivially since its absolute size is $1/(p(p-1))$. Both sums of squares are therefore $O(1/p)$. For $p^i\Vert G$ with $i>0$, $s=r(1-p^iz)$ contributes $p^{-i}$ times a unit average. The last digit is additive. At most three exceptional $\omega$ have $\omega^3=1$. The others gain $O(p^{-1/2})$ by Gauss and their local coefficients have bounded squared sum by rank three. Cauchy gives total $O(p^{-i})$ even taking the maximum over the input. Multiplication gives the required $1/G$ factor and two $1/d_0$ squared margins up to fixed divisor powers.

In PG E the squared norm of $W^*W$ in the sum of squared entries is $\operatorname{tr}((WW^*)^2)$, sufficient after contractions. A fixed row and row difference give at most $2^{\omega(d)}$ possible half differences. Reducing $m_1m_4/(m_2m_3)$ to $u/v$ leaves the mask $(g,r)=1$ for its canceled divisor $g$. Invert first, use Cauchy over divisors of $r$, then drop the divisibility restriction in the resulting squares. The coefficient at $u/v$ is independent of the varying character, modulus and time. The hybrid bound divided by $T_1$ gives $kV^2+(YY')^2/T_1$ at height $O((YY')^2)$, up to one fixed loss. All four parameters are polynomial in $x$.

For the mass bound set $S=\max(1,\min(d,(B^2/d)^{1/3}))$. Extraction in the order $13,42,12,43$ leaves coprime numerator and denominator products. The Cauchy volume is $B^4$ up to constants. If either $G_{13}$ or $JG_{42}$ reaches $S$, retaining that sum of length $P$ saves $\min(P,d)$ by orthogonality and the at most $3^{\omega(d)}$ cube roots on units. Otherwise $AE,CE\gg(B/S)^2$. For $S>1$ the normalized character means have second moments $\ll x^{o(1)}(d^{-1}+P^{-1})$ at each volume $P=A,E,C$, by residue counting and the root multiplicity. When $E\le d$ use $A,C$ since $A^{-1},C^{-1}\ll d S^2/B^2\le1/S$. When $E>d$ and another volume is at least $d$ use these two. When $A,C<d<E$ discard fourth-root characters at cost $x^{o(1)}/d$. For others each of the two interval sums in the $E$ group costs $x^{o(1)}\sqrt d$ by the Gauss transform after inverting the extra unit mask. The bound is now $x^{o(1)}d/(E\sqrt{AC})\ll x^{o(1)}/S$.

For F.3–F.8 choose $\theta<\min(\epsilon,\nu)/2$ for the auxiliary twists. After rescaling the ratio variable by $T$ the Fourier density is integrable against every required fixed power, by taking the derivative order last. Beyond $x^\epsilon C_*\mathcal T/X_i$ each integration by parts gains $O(x^{\theta-\epsilon})$, and the principal zero mode is negligible only above $x^\nu$. The Mellin rotation at real part $1/2$ has uniform gamma bound including the limit of zero damping, and auxiliary powers translate the remaining Mellin transforms. The three dual factors have character and time opposite to the original numerators, hence the same orientation as the short denominator. The integer sieve thus applies on the product. In F.4 the extracted factor $W'$ divides the squared prefactor and multiplies the dual length. Cancellation leaves only the harmonic $z$ sum after weighted Cauchy. In F.5 with $GZT\asymp P/U$, the two nonprincipal terms reduce to
\[
 UPd Z/F,\qquad U d_0 d^3 B_0^2(GZT)^2/F^2,
\]
bounded by $dP^2+d^4B_0^2P^2/U$. The one-principal low-time bound is at most the geometric mean of $U^2P$ and $d^4B_0^2P^2/U$. For high time the two terms are bounded by $O(\sqrt d\,UP/G)$ and $O(d^{7/2}B_0^2P^2/U)$, which fit the same three-term target.

For averaging, a smooth factor at $X_i\le\sqrt{C_*T_1}$ uses its fourth power polynomial of length $O((C_*T_1)^2)$ with squared mass $x^{o(1)}X_i^4$. Above the threshold the dual dyadic block $H'$ has fourth power length $\ll x^{4\epsilon}(C_*T_1)^2$ and squared mass after normalization $\ll x^{o(1)}(X_i/H')^4(H')^4$. The common-weight requirement is essential here. At each index invert the combined mask before taking eighth powers and drop each removed divisor's modulus restriction only in the nonnegative sum, paying $\sum_l l^{-4}$ after rescaling. A primitive conductor $c\mid Gd$ satisfies $\operatorname{rad}(c)\mid d,\ c/\operatorname{rad}(c)\mid G$, giving multiplicity $\ll x^{o(1)}D\mathcal G/C'$ when $c\asymp C'$. Three-factor Hölder gives the $8/3$ moments. In F.8 put $K_0=\mathcal G D_1,\ V_*\asymp P/(U\mathcal G TF)$ and use $4,8/3,8/3$. Substitution in the resulting fourth root gives
\[
 DP^2\left(\frac{1}{F(\mathcal G T S_0)^{1/4}}
      +\frac{\sqrt{U B_0^2/(FP)}}{(D_1 S_0)^{1/4}}\right).
\]
Here $F$ is the scale of the removed factor $f$ in F.8. For $D_0\asymp D/D_1,\ B_0=M/(gk)$ the definition of $\mathcal S$ gives $D_1 S_0\gg\mathcal S(D,M)/(gk)$ by comparing the constant, linear and cube-root pieces. Since $\mathcal G\gg D_1,\ B_0^2/P=Mj/(Hk)$, the extra $(gk)^{1/4}\sqrt j$ is summable against $gP^2=N^2/(g^3j^2k^2)$ over dyadic $f$ scales and the integer indices. When exactly one ratio is principal at low time, $f=n$ and the other ratio has conductor dividing $d$. The refined $1/G$ coefficient sum yields $UPB_0d^{3/2}/(GT)$ and hence the middle term in PG (transaverage).

In F.9 two principal ratios force $\omega^2=1$ and, on primes of $G$, also $\omega^3=1$. A nontrivial quadratic coefficient at the other primes is $O(p^{-1/2})$ by the additive convolution norm $\sqrt p$ and two counting norms $O(\sqrt p)$, divided by $(p-1)^2$. On a physical pair with $\Delta\ne0$ the main density of $\mathbf1_{(n,D')=1}n/\varphi(n)$ is
\[
 \mathcal C(D')=\frac{\varphi(D')}{D'}\prod_{p\nmid D'}(1+1/(p(p-1))).
\]
It is independent of $G$. In the divisor expansion the absolute tail weighted by $1/f$ is at most $Y^{-1+\theta}\sum_f|c_f|f^{-\theta}$ for $Y\ge1$ and $0<\theta<1$. On polynomial ranges this is $x^{o(1)}/Y$ in the fixed-loss convention. The nonprincipal error $x^{o(1)}\sqrt{k'}/Y$ multiplied by $U/(G\sqrt{k'})$ is $x^{o(1)}U^2/|\Delta|$, summable by divisor multiplicity and the harmonic bound. After projection the valuation tests have already been included. Imposing them again would destroy the cancellation. The constant term for $p\nmid G$ gives mass $(p-1)^{-2}$ on every ordered pair of distinct units. The diagonal receives total mass $\sum_{i\ge1}p^{-i}=1/(p-1)$, uniformly distributed, also for $p=2$. The tail beyond $G>R$ costs $x^{o(1)}R^{-1/2}$ by the prime-support product. Thus the mean of the centered product vanishes.

In F.10 a globally zero frequency vanishes after subtracting the mean, since its coordinate is determined. For $j\ge1$ local zeros the normalized sum is $(-1)^{3-j}(p-1)^{j-1}/p$. With the removed full parts $b_i$, $P=\prod b_i,\ b=\operatorname{rad}(P)$ and $A=\prod\operatorname{rad}(b_i)$, the cost on $b$ is $\le A/b^2$ and $A\le\min(P,b^3)$. The trivial character primes $v$ cost $x^{o(1)}v^{-2}$, while at $d$ coherence makes $\pm a_qP/(bv)^3$ independent of $u$. For $u=1$ the retained kernel is centered. Otherwise the primitive characters already kill the mean. The longest removal sum converges even for the weakest decay since $A/\sqrt P\le b^{3/2}$ and $b_d b_u=b$. In the averaged last term use $A/P^{3/4}\le b^{3/4}$ and $\mathcal S(D',M)\gg\mathcal S(D,M)/b_d$. The net powers of $b$ are at most $-3/2,-5/2,-2$ in the direct estimate and $-3/2,-3/2,-5/2,-2$ in the averaged estimate. The final extra factor uses $UM/H_0=x/(DQ^2)$, small since $t>1/2$.

### Endpoint proof of the triple margins

In millionths use $t=T+2$, $y=2T-10^6+10$, $m=2\cdot10^6\mu_{\max}$, and $r=\max(0,\min(3y,m-y))$. The selected exponent is in $[y-2,y]$, so the first saving after division by two is at least two millionths. The remaining margins multiplied by $24\cdot10^6$ at the upper corner are
\[
\begin{aligned}
 D_1&=24(10^6-y)-36t-12m,& D_2&=24(10^6-3y-t-m),\\
 A_1&=D_1+r,& A_2&=12(10^6-t)-6m-18y .
\end{aligned}
\]
Both pairs decrease in each coordinate. Indeed even on a switching piece the increasing slopes of $r$ are at most $3$ in $y$ and $1$ in $m$. In particular the monotone S thresholds from PG §11 reduce the whole S check to S73 and S81. For transparency the integer substitutions are as follows.

| Row | Test | $t$ | $y$ | $m$ | First | Second |
|---|---|---:|---:|---:|---:|---:|
| P | Direct | 525860 | 51726 | 199997 | 1427652 | 2855160 |
| S73 | Direct | 531824 | 63654 | 276113 | 13284 | 26424 |
| S81 | Averaged | 532483 | 64972 | 284693 | 49884 | 2732550 |
| C1 | Averaged | 532890 | 65786 | 280000 | 74454 | 2741172 |
| C2 | Averaged | 534042 | 68090 | 270000 | 102238 | 2745876 |
| C3 | Averaged | 535194 | 70394 | 270000 | 3166 | 2690580 |
| C4 | Direct | 537472 | 74950 | 200000 | 452208 | 904272 |
| C5 | Direct | 541222 | 82450 | 140000 | 857208 | 1714272 |

For example C3 has $r=270000-70394=199606$, giving $24(929606)-36(535194)-12(270000)+199606=3166$. Using the direct estimate here would instead give a negative first margin. No interchange of estimates across this boundary is justified. In `G2:prime` the three pair inequalities give $\mu\le(3a-1)/2+O(1/L)$ on P and S. On C subtracting $1-2a$ from the listed distinguished block caps gives $.14,.135,.135,.10,.07$ exactly. Changes of $O(1/L)$ can be implemented by bounded rescalings of supports. The margins therefore precede the choice of auxiliary losses, and each multiplier and cutoff can be fixed uniformly over the active boxes.

**Scope of the verdict.** I found no remaining obstruction to these four applications. No independent assumption on the distribution of primes beyond the specified inputs, or uniformity in the number of hybrid iterations, enters the arithmetic above.
