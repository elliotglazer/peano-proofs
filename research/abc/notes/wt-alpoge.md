# From the two source arguments to a finite auxiliary polynomial

17 December 2026 UTC. This note supplements [the first route](wt-01-route.md) and records the mathematical alternatives considered before writing the auxiliary and jet sections. It distinguishes our arithmetic reconstructions from the statements in Levent Alpöge's development. For the rational theorem and its different downstream prime criterion see [the companion analysis](alpoge-criterion.md).

## WT-N04. The coefficient count

The source tree is fixed at [project 11, revision 91ea0fd](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod). In `AuxiliaryBinaryForms/DisjointUnion.lean` lines 7–42 the functions on a positive-slot exponent tuple $I=(I_j)_{1\le j\le m}$ are
\[
 W(I)=\sum p^j I_j,\qquad E(I)=\sum j p^j I_j,\qquad
 r=\exp(-1/(Tp^m)),\qquad Z=\sum_I r^{E(I)}.
\]
The list called `PlaceCarrier` records exactly one base exponent and two such tuples with total weight at most $Np^m$. The other base exponent is recovered by homogeneity. The weighted first-exclusion count in `SubmoduleCondition` uses the lower directional degree $D+i$. The second count in `ArithmeticCardConditionCarrier` corresponds to the tail $W(I)>D p^m+e(i p^m+h)$ for $e\ge2,h\ge0$. The input bound `ParWidthFactorialBoundTestData` is
\[
 q(D+i)+qm e^{-D/T}\left(-T\log(1-e^{-i/T})+T/i\right)
      \le N+(q-2)(T H_m-2),
\]
where $H_m$ denotes the harmonic sum. The terms can be traced by normalizing the two positive-slot weights by $Z^2$, computing the mean, and summing the geometric tail over $e,h$ with the first missing $e=1$ term paying for the cutoff in the first count. This is the structure of `TailENNReal.lean`, `LogLogPos.lean` and the assembly `Chart.lean` lines 35–72. The rational endpoint uses $q=3$, $r_{\rm marks}=600j$, $m=2^{4j-\lfloor j/11\rfloor-2}$, $t=40(m+1)^2$, $i=5t$, $D=10t(2\log_2 m+5)$, $N=2D+77t$, $T=20t/\log 2$ in the notation of `AbcOverRationals/TripleLogb.lean`. The auxiliary polynomial supports arithmetic action, a chart substitution, and then the substitution containing a Witt power times a new vector. The lower bound through differentiation is encoded in `PrimeCharPCondition_78` of `Chart.lean`. The characteristic restriction there is $p\nmid e$ to pass to the last power substitution.

The OpenAI abc manuscript at lines 1026–1188 counts variables and equations in a single fixed energy sublevel, uses both base exponents independently, and estimates fourth moments by integration over a simplex followed by a lattice estimate. The Vojta appendix at lines 7977–8002 specializes that count to three marks. Both approaches exploit the same point. The first coordinate after a Witt power has its total weight multiplied by $e$, the energy does not increase, and most of the new degree must be in the base. The coefficient positions can be imposed linearly before choosing the polynomial.

### Finite rational variant

Here is a way of retaining the homogeneous counting and the weighted comparison without any infinite product or limiting argument. Use $P=p^{s-1}$, $m=s-1$, $\epsilon=1/E$, $A=s^6$, $D_0=AP$, $d=2D_0$ and fix exactly weight $d$. Take
\[
 t=(1-\epsilon/4)D_0/H_m,\qquad r=t/(t+1),\qquad
 R>(2E+1)d+4t^2.
\]
Choose each positive exponent independently with tail probabilities $\Pr[I_j\ge h]=r^{j p^j h}$ for $1\le h\le R$, zero above $R$. With $q_j=r^{jp^j}$ and $u_j=q_j/(1-q_j)$, the binomial inequality gives
\[
      t/(jp^j)-1\le u_j\le t/(jp^j).
\]
The mean of $I_j$ is $u_j(1-q_j^R)$, and its second moment is bounded above by $2u_j^2+u_j$ by summing $(2h-1)q_j^h$. Thus
\[
 (1-\epsilon/4)D_0-3P\le\mu=\mathbb E W\le(1-\epsilon/4)D_0,
 \qquad \operatorname{Var}(W)\le6t^2 .
\]
Indeed $q_j^R\le t/(Rjp^j)$, $\sum p^j\le2P$, $\sum j^{-2}\le2$, and $t\ge P$.

