# The Fermat packet, including an integral spanning realization

Research calculation and author check, 17 December 2026 UTC. The statement tested is the exclusion in the arithmetic interpretation of positive primitive solutions of $x^n+y^n=z^n$ for every internal $n\ge7$. This includes variable and nonstandard exponents. The calculation below also proves that a strictly smaller set of conclusions of the companion height argument suffices for this particular application. It changes neither manuscript.

## DG-01. Scope and comparison points

The following versions identify the mathematical inputs. Hashes are SHA-256.

| Text | Hash | What is used |
| --- | --- | --- |
| Fermat C4 | `3b58349c5ad5239e04e11c47e77d8f2379a377d7282be4aa22196c3391696de9` | §§5–6 as the calculation to challenge |
| Height, jets | `c524acad2d059692de2c83908484e3261862c397519bfdf21945a980ba69ef62` | Evaluation, Local volume, Change of coefficients |
| Height, joint | `770b4512c5b5a31c5f216e8d54d0a2ab17c45e4f0976332f8faf5f1483bdd8fc` | Cost of a labelled list |
| Height, energy | `17ee75c24cf7d2ae1601088dc4724165425f403e38393e120877ec63a56ee089` | Profiles and energy, filtration and stability |
| Height, neutral | `35960dc05ca91482f3ce8b20e11d4178de6f0d5bec78393583f22c94b079d86f` | Integral spanning hypothesis, finite sets |
| Height, graph | `c4ff10becf89f236b4b7801cfbe21bb50aef30217f083512f481576dd903a9a1` | Dual norm of the graph |
| Height, hc-graph | `15f4866e29ac2c8b03b66caf94771b299f0a5382829b318b8b059238ad294ea6` | Comparison in the graph metric, before transfer |

The baseline C4 calculation applies the prescribed-metric result using the frame with $t=1/\|\lambda\|$. The alternate realization in DG-05–07 uses the graph lemma *before* the approximation argument. It still uses that lemma's arithmetic foundations, including the filtered-volume calculation in the height article. No statement about Wiles, abc, or any external Diophantine theorem enters here. No numerical sample is an input. Terms such as a finite sum, a field element, and a real number have the interpretation of the two articles.

## DG-02. The exact two pivots

At a prime $p$ set $\ell=\log p$. After a unimodular change of integral flag and division by a rational $p$-unit, take the primitive row $(1,t)$ where $t=p^m z_0$, $m\ge0$, $z_0$ a rational $p$-unit. Put $c=m\ell$. In the evaluation ring write $P=[p^\flat]$, $\xi=p-P$. Then
\[
 t=z_0P^m+\xi Z,\qquad
 Z=z_0\sum_{j=0}^{m-1}p^{m-1-j}P^j,\qquad
 h=\nu(\theta Z)=
 \begin{cases}
 (m-1+v_p(m))\ell &m>0,\\
 +\infty &m=0.
 \end{cases}
\]
In particular $h\ge (m-1)\ell$ when $m>0$. This formula is an identity in the rational specialization of the evaluation ring. It does not choose a multiplicative lift of every rational unit.

Write $x=uw$ and first take $x/\ell$ rational. To avoid all fractional column operations, translate both shifts $x/2,-x/2$ up by $x/2$. Put $L$ equal to the bracket of valuation $x$. In the translated problem the row is $(L,z_0P^m+\xi Z)$. Set $V=z_0P^m$. There are two cases.

* If $x\le c$, subtract $(V/L)$ times column one from column two. This coefficient is integral, since the quotient of the two brackets has nonnegative tilt valuation. The new row is $(L,\xi Z)$. First vanishing replaces the first input by $\xi$ times a free input. After division by $\xi$ the second row of readings is $(L,Z)$.
* If $x\ge c$, subtract $(L/V)$ times column two from column one. This coefficient is integral for the reverse inequality. Now the row is $(-(L/V)\xi Z,V+\xi Z)$. First vanishing replaces the second input by $\xi$ times a free input. After division the new row is $(-(L/V)Z,V+\xi Z)$.

