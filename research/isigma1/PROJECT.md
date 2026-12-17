# Scope and sources

[Working papers](README.md) · [Claims](CHECKS.md) · [Review questions](REVIEW.md) · [Research notes](RESEARCH.md)

## The two questions

Can one prove in $I\Sigma_1$ that no numerical record for a zero of a Dedekind zeta function off the critical line is accepted, allowing arbitrary input fields and precisions? Can one prove in the same theory the finite-precision assertion $\mathcal S(c_0)$ for a single standard constant, allowing arbitrary dimension and height?

The proposed arguments work in $\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters. The statements passed down by conservation are first-order. An ordinary interpretation involving complex numbers, the existence of a proof of a first-order assertion and a specified effective estimate require separate arguments. In particular, the mathematical proof of a statement in a stronger system alone would not establish the requested conclusion.

The papers share the logical results and the finite tensor comparison in ERH §§2, 6–12 and Appendices A–B. Neither proposed Theorem 1.1 is used to prove the other. The special Schanuel constant, stronger margins and optional growth refinements are distinguished in the [review note](REVIEW.md#primitive-recursive-schanuel).

## Source register

* [The extended Riemann hypothesis in Peano arithmetic](../erh/erh.tex). The PA draft fixes the record and supplies preceding arguments in analytic number theory and tensor geometry. The source identified as **erh.tex** in the working notes has Git blob 71150d28b816c1bbf61127aa79af385f6b254f98 and SHA-256 1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd. See its [inventory](../erh/CHECKS.md) and [original notes](../erh/RESEARCH.md).
* [Primitive Recursive Schanuel in Peano arithmetic](../../verification/r32/earlier/schanuel-review.tex.txt). The review copy fixes the numerical target and is a source for the geometry, comparison and induction. The source called **sch.tex** has Git blob 1e2e689f0c430bf47214cf22000551a3b1c0ade4 and SHA-256 4426c86f02ac009d1aa1f0544477612e5ddae2ad84778ec172dd98fdd74d99e3. The path is on the indicated review revision. It carries no verdict from the tagged collection.
* [Primitive Recursive Schanuel, version 1.0.0](https://github.com/elliotglazer/astra-6-3-math/tree/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph) gives the ordinary mathematical formulation cited as [V] in the second paper.
* [OpenAI mathematics preprints](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) and the [Schanuel development](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Transcendence/Schanuel) are cited at one revision. The bibliographies in the [first](erh-isigma1.tex#L16532) and [second](schanuel-isigma1.tex#L20857) papers identify the individual sources. The adaptations concern induction, arithmetic coding, finite comparisons and bounds. The [OpenAI source license](LICENSE-OpenAI.txt) accompanies them.
* For the external conservation arguments see Avigad, [Notes on conservativity, omega-submodels, and the collection schema](https://www.andrew.cmu.edu/user/avigad/Papers/omegasubmodels.pdf) and [Saturated models of universal theories](https://www.andrew.cmu.edu/user/avigad/Papers/herbrand.pdf). ERH Appendices A and B give the arguments used here.

## Status of this edition

This is a research checkpoint under [Protocol A, edition 2 with the research handoff amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). The [inventory](CHECKS.md) separates proposed implications, local findings and remaining dependencies. The [archive](RESEARCH.md) preserves alternative calculations and their limitations. The [computational record](COMPUTATIONS.md) reports finite evidence. No new tag, independent referee verdict, completed Protocol A verification or machine-checked proof is claimed. The [release register](../../verification/releases.md) retains its existing scope.
