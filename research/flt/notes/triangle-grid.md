# Three flags and a single rational mark

Original optimization note for a route that would bypass an external standard-box check at exponents at least seven. The consequence is conditional here on establishing the indicated special case of the comparison in arithmetic.

## FL-TG01. Minimal comparison target

Use the notation of [*Absolute spectral height inequalities on the projective line*, lines 665–856](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L665-L856), source SHA-256 `4d673ba425def965b955bb45a11b4313a7dc436b6a56e2169c65fb58eb5eb98e`. The method of [lines 1687–1826](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1687-L1826) gives useful formulas. Its independent-weight corollary assumes a nonrational mark. The argument here checks stability directly and needs only Theorem E restricted to a rational mark, with the weaker positive reflection sign.

Let $A=x^n$, $B=y^n$, $C=z^n=A+B$ with coprime positive bases, $n\ge7$, $A\le B$. Put $H=\log C$ and
$$
 L L^{\mathsf T}=\frac{2}{\sqrt3}
  \begin{pmatrix}1&1/2\\1/2&1\end{pmatrix},\qquad
 S=\frac12\log(2/\sqrt3).
$$
The mark $P=[A:B]$ has height $h(P)=S+\frac12\log(A^2+AB+B^2)\le S+H$. At primes $q$ dividing $A,B,C$ respectively take flag rows $(0,1),(1,0),(1,-1)$, all of height $S$. Adjoin respectively $(1,0),(0,1),(0,1)$ as second row, giving local parameters $A/B,B/A,C/A$. They have the required positive valuations $c_q=m_q\log q$ with $m_q\ge n$. All other places have zero weight and can use the coordinate flag with integral ratio. The mark differs from every weighted flag.

Use order two on $[1,2)$ and zero elsewhere, hence $R=1$. No two active slots are related by a nontrivial prime power even at $q=2$. Take weight $w_q=r c_q$, $r=27/40$. The total contact is $\log(ABC)$. Since $z>y$, $z^n-y^n\ge z^{n-1}$ by factorization. Also $B\ge C/2$. Thus
$$
 \sum c_q\ge(3-1/n)H-\log2\ge(20/7)H-\log2>2H,
 \qquad H\ge7\log2.
$$
The flag masses are at most $rH$ each, the mark mass is one and $r\sum c_q>1$. This gives the half-mass condition.

## FL-TG02. Weights without a logarithmic optimizer

For a rational local parameter $t=q^m u$ with $q$-unit $u$, the coefficient of a first-order discrepancy has valuation at least $(m-1)\log q$. Indeed, the algebraic lift of $u$ belongs to the integral ring by inverting a rational unit denominator. Its difference from its bracket belongs to the kernel $(\xi)$ of evaluation. With $\xi=q-\langle q\rangle$ and consistent product brackets the coefficient for $t$ is $q^m\partial u+m q^{m-1}u$. This also yields the needed integral lower bound at an unweighted place when $m=0$ by retaining the coefficient $m$. For a weighted place take $d=6c/7$ where $c=c_q$. It suffices to obtain the two-layer inequality
$$
 D_q^0\ge\int_1^2 \min\{z w_q,d,2c-zw_q\}\frac{dz}{z^2}.
$$
The breakpoints are $80/63$ and $320/189$. Integration gives
$$
 \frac{D_q^0-Sw_q}{c}\ge
   2r-1+r\left(\log\frac{24}{49r^2}-S\right)>2r-1.
$$
The strict inequality follows by fourth powers from $3\cdot24^4>4\cdot49^4 r^8$. Thus $2(D_q^0-Sw_q)>.7c$. There is no need to optimize the weight or approximate a transcendental weight at the actual places.

## FL-TG03. Reflection with either sign

After multiplication by two the required comparison is
$$
 2\sum (D_q^0-Sw_q)\le2h(P)+K_+(2).
$$
Writing $F(t)=t\log t$, the opposite term is bounded by
$D(2)=F(2)-2F(3/2)+F(1)=5\log2-3\log3$.
Hence $K_+(2)=-\gamma-\log(2\pi)+2\log2+D(2)$. In particular
$$
 2S+K_+(2)+.7\log2
 =8.7\log2-3.5\log3-\gamma-\log(2\pi)
 <7.7\log2-4.5\log3-\gamma<0 .
$$
Here $\pi>3$, $\gamma\ge 1+1/2+1/3-\log4>.44$ by comparing the harmonic sum with the integral of $1/t$, $\log2<.694$, $\log3>1.098$. For the last two bounds integrate the geometric series for $2/(1-u^2)$ at $u=1/3,1/2$, through the $u^9/9$ term in the resulting sum. Bound the remaining sum by $2u^{11}/(11(1-u^2))$. The $\pi$ bound follows by inscribing a regular hexagon in a unit circle. The comparison is impossible since $.7\sum c_q\ge 2H-.7\log2$. The strict margins therefore permit the less favorable archimedean sign.

The estimate for $n=5$ with the same contact lower bound replaced by $4c/5$ loses the required coefficient. Indeed even at the stationary point $r^2=(12/25)e^{-S}$ the normalized coefficient $4r-2$ is below $.68$. A separate fifth-power descent addresses this case.
