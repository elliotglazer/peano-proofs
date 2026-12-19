# Rank three. Exceptional models and field changes

Use the [pinned source](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree) with `I/`, `II/` and `R/` denoting `PartOne/`, `PartTwo/` and `Chevalley/` there, omitting `.lean`. This checks the parameter changes in [T22](../T22.md) and [T23](../T23.md). The ordinary local subgroup calculations are retained.

## 1. Sections and small fields

At `I/N143/SectionListBound:34–59` one has a K-group $L$ of even rank at most three and an actual epimorphism $H\to M$ from $H\le L$ onto a quasisimple group. The properness checks at `I/N143/SectionListConsumers:18–34,105–137` precede use of the smaller simple sections. At a model test on $S=M/Z(M)$ with $N=|S|$, [T30 R3–R6](../T30.md) bounds the original admissible parameters by $p,f,q\le\max(9,N)$ and $n\le1+\max(4,2N)$. Retain the specified tag and section maps. Subgroup monotonicity by itself would only compare $H$ to $L$.

At `I/S12/FinalRemaining:1053–1064`, `I/S11/CatalogLeaves:46–60` one has $Y\le X$, two-local odd rank of $X$ at most three, and a model on $Y/Z(Y)$. There is no perfectness assumption on $Y$. For the four E types, `R/SteinbergBTEvenEModelFieldTwo:35–68` and `R/SteinbergBNHigherExceptionalSmallField:22–55,65–114,130–158` use four commuting rank-one groups, over the fixed field in the quadratic case. For odd $q>3$ one can use an odd prime dividing $q^2-1$, since $q-1,q+1$ cannot both be powers of two. Retain the central-cover argument there. These tests leave $q=2,3$. The separate triality restriction gives only $\ell=2$ or $3$.

For the remaining E tests put $S=Y/Z(Y)$ and $D=Y'$. Perfectness of $S$ by [T16 M1](../T16.md) gives $Y=DZ(Y)$, hence $D=D'$ and $Z(D)=D\cap Z(Y)$. Thus $D/Z(D)\simeq S$ by the original map, and $|D|\le |S|^{1+|S|^2}$ by H1–H2 there. Apply the fixed tests in `I/S11c/ETypeRankThree:15–60` to $D$ in itself, using `I/S11c/ETypeCover:30–79`, `I/S11c/TwistedE6FieldTwoCover:95–145` and `R/SteinbergBTTwistedE6FieldThreeCover:116–135`. The quadratic coefficient fields have orders four and nine. A witness in $N_D(U)$ for $1\ne U$ a 2-subgroup remains one in $N_X(U)$. This rules out all but split $E_6(2)$ without bounding $Y$ or $X$. At `I/N143/LieE6:16–65` the split input also requires $3\mid q-1$, impossible at two. The twisted input is already excluded by its tag.

## 2. The marked fixed groups

`I/S11d/FixedFacts:19–44` starts with $p\ge5$, exponent $pd$, $d>0$, two noninner actions killed by $p$, the local rank tests, the specified coset modulo inner automorphisms up to a power prime to $p$, and the reference fixed model at $d$. Keep nonlocalization, the $p$-element inclusion and the alternative for 2-elements separately. [T03 Twists §§1–3](../T03/Twists.md) supplies the following comparisons.

* In `I/S11d/FixedFactsE6Tw:23–76,108–131,180–208` let $F$ be squaring on the degree $2dp$ field. The fixed field of $F^{2d}$ has size $2^{2d}$. The initial twist uses $\sigma=F^{dp}$ and the normalized action $\epsilon=F^{d(p+1)}$. Since $\sigma\epsilon=F^d$, a fixed matrix is in the small **full** rational group. Its graph root subgroup is normal of 3-power index, enough for elements of 2-power or $p$-power order. The canonical derived-subgroup equality at 124–131 identifies the perfect residual.
* In `I/S11d/FixedFactsTri:19–118` the coefficient field has size $2^{3pd}$. The fixed field of $F^{3d}$ has size $2^{3d}$. The restriction of $F^{pd}$ is $F^{rd}$ with $r=1$ or $2$ according to $p\bmod3$. Since $rp\equiv1\bmod3$, the diagram power $r$ times $F^d$ has $p$-th power the original twist. Both orientations are necessary. Here full rational equality puts the conjugator inside the finite root group.
* In `I/S11d/FixedFactsRee:98–184`, `I/RF4/Descent:111–139` use $(2b+1)p=2a+1$. At $b=0$ the fixed group is the full $\,{}^2F_4(2)$ with perfect residual the Tits group. Odd-order elements survive in this residual, but inclusion of all 2-elements is replaced by the displayed exception. When additionally $p\ge5$ divides the small fixed order, `I/SEITZRF/Main:353–402` and `I/SEITZRF/Two:21–64` leave $p=5,13$ and $a=2,6$ respectively. This bound uses both conditions.

