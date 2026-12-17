# A two-sided Gamma estimate for a character and its conjugate

**TG-X01.** This note supplements [the frozen paper](../../article/goldbach-isigma1.tex)
with TeX SHA-256 `10aa75dfe52fe24827e4082ed952fbd07fc75ed042d124e390c6c53d3cad8a43`.
Use the elementary real calculus, numerical envelopes and gamma identity
of `gr:calculus`, `gr:numbers` and `gr:critical`. All decimals below are
rational. The argument applies in the same weak calculus.

Let $z=1-2\pi i\tau\beta$, $r=|z|$, $\theta=|\arg z|$ and
$R=\lambda r$ with $\lambda=.65$. Thus $0\le\theta<\pi/2$,
$\cos\theta=1/r$. For each real $t$ we claim
$$
 \frac12\sum_{\epsilon=\pm1}
 \left|\Gamma(1/2+i\epsilon t)z^{-1/2-i\epsilon t}\right|
 \le .62\sqrt r\, P_R(t),\qquad P_R(t)=\frac{2R}{R^2+t^2}.
$$
Both terms on the left matter, including at $t=0$.
Set $x=|t|/r$, $v=\theta r x$, $a=r(\pi/2-\theta)$ and
$b=r(\pi/2+\theta)$. In particular $a\ge1$. Dividing the left
side by $\sqrt r\,P_R(t)$ gives exactly
$$
 H=\frac{\sqrt\pi}{2\lambda}(\lambda^2+x^2)
            \frac{\cosh v}{\sqrt{\cosh(\pi r x)}}.
$$

For $0\le x\le1/3$ use
$$
 \frac{\cosh(\pi r x)}{\cosh^2 v}
 =(1+\tanh^2 v)\cosh(2ax)+2\tanh v\sinh(2ax)
 \ge 1+2a^2x^2+4ax\tanh v .
$$
With $s=\min(\theta,.6)$, we have $v\ge sx$ and
$\tanh v\ge .98sx$, since $sx\le .2$ and
$u-u^3/3\le\tanh u\le u$ for $u\ge0$ by integrating
$1-\tanh^2 u$. For $\theta\ge .6$, $a\ge1$ gives
$2a^2+3.92as\ge4$. Otherwise $a\ge\pi/2-\theta$ gives
$$
  2a^2+3.92as\ge2(\pi/2-\theta)(\pi/2+.96\theta)
       \ge2(1.57-.6)(1.57+.576)>4.
$$
Consequently
$$
 H\le \frac{\sqrt\pi}{2\lambda}
         \frac{\lambda^2+x^2}{\sqrt{1+4x^2}}<.62,
$$
by evaluating at $x=1/3$. This expression is increasing as
$1-2\lambda^2>0$.

For the rest we first prove
$$
                 e^{-(5/4)(a-1)}+e^{-(5/4)(b-1)}\le1. \tag{1}
$$
Put $y=\pi/2-\theta$. If $y\ge1$, then $\theta<.571$ and
$$
 \frac54\theta^2\le\pi\cos\theta(1-\cos\theta),
$$
since $3.14(1-.571^2/2)(1/2-.571^2/24)>5/4$, by the
alternating cosine bounds. Using $\log\cosh u\le u^2/2$ by
integration, we get
$$
  e^{-5a/4}+e^{-5b/4}
   =2\exp\left(-\frac{5\pi}{8\cos\theta}\right)
          \cosh\left(\frac{5\theta}{4\cos\theta}\right)
   \le 2e^{-5\pi/8}\le e^{-5/4},
$$
where $5(\pi-2)/8>.7>\log 2$.

If $0<y\le1$, then $a=y/\sin y\ge1+y^2/6$ by
$(1+y^2/6)(1-y^2/6+y^4/120)\le1$. Since $b-a=(\pi/y-2)a$,
$$
 \left(e^{(5/4)(a-1)}-1\right)e^{(5/4)(b-a)}
 \ \ge\ \frac5{24}y^2\exp\left[\frac54(\pi/y-2)(1+y^2/6)\right]>1.
$$
Indeed the logarithmic derivative of the right side, multiplied
by $y^2$, is
$2y+(5/4)(-\pi+\pi y^2/6-2y^3/3)<0$. At $y=1$ the right
side exceeds $(5/24)e^{1.66}>1$ using the exponential through
degree four. This proves (1) also in this case.

The logarithm of $e^{-ax}+e^{-bx}$ is convex, since its second
derivative is $(a-b)^2e^{-(a+b)x}/(e^{-ax}+e^{-bx})^2$.
On $0\le x\le5/4$ its secant bound from (1) therefore gives
$$
             e^{-ax}+e^{-bx}\le 2e^{-1.55 x},
$$
using $1+(4/5)\log2>1.55$ from $\log2\ge2/3+2/81$.
For $x\ge5/4$ we have $e^{-ax}+e^{-bx}\le e^{-x}$ by (1)
and $a,b\ge1$.

Finally for $x\ge1/3$ the inequality $\cosh u\ge e^u/2$ gives
$$
 H\le\frac{\sqrt{\pi/2}}{2\lambda}
       (\lambda^2+x^2)(e^{-ax}+e^{-bx}).
$$
With the first envelope the right side is bounded by
$\sqrt{\pi/2}(\lambda^2+1/9)e^{-31/60}/\lambda <.62$,
since $1.55\lambda>1$ makes the product decreasing. With
the second envelope it suffices to evaluate $(\lambda^2+x^2)e^{-x}$
at zero and at $w=1+\sqrt{1-\lambda^2}$. The latter value
is $2we^{-w}\le 3.52e^{-1.75}$, since $1.75<w<1.76$.
Both values times $\sqrt{\pi/2}/(2\lambda)$ are below $.62$
by the positive exponential series through degree six.
This concludes the bound for all ordinates.
