# Working calculations for the ordinary two-band input

Paths are relative to the original manuscript directory. The article is `teams/26/wave-pairs.tex`. I treat the numbered arithmetic source and the first angular construction as earlier results. The argument here concerns what is available **before** choosing calibrated words. It has two independent entries to the scalar and elliptic pair test.

## Which hypothesis actually has to come first

The starting pair has no need for a two-sided bound on a scalar discrepancy. In the notation of `working/rectangles.tex`, keeping the scalar contribution as an unknown gives

\[
  64D_0^\omega(f,f)-2\sigma T^\omega(I,J) \ge -288C_A-2,
  \qquad f=1_I+1_J.
\]

Both signs involve the same scalar unknown. For the wave derivation use ordinary heights on log frequency, with coefficients \(b_i=8l_i\), \(q_i=\sigma_i l_i e_1\) and \((\sigma_1,\sigma_2)=(1,\sigma)\). The first moment of phase is zero. With the intervals translated into the nonnegative half-axis,

\[
  \mu \le 8(l_1+l_2)\le 18,\qquad
  \delta^2=64(\sqrt{l_1}+\sqrt{l_2})^2\le 288.
\]

No good-prime lag hits either diagonal, since the smallest possible good prime is five. There is just one directed angular cross term. At width 64, the lower bound on the energy and an increment from zero suffice. The proof of `b10:along` goes farther and invokes a scalar rectangle bound. Stopping before that invocation avoids importing it. The local short cost in `b19r:short` concerns a mesh on a fixed small band and has no arithmetic hypothesis on long prime sums.

The first circle exclusion also does not use the pair just obtained. The needed window condition follows from the full modular transformation law, squarefree Euler identities, and the Fourier norm bound. In the dyadic calculation the denominator is \(p^2\), so the rational window weight is \((n+1)\sum a_p^2/p^2\). At \(M=(2^{32}C)^{16}(n_0+1)^{17}\), a putative run with each weight above \(17/16\) gives

\[
  Z/M\ge e^{-8}2^{32}C,\qquad Z/M\le2^{10}C .
\]

The upper estimate uses the part of the squarefree product below \(2^{64M}\). This is the part of `b29l:mod` and `b25:block` needed before the chart choice. For the alternative numerical argument below one can keep the single circle, so even the Fourier calculation can be postponed.

## Why a common rotation matters

Fix a product state and a good prime \(p\). All crossings in one row must use the same unit \(h\). For \(v=u h^j\) and the right basis unit \(b\), writing \(z=aub\) gives \(avb=z(\bar b h^j b)\). Averaging \(a\) over the eight signed units gives covariance \(I/4\). Averaging \(b\) over the four unsigned basis units cancels the imaginary part, giving the identity

\[
   \operatorname{avg}_{a,b}
      \langle aub,A\rangle\langle avb,B\rangle
       =(\beta_{p,j}/8)\langle A,B\rangle.
\]

The order of composition matters. A left correction \(a(c)\) to the measured coordinate cancels from the relative unit as \(c\) is invariant. A different left correction on each band would leave an intervening product. Nor can one infer the square from adjacent scalar products. The triple \(i,1,i\) has both adjacent real products zero, yet its end product has real part one. A single rotation of real part zero has square \(-1\). This is why I used `b06:transport` and the local specializations on the same state before summing.

The two heights contribute \(4^2\), the two signed averages contribute \(\beta/8\), and the lower frequency contributes \(e^x\). The product on a lag \(y=j\log p\), with the logarithm included, is

\[
  (\log p)e^{-y/2}
      (f_U(x)f_V(x+y)+2\beta_{p,j}\langle g_U(x),g_V(x+y)\rangle).
\]

The parenthesis is between \(15/16\) and \(17/16\) times the scalar product of the two scalar heights. This proves the allowance for discarding mixed contributions at small primes. The power sum at a single prime is at most two, so an omitted set of at most \(N_U\) primes costs at most \(3N_U b_U b_V/l_V\) when \(V\) is one interval to the right. Omitting every prime at most \(N_U\) avoids deciding equality of \(\log p\) and a named old diameter. No analytic estimate for the high powers enters.

