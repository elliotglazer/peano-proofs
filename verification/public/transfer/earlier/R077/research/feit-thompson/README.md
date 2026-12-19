# Feit–Thompson in $I\Sigma_1$ · Research plan

**18 December 2026 · Private handoff · Paused at planning.** The target is B1 of the [CFSG roadmap](../../../../../../../research/cfsg-mm0/parts/30-milestones.tex). The goal is one uniform paper proof in first-order arithmetic with existential induction, together with transfer arguments reusable for B2–B8. No Feit–Thompson proof or Protocol A completion is claimed here.

For every finite group table $G$ of odd order $n$, prove $G^{(n)}=1$, where $G^{(0)}=G$ and the next term is the derived subgroup. The bound follows once solvability is proved because every strict decrease reduces order and equality is permanent. Reuse the [table and trace conventions](../../../../../../../research/cfsg-mm0/parts/02-arithmetic.tex), [finite operations](../../../../../../../research/cfsg-mm0/parts/04-finite.tex) and [minimal-section reduction](../../../../../../../research/cfsg-mm0/parts/29-sharing.tex#L80-L111). The remaining contradiction concerns a nonabelian simple group of odd order all of whose proper subgroups are solvable.

## First experiment

Trace [the noncoherence assertion and its uses](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/OddOrderTheoremUnconditional.lean#L640-L668) back to the local and character hypotheses. The earlier [finite character analysis](../../../../../../../research/cfsg-isigma1/local/finite-characters.md) explains how to test a candidate isometry. Prove why a coherent map cannot exist under the actual hypotheses. For each inference record the arithmetic objects, induction formula, dependencies and evidence that the conclusion matches the next use. Count separately the deductions covered by a common argument, the exceptions needing new mathematics, and the dependencies still unexamined. Use this trial to judge whether a compressed proof is feasible.

## Eight parallel assignments on resumption

| Workstream | First deliverable |
| --- | --- |
| Finite reasoning | Prove translation rules for dependent finite lists, subsets, quotients, actions, functions, bounded choice and induction with changing ambient groups. Test them on Hall and coprime action arguments. |
| Fields and modules | Give uniform bounds for coefficient extensions, bases, flags, descent and scalar comparisons. Identify where arbitrary fields or spaces can be replaced by finite descriptions. |
| Ordinary characters | Establish the arithmetic rules for induced and restricted characters, orthogonality, Clifford theory and class coefficients. Reuse the [splitting-field work](../../../../../../../research/cfsg-isigma1/local/brauer-induction.md). |
| Coherence | Treat virtual character lattices, degree-zero relations, Dade maps, isometries and the actual existence and nonexistence statements used by the proof. |
| Local analysis | Track subgroup and prime parameters, signalizers, maximal subgroups and the five local types. Check minimizations and the passage between ambient groups. |
| Final contradiction | Recover the ordered-pair exclusion and the finite-field and numerical arguments in [OddOrder](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder). Identify precisely which character estimates the proof needs. |
| Alternative proof | Compare the [MathComp endpoint](https://github.com/math-comp/odd-order/blob/8237e74c6f22ecde1f6b0f07350d0d30d0e03169/theories/PFsection14.v) and its imported libraries with the Lean route. Choose shorter arguments only after checking the hypotheses and conclusions. |
| Coverage | Extend the [source survey](../../../../../../../research/cfsg-mm0/tests/branches.py) to declaration dependencies, inductions, recursive definitions, unbounded choice and imported results. Include Mathlib and Tau Ceti. Test the analysis on deliberately missed dependencies. |

The editor should work backward from the [odd-order theorem](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrderTheorem.lean#L14-L16) and [final assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/OddOrderTheoremUnconditional.lean#L782-L797). Assign every live premise a proved arithmetic lemma, a checked instance of a transfer rule, or an explicit open status. The [1,540 local files](../../../../../../../research/cfsg-mm0/tests/branches.txt) measure imports only. No general soundness of Lean or Coq in the target theory is available.

## Preliminary agent leads to test

These are edited summaries of initial reports. No separate agent manuscripts were written before the pause.

* **Changing ambient groups.** Try constructing a finite tree of smaller cases with witnesses of admissibility before receiving any child answers. If a depth bound and such a covering construction are proved, collect the levels by existential induction and verify the result from the leaves up. Check especially for child parameters that depend on earlier unbounded answers.
* **Finite-field counts.** For a subgroup $H$ of order $m$ in a finite field's multiplicative group let $c_{ij}$ count $x$ in coset $i$ with $1-x$ in coset $j$. Investigate $\sum c_{ij}(c_{ij}-1)=(m-1)(m-2)$ via $(x/y,(1-x)/(1-y))$ for distinct points in one cell. Compare the resulting variance bound with every required norm-pair estimate and check small parameters separately. Sufficiency is open here.
* **Source comparison.** The shorter MathComp project is a candidate guide to the proof structure. Count its library dependencies before drawing any conclusion about workload.

Follow [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). Preserve original mathematical notes and objections in the respective workstream directories as they are created. Upload milestones to private main. Keep all residual assumptions visible. A final verdict requires the full linked argument, checked applications, reproducible evidence, findings, cumulative handoff and a complete tagged manuscript. The prior CFSG editions retain their original scope.
