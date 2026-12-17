# DG-C. Exact finite diagnostics

17 December 2026. These checks test conventions in [projection.tex](../projection.tex) and [diagonal.tex](../diagonal.tex), versions DG-V2. They establish no universal claim. All asserted theorems have paper proofs. Use Python 3.9.6, standard library, from this directory.

```sh
python3 finite.py | diff -u finite.log -
```

The program [finite.py](finite.py) and [expected text](finite.log) have SHA-256 `a3daa0c8fd440bdec757327750bcc654b7567560e104fdb7c6e5afd64716974f` and `3e8f037b25bbb69f8d9b3a4b9543ec6a486126d6c13e592c5c66449f0bd007c1` respectively. All calculations use integers, tuples and comparisons. Failed tests raise an exception even with optimization. To detect a crash when replaying with a pipeline, also check that the process exits successfully or enable `pipefail`.

## DG-C1. Ordered duplication

Start with root 0 and competitors $1,\dots,m-1$ for $m=3,4,5$. Literally erase factors at a processed $t$, and double every other factor into the two conjugate placements for that coordinate. After each round check that precisely the intended source letters remain. The final words have distinct count $2^{2^{m-1}-1}$ and each contains exactly one 0, because every insertion preserves all earlier symbols in order. Reverse by deleting all largest letters and checking each pair has exactly one such letter. This gives the independent conjugation check in DG-F1. The query order on each branch is the recursive sibling order from the paper. After each split check the number of answers and finally check singletons. For the largest first letter, coordinate 2 in zero-based numbering takes all $m$ values over that branch, so replacing proper trees by rectangles missing one value at each coordinate would not justify the proof.

## DG-C2. Phases

Use the uniform law $x+y+z=1$ on $\mathbb Z/3$. For $\chi(u)=\exp(2\pi i u/3)$ the three input characters $\chi^a,\chi^b,\chi^c$ have joining zero unless $a=b=c$, when it is $\chi(a)$. The test counts the exponents for all 27 triples and compares to either the three equal multiplicities or a point mass, using $1+\chi(1)+\chi(2)=0$. For the first character, $M_z$ has exponent $1-z$ and $R_z\bar\chi$ has exponent $-1+x+y$. The wrong exponent $1+x+y$ fails pointwise. This checks the inner product convention of `dg:actions`.

## DG-C3. Why the assumptions matter

In the law $xyz=1$ with $x,y$ independent uniform on the permutation group of three symbols, every pair is independent. The slice $A_t$ uses the parameter $6\mathbf1_{y=t}$ and maps functions of $x$ to functions of $z$ by a permutation. Thus $A_s^*A_t$ reindexes by $x\mapsto xst^{-1}$. Comparing compositions for $s$ the identity detects 108 disagreements in 216 triples of indices. Proper independence alone would not give `dg:commute`. No stationarity of an extension is assumed in this example. In contrast, `dg:perfect` needs no stationarity. The separate dimension test checks every positive tuple with entries at most six at $m=3,4,5$ against the inequalities of `dg:compress`. For $m=2$, $(2,2)$ survives, as the exponent $m-2$ in the proof predicts.