Give each input monomial and output position the weight $r^{\rm energy}$. Multiplying all weighted counts by $(\prod_j(1-q_j))^2$ converts them into expectations, since no counted exponent reaches $R$. The input dimension counted this way is at least $2D_0+1-2\mu\ge\epsilon D_0/2$. For one coordinate system the forbidden first degrees below $(1-\epsilon/2)D_0$ cost at most $\mathbb E(b-W)_+$ with $b=\lceil(1-\epsilon/2)D_0\rceil$. For $\epsilon A\ge80$, $\mu-b\ge\epsilon D_0/5$, so this costs at most $6t^2/(4\epsilon D_0/5)$. Here use $4(\mu-b)(b-W)_+\le(W-\mu)^2$.

Next consider substitution by $G^e$, $1\le e\le2E$. Once the first-degree condition holds, a violating output base exponent $i$ lies in
\[
 e(1-\epsilon/2)D_0-W \ \le i <(e-1-2\epsilon e)D_0 .
\]
Here $W$ counts the positive degree of $G$. The other base exponent is uniquely determined by the two positive tuples, $i$ and $e$, since the scaled degree is fixed. The number of choices of $i$ is at most $(W-\mu-\epsilon e D_0)_+$, including rounding. Summing over $e$ costs at most $\mathbb E (W-\mu)^2/(2\epsilon D_0)$ by the elementary arithmetic progression bound. Thus $H_m\ge20/\epsilon$ more than suffices for all three systems. In this argument the equation weights are assigned to output positions, and all positions considered have finite exponent bounds imposed by the original homogeneous degree. As the substitution does not raise energy, a strict weighted inequality implies a strict inequality between counts through some common energy cutoff by summation by parts. Restrict the inputs to that cutoff and solve a finite homogeneous linear system. Using $G^e$ directly in this count replaces the chart formulation, and injectivity under a further $e$th power restores $G^eY$. This supplies an independent calculation for every step used.

## WT-N05. Derivative elimination

The important distinction is between finiteness of some eliminant and the bound on its degree. The OpenAI Vojta manuscript at lines 3394–3532 produces a determinant eliminating one last slot. The operation can change the degree factor $a$ into $a(1+a)$ twice at each length. Iterating the estimate is the reason for the double exponential $L$ in that appendix. A high prime depending on these factors is harmless, but using the same factors for the base degree would propagate through the digit and height scales.

In the Alpöge subtree `DerivativeIdealElimination/`, the theorem assembled at `Elim.lean` line 40 gives the homogeneous certificate interface defined in `FactorialCondition.lean`. At two input vectors its degree parameter is
\[
           (2(m+1)+2)N(2m)!(N+1)^{2m}.
\]
The general prime-support and irreducibility stages are visible in `FactorialConditionMonicCondition.lean` and `ArithmeticCondition.lean`. For the degree part the useful ingredients are the span reductions of `FiniteDimensionalIffFg.lean`, the weighted support and module filtration in `HnormHcomapEq.lean`, bounded monomial normal forms and coefficient control in `MvPolynomialPolynomial.lean`, and taking a homogeneous slice of an ideal power as in `VarArithmeticHouse.lean` and `Slice.lean`. In our notation the relevant trick is to put a positive-slot initial power in front of a generator, measure many low rows of a determinant in the derivative ideal, and divide that multiplicity out by Frobenius.

[WT-C01–05](wt-compression.md) records the resulting proof with all algebraic steps. We only use the OpenAI last-slot determinant to make the original derivative ideal a unit after localization. Two reductions of finite lists of generators and a coefficient determinant then suffice. The field of coefficients can be $\mathbb F_p(t)$, with one independent indeterminate to provide large grids. An exponent slice commutes with multiplication by $G(x^q,Y^q)$ after replacing that multiplier by $G(x,Y)$. Therefore no coefficient roots over $\mathbb F_p(t)$ are needed. The resulting bound for $A=s^6$ is $2^{s^2}$, with derivative cutoff $3sP$. Neither the Lean result nor an abstract existence principle for prime ideals enters the proof.


## WT-N06. Recovering a target after elimination

