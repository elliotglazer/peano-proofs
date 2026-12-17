# R29 · An explicit abc inequality in Peano arithmetic

[Article](../releases/v1.25.0/abc.pdf) · [TeX](../releases/v1.25.0/abc.tex) · [Project](../research/abc/PROJECT.md) · [Applications](../research/abc/VERIFICATION.md) · [Findings](../research/abc/FINDINGS.md) · [Sources](../research/abc/checks/inputs.md) · [Replay](abc/reproduction.md) · [Handoff](../research/abc/RESEARCH.md)

The [edition register](releases.md) states the verdict for v1.25.0. The following guide identifies the principal checks and the exact claims in the assembled paper. Its TeX is [assembly 02](../research/abc/drafts/assembled-02/abc.tex), SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`. The [first complete text](../research/abc/drafts/assembled-01/abc.tex) has four different modules. Its earlier assessments apply at their original scope.

## R29-01 · Scope and formal interpretation

The title, abstract and Theorem 1.1 concern **one** PA proof for all integers $N\ge2$ and positive coprime $a,b$, with $c=a+b$. For $R=\operatorname{rad}(abc)$ and $K(N)$ formed from $10^7N$ by five applications of $x\mapsto2^x$, the conclusion is

$$
 c^{N-1}\le\max\{K(N)^{N-1},R^N\}.
$$

Everything in this sentence, including the distinct-prime product and the threshold, is specified by primitive recursive operations. Taking $N=1+\lceil v/u\rceil$ gives the classical product bound for rational loss $u/v>0$. The [earlier endpoint](../research/erh/notes/artin-abc-pa-endpoints-2026-12-17.md) gives the encoding of a *different quantitative target* with a three-step tower. The present bound leaves that improvement open. The assertion concerns the rational abc problem. There is no general number-field or Vojta conclusion.

In §§1–2, 13, a countermodel of PA can have nonstandard parameters in every displayed input. The arithmetic expansion and choice argument must operate there, including for the lists in the transport, degree and determinant arguments. The [first-order checks](../research/abc/checks/abc-author.md), [full reading](../research/abc/checks/reader02.md) AR-01–03 and [background record](../research/abc/checks/inputs.md) ABC-I01 cover the coding and use of fixed arithmetic tables. The mathematical argument about models gives PA derivability. It does not supply a file of formal PA inferences.

## R29-02 · The obstruction

Theorem 4.1, §§4–9, prohibits the simultaneous data with the stated numerical restrictions. The target pair has a saving from taking a minimum at each place. The helpers agree with its difference to the prescribed orders. The one polynomial matrix at a certificate prime has to solve **all** the required jet conditions at once. First fix every integer matrix and every simulation prime. Only then is an unbounded set of certificate primes needed.

[ABC-01–12](../research/abc/checks/abc-author.md), [WT-R01–10](../research/abc/checks/wt-obstruction.md) and [AR-04–14](../research/abc/checks/reader02.md) cover the polarized identities, common decoding after the rational changes of coordinates, the four-site comparison and its scales. At a finite place the residue rule uses one product and common maps for all required factors. At infinity use the ordering of the two target matrices before taking the norm of the original array. The price construction is the internal [v1.24.0 comparison](../releases/v1.24.0/erh.tex#L3743-L4097), specialized to rational entries over the imaginary quadratic field. [ABC-I01–02](../research/abc/checks/inputs.md) trace it to the earlier proofs, including the [v1.23.0 paper](../releases/v1.23.0/schanuel.tex). The main assertions of those papers about zeta functions and exponential equations are unnecessary.

## R29-03 · Producing all the data from one exceptional triple

Sections 3, 10 and 11 establish the finite Witt calculations, the simultaneous homogeneous equations and the choice of integer representatives. The size of an auxiliary prime may absorb a large degree in intermediate elimination. The height calculation needs a separate low degree estimate after extraction in one exponent class. The [construction check and appended review](../research/abc/checks/wt-author.md), the [earlier second reading](../research/abc/checks/review-upstream.md) and [AR-03, AR-15–19](../research/abc/checks/reader02.md) identify the estimates and the revisions. See the [working argument on multiplicity](../research/abc/notes/wt-compression.md). [ABC-I03–06](../research/abc/checks/inputs.md) identify the two OpenAI manuscripts and the Alpöge, Anonymous and Claude development. No preprint assertion or Lean execution is an extra hypothesis.

## R29-04 · Closing the contradiction

Theorem 12.1 is the separate check that the outputs of the construction satisfy **the same** hypotheses as the obstruction. The change of height, multiplicities, number and interval of simulation primes, scales of congruence, full column rank, ordering, degree and common jet weight are all needed. See [the instantiation](../research/abc/modules/application.tex), [ABC-13](../research/abc/checks/abc-author.md), [the construction ledger](../research/abc/checks/wt-author.md) and [AR-18–20](../research/abc/checks/reader02.md). The final argument in §13 starts with strict failure of both terms in the maximum. Thus equality cases are included. The contradiction in the expanded model proves the asserted uniform implication.

## R29-05 · Consequences and limitations

[Corollary 13.1](../releases/v1.25.0/abc.pdf#page=50) returns a pair $r,s$ of positive integers by bounded maximization of $c^v/R^{v+u}$ for $c\le\max\{K(1+2v),4^{u+v}\}$. The square of the ratio on the remaining tail is strictly smaller than $4^{-u}$, whereas $1+1=2$ gives $2^{-u}$ for the ratio. This proves both attainment and optimality of the real constant $(r/s)^{1/v}$. The procedure specifies a finite search of impractical size.

Corollary 13.2 takes $N=5$ for loss $1/4$. On coprime positive $x^m+y^m=z^m$ with $m\ge5$ it takes $N=3$ and uses $\operatorname{rad}(xyz)^3<z^9\le z^{2m}$ to obtain $z^m\le K(3)$. It does not exclude solutions in that box. See [the exact arithmetic](../research/abc/modules/end.tex) and [AR-01](../research/abc/checks/reader02.md).

The checks were carried out by the model author team, including a separate reading of the revised assembly by the integrating author. The [tests](../research/abc/checks/diagnostics.md) check examples and the research record. None is a mathematical premise. The review is neither independent expert review nor formal verification.
