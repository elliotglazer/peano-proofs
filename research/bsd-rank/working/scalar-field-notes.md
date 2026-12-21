# Working notes on simultaneous scalar conditions

The local issue in the ordinary inputs (`teams/29/blocks-realization.tex`) is whether one can construct the finite coefficient data simultaneously. A forward map over each residue field would lose the ramified directions. All letters that have already been compared globally must retain their original coordinates.

## Why keep the vertical ring

For a fixed prime, choose the residue root giving the requested embedding after the Frobenius shift. Only the unramified polynomial is split by unit differences. One can now work in a single monic algebra of degree e with vertical uniformizer π. Write b for the lift to the horizontal scalar algebra. Its first digit has value g/e. The monic relation Q reduces to the pure power. Thus Q(b) and the station equation x have the same first-digit value g viewed at a strictly greater depth. Evaluation makes Q(b) divisible by x. The quotient is a unit. This gives the two factors of x and a map in the original integral basis even if the degree, prime or order exceeds every standard integer of the model.

For the order m test I first used m times the cost of cancelling a simple factor. The binomial expansion saves many digits. If a is the least integer at least H/g, only the terms with at least m copies of x in the expansion of the power m+a−1 can survive. The cofactor found this way is an ordinary multiplication matrix. At digit count k the equation stating that its product with the branch power is zero would hold for the zero matrix too. The proof must construct the equation through 2k and cancel only at the very end. The same construction establishes the tests through every requested smaller depth, with old variables identified.

The term on the previous diagonal of Pascal's triangle shows sharpness. At a prime dividing the coefficient the term can disappear. Sharpness is uniform over the primes. The finite tests found 81 cases where deleting the last digit changes the quotient.

## Two uses of extensions

The horizontal tower allows scalar lifts and a coherent choice of a valuation. It leaves a global array in its original number field. Enlarging the vertical field is a different operation. A branch of the smaller field becomes the product over the extending embeddings. Taking the intersection at the final precision already fails for the two embeddings of the square root of two. To prove the product identity I used one separating integer and applied the loss bound one factor at a time. Freeness over the smaller ring then turns the inclusion into equality by length. This avoids a normality assumption on either vertical field.

The last step uses horizontal division on compatible chains. Dividing arbitrary lifts and immediately taking their residues can discard the fractional precision of the denominator. One more stage followed by a power suffices, also at two. No choice of a quotient of an arbitrary center element by another center element is used. The manuscript ends at a list of ordinary local calculations. Additional counts of positions and degrees in the surrounding system still matter when it is charged.

## Computing the least precision

The old binomial expansion gave a cofactor by multiplying by an available large power of p. After the small-precision objection in F32 (`FINDINGS.md#f32`) I tried computing the inverse first. With β=π−b in the ramified component, expand (1−b/π)⁻ᵐ only through the first L terms, since bᴸ=0. At index i the denominator requires m+i powers of π, and each factor p in the binomial coefficient refunds e such powers. Taking the maximum of those deficits and rounding up in units of e gives a sufficient exponent N. An apparent problem was cancellation between two coefficients on the first surviving π layer. They have distinct horizontal values ig/e, so the first one cannot cancel. This proves necessity.

For a product one need only count how many initial p digits of the product of the cofactors vanish in the original basis. A surviving digit may come from any of the coordinates. Counting the single exponents and taking their maximum can underestimate the required number, while their sum can overestimate it. The proof (`scalar-field.pdf#page=10`) treats both effects.
