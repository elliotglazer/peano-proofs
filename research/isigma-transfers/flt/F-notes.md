# Working calculations on Fermat's equation

These calculations continue the original [feasibility note](FEASIBILITY.md). The paper is [F.tex](F.tex). The linked proofs are [A, the radical inequality](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex), [E, the comparison theorem](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex) and [P, the two approaches to Fermat's equation](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex).

## F-N1. What one actually needs from a height theorem

Set the radical index equal to three. For $X^r+Y^r=Z^r$ the integer estimate requires only $2r>9$. Thus five is already on the good side. This removes the separate quintic descent of P and the comparison at one rational mark in its first proof. A weaker exponent of two on the radical would only imply $r>6$, and a reduction to an arbitrary prime divisor could leave $r=5$. Taking $N=3$ avoids that order issue. The cutoff in A becomes $K=2^{2^{2^{2^{1094}}}}$.

One could instead work externally with a model of $I\Sigma_1$ containing a failure of Fermat's equation. Reduce first to a coprime solution of prime exponent $r\ge5$. Its height must exceed every standard numeral by the ordinary theorem on that fixed standard interval. Thus a contradiction at nonstandard height would suffice. The explicit radical estimate has the advantage of supplying an intrinsically arithmetic intermediate assertion. Its two terms yield one closed finite box, in contrast to a mere bound on the number of exceptional scales. There is no inference from proofs of each individual numeral instance to a universal sentence. Even a proof in arithmetic of the existence of an unspecified bound could leave that bound above every numeral in the model.

## F-N2. Why the comparison in the ERH paper has the right demands

The identities to compare are A, Lemma 7.1 and E, Theorem 12.1. Take $F=\mathbb Q$, charge $\theta>0$ rational and places all of weight one. The archimedean term in both is based on the Euclidean norm of the whole list of entries. The geometric price stays fixed. One demands a lower inequality at one selected tensor and an upper inequality on every tensor over the rational numbers. The price on the residue field obtained at the end of E §12 has only a one-sided upper bound on a chosen lift. That inequality alone loses the lower bound for $W_*$.

Instead take a product of four arrays with good reduction at all primes in a finite menu, enlarging the place list by its denominator places. For $Y=\prod Z_i$ and $\theta=W'D'+2$, the sum of deficits at the menu primes is at most $\theta\sum_v\log^+F_v(Y)$. The sum over factors at each prime is the deficit of their product. The menu size can therefore be fixed by one strict rational approximation. The application constructs a polynomial certificate at **every** prime above its threshold, so choose enough primes by iterating factorial plus one. This avoids any induction collecting prime certificates for a general arithmetical family. Pick one prime and a local price there. Only then construct the certificate over its residue field. The unrestricted price on rational lifts is indispensable for the large powers in the integral copying argument.

## F-N3. A bound on accumulated errors in the four-site calculation

The initial prescription to assign error coefficients recursively to all expression nodes was too coarse. Some words used in an expansion have length increasing with $p$. There is a smaller list of nonzero outputs for which a change of lift is actually necessary.

Fix $\epsilon>0$. With the chosen charge, differences of lifts on a format with at most $p^{D'}$ entries have price at most $-2\log p$. Thus the canonical lift of a nonzero output costs at most one $\epsilon$ compared with **any** integral lift. Group an entire array expression before paying for that change. A product, a sum of products, or a composition of integral matrices may be calculated on arbitrary lifts, preserving all exact rational upper bounds until the final output is compared. For lower bounds on a full direct sum, use the lift made by forming the direct sum of the tensor products. This gives the following accounting. Here $m=m_*$ and the units are $\epsilon$.

| Expression | Cost | Explanation |
|---|---:|---|
| $U,W_*,X_m,X_{m-1}$ | 2 each | One deficit and one change of lift |
| Rectangle $\mathcal E$ | 1 | The same canonical lift at both collapsed placements, each compared with a lifted rank factorization, then average |
| Either error after restoring wires | 2 | One rectangle estimate and one change at the final output |
| $Y$ | 3 | One test of $X_m$ with two wires and one output |
| $Y-Y_*$ | $2m+1$ | On the diagonal use $2(m-1)+2$, off it use $2+2$, add one for the sum |
| $Y_*$ lower bound | $2m+1$ | Copy on the canonical support exactly, then lift the direct sum of $m$ copies of $U^{m-1}W_*$ with wires |
| $Y_*=Y-(Y-Y_*)$ | 1 | One final lift change |

A zero output is omitted in an upper bound. All exact copying powers are used at fixed $p$ in characteristic zero and consume no ambiguity. In the lower bound the common tag at the distinguished position occurs at three of the four sites before copying. After copying to the fourth, the direct-sum price uses full width $w$. The final comparison costs at most $(4m+3)\epsilon$. The cancelling baseline contains $s_A n\log b$ with $b$ depending on $p$, but it cancels as an exact real number before $\epsilon$ enters the strict gap. The required precision is fixed by this calculation before the prime menu.

## F-N4. Unbounded interpolation paths

The progression $L=r_0^j L_*$ has $r_0=1+1/(8s)$ and $L_*\ge 1$. Bernoulli gives $j\le 160s\lceil H\rceil$ as long as $L\le20H$. This crude integer bound serves for choosing all endpoints via strict comparison lists. For the height estimate one still uses the sharper $\sum L\le8sL_{\rm fin}$. Prepare the table of all $\sigma_L$ after determining endpoints, then the table of $\nu=\lfloor\sigma_Lq\rfloor$, and only after that the table of $m=\lceil L_0q/(\sigma_L\nu)\rceil$. The number of rounds is fixed. The number of rows of each table is arbitrary. All subsequent list alignments and assignments of permutations are integer calculations. Simultaneous answers to a finite list of open tests are enough, even when the arithmetic cannot uniformly supply an oracle for the signs of all real expressions.

For a corrected permutation edge the same offset pairing works before and after shifting, and its inverse on output gives an exact conjugate of the corrected block. Replacing either pairing by an unrelated optimal matching could lose the required congruence. The height uses maxima over labels at each place before summing, so the interpolation denominator $(m!)^{2\nu}$ must work for the entire aligned layer. The helper weights at infinity are bounded separately by $\ell^{b_{\rm sim}}$ and the maximum over helpers uses their common bound. These are the points at which an extra factor for the number of labels would spoil the calculation.

## F-N5. Witnesses for ideal identities

A first attempt to keep the last-slot descent quantitative fails. The step isolating a determinant in one fewer variable replaces a degree factor $a$ by $a(1+a)$, twice for each lost Witt slot. Even over a fixed standard $s$ the resulting constant is far beyond the height budget $L=2^{s^2}$. It can be paid as a lower bound on the last prime $p$. It cannot be used as an upper bound on the degree of the final binary form. Use the descent first to obtain

$$
1=\sum A_u u \quad\text{in }\mathbb F_p(t)(x_1,x_2)[Y],
$$

where $Y$ denotes the $m=2(s-1)$ positive slot variables and $u$ ranges over derivatives through weight $3(s-1)P$. A coefficient fraction carries two finite lists. At the step $G,\mathcal DG,\ldots,\mathcal D^rG$ one needs stability of the span at the first dependence even over this coefficient field. The operator $\mathcal D$ acts on a coefficient by ordinary differentiation in the preceding slot, so one appends the derivatives of the coefficients by the quotient rule. This yields the contradiction from $(\mathcal D^p)^iG=\partial_y^iG$, $0\le i\le r$. The nonzero determinant identity can therefore be expanded with cofactors. In the passage to smaller length, the truncated coefficient matrix from Witt addition has an explicit triangular inverse. Carry these identities up the recursion by Frobenius, composing derivatives and expanding products. Divide the final base identity by its nonzero left side over the fraction field.

The second elimination has a different requirement. After translating by $\sigma$ over the base-zero increments $\Theta$, put $g=(2A+1)P$. In the notation of §6, $\mathcal F_b$ is the list of terms of assigned weight at most $b$ in the symbols $\Theta_i,z\sigma u$, modulo $G_0,\ldots,G_m$. We need all differences recorded with multipliers of the $G_i$. The reduction-of-generators step has output index $n'$. To reduce a term of weight $\ge(n'+m)g$, group $n'$ full blocks and use the recorded linear combinations. The remaining terms each have strictly smaller weight. At fixed input weight build the list from the bottom up.

There is a convenient finite end to this operation. The displayed identity yields $z=\sum(\sigma A_u)z\sigma u$. Set

$$
b_0=(n'+m)g-1,\qquad b_1=g+\max_u\deg_\Theta(\sigma A_u)
$$

with weighted degree and zero coefficients ignored. Use the reduction tables **only through $b_0+b_1$**. They express $z$ times each element of the list through $b_0$ in that same list, with differences in the ideal exhibited by multipliers. Write the relations as $(zI-C)v=\sum G_i e_i$ for the list column $v$. Multiplying by the adjugate and selecting its component corresponding to one expresses the monic determinant in the ideal. Clearing denominators preserves a nonzero base leading coefficient. The size of $b_1$ does not enter the quantitative degree estimate. The latter is a count on the separate basis $\nu_i<g/w_i$ after dropping $G_0$.

One convenience in the power projection is to leave $\mathbb F_p(t)$ imperfect. The combinations generating $J'$ use coefficients there. Raising them to a $q'$th power still gives a combination of the $F_\alpha(x^{q'},Y^{q'})$, since the coefficients of the **original** derivatives are in $\mathbb F_p$. Project a nonempty residue class modulo $q'$ on both sides of the resulting identity. This restores those original derivatives without taking inverse Frobenius on the coefficient field.

## F-N6. The two base representatives and the order of choices

The contact calculation controls the degree of the low representative only if the formula for a label is separated from its height. The target chooses $w_v$ and digit lengths once. The helper reuses precisely these lengths, including a dedicated units digit for each entry. It need satisfy only the marked equations, the complementary Bézout equation and the row equations. Entries with equal target value can have unrelated lifts. Using a single digit variable for unrelated occurrences would obstruct the lift.

Put $t(U)=\theta_0^{kMP}$. For a homogeneous multiplier in the vanishing-derivative case write $T_\alpha=A_\alpha+t(U)C_\alpha$ by grouping powers of the **base** of $\theta$. The part of the degree outside this base is bounded by the energy on positive slots of $\theta$ and the separate digit costs $(2L+1)P$. Thus $\deg A_\alpha\le kMP+L^3P$. This is much smaller than the possible full degree of $T_\alpha$. The spare $kP$ in the contact gain pays this $L^3P$ even after multiplication by $f_\alpha$. The row part uses $w_{v_i}\le M-1/3$ and the spare $1/3-1/4$ pays the integer rounding. At the target a row pairing survives because the row determinant is a fixed nonzero integer chosen **before** reduction, whereas the binary form may depend on $p$.

In the last Taylor matrix the Witt jet has cutoff $\rho TP$ and the ordinary jet has cutoff $J_0=\lfloor\rho T\rfloor$. On their product, $U-Z'=\xi_0^P-u$ has at most $J_0$ surviving factors of either type. Hence $2J_0$ suffices for a combined expansion. Restrict only the target columns to $j_0=\lfloor J_0/2\rfloor$. For a helper shift, a missing ordinary Taylor row of order $J_0+1$ or larger acquires at least $s(J_0+1-j_0)$ powers of the helper prime, greater than $b_{\rm sim}$. Restricting the helper at the start would lose this margin.

The order in the complete argument is as follows.

1. Fix the putative exception, its height, the matrix dimensions, integer labels and all helper primes $\ell$. Construct the rational transitions. Collect their denominators, nonzero determinants and all rational polarization minors in the prime threshold, together with the last-slot threshold, target value and row determinant.
2. Construct the rational four-site arrays, including the two powers at $m,m-1$. Bound the formats, choose $\epsilon$ and the charge. Use a finite menu of large primes above this threshold for the single product demand.
3. At the resulting $p$, construct $F,B_{\rm el}$, then the polynomial matrix, its separated image, the packet sections and decoder. The residue ranks concern this same prime. All exact rational lifts are priced at its one chosen local price.

## F-N7. Integer checks on the index three specialization

The [PowerShell calculation](F/check.ps1) and [output](F/check.txt) use the common denominator $d(a,b)=5040b^7$ for the seventh Taylor polynomial of $\exp(a/b)$, with numerator $n(a,b)=\sum_{i=0}^7(7!/i!)a^ib^{7-i}$. For $(a,b)=(69,100)$ the upper remainder, after multiplication by $800d$, costs $2\cdot69^8$. For the other inequalities use the partial sums as lower bounds on exponentials. In particular if $c=1/6$ and $d'=47/25$, then $S_7(c)^{-1}+S_7(d')^{-1}<1$ gives $-\log(1-e^{-c})<d'$. The strict variant $0.173 S_7(7/4)>1$ fails and is a useful negative control.

At $s=4096$, $\tau=600s^2$, write $t=\tau P$ for the weighted count. Replace $6/t$ by its upper bound $6/\tau$. The gap in the normalized count, multiplied by $10^5\tau$, is bounded below by

$$
10^5\tau[2.68-1.75-0.5+0.56-4/\tau-3(0.174)(1.88+6/\tau)]=864\tau-713200.
$$

For the harmonic bound use $75(s-1)-74s>0$. For the derivative loss use $47\tau-3000(3s)(3s+1)>0$. The further lower bound needed in the mark estimate is

$$
3000s[(12\cdot0.69+1.75)/3-72/s-0.047-2.71]>0 .
$$

The two remaining integer checks are $s^2-(2s+1)(3+5\cdot12)>0$ and $\log_2 R+\log_2 B+6=1094$. The calculation verifies these individual arithmetic steps. It does not build an array or enumerate the closed box.

## Continuing the work

The most useful separate check would follow E, §§6–12 through its uniform finite diagrams, then compare the resulting price directly with §§2 and 5 here. The largest new burden for machine formalization would be to represent all the polynomial eliminations with their actual coefficient witnesses. Reducing the height cutoff or finding a proof whose numerical derivation can be printed would require further mathematics. The material here addresses existence of one derivation at the stated cutoff.