The one-row loss is essential. At duration above the sum of all thicknesses times their lower frequencies times \(\log p\), the sorted packet argument counts all pairs in one defect. If there is one old packet its whole image maps to zero modulo the old annihilator. The same subtraction with two old packets would subtract too much whenever those old packets overlap. This accounts for the strict prime cutoff. Generic defects from replacing the old annihilator and the new cuts cost \(B\zeta\) at most, and each prime costs \(2D_p\zeta\) for the two comparisons. I fix the durations before specifying the tolerances.

## Price on the chosen chart

The dependence on the number of coset cells was a possible source of a nonuniform constant. Retain just one ball of radius \(2^{-10}\) with core radius \(2^{-11}\) and the band \((-a,a)\), \(a=2^{-8}\). The histogram of the core has a lower bound even in the normalizer. The coordinate hat mesh \(2^{-14}\) uses at most \((2^{15}+1)^4<2^{64}\) functions. The sum of products of matching hats on two independent points is supported in distance \(2^{-12}\), is at most one everywhere, and has integral at least \(2^{-64}\) by Cauchy--Schwarz. Translation invariance gives the lower bound on the core. Hence the weighted mass \(M_0\) of the squared separator is at least \(a2^{-64}\).

A direct coset-cell price bound by summing separate estimates can grow without bound. Instead I first use nine raw scores independent of the cells, with vertices \(0,\pm 2e_i\). For \(d_1=6\cdot 2^{20}\), \(d_0=3-d_1\), the score for a vertex is \(d_0+d_1\langle v,\gamma_*\rangle-\zeta\). Its negative is a single leaf with the standard relative-age term and coefficient norm plus absolute constant below \(2^{25}\). The raw mesh price is therefore at most \(9 C_1(1+2^{25})^2\) summed over the vertices. Each shifted grid can be padded from a common baseline \(-2^{26}\), with total weight at most \(2^{28}\). One whole-cost allowance per vertex pays the padding and another pays multiplication by coset weights through `b20b:weights`. The latter works by integrating upper-level unions of coset cells, whose total increments sum to at most one. With \(B_0\le 1+8C\), the total bound is at most

\[
  9(C_1(1+2^{25})^2+2^{29}(1+8C)).
\]

The common sort and a factor four for selecting a level, with a further factor two for \(1/N\), fit in \(C_{\rm sep}=2^{60}(1+C+C_1)\). This is a bound relative to the earlier raw mean constant. It is fixed before the later wave support or any diameter is specified.

On ambient coefficient arrays of degree at most two, displacement by at most \(1/512\) alters the identity by less than \(1/64\) in absolute coefficient norm. The target polynomial has coefficient norm at most four and is at least \(1/4\) on the group. Thus the inverse error bound \(4/63\) leaves positive weights. The convolution allowance is at most \(20a e^{4a}(C_{\rm sep}+1)/M_0\), comfortably inside \(2^{72}(1+C+C_{\rm sep})\) after the indicator trimming. Taking \(a=1/256\) also leaves \(8a\le1/16\) for the source bandwidth and \(8ae^{8a}<1\) for nonnegativity of the short cost functional.

## An independent route before energy prices

I worked out a second proof to check how much of the comparison really belongs to the pair input. Raw slots have the convenient height \(P=e^{x/2}(A G-4\chi F\langle\gamma_*,q\rangle)\) at a common chosen level \(A\in[8,9]\), with \(x\) now log time. The large scalar integral and the prime sum make uniform additive approximations of \(G\) delicate. A deterministic tiny mesh with one price charge per step is unsuitable. Use a random suffix instead.

On each of at most 36 cells of length at most \(1/16\) starting at \(c\), use just the height factor \(G(x)=2e^{(c-x)/2}\) on a suffix. The desired probability of occupancy is the increasing function \(e^{(x-c)/2}/2\). To obtain a rational finite distribution, approximate this probability on left endpoints and replace each approximation by the maximum so far after clipping. Its successive increments give the probabilities of the corresponding suffixes. With mesh and point errors at most \(\rho/8\), the probability error is at most \(\rho/4\). The height mean error is at most \(\rho\). One price charge per occupied cell suffices, even though the number of layouts grows with the requested accuracy.

Distinct cells use independent choices. At every contributing prime-power lag the two points lie in distinct cells, so every discrete product has exactly the product of the means. Independence would be false on the continuous part of a single cell. At the left endpoint the ideal height has second moment two and mean one. Keeping the full cell-square covariance gives a bound \(2\cdot36\cdot4/16^2=9/8\), using the symmetric scalar kernel. Through total diameter \(d\), a bound \(2^{12}e^{2d/3}\) on the variation of either directed kernel permits \(\rho=2^{-32-2d}\), since the residual of each form is at most \(2^{16}\rho e^{2d/3}\).

