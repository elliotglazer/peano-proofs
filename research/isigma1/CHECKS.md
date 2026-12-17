# Proof inventory for the two manuscripts on $\Sigma_1$ induction

[Manuscripts](README.md) · [What remains to be reviewed](REVIEW.md) · [Origins](RESEARCH.md) · [Computations](COMPUTATIONS.md) · [Scope](PROJECT.md)

This inventory refers to the exact texts in [SHA256SUMS](SHA256SUMS). Each row identifies a proposed mathematical implication and where it is used. Page numbers refer to the accompanying PDFs. The links point to the corresponding source. All entries await review of the assembled proof. The [findings](#findings-and-changes) below describe the extent of the local checks.

## Common arguments

| ID | Location | Implication and use |
| --- | --- | --- |
| I-01 | [ERH §2](erh-isigma1.tex#L195), pp. 3–7, [Appendix A](erh-isigma1.tex#L16186) and [Appendix B](erh-isigma1.tex#L16388) | In $T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ allow set parameters. For first-order $\Pi^0_2$ conclusions use Proposition 2.1 to pass to $I\Sigma_1$. Proposition B.1 gives the passage to primitive recursive arithmetic. Both uses are external. |
| I-02 | [ERH Lemmas 2.2–2.5](erh-isigma1.tex#L195) | Simultaneous answers to bounded lists of existential tests, accuracy for finite families of cuts, and nonemptiness of a closed diagram via its finite levels. Used throughout both papers. |
| I-03 | [ERH §§6–7](erh-isigma1.tex#L4112), pp. 47–58 | Replace asymptotic comparison by finite derivations. Establish the closed metric conditions, including curvature, width and barycenters, used for simulation and geometric prices. |
| I-04 | [ERH §§8–10](erh-isigma1.tex#L5086), pp. 58–77 | Lemmas 8.1–8.4 and 9.1 give the finite error and square tests. The trace rule and elimination, Theorems 10.2 and 10.4, use the finite-list plane assertion I-05. |
| I-05 | [ERH §11](erh-isigma1.tex#L6800), pp. 77–102 | Theorem 11.1 supplies the finite-list assertion by compression, routing and the diagonal rank obstruction. Check the dependence on individual witnesses before combining I-04 and I-05. |
| I-06 | [ERH §12](erh-isigma1.tex#L8991), pp. 102–110 | Theorem 12.1 yields a common $H$, local prices for each demand and a residue comparison for integral lifts. Used by E-05 through E-09 and S-03. No assertion about the zeros of zeta functions is needed for this shared input. |

## Extended Riemann hypothesis

| ID | Location | Implication and use |
| --- | --- | --- |
| E-01 | [§1](erh-isigma1.tex#L54) and [§4.3](erh-isigma1.tex#L2005), pp. 1, 23–26 | Equation (1.1) uses the PA predicate on $w=(f,T,a,r,J,k,L,U,V)$. Proposition 4.3 relates acceptance to the existence of a strip zero off the line, allowing higher multiplicity. See F-01 and F-02. |
| E-02 | [§3](erh-isigma1.tex#L522) and [§4](erh-isigma1.tex#L1349), pp. 7–30 | Finite algebra, norms, representatives, cyclic reciprocity, continuation, zero tables and the finite explicit formula. Used for E-01, E-03 and E-04. |
| E-03 | [§§4.5–4.8](erh-isigma1.tex#L2608), pp. 30–43 | Propositions 4.7–4.9 compare the grid, the record and the two ideal-norm inequalities over PRA. Proposition 4.10 and Corollary 4.11 treat computation and the polynomial discriminant. These implications use I-01 and the analytic argument independently of E-05 through E-09. See F-03. |
| E-04 | [§5](erh-isigma1.tex#L3755), pp. 43–47 | Theorem 5.1 turns a zero in the normal closure into common bands with prime excess. The split prime and the later scales must be chosen in the indicated order. |
| E-05 | [§§13–17](erh-isigma1.tex#L9717), pp. 110–133 | The read, mask, probe and Frobenius estimates compare sectors at a common copy count. Lemmas 14.1–14.3 and Theorems 15.1, 16.1 and 17.1 feed the arithmetic estimate. See F-04. |
| E-06 | [§§18–20](erh-isigma1.tex#L11875), pp. 133–149 | Theorem 18.2, Lemma 19.1 and the three stages of Theorem 20.1 turn the local obstruction argument into an upper estimate for the normalized excess. |
| E-07 | [§§21–25](erh-isigma1.tex#L13354), pp. 149–172 | Reflection, the three digit choices, products, the tangent calculation and the ordered correction establish the required input for E-08. See F-05. |
| E-08 | [§26](erh-isigma1.tex#L15732), pp. 172–175 | Theorem 26.1 assembles the lower estimate with the low signal budget and the fixed pair $H,J$. Its tensor must meet every hypothesis of E-06. |
| E-09 | [§27](erh-isigma1.tex#L16046), pp. 175–176 | Apply E-04, E-06 and E-08 at the same scale. Compare the error estimates before choosing that scale. The proposed contradiction in $T$ gives Theorem 1.1 and, using E-03 and I-01, Corollary 27.1. |

## Primitive Recursive Schanuel

| ID | Location | Implication and use |
| --- | --- | --- |
| S-01 | [§§1–2.1](schanuel-isigma1.tex#L54), pp. 1–4 | Fix the numerical sentence $\mathcal S(c_0)$ with one selection and one common projection. Lemma 2.1 treats finite failure witnesses, Taylor error and the passage from stronger margins. |
| S-02 | [§2](schanuel-isigma1.tex#L195), pp. 3–10 | Lemmas 2.2–2.4, Corollary 2.5 and Proposition 2.7 isolate the numerical induction and use external saturation and simultaneous cuts for one step. The separated case requires S-07. |
| S-03 | [§§3–10](schanuel-isigma1.tex#L809), pp. 10–56 | I-06 gives the number field input. Check Theorems 4.2 and 5.6 at sampled embeddings, row volume bounds, Theorem 8.1 and the common selection of Theorem 10.5. |
| S-04 | [§§11–15](schanuel-isigma1.tex#L4689), pp. 56–110 | Theorems 12.2, 12.4, 13.5 and 14.1, Lemma 13.6 and Proposition 15.3 cover disk comparison, passage of signed energy, heat and registers through changes of precision. |
| S-05 | [§§16–18](schanuel-isigma1.tex#L9602), pp. 110–158 | Lemma 16.4 and Proposition 16.5 give the sweep estimate. Check its use at all requested bands, in the grid, coefficient transport and the measurements on flags. See F-06. |
| S-06 | [§§19–23](schanuel-isigma1.tex#L14475), pp. 158–196 | Word orders, path markings, transport on the punctured line and sampling on one circle give Proposition 23.1 for the prescribed measurements. |
| S-07 | [§24](schanuel-isigma1.tex#L17789), pp. 196–209 | Lemma 24.1 uses the product formula and S-06 to compare jet dimensions across embeddings. Trace the reversal from the auxiliary sheet to coordinates of the same input and the removal of the extra period. |
| S-08 | [§25](schanuel-isigma1.tex#L18897), pp. 209–216 | Theorem 1.1 proposes a single proof for some standard $c_0$. Corollaries 25.1–25.2 give the ordinary interpretation and a finite table with the PRA consequence. Proposition 25.3 changes the height for the integer-polynomial alternative. |
| S-09 | [§25, exact grid](schanuel-isigma1.tex#L19276), pp. 213–216 | For $M\ge100(H+a+2)$ take $R=M^{8(a+1)^2}$ and $p=R^{2a+5}$. Proposition 25.5 uses the mesh $2^{-p}$ at the original height. Corollary 25.6 uses two integer matrices of order at most $H^2$ for each coefficient presentation. See F-07. |
| S-10 | [§26](schanuel-isigma1.tex#L19655), pp. 217–224 | For $F_1(t)=2^t$ and $F_{s+1}(t)=F_s^{[t]}(1)$, Corollary 26.1 proposes $F_5(K_4(D+1))$ in the exponent for a standard $K_4$, where $D=2a+1$. The sharper drafts in the archive are separate. |
| S-11 | [§27](schanuel-isigma1.tex#L20275), pp. 224–230 | Proposition 27.1 uses $F_5(D^2)$ for $D+H\ge L$ with $L$ standard. Corollary 27.2 proposes a search for the least constant. Its termination uses S-08, S-09 and the tail argument. The particular value $F_2(6)$ has a separate condition, F-08. |

## Findings and changes

| ID | Observation | Disposition at this revision |
| --- | --- | --- |
| F-01 | A trace packed into the numerical record changes the decoding of arbitrary inputs. | [§4.3](erh-isigma1.tex#L2076) separates the primitive recursive test from its bounded accepting trace. Check the pointwise equivalence against the original coding. |
| F-02 | $a=1/3$, $r=1/6$ gives zero clearance even with a correctly typed record. | The [grid reduction](erh-isigma1.tex#L2759) now tests admissibility before the reciprocal and uses a default index on failure. [Derivation](checks/jfinal-interface.md). |
| F-03 | Reduction in the power basis can change the norm. The cubic $X^3-X^2-2X-8$ gives $8$ at $n=2$ instead of the unsaturated $4$. | The computation uses local enlargement. [Independent small examples](checks/msat-computation.md) include 13 incorrect unsaturated norms at cutoff two. |
| F-04 | Finiteness of pressure at one scale alone gives no bound at all larger scales. Naming all bounded pressures would have additional logical strength. | [§14](erh-isigma1.tex#L10072) uses lower cuts. [§17](erh-isigma1.tex#L11316) specifies the scale assumption. [Counterexamples and scope](checks/final-cross-pressure.md). |
| F-05 | Moving a restricted letter through the ordered product after deletion can change its coefficient. New copies can enlarge a quotient of label functions. | [§§25–26](erh-isigma1.tex#L14891) keep the cell maps fixed and transport positive derivations. The [finite controls](erh_clock.py) detect both an order error and a sign error. |
| F-06 | A rate for directional speeds at varying nodes would require justification. | [Lemma 16.4](schanuel-isigma1.tex#L11136) uses a secant at the diagonal point, cylinders in both orientations and a finite telescoping sum. Check the joint choice of the sampled tests. |
| F-07 | Strict failure at an embedding must be distinguished from equality. | The [trace test](schanuel_trace.py) and [rational controls](checks/qfinal-controls.py) distinguish all three signs. They do not enumerate the complete grid. |
| F-08 | Neither the exceptional cutoff nor the least constant has been evaluated. | The [height review](checks/lfinal-height.md) isolates the additional ordinary input needed for $F_2(6)$ and its stronger margins. This dependency remains open for independent review. |

The [remaining review](REVIEW.md) specifies how the local results enter the two arguments. None of the software runs is a premise in the proposed proofs.