## 3. The prime three

At `II/Sec4/E27/ReeF4Two:16–29`, `II/Sec4/E27/ReeEightLeaf:25–74` the same Ree descent works with $p=3$. Then $b=0$ forces $a=1$, and the plane calculation uses the full fixed group before taking closure. For triality §2's inverse modulo three is unavailable. At `II/Sec4/E27/D4Shape:23–47,138–183` put $q=2^n$. On the degree $3n$ field, the elements killed by cubing in the field automorphism group are $1,\sigma,\sigma^2$ with $\sigma(c)=c^q$, even if $3\mid n$. Hence the noninner elementary group of order 27 meets the inner group in order nine. Retain the conjugacy test of `II/Sec4/E27/D4Main:17–45` and the $G_2(q)$ comparison at `II/Sec4/E27/D4TypeI:24–58` with $n\ge2$.

For the other case, two Lang applications underlie `II/Sec4/E27/D4StepALeavesAuxL1:26–67,69–109`.

1. For $F$ diagram times $q$-powering, solve $g^{-1}F(g)=N_\epsilon$ in the adjoint group by [T03 Lang §§1–2](../T03/Lang.md), with the indicated normalizer representative and $\epsilon=\pm1$ according to $q\bmod3$. See `II/Sec4/E27/D4StepALeavesAuxL1Data:43–64,89–110`. Retain the primitive cube root, the six-letter Weyl word and the resulting rational element $s$.
2. Suppose $\delta z\delta^{-1}=s$ geometrically with $F(z)=z,F(s)=s$. The centralizer of $z$ is conjugate to that of the torus element with exponent vector $(0,1,0,1)$ modulo three. By `II/Sec11/KS11Lie5ProofConjCent:83–112` this is generated by the torus and a fixed root subsystem, so has the product test of T03 Lang §1, also after conjugation. Since $\delta^{-1}F(\delta)\in C(z)$, solve $c^{-1}F(c)=\delta^{-1}F(\delta)$ there. Then $\delta c^{-1}$ is fixed. The full triality equality in T03 Twists §1 gives the required **finite** conjugator in `II/Sec11/KS11Lie6Proof:18–58`. In `II/Sec4/E27/D4StepALeavesAuxL1Alg:15–78` and `II/Sec4/E27/D4StepALeavesAuxL1AlgU:63–108,190–221` solve the remaining scalar equations of degrees $q-1,q+1$ in a common finite extension. After rescaling, the linear entries descend to the size-$q$ field for even $n$, and unitary entries to the size-$q^2$ field with bar $q$-powering for odd $n\ge3$.

## 4. Field sizes at completion

In `II/Sec4/E27/L3F:18–72` write $n=3m$. The linear case has even $m\ge4$, the unitary case odd $m\ge3$ with original coefficient degree $2n$ and bar $2^n$-powering. For `II/Sec21/CurtisTitsBridge:122–215` use its own $q=2^m$ with $m$ even positive. Then $3\mid q-1$. An actual $PSL_2(Q)$ vertex bounds $Q$ by its order via the injective map $t\mapsto[I+t e_{12}]$. Keep the common $PSU_4(q)$ edge, the specified torus and both asymmetric tests.

| Vertex fields in order | Noncentral action | Output on the central quotient |
| --- | --- | --- |
| $q,q,q^2$ | $E\cap K_1$ on $K_2$ | $P\Omega_8^-(q)$ with $b,c$ and $s^2+bs+c$ rootless over the base field |
| $q^2,q^2,q$ | $E\cap K_2$ on $K_1$ | $PSU_6(q)$ with first edge over $q^2$ |

The other two outputs are $PSL_4(q),PSp_6(q)$. For odd $m>1$ the call at `II/Sec21/PhanBridge:96–119` uses $3\mid q+1$ directly in the Phan system. [T24 Completion §§1–5](../T24/Completion.md) supplies the compatible comparisons. At `II/KFacts/KS21Mult:73–145` apply T16 H2 and M1 to the perfect covers. The unitary factors are $\gcd(6,2^m+1)=1$ for even $m$ and $\gcd(5,2^m+1)=1$ for odd $m$ in dimension five. The other generic factors and all exceptional factors here are trivial. No new multiplier or exceptional fixed-group hypothesis is needed.