The respective total pivot values, **after subtracting $x$ for the common translation**, are
\[
 x+\min(x,h)-x=\min(x,h),\qquad
 c+\min(x-c+h,c)-x=\min(h,2c-x).
\]
Thus the exact value is $\min(x,h,2c-x)$. The branches agree at $x=c$, including the case $h=c$. One may get a negative value for $x>2c$, the translation has not made that value disappear. For $m=0$ the formula is $-x$ for $x\ge0$. When $m=1$ it gives zero on $[0,2c]$. If $p\mid m$ the middle height is at least $c$ and can be omitted. At $w=0$ every primitive integral row gives zero. For an unselected prime choose a unimodular basis beginning with the primitive row. This gives the same zero directly even when a coordinate happens to vanish. The zero second coefficient is excluded in the selected data.

The continuity of the volume in both shifts extends the identity to arbitrary real $x$. The local formula is a continuous piecewise affine function even at a tie of any two minima. It applies simultaneously on the full internal finite list by the common tables of the height argument. Only finite powering, finite geometric sums and one lift per prime at a value-group argument enter this calculation.

## DG-03. Aligning the slots and cancelling the different

Use $E=\mathbb Q(i)$, $e=2$, every label active on $I=[1,2)$, two leaves of shares $1/2$, both carrying $d=\mathbf1_I$. The nonzero order is $q=2d$. At base frequency $1\le u<p$ one has $p^s u<1$ for $s<0$ and $p^s u\ge2$ for $s\ge1$. Thus only $s=0$ occurs, even at $u=1,p=2$. The two distinct automorphism labels remain present.

Here $R(d)=e/2$, $B(d)=e\log2$, $R(q)=e$, $B(q)=2e\log2$, $\Delta=1/2$. At $v\mid p$ the residual colength after division by $e$ is the integral $D_p^0$ of the preceding minimum against $du/u^2$ **plus** $\delta_v$, because $\frac12\int_I 4\,du/u^2=1$. One can see this without any cancellation assumption at the ramified prime. In the integral basis $1,i$ the two rows of the embedding matrix are $(1,\pm i)$, giving valuation $\delta_v$ of the determinant. The second-layer parameter adds another $2\delta_v$ to that layer before normalization. Thus the two layers add $\delta_v+3\delta_v$ before integration and division by $e$, exactly as in Change of coefficients. The trace matrix is $\mathrm{diag}(2,-2)$, so $D_E=\log 2=\sum n_v\delta_v$. The requirement that the flag be rational and identical before all automorphisms holds at every place in this application.

For the packet terms in the graph bound the identity is
\[
 \frac{C(q)+4\mathcal W(d)}e
 =\frac{4A_\Gamma(d)}e+D_E+2\log2 .
\]
Indeed $C(q)=4C(d)$ and $4B(d)R(d)/e^2=2\log2$. In the final prescribed-metric bound the additional $-B(q)R(q)/e^2=-2\log2$ removes the last term. These two normalizations should not be interchanged. The block term in either calculation contributes $\log2-G_h/2$. The local different cancels exactly $D_E$ after summation.

In reciprocal frequency the two labels give intervals $[1/2,1]$. The only pair has conjugate labels, so its contribution is negative. In fact its integral in $2A$ has magnitude
\[
 \int_{1/2}^1\!\int_{1/2}^1\frac{ds\,dt}{s+t}
 =2\log 2-3\log(3/2)>0.
\]
Integrate first in $s$, then use $u\log u-u$ at the four corners. Each separate endpoint term is $\log2$. Thus the exact residual constant in C4 is
\[
 K=\log2+\frac{4A_\Gamma(d)}{e}
   =3\log2-\gamma-\log(2\pi)-\big(2\log2-3\log(3/2)\big)
   =\log(27/(8\pi))-\gamma .
\]
In particular the weaker bound $K\le\log(4/3)$ needs only $\gamma\ge0$, $\pi\ge3$ and the nonpositive sign of the interaction. The harmonic-integral comparison gives $\gamma\ge0$, and integration of the even-length alternating geometric truncation through $x^{14}$ in $(1+x^2)^{-1}$ gives $\pi/4>33976/45045>3/4$. C4's stronger bound $K<0$ follows as stated there.

## DG-04. Rational data and the two interior changes of slope

