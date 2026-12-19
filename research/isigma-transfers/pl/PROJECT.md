# Bistellar moves in arithmetic

**19 December 2026.** The [first study](FEASIBILITY.md) examined the positive dimensions other than four, as well as dimension zero. The scope has been enlarged to the complete assertion of [PL spheres, §1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.29.0/pl-spheres.tex#L158-L258) with $\Sigma_1$ induction. It includes the separate negative result of [PL four, §1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L80-L277). These are the public reading copies, used here as linked mathematical arguments.

For a finite pure simplicial complex $K$ use the numerical certificate predicate $C_d(K,w)$ and the move test $M_d(K,r)$ of the first paper. The former includes traces for vertex links, paired integral bases and edge contractions in the dimensions where they are specified. The latter checks every intermediate complex, bistellar exchange and relabelling and the final identification with the boundary of a simplex. There is no prescribed bound on the length of a submitted sequence.

The target is the single arithmetic theorem
$$
 \forall d\left[
    \big(\forall K,w\ \exists r\ (C_d(K,w)\to M_d(K,r))\big)
                   \ \longleftrightarrow\ d\ne4\right].
$$
The negative case requires $\exists K,w\ [C_4(K,w)\land\forall r\,\neg M_4(K,r)]$. A fixed successful certificate for $C_4$ and tests against a fixed list of possible traces would establish only part of this assertion.

## Claims, inputs and open checks

| ID | Paper and PA source | Required proof |
| --- | --- | --- |
| L | `low.tex`, PL spheres §3 | Direct reduction for all complexes in dimensions zero through two. Verify the finite recognition tests, cycle fillings and counts of legal moves. |
| A | `three.tex`, PL spheres §§5–10 and 14–22 | Replace extraction of arbitrary subsequences, including the backward extension in Theorem 22.1. |
| B | `three.tex`, PL spheres §§11–13 and 23 | Supply the analytic and variational estimates and a positive verifier for the full flow history with its terminal witnesses. Match the assumptions of A. |
| C | `four.tex`, PL four §§1–7, 10–12 and 32 to the end, PL spheres §4 | Build the particular certificate and compare geometric data along every trace in both required directions. |
| D | `four.tex`, PL four §§8–9 and 13–31 | Verify the algebra at the puncture and the homological obstruction for arbitrary trace lengths. Match the witnesses required by C. |
| E | `high.tex`, PL spheres §§27–31 | Construct the six-dimensional filling for dimension five with simultaneous smoothing and surgery data. |
| H | `high.tex`, PL spheres §§2, 24–26 and 32, PL four §§3–4 | Give the filling criterion and a single proof for all dimensions at least six, including all nested Whitney calls and the common finite PL calculus. |

These are seven parts of a research programme. The [original findings](../FINDINGS.md) and [study](FEASIBILITY.md) remain in force until addressed. The programme has separate working manuscripts, research notes, application records and author checks for each group of dimensions. Each release requires the full [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md) evidence at its own tagged revision in the project. No change in the status of the PA sources is implied.

## Common conclusion

The [joint guide](RESEARCH.md) gives the four versions and the checks of L, A, B, C, D, E and H. The opening table above records the questions at intake. [Corollary 7.1](four.pdf#page=85) settles the stated transfer in the four papers. It also places the single positive selector and the fixed negative instance in the same language. The link, edge and integral data are supplied inputs. The [edition record](four-EDITION.md) covers the additional deduction and the negative statement. See the [release register](../../../verification/releases.md) for the production checks and limits of author verification.
