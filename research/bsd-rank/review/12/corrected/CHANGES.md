# Four proof corrections in IX and X

The corrected files are complete copies of the assembled volumes. All line numbers below are one-based and inclusive in both editions. Paths in [SOURCES.sha256](SOURCES.sha256) are relative to the rank study root. Hashes use LF and retain final newlines. [RANGES.tsv](RANGES.tsv) records the original and corrected SHA-256 of each affected insertion, with a final LF included. The original assembly tables identify the unmodified inputs. Their insertion hashes still apply on the other 25 ranges. The revised proofs incorporate the arguments in [teams/12/release/repairs.tex](../release/repairs.tex) directly.

| Result | Changed lines, excluding unchanged lines inside each proof | Count |
| --- | --- | ---: |
| IX 127.16, b06:upoly | 20803–20835, 20837, 20839–20840 | 36 |
| IX 130.6, b30:march | 24470–24485 | 16 |
| X 135.19, b23:upper | 11696, 11701–11704, 11710–11746 | 42 |
| X 136.21, b23:commonshift | 15479–15491, 15509–15511, 15532–15536 | 21 |

## Compatibility checks

Both copies preserve the statements and the line positions of all labels, external references, environment openings and closings, headings, counter commands and explicit tags. IX has 28,175 lines, 430 labels and 1,139 external references. X has 34,517 lines, 453 labels and 1,277 external references. The reference to b06:ucalls moves from 20833 to 20829. The new reference at X 15488 resolves to b23:transport at 14096. All other internal reference tokens retain their positions. The comparison included the original hashes of all 29 fragments, their 29 inclusive ranges in the original volumes, and all 54 entries of the earlier source manifest. These are source checks. No typesetting was performed.

### IX 127.16

Two steps for each of the \(r\) squares give \(k=4^r\) copies. The signs on the mixed terms are opposite on the two paths. The vertical reserve permits the extra half step in the exact pencils. The uncharged objects are fixed as \(M\) varies, so their finite upper calls give uniform subcut and quotient bounds. The horizontal maps cost a second factor \(k\) on the calls. Along \(tM\) only \(v\) scales by \(t^2\). The subsequent interpolation and rank-one derivative therefore give the same coefficient.

Uses checked in IX at 20878, 21262, 21383 and 22741, in XVI at 30159 and in [rank-equality.tex](../../../versions/original/rank-equality.tex) at 1491 and 1569. Only diagonal vertical splits enter the growth bound. A degree term depending only on the vertical variable at a general separated point vanishes under the mixed derivative in IX 22741. Even a fixed whole degree at either uncharged end would alter the growth bound only by an additive constant. The linked readings still use the independent orientation hypotheses for alternating terms.

### IX 130.6

With \(e=l/J\), the chord bound gives \(1-2Ke\ge 2^{-4Ke}\). At each grid point the lower margin is \(16b\), and the variation to the next point is at most \(b\). Hence the real derivative premise holds on the required prefix. In the complex case the reverse triangle inequality suffices. The extra errors \(be+Me^2\) are at most \(2be\le Ke|V|\). The same choice of \(J\) covers a zero-length path. At the integral radii one can use any positive integer above \(aM/b+4Ka\), using rational majorants if necessary.

Uses checked in IX at 24536, 24569 and 25168, in I at 10886 and 10907 and in XV at 21741 and 21886. Both segment arguments retain the original \(b\). No cutoff or precision bound changes.

### X 135.19

The predecessor objective, including earlier local penalties, controls the competitor at the current point. Both penalties increase on nested cuts by at most \(d_i\) times the normalized increment, so their difference uses the maximum of the two rates. The second differences telescope on the common mesh. The tent estimate bounds a positive excess at zero and is vacuous for \(c=0\) or all \(d_i=0\). With near competitors the extra cost is \(\sum_i\rho_i\), and mesh rounding adds at most \(ch\sqrt m\). For exact predecessor chains the statement follows as \(h\) decreases. X 136.2 at 13220–13320 implements the finite alternative with disjoint windows and preset upper bounds on the durations. It requires only finitely many near competitors at each step.

Uses checked in X at 11844, 12047, 12162, 12245, 12266, 12286, 12448, 12605, 13220, 13307 and 15133. In [rank-equality.tex](../../../versions/original/rank-equality.tex) at 19496–19559 the \(k\) tests of mass \(q/k\) and duration at most \(2q/k\) still cost at most \(2vq/\sqrt{k}\) for coefficient rank \(v\). The mesh and competitor errors can be placed within the prescribed positive tolerance after fixing this list.

### X 136.21

The common tail test includes image endpoints and sums for relations. Positive upper and lower bounds on the dilations give one offset allowance for the whole band. The transport formula applies to each listed bottom. First take the shift, then increase the auxiliary width to absorb rank and absolute moment errors with all multiplicities. For \(B\subseteq I\subseteq A\) the quotient uses the bottom \(I\otimes P\), so the tail is computed with the original slopes. Normalized applications can impose \(u>2m\) and reserve twice the unnormalized put error.

Uses checked in X at 8574, 15558, 15583, 15800, 17113 and 17240, in XIII at 16767 and 21276 and in XIV at 11507. The corresponding uses in XVI occur at 7356, 10800, 11008, 11700, 11729, 11754, 13596, 13818, 15830, 17199, 18094, 18113, 18704, 19503, 20524, 20987, 21047, 21166, 24515, 26658, 28623, 29305 and 29819. In [rank-equality.tex](../../../versions/original/rank-equality.tex) the uses are at 844, 853, 6216, 6229, 6239, 14448, 18766, 22019, 22054, 22081 and 22735. The integer displacement variant retains the option to take several copies, choosing their common width after the exponent and the number of copies are fixed. These arguments use the same original positive-moment profile and numerical translation hypotheses.

## Numerical cross-checks

For \(c\in\{1/4,7/3\}\), \(h\in\{1/8,3/7,1/3\}\), \(d\in\{0,1/10,2/3,9/4\}\), \(\alpha\in\{1/7,1/3,1/2,1\}\), put \(l=\lceil d/h\rceil\) and \(N=l+1\). Exact rational summation over \(-N\le j\le N\) verified all 96 tent inequalities with height \(\alpha cNh\) and all 96 second-difference bounds for \(V(x)=c((x-\alpha h)_++(x+\alpha h)_+)/2\). For indices \(1,3,9\), widths \(-7,0,4\), offsets \(-5,0,12\) and dilations \(1/3,1,5/2\), all 81 checks of the translated threshold and put bound passed with \(r=1/3,\ R_*=5/2,\ H=1+\lceil1+(s+|t|+|w|)/r\rceil,\ c'=2H+1\) and put \(N(x)=(c'-H+3/7-x)_+\). The proofs in the volumes give the general estimates.
