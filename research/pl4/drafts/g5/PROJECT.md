# P4 · A combinatorial four-sphere problem in PA

Working inventory, 17 December 2026. The question is the negation of PL Poincaré in dimension four, expressed solely by natural numbers. Verification aims at [Protocol A](https://github.com/elliotglazer/protocols/blob/ed51f74964c5fcddeb6ce0c517c1c1c4937b332a/Protocol_A.md). This is work in progress.

## Statement

A finite code is a list of distinct unordered facets on a finite vertex set. Each facet has five vertices and all listed vertices occur. Include all subsets. Check connectedness by edge paths. Require the following additional finite certificates.

- For every vertex, its link is connected by a list of legal three-dimensional bistellar moves and relabelings to the boundary of a four-simplex.
- With respect to a spanning tree, each nontree fundamental loop admits a finite triangle and spur reduction to a constant loop.
- The integer simplicial homology in dimensions 0 through 4 is respectively $\mathbb Z,0,0,0,\mathbb Z$.

The target is a first-order proof in classical Peano arithmetic that there exists such a code with certificates for which **no** finite list of legal four-dimensional bistellar moves and relabelings yields the boundary of a five-simplex. Move traces may have arbitrary finite length, intermediate labels and intermediate complex sizes. No primitive recursive bound on them is imposed. In dimension $d$ an exchange takes $A*\partial B$ to $\partial A*B$ for disjoint simplices with $|A|+|B|=d+2$, $A$ present, $B$ absent, $\operatorname{lk}(A)=\partial B$. A single-vertex $B$ introduces a fresh vertex and a single-vertex $A$ disappears. Empty faces belong to every complex, including zero-dimensional simplex boundaries. Integer operations, finite sequences, face tests and reductions are arithmetic. This formulation requires no topological classification theorem. No claim of a bound on the size of a witness or on finding one optimally is intended.

## Plan and status

The proposed geometric witness uses three product bars, one cable bar and a four-holed sphere bundle, following the product version of OpenAI's construction. A one-color rational skein calculation aims to show dimension at least two at a puncture. The comparison to arbitrary bistellar moves is by arithmetic simplex handles and product collars. A needed preprint or machine-library claim must be reproved here or listed in a conditional theorem. No unconditional completion is claimed in this document. The manuscript and checks must separate the geometric, arithmetic and skein arguments and record the status of each interface.

## Files and verification

The planned manuscript is `pl4.tex` with typeset version `pl4.pdf`. `combine.py` expands the modules into a single TeX file. Development files are linked from `RESEARCH.md`. The author checks are in `checks/`, `cloud-record.md` and the subsequent inventory for the geometric part. Root project packaging supplies release references and source pins. Sources used for orientation include `openai/math` at `d8a83e95f2784780115951f4e26343f0de305676` and `AndrewVSutherland/alpoge-anon-claude` at `91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14`. The exact source map is recorded during the proof. No software verification result, statement equivalence from Lean or passage from a smooth proof to PA is assumed. No changes to external repositories or distribution of third-party material form part of this working bundle.
