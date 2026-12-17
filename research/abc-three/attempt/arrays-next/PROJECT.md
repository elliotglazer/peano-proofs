# Variable lifts in the three-level abc investigation

17 December 2026 UTC. The [working text](variable.tex), also [typeset](variable.pdf), studies a possible arithmetic shortcut in the attempt to show
\[
 c^{N-1}\le\max\{T_3(CN+C')^{N-1},\operatorname{rad}(abc)^N\}
\]
in PA for all positive coprime \(a+b=c\) and \(N\ge2\), with absolute integers \(C,C'\) and \(T_0(x)=x,\ T_{j+1}(x)=2^{T_j(x)}\). The three-level estimate remains open in this work. The [earlier guide](../arrays/PROJECT.md) compares the published benchmark and the two conditional arguments.

The new assertions in §§6–9 are local lemmas and limitations. Section 6 gives a polynomial of small energy and a shorter sufficient list of equations when one may choose a Witt lift of the specified base after the test prime. Section 7 applies the earlier five-level theorem in PA to a single specified rational number, proving the existence of arbitrarily large primes with a nonzero first positive slot and a prescribed multiple in the order. Section 8 works around the splitting problem in those certificate calculations. Section 9 proves rigidity of the target ratio for certain common perturbations with zero base and small coefficients. Its transfer lemma needs only finite polynomial tests. It does not cover arbitrary proposed transports or the other kinds of index changes in the earlier research.

[Author checks and source inventory](checks/author.md) · [Module hashes](manifest.txt) · [Assembly script](build.py) · [Typesetting log](build.log). The central calculations appear in [the multiplicity argument](lang.tex), [the two local prime arguments](testprimes.tex) and [the rigidity argument](rigidity.tex). Sections 1–5 are the earlier conventions, arithmetic and representative construction from [the cyclotomic version](../arrays/checks/cyclotomic.tex). The supplementary rigidity argument does not modify any of the earlier manuscripts. [Draft 01](drafts/01/variable.tex) gives the first multiplicity proof, [draft 02](drafts/02/variable.tex) adds the prime arguments, [draft 03](drafts/03/variable.tex) spells out the selection of a single index and [draft 04](drafts/04/variable.tex) adds the transfer and restriction. The current text clarifies the finite extension convention in the last theorem.

This is a local research supplement, with no release or external changes. Its claims have only the scope in the text. A proof of a new integer abc inequality would still require an activation for the prescribed labels and all the corresponding estimates in the four-site argument, or a different argument.
