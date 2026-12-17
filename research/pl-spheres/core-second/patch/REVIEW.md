# Second analytic review of joined draft 01

17 December 2026 UTC. This is a scoped author-project rereading under Protocol A. The [original C04 and A4 findings](../RESEARCH.md) stand as written for those files, with [manifest](../SHA256SUMS) SHA-256 `2b64d9afe43f8387f23b77cac72319da4d678ecff11a3849b4efe4173774c63c`. Here I check the changes to those statements and to their uses. My conclusion concerns the analytic dependencies at the named applications only.

## CS-J1 · source comparison

I checked the [joined manuscript](../../join/drafts/01/pl-spheres.tex), SHA-256 `0d22236a854a56b16e18541de1a4716c9d00e4b4000c97f85462dc3dc4038644` against the [section map](../../join/drafts/01/pl-spheres.tsv), SHA-256 `45e3503eff94923ced329ab33b8c7b0a25a78acb584b817c2bfc6b7e9fa78079` and [joined list](../../join/drafts/01/SHA256SUMS), SHA-256 `b152c38188115f665ff4cf5a40b3fae2b1c65f93c04c2bf8454acfdd9ea98260`. I read the [changes](../../join/drafts/01/revisions.py) and compared the actual assembled ranges. The accompanying [reader](compare.py) uses the files on disk directly. It checks the list digests and listed contents, compares the 42 joined ranges with their indicated hashes and 27 source hashes with the original C04 and A4 copies, and reports the actual differing runs after terminal newline normalization. The marker for each run uses the preceding section marker and the line numbers of the assembled file. The [result](compare.txt) is independent of the assembly routine. There are no other nontrivial changes to the compared analytic parts. The transfer attribution and the third-dimension conclusion pointing to the higher-dimensional proof introduce no new analytic requirement. I used the proofs in the original drafts and their edits. No external mathematical result is inferred from an added attribution.

## CS-J2 · statements and scope

* Lines 749–757, 1072–1076 and 1638–1644 address CS-05a. The Fourier estimates use the convergent series for the exchange of two derivatives for uniform control in dimensions two and three. The parabolic and continuation statements stay in those dimensions. The local curvature variation in a moving frame remains valid in any fixed dimension. The four-dimensional calculation at lines 3815–3986 only uses that differential identity and local smooth bounds. Its fixed-parameter checks in [CS-08](../harnack.md) and [CS-10](../diagnostics.md) still apply. In particular the time connection correction of order $N^{-1}$ cannot simply be discarded in the Hessian of the potential of size $N$.
* Lines 1171–1172 and 1371–1373 make the curvature and density comparisons explicitly local in dimension at least two, including compact segment buffers for the weak inequalities. This agrees with the use of the Riccati inequality and the support argument in [CS-04](../toolkit.md). At lines 5025–5250 the cutoff away from the singular center and the estimates excluding exit across either chosen section supply those buffers for the segment families of interest. The shell integrals require comparison only on these families. The same applies to polar volume transfer at lines 1781–1795. The new attribution at lines 1543–1546 leaves the proof of the initial derivative estimate unchanged. In particular the absence of a duration lower bound at lines 6208–6222 follows from using the constant temporal cutoff at lines 1620–1623. This step also has an explicit occurrence in the continuation proof at lines 1648–1652.
* Lines 1759–1766 now require completeness of the reference metric in CS-01. With the same spatial manifold at both times, a sequence Cauchy for $g(t)\ge c g(0)$ has a limit at zero and converges to it at $t$ by local equivalence. For $|\operatorname{Ric}|\le K$ on the entire intervening product, integration on fixed tangent vectors gives $g(t)\ge e^{-2K|t|}g(0)$. Nonnegative Ricci suffices backwards with $c=1$. The stationary open-ball counterexample in [CS-01](../pointed.md) is excluded. I read “whole slice” and “global bound on a slab” as requiring a common product with the entire reference manifold for propagation in time. To remove any ambiguity for partial flows I suggested adding **In these completeness assertions the slab is a product with the whole time-zero manifold.** For a limit given only on smaller products, a finite available slice can itself be a proper open subset of the complete time-zero manifold. Zero curvature there does not prevent incompleteness. No checked application propagates completeness in that situation.
* Lines 2006–2017 address both parts of CS-02. The test must pass and the source has the same dimension as the connected closed target. An embedding of the compact limit is then open by the inverse function theorem and closed by compactness. The equatorial lower-dimensional case has been removed. At lines 4785–4794 the tests concern finite jet approximations on a slightly larger compact region. For order $j$ on a metric pullback one requests at least order $j+1$ on its map. Co:pictures controls every prescribed finite order. Lines 6386 and 6565 concern three-manifold targets only.

## CS-J3 · application changes and first downstream check

At lines 4478–4486 the scalar bound at area one extends to each earlier product by the trace estimate, and $0\le\operatorname{Ric}\le Kg$ bounds the diameter at time $t\in[-A,0]$ by $e^{KA}\operatorname{diam}_0$. This suffices for each fixed duration $A$. At zero the uniform diameter puts a full connected surface in the controlled radius. Its compact limit embeds onto the approximating surfaces by the same-dimensional open-and-closed argument. The time-independent maps on fixed earlier slabs thus cover the whole surface before applying the area and Poisson arguments. Nothing here requires a diameter bound uniform for all $A$.

At lines 6343–6352 the correction to seven derivatives resolves the issue in [CS-09](../applications.md). For a local chart map $F$ with pullback metric $h$ and target metric $g$,
\[
 \partial_{ij} F^\alpha
 = \Gamma^l_{ij}(h)\,\partial_l F^\alpha
 -\Gamma^\alpha_{\beta\gamma}(g)(F)
          \,\partial_i F^\beta\,\partial_j F^\gamma.
\]
Five differentiations demand six derivatives of $h$, fixed compact smooth bounds for $g$, and at most six previously controlled derivatives of $F$ on the right. Initially the metric comparison gives the first derivative bound. This suffices for six derivatives of a pullback of a target difference tending to zero. The shifted cylinder in earlier pieces uses the unchanged comparison on the original absolute times. Thus the weaker terminal condition supplies the stated local bounds without a new compactness assertion for varying cap maps.

The coding and extraction text, all positive, neighborhood, distance, standard and persistence arguments, the Harnack argument, and the smooth estimates in the main restart proof are unchanged apart from the recorded items. Their application checks in [CS-09](../applications.md) continue to apply on those precise hypotheses. I find no further required analytic correction in the checked uses. The one explicit whole-product sentence above is a suggested clarification. This reading leaves the surrounding topology, surgery inputs and global arithmetic argument to their respective checks.

## Replay

From this directory run

```sh
shasum -a 256 -c SHA256SUMS
python3 -I -B compare.py | cmp - compare.txt
python3 -I -B -O compare.py | cmp - compare.txt
python3 -I -B compare.py --show
```

The last command displays the changed lines for direct reading. No analytic implication relies on a machine computation.

