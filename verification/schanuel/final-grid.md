# PS-G22. Final assembly check of §9

This author check continues PS-G00–21. Line numbers refer to the
assembled TeX. The section digest uses the section heading through
the closing sentence with one final LF.

| Text | SHA-256 |
| --- | --- |
| Assembly | `a13255a1c08f6edb53e0cef779db380ad133ffc184d2005e08f124cf287f2fb1` |
| §9 in the assembly | `5d0ab48596b0406f7ceb897b0695ec513f99b360d3bcd70eb2ed0adc660bc989` |
| Final source module including the trailing blank line | `1080a23eb2bdaed0e663bc173e1a5d30210678d2cd20c0b6a95d9ac233ed9e3f` |
| Earlier §9 reviewed in PS-G00 | `129949319bcf7f6bded76d4aaea40bb0b53ccb19c96850312289526634aca1ad` |
| Earlier verification record | `dc3c4693b0301e9f93776f69eefc7e351ceb126e2c38f2b5d703b425c737d823` |

Comparison of the entire section gave just two changes. I used the
earlier reading for identical text and rechecked the changes in the
assembly together with the affected calculations.

**PS-G22a. Path placement, lines 12818–12822.** The distinguished
pair tracks the conjugate activation at $(0,1)$ and the original at
$(1,0)$ in that order. Each extension of lines 11273–11350 adds one edge. With
$d=10(P+2)$ extensions on each side, the initial weight-one path
has first coordinates $-d$ through $1+d$. Any ancestor needed for
the square $[-P,P]^2$ differs in first coordinate by at most $2P+2$
from the desired vertex, by the consecutive-pair construction at
11842–11876. Thus the path includes both the ancestors and their
reflections. Its $p+1$ edges and $p+2$ vertices with $p=2d$ fit
the preliminary exponential at 12855–12871. The heat depth after
the first row is at most $mp$, and the accumulated shift is below
$1/8$ since $1+p(m+2)<8(p+1)(m+4)$. The placements therefore
preserve the orientation, width and error counts used for the two
initial weights, the $2+12P$ resolving radius, and the ordered
adjacent pairs in §§12 and 19.

**PS-G22b. Auxiliary exponent, lines 13195–13209.** For
$a'=1/(100v^3)$ the lower endpoint and width are both $1/(200v^3)$.
Use $v'\ge200v^3$ for this local application of the midpoint estimate,
requiring $m\ge100(v')^3$ and $r\ge2^{v'}$ along with $m\le r^{1/4}$.
Then $\log(v')/r<1/(3mv')$ and the envelope decrease is at most
$v'(4P+1)/m$. The finer tolerance covers the requested $1/(100v^3)$.
This is one auxiliary application on the same grid. Its exponent
exceeds $a'/4$, giving the weaker contractions used for the common
frames at 13276–13318. It contributes no packet tests. The polynomial
size increase fits the additional list at 13584–13616.

**PS-G22c. Consumers.** The larger lower requirement enters the
flag bound before fixing the subdivision in §§14 and 19
(17684–17697, 20988–21005). The maximum in §20 at 21215–21238
is taken after counting one midpoint. The choice
$r\ge2^{2^{m'}}$ permits $m'\le r^{1/4}$. The single selected
packet exponent still has $1-\beta\ge5\lambda/4$, which gives the
needed $\eta\ge\lambda$ after the tolerance and clipping at 19656–19665.
The revised statement in §15 at 17781–17797 uses the proved L3–L4
rules, including the actual covolume and its common twist correction.
The bridge comparison at 15851–15893 uses the determinant-one relative
gate after telescoping the complete conjugation, so the singular
low-rank term needs only the rank estimate as in PS-G16.

I found no unresolved issue in §9 or the uses above under the
interfaces of PS-G00. This assessment covers the section and those
applications. The other proofs have separate checks.