The later steps in the two approaches differ. In `AbcOverRationals/EncodingVar.lean` lines 14–40 the first stage has the three factorization relations and multiplicity $eD-4(m+1)^2(e+1)$ for a place indexed by $e$, whose power in the factorization is $e+1$. At stage two use $X_2$ and $X_1+X_2$ at multiplicity $3\kappa+2$. The elementary binary identity used in `ExplicitBoundsAssembly/HkLeSelfPow.lean` is `isHomogeneousEqPow_2` and `_3` in `AllDegreesAbcConstants/MvPolynomial.lean` lines 99–145. In ordinary homogeneous coordinates, let $h\ne0$ have degree $\delta\le\kappa$. For $G'=2\kappa+1$, $G=3\kappa+2$ one has
\[
 (X_2(X_1+X_2))^{G'}\in(h,X_2^G)
                  \cap(h,(X_1+X_2)^G).
\]
To see this for $Y=X_2$ factor $h=Y^a h_0$ with $h_0$ nonzero on $Y=0$. Divide the desired left side by $Y^a$, dehomogenize at $X_1=1$ and invert $h_0(1,Y)$ modulo $Y^{G-a}$. A representative of degree $<G-a$ fits in $2G'-\delta$ since $\delta+G\le2G'$. Homogenize again. For the second factor change coordinates by $(X_1,X_2)\mapsto(-X_1,X_1+X_2)$. At a target with $a\le b$ the resulting value is a nonzero power of $bc$ outside primes dividing $bc$. This gives separate contacts modulo the old null space. To conclude from these two stages one would require the separate prime-vanishing criterion discussed in the companion note.

Our use of the OpenAI obstruction instead requires one multiple of the product of the divisors. The original short-row argument [WT-N02](wt-01-route.md) allowed a general base equation. We now have a homogeneous equation of degree $d\le L$. Multiply it by the $(L-d)$th power of the second variable. Homogeneous coefficient extraction in the derivative identity gives multiplier bounds $dP$ before padding and $LP$ afterwards. Let $a\le b$, $\gcd(a,b)=1$, $H=\log(a+b)$, and $t\ge e^{L^2 H}$. Set
\[
    A=(a^j b^{L-j})_{0\le j\le L},\qquad
    D(v)_j=bv_j-av_{j-1}\quad(1\le j\le L).
\]
Then $D$ is onto over the integers since the extreme square minors have coprime determinants $b^L,(-a)^L$. For each $j$ choose $w$ with $Dw=e_j$ and form $v=tw+uA$ with $0\le v_0<b^L$. The recursion from $Dv=t e_j$ gives $|v_k|\le b^L+t/b$ for every $k$. Take also $A$ itself. These $L+1$ rows are independent by applying $D$ to a dependence. They satisfy $|v_k|\le t e^{-H/2}$ at the contemplated height and retain the form $v=uA+t w'$ with $0\le u<t$ after reduction of $u$. This avoids excluding nonhomogeneous equations and choosing a scalar. The modulus remains a pure power of the digit base, which simplifies the degree split precisely where the contact cannot afford extra degree.

### Alternatives not used

One can also try one geometric row $v_j=i^j$ for each modulus $t_i=bi-a$ with $2\le i\le L+2$. Since $b$ is invertible modulo $t_i$, $v_j\equiv b^{-L}a^j b^{L-j}\pmod{t_i}$ with the inverse taken modulo $t_i$. Any nonzero homogeneous degree-$L$ form is detected by at least one of these rows over sufficiently large residue fields. The obstacle to a much smaller height budget is the high-degree representative in the jet argument. The derivative multipliers can still have degree $LP$ and energy of order $sLP$. Shrinking the modulus alone does not control the ratio of certificate degree to jet order.

We also tested duplicating the two Witt vectors $n$ times, imposing total directional degrees and hoping for an inverse square root of $n$ improvement in concentration at length two. Writing the copies as $U_i A,U_i B$ permits the top positive-slot part to survive if one has first removed all base degree. Indeed the tuple
\[
   (U_{i,0}^p A_1+A_0^p U_{i,1},\,U_{i,0}^p B_1+B_0^p U_{i,1})_i
\]
specializes to $(U_{i,1},U_{i,0}^p)_i$ at $A_0=B_1=1$, $A_1=B_0=0$. But a putative concentration near positive-slot fraction $1-\eta$ ignores the completions in $2n$ base variables. At total positive degree $j$ and fixed total weighted degree $d$ the number of length-two terms is
\[
        \binom{j/p+2n-1}{2n-1}\binom{d-j+2n-1}{2n-1}
        \qquad(p\mid j).
\]
The factor from the bases favors a split near one half when $d/p$ is large. Lower positive degrees are present among the output equations because of Witt carries. The proposed shortcut therefore does not provide the required dimension saving. We keep the two-vector harmonic argument.

## Source inventory for this note

The repository path and revision above specify all files. The following SHA-256 values identify the principal declarations and arguments consulted. Extensions are `.lean`. These are reading references only.

| Relative file | SHA-256 |
| --- | --- |
| AuxiliaryBinaryForms/DisjointUnion | `d76ac5e6151066c96ad5ebb3b805d2633cc661436070e681f26fb09c9050de02` |
| AuxiliaryBinaryForms/Chart | `1554caa6b1b3e3a2c3cc5918aebe8ee0bfe0d08fbc69fec5030019735dac6065` |
| AuxiliaryBinaryForms/LogLogPos | `2ce2b830a32e8c8e410430b0f17167afb5307686dbed93e17f7cfcd3f0e119f0` |
| AuxiliaryBinaryForms/TailENNReal | `5ff849416ac70b391eee1e7f94a9e442a1d1574ee01c566c079f44153925869d` |
| AbcOverRationals/EncodingVar | `6019a303dccb9dfa1d142a1518c3a30a4302859095a245548dcce1ba5bd8a521` |
| AbcOverRationals/TripleLogb | `9d74c6fdc6f040b675542a986f388a1707da3ab6fe4d6526790efaa280860d75` |
| AllDegreesAbcConstants/MvPolynomial | `b220e813959ea0bcf4027ef2f9bb374ac2d6e925a8098ed3b50b9af4daeca286` |
| ExplicitBoundsAssembly/HkLeSelfPow | `06a4a34a78c2d9df7c034f89fea7a1c981ec6ebcd3d5992ebfc76b64db319ed9` |
| ExplicitBoundsAssembly/SizeValue | `139eb1f0003a300b88dbcd1651a031a39b1c4cf10d25b393dcb70d181ac1c445` |
| DerivativeIdealElimination/ArithmeticCondition | `afab3a638af68960d815e8a10d23497fb4dbdd02084da3596e890766cac1435a` |
| DerivativeIdealElimination/Elim | `0d3fea0af0ee1e981e6260027b03931dc932669a9ccf8074b61b414ff92a3969` |
| DerivativeIdealElimination/FactorialCondition | `77a4a32abf83df1af575213f69bcc39ee90d9c986770cb0286a0965a7d59f1fe` |
| DerivativeIdealElimination/FactorialConditionMonicCondition | `a2caa6bc64b82504dd50217e5498bbd083617a0fe0560ce95a5c70ea8da9bb1d` |
| DerivativeIdealElimination/FiniteDimensionalIffFg | `6180268b1816c09aadc4bbb76dc7add97c1b6edd0754e747aec3b0a8fb55e2e1` |
| DerivativeIdealElimination/HnormHcomapEq | `518a9bf27ee83aebe7e3511efd40dcb8d6c0caede4d47bfbfe63b1c4f376bd43` |
| DerivativeIdealElimination/MvPolynomialPolynomial | `e34abfa58c77ce07f75b62063c3cb68eb23881db9b349c946319db6da44e8ae7` |
| DerivativeIdealElimination/VarArithmeticHouse | `dd3121ce6b7ae5209e8ac9961bedc97e7b1522bc4162b8ffd8c6a26e7055638d` |
| DerivativeIdealElimination/Slice | `ab9b8d546b98b59acf076c528d34f2d8976a8175c4799a36211d873f67192985` |


### WT-F01. Scope of the cutoff inequality

Correction after review, 17 December 2026 UTC. In the version with SHA-256 `9d3014965dc57d21a2a9a6e9b88f773d9358049786aa7eae52458f92f5146115`, preserved as [the first comparison](../drafts/wt-alpoge-01.md), the display argument following the normalized input count attributed $\mu-b\ge\epsilon D_0/5$ just to $\epsilon D_0\ge80$. The loss in the mean is up to $3P$ and the rounding costs at most one. Thus the sufficient hypothesis is $\epsilon A\ge80$, giving $3P+1\le4P\le\epsilon D_0/20$. The chosen $A=s^6$ satisfies this since $E\le s$. The manuscript uses this stronger hypothesis. Both the second exclusion bound and the final dimension comparison are unchanged.

