# Integer tests for unit distances

[Paper](../../releases/v1.12.0/packing.pdf) · [Source](../../releases/v1.12.0/packing.tex) · [Verification](../../verification/packing.md) · [Program](../../scripts/hn_packing.py)

Use Python 3.11 or later from the repository root. All checks use the standard library. For the size bounds and one illustrative planar coefficient, run

~~~sh
python -B scripts/hn_packing.py --planar
python -B scripts/hn_packing.py --weight 1 33554432 0
~~~

The [first output](planar-output.json) stores base-two exponents for Theorem 1 and Corollaries 2 and 8. It uses the inequality proved in the paper. It does not expand the five-colour test. The second command computes $m_{(33554432,0)}=667543$ for $u=1$. The three arguments are literal integers $u,w_1,w_2$. This lookup uses $p=2^{25}u^2$ and $D'=2^{22}pu$ in the planar formula for a single coefficient. In Corollary 8, $u$ itself is a power of two with more than four billion bits. The calculation there is a mathematical algorithm.

## Small inputs

~~~sh
python -B scripts/hn_packing.py --verify research/hn-packing/plane3.json --example
python -B scripts/hn_packing.py --verify research/hn-packing/spatial4.json --example
~~~

| Input | Assignments with first label fixed | Minimum agreement | Exact example |
| --- | ---: | ---: | --- |
| [Plane](plane3.json) | 729 | $1/11$ | [7 vertices, chromatic number 4](plane3-output.json) |
| [Three-space](spatial4.json) | 65,536 | $1/19$ | [9 vertices, chromatic number 5](spatial4-output.json) |

The verifier uses the sparse variant in §8.1. A file is one JSON object with exactly the following fields.

* **dimension**, **colours** and **u** give integers $d\ge2$, $k\ge1$, $u\ge1$. The verifier computes $p$ by rounding $2^{24}du^2$ up to a power of two. It puts $N=p\lceil128\sqrt d\,u\rceil$.
* **points** lists distinct integer vectors in $\{0,\ldots,N-1\}^d$. For a geometric interpretation divide each vector by $p$.
* **edges** lists triples of integers $[i,j,w]$. Each pair has distinct zero-based indices $0\le i<j$ and occurs once with $w>0$. Divide the weights by their sum. The displacement $z$ in unscaled coordinates must have $|z_a|\le p$ in each coordinate and $(|z|^2-p^2-d)^2\le4dp^2$.

A passing input has weighted agreement at least $253/(256u)$ in every labelling. The output gives the graph generator and bounds of Theorem 7. The optional example flag also verifies an entire induced graph on a subset of one radical box for $(d,k)=(2,3)$ or $(3,4)$. The integer input and the algebraic output are different configurations. The proof does not assert that every input has an exact realization with its own incidence pattern.

Use `--limit` to set the maximum number of assignments, `--output FILE` to write a new report and `--replay FILE` to compare it with an existing report. Exhausting the limit stops the check. The [general Fourier compiler](../hn-reflection/README.md) also accepts radial and labelled matrix inputs.
