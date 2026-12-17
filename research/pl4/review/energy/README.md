# Finite PL review for the four-sphere construction

This is an author review of the geometric argument, the signed and integral calculations and the geometric use of the comparison at a puncture. It is scoped to the proof of the number sentence at A0 lines 81–155 with the more explicit witness format in g7. Line numbers in P4E-01–18 refer to the [A0 assembly](../../drafts/a0/pl4.tex) except where other sources are named. The later readings identify their revisions in each note. I followed the finite constructions directly and compared the places where the smooth construction in the OpenAI sources might suggest a stronger conclusion than the finite argument needs or supports.

- [PL charts, links, and integer calculations](finite.md) contains P4E-01–05.
- [Motions, geometry and the group calculation](geometry.md) contains P4E-06–10.
- [Puncture and changes of presentation](assembly.md) contains P4E-11–15.
- [Source comparisons](lean.md) contains P4E-16–18, with paths, hashes and limits of the analogies to the smooth construction.
- [Revisions and rechecks](recheck.md) contains P4E-19–22 on the changes through A1.
- [Arithmetic induction and unbounded input size](arithmetic.md) contains P4E-23–32, including tests of the later graph, handle and seam arguments and two g12 amendments. Earlier reviews elsewhere in the inventory include P4-G01–12 and P4-D01–06.
- [One-mark comparison](marks.md) contains P4E-33–35 on why testing the full classical module actions is essential.
- [A2 and subsequent changes](a2.md) contains P4E-36–40 on the forest argument, admissible grids, coefficient bounds, rim angles, seam signs and the corrected half turns.
- [Marked cuts and collars](hinge.md) contains P4E-41–47 on the actual changes of marked product caps, partial handles, self-pastes and the finite records of replacement.
- [Numerical countermodels and constructions](models.md) contains P4E-48–54 on simultaneous requests, polynomial and conjugation iterations, the classical graph bar and the uniform predicate for a cap.
- [Numerical predicate diagnostics](predicates.md) contains P4E-55–57, with a [comparison script](check_predicates.py) and [pinned output](check_predicates.txt). These check small local examples and the standard sphere witnesses.
- [Geometry and arithmetic induction](geometry-pa.md) contains P4E-58–66. It gives a counterexample to the pointwise reading of the earlier carrier hypothesis, checks the finite refinement requirement adopted in A7, and follows the PL choices through the two number predicates.

## Scope and versions

I checked the actual PL constructions in the five complete modules below. I also read the cap and lift interfaces, the prescription at the puncture and the relevant downstream uses of sections, signs, and tube data. The argument needs an arithmetic predicate respecting local changes in arbitrary larger pastes. This review checks which local changes suffice and whether those applications match the hypotheses. The existence of the algebraic system, all higher coherences in its construction, and the proof of survival of the two classes are separate obligations. This review cannot certify those obligations by inspecting the geometry or by comparison to Lean.

The baseline is the concatenated text `49bfd42ee53510274ead57591ead030bf8a0301465469262214fa74139ea58a5`, SHA-256. The section headers beginning with `% =====` identify individual modules. The following SHA-256 digests refer to the separate source files used in that assembly.

| Module | A0 lines | SHA-256 |
| --- | --- | --- |
| `linear.tex` | 419–1076 | `1e00b8d7463c566eb460d6ef95a0a503eb3c635317b35f39bca1452e06455543` |
| `chains.tex` | 1079–1483 | `5e3ce7c2b5e44f0fc1ad8f6d2df98dc45137512dc7de6243bca81f74d0bd80d2` |
| `motions.tex` | 1486–1888 | `114d48115eb10303c5fc23e72c0b97d2b1b0d44c47a344c8cafba6881729c315` |
| `geometry.tex` | 1891–2515 | `bc49c0c976a575eafe7590df9fdb1e33093e5afecbeb22f6c94199af28cbfaf2` |
| `assembly.tex` | 18629–18998 | `a49a55f87835743bd1b062ebd1fbf0259e035f73b8072e6311886350601180e8` |

Other applications below use line numbers in the same concatenated file, including the conditions at 6251–6323, 6795–6803 and 6969–6979 and their use at 18529–18614, 19002–19050. Revised versions are identified separately in the rechecks. No computation in these notes is an essential empirical or software premise.
