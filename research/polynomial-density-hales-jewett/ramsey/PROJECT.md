# HJ-R. Finite ordered parameter restrictions and averages

17 December 2026. Protocol A edition 2, December 16 research handoff amendment. This supplement supports the proof for a binary square with an additional independent unary choice. Its conclusions are the finite statements below, proved uniformly in Peano arithmetic. It is a local research handoff and supplies no separate tag, claim of formal verification or publication.

For every degree $d\ge1$ take arbitrary nonempty finite alphabets $A_h$. When transporting parameter maps use a hierarchy of surjections $A_1\to\cdots\to A_d$. Each physical cell of size $h$ inside the union of the successive blocks copies the logical letter on its list of touched blocks of size $j\le h$, projected along the hierarchy from $A_j$ to $A_h$. All other cells have arbitrary common exterior entries. In the quadratic application $A_1=L$ and $A_2=\{0,1\}$ with given surjection $b$. This includes $L=\{0,1,1'\}$ with $b(1)=b(1')=1$ and $L=D\times\{0,1\}$ with projection to the bit. No offset is used.

| Claim | Scope and consumer |
|---|---|
| HJ-R1, ram:line | The coloring statement with independent letters at each size, and monochrome charts in an equal alphabet. All alphabet sizes and color counts vary. |
| HJ-R2, ram:finiteunions | Ordered finite unions of $m$ successive sets with prescribed target $N\ge m\ge1$. The proof uses finite induction in place of an infinite idempotent. |
| HJ-R3, ram:ordered | Simultaneous homogeneous restriction for any finite list of formal parameter-map colorings, including arbitrary exteriors. This is the input to the fixed-prefix, marker and translation arguments. |
| HJ-R4, ram:signed | A universal common evaluation as an integer combination of evaluations at parameter maps. This yields the same word for all finite character relations in R6. |
| HJ-R5, ram:characters | Finite abelian character lists, orthogonality, Parseval and arithmetic roots of unity. |
| HJ-R6, ram:translations and ram:polysampling | Common translations for all words of a target subchart, with sample size fixed before the dimension and a probability bound uniform in the finite abelian group. The second result concerns polynomial maps to finite abelian groups and empirical tests. The intended use in the phase argument needs only the first. |

The complete manuscript consists of [ordered.tex](ordered.tex) and [translations.tex](translations.tex), with a [reader](read.tex) and [compiled copy](drafts/02/read.pdf). The arithmetic assertions are about number-coded finite arrays, real names for numerical tables where stated, and eventual finite thresholds. There is no assumed bound in the primitive recursive hierarchy. No infinite compact-group analogue or full density theorem is asserted by this supplement. See [the research and verification guide](RESEARCH.md).

The source of the coloring, common-word and averaging methods is Ryan Alweiss (submitting contributor), *Polynomial density Hales–Jewett*, Hexagon preprint 2612.02600v1, 13 December 2026, Chapter 2, printed pages 8–13, physical PDF pages 31–36. Source PDF SHA-256 218e4f3b1e3e2061108791120321b50e82fab0000ef7cfe90ff3c32fd45db8f6. The local searchable transcription read was SHA-256 e721127ff02b2b9715eb8ab7effefb049b782c3752494d4efdbb981e5c0a70b5, lines 1661–1985 and in context at §§1.5 and 13.2. It states Lemmas 2.1 to 2.5, sometimes called theorems in internal references. The source is a preprint and no conclusion depends on treating it as a proved input. The new manuscript gives all needed arguments. Neither the source nor an extraction is redistributed here. There are no external mathematical premises or essential software calculations in HJ-R1 to R6.

