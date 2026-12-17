# Fermat's Last Theorem in Peano arithmetic

Working brief, 17 December 2026. This project follows Protocol_A, framework edition 2 with the December 16 research handoff amendment, SHA-256 `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75`.

## Target

Give a paper proof of the following first-order derivability claim. In the conservative primitive recursive notation for first-order Peano arithmetic, with $\mathbb N$ starting at zero, the target sentence is
$$
 \forall n,x,y,z\quad
 (3\le n\ \wedge\ 1\le x\ \wedge\ 1\le y\ \wedge\ 1\le z)
       \ \Longrightarrow\ x^n+y^n\ne z^n.
$$
Exponentiation starts at $x^0=1$ and is iterated multiplication. All unbounded quantifiers here are number quantifiers of the theory. The target is a **single** proof for all exponents and bases, including any nonstandard values in a model used to check the argument.

## Inputs and scope

The proposed proof derives the cases $3$ and $4$ by descent and uses one fixed, numerically explicit radical inequality in PA for the remaining range. The bound must be a closed term in the indicated notation. The companion arithmetic proof of the radical inequality requires an exact application check before the result can be closed. An alternative with a multiplicative constant is tracked separately. Both input shapes and their effect on the finite search region are to be explicit.

The ordinary positive-integer theorem in the published work of Wiles, with Taylor and Wiles, may be used in the surrounding mathematics to establish the correctness of a specified finite proof expansion on a standard box. Verify the precise source and qualifications. This does not add a sentence to PA. The project also considers an independent route using spectral estimates. An unpublished claim or a reported software verification is insufficient as an assumption for the PA proof. No deliberate conditional assumption belongs to the target.

A successful result would give an ordinary mathematical proof of PA provability. The project does not promise expansion of every formal derivation, feasibility of a numerical search up to a tower, or internal PA reflection. Any actual release must identify all remaining limitations.

## Artifacts and restrictions

The standalone article is `flt.tex`, with corresponding `flt.pdf`. Its source modules and `combine.py` give a reproducible assembly. The original working notes belong in `notes/`, successive substantive versions in `drafts/` or `history/`, and review, source and diagnostic records in `checks/`. The inventory, findings and cumulative handoff are to be accessible from `RESEARCH.md`. A diagnostic computation is never a proof of the universal target.

Prepare these artifacts in the FLT work directory for the Peano project. An integrating release can copy the manuscript and its handoff into the project repository. Publishing, tagging and changing repository visibility are separate from this work.


## Scope amendment after the first two assemblies

The theorem and language remain unchanged. The direct route in §§1–6 now has priority. It proves the exponents 3, 4 and 5 separately and uses a marked rational row at all exponents $n\ge7$. The proposed input is the arithmetic filtered volume comparison of the companion height article and its own arithmetic local and archimedean formulas. Their role is identified by mathematical statement in [the application ledger](VERIFICATION.md). A comparison for bounded standard degrees and standard lists alone would leave the uniform derivability question unresolved even though the chosen coefficient field and packet count are fixed.

Sections 7–9 give a second proof. It keeps the descents at 3 and 4 and reduces the remaining equation to a prime exponent at least five. The required closed maximum-form inequality in PA is supplied by Theorem 1.1 of [the arithmetic abc article](../../releases/v1.25.0/abc.tex) at $N=3$. The two arguments need no statement from an unpublished source outside their linked project proofs. The sole external published theorem used in the second is the ordinary Fermat assertion in Wiles, Theorem 0.5. Its source application is recorded in [FL-W01–06](checks/wiles.md).

The eventual release inputs are the standalone TeX and PDF and the cumulative material under `research/flt`. Use [RESEARCH.md](RESEARCH.md) to navigate the development and [FINDINGS.md](FINDINGS.md) for version-specific objections and outstanding checks. The proof and source review is tracked author verification under Protocol_A. This brief alone makes no release or completion claim.

