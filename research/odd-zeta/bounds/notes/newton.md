# A direct second proof of the finite determinant estimate

17 December 2026 UTC. This is an arithmetic cross-check of the interpolation step, applicable with the same constants when the grid origins vary with the cyclotomic value.

Use $s=2^{u_0}$ and let $u_i$, $0\le i\le d$, be integer lifts of the chosen distinct cyclotomic residues modulo $2^\ell$. Write $c_i\in\mathbf Z^k$ for arbitrary lifts of the corresponding translation origins. The weighted lower set of exponent tuples is
$$
  D=\{(i,j):i+\textstyle\sum_{n\in J} n j_n\le d\}.
$$
Use increasing lexicographic order, with $i$ first. For each tuple use the row at the point $(u_i,c_i+s j)$, available by multiplication on the left by a translation. This specifies exactly $\#D=q_*$ rows.

Replace the monomial column with label $(i,j)$ by
$$
  \prod_{a<i}(T-u_a)
   \prod_{n\in J}\prod_{b<j_n}(Z_n-c_{i,n}-s b).
$$
Every nonleading term is lower coordinatewise, hence lies in $D$ and precedes the monomial. This is a unitriangular change over the integers. An earlier row has a smaller cyclotomic index or the same index and a smaller entry in the first unequal translation coordinate. In either case the displayed product vanishes. Each diagonal entry equals
$$
        \prod_{a<i}(u_i-u_a)
                   \prod_{n\in J}s^{j_n}j_n! .
$$
Its 2-valuation is at most $i\ell+\sum_n j_n(u_0+\lceil\log_2(d+1)\rceil)\le A_*$. Multiplying gives the required $v_*$ bound and proves it without computing a determinant or searching over row subsets. It also proves the $k=0$ case. This argument applies to unequal origins with no control on their bit lengths.

## Optional diagnostic

The arithmetic checks in [finite.py](../checks/finite.py) are independent of the main proof. From this subarchive run `python3 checks/finite.py` and compare with [finite.txt](../checks/finite.txt). The run on 2026-12-17 used Python 3.9.6 and only its standard library. SHA-256 digests are `2016404a129910bb6c3c4f6de0148c5b8b569b90ae946ed223630dbe16e67cb4` for the program and `f73f200e6f876011cb30d7b51f5af478ee4de106db5609274175b29939c654e5` for the output.

The first test checks the conjugation identity at moduli 4, 8 and 16 on individual basis inputs for the winding labels and for the translation cocycle. A sign error is detected in 5,376 cases. Omitting the center fails in 896. The second test runs over all vectors of eight residues modulo 4 with sum 2 modulo 4. For each it checks the proposed valuations through odd weight 17. This is a test of congruences only and makes no claim of Galois realizability for arbitrary vectors. The Vandermonde checks then use valuation-two entries $4n$, including the negative test of a duplicated row. The last test verifies literal determinants by exact integer elimination in five small cases, including an empty translation list and origins varying by squares. These examples cannot certify the general statement. The proofs in the manuscript and above apply at arbitrary sizes.

