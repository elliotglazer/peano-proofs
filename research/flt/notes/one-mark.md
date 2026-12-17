# One rational mark for equal powers

Working proposal, 17 December 2026. These are original working calculations for a second proof. Their input is a specialized inequality still to be proved in arithmetic. No part of this alternative is used in the [first draft](../history/c1/flt.tex).

Letters H and W refer to OpenAI's [Absolute spectral height inequalities on the projective line](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex) and [The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex), revision `d8a83e95f2784780115951f4e26343f0de305676`. H TeX SHA-256 `4d673ba425def965b955bb45a11b4313a7dc436b6a56e2169c65fb58eb5eb98e`, W TeX SHA-256 `a6ae72988f22b0873eb662d173e20f0e939a14cfc46873d2794f2cd01e0a2a9a`.

## Target calculation

Suppose $A=x^p,\ B=y^p,\ C=z^p,\ A+B=C,\ 0<A\le B$ is primitive with $p\ge7$. Put $h=\log C$. At every prime dividing $ABC$, select the flag spanned by $(0,1)$, $(1,0)$, $(1,-1)$ according as the prime divides $A,B,C$. These rows are primitive, and each pair is a unimodular basis. Use the single primitive mark $P=[A:B]$. Contact $c$ at $q$ is the log valuation $\operatorname{ord}_q(ABC)\log q$. In the indicated flag basis choose the complementary row so the local coefficient is $A/B$, $B/A$, $C/A$ respectively. If $q\nmid ABC$ the first or second flag works with contact zero. Writing the local coefficient as $q^m u$ with $u$ a rational $q$-unit, the first layer beyond evaluation has value at least $(m-1)\log q$ if $m>0$, since the lift of $u$ is integral. The derivation of the uniformizer contributes $m q^{m-1}u$. Thus the truncated second bound can be taken as $d=6c/7$, also at inactive places with zero weights.

Give the mark order two on $[1,2)$, zero elsewhere. In a fixed $q$-orbit at most one slot is marked, including $q=2$ on the half-open interval. The scalar overlap correction therefore vanishes. Use determinant-one real row metric with Gram matrix
\[
 \frac{2}{\sqrt3}
 \begin{pmatrix}1&1/2\\1/2&1\end{pmatrix}.
\]
The three flags have height $S=\tfrac12\log(2/\sqrt3)$, while the mark has height at most $h+S$ since $A^2+AB+B^2\le C^2$.

For $w=rc$, $r\in[2/3,7/10]$, H lines 1120–1253 give the local test integrand
\[
 I(u)=\min(urc,\,6c/7,\,2c-urc).
\]
Write $a=6/(7r)$, $b=8/(7r)$, the two changes of slope inside $[1,2]$. With $R=\int_1^2 du/u^2=1/2$, subtracting the target term and dividing by $R$ gives
\[
 2\left(\int_1^2 I(u)\frac{du}{u^2}-rcS\right)
 =c\left(4r-2+2r\left(\log \frac{24}{49r^2}-S\right)\right).
\]
The maximizing point has $r^2=24e^{-S}/49>(27/40)^2$. One may simply use $r=27/40$ since the parenthesized logarithmic difference is then positive by taking fourth powers. The normalized gain exceeds $7c/10$ for $c>0$.

The rough estimate $A=C-y^p\ge z^{p-1}$ and $B\ge C/2$ gives $\sum c\ge (20/7)h-\log 2$. The sum of all mark masses is one, while each flag has mass at most $rh$ and the total flag mass exceeds $2rh>1$. This proves stability. Even the weaker positive sign for the reflected kernel in H gives a contradiction, as computed independently in the accompanying arithmetic note. For a little additional room one can improve the lower bound. Put $t=(1-1/z)^p\ge B/C\ge 1/2$. The factorization of $z^p-(z-1)^p$ gives
\[
  A\ge p(z-1)^{p-1} \ge \tfrac12 p z^{p-1},\qquad
  \sum c\ge(3-1/p)h+\log(p/4).
\]
Here the second inequality for $A$ follows from $(1-1/z)^{p-1}\ge t$. No estimate of the size of a least putative solution is needed. This improvement permits replacing the normalized archimedean correction by zero, since $(7/10)\log(7/4)>2S$ by exponentiation to the twentieth power. It also gives $z>p$ since $t\ge1/2$ and $(1+1/(z-1))^p\ge1+p/(z-1)$ with strict inequality for $p>1$.

## What remains to justify

- H Theorem E is an unpublished source for a technique. Its numerical application alone is no PA proof. A derivation for a rational mark and an arbitrary finite list of rational target flags suffices here.
- W's first version is inadequate. Its lines 1256–1316 and 1396–1409 demand conjugate rows spanning the plane. Our single rational mark violates that condition. Its graph metric is also generally ill-conditioned on an unbalanced pair $A,B$.
- A scalar null profile for H §9 can use the carry $\lfloor u\rfloor-2\lfloor u/2\rfloor$ for $u\ge1$, suitably truncated. It covers $[1,2)$ at level one. Since every active interval has the same mark, the whole symmetric-power monomial flag can be fixed and the ordering at other frequencies forgotten wherever all orders agree. No shifted character, multiple-orbit gluing or independent conjugate selection seems necessary.
- The gain lower bound used here deteriorates at $p=5$ when $6/7$ is replaced by $4/5$. A separate descent in the fifth cyclotomic ring avoids asking the spectral inequality for that case.
- The companion route through the closed radical bound and Wiles's theorem is logically independent of these additional steps, provided the numerical inequality itself receives its arithmetic proof.
