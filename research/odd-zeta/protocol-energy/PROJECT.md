# Maxwell extension for the PA Schanuel argument

17 December 2026. This is a versioned proof supplement to [release 1.23.0](../../../releases/v1.23.0/schanuel.tex) and a source patch for the full revised edition. Its verification scope is the change in proof and its applications. The repository's original [PA project](../../primitive-schanuel/) and [verification records](../../../verification/schanuel/) cover the rest of the argument at the earlier hashes.

## Statement

In the arithmetic presentation of PS §§2, 7 and 9, fix the cap interval $[l,u]$ of width $T$ and a list of $m$ real coordinates. Complex lists use two real coordinates per entry. At birth one, use $g_t=e^t\operatorname{Id}$ on **labels**. The Maxwell fixed locus consists of states whose tensor powers are invariant under mixing copies by all finite orthogonal changes, or all finite unitary changes in the complex case. For every such state $x$ in the completed pad and all real $t,v$, prove
$$
 D(g_t x,g_v x)=mT\log\!\left(\sqrt{e^{2t}+e^{2v}}/e^t\right).
$$
Use the directed defect of PS (X.5), extended by the supremum of finite tests. No localization of $x$ is assumed. The zero-width and empty-list cases give zero. Coordinates, band sizes, powers and precision requests range over the numbers of the model. The proof is to use fixed arithmetic tables and numerical induction in the PA interpretation of PS. No uniform external standardness of a dimension or accuracy is assumed.

The application is the unchanged primitive recursive numerical sentence and bound of PS §1. Check also the speed, upper projection, heat, clipping and band estimates actually used in the proof. Preserve the distinction between lengths on localized points and defects on general states, and between pad identities and finite restriction bounds. Identify any impact on the later tagged PA articles and the related odd zeta texts.

## Trust boundary and status

* [The companion](maxwell-pa.tex) gives an ordinary mathematical proof in the project's arithmetic interpretation. The sole non-elementary inputs are earlier arguments in PS. The proof uses no later consequence of the disputed extension. The two further archives cited in the companion are provenance. No unpublished assertion from either is assumed.
* This supplement covers PA. The preceding work on the $I\Sigma_1$ and odd zeta manuscripts gives provenance. Their own release and verification records govern the status of those arguments.
* [Verification and findings](README.md) and [cumulative notes](RESEARCH.md) identify the proof checks, source boundaries, examples and superseded versions. No program certifies an infinite inequality. The local builds and finite controls are reproducibility checks.
* The intended co-release is [the full revised source](../../../releases/v1.28.0/schanuel.tex) and [the companion](../../../releases/v1.28.0/maxwell-pa.tex), each with its PDF. This directory is `research/odd-zeta/protocol-energy/`. It describes the checked mathematical texts. The release log and tag identify the actual publication state. The previous tag remains unchanged.
