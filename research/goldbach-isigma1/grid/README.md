# Primitive Dirichlet estimates in weak arithmetic

These records cover the local analytic implication. The premise is the absence of a Peano numerical record for the specific input polynomial $\Phi_d$. The conclusion is the bound in Theorem `gr:primitive` for a character of conductor $d$. The estimates require no numerical exclusion at another modulus. The proof of the arithmetic premise, the use of the bound on sums over denominators, and the numerical certificate for small integers have separate scopes.

* [TG-G01](notes/disk-route.md) is the original working argument for the finite-disk method and the record comparison. It includes the abandoned stronger selection requirements.
* [The first partial text](drafts/01-through-record.tex) stops at the transfer to zeros. [The first complete text](drafts/02-complete.tex) gives the primitive wave under uniform exclusion. [The localized version](drafts/03-conductor.tex) restricts the hypothesis to the input conductor, an important refinement for the conductor cutoff. [The edited text](drafts/04-edited.tex) gives the theta tail and the finite search for the ideal calculation more explicitly. [The uniform revision](drafts/05-uniform.tex) makes the contour constants and the finite boundary-mesh test explicit.
* [TG-G02–G13 and G21](checks/analytic.md) identify the claims and inputs, the verification argument, the version changes, and the computational checks of rational bounds. The checks are supplementary. The paper proves the needed estimates arithmetically.
* [TG-G14–20](checks/assembly.md) audit the induction transfer, cyclotomic restriction, closed numeral comparisons, prime certificates and the large-number application in the two initial assemblies.
* [Reproduction check](checks/primitive_bounds.py) and [recorded output](checks/primitive_bounds.out) use only the Python standard library. They require no build of a proof assistant.

The elementary numerical work and the derivation of the estimates are author checks. The reduction from the numerical exclusion hypothesis is separate from the proposed proof of that hypothesis.

## Later comparisons

* [TG-G22](checks/assembly.md) checks the integration of the contour supplement into the earlier text.
* [TG-G23](notes/mediants.md) gives a separate arithmetic improvement to the denominator estimate by mediants. It proves that $1.83195\sqrt N$ suffices for this approximation and supplies a minor frequency where $1.83193\sqrt N$ fails. The article uses $2\sqrt N$ and does not need this variant. The note links the exact diagnostic and its output.
* [TG-G24–28](checks/joined.md) compare the third assembly and the article, including the revised finite computation, all contours used at variable sizes, the new conductor hypothesis and the lower bound for ordered triples. [The supplementary checker](checks/segments.cpp) uses independent segmented prime tables and additions of indices. The comparison includes commands, outputs and four deliberate errors.

The earlier guide, through the paragraph before this supplement, had SHA-256 `7bbabe70ed5facf083eb05aa5fbdddbaa299febe2d079051ef249f1f328802e4`. The older receipts in this folder still refer to the versions identified in those receipts.
