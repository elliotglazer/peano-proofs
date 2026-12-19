# Recognition of the Tits group in arithmetic

[Manuscript](tits.tex) · [PDF](../Papers/tits.pdf) · [Code](tits.mjs) · [Recorded output](tits.txt) · [Earlier root test](../../B6/octagon.mjs) · [Root output](octagon.txt)

Theorem 1 gives the isomorphism to the test at tag 2, parameters $(16,0,2,1)$, from an involution centralizer satisfying Parrott's three conditions. These include the full centralizer quotient $F_{20}$ and a normal 2-core of order 512. The theorem makes no assertion that every surviving quasithin group has this centralizer. It is available as a replacement at a consumer that supplies all these hypotheses.

## The ordinary input and the arithmetic proof

The ordinary theorem used twice in the manuscript is David Parrott, [A characterization of the Tits’ simple group](https://doi.org/10.4153/CJM-1972-063-0), Canadian Journal of Mathematics 24 (1972), 672–685, [p. 672](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9EB07794EABCD1A9436737F54E73FCFE/S0008414X00037809a.pdf/div-class-title-a-characterization-of-the-tits-simple-group-div.pdf#page=1). The published statement was inspected. The hypotheses cover a finite even group, any indicated involution, the exact size and class condition on $J$, the Frobenius quotient of order 20, and fixed points in $J$ for a Sylow five. Searches by title and author found no published correction. The proof in the article has not been reproduced. The related [later criterion](../Tits-review/Extension.md) is independent of our deduction.

For $L$, orders $3,5,13,12$ exclude the odd-core alternative before simplicity has been proved. On an ordinary simple table, simplicity and noncentrality exclude it. Apply [Part V, Chapter 1](../../Double/01-transfer.tex#L155) with $b=10240$, a bound for the full centralizer. We have not enumerated all tables up to $(10240^2)!$.

## The finite calculations

From this directory with Node.js v24.24.0 run the following.

~~~text
node ../../B6/octagon.mjs
node tits.mjs
~~~

The first uses [the positive root calculation](../../B6/Octagon.md) at the [starting revision](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer). The second reads [the coefficient certificate](../../B4/data/half-certificate.json) and compares its entries, field, exponents and weights with the [smaller file](../../B6/half-data.json) used by the first. It verifies both SHA-256 digests after LF normalization. Each matrix key lists the ordered rows separated by commas. Each row has 26 bits. Only positions 0 through 25 are shifted.

A first approach was to take permutation signs on the class of 1755 involutions. All four signs were positive. Instead we compare the label of every return to the stabilizer with its generator parity. Every word giving the identity has parity zero by telescoping. Counting the matrices in the two parities without this check would leave independence of the word open. The order tests give the upper bound two on the abelianization without assuming perfection of the index-two subgroup.

Both runs completed. The second rejects a reversed diagonal, a wrong parity on a return, a wrong bit on a positive row, an incorrect kernel member and an incorrect product order. The separate calculations in [binary.py](../Tits-review/binary.py), [fold.py](../Tits-review/fold.py) and [centralizer.py](../Tits-review/centralizer.py) use the graph defining the 26-dimensional representation, polynomial products, and a different transversal. They confirm the upper bound, fixed generators and centralizer data. These checks support the finite calculations only. The external characterization enters through the bounded argument above.