Suppose $A=x^n$, $B=y^n$, $C=z^n=A+B$, $x\le y$, pairwise coprime bases, $n\ge7$. Set $H=\log C$, $W=\log(ABC)$ and $\lambda=(A,B)$. Use the three flags $(0,1),(1,0),(1,-1)$ at primes dividing $A,B,C$ respectively. The chosen complements $(1,0),(0,1),(0,1)$ give coefficients $(B,A),(A,B),(A,C)$, always with a first coefficient prime to $p$ and a second of order $m=v_p(ABC)\ge7$. Use $w=rc$, $r=27/40$, and the lower height $(6/7)c$. Define
\[
 G=s\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix},\qquad
 s=2/\sqrt3,\qquad S=\tfrac12\log s.
\]
These flag rows have squared $G$-length $s$ and $\|\lambda\|^2=s(A^2+AB+B^2)$. In particular $\|\lambda\|\le\exp(S) C$. This matrix has determinant one.

Since $x<y$ here, $B\ge2$ and $AB>A+B$ unless both are $2$ or $A=1$. The strengthening in DG-06 directly excludes both exceptions and gives $W>2H$. Consequently the three flag masses $r\log A,r\log B,r\log C$ are individually at most $rH<rW/2$. The additional line through $\lambda$ has mass $R(q)/e=1$ and is distinct from each flag line, by the displayed coefficients. The inequality $rW>1$ follows from $H\ge7\log2$. These checks use only the line condition of the height comparison. Empty profiles carry no mass and introduce no extra condition.

The changes of slope of $\min(ru,6/7,2-ru)$ occur at $a=80/63$ and $b=320/189$. Both are strictly inside $[1,2]$ with $a<b$. Integrating gives
\[
 \int_1^2\min(ru,6/7,2-ru)\frac{du}{u^2}-rS
  =2r-1+r\big(\log(24/(49r^2))-S\big)>\frac7{20}.
\]
Indeed $(6/7)(1/a-1/b)+2/b=2r$ and $ab/2=24/(49r^2)$. The fourth-power comparison reduces to
$3\cdot24^4\cdot40^8-4\cdot49^4\cdot27^8=10381283459178876>0$.
This lower comparison is valid even if the exact height from DG-02 moves the true breakpoints to the same point. No condition on the resulting breakpoints is needed.

The prescribed-metric conclusion of C4 follows immediately from these checks and its lower estimate on $W$. Its single-row frame is legitimate even in the singular case. The explicit matrix identity in the next paragraph describes the residual square exactly.

## DG-05. An explicit integral spanning configuration

Take the integral row $b=(A+2B,-2A-B)$. Direct multiplication gives
\[
 \|\lambda\|^2 G^{-1}=\lambda^{\mathsf t}\lambda+
                              \tfrac13 b^{\mathsf t}b .
\]
In particular $G^{-1}-\|\lambda\|^{-2}\lambda^{\mathsf t}\lambda$ is positive semidefinite of rank one. Instead of using an arbitrary frame, take four integral packet rows
\[
                     12\lambda,\quad b,\quad b,\quad b .
\]
Give the first packet the profiles of DG-03. Give each other packet two empty profiles of the same shares. The determinant of $\lambda,b$ is $-2(A^2+AB+B^2)$, so the list spans over $E$. Repetition off the active list is allowed. At each active slot use the leading restriction $\lambda$ with order two and a Bézout completion of order zero. The changed rows give a basis at each required level, with determinant product $12^{-2}$. The stability test is unchanged from DG-04. In the finite support set include all primes of $ABC$ and also $2,3$ to contain the different and determinant valuations.

In the formula for the dual norm of the graph, $\exp(-2B(q)/e)=1/16$ and all three empty packets have coefficient one. Hence the column metric is
\[
 \Xi=I_2+9\lambda^{\mathsf t}\lambda+3 b^{\mathsf t}b
    =I_2+L G^{-1},\qquad L=9\|\lambda\|^2 .
\]
Write $J=\det\Xi=L^2+2sL+1$ and $P=J/L^2\ge1$. The inverse is $(I_2+LG)/J$. Therefore
\[
 G_h=-\tfrac12\log J,\qquad
 S_v=w_p S'_p,\qquad
 S'_p=\tfrac12\log(e_p+Ls)-\tfrac14\log J ,
\]
where $e_p=\alpha_p\alpha_p^{\mathsf t}\in\{1,2\}$. These follow by using $\alpha_p$ first in an integral unimodular flag, for which the product of the two successive lengths is $J^{-1/2}$. These formulas involve only positive arguments, with no inversion of the singular residual form.