There is also a coefficient problem. If the test only gives \(A^2D-2\sigma T\ge -R\) for \(A\) as large as nine, the goal with 64 is unwarranted. For \(A=9,D=1,T=81/2,R=0\) both tests hold but \(64D-2T=-17\). I take the angular factor \(\lambda=9/8\) in the raw test. It changes the leaf norm to \(9/32\) and leaves the occupied fraction in \([7/32,27/32]\), strictly inside the allowed ages. Averaging the two signs gives \(A^2D\ge -R\) and

\[
  64D-2\sigma T=\lambda^{-2}(A^2D-2\sigma\lambda^2T)
      +(64/A^2-\lambda^{-2})A^2D .
\]

The coefficients are nonnegative and sum to at most one. This is the smallest constant \(\lambda\) that works by this comparison over the whole allowed range of levels. Both signs must have the same level in this argument. For a fixed suffix list changing the relative sign on the second band merely exchanges the two common-sign choices in the individual summands of the reference degree. That observation allows one common weighted threshold selection and the same price bound for each sign.

At the actual mass width a neutral source maps by a generic isomorphism, giving the upper bound on the local sum. For rational-only widths take \(w=\mu+e\) with \(e\) small and positive. On a fresh disjoint time interval to the right of the original nonnegative support use a full box of length \(1/16\), thickness \(16e\) and moment at most \(e\). It contributes at most \(e(w+16Ce\log 32)\) in degree. The old widths contribute \(e\nu\). Both costs can be made smaller than \(1/4\) in total after the layout and level are fixed. Projection of the enlarged cokernel onto the old cokernel suffices, so no new mixed losses need be counted. This argument is on the ordinary targets. It has no linked marked point input.

## Reversals and a nonstandard old list

The reversal satisfies \(\check P(-x,\bar\gamma)=e^x P(x,\gamma)\), so it swaps \(\mu\) and \(\nu\). If \(v=\nu+t\) with \(t>0\), transposition and neutrality give

\[
 h_w\ge v(w-\mu)-w(v-\nu)=(w-\mu)\nu-t\mu .
\]

This is enough for nonnegativity even before upper finiteness is known. Rotation invariance follows from transposition and right translation of the pressures. Reverse widths are tested against \(\nu\), so the same numerical width on an old list and its reversal may fail even to be admissible. A right translate increments the log coordinate by \(y\), sends \(q\) to \(e^{y/2}q h\), scales the amplitude sum by \(e^{y/2}\), and preserves mass.

The upper estimate from the empty list needs no old term. For the converse keep the identical width and original kernel, append a right-hand interval of length \(k^2\) with positive amplitude bound \(B\ge b_U\) and mixed vector \(-q_U\). Then \(\delta_V=B/k\) and \(\mu_V\le2B/k^2\). Write \(e(X)=\mathcal S(X)-m|q_X|^2\). The necessary remainder is exactly \(e(V)+e(U+V)-e(U)-e(V)\). The polarization is crucial. Separate bounds on \(e(U+V)\) and \(e(U)\) leave a fixed error of order \(\delta_U^2\). Applying the mixed bound instead leaves only

\[
 (C_A+4C_2+3N_U)B^2/k^2+8C_2\delta_U B/k .
\]

Thus \(k>1+2B/t+(C_A+12C_2+3N_U)B^2/\xi\) suffices with \(0<t\le w-\mu_U\). A strictly positive rational \(B\) works even for zero old amplitude. Each reversed old request gets its own right-hand addition. Reversing a combined list would put that addition on the left.

In the trial-index version the two sizes of the error are \(\eta B^2\) above and \(3\eta B^2\) below with \(\eta=B_0\epsilon e^{3d}\). Compute the old interval bounds, \(k\), the enlarged diameter \(d\) and then the required precision for lower coefficients. Each decrease in the trial index recomputes all of them. In the exact version only the least successful index and its one witnessing precision are selected first. Failure of every lower test at every precision permits \(\epsilon=0\) at any later diameter. The underlying source still uses PA. The arithmetic control of finite substitutions and numerical checks is separate.
