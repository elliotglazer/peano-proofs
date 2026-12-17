# Exact small checks for LT-01, LT-04 and LT-08

None of these diagnostics is used as a hypothesis or replaces an argument for all numerical inputs. They search for specific failure modes. All inputs for the two new checks are specified in the programs. They use CPython 3.9.6, standard library only, no network, no external solver and no random seed.

## LT-D1. Degree-two graphs

[Program](surfaces.py) and [output](surfaces.txt). Complete the upper triangular part of the adjacency matrix one row at a time, making each final row degree two and rejecting any new neighbour already at degree two. Every such labelled simple graph occurs once. Grow the component of the first vertex. For connected inputs check successive vertex removals, absence of replacement edges, the exact terminal triangle boundary and $n-3$ moves. The count of connected labelled cycles is checked against $(n-1)!/2$ at $3\le n\le9$. At nine vertices there are 20,160 connected cases and 9,856 disconnected degree-two graphs. The disconnected cases test the need for the degree-zero homology condition.

## LT-D2. Exhausting small connected triangulated surfaces

[Program](surfaces.py) and [output](surfaces.txt). Reserve label 0 and take a subset of all triangles missing it. For each such triangle toggle the four triangles of its tetrahedron with 0. This gives all binary 2-cycles exactly once. Indeed the prescribed part determines the coefficient of $0ij$ from the parity at edge $ij$. The boundary of every tetrahedron is a cycle. Enumerate the coefficients by reflected Gray order, changing the bit indexed by the least nonzero bit of the positive counter at each step. The first and last states differ in one bit. The zero chain is counted in the total and rejected without entering the tests.

Keep exactly two incidences at each used edge, connectivity on the specified vertices, and a single connected link at every vertex. Every used link vertex has degree two from the edge test, so the cyclic walk recovers the whole link. Set $\chi=n-F/2$ from $3F=2E$. At $n=7$ the $2^{20}$ chains give 120 connected surfaces of Euler characteristic zero, 2,310 of characteristic one and 5,712 of characteristic two. Every one of the 2,430 excluded surfaces has a crossing pair of chords. The smaller $n=6$ exclusions also exhibit the obstruction. This is a negative test of dropping Euler characteristic two.

At Euler characteristic two check every cyclically alternating quadruple in every link. For every vertex of degree at most five check all the available chord-free fan contractions of LT-04. Check each degree-three removal, or every permissible first flip at that vertex when the degree is larger. For a flip recalculate the entire old two-triangle star, use the global missing-edge test, and verify membership of the actual result in the same catalogue with the degree decreased. For a removal or contraction normalize the deleted name by exchanging it with the last, then require membership in the previous catalogue at Euler characteristic two. Thus the tests apply also after other legal first steps. On seven vertices they cover 90,720 contractions, 10,920 deletions and 68,040 flips. The 5,712 labelled surfaces agree with the different generation method in [PL-T01](../low/checks/TESTS.md).

## LT-D3. Elementary saddle geometry

[Program](diamond.py) and [output](diamond.txt). For the 04 model rescale $b=2$, and split along $x=0$ and $y=0$. In each quadrant and each color intersect the six half-spaces specifying the quadrant, diamond, height limits and sign of the saddle equation. Enumerate triples of supporting planes by the determinant formula, retain all feasible vertices by exact rational inequalities, and recover polygonal faces and edges by tightness and intersection. Paired internal faces cancel. Classify every remaining face by its geometric support and check the edge incidences, boundary cycles, component counts and Euler characteristics of the boundary, each horizontal layer, the common wall, the side rectangles and the attaching subset consisting of side and bottom. The outputs labelled disks use these numerical checks. The actual disk and ball identifications are in [LT-08](SURGERY.md).

Each color has 16 external faces, four paired internal faces, four affine endpoint tracks and one or two bottom disks. Extending by the side rectangles preserves their number. The two lists of external faces are related by $(x,y,z)\mapsto(y,x,-z)$ and share exactly the four saddle polygons. A deliberately wrong diamond of half-width $b$ would place the endpoints on its corners at top and bottom, giving only two distinct endpoints at each end. This control confirms the need for strict separation.

## LT-D4. Reproduction

Use this directory as the working directory. Every output comparison below succeeded. The first two programs also gave identical bytes under `python3 -I -B -O`. Earlier diagnostic inputs and outputs are covered by [INPUTS.sha256](INPUTS.sha256). [SHA256SUMS](SHA256SUMS) covers the two new programs, their stdout, and the ledger.

```sh
export LC_ALL=C
shasum -a 256 -c INPUTS.sha256
shasum -a 256 -c SHA256SUMS
python3 -I -B surfaces.py | cmp - surfaces.txt
python3 -I -B diamond.py | cmp - diamond.txt
python3 -I -B ../low/checks/check_moves.py | cmp - ../low/checks/moves.txt
python3 -I -B ../low/checks/check_saddles.py | cmp - ../low/checks/saddles.txt
```
