# Reproducing the calculations

Run in a fresh copy of the source tree. The numerical data are part of the tree. The first replay runs in this directory. The C replay runs in a separate scratch directory. The tested tools were CPython 3.12.14, NumPy 2.3.5, Node 24.22.3, Zig 0.13.0 as a C compiler, and Tectonic 0.17.0 for the paper. Programs operate on exact integers, rationals, signed words, permutations and finite arrays. They use no group library, online data or approximate eigenvalue computation. The mathematical basis of each check is in the chapters cited below. Standard compiler, runtime, arithmetic and storage behavior is assumed. No output of a program is an axiom in the arithmetic theory.

## I. Character, model, graph and two-generator checks

~~~text
python -B -X utf8 replay.py
~~~

[replay.py](replay.py) launches the computations in separate processes and compares the entire standard output with the saved lists, ignoring only Windows line endings. On success it prints a hash for each matching list. It takes several minutes on the development machine. The optional argument `extra` also compares a supplementary calculation at index seven, which is not used in the proof.

| Use | What is computed | Specification, code and output |
|---|---|---|
| V.7–9 | Place 17 integer coordinates. The second basis admits one extra placement eliminated by the support condition. Solve the class product and degree systems. The norm is 898128000 and there are 24 rows. | [Method](../HighRank/transfer/Seventeen.md) · [placement](../HighRank/transfer/placements.py) · [first](../HighRank/transfer/columns.py) and [output](../HighRank/transfer/columns.txt) · [second](../HighRank/transfer/second.py) and [output](../HighRank/transfer/second.txt) · [order](../HighRank/transfer/order.py) and [output](../HighRank/transfer/order.txt) |
| V.10 | Evaluate the 15 relations, construct the centralizer and compare the two representations. Of 2048 sign choices exactly one survives. | [Image routines](../HighRank/balance/small_images.py) · [comparison](../HighRank/balance/mcl_glue.py) · [output](../HighRank/balance/mcl_glue.txt) |
| V.11 | With 25 loops obtain 22275 live labels at index ten. The odd-index transfer and central-extension argument then proves the exact presentation. Apply five additional bounds over cyclic or dihedral subgroups. | [Proof guide](../HighRank/transfer/Presentations.md) · [code](../HighRank/transfer/cosets.mjs) · [output](../HighRank/transfer/cosets.txt) |
| V.13 | At position 173 compute centralizer size 750 and the order-125 normal subgroup. The two orbits of lengths 4 and 120 identify the fives. | [Code](../HighRank/balance/mcl_local.py) · [output](../HighRank/balance/mcl_local.txt) |
| V.14–17 | Use the 61 congruences and verify the 42-dimensional basis. Twelve placements, one final list of 53 rows. The residual prime calculations complete the table. | [Method](../HighRank/transfer/FortyTwo.md) · [input](../HighRank/transfer/ly-basis.json) · [code](../HighRank/transfer/ly.py) · [output](../HighRank/transfer/ly.txt) |
| V.18–20 | Compute the local actions and all allowed reversals on 2772 ordered triangle types. All four leaves close the set of 68 edge types. | [Local calculation](../HighRank/standard/ly_flags.py) · [search](../HighRank/standard/ly_closure.py) · [output](../HighRank/standard/ly_closure.txt) |

The common inputs are [the signed catalogue](../Shared/catalogue_data/words.json) and [the matrix records](../B6/rank-data.json). Both have digests checked at input. Only the McLaughlin pair from the matrix records is needed. The first set of integer tests uses fixed arrays in the programs as well as the shared placement routine. See also [the reading of 7–9](../Closure/PartV/07-09.md) and [the reading of 16–17](../Closure/PartV/16-17.md) for sign choices, arithmetic and witnesses left outside the placement. The negative tests include changes to the basis, row, degree data, group comparisons, word and coset tests, and the observer reversal. The output files retain the test counts. The program at index 10 uses binary64 operations only for exactly represented integers and separates labels from their absent-edge marker.

## II. Coset counts on signed letters and the larger presentation

The [small counts](../HighRank/transfer/SmallOrders.md) and [Lyons calculation](../HighRank/transfer/LyPresentation.md) share the same source. In a fresh scratch directory copy [letters.py](../HighRank/transfer/letters.py), [collapse.c](../HighRank/transfer/collapse.c), [action.c](../HighRank/transfer/action.c), [nine.py](../HighRank/transfer/nine.py) and [words.json](../Shared/catalogue_data/words.json). Use a 64-bit little-endian system with 32-bit C `int`, Python unsigned array entries of four bytes, and a C library supporting exclusive file creation. For Windows use the `.exe` suffix on the compiled programs. Allocate several GiB of working memory and space for a 424087488-byte scratch file.

~~~sh
python -B -X utf8 letters.py words.json rows.h
zig cc -O3 -Wall -Wextra collapse.c -o collapse
zig cc -O3 -Wall -Wextra action.c -o action
./collapse small
./collapse large ly.bin
./action ly.bin
python -B -X utf8 nine.py words.json ly.bin
~~~

The header SHA-256 is `c1eae56b11be4184d417e49267ba763cfc5131a30ff254859859bb64a94c453f`. Compare the small result with [small.txt](../HighRank/transfer/small.txt) and the last three consecutive outputs with [large.txt](../HighRank/transfer/large.txt). The large count may take more than an hour. The binary file is freshly generated and should have SHA-256 `935e16b2d798db4262ebe2aa55549a4c7084d6a8c5b471de14130e3dd9f108eb`. Test the failure paths separately. Each of the following must give a nonzero exit.

~~~sh
./collapse bad-cap
./collapse bad-count
~~~

The first failure concerns allocation, the second an incorrect live count. The first Python program additionally makes four negative input tests. The separate action verifier evaluates the literal 53 words on all 8835156 points. It checks every inverse, transitivity and the five prescribed loops. The last Python calculation uses the same unmodified file to find 2772 fixed points and 406875 distinct images of one restriction of the fixed set. The two action checks include nine further rejected inputs in total. Chapter 21 explains the bound on the centralizer and why the nine words and one moved point suffice. The equality of the action file across runs is useful evidence for reproduction. The proof uses the counts, the relations and the generator checks.

## III. Reproduction boundary

For each of the displayed upper bounds an incomplete count would be unusable. The programs require full transitions after processing identifications. Dead labels are covered by their surviving representatives. The geometry search requires total assignments and checks the braid relation again at the leaves. A failed size or depth limit aborts the run. The [manifest](SHA256SUMS) fixes the bytes of the inputs, programs, outputs and review records. It omits the generated C header, executables and permutation file, which are reproduced by the commands above.

The output specification of [V.1](01-transfer.tex) is larger than these computations. Given a table meeting the hypothesis, the instructions in [V.22](22-witnesses.tex) enumerate generator images and use shortest representatives and successive finite path searches. The proof of presentation equality establishes termination. No fully expanded list for a table of order 51765179004000000 is deposited here.
