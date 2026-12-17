# The finite detector in the assembled Smith–Toda argument

[Review and disposition](integration.md) · [Smith–Toda source at this review](assemblies/308-first.txt) · [Released paper](../releases/v1.0.0/308.pdf) · [Proposed additions](assemblies/stfinal-detector.txt)

## Claim and scope

**FD-C1.** I checked the implication from the coefficient and finite-module comparisons to the next Hurewicz identity in (38)–(44) in 308.tex, SHA-256 starting dfa7071e6ce1, especially §§7–10 and Appendices D–E. I find this implication valid. It works for each fixed height $n>0$, at each $0\le a<n$, with single numerical choices on a tail of odd primes. A strict form of the induction can use $u^{(j)}=1$ for all $j$. The equality this gives is in the homology of the **first** layer. The proof and additional TeX are below.

This review uses the actual positive stable comparisons of §§2–4, the formal group calculation of §5, the unlocalized point comparison of §6, and the existence of the filtered module of §8.3 and Appendix E. I tested their interfaces and required quantifiers here. I do not certify the independent replacement, full algebra rectification, filtered module existence or arithmetic conservation proofs by this review. The conventional BP corollary and a machine derivation are outside FD-C1. I rechecked the arguments identified by ST26-A4–A12 against the manuscript. The finding about the supplement is FD-F1 below.

## Fixed-stage comparisons

**FD-A1 · (15)–(18), Appendix D.** The parity argument takes the colimit of germs. For fixed $b$ the orbit filtration of $E_{b+}\wedge T^r$ has sphere quotients in degrees $r(p-1)+j$ for $0\le j\le b-1$. The $\mathbb F_p^\times$-weight on the cyclic row in degree $j$ is $\pm\lceil j/2\rceil+r(p-1)/2$ modulo $p-1$. In the range of exactness $j<b-1$ only the even-$r$ bottom survives for $p$ sufficiently large depending on $b$. In that case subtract the point fiber. For either parity the target remainder at $b+4$ starts in relative degree $b+3$, whereas the source ends in relative degree $b-1$. The entire finite ordinary comparison is null by induction over its cells. Search for this one null first and then smash by the coefficient. The shift $r(p-1)$ cancels before comparing the dimensions. No common lower bound on the coefficient enters.

For $X=T^{2l}J$, put $d=2l(p-1)$ and $m=p-2$. The dual shift before $J$ is $-d-m$. The odd determinant twist kills every class in relative degrees $0,\ldots,m-1$ of $(DX)_{hG}$. In relative degree $m$ the two signs cancel. The covering degree from the underlying object is $p$ on this free rank-one integral localized group, before or after averaging the complement. The composite under (16b) has degree $p(p-1)$ up to a unit by summing the translates of a point of the connected sphere. Hence the pairing itself is a unit in degree zero. This uses cancellation in a free $\mathbb Z_{(p)}$-module, before reduction mod $p$. The displayed maps of Appendix D give one roof for duality over all the primes, so the conclusion for an arbitrary coefficient follows by tensoring the equivalence. In particular the odd twist in the fiber of $J_2^\vee\to J^\vee$ contributes zero in (20). The scalar norm at $J^\vee$ itself is $p(p-1)$, leaving $D/\varpi$ on the unit.

**FD-A2 · (19)–(20) and (37).** The path on the four-copy sphere restricts along $(v,o,o)$ to the first path with the last pair at the apex, on the same $EG$ parameter. With minus the oriented path, $dn_s=\iota(c)^s$. Moving this path past a homogeneous chain $x$ gives the sign $(-1)^{|x|}$ in the cone comparison. Thus restriction sends $n_2$ to $n_1\iota(c)$ in the indicated order. The simultaneous lifts through (7) differ under restriction by a cycle in the acyclic kernel, which gives the required path relative to $B$. The sign and relative condition are both needed. Restricting a class from $B$ itself uses its actual constant image.

