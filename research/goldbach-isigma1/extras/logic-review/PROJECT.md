# Logic, records and the conductor at the smaller cutoff

**Scope on 17 December 2026.** This is a set of research articles and Protocol A tracked author checks on the arithmetic of the [fourth Goldbach manuscript](../../v4/goldbach-isigma1.tex) and the particular supplements identified below. [Reading guide](README.md). No prior version is replaced. Publication with the cumulative research collection is intended. The text here does not announce a tag, a change in visibility or an unconditional proof of numerical ERH.

## Problems and conventions

* **TG-LG01–04.** The analytic proof uses $\mathsf{WKL}_0$, with set parameters, and returns its first-order conclusions to $I\Sigma_1$ on the same natural number domain. See [the model proof](path.md). Every quantifier over numbers in this application includes nonstandard ones in a nonstandard model.
* **TG-LG05–11.** The [analytic choices](choices.md) test this use of number induction at variable precisions, conductor, degree and table lengths. In particular, the analytic reduction uses no proposed theorem of R, no infinite simultaneous tuple of zeros and no preservation of $\mathsf B\Sigma^0_2$ in the model argument.
* **TG-LG12–15.** The [additional article](bound.tex) gives a primitive recursive witness bound by a new application of a cut argument. Let $\mathrm{Good}(n)$ mean that if $n>5$ is odd, then $n$ is a sum of three primes. Let $R(n)$ count ordered such triples with repetitions and $l(n)$ be the least $i$ with $2^i\ge n$. First take $C(n)$ to be the conjunction of $\mathrm{Good}(n)$, the guarded inequality $6R(n)l(n)^3>n^2$ on odd $n\ge2^{28}$, and $100R(n)l(n)^3>n^2$ on odd $n\ge2^{27}$. With $K=13$, or with the stated further proofs $K=12$, the conclusion is that there are fixed primitive recursive definitions $h,d_0,w_0$ for which first-order primitive recursive arithmetic with quantifier-free induction proves
\[
  \forall n\ \big(d_0(n)\le h(n)\land w_0(n)\le h(n)
   \land [C(n)\lor(1\le d_0(n)\land d_0(n)^2\le Kn
     \land\operatorname{Bad}_\Phi(d_0(n),w_0(n)))]\big).
\]
The definitions may differ between applications. The numerical predicate $\operatorname{Bad}_\Phi$ means acceptance of the **original** numerical record with first component $\Phi_d$, including every preliminary test. The bound here is obtained by an external existence argument. No small size bound, formal derivation file or completed exhaustive record search is claimed.
* **TG-LG16.** [The conductor calculation](twenty-six.md) and the 4096-bit argument lower the last threshold to $2^{26}$ and retain $K=12$. This gives Corollary 3 of [the article](bound.pdf), with the stated extra dependencies. The proof still gives a record on failure. Only on adding exclusion would it rule failure out.

## Source and application ledger

File digests in this table are SHA-256. For each application the linked argument, including the prior checks where the manuscript calls on earlier proofs, supplies the mathematical justification. A ledger entry or program output alone has no theorem status.

| ID and exact source | Digest | Application |
|---|---|---|
| G, [fourth paper](../../v4/goldbach-isigma1.tex) | `2addd64df5085ad439dbe1dadf8b9e05b09f23cb0dcf291d54a047cb7e9f49cc` | §§1–8 and Appendix A, first-order implications. The additional argument applies to the positive numerical failures, with Theorem 1.1 and Theorem A.1 giving the case split, TG-LG14–15. |
| [First assembly read](../four-review/first.md) | `e6403404b969cd924ac524cc7e4c28761f9c95eb2a6afe56836cbc9ab5d96e27` | Original analytic and arithmetic application checks for the integrated fourth paper. |
| [Supplement read](../four-review/supplement.md) | `5d3bc5db612068a42b6cdaa2469ee86fc90d1af1a2042117bc7e219ac57b574f` | Lower thresholds and coefficients, including the conductor alternatives. |
| [Final comparison](../four-review/final.md) | `51c50e57e83e63e23857bc1a309b057b4cbf78d6d3aad0cfb5d7aafa6d737d10` | Transfer of these checks to G after assembly and changes. |
| R, [ERH article](../../../isigma1/erh-isigma1.tex) | `f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167` | Original numeral and field conventions, §§2–4, especially lines 2005–2132. The cut technique of Appendix B, 16388–16529, is reproved with a change at finite satisfiability. **Its Theorem 1.1 is not a premise of any reduction or witness bound here.** |
| [I-01–02](../../../isigma1-review/erh/01-logic.md) | `5793ba2d3500a111a93f6a7b10a3be5c2c313446f91546f06f63d35ea43e0d9e` | Comparison of induction levels, choices and the two different model constructions. |
| [ER-R5](../../../isigma1-review/erh/14-rechecks.md) | `e21f12aee5ccf43444dbdf8ef2d5f3cafb53301a9e8431527945896a3b854604` | Adverse tests on zero lists and oracle computations before relative induction. |
| [ER-X2](../../../isigma1-review/erh-extras/tg.md) | `6dc27b8cbf38949dc7b30aa26aca9413df73a0d0591c0f12b7d90fd92dc3bece` | Earlier first-paper check, used only as a comparison on the shared record and conservation operations. |
| [TG-E01–03](../twelve/twelve.md) | `edcff242aa4cb79cbfe960419c2826caa504fcccbad8a1044b41e6fb267827d7` | $12n$ from $2^{28}$ with factor six, and the horizontal companion estimates of TG-LG16. |
| [TG-S11–13](../odd-finite/smaller/twelve.md) | `775dc01f858e1b2d1a7c3660878c403467114ddc336087ef9ef8b98d1f698c87` | $12n$ from $2^{27}$ with factor 100, and the refined odd harmonic bound used at all three portions in TG-LG16. |
| [4096-bit supplement](../odd-finite/shorter/drafts/02-appendix.tex) | `4edfd4988ba915993fc9fc13f2cc8f085ac7e4b24dc77595b51fe4024d4a25bf` | Finite calculation and the analytic proofs changed in TG-LG16, preserving the count through the lower range. |
| [TG-SR01–07](../short-review/review.md) | `565ef1c714602cfc4f512e00816a39b48ed1f5404963e2272d1216a3043b61fb` | Independent arithmetic replay of those inputs, including the integrated cubic comparison. |

## Dependence on proposed ERH

Neither the preservation of induction nor the primitive recursive witness construction invokes a truth or consistency claim for $I\Sigma_1$, the proposed numerical ERH theorem or software. The field calculations in the positive reduction and the numerical test are checked at [TG-LG09](choices.md) and [TG-LG14](bound.md). For the **conditional** statement about removing the record alternative one would add a proof of $\forall w\,\neg\operatorname{Bad}(w)$ in the indicated theory. A proof of Theorem 1.1 of R would supply that sentence. The review of the numerical implication here does not qualify that entire proposed proof as an external theorem. There is no need here to infer analytic ERH from an informal formulation or to use the reverse implication from an accepted record to a zero.

All cited conservation results or external descriptions of earlier methods are context. The applications in [the model argument](path.md) and [the article](bound.tex) include the actual proofs, using ordinary logical rules and the external term-model construction in TG-LG04. The arithmetical and analytic details are attached at the consuming statements. The finite logic calculations are paper arguments and there is no formal proof checker in this chain.

