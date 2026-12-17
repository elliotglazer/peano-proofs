# Exact small checks for PS

The four original diagnostics here exercise finite instances and deliberate failures of stronger or altered claims. All mathematical conclusions use the arguments in the manuscript. No test output proves the existence theorem. The inputs are the constants inside the files and no input is downloaded. The checks use integer and rational arithmetic in Python’s standard library. They were run in CPython 3.9.6, with identical outputs under optimization. They use ordinary exceptions for failures, so optimization does not disable the checks. The module was typeset using Tectonic 0.17.0 and the project preamble.

From the directory containing this file use these commands. Source and output hashes are in [SHA256SUMS](SHA256SUMS).

```sh
python3 -B -I -X utf8 checks/read_support.py | cmp - checks/read_support.txt
python3 -B -I -X utf8 checks/seed.py         | cmp - checks/seed.txt
python3 -B -I -X utf8 checks/budgets.py      | cmp - checks/budgets.txt
python3 -B -I -X utf8 checks/table.py        | cmp - checks/table.txt
```

## PS-T01 · Competitors

[read_support.py](checks/read_support.py) and [output](checks/read_support.txt). The script generates all subgroups for arities two through four by adjoining permutation generators and closing. It counts orbits by their least ordered address, checks all support counts through five sites and tests 570 overlap comparisons, including nontrivial orbit multiplicity. On symmetric squares for \(n=3,4,5\) it exhausts the words and all supports, all \(2\le K\le n\), both orientations, and compares the exact largest-set miss event to the equal-size competitor event. Every successful large reading recovers both the bit and the whole exterior. Counting ties as misses matters, with 50,680 ties at \(n=5\). The exact raw union estimate is checked without requiring the large-\(n\) threshold. The negative control compares conditional and ambient probabilities. At \(n=3,K=3\) with the support one smaller the former is \(1/8\), larger than the latter \(1/32\). An unconditional estimate alone cannot replace the conditional argument.

## PS-T02 · Majority votes and subcubes

[seed.py](checks/seed.py) and [output](checks/seed.txt). The tuples of selector size, odd batch length and data width are \((1,3,2),(2,3,1),(1,5,2)\). All allowed change sets and exteriors are used, including arbitrary changes inside touched data blocks. The script checks the two losses separately by exact comparisons, the seed mass, every filling on good paths and the bijection on each individual free subcube. The controls record endpoint seeds with biased values before discarding bad paths and show failure of the majority bound for parity voting. A second test assigns every nonloop address to its least site and uses four greedy classes on eight sites, ordered and symmetric, arities two through four. It exercises the distinction between the number of altered bits and that of affected classes.

## PS-T03 · Size, concentration and correction

[budgets.py](checks/budgets.py) and [output](checks/budgets.txt). The 144 symbolic profiles use six arities from two to twelve, both ends of three dyadic ranges through exponent 512, two rational tolerances and the two extreme orbit counts. The checks cover the choice of \(K\), number of loops, load inequalities, variance budget and degree including the symmetric square constant. They use strict integer margins for the prefactor estimate with the halved tolerance. In particular the exponential \(2^r\) for symbolic \(r\) need never be expanded. Nine smaller values through \(r=4096\) test the exact monomial count. The median degree is a negative control for this net estimate, since already the grid entropy then greatly exceeds the exponent in the tail. This observation does not rule out other proofs at that degree. The hypergeometric check enumerates 2,108 types of eligibility sets, flip counts and endpoint intersections through seventeen eligible points. It counts the overlap sizes to confirm expectations and nonpositive covariance.

## PS-T04 · A small assembly

[table.py](checks/table.py) and [output](checks/table.txt). The symmetric four-site model has ten independent bits. The script builds the 210 ordered full-rank pairs of linear forms, obtains 35 distinct masks and checks all support toggle identities. It tests the four exact outcome counts on every good path for a three-bit majority choosing a three-bit data block. Independent labels for the two endpoints instead give \(105\) of \(420\) equally weighted outcomes in each bin, contradicting the exact values \(42,168,168,42\). A fixed trial table shows the large-support decoder, pointwise conflict rule, exact rebalancing away from all large endpoints and the all-zero alternative with \(K=3\). It realizes 53 of 65 specified outcomes in the first trial, with every miss explained by a competitor, and suppresses all 65 in the second. This tiny cube is far below the theorem’s scale. It supplies no asymptotic probability or phase certificate.
