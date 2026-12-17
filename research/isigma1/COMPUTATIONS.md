# Finite checks and reproduction

[Proof inventory](CHECKS.md) · [Open review questions](REVIEW.md) · [Mathematical notes](RESEARCH.md) · [File manifest](SHA256SUMS)

## Reproduction

Run the following from this directory with Python 3.10 or later, using the standard library and assertions enabled. The first command checks the SHA-256 manifest, the file index, the component ranges, the source labels and the bibliography keys. The second also runs all fourteen diagnostic commands in [check.py](check.py).

~~~sh
python -B -X utf8 check.py
python -B -X utf8 check.py --examples
~~~

The results below were obtained with Python 3.14.7. The underlying scripts work on finite examples. Their use in this directory is diagnostic. There is no invocation of a program as a premise of either main theorem.

## ERH

| Program | Result | Scope |
| --- | --- | --- |
| [erh_lc.py](erh_lc.py) | The cubic $X^3-X^2-2X-8$ at $n=2$ gives $P_K(2)=8$, power-basis discriminant $2012$ and window $38654705664$. The rational field at $n=10$ gives $2520$. | Six examples exercise the norm, admissibility and binary representation. See the [individual commands and interpretation](checks/msat-computation.md). |
| [msat-orders.py](checks/msat-orders.py) | Eight order calculations, six norm tables through $31$ and two controls with enlargement omitted. | Tests local bases and the effect of working in a nonmaximal order. |
| [msat-irreducible.py](checks/msat-irreducible.py) | The two decisions agreed on 127 polynomials, of which 59 are irreducible. | Finite checks of the factor and lattice calculations. |
| [msat-demo.py](checks/msat-demo.py) | Eight test groups, including 10,400 comparisons on small windows. | Exercises the evaluator, its boundary cases and invalid inputs. A vacuously true universal predicate on a malformed string is distinguished from a valid instance. |
| [msat-extra.py](checks/msat-extra.py) | Among 780 monic polynomials, 446 were admissible. Independent norm calculations agreed at $n=2,5$. Omitting enlargement gave 13 errors at two and none at five. Of 524,287 binary words through length 18, 981 were canonical and 143 admissible. | Direct integrality and residue maps provide a separate calculation. Agreement at the second cutoff alone would have hidden the errors. |
| [dicross-check.py](checks/dicross-check.py) | Rail events, interval splits, packed radix and signed digits passed 11,988, 2,660, 15,625 and 4,802 cases. Altered rules failed in 3,996, 2,628, 14,344 and 3,234 cases respectively. | Finite identities in §11. The rank obstruction for arbitrary data still needs a mathematical review. |
| [erh_clock.py](erh_clock.py) | All 300 labelled-slot cases passed. Reversing the sign failed in 285 cases. Moving the restricted letter to the opposite end failed in all 300. | The ordered calculation uses five cells over the rings of integers modulo $4,9,23$. See the [scope and controls](checks/jfinal-interface.md). |

## Primitive Recursive Schanuel

The [trace calculation](schanuel_trace.py) passed 2,789 exact embedding counts and rejected three inputs with repeated roots. The [rational comparison](checks/qfinal-controls.py) agreed in 3,419 trials when supplied the trace program. It also checked seven specialized determinant identities and 1,500 numerical inequalities. The [numerical review](checks/qfinal-numerical.md) describes the parameter ranges, including the small formal examples below the cutoff in Lemma 25.4.

These tests do not search the full grid of Proposition 25.5, produce the threshold $L$ in Proposition 27.1 or compute the least constant of Corollary 27.2.

## Typesetting

The two sources are complete AMS article files with internal bibliographies. For example, with Tectonic and the required TeX packages available, compile in a separate directory containing copies of the sources.

~~~sh
tectonic --reruns 2 erh-isigma1.tex
tectonic --reruns 2 schanuel-isigma1.tex
~~~

The archived copies were built with Tectonic 0.17.0 using cached packages and local TeX search paths. The logs contained no unresolved references or citations, missing characters or overfull boxes. The renderer reported a system font configuration warning during the build. The resulting pages were checked by text extraction, link inspection and selected page renders. The ERH copy has 181 pages, 203 source labels and 780 internal PDF links. The Schanuel copy has 230 pages, 255 source labels and 1,033 internal links. Every internal link resolved to a named destination. The checksums identify the distributed files. A fresh build with different fonts, timestamps or TeX versions can have different bytes.
