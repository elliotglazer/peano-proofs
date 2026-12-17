# Integer data for the last comparison

Edited mathematical working note, 17 December 2026. The construction is for Theorem 1.5 of [the article](../prime-gaps-156-pa.pdf). The [six arrays](../data/numbers.json) encode numerical parameters of [Jihao Liu's sixth version](https://jihaoliu.org/abs/2612.0029v6/) in a different order and representation. See [the encoder](../../../scripts/prime-gaps-156/numbers156.py) and [the final calculation](../../../scripts/prime-gaps-156/offline156.py).

## Which entries are independent

1. The scalar parameters give the dimensions and denominators. The next arrays give shifts, weights, upper endpoints, exponents, words and three lists of profile coefficients. For the quadratic forms take the lower triangle including the diagonal of the symmetric matrix of order 98, then the strict lower triangle of the alternating matrix of order 48. In this order, reversing the row and column has sign $+1$ and $-1$, respectively. We check the other half against the original before discarding it.
2. The inner price equals one on much of the domain. Write its excess above $10^{18}$ in the first 3189 positions as a list of zero-based indices and values, then append 288 zeros to the restored vector. For the outer price begin with 3190 zeros and append the 287 prefix prices. Thus no second copy of that vector is needed. Each prefix has 82 integer weights, many of which vanish. Store its nonzero coordinates.
3. The first three masses have fixed parameters $999,2199,2760$. Subsequent masses have a nonempty list of bins. The last atom with probability $1/125$ enters after the normalization of these 338 masses.
4. Use the three original residual rows with first arguments $86,87,88$ and the **two replacements** at $90,93$. The order of the six scalars is $A,Z,R,e$, upper price in units of $10^{-4}$, and the extra coefficient in units of $10^{-12}$. Keep the short coefficients by bin and the marks by tuple. A negative singleton $[-j]$ denotes the common mark for length $j>4$, distinct from the empty mark and every actual bin. The older two rows would give the wrong residual comparison. They are absent from these arrays.
5. The five ellipsoid matrices of order 13 use the same triangular convention as the first symmetric matrix. They occur in the order of the three direct quantities $m_B,m_C,m_{BC}$ and the two erased quantities.
6. For the 24- and 28-node rules each row has four binary64 numbers. Record a number as $[r,s]$ meaning $r2^{-s}$, in lowest terms. The two pairs give the node and weight as sums. It is important to retain both parts of both values. The independent rational isolations then test the root and the weight at the same time.

The representation includes only integers and finite lists. The two inverse tests have different purposes. Decoding an encoding must recover all the selected parameters of the pinned verification file. Encoding a decoding has to give the exact saved byte string, including ordering. The latter test alone could not detect using the wrong original parameter in both places.

## Summing before the last ceiling

Use integers in units of $10^{-18}$. Multiply the left endpoint of the cross term and the right endpoints of the two costs by their prices as appropriate **before** summing and rounding outwards. Their difference is $955507995706169844$. The norm has upper endpoint $999999664309128360$.

With multiplicity one at zero and two at all other retained indices let $l,h$ be the two signed sums. For a given index add every nonnegative radius from both parts, multiply the sum by $11/10$ and add $10^{-12}$. Multiply this entire budget by the same multiplicity. In particular the additive charge occurs 511 times. For the three sums rounded upwards separately I get

$$
-45038951833186840,\quad -759231783144,\quad 16087628109819.
$$

The omitted terms cost at most $922858\cdot 10^6$ in these units, including the aliases. Adding the three numbers and this cost to the norm gives $954976963730268195$. Subtract this and the three losses of §17 from the first number to obtain $72944011408252$. Charging only the Cauchy bound instead for the radial tail decreases the answer by $(2734607-922858)10^6$, leaving $71132262408252$.

The interval endpoints, maxima and moment bounds used here are inputs. Recomputing them requires the [extended calculation](../COMPUTATIONS.md). The smaller reproduction tests check the arithmetic from them, including all 512 signed rows. A positive margin from an unenclosed row would give no such proof.

## A directed test for the powers

For one total frequency let $t$ be either the stored maximum background modulus or its stored sum with the background error. These are binary64 numbers and so determine exact dyadics. For a word of length $d$ the two exponents required in the positive estimates are $33-d$ and $34-d$. For a fixed $t$ the union has only twelve possible members $k=23,\ldots,34$. Compute $v=t^k$ by exact rational multiplication. For $\delta=10^{-13}$ use

$$
 A_k=\min\{x\in\mathrm{binary64}: x\ge(1-\delta)v\},\qquad
 B_k=\max\{x\in\mathrm{binary64}: x\le(1+\delta)v\}.
$$

To obtain $A_k$, round the exact endpoint to nearest, compare the result as a rational with the desired endpoint and, if too small, advance one representable number. Reverse the directions for $B_k$. Check both rational comparisons again. These are **inward** roundings. An outward interval could accept a number just too far from the true power. In the other direction, a computed binary64 value $a$ satisfying the desired relative inequality must belong to this inward interval by maximality of its two bounds.

The word lists can lead to a vector call using a different implementation from a scalar call or a short array of twelve powers. The [extended comparison](../../../scripts/prime-gaps-156/contraction156.py) evaluates both exponents in their original arrays of 30596 word lengths, at all four full orderings. Each entry must belong to the interval of its own exponent. Thus there are $2\cdot256\cdot12=6144$ basic comparisons and $2\cdot256\cdot4\cdot2\cdot30596=125321216$ vector comparisons. The test concerns the arithmetic run with the specified libraries. It proves no universal claim about the accuracy of an implementation of powers on arbitrary arguments. Error in the stored base itself is propagated separately with multiplicity $k$ in Appendix L.
