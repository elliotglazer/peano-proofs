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

