# Independent check of the first binary sampler

**Source.** [First manuscript](../root/first/binary.tex), SHA-256 `2c5a227b94e25aeed2c59759e5a9325f42925c0569bd7629a20309140f749360`, read in full. The references below are to this text. This review concerns the two finite independent-bit models, the lower bound for arbitrary rational tests, and the strict density threshold $1/3$ as a PA result. It does not review later switch constructions or infer recurrence below or at this threshold.

**Result.** I found no unresolved mathematical objection to these claims in this version. The main hazards were the change of law in the ordered-bit measurement, allowing lengths to vary in the packing argument, and exchanging the selection of one sampler with the two limits. The notes give independent derivations, concrete failures of stronger intermediate statements, and the number-quantifier checks. They do not rely on software for theorem inputs.

* [HP-01–05](finite.md) gives the finite measurement calculation, deterministic cutoff order, and controls on altered weights, independent exteriors, eligibility and premature loop observations.
* [HP-06–09](persistence.md) checks the group extraction, including a single bounded predicate for maximizing the number of separated centers, the scalar phases and the sharp spectral example.
* [HP-10–13](sampler.md) checks the joint limit argument and PA resources, supplies an alternative finite separation proof, and gives a family in which arbitrarily long uniform progressions all fail as uniform samplers.
* [Diagnostic](pilot.py), [recorded output](pilot.txt). To reproduce from the review directory use `python3 pilot.py | diff -u pilot.txt -`. In particular the two-bit ordered factors and all eligible prefixes at $N\le3$ are checked by exact arithmetic.
* [File digests](SHA256SUMS). Check with `shasum -a 256 -c SHA256SUMS`. The source is included by its relative path.

The only substantive input to these checks is the linked manuscript. The algebra, separation procedure and estimates used in the audit are given in the notes or at the indicated locations in that source. No changes were made to the source.
