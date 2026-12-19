# Independent review of the position-23 proof

This review concerns [Thompson.tex](../T11/Thompson.tex), fixed by the
digest in [the review ledger](README.md), and its computational inputs.
The assertion concerns precisely the 39 signed words in row 23, counted
from zero. The presented group must map isomorphically to the indicated
binary matrix image. Both must be nonabelian simple of order
$90745943887872000$. Check also the arithmetic certificate assertions
and the two odd Sylow subgroups. No identification by a group name,
order, published enumeration, classification or multiplier theorem
is allowed in these checks.

The independent checks use the literal words printed in the TeX, the
two project tables of signed words, and the binary data accompanying
the article. The upper bound requires a valid inference at every
operation of the specified coset algorithm, a terminating replay on
the fixed inputs and agreement with the separate lower bound. The
lead is conducting the long replay from the root. This review covers
the implications, implementation, small replays and independent
tests recorded in the ledger. The programs rely on ordinary integer
and finite-array execution. No formal verification of the runtime
or claim of uniform coset enumeration is intended.

The review belongs to the research project. There is no
separate publication or approval of a release in this folder.
