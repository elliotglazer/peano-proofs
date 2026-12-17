# Exact prefix checks for the planar six-colour construction

2026-12-15 UTC · finite negative controls, not a proof audit

Sources: [tagged scalar generator](../scripts/hn_double.py) at [v1.21.2](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/verification/editions.md#v1212), blob `11f13bdf01b774e0e8377141c38ece408184997f`; [tagged claim register](https://github.com/elliotglazer/astra-6-3-math/blob/hadwiger-nelson-v1.0.0/hadwiger-nelson/verification/double.md).

An independent integer-arithmetic implementation reconstructed the first (N) scalars in generator order. The table is for the induced unit-distance graph on their Cartesian square. Colour assignments were checked against every reconstructed edge.

| Scalars | Vertices | Edges | Triangles | Checked conclusion |
| ---: | ---: | ---: | ---: | --- |
| 31 | 961 | 902 | 48 | Reference census |
| 64 | 4,096 | 4,602 | 128 | Exactly 3 colours |
| 128 | 16,384 | 19,870 | 1,200 | Exactly 3 colours |
| 256 | 65,536 | 77,930 | 5,220 | At most 4 colours |
| 320 | 102,400 | 119,914 | 5,220 | At most 4 colours |

Triangles give the lower bound of 3. Three-colourability of the two larger prefixes was not settled. These prefixes do not test whether the full finite graph is six-chromatic, nor do they independently audit the proof.

## Reproduction

- Enumerate primitive rational radical vectors by the generator's total cost, then its denominator and stack order. The common denominators are 6, 12, 60, 420, 420 at the five cutoffs. The last scalar at cutoff 320 is −1−5√2.
- Square each numerator difference in the square-free radical basis using exact integer coefficients. Index scalar pairs by squared-difference key. Join against the complement to the common denominator squared to obtain exactly the unit edges. Use vertex index `Na+b` for zero-based scalar indices `a,b`.
- Colour by maximum saturation degree, then maximum remaining uncoloured degree, then smallest vertex index; choose the least positive unused colour. The counts at 128 are 8,561 / 7,254 / 569 and at 256 are 34,691 / 28,738 / 2,104 / 3.
- At 320 first contract the two tips of every pair of triangles sharing a base (an equality that would be necessary for three colours). There are 99,039 classes and no edge within a class. Index the classes by their least original vertex. The same greedy rule uses 54,182 / 43,215 / 1,636 / 6 classes in its four colours. A proper quotient colouring lifts to the original graph regardless of whether a four-colouring would otherwise be required to identify those tips.

## Release comparison

At the stated parameters (J+1400m+4=3675224216591647215455397868), strictly between (2^{91}) and (4×10^{27}<2^{92}). The new planar headline `2^(2^(2^92))` rounds the sharper existing `2^(2^(4×10^27))`; it does not improve it. The separate grid with bounded coefficient **bit length** has its own upper bound `2^(2^(2^93))`. No release files or proof claims are changed by this note.

## Closed-form four-colouring at 389 scalars

A separate exact replay gives **151,321 vertices, 199,140 undirected unit edges, and 64 signed unit directions** at cutoff 389. The last scalar is 5√2/3. For square-free radical coefficients xₐ and yₐ, including rational coefficients x₁ and y₁, define

    F(x,y) = 30(x₁ + x₂ + y₁) + 3(x₅ + x₆ + y₅ + y₆).
    Colour(x,y) = floor(F(x,y)) mod 4.

Up to independent coordinate signs and swap, the unit directions are:

| Representative | Possible step residues of F mod 4 |
| --- | --- |
| (1, 0) | 2 |
| (1/2, √3/2) | 1, 3 |
| (√2/2, √2/2) | 1, 3 |
| (1/3, 2√2/3) | 2 |
| (2/3, √5/3) | 1, 3 |
| (√3/3, √6/3) | 1, 3 |
| (4/5, 3/5) | 2 |
| ((4−√2)/6, (4+√2)/6) | 1, 3 |
| (7√2/10, √2/10) | 1, 3 |

In each case F of the step is an integer with nonzero residue. Floor commutes with adding that integer, so there is no monochromatic edge. The check needs no table of vertex colours.

For the replay scale each scalar by 420, group all ordered scalar pairs by the exact squared difference key h, record multiplicity m(h) and each distinct signed difference vector. Matching h with 420²−h gives the directions as Cartesian products of the corresponding vector sets. The sum of m(h)m(420²−h)/2 gives the undirected edge count. This independently reproduced the counts at 31 (using scale 6) and 320.

At cutoff 390 the next scalar is −(√2+√3)/3. The direction (−√2/3+√3/6, −1/6−√6/3) occurs, has exact squared norm 1, and changes F by −16. It invalidates **this formula**, not four-colourability of the 390-prefix. The replay gives 199,566 edges and 72 signed directions there. Neither check decides three-colourability at 389 or audits the full six-colour proof.
