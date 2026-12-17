# R38 · Products at individual legal pairs and the degree of a phase test

17 December 2026 UTC. This folder is the weighted contribution to the project on minimum correlation. The [brief](../phase-root/BRIEF.md) and [initial calculation](../phase-root/notes/first.md) supply the question, conventions and early sketch. The argument here must justify its own mathematical inputs, including any improvements on the brief.

## Fixed targets

**PT-T1.** For integers $d\ge2,\ n\ge d$ and any subgroup $\Gamma\le\mathfrak S_d$ let $\Omega_n$ have independent binary bits at the orbits of $[n]^d$. Write $a$ for their number. A nonempty $B\subseteq[n]$ and one exterior give the two vertices obtained by putting 0 then 1 on all of $B^d$. Let $\alpha=(2^{n-d}-1)/(2^n-1)$ and $\lambda=2\alpha-1$. For fixed $d$, positive integer test degree and rational $0<\epsilon<1$, for all sufficiently large $n$ uniformly over $\Gamma$, seek a finite rational law on signs $S$ on $\Omega_n$ with the following properties.

* Every realization has exactly $2^{a-1}$ positive entries and all correlations $|\mathbb E_x S(x)\exp(2\pi i P(x))|$ at most $\epsilon$, where $P$ is any real multilinear polynomial through the test degree on the $a$ independent bits.
* The law is invariant under $S\mapsto-S$. For every fixed legal pair $x,y$, $|\mathbb E S(x)S(y)-\lambda|\le\epsilon$. This is one law for all the pairs. Averaging over any probability sampler gives expected simultaneous inclusion within $\epsilon/4$ of $\alpha/2$. An individual witness for an upper or lower inequality may depend on the sampler.
* Give a growing range of test degrees and check the numerical PA reading. No claim of pointwise products bounded in both directions for a single deterministic sign.

**PT-T2.** Improve the conclusion in the presence of repeated orbits on one support. Seek exact expectation on each pair and test degrees linear in the number of bits. Investigate any obstruction for the fully symmetric square.

**PT-T3.** In the symmetric square, for every positive rational fraction of the independent bits as test degree, investigate whether a nearly minimal average over bounded sizes forces correlation with a phase of at most that degree. This direction uses the companion lower-bound argument. Distinguish it from the construction and record its actual quantifiers after the proof is available.

## Boundaries and materials

The manuscript contributions are [weighted.tex](weighted.tex) and the proposed [inverse.tex](inverse.tex), sections of the joint paper. The first requires only the finite project proofs of [the Walsh calculation](../phase-walsh/walsh.tex) and [simultaneous concentration](../phase-root/net.tex). The second requires the checked arithmetic limiting kernel and stability results. The preamble is the project's [shared one](../arity/preamble.tex). The [research guide](RESEARCH.md) and [ledger](ledger.md) will identify the mathematical sources, hypotheses, findings, revisions, scripts, exact outputs and scope. No software result, unpublished theorem or favourable review is assumed as a premise. A missing proof in the companion sections would leave the corresponding assertion conditional. This is paper arithmetic with explicit numerical tests, not machine verification.

Use the manuscript at assembly only after checking revisions. Retain the original drafts and substantive records under this directory. The project coordinator handles any release and publication. This folder has no independent release or repository changes. No private communications or confidential files are part of the research handoff.