The integrated logarithm of the determinant product divided by $e$ is $-\log12$. After DG-03 and cancellation of $D_E$, the graph inequality now reads
\[
 \begin{split}
 \sum_p(D_p^0-w_p S)
 &\le K+2\log2+\tfrac14\log J-\log12+
                               \sum_p w_p(S'_p-S)\\
 &=K+\log\|\lambda\|+\tfrac14\log P+
                               \sum_p w_p(S'_p-S).
 \end{split}
\]
Here $\tfrac12\log L=\log3+\log\|\lambda\|$. The $2\log2$ on the first line is essential. No $\sqrt4$ cost is paid because the comparison in the graph metric is used before any conversion to a sum of packet norms.

In this problem $\|\lambda\|^2=s(C^2-AB)\ge3C^2/4$, hence $L>6C^2$. The inequalities $\log(1+t)\le t$ for $t\ge0$, $1<s<2$ give
\[
 \tfrac14\log P<2/L,\qquad
 S'_p-S=\tfrac12\log(1+e_p/(Ls))-\tfrac14\log P\le1/L.
\]
Since $\sum_p w_p=rW\le3H$ and $C\ge128$, the total extra charge is bounded above by
\[
                   \frac{3H+2}{L}<\frac{3C+2}{6C^2}<\frac1{100}.
\]
This uses $H=\log C<C$. At $C\ge128$, $300C+200<6C^2$ follows by division by $C$.

## DG-06. A stronger gap from distinct bases

A common prime of the three bases can be divided out in the usual minimum-$z$ counterexample. Then $x=y$ would force $x=y=1$, impossible since $z^n=2$ with $n\ge7$. Thus $x\le z-2$, $y\le z-1$. Put $a_0=1-1/z$, $v=a_0^n$. From $1-2/z\le a_0^2$ one gets $1\le v+v^2$, so $v>3/5$. Moreover $B/C\in[1/2,v]$. The function $t(1-t)$ decreases there, as is also immediate by factoring differences. Hence
\[
 \frac{AB}{C^{\,2-1/n}}
      = z(B/C)(1-B/C)\ \ge\ zv(1-v)
      = v\sum_{j=0}^{n-1}a_0^j \ \ge\ n v^{3/2}>3 .
\]
For the penultimate inequality, pair $j$ and $n-1-j$ in two copies of the sum. Each pair is at least $2\sqrt{a_0^{n-1}}\ge2\sqrt v$ by the square of a difference. The last strict inequality follows from $49(3/5)^3>9$. This is a uniform finite sum argument, also for even $n$. The notation $C^{2-1/n}$ here is exactly $C^2/z$. Therefore
\[
                          W>(20/7)H+\log 3 .
\]

## DG-07. Margin and limits of the simplification

Combining the strict gain of DG-04 with DG-05 and DG-06 would give
\[
 H+\tfrac7{20}\log3<\tfrac7{20}W
   < H+S+\log(4/3)+1/100 .
\]
This is impossible. Since $S=\frac14\log(4/3)$, the reverse inequality follows from
\[
                 3^{32}>4^{25}\exp(1/5).
\]
Bound the exponential by the geometric series $5/4$. The integer difference $4\cdot3^{32}-5\cdot4^{25}=1782581221194244$ is positive. This proof works with any upper bound $\log(4/3)$ for the full residual constant $K$, and requires no lower bound on the magnitude of the conjugate interaction.

All additional data in this realization are integer expressions in the two supplied coordinates. The auxiliary field, support, number of leaves, block ranks and number of rows are fixed. The Gram estimates are inequalities at that one finite choice of rows. In particular no height cost from a varying denominator or prime support is suppressed, and no limit in a new approximation parameter is needed. This reduces the conclusions required of the shared theorem. It does not remove the common arithmetic proof of the graph comparison, the local evaluation rules or the elementary descents for the smaller exponents. I found no obstruction at a boundary of the C4 packet. The alternate proof need not be substituted for the existing C4 text.
