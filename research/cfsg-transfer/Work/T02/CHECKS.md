# T02 sources and checks

## Scope and source locations

The proof is an ordinary mathematical argument with explicit uniform constructions in $I\Sigma_1$. Its premises are the finite interpretation and the indicated mathematical results of this project. There is no appeal to a recognition theorem assuming full CFSG. The checks below include independent calculations, with the new T02 chapters proved without relying on those examples.

The manuscript baseline for the earlier parts is $\mathtt{a353e318d13a88a08780c78c7e65853d8389bec6}$. For the versions of VI.1–16, T01 and this work used in the final assembly check see [SHA256SUMS](SHA256SUMS), with LF line endings and paths relative to this directory. The extra review [Review-05-07.md](Review-05-07.md) describes the revised scope of the field notation in VI.7 and the examples checked by [planes.py](planes.py).

| Local source | Use in these chapters |
|---|---|
| [I.1](../../OddOrder/01-arithmetic.tex), Theorem 1.4 and Corollary 1.7 | Bounded table operations, uniform induction, and minimization over a section list. |
| [I.2](../../OddOrder/02-solvable.tex), Lemmas 2.8–9, Theorem 2.12, Lemma 2.13, Theorems 2.14 and 2.16, Lemma 2.17, Corollary 2.19 and Theorem 2.22 | Elementary layers and Fitting self-centralization, Hall conjugacy, lifting, invariant Sylow groups, the four and the plane acting coprimely, normal complements and nilpotence. Transfer is expanded in the text. |
| [I.3](../../OddOrder/03-characters.tex), Lemmas 3.1–2, 3.6 and 3.11, Theorems 3.15 and 3.27 | Fields, roots, matrix ranks, cyclotomic arithmetic, ordinary degrees, simultaneous choice of the finite interpretation. |
| [I.4](../../OddOrder/04-uniqueness.tex#L241-L247), Lemma 4.4, and [I.11](../../OddOrder/11-conclusion.tex), Theorem 11.1 | The quadratic action argument uses the odd soluble $J$, normal $Q=O_3(J)$ and abelian $M$ normalized by $Q$. The normal $3'$-kernel has already been removed. |
| [II.12](../../Embedding/12-recognition.tex), Theorem 12.1, and [II.2](../../Embedding/02-models.tex#L709-L732), point stabilizer table | A proper strongly embedded subgroup in the simple $K$ with Sylow eights whose distinct conjugates meet trivially forces the projective group of order $504$. Its field and projective calculations are carried out on the marked action. |
| [III.8](../../RankTwo/08-four-recognition.tex), Lemmas 8.1 and 8.3, Theorem 8.10 | Projective tori, automorphisms and recognition of the simple subgroup with Sylow four. The relevant input is checked on that subgroup before the theorem is used. |
| [VI.1](../../Abelian/01-reduction.tex), Proposition 1.3 and [VI.2](../../Abelian/02-eight.tex), ascent and seven points | The initial local shape, section coding, and transitivity from an actual marked centralizer. The later local recognition theorem of VI.1 is never an input. |
| [VI.11](../../Abelian/11-columns.tex), Lemma 11.1, and [VI.12](../../Abelian/12-short.tex), results 12.1–5 | Simultaneous field labels and $g\mid r$, the three lines, their product and normalizer, and the index alternative for primes satisfying the field test. |
| [T01 rotation](../T01/01-rotation.tex) and [characteristic](../T01/02-characteristic.tex) | The plane and minimal normal subgroup lemmas, fixed subgroup proposition, rotation, characteristic, outside-image and reality results. Their VI.11–14 and IV.2 inputs are checked in [the T01 review](Review-T01.md). |
| [T01 index](../T01/03-order.tex) and [action](../T01/04-action.tex) | Theorems t01:order, t01:action and Proposition t01:centralizers at the strictly smaller $K$ with trivial field group. The cube count is derived again in T02 without assuming the twist or a model. |

The development references are the projective notes [12](../../HighRank/projective/12-free.md), [13](../../HighRank/projective/13-all-short.md), [16](../../HighRank/projective/16-fixed.md), [17](../../HighRank/projective/17-normalizer.md), [18](../../HighRank/projective/18-fusion.md) and [19](../../HighRank/projective/19-rank-two.md). They motivate the split torus, fixed subgroup and action arguments. The TeX chapters supply the proofs, including the new Sylow argument before growth, the uniform three-part transfer and the explicit splitting procedure for the ordered-pair matrix. No additional external result is required by this row.

## Checks on the proof

1. In [01-torus](01-torus.tex) the rotation modulo the odd kernel might lift, after inversion, to $c^{-1}\gamma$ with $\gamma$ of order three. The additive trace onto the index-three fixed field shows that the translation factor is removable, leaving incompatible centralizer two-parts. When the field stabilizer of a torus subgroup is nontrivial, the proof uses only $C_D(F)\cap L_i=1$. The stronger assertion $C_D(F)=1$ is not available there. The two sign spaces each have dimension at most one by commuting the lifts with $t$ in the inner factor. The auxiliary prime comes from a Möbius product with numerator and denominator at most $3^{f^2}$. The two-adic valuation vanishes and the primes with smaller multiplicative order together contribute a divisor of $f$.
2. [02-subfield](02-subfield.tex) minimizes among marked sections of the original group, including the original table. For a table of order $m$ the candidate subgroup and kernel pairs number at most $3^m$. On a table of order $k$ one tests markings by at most $k^k$ possible maps after comparing sizes. Quotient identifications, inverse images and centralizers are computed on these tables. In the composite case, $V_0\ne1$ later puts the image of $C_A(B)$ in the simple $K$ by the displacement bijection and normality. The order-three test in [04-fusion](04-fusion.tex) retains the whole residual field factor in $D/B$. At prime $f=3$ the actual Sylow three-subgroups of $D/B$ have order 27 with elements of order nine, ruling out an elementary abelian group of order 27. No splitting of $D$ over $B$ is needed.
3. In the semilinear calculation a weighted sum of translates spans the full space by the polynomial root bound, even for a field element of order divisible by three. In the resulting fixed basis the trace kernel equals the image of $1-\beta$. This gives both fixed-coset lifting and the conjugacy of elements of the appropriate order in the coset $A\beta$. The central layers number at most the table order. Their cyclic weight fields require degree at most $n$ and the trace sums at most $f$ terms.
4. In [03-normalizers](03-normalizers.tex), the Sylow argument permits $U=M$ with $M$ possibly nonabelian. Only the upper bound for $|C_M(y)|$ is used for a lift of an order-three field action. If an automorphism sends $X$ outside $M$, the number of displacements is at least $q^{2m/3}$ in a subgroup of order at most $q^{m/3}$ with $m=1,2$. If $U>M$, the characteristic subgroup is instead the unique elementary abelian group of order $q^2$ in $U\Gamma_3$. This justifies transfer on an actual Sylow group before using any moving-degree estimate.
5. In [04-fusion](04-fusion.tex), the even-centralizer case transports only the assertion $O_{3'}(J)=1$, returning to the original $M$ before the quadratic action argument. Applying that argument to a newly chosen conjugate of $M$ would not give the desired inclusion in the original $N$. After the three-part has gone, one moving degree already limits the orbit count to $1+jq^3$ with $1\le j<q$ and $j\equiv1\bmod(q+1)$.
6. In [05-orbit](05-orbit.tex), the matrix unit is well defined under transport by the equality of the two stabilizer characters. Reversal gives reciprocal coefficients. The sum $c$ has $c/n$ in $\mathbf Z[\zeta_\ell]$ by free $V$-orbits and $c\mapsto-2$ in $\mathbf F_\ell$, with $\ell>3$. Starting with the first nonzero basis image in each quotient, the invariant span of $v,Av$ either yields a root by a scalar comparison or contributes trace $c$ in dimension two. The latter cannot exhaust the zero-trace space. This gives a bounded splitting algorithm. The trace equation for the two eigenspaces first implies rationality of $c^2$, then integrality of $c^2/n^2$ by the monic relation. Coprime multiplicities divide a power of three after cancellation. This includes the two-part, yielding $v_2(x)=v_2(y)=2-v_2(1+3^j)$. The remaining ratios are ruled out by reduction, dimension and perfectness. Both the matrix size and the field degree are bounded by the group order in the application.

## Finite computations

I used CPython 3.12.16 and only its standard library for [check.py](check.py) and [review.py](review.py). Neither program reads an external data file. Run the following from this directory.

~~~
python -B -X utf8 check.py
python -B -X utf8 review.py
python -B -X utf8 ../T01/checks.py
~~~

The first command gave the following output. The independent signed-array replay and its negative tests are recorded in [Review-T01.md](Review-T01.md). The last command independently repeated T01's signed-divisor test and the polynomial identity checks described there.

~~~text
fixed quotients 168/7/6 1512/63/18
outer elements of order three 168 each centralizer 18
q=27 additive kernel=image 9 fixed 27 fixed killed 9 twisted lifts 729
orbital square coefficients 7 (two bases) and 0 (prime two)
odd f from 3 through 101, tested field-prime pairs 6
T02 checks passed, including invalid inputs
~~~

* The fields use $t^3-t-1$ in characteristics two and three. The first two lines examine the affine and full semilinear actions on the projective line over $\mathbf F_8$. The triples record group order, number of involutions and the order of the centralizer of a field generator. The test checks every outer element of order three in the group of order 1512. Inserting elements of order nine into a centralizer is rejected.
* The third line checks the additive trace in $\mathbf F_{27}$ and one illustrative instance of [T01's group law](../T01/05-law.tex) with $\sigma=9$. It checks the cocycle on all triples of last coordinates, both inverse products, the cubes and the Frobenius-fixed counts on all $27^3$ elements. The 729 elements giving lifts of order three coincide with the 729 displacements. Changing one central cocycle entry is rejected. This example does not assume that the putative simple group with $g=3$ exists.
* For the matrix transport, the nine-point semilinear action has an extending character in a nonperfect group, and the projective group of order 60 on six points uses a character of order two. They check the computation outside the exclusion hypotheses. The first coefficient remains seven after changing the basis by phases. Altering one directed entry without its reverse is rejected.
* For each odd $3\le f\le101$ and prime $\ell>3$ dividing both $f$ and $3^{2f}-3^f+1$, the arithmetic tests run through $1\le j\le3f$. Only $3f$ survives the numerical filters, and the invariant-line argument rules that out in the proof. For $(f,\ell)=(7,7)$ the choices $j=7,14,3$ are independently rejected by the residue, dimension and free-orbit checks.

## Assembly replay

I compiled a temporary report with the [Part VI preamble](../../Abelian/preamble.tex), VI.1–16, and the chapters in [README order](README.md). The following Python code generates the wrapper when run from an empty temporary directory with a relative path supplied to the transfer root. It writes only the wrapper in that directory.

~~~python
from pathlib import Path
import sys

root = Path(sys.argv[1])
base = root / "Abelian"
a = root / "Work" / "T01"
b = root / "Work" / "T02"
def take(folder, number):
    p, = folder.glob(f"{number:02d}-*.tex")
    return p.with_suffix("").as_posix()

chapters = [take(base, i) for i in range(1, 17)]
chapters += [take(a, 1), take(a, 2), take(b, 1)]
chapters += [take(a, i) for i in range(3, 6)]
chapters += [take(b, i) for i in range(2, 6)]
lines = [r"\documentclass[11pt,a4paper,oneside]{report}",
         r"\input{" + (base / "preamble").as_posix() + "}",
         r"\begin{document}"]
lines += [r"\input{" + p + "}" for p in chapters]
lines += [r"\end{document}"]
Path("assembled.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
~~~

Save the snippet as wrapper.py in the temporary directory. With the transfer root as a sibling named cfsg-transfer, the commands are

~~~
python -B -X utf8 wrapper.py ../cfsg-transfer
tectonic --only-cached --keep-logs assembled.tex
~~~

The last assembly used Tectonic 0.17.0+20260731 and completed successfully. Its 93 pages included the split torus in Chapter 19 on page 64 and the four subsequent T02 chapters on pages 82, 86, 89 and 92. Theorem 26.2 was on page 93. The build emitted a host Fontconfig diagnostic about the default configuration file. The TeX log contained no LaTeX warnings, missing characters, overfull or underfull boxes or reported TeX errors. The scratch pagination and numbering need not match a full volume with front matter.
