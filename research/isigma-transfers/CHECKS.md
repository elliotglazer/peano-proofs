# Verification record

[Project brief](PROJECT.md) · [Inventory](INVENTORY.md) · [Findings](FINDINGS.md) · [Research](RESEARCH.md)

**19 December 2026, studies F, Z, G, V and P.** These are research checkpoints under [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). None is a verified theorem edition. The task for P was a feasibility assessment. The other four now have separate mathematical investigations.

* The five original Markdown studies were compared byte for byte with the uploaded copies. Pinned source editions and targets are in the inventory. The Vojta source used in the study is the Git blob `bfaed28104f555fb128a9b1f68813d25292deb4b`.
* No new essential computer calculation is used in a conclusion of these studies. In particular no run of the native prime-gap verifier is asserted. Future reliance on a particular numerical margin must trace the specification, input, program, output, reproducibility record and its mathematical use.
* The findings distinguish an unsuccessful general argument from an untested application and give the scope of each observation. Existing PA proofs, informal proofs in weaker arithmetic and later transfer manuscripts have separate claims.

At a research checkpoint the manifest lists the SHA-256 hashes of the Git file contents in this folder, excluding the manifest itself. A working manuscript is subject to further change. Its final title, exact statement, applications and consumer checks are reviewed against one assembled version before any release. No prior release is changed by these studies.

## First archive of ongoing work

The [seven notes and proof sections](RESEARCH.md#first-mathematical-drafts-19-december-2026) are intermediate mathematical contributions. They address F1–2, Z1–2, G1–3 and V1–2 respectively. Their applications, dependencies and conclusions are under examination. This revision records no assembled proof verdict. The existence of a theorem statement, numerical assertion or bibliography in a working fragment conveys no additional verification.

## Reading copies

The four manuscript directories contain masters, included sections and a PDF for each. From the relevant directory use `tectonic --untrusted --only-cached odd-zeta.tex`, substituting `flt.tex`, `prime-gaps.tex` or `vojta.tex` as appropriate. A populated TeX bundle is assumed. The reading copies were built using Tectonic 0.17.0+20260731 with the inclusions expanded and Latin Modern Math. No missing reference, unresolved citation, missing character or overfull box was reported by the final passes for these builds. The two package notices concern the choice of bracket and colon commands in unicode-math with mathtools.

The [fixed arithmetic test](flt/F/check.ps1) in F was repeated with PowerShell 7.7.0, from `flt` using `& ./F/check.ps1`. All fifteen [output lines](flt/F/check.txt) matched, including both rejected variants. The calculation checks specified margins in the radical argument and the final exponent 1094. It does not run the finite Fermat proof generator.

The original status of P was a feasibility study. The [expanded project](pl/PROJECT.md) now includes four separate papers in preparation. The first four reading copies and the dimension programme are under review. A research commit carries no new release verdict.

## Second reading, 19 December 2026

Each PDF in this snapshot is built after expanding the inputs at this Git revision. Tectonic ran with `--untrusted --only-cached --keep-logs`. The seven-page [low-dimensional paper](pl/low.pdf) and [high-dimensional draft](pl/high.pdf) are now available. The former has a [full computation record](pl/low-EDITION.md). The latter has further work in progress on dimension five. The [F record](flt/EDITION.md) distinguishes the checked main exponent from the optional refinement. The [prime-gap record](prime-gaps/Review/numerical/RUN.md) records the exact checks of archived numerical data. No new native run is claimed. The reading copies, notes and per-paper checks are preserved before tagging.

## Production replays

The [version register](../../verification/releases.md) and the records below identify the author readings and production checks, including comparison with the exact submitted section files and the relevant replays. The PDFs and standalone TeX have separate release manifests. The [source manifest](SHA256SUMS) covers every research file here except the manifest itself. Earlier production status in each mathematical reading refers to the time of that reading.

| Paper | Scope | Edition and evidence |
| --- | --- | --- |
| [Fermat’s Last Theorem](../../releases/flt-isigma1-v1.0.0/flt.pdf) | All exponents $m\ge3$ and positive bases, with an explicit radical inequality | [TeX](../../releases/flt-isigma1-v1.0.0/flt.tex) · [Record](../../releases/flt-isigma1-v1.0.0/README.md) · [Notes](flt/RESEARCH.md) |
| [Odd zeta values and $\pi$](../../releases/odd-zeta-isigma1-v1.0.0/odd-zeta.pdf) | Uniform rational nonvanishing and its algebraic independence consequence | [TeX](../../releases/odd-zeta-isigma1-v1.0.0/odd-zeta.tex) · [Record](../../releases/odd-zeta-isigma1-v1.0.0/README.md) · [Notes](odd-zeta/RESEARCH.md) |
| [Gaps between primes](../../releases/gaps156-isigma1-v1.0.0/prime-gaps.pdf) | Consecutive primes at distance at most 156 in every sufficiently large interval $(x,2x+156)$ | [TeX](../../releases/gaps156-isigma1-v1.0.0/prime-gaps.tex) · [Record](../../releases/gaps156-isigma1-v1.0.0/README.md) · [Notes](prime-gaps/RESEARCH.md) |
| [Truncated Vojta inequality](../../releases/vojta-isigma1-v1.0.0/vojta.pdf) | Uniform search on the specified presentations, with a prescribed constant in positive dimension | [TeX](../../releases/vojta-isigma1-v1.0.0/vojta.tex) · [Record](../../releases/vojta-isigma1-v1.0.0/README.md) · [Notes](vojta/RESEARCH.md) |
| [PL Poincaré in dimensions 0–2](../../releases/pl-low-isigma1-v1.0.0/pl-low.pdf) | Recognition, certificates and explicit move bounds from the input complex | [TeX](../../releases/pl-low-isigma1-v1.0.0/pl-low.tex) · [Record](../../releases/pl-low-isigma1-v1.0.0/README.md) · [Notes](pl/low-RESEARCH.md) |
| [PL Poincaré in dimension 3](../../releases/pl-three-isigma1-v1.0.0/pl-three.pdf) | Uniform existence of a trace from the link, loop and homology data | [TeX](../../releases/pl-three-isigma1-v1.0.0/pl-three.tex) · [Record](../../releases/pl-three-isigma1-v1.0.0/README.md) · [Notes](pl/three-RESEARCH.md) |
| [PL Poincaré in dimension 4](../../releases/pl-four-isigma1-v1.0.0/pl-four.pdf) | Negative case. A fixed certified complex with no trace to the simplex boundary | [TeX](../../releases/pl-four-isigma1-v1.0.0/pl-four.tex) · [Record](../../releases/pl-four-isigma1-v1.0.0/README.md) · [Notes](pl/four-RESEARCH.md) |
| [PL Poincaré in dimensions 5 and higher](../../releases/pl-high-isigma1-v1.0.0/pl-high.pdf) | One construction uniform in the dimension, including a filling in dimension five | [TeX](../../releases/pl-high-isigma1-v1.0.0/pl-high.tex) · [Record](../../releases/pl-high-isigma1-v1.0.0/README.md) · [Notes](pl/high-RESEARCH.md) |
