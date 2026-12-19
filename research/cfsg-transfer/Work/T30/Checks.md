# Checks on the assembly

The mathematical arguments and the locations of the inputs are in the proof files listed in [the index](README.md). The base revision is a353e318d13a88a08780c78c7e65853d8389bec6 in the project repository. The Work rows are in development. A recorded comparison to one version of an input does not certify later revisions.

## Paper checks and scope

* For A1–A3 check the original answer and trace specification, the domains of the four implications and IV.22.5. Check both inclusions in the iterated quotient preimage, the order bound at each proper upper subgroup and the transition from the simultaneous witness list to the original labeling. A4–A5 give an alternative treatment of least counterexamples when one finite list of sections is insufficient.
* The ledgers distinguish order of a simple quotient from order of a cover and the number of its occurrences. They distinguish the centralizer before and after factoring out the odd core, the selected odd prime from a general prime, the local maximum from global rank and the existence of a chart from recognition given that chart. The tracked joins are logical implications with their stated inputs. Specific additional checks on production before local fusion and on graph propagation appear in [G3](Generation.md) and [the T08 review](T08Check.md).
* For Z1–Z14 the tests are imposed on the actual chosen cover. In particular, the fixed involution in (N) has to be an involution upstairs. An odd displacement in the projected fixed group need not be trivial, and for the unmarked split eight-space the argument also needs the elementary normal subgroup calculation. The proofs address those points separately.
* No computation below is used to infer an assertion for all internal tables. No outside recognition theorem is added to the dependencies identified inline. This check does not review every proof in a linked file or attest the correctness of an external script.

## Reproduction

Use Python 3 with the standard library in this directory. Run [audit.py](audit.py) by

~~~text
python -B -X utf8 audit.py
python -B -X utf8 audit.py --compare
~~~

The first command uses fixed small inputs defined in the source and the relative links in this directory's Markdown files. The second compares current direct inputs outside this directory to the file Inputs.sha256. The command with `--inputs` prints the sorted list, using SHA-256 of the cited files with CRLF normalized to LF. The inventory records direct local file links only. It omits transitive references, references given solely in prose and Internet links. It checks line bounds on numeric anchors, not semantic targets. A change in an input requires inspection of the affected joins.

Observed at the inventory checkpoint

~~~text
transport 120 labelings 24 signed edges each 1680 wrong-side mismatches
sections 12 of 729 ternary words 33 nested 14 proper upper subgroups
dihedral 47 odd orders 48 even orders
alternating forms 1176 tests 28 with premises 7 odd 21 nontrivial involutions
exceptional sign 336 proper nonempty supports 0 scalar
local links 505 external inputs 294 other numbered rows 29
different inputs 0
~~~

## Small inputs and controls

1. All identity-preserving relabelings of $S_3$ test signed right multiplication by a cycle and a transposition. Reversing the side fails on the stated edges. On the same table enumerate all ternary pairs and their iterated sections. Reject a transposition subgroup as denominator of the whole group. Retain the identity section to check why a proper upper subgroup matters for halving.
2. For two reflections with rotation of order $2$ through $96$, check conjugacy under even shifts and the parity of the half-turn in even order. Reversing the expected parity fails.
3. For all seven nonzero alternating forms on the binary three-space, run through the $168$ invertible maps. For isometries satisfying the vanishing hypothesis, test the square modulo the radical and the stronger conclusion in odd order. The run includes nonidentity involutions as a control on the order argument.
4. For each three-space of coordinate signs in dimension eight, every nonempty proper subsupport gives a complementary fixed space of dimension at least six on which the sign is nonscalar. This tests the exceptional support count in Z12. It does not construct the orthogonal groups.
