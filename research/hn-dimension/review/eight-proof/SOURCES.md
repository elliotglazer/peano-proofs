# Source and attribution record

## Numerical data

[King Tat Wong, *The measurable chromatic number of three-dimensional Euclidean space is at least eight*, arXiv:2612.19123v2](https://arxiv.org/abs/2612.19123v2), Appendix A and Data availability. The v2 arXiv record links to [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The 20,143-byte [eight.json](eight.json) is Wong's ancillary certificate, copied byte for byte from anc/eight.json in the [v2 source bundle](https://arxiv.org/src/2612.19123v2). No data values were changed. The source paper, its figures, Lean project and its program are not bundled here. The numerical file retains the original attribution and licence. No endorsement is implied.

I read the paper in the v2 archive, including §§2.2–2.3, 5.1–5.3, 6.1–6.3, 7.4 and Appendix A, and checked the listed digests against the downloaded files. These are the SHA-256 values of the versions inspected.

| Item | Digest |
|---|---|
| v2 source archive | 76713f04b7e7cf9bb9da4d22401c5e324c834943ede16c8aa8a13e25d2b04854 |
| main.tex | 51cfa5617be3ea48b1f887b0275474248805a3937b229069c6307a99ace7c23b |
| anc/eight.json | 9973c2746544f640ddfa32d7ad7e22c0cdd6e5406407a961da947af81b47204b |
| anc/verify_chi8_rational.py | c31787e99d6c5ac374ce666774f2998a6165079a60d7b330841435ec10c6a8f9 |

Wong's construction concerns a measurable set avoiding unit distances. The present proof adapts the shell inequalities of §5 and uses the finite data from Appendix A. It proves their needed properties directly. The weighted penalty for arbitrary seven-colour tables, the numerical error accounting and the finite graph application are supplied here. None of the numerical lower bounds is deduced from a claim that an unverified computer program succeeds.

As a cross-check I also ran the original 78-second verifier with CPython 3.9.6 in an isolated interpreter from the extracted source directory.

~~~sh
python3 -B -E -I anc/verify_chi8_rational.py anc/eight.json
~~~

It reported 20,731 legal masks, 167 exact sinc distances, 484 Bessel products, 18,602 intervals and a tail from 583 in turns. It gave the same exact values of $B,\Phi,\lambda$ and ratio $57/400$ as the new program. That run checks the original density certificate. The proof here handles all 20,740 masks and changes variables to radians.

## Project dependencies

* **Graph extraction.** [Rotations with squarefree norms and finite distance graphs in three dimensions](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/releases/v1.22.0/hopflight.tex), Theorem 1(2)–(3) and §§9–10, TeX SHA-256 55c1e0837e176bf8583ef21ba8a3b72701f992d186a48baf9cfeaf346c45e57f. The project includes the proof and its [verification record](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/verification/hopflight.md). Use only unit length with $B_0=1$, a single length weight equal to one and $u=252000$. The grid origins, common integer periods, half-open cube convention, uniform starting point and independent direction coincide. The common lower bound on the periodic probabilities gives the hypothesis for the infimum. Thus $X=2^{32}$ and the order and height bound is $2^{X^{14}}$. Part 2 uses a minimal induced subset with all unit edges and Part 3 gives the polynomial data. The separate sparse graph theorem is unnecessary. I checked these applications against the project sources, relying on their existing proof records for the underlying transfer.
* **Other dimensions.** [Simplex tests and finite unit-distance graphs](../simplex.tex), Theorem 1, SHA-256 e405609c65cc09c820eb3afee9904527ebf5bb631eadc910b836f62b34bcec76, with [evidence](../review.md). Theorem 1 of the new paper is independent of this note. Its Corollary 2 uses only the planar and $d\ge4$ cases. The previous eight-colour estimate in that note can thus be improved without a cycle of citations.
* **Analytic facts.** The proof in §§2–5 derives the sphere estimates from finite polynomial projections, identifies the Fourier terms on a torus, derives the Legendre and Bessel recurrences, and gives explicit truncation and interpolation estimates. It uses Euclidean rotations, basic integration, finite-dimensional linear algebra, orthogonality and elementary calculus. Rotation sampling can be defined by choosing a point of the sphere uniformly and an independent uniform angle about that axis to complete a frame. Normalized torus integration is invariant under translation. Step functions are approximated in squared mean as described in §2.
