# CG-08. Inputs to the prefix contradiction

This supplements [CG-07](checks.md) at [return.tex](return.tex)
`43133f91049a2c8dde96483d0ba6119a77a0414a5a18c49d7db05e64399bd841`.
The checks here concern the interfaces with the newer full modules.

* [markers.tex](../arity/markers.tex)
  `033851d35779f378c908da0a5e613c5d0c7bf4974172f00d86416e3ef1aba258`.
  The functions (M1) are real centered atom indicators on $B_q$
  with absolute value at most one. The list size is $|B_q|^m$,
  independent of $N$. The incident bound (M6) has one such fixed
  $\delta$, and the prefix and $\mu$ are unchanged across $N$.
* [amplify.tex](../leaves/amplify.tex)
  `370ef711306734fda2fbfb00217376a3c28179faf0b69910ae2b28cef25110d6`.
  At `leaf:common` use its list of $b$ coordinates and its distribution
  on subsets directly. Only the first-role centered test in (M1) is
  needed at the coupling. The separate inclusion and pairing bounds
  multiply to at least $\delta\beta^3/|\mathcal H|$, and each needed
  monomial test is asserted in the original law. The deterministic
  grid step is consistent with CG-07. In particular
  $\nu(S)x_k(1-x_k)=0$ forces the required conclusion for every
  $S$ of strictly positive mass, with no uniform lower bound on an
  individual subset mass needed. Taking a smaller $\beta$ preserves
  both inequalities. The default old chart has law $\tau$ with
  $\mu$ at each word. No incoming space common to different $N$ is
  required.
* [compact.tex](../arity/compact.tex)
  `7a929bb3f024518bb0118f305304597a201cba2816685cfd76f02d742677dcc9`.
  The closed grid and subsequence operations in `am:compact` include
  the finite law vectors used in CG-05 and the circle moments in the
  preceding item. The [prefix version](../arity/prefix.tex) remains
  as in CG-07.
* [ordered.tex](../ramsey/ordered.tex)
  `2a0f93905debe90c8fda4eb2b616adb387971951c1915c21b6026a9e49151d0e`
  and [translations.tex](../ramsey/translations.tex)
  `74460f915df02db58b4cda8ebf8f688829717dd9325ddb4cee7255034df74527`.
  Compared to their first full drafts these clarify nonnegative
  multiplicities, positive list sizes, uniform codes and common words
  inside a retained chart. CG-02 and CG-04 apply as recorded.

The implication remains unchanged. The upstream proofs themselves
have their own author and review records. The original manifest
before this supplement is [drafts/d3/components.sha256](drafts/d3/components.sha256)
`ce2b0ea8727598498401737e83667ec1666b5e39cb6c2d797bbfb4fd6abd6353`,
with paths relative to this directory.
