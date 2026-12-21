# Proposed changes to rank-equality v12

Line references use the frozen v12 source (`rank-equality.tex`, v12). No change to the earlier files is necessary to read the supplement (`teams/11/landing-audit-proof.tex`). The first change fixes the scope of an imported hypothesis. The other changes spell out positive margins or give alternative proofs.

## Which point labels are required

At 3788–3790 replace the sentence beginning “Include the old point rows” by the following.

> Include all algebraic labels of the divisor list $\mathcal D$ for the field tests, section powers, isolators and generic packet equations, together with the two propagation labels. For the ordinary point rows take the entire rational sublist $\mathcal R=\mathcal D\cap E(\mathbb Q)$, with the separate repetitions of each row and the ordinary height and translation actions of XIV, Propositions 201.2 and 201.4 and Lemma 201.5. This is the point request of LW, Proposition 7.1.

In the same sense, use “ordinary rows for the full rational sublist of the proposed candidates” at 2911 and “all the rational candidates” at 5190. At 5291–5292 specify “ordinary point rows for the rational candidates”. At 23109–23111 use “the ordinary point block on separated products for all rational candidates, and the algebraic test labels on the whole divisor list”. These changes agree with 7175–7177 and 8399–8408. Keep 8360–8362 as a simultaneous request for all the labels. The two requests are different. XIV 201.4 starts with a rational point, while LW 6.4 must use every root including the nonrational ones.

## Checking the early blank and the deep packet

After 3389 or after 6646 add the following sentence.

> Take the ambient coordinate box slightly larger than the entry bounds. On the chosen positive piece one may excise bands of total mass below one quarter of its mass along the continuity faces, choosing the inner endpoints at continuity cuts. The remaining piece gives a support pair strictly inside the two original cells and has positive representative rank at every fixed finite product request. Keep the original cells for the degree computation.

The proof and the passage through the five torsion evaluations, the signed link, and the actual mixed reading are in **b11la:inside** and the two following paragraphs. This insertion is optional since the estimate on closed cells suffices in v12.

After 4582, or immediately before 4597, add the following check.

> For deep proper depths use the single section of the paragraph preceding XIII, Proposition 182.8. At $O$ the multiplier is $1$ with its allowance. At $P=(\gamma,0)$ it is $(x-\gamma)^{aK/2}$. Multiplication at widths $M-u,M$ with $u=aK<M$ is injective and the image annihilates the $u$ jets. At the branch point the $u=2l$ leading orders are given by $(x-\gamma)^i,(x-\gamma)^iy$, $i<l$, of poles at most $u+1$. The larger split rows give surjectivity on the dual mixed diagrams, and at a shallow depth the two-equation comparison uses the smaller split columns. The full endpoint is the entire space by convention. In this application even $w_k-a>W-b_0>0$.

Use **b11la:deep** and **b11la:propagate** for details. R 61117 and 61250–61256 already use this one-section prescription. The full endpoint convention in XIV 199.25 is important.

## Optional finite readout

To leave all exact choices unchanged, append this alternative after 8409 or 23352.

> The numerical labels can also be read at finite precision on a common source table. On each axis test the estimated prefix rank at the first strike against $\alpha_0W$, with error at most $\alpha_0W/4$. At integer width $j$ use the first estimated fraction at least $3\kappa_j/2$ with error at most $\kappa_j/4$. Its true fraction exceeds $\kappa_j$ and earlier fractions are below $2\kappa_j$. At $2N$ the lower fraction $\theta=2\kappa_{2N}$ still passes. Minimizing $t_j-j/100$ therefore gives the same bounds for the chosen $m$ with $512$ replacing $256$ in the ratio estimate. Since $512/(\theta D_0)\le\omega/32$, the support argument is unchanged. Test the difference $|T_n\cap J_P(2e_n)|-|T_n|/2$ to error at most $\theta n/8$ on the full rational list. One sign is positive with a strict margin and all the others are negative with a strict margin.

The precise proof is **b11la:robust**. If the text uses this as the main choice, also replace the wording at 4652–4666, 5122–5133, 8364–8371, 8385–8391 and 23325–23336 to avoid implying that rounded ranks reproduce a particular tied index. A different passing word is legitimate. At fixed word the point is unique. No comparison ever moves $B$ or $T_n$ from prime to prime.

After 7654 one may insert **b11la:secant** and **b11la:finite** to justify the readout on near optimizers with one fixed common perturbation at any prescribed precision. Their application uses the old observations at 8160–8234. A literal unperturbed optimizer at each finite source need not represent the greatest limiting prefix.

## The number witness

After 5213 one may add the following.

> Equivalently search the rational part of the single divisor list, computed before the extra prime and width choices. By the rational root test, after removing initial zero powers of $x$, every nonzero reduced rational root of $F(1,x)$ has numerator and denominator bounded by the coefficient height of $F$. Include zero if present, both rational signs of the ordinate when distinct, and the point at infinity when degree drops. The height inequality excludes infinity, torsion and repeated abscissas on the successful tuple. Thus bounded search of this list by RA, Proposition 2.2 supplies the number code at the original successful precision.

See **b11la:point** for the independent finite quadratic check. This observation has no effect on the stronger uniform box in 5279–5330.
