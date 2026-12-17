# Lower-dimensional diagnostic register

These calculations are **nonessential**. No universal inference uses their outputs. The mathematical arguments must account for all internally finite lists, all smooth data and all real parameters. The tests provide small checks of the conventions, coefficients and some failure modes. Tested against [A3](../drafts/a3/SHA256SUMS), with the referenced core version in [CORE.sha256](../drafts/a3/CORE.sha256).

## PL-T00. Replay

Use the lower-dimensional directory containing this `checks/` subdirectory as working directory. Standard CPython 3.9.6 with no third-party package produced the following byte-identical results, also when repeating the calls with `-O`. Each script accepts no input and has no network access. An inconsistency terminates with an exception. For the archived replay compare stdout as UTF-8 to the indicated text file.

| ID | Command | Expected stdout |
| --- | --- | --- |
| PL-T01 | `python3 -I -B checks/check_moves.py` | [moves.txt](moves.txt) |
| PL-T02 | `python3 -I -B checks/check_saddles.py` | [saddles.txt](saddles.txt) |
| PL-T03 | `python3 -I -B checks/check_geometry.py` | [geometry.txt](geometry.txt) |

```
f5fa68a12668a685c5cb906282d42423a1141c89d878547ce1b90f8799cba2ef  checks/check_moves.py
7953a909f3cc2d5f66f83ed20404bb4b5d6c1adf3ca21eb9dfb21879af8c90cb  checks/moves.txt
aaa8e79fbee0d554208ec590e74cd4032f3471e9ee655e3e209cce4075fcb2fa  checks/check_saddles.py
c9d56f5c659144838ac8ad94b7d42f2b4f53eacb3b878e5b998c45c86a5f8809  checks/saddles.txt
1a4ba1e40e3cd1d8d87b38a3c280e9bd118b5663116d1c8cae02be67d7adef2e  checks/check_geometry.py
47d9c18a4f025f15b873ec70c0839d0984393366016bb6d9f31af34223b1eaa2  checks/geometry.txt
```

## PL-T01. Traces

[Program](check_moves.py), [statement](../statement.tex), [direct proof](../easy.tex), PL-L02. Generate cycles of lengths 3 to 32. Generate labelled two-complex examples from the tetrahedron by subdivisions and closure under diagonal exchanges, through seven vertices, with the new vertex always taking the next label. At every trace step compute all faces, including the empty face, check the actual link against the proper subset list, test absence of the replacement simplex, compare the facet and face updates and verify the inverse. At each new vertex count the reducer takes a vertex of least degree and the next needed diagonals in cyclic link order. Check the final exact face test and length. The seven-vertex family has 5,712 members. Negative controls include an existing replacement edge or triangle, wrong link, open link and a torus triangulation. This tests individual reductions and bounds. It does not check arbitrary homology witnesses or establish exhaustiveness of the labelled family.

## PL-T02. Horizontal saddle resolution

[Program](check_saddles.py), [core proof](../../core/transfer.tex), `co:schonflies`. Enumerate all ordered pairs of nonintersecting chord matchings on a disk with $2k$ endpoints for $1\le k\le6$. Reject a link with more than one cycle by the alternating matching walk. Explore every available adjacent top pair at every stage, including adjacency after older short arcs have become inactive. Keep the full cyclic list of boundary gaps. The set of chords separating a gap from the reference gap determines the complementary disk. Track accumulated space-component equalities on gaps through the bands. At every elementary replacement verify the two indicated lower disks are distinct before the merge, the number of space components decreases by one and the remainder is a single cycle. At the end there must be the two parity classes. On twelve endpoints this gives 1,828 admissible pairs and 251,808 complete histories. Two deliberately crossing patterns violate the planar disk-region count. This is a check of the incidence argument, independent of PL product interpolation and connected-sum reversal.

## PL-T03. Curvature and energy signs

[Program](check_geometry.py), [pinching](../positive.tex), [space-time estimate](../harnack.tex), [weighted sphere calculation](../stress.tex). Integer and rational arithmetic only. Start with ordered Ricci eigenvalues $t,t+x,t+x+y$, use the sectional reactions and contract to Ricci and scalar. Check the frozen contact polynomial, the $P$ expansion and the pinched quotient reaction. Separately use the sectional inputs $-\nu,b,c$ in the contact range to verify the logarithmic reaction expression and positivity. For the space-time tensor form sums of squares on all alternating pairs with one time index allowed. The $p,q$ contractions use spatial indices only. Compare the last two terms of $Q$ to the full skew Gram matrix. The tensors need not satisfy Bianchi for this identity. Finally test the two-column trace-free contraction and the Bochner lower-bound cancellation with several positive weights and regularizing denominators. The script counts the mismatches after deliberately changing a factor of two or sign. Some samples also satisfy an incorrect equation, for example when the changed term vanishes. The nonzero mismatch counts show the tests detect these particular errors.
