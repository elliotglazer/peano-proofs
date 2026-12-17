# Integer probes from one triple

16 December 2026, Pacific time. Working mathematical note for the arithmetic side of the proof. The target here is an integer PA assertion. Write $\operatorname{tow}_{j+1}(x)=2^{\operatorname{tow}_j(x)}$ and $\operatorname{tow}_0(x)=x$. For integer $N\ge2$ put $D=\operatorname{tow}_6(10^{15}N)$. The proposed conclusion is
\[
 c^{N-1}\le\max\{D^{N-1},\operatorname{rad}(abc)^N\}
\]
for positive coprime $a,b$ and $c=a+b$. The benchmark $\operatorname{tow}_3(12n+90)$ at $N=n+2$ in the Alpöge development is a different, stronger quantitative assertion. The route below does not assume it.

## WT-N01. Sources and choice of argument

The following are sources of proof methods, all read as source text. Their proofs and any software certification are outside the assumptions of the mathematical argument. The PA background, including the representation of real numbers by tables of rational approximations, follows the methods developed in the Peano archive. Source revisions for the manuscript are recorded in the project inventory. Hashes here identify the working copies.

| Source | Portion | SHA-256 |
| --- | --- | --- |
| OpenAI, The abc conjecture, December 11 directory, main.tex | 703–1244 and 4906–5073 | `107a60261f60a2e39ff4b4d6e007b571ad4a49a0401e7a17bc237d619539a4a7` |
| OpenAI, Vojta's conjecture and strong Bombieri–Lang, December 11 directory, main.tex | 1259–1409, 2788–2954, 2958–4273 and 7888–8227 | `b507d86018d62f14a63517cbb3b10284c5fc2755fc0f7c8f7f6db2e27f47123a` |
| Peano v1.24.0, erh.tex | §2 | `546f1e86c112e5687145559323e3a6dc5e5b4f6db1f9a4b2a72e3d239e2441de` |
| Alpöge project 11 at 91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14, RationalAbcTheorem.lean | rational theorem root | `762c28a24b7c9c19835e10c998044c9aebe4fca2f9d2e2a57d49f8acd848bb11` |
| Same revision, statements/AbcInequalityRationals.lean | numerical statement | `3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af` |

Three routes emerge.

1. A separated-list obstruction bounds the count of exceptional dyadic intervals for $\log c$. In PA this suffices for $\forall n\exists K$. For any fixed bound on the number of occupied intervals, an unbounded exceptional set would give a longer list by least-witness number induction. This argument alone does not locate the last exception.
2. The Alpöge root gives the smaller constant through a uniform prime vanishing criterion, Witt null spaces, graded operators and further residue and Gaussian geometry inputs. The statement file is just the specification. No transition to PA follows from the proof assistant result alone.
3. Appendix A of the Vojta manuscript gives an explicit classical bound by constructing a single target and a helper at each of many simulation primes. This route retains the finite mask and tensor arithmetic. For the height side the two additional issues are constructing short rows for all possible base equations and proving the jet identities simultaneously at the helpers. It avoids the generic-point argument of the general Vojta theorem entirely. This is the chosen route.

## WT-N02. Order of the integer choices

Let $H=\log c$ and normalize $\log\max(1,|u|)$ by $H$. Every prime dividing the radical belongs to exactly one of $a,b,c$. Group by the marked form and by $e=\lfloor v/j\rfloor$, where $j=\max(1,\lfloor v/E\rfloor)$ and $E=1000N$. Write $g$ for the product of the $j$th powers in a group. Then $g^e$ divides the mark, and $j(e-1)$ misses $v-1$ by at most $2v/E$. The three-mark gain thus survives rounding and scaling by a small common positive integer $\mu$.

