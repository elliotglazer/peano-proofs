# Numerical bounds for binary squares

17 December 2026 UTC · private research supplement to R34. [Main text](regressive.tex) · [Research guide](RESEARCH.md) · [Application ledger](LEDGER.md) · [Findings](FINDINGS.md) · [Manifest](SHA256SUMS).

## FU-T · Target

The input comprises a rational density $0<\delta\le 1$ and positive integers $M,K_0$. Write $p=\lceil1/\delta\rceil$, $h=M\lceil K_0/M\rceil$ and $B=2^{40}$. Use $R_k(s)$ with positive vertices starting at one, nonnegative colors strictly below the minimum on each $k$-subset and a set of size $s$ on which the color is a function of the minimum alone. The proposed threshold is
\[
                     R_{514}(2^{64B}+2p+h+20B+100).
\]
In every dimension at or above this integer, the ordered or symmetric binary cube, with an independent loop bit at each site, has the following property. Any family of density at least $\delta$ contains the two constant fillings of a principal square on one common exterior, with side between $K_0$ and the threshold and divisible by $M$. In the ordered model both directed cells are used independently. Density counts the fair uniform model. The binary one-block problem has $M=K_0=1$.

The requested uniformity is a paper proof in PA with the parameters free. The reduction is elementary in the inputs apart from the one fixed-arity combinatorial number. The text gives a separate PA existence proof for that number. It does not assert a primitive recursive bound, minimal arity, a numerical evaluation at the displayed arguments or a proof in a weaker system. The ledger covers the proof of the numerical reduction. It does not extend this bound to a simultaneous two-letter choice at each of two levels, to larger alphabets or to general polynomial density Hales–Jewett.

## Inputs and outputs

* Follow [Protocol A edition 2 with the 16 December amendment](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md), SHA-256 `5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75`.
* The primary input is the project proof [Square changes in dense binary arrays in Peano arithmetic](../join/drafts/02/ordered-squares.tex), Peano Proofs v1.30.0, 17 December 2026, commit [ef7d3edc](../../../verification/public/revisions.md#entry-ef7d3edc0d165). TeX SHA-256 `8056fc1fd70e2192dc9d3042e2f73b2736c66fee62c737fe45c80aec00130abb`. [PDF](../join/drafts/02/ordered-squares.pdf) SHA-256 `ed05de6fd9eba328857fb5f37f0ce09d527e198e8ea19c63d6e4c5a6ba1646cb`. The archived [assembled source](../join/drafts/02/ordered-squares.tex) is byte-identical. See [R34 verification](../../../verification/ordered-squares.md), B1–B8, SHA-256 `a301d7202dc4045909b1016c5fbc1fa8680fc54c0f95d9552b4b968aec278af8`. R34 is used as a linked project argument. Its final existential theorem alone would not establish the new estimate.
* The [original problem](../README.md) and [finite-window proposal](../finite-window-route-2026-12-17.md) supplied the target, respectively SHA-256 `1f71230835c7db9be394f950942be04d974b85b10a9fefe43767a1b58bdb5fbc` and `e5c5aef104c3339ab0031dba142ec7de9efd2b1f189cdacd64f0e18057e2bee5` as read. No preprint theorem, inverse conjecture, PA proof-search bound, external growth theorem or machine computation is a premise. The proof of fixed-arity regressive totality is internal.
* [regressive.tex](regressive.tex) is the assembled manuscript. The intended handoff directory is `research/polynomial-density-hales-jewett/finite-uniform/` beside the original evidence. Retain prior releases unchanged. The primary record covers the article and diagnostics. An integration record, distribution choice, PDF and any tag are separate from this handoff. This is mathematical author work in a private workspace, with no claim of independent verification or formalization.
