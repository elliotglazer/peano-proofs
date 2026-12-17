# Square-coefficient cubic recurrence: a finite PA control

2026-12-16. This is a conditional arithmetic reduction, not a new coefficient-uniform recurrence theorem or a machine-checked PA proof. Source: [Bychawski–Głowacki–Spyrydonov, arXiv:2610.12032v1, §§6–8](https://arxiv.org/html/2610.12032v1).

## Integer-only extraction

Fix rational 0 < δ ≤ 1 and integer q ≥ 1. In Lemma 7.4 take an integer C at least its absolute exponent, and an integer E ≥ 2 at least its density constant at δ (which also dominates it at all α ≥ δ). Use the following integer reformulation of the lemma for a pattern-free density-α subset of [n], with parameter r: either n ≤ E r^C, or there is a progression of length m and step d ≤ E r^C on which the density is ≥ α+1/E and n ≤ (E r^C m)^3. Pattern-free means no positive-t configuration x,x+t,x+2t,x+r²t³. From a progression a+d[m] the pullback is pattern-free with parameter rd: substituting step dt into the old pattern gives exactly d(rd)²t³ for the last displacement.

Define q_0^*=q and q_(i+1)^*=E(q_i^*)^(C+1) for 0 ≤ i < E. Set A_i=E(q_i^*)^C. Define B_E=1 backwards by B_i=(A_i B_(i+1))³. Then N=B_0+1 suffices. Indeed, if n_i>B_i and r_i≤q_i^*, n_i>A_i excludes the stopping branch, and n_i≤(A_i n_(i+1))³ gives n_(i+1)>B_(i+1). The coefficient update maintains r_(i+1)≤q_(i+1)^*. After E steps the density is ≥δ+1, impossible. This proof uses only integer comparisons, rational densities, finite progression pullback and bounded iteration. At fixed C,E, the bound is polynomial in q: the degree of B_0 is 3C times the sum of [3(C+1)]^i for i=0,…,E−1. No numeral for the input constants is supplied.

## Finite groups, positive parameter counts, and distinctness

For a finite abelian group G with density-δ set D and v∈G, average the words {j∈[N]: a+jv∈D} over a∈G. Each j contributes |D|, hence some word has density at least δ. The interval result gives x,x+tv,x+2tv,x+q²t³v in D for 1≤t≤H, where H is the largest nonnegative integer with q²H³≤N−1. The height is uniform in G and v, not in q. Coincidences are allowed in this group statement.

A stronger count than one occurrence follows without increasing the scale except by substituting density δ/2. Use H for δ/2 and let U be the set of all origins x in D of any configuration with 1≤t≤H. If |U|≤δ|G|/2 then D∖U still has density ≥δ/2, contradicting the recurrence conclusion for that set. Thus more than δ|G|/2 origins work, and the normalized mean over (x,t) is >δ/(2H). The same deletion proof works on the interval, with count normalized by N H and with the window chosen at δ/2.

To force t a multiple of s, apply the orbit argument with direction sv and square parameter sq, then write t=su; the cubic coefficient scales as (sq)²·s=q²s³. On the integer line with v≠0, s≥2 makes the four points distinct. In a finite group they are also distinct if sv has order at least the window length N for the rescaled problem: the four integer indices in that window are distinct and cannot collide under the orbit map. These variants do not allow arbitrary vector shifts.

## PA boundary

The conditional extraction, averaging and deletion fit arithmetic induction on finite encodings. To obtain this quantitative control inside PA by this route, the substantive input is the rational-data restriction of [Theorem 6.1](https://arxiv.org/html/2610.12032v1#S6), feeding the finite density increment in §7. The application only needs the real rational functions 1_A and 1_A−α1_[N]; the output progression sum inequality is then rational after clearing denominators and replacing cube roots by integer comparisons. For the prerequisite 3-term progression thresholds in §7, the finite Roth existence statement suffices to pick bounds for each rational δ; the specific Raghavan rate is needed only to get the paper's density dependence. This is not an audit of the inverse theorem and its concatenation/degree-lowering inputs, nor a claim of a PA formalization. The argument gives no coefficient-independent height for arbitrary multidimensional families.
