# Shared proofs and tests

The [MM0 directory](mm0/README.md) has separate proofs, source, inventories and replay commands. The [foundation](mm0/Foundation.md) records the rule boundary. Use [the eight-premise induction](mm0/Eight.md) and [its arithmetic specialization](mm0/Local.md) for the classification argument.

| Topic | Checked arithmetic | Computations and interpretation |
| --- | --- | --- |
| Ranked inputs | [Equivalence with the normal-mask test](mm0/Input.md) | [Numerical input for $A_5$](Packed.md) |
| Abelian case | [Cyclic tag, including the actual list](mm0/README.md) | [Cyclic verifier](cyclic.py) and [table comparison](catalogue.py) |
| Alternating case | [Bounded formula and its use in the induction](mm0/Alternate.md) | [Trace computation and replay](permutation_trace.py) |
| Finite data | [Arithmetic graph compiler](mm0/Data.md) and [finite collection](mm0/Collection.md) | [Section archive and its tests](Sections.md) |
| Section induction | [Bounds and prior answers](mm0/Assembly.md) and [proper images](mm0/Eight.md) | [Local calculations](route.py) |
| Presentations | [124 signed identities and congruences](mm0/WordSums.md) | [Three-list checker and Conway comparison](Presentations.md) |

The standalone Python examples use CPython 3.12 with assertions enabled. The independent numerical replay for the packed $A_5$ input uses GMP as described in [Packed.md](Packed.md). The Conway replay invokes Node.js. From this directory the following checks use ordinary local files.

~~~sh
python -B test_cyclic.py
python -B test_sections.py
python -B test_presented.py
python -B catalogue_data/verify.py
python -B co1_input.py --frames
~~~

The presentation data have their own [source and license notice](catalogue_data/README.md). The numbered branches are mapped in the [project overview](../README.md).