At $J$ the only spherical sections required have rank zero. Over the translation quotient the cells have dimension at most $p-2$. The obstructions in positive stem $j-1$ and ambiguities in positive stem $j$ therefore vanish by (5). On one-cells the orientation gives the required degree agreement. The two embeddings of §7.3 use the same ordinary word and neutral color on the common $\delta$-action. The quotient by each $c_\alpha-1$ sends the comparison of degree-one sections to the identity. The ordinary constant term is identified by (18) using the scalar cone. At $w_0$ this is literally $\chi\mapsto v^{-1}e_0$ in the repeated model with $de_0=v\varpi$. Every further cone comparison extends the preceding bottom inclusion. No assertion about existence of a degree-one stable cohomotopy section over the four-copy sphere enters here.

**FD-A3 · (21)–(29).** The two fixed-weight representatives of a closed $X_j$ lift the same positive vertex $\chi_j$ at order two and at order zero. Their difference at order zero has a primitive in the kernel over the raw vertex. The map at that vertex on evaluation into $M_p$ can thus be prescribed on $F_1K^{\wedge(m_j+1)}$. The only Hurewicz equalities used for this and for $dh_j=b_j^u-X_j$ are those with $j\le a$ in the respective earlier cones. In particular the first-layer ordinary extension uses $f_j=e_j-h_j$, which has differential $X_j$.

The fixed-order comparison (23) cannot alone compute the moving weight $p\lambda+\delta$. For a generator of weight $\gamma$ the ordinary pairing uses weight $Fi-\gamma$ on the source and $p\lambda+\delta-\gamma$ on the target. The filtered free term at order $s$ uses residual order $-s$ at order zero. The comparison from order zero to $-s$ in §8.2 is at every residual weight at each prime of construction. The actual generating entries and homotopies of §8.3 extend to that weight by free adjunction. These are the uniform inputs needed for (29). The bound (28) subtracts $d(Fi)$ to give
\[
2p(\nu(\lambda)+m)+2\nu(\delta)-2m-E .
\]
The term $-2m$ is necessary. When $m>-\nu(\lambda)$ this tends to positive infinity in every fixed degree. A cutoff depending on this index and degree suffices for the cube computation.

**FD-A4 · (30)–(38).** In the model graded free over $\mathbb Q[t]$, the kernel of reduction is the shifted first layer, of square zero, even after the exterior extensions. A lift of the first-layer homotopy on the finite basis of $I_R$ leaves an action landing in that kernel. The next action there is null by the same first-layer homotopy. Hence deletion of two coordinates gives the image restriction and injectivity (33). In relative descent one must retain the old path on the base, which is precisely the role of the two-edge extension. The height remaining after all sphere and one auxiliary descent is at least six, since the cost is $2(2^n-1)+2(2^{a+1}+a)\le4\cdot2^n+2n-4$.

At $w_j$ the flat row $0$ is above the boundary $-1$. Its map to localization is injective in the universal cube. Thus the point identity (36) holds in that cube before evaluation. Evaluating it in the final cube of the enlarged algebra and applying (33) gives (38) in the two-step algebra. Here strict agreement on the old $R_a$ permits $e_j\mapsto e'_j$ for $j<a$. The images of $X_j$ for $j<a$ are boundaries and that of $X_a$ is $[g_a^M]$. All uses of the power are on actual coefficient algebras. There is no power on the sought finite cone, no assumption of $D$-linearity of the power, and no inversion of $t$ in the two-step algebra.

## The detector

**FD-A5 · Finite free comparison for (39)–(43).** Write $H=C_p$, $G=H\rtimes\mathbb F_p^\times$, $q=p-1$, $B_+=J$ or $J_4$. A finite word is $F_AU$ for finite $A,U$. One neutral pair ensures positive support. All nonbase simplices of $U\wedge B_+$ have trivial $H$-stabilizers. On representatives of their orbits the slots of $A$ can be transported too. This gives a finite free test.

For $(EG)_l=G^{l+1}$ label the vertices of $B$ equivariantly under $H$ by elements of $G$. The ordered labels of a simplex define a simplicial $H$-map $s:B\to EG$. Its graph is a section of $EG\times B\to B$. Replacing an initial segment of an $EG$-list by the entries of $s(y)$ contracts the other composite to the identity over $B$. This works with the same graph for every product over $B$. Thus restriction of a given program, including one with an $EG$ parameter, admits the finite computation and comparison required at any specified join stage. The finite test with positive local target has decidable simplex comparisons and enumerable witnesses of homotopy. The number of simplex orbits may grow with $p$.