The desired certificate prime $p$ comes last. Choose the Witt length and auxiliary degree factor first. The derivative ideal identity yields a bound $L$ for the base equation independently of $p$. This allows all target rows to be fixed before $p$ is even known. Use $l=\binom{L+2}2$ monomials of degree $\le L$, $c'=L^{-10},M=L^2$, $\theta=\lceil e^{H/K}\rceil$, $t=\theta^{KM}$. For $x=\mu(a,b)$ let $a'=(x^\beta)_\beta$. Select $\mu\le e^{H/E}$ avoiding every nonzero integer equation on the monomial tuple with coefficients of size at most $e^{4c'H}$. A nonzero homogeneous part cannot vanish on the line by the rational root test, since the larger of $a,b$ exceeds $e^{4c'H}$. The union bound is $L(3e^{4c'H})^l$. The same absence holds modulo $t$ by magnitude.

### Short rows by a finite average

Here is an elementary substitute for the successive-minimum argument. Put $D'=\lfloor e^{4c'H}\rfloor$ and
\[
 F(y)=D'^{-1}\left|\sum_{j=0}^{D'-1}e^{2\pi i j y}\right|^2.
\]
For every real tuple $h$, averaging $\prod_i F(u a'_i/t-h_i)$ over $0\le u<t$ gives exactly one. This follows by expanding the finite product, using the finite geometric sum and excluding every nonzero low frequency on $a'$. Deleting any one factor leaves average one for the same reason. At circular distance at least $\delta'=e^{-3c'H/2}/(4l)$ from zero the geometric sum gives $F\le1/(4D'(\delta')^2)$, by $|\sin\pi y|\ge2\|y\|_{\mathbb R/\mathbb Z}$. The total weighted mass where at least one coordinate misses its interval is at most $l/(4D'(\delta')^2)<1$, since $8l^3e^{-c'H}<1$ at our scale.

For each row index $i$ center the box at $(2l+1)\delta'$ in coordinate $i$ and zero elsewhere. An admissible $u$ provides a row $v_\beta=u x^\beta+t w'_\beta$ with absolute entries at most $t e^{-3c'H/2}$, hence weight at most $M-c'$. The diagonal entry exceeds $2l\delta't$ while the other absolute entries are $<\delta't$. The maximum component of any putative kernel vector gives a contradiction. This proves the required simultaneous independence by a finite trigonometric identity and one union bound. In PA all frequencies, indices, and interval tests are in one table, and one can choose rational centers and radii with strict slack if desired. The rows themselves can be sought by the exact rank and size tests after existence is proved.

### The degree discrepancy

Be careful to carry the discrepancy on jets when every derivative fails at the target. With $d=\prod g^{b_\nu}$, $m_0=td$, $U=Z_0^P$ and $P=p^{s-1}$, combine the divisibilities for each derivative via the Bézout equation at $U$, obtaining $f_\alpha\equiv d(U)L_\alpha$. The short row pairs nontrivially modulo every sufficiently large $p$ with the coefficient vector of the base equation, giving $V,W$. One has
\[
 d(U)V(U)-m_0(U)W(U)\equiv\sum T_\alpha f_\alpha,
 \qquad T_\alpha=d(U)u(U)R_\alpha(x(Z)).
\]
Directly subtracting this sum from the low side could destroy its degree advantage. Sort by the exponent of $\theta_0$, splitting $T_\alpha=A_\alpha+t(U)C_\alpha$ at $KMP$. Degree of $A_\alpha$ above $KMP$ comes only from the other digit slots and the positive slots of $\theta$. Linearity in digits bounds the former and energy bounds the latter. Thus one may subtract only $\sum A_\alpha f_\alpha$ on the low side and add $\sum C_\alpha L_\alpha$ inside the high multiple of $m_0$. This leaves a nonzero target value when the derivatives there all vanish.

## WT-N03. Internal arithmetic and open optimizations

A finite list may have length larger than every standard number in a PA model. One can keep every coefficient over $\mathbb F_p$. To restore the omitted Witt factor $Y$ after a substitution $G^e$, use injectivity of $R\mapsto R^e$ on the polynomial coordinate algebra by triangularity, with diagonal coefficient $eR_0^{(e-1)p^i}$ in slot $i>0$. The condition $p>e$ is available. This avoids selecting any algebraic closure or roots. All determinants, coefficient combinations and truncated-jet inversions are number calculations. No generic point or set saturation is needed for these steps.

The harmonic concentration in the positive slots currently gives an exponential length $s$ in $N$. The recurrence $a\mapsto a(1+a)$ at each last-slot elimination gives a double exponential $L$ in $s$. These are distinct growth costs. Even a better elimination would leave the exponential digit threshold and a further height threshold imposed by the transport proof. The smaller Alpöge bound is consequently not a direct change of a single parameter in this route. The present goal is a rigorous bound with these costs fully accounted for.
