# Algebraic lifting of one common denominator direction

Original mathematical note, 18 December 2026. This is a working argument for the geometry module. The rational short-vector theorem is an input here. The note addresses the bounded-degree step and can be read without assuming that the rational theorem has been proved.

## What the determinant requires

Choose finitely many nonzero functions on finite covers of a rational germ field E, evaluated in a common extension J of a point field F. At a place u of J above w of F above p, use the absolute value extending the conventional one on the rationals. Write v for the valuation with v(p) = 1. A rational derivation D with values in the evaluation field has a unique extension to the algebraic covers by implicit differentiation.

Suppose Df/f − λ ord_p(f)/p is integral on a suitable finite list of functions f of E, with a common λ at this prime. We want several derivations at once. The needed conclusion at u is that all their logarithmic columns lie in an integral lattice plus p^{-1} times one vector, and that this vector vanishes in the residue field if all the local logarithmic arguments are units. This costs at most e_w in the determinant at contact and at most e_w−1 otherwise. A saving of one step in J alone would give only 1/e(u/w) in F. The determinant itself, in the local model frame, must be an F-element up to a J-unit. This is the reason for keeping track of an ordinary volume frame downstairs throughout.

## Critical roots and conditioning

The local comparison of logarithmic differentials in OpenAI §8 uses 0 and the roots of P' when P is the minimal polynomial of t. Work simultaneously with all roots, before selecting a place. Choose α from this set at minimum distance from t and put b=t−α. Write P(α+T)=∑c_i T^i and C_i=c_i b^i/(P'(t)b), omitting zero terms. Then ∑C_i=0 and ∑ i C_i=1. For p>deg(P), the C_i are integral. Indeed expand P'(t+bT)/P'(t) as a product of linear polynomials with constant 1 and slope b/(t−β) for roots β of P'. Integrate with zero constant and translate by −1. At infinity each factor has coefficient sum ≤2, so a bound 2^{2deg(P)} suffices after the translation. At a small p use max |1/j|_p instead.

Differentiation gives

    dlog b = −∑ C_i dlog c_i
    dlog t = (α/t) dlog α + (b/t) dlog b

with the first term omitted when α=0. All right-hand logarithmic arguments live in E(α), hence have degree strictly below that of t. At p larger than [J:Q], the normalized valuations reduced in the residue field satisfy the same formulas. For the first, reduce ∑ C_i v(C_i)=0. Each term vanishes separately because a unit has valuation zero. Then expand v(C_i)=v(c_i)+i v(b)−v(P'(t)b) and cancel using the two sums. For the second identity, reduce the terms with coefficients α/t, b/t. Their sum is one and a nonzero residue requires the numerator to have the valuation of t. Thus exactly the same coefficients extend the linear valuation relation through every step.

## From a residue to a full congruence

The congruences p·Dt/t ≡ λ v(t) in the residue field alone would fail to give collinearity modulo p at ramified places. There are two useful proofs.

* For a simultaneous choice of basis vectors, at each p use a vector with λ a unit, if one exists. Subtract integral multiples to kill the other λ modulo p. The corrected vectors have integral rational logarithmic derivatives on the whole list, and hence integral derivatives upstairs by the bounded-coefficient identity. No division by a uniformizer is involved.
* Equivalently, at a chosen place use one coefficient matrix A for all D. The vector of logarithmic derivatives is congruent to λ/p times A·(ord_p f)_f modulo integral vectors. Thus the vector A·(ord_p f)_f itself works for all D even before checking the residue-field property.

The second proof will be used in the paper. A stronger statement using a tame Euler logarithm also works by applying it to ∑C_i=0, but would require defining and justifying that logarithm. No such operation is used here.

## Rationalizing the germ

For each affine coordinate x_i take the coefficient list of its individual monic minimal polynomial over the internal rationals. This gives rational z of height O(H) by symmetric evaluation. Take an exact relation-field presentation of z. Split the lifted polynomials and a primitive polynomial for K together. Extend evaluation to the splitting field by a single primitive element. The actual x_i and primitive element of K appear among the evaluated roots, so their index list is a code in the base model. This embeds K(X) in the splitting field by genericity. Characteristic zero then gives surjectivity on tangent spaces after scalar extension. The column minors are computed on ordinary coordinates of X and belong to the point field up to the common extension. It is enough to have the chosen vectors defined in a further extension provided the valuation saving is first proved on an F-frame as explained above.

### Caution on the point field

The last clause requires care. For arbitrary vectors defined over the larger field, the determinant might not descend to F. For the actual derivative columns it does. Each chosen x_i is a root of its own separable polynomial over E whose coefficients evaluate in the rational ground field. Differentiating that polynomial places D x_i in the field generated over those rationals by x_i, contained in F. The K-constants have zero derivative. Thus the columns on X and their ordinary frame determinants are over F exactly.
