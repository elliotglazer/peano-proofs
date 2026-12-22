# The order of six-chromatic unit-distance graphs

[Paper](../../releases/v1.49.0/double.pdf) · [TeX](../../releases/v1.49.0/double.tex) · [Claims and applications](PROJECT.md) · [Checks](CHECKS.md) · [Research notes](RESEARCH.md)

Let $n_6$ be the least number of vertices in a six-chromatic unit-distance graph in the plane. [Corollary 2](../../releases/v1.49.0/double.pdf#page=2) gives

$$87\le n_6<2^{2^{2^{42}}}.$$

The lower bound follows from two statements about the **same vertex set**. Count all pairs at distance one, even when the graph omits edges.

* [Proposition 38](../../releases/v1.49.0/double.pdf#page=62) gives a five-colouring if there are at most 467 such pairs. Its proof starts on [page 45](../../releases/v1.49.0/double.pdf#page=45).
* [Theorem 39](../../releases/v1.49.0/double.pdf#page=65) gives at most $5n+37$ such pairs on $n\le86$ points. At $n=86$ this is 467.

The [finite construction](../../releases/v1.49.0/double.pdf#page=2) proves the upper bound. The [generator](../hn-459/generate.py) describes an explicit finite search space. The bound does not give the order of a smallest example, and no example on 87 points is asserted.

For dimensions $d\ge16$, [Corollary 18](../../releases/v1.49.0/double.pdf#page=32) gives a rational graph requiring more than $2^{d-9}$ colours on fewer than $2^{2^{7d^2}}$ vertices. [Theorem 25](../../releases/v1.49.0/double.pdf#page=39) gives twenty further numerical thresholds.

The article in `public-v1.49.0` and `hn-bounds-v1.4.0` replaces the two previous main texts. The construction, colouring and distance drafts under `research/` are source material for this one paper.