**FD-F1 · Small repair in the lens supplement.** The last sentence in the proof with label prop:join in lens.tex, lines 662–664, uses the diagonal and fold to assert that transfer of restriction is the coherent scalar $q$. A biproduct calculation on forgetting the action establishes the underlying degree. The missing inference is supplied by §7.3 of the assembled 308.tex, and the proposition already assumes a restriction retraction. Use the endomorphism of the source through the coset product and wedge. Its underlying degree $q$ is a unit, so invert it on free resolutions by Appendix D. This proves injectivity of restriction. On restricting transfer, normality of $H$ gives the sum over the $q$ translates on the finite test. Those translates of a restricted class agree, so injectivity establishes the scalar assertion. For invariant classes the same argument gives a lift by transferring and inverting the endomorphism. This also shows why no unbounded sum of germ chains is required. I recommend the small correction in part 5 of the TeX file.

**FD-A6 · The same representative.** Put $A=V_{\mathbb C}-\mathbb C^q$. At $i=(\lambda,\delta,m)$ take one ordinary signed word $O_i$ of weight $Fi$. The exact correcting word is $W_iO_i^{-1}$ of rank zero, with twist $(d(\lambda)/2-m)A$. For an actual representation the normalized class is obtained from its finite associated bundle over $Y/H$. With a further inverse twist one filters $Y$ by free $H$-cells and untwists on each representative. Multiplication is a degree-one comparison on every relative quotient. Cell induction and the opposite twist therefore supply the inverse. On the whole finite word one can search jointly for a pair of inverse classes, their fiber values one, and invariance paths under all the multipliers. These data exist by the finite Thom calculation. For a prescribed orientation compare to its finite Thom representative. Use FD-A5 for the lift. In particular there is no need to multiply a germ chain by itself $p^j-1$ times to construct this class.

At $\tau$ the twist is $-A$. Evaluation against the zero section of $V_{\mathbb C}$ leaves $D_T\to D_T L\to A_p$ with the specified restriction $F_P\Delta_K$ followed by $\lambda_P$. This is (40), before further reduction. For $z$ of ordinary degree $2b$ the uncorrected power has shift $-b\rho_{\mathbb C}$. Correcting by $bA$ gives ordinary shift $-pb$. At $x_j$, $b=-m_j$, opposite to the shift $m_jA$ for $s_j$. For (41) choose one map $F_1K^{\wedge(m_j+1)}\to M_p$ for $x_j$ and use it on both sides. If the evaluation in FD-A3 represents $u^{(j)}x_j$, apply represented multiplicativity to split off $\mathcal P(u^{(j)})$ in (38). Multiplication and the ring maps give the identical array of $p$ labels in the empty corner. After a further ordinary suspension the comparison uses the full $F_P(K^{\wedge P})\to S$. Repeating one $K$ coordinate would give an Euler insertion. Only the full pair is used for (41). The finite inverse Thom operation of §5.2 was used to establish coefficient generation. No identification of that auxiliary operation with (41) is needed.

**FD-A7 · Transfers and coefficient extraction.** At a prime represent a finite collection of classes of degree $2b$ at one level $l>\max(0,b)$ by maps on $F_l(K^{\wedge(l-b)}\wedge X_+)$. Pinch one suspension square into as many oriented squares as there are summands. The projections are homotopic to the identity, after a common subdivision as needed. The $p$-fold smash distributes over assignments of labels to $P=\mathbb F_p$. On constant assignments the homotopy to the identity uses the same interval on all letters. Every nonconstant assignment has stabilizer meeting $H$ trivially, because any nonidentity translation generates the transitive subgroup $H$. The orbit summand restricts to free induction. This reasoning keeps the diagonal on the space $X$ separate from the suspension coordinates.

Smashing the middle term with any required factor preserves induction by the coset identification. In particular this holds for the $Y$ variable, twist corrections and the finite dual of $\mathbb CP^r_+$. After passing to that dual, extract a coefficient by postcomposing with the inverse of the finite free $M_p$-module comparison for the basis $1,Z,\ldots,Z^r$ and then the required projection. The comparison is an equivalence on all homotopy groups by the projective calculation. The action on the projective complex is trivial. Each restricted free induction is killed by the coaugmentation $S^0\to\widetilde E_1$ using $h\mapsto(h,h)$ in $G\times H$ and the cone path. Thus the entire error is killed at a single stage, even when $r=p^{a+1}$. The coefficient projections need only exist at this prime.

