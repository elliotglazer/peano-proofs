# The 26 sporadic presentations

[Numeric words](words.json) · [Integer witnesses](inverses.jsonl) · [Verification](verify.py) · [Results by index](verify.txt) · [Mathematical note](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/notes/08-presentations.md)

The first file uses the [Tau Ceti index](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Index.lean#L746-L770), with positions starting at zero. Each record gives the name, number of generators, signed words, and location of the source definition below the [sporadic folder](https://github.com/TauCetiProject/TauCeti/tree/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic). The words are sorted lexicographically, retaining multiplicities, without free or cyclic reduction. A letter is twice the generator number for a positive letter, one greater for a negative letter. This is a compilation and reordering of mathematical data from the [selected presentations](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Presentation.lean#L62-L90), copyright (c) 2026 The Tau Ceti contributors. All rights reserved. Distributed under the [Apache License, version 2.0](LICENSE).

In the second file one line per index gives the name followed by the rows of an integer left inverse for the matrix of exponent sums. Row $i$ gives the nonzero pairs $[j,m]$ in strictly increasing order of the zero-based word number $j$. Use $m$ times the exponent-sum vector of the $j$th word. The result must be the $i$th standard basis vector, over the integers. In the same order concatenate the corresponding signed powers of the words to get $W$. Append the positive letter $i$ to the inverse of $W$. The resulting word has all exponent sums zero. The checker also decomposes each such word into commutators and verifies equality after free reduction.

~~~sh
d=$(mktemp -d)
python3 -B verify.py > "$d/results"
diff -u verify.txt "$d/results"
python3 -B find.py > "$d/inverses"
cmp inverses.jsonl "$d/inverses"
python3 -B extract.py "$TAU" > "$d/words"
cmp words.json "$d/words"
~~~

Only the last two commands need the [Tau Ceti repository](https://github.com/TauCetiProject/TauCeti) at $TAU with the pinned Git objects. The [extractor](extract.py) reads source expressions at commit 8da081f38942c3b2b4930ac863f772106d6ef9d8, including the diagrams and the exceptional two-sign rewrite. It is specific to this revision. The [search](find.py) proposes witness rows. The checker imports neither program. The arithmetic result is about these presentations as defined. Neither an identification with other presentations nor an order or simplicity result is inferred.
