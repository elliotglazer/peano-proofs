# D18.3 addendum to the review of spatial derivatives

**Verdict.** The strengthened threshold is valid. I checked the changes to §§10.1–10.6 against D18.2, including the abstract and introduction's numerical claims. The lattice theorem remains an input. The individual-dimension inequalities are unchanged.

Version of `double.tex` | SHA-256
--- | ---
D18.3 | `9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c`
D18.2 | `6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062`

**Lemmas 19–20.** In the simplex identity, induct on arbitrary distinct nodes. The upper face gives argument $t_\ell+\sum_{i<\ell,\ i\ge1}u_i(t_i-t_\ell)$, so its reordered nodes cause no sign change. The denominator is $t_\ell-t_0$ and normalization by $\ell!$ gives a probability average. All arguments lie in $[0,r]$, hence the integral of $|f^{(\ell+1)}|$ bounds the error from the derivative at zero. For the cutoff $N=\nu 2^{6D^2}$, Parseval gives $\|g-g_N\|_2\le\sqrt\rho\,\nu/N$ uniformly in mesh and periods. The resulting bounds $2^{-D^2+6D+4}$ and $2^{1-5D/2}$ are each strictly below $2^{-2D-5}$ for $D\ge16$.

**Lemmas 22–23.** At zero the symmetric midpoint error is $2\ln((2N)!/(4^NN!))-2N(\ln N-1)=\ln2+2(R_{2N}-R_N)$. Strict convexity of $1/x$ gives $R_{n+1}<R_n$. The shift loses at least $4h^2$ on the central pair and gains at most $4h^2/3$ elsewhere. For the variation, the two peaks straddle a minimum on $[-1/2,0]$, including the limiting cases $x=0,1/2$. Its secant uses only central density. Consequently $p_1p_2/b\le\sqrt3$ and $g(-1)g(1)\ge(3/(2\pi))(3/7)>1/5$. Summing the four monotone pieces gives variation at most $\ln15$, hence the factor $2\sqrt{15}$.

**Lemma 24.** The alternating bounds imply $-1/8\le Y_0'(1)\le-7/128$ and $E_0(1)\le12261/16384<3/4$. The two shears cost at most $(1+a_n)^4$ on the squared norm. Their product over orders costs at most $\exp(2\nu^2/t)$. The initial squared norm at $t$ is bounded by $E_0(t)\le E_0(1)$, while $E_\nu(s)\le E_\nu(t)$ for $t\ge s$. Even a finite choice $t=\max(s,1024\nu^2)$ suffices, since

$$
E_\nu(s)\le e^{1/512}\frac{12261}{16384}
<\frac{512}{511}\frac{12261}{16384}<\frac34 .
$$

Thus $|J_\nu(s)|\le s^{-1/2}$ throughout $s\ge2\nu$. The combined constant is $e\sqrt{30}<15$, since $30(49/18)^2<225$. With $B=15\cdot2^{-2\nu}$, the threshold $k=2^{2\nu-4}=2^{D-6}$ is four times the previous one and $kB=15/16$. This gives $\chi=k+1>2^{d-9}$ with the same order and coordinate bounds.