**FD-A8 · Lens calculation and the simultaneous search.** The weighted sphere of $Y$ has $2q$ nontrivial complex characters. Raising each coordinate to the positive inverse of its weight mod $p$ and normalizing gives a map to the scalar sphere of degree prime to $p$ preserving the faithful line. This is an $H$-comparison. The complement action on the line is computed by conjugating the character. No equivariant coordinate map for the entire complement is required. In the scalar Gysin calculation, the positive $x$-order layers $1,\ldots,2q-1$ are shifted $M_*/p$ by regularity of $p$. Their multiplier weights are $\pm i$. Only $i=q$ contributes invariants. The leading coefficient of $e_M(V_{\mathbb C})$ is $q!$, a local unit, so (42) gives a square-zero residue generated by $\epsilon$ with $p\epsilon=0$.

On the projective line choose the oriented identification making the line Euler class the suspended unit. Then the reduced diagonal on that class is exactly $F_P\Delta_K$ followed by the full evaluation. Reversing the zero-section calculation gives the coefficient $\epsilon$ before joining. It follows that $h(Z)=Z^p+\epsilon g(Z)$ with $g(0)=0$ and $[Z]g=1\bmod p$. Put $s=p^a$, $r=ps$. In $h^u$ only $Z^{pu}+u\epsilon g Z^{p(u-1)}$ remains. For $u>s$ the second term starts above $r$, for $u=s>1$ its coefficient is zero, and for $u=s=1$ the full multiplier is $1+\epsilon[Z^p]g$. Earlier terms reduce to the earlier power ideal modulo FD-A7 by (9). Every degree-$r$ nonlinear term of $[p](Z)^p+\epsilon g([p](Z))$ contains at least two coefficients of indices strictly below $r$. Both belong to $I_{a+1}$ by (9). The linear term is exactly $\epsilon x_{a+1}$.

The surviving terms of (43) can all be represented at fixed formal indices. Here $\delta_j=(0,w_j,0)$. The table lists the cohomological degree and exponent of $A$ in the correcting source.

| Term | Index | Degree | Exponent |
|---|---|---|---|
| $\Pi(x_a)$ | $s_a$ | $-p d_a$ | $m_a$ |
| $\epsilon$ | $\tau$ | $2q$ | $-1$ |
| $x_{a+1}$ | $i_a$ | $-d_{a+1}$ | $m_a+1$ |
| $x_j$ | $\delta_j$ | $-d_j$ | $0$ |
| $D_{jk}$ | $s_a-\delta_j-\delta_k$ | $-pd_a+d_j+d_k$ | $m_a$ |
| $H_j$ | $s_a-s_j$ | $-pd_a+pd_j$ | $m_a-m_j$ |

Every displayed product in (43) thus has the same total twist and ordinary degree. Enumerate the collected coefficients and a witness of the single restricted join null of their difference together. Interleaving on total trace length avoids hanging on any tuple with no null. Existence follows from the coefficient identity and FD-A7. Restriction is injective by FD-F1. The number of coefficients is bounded by $2+(a+1)^2+a$. The individual terms of the transfer sum, and the uncollected polynomials, do not occur as terms of a germ chain.

## The induction and its limits

**FD-A9 · (44).** Evenness of the already known quotient kills $H_1$ of the first $M$ layer, since all $d(Fi)$ are even. This gives the required injection on $H_0$ from the shifted first layer. In the second layer the old coefficients at $\delta_j$ map to zero under reduction by the common ordinary action. The product of any two such classes vanishes by the square-zero kernel. Earlier powers vanish by (38) and (41). Hence the remaining equation has the form $t(Ug_a^M-U'\theta_{i_a}(x_{a+1}))=0$. It determines the two classes up to units after reduction. In particular one cannot cancel $t$ on the entire two-step layer, as $t^2=0$.

Restriction of the ordinary class $x_{a+1}$ with twist $i_a$ proceeds from $J_4$ to $J_2$ and then to $J$. The degree-one spherical exchange of FD-A2 and the normalized Thom correction differ there by an ordinary class of point value one, equal to one by evaluation on $J$ before joining. Hence the result in the $M$-module is the bottom class of $x_{a+1}$ at $F(i_a)=w_{a+1}$. This last equality includes $a=n-1$ even though $w_n$ is outside $\Lambda$. The ordinary word resides in the $\Omega$ grading. The equality is a homology equality, so it supplies a primitive for (22) at the next stage. It need not prescribe a path between four-copy Thom orientations. A nontrivial loop of such comparisons, as discussed in carrierfour.tex, is immaterial here.

**FD-C2 · Optional normalization.** Set $u^{(0)}=1$. In the joint coefficient search of FD-A8 one may require $C'=1$ and point value one for $C$. Indeed $[Z]g=1\bmod p$ and $p\epsilon=0$. The multiplier $\alpha_s$ is a ratio of normalized Thom factors, and the extra factor for $a=0$ has point value one. Thus the stricter search still terminates. Every unit from (39)–(41) has point value one and therefore becomes one in the first layer by restriction to $J$. Equivalently such a unit on $Y$ is $1+\epsilon c$ by (42), so its nonconstant part is divisible by $t$ after twisting. If $u^{(j)}=1$ through $a$, the scalar in (38) is $\mathcal P(1)=1$ before inversion. After applying the injection (44) both unit factors in the reduced equation are one. Therefore $b_{a+1}$ maps to the bottom class of $x_{a+1}$ itself in $H_0 C_{a+1}^M$. Take $u^{(a+1)}=1$. This argument works inductively, including $a=0$. A normalized unit need not equal one on $Y$ before reduction. For example $1+\epsilon x_1$ differs from one by (42) and the unit indecomposable coefficient of $x_1$.

The weaker argument in 308.tex works independently of FD-C2. The first layer in index and degree zero is $D/\varpi$. A residue unit lifts by the nonzero representative in $1,\ldots,p-1$ on a tail certified by an inverse. Either way one comparison on the finite bottom sphere determines the whole $M_*$-linear action at that prime since the module is cyclic. Regularity then gives the next even quotient in every degree on that one tail. No maximum over all degree-dependent comparisons is taken.

## Reproduction

The [proposed TeX](assemblies/stfinal-detector.txt) has six independently labelled parts. Parts 1–4 make the finite comparisons explicit in 308.tex, part 5 repairs the short inference in lens.tex, and part 6 proves FD-C2 as an optional refinement. I made no manuscript or repository edits.

I reran scripts/check_lens.py with Python 3.14 and bytecode writing disabled. The totals were 9,000 bar cases per test, final seed 3386021124, 600 charts, 8,016 affine tests, 34 invariant windows, 46,387 coefficient tests and nine negative controls. I also ran the independent code below. It returned 19 constant assignments, 12,846 mixed assignments and 530 multiplier checks. The final period-two example shows the mixed-orbit argument would fail for a general composite number of letters. These controls only test the finite identities shown.

```python
from itertools import product
mixed = const = tagged = 0
for p in (3, 5, 7, 11, 13):
    q = p - 1
    for b in ((2, 3) if p <= 7 else (2,)):
        for word in product(range(b), repeat=p):
            aut = sum(all(word[i] == word[(d*i+c) % p] for i in range(p))
                      for d in range(1,p) for c in range(p))
            if len(set(word)) == 1:
                assert aut == p*q
                const += 1
            else:
                assert q % aut == 0
                mixed += 1
    for a in range(6):
        m = [p**j - 1 for j in range(a+2)]
        d = [2*x for x in m]
        def split(l, e, t):
            return -2*(p*l+e-q*t), l-t
        assert split(m[a],0,0) == (-p*d[a], m[a])
        assert split(m[a],0,-1) == (-d[a+1], m[a]+1)
        assert split(0,0,1) == (2*q,-1)
        for j in range(a+1):
            if j < a:
                assert split(m[a]-m[j],0,0) == (-p*d[a]+p*d[j], m[a]-m[j])
                tagged += 1
            for k in range(a+1):
                assert split(m[a],-m[j]-m[k],0) == (-p*d[a]+d[j]+d[k], m[a])
                tagged += 1
assert len({(0,1,0,1)[c:]+(0,1,0,1)[:c] for c in range(4)}) == 2
print(const, mixed, tagged)
```

## Additional scalar calculation

**FD-C3.** The separate insertions in [the scalar calculation](assemblies/stfinal-scalar.txt) prove
\[
 T=p-\epsilon x_1,\qquad
 \Pi_p(c)=c+\frac{c^p-c}{p}T
\]
for the transfer $T$ of the unit from the identity subgroup to $C_p$ and any $c\in\mathbb Z_{(p)}$. The division occurs in $\mathbb Z_{(p)}$. The kernel of the first join on the even lens ring is $(T)$. In particular $\Pi_p(p)=p^p+\epsilon x_1$ before joining. In the Moore detector, $p$ has nonzero image of square zero and equals $t\theta_{-\tau}(x_1)$ in index zero. Here $p$ in germs means the moving scalar $\varpi$.

Part A gives the direct transfer computation. Its only diagonal argument beyond FD-A7 is the projection formula on the pulled-back associated line, whose Euler class vanishes. Part B identifies the Moore two-step detector as the even program lens groups modulo that ideal in every fixed index, using the first-layer lemma of §10.3. It proves this on additive groups and requires no chosen globally multiplicative system of Thom orientations. Part C shows more precisely that one can carry any given unit factor unchanged into the next Hurewicz identity. It specializes to FD-C2 at the Moore normalization.

For a separate check I used the degree-zero subring generated by ordinary scalars and $\eta=\epsilon x_1$. Here $p\eta=\eta^2=0$ and the quotient by $T=p-\eta$ sends $a+r\eta$ to $a+pr\bmod p^2$. The code below checked the mixed-orbit formula, scalar multiplication, the joined value and the sign obstruction for 785 inputs. It tests the finite scalar arithmetic only.

```python
from fractions import Fraction as F
from math import comb, factorial
count = 0
for p in (3, 5, 7, 11, 13):
    def mod(u, k=1):
        return (u.numerator*pow(u.denominator,-1,p**k)) % (p**k)
    def power(c):
        quotient = (c**p-c)/p
        assert quotient.denominator % p
        return c**p, mod(-quotient)
    def multiply(v,w):
        a,r = v
        b,s = w
        return a*b, mod(a*s+b*r)
    def joined(v):
        a,r = v
        return mod(a+p*r,2)
    assert factorial(p-1) % p == p-1
    assert power(F(p)) == (F(p**p),1)
    assert joined(power(F(p))) == p and joined((F(p**p),-1)) != p
    assert joined((F(p),0)) != 0 and joined((F(p*p),0)) == 0
    for a in range(-p,p+1):
        b = F(a-1,p+1)
        for d in range(1,p+2):
            if d % p == 0:
                continue
            c = F(a,d)
            x,u = power(c)
            y,v = power(b)
            mixed = sum((comb(p,i)//p)*c**i*b**(p-i) for i in range(1,p))
            assert power(c+b) == (x+y+p*mixed,mod(u+v-mixed))
            assert power(c*b) == multiply(power(c),power(b))
            assert joined(power(c)) == mod(c,2)
            count += 1
print(count)
```

## Check against the assembled revision

I also compared the detector changes in 308.tex at d42cbdea35c6 and lens.tex at 56a9d2d76f6c. The transfer argument in the latter now includes the injectivity step of FD-F1. The former includes the finite graph comparison, whole correcting word, pinch and unit normalization. One clarification would improve the sentence ending “the normalization on the whole restricted source” in §7.3. Fiber degree one by itself need not imply multiplier invariance on $J_4$. On the full $H$ quotient the degree-zero unit $1+x u_2$ has point value one, where $u_2\in M_2$ is the polynomial generator of §5.3. Its first positive layer transforms by the nontrivial character of exponent $\pm1$. I would replace that sentence by “For $J$ this holds by uniqueness of the degree-one section. For $J_4$ it follows from naturality of the bundle Thom class and its inverse under all the multipliers.” Section 10.1 already requires the invariance paths explicitly.

A temporary assembly of d42cbdea35c6 with parts A and B of [the scalar calculation](assemblies/stfinal-scalar.txt) and C replacing the existing unit-factor subsection passed a Tectonic syntax and cross-reference check (116 pages, no overfull boxes reported). This was a cached XeTeX test with inputenc and unused or optional packages mathrsfs, microtype, graphicx, booktabs and tabularx omitted from the temporary preamble. The final assembly was typeset separately.
