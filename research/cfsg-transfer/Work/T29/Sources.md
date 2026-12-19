# Source and sign audit

## S1. The literal test

The controlling definition is [Part II of the v2 release](../../../../releases/cfsg-v2.0.0/cfsg.tex#L496-L582).
All words used in this folder are the [compiled mathematical data](../../Shared/catalogue_data/README.md)
in [words.json](../../Shared/catalogue_data/words.json). The source pin is
[Tau Ceti, 8da081f38942c3b2b4930ac863f772106d6ef9d8](https://github.com/TauCetiProject/TauCeti/tree/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory).
[tau-objects.txt](tau-objects.txt) records the original Git object
IDs. Read paths beginning with Presentation/ from TauCeti/GroupTheory/
and all others from TauCeti/GroupTheory/SpecificGroups/CFSG/. There
are two index and selector files, 24 data files (the first three
positions share one), and three files specifying the operations. The
data file and source line of each definition are also in the row's
source field, relative to the Sporadic directory.

I checked the pinned files as text, without importing a source theorem
or executing the downloaded sources. [sources.py](sources.py) verifies
the raw object IDs and reuses the reviewed expression reader from
[extract.py](../../Shared/catalogue_data/extract.py) for the data
files. Thus it rechecks the provenance, compilation and byte identity
of the input to the tests. It is not an independent second parser.
The following are the decoding conventions checked against those files.

* [Index](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Index.lean),
  inductive SporadicName, gives the zero-based order.
  [Sporadic/Presentation](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Presentation.lean),
  definition SporadicName.presentation, selects the 26 distinct
  declarations. Both lists are checked separately.
* [GroupPresentation](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/Presentation/GroupPresentation.lean#L72)
  maps the word conversion over the transcribed relators.
  [Relator](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/Presentation/Relator.lean#L136-L142),
  also lines 359–379, uses positive generators, reversed sign-swapped
  inverses, concatenation and repetition. The literal codes for $x_j$
  and $x_j^{-1}$ are $2j$ and $2j+1$. The four operations comm,
  commInvInv, conj and div on $u,v$ expand respectively to
  $uvu^{-1}v^{-1}$, $u^{-1}v^{-1}uv$, $v^{-1}uv$ and $uv^{-1}$.
  The private sourceConj at position 8 uses the same conjugation.
  A method applied to an expression uses it as the first argument.
  The local infix product is left associative. Each resulting word
  has all its original letters, including unreduced cancellations.
* [Coxeter](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/Presentation/Coxeter.lean#L115-L122),
  also lines 159 and 212, uses unordered pairs with repetition.
  List the smaller index first, with exponent one on the diagonal,
  three on an edge, two elsewhere. Thus the diagonal gives $x_i^2$.
  At 24 the arms start at a shared branch node. At 25 the edges
  are explicit. [T11 O2](../T11/Orders.md) compares the extra words
  to the particular central quotients in the published reference.
* At 20, [Fischer/TwentyFour](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Fischer/TwentyFour.lean#L345-L393)
  uses **strictly** off-diagonal pairs on 12 letters and the two extra
  words. Take both starting states, false then true. At each letter
  of index $j>0$ append letter $j-1$ with positive sign precisely
  when the current state is true. At $j=0$ append nothing. In either
  case toggle the state. The original sign is ignored at this step,
  after conversion of the original word including reversal in an
  inverse. The test checks even source lengths. This gives
  $2(66+2)=136$ rewrites. The [even subgroup comparison](../T10/EvenPresentation.md)
  is a separate assertion about the resulting group.

The reader checks generator ranges, declared numbers of words and total
lengths. Sorting the list of words lexicographically retains repetitions
and changes no permitted move. The resulting **whole file**, including
the notice, agrees byte for byte. Its SHA-256 is

~~~text
49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198
~~~

The replay totals are 26 positions, 124 generators, 707 relators and
8422 signed letters. The intentionally damaged source is rejected.
Flipping the first sign and, separately, deleting the last relator
at each of the 26 positions fail the byte test. This is a check on
the actual data. Some changed lists could of course present the
same abstract group.

## S2. Mathematical dependencies

The starting project snapshot for the relative references outside Work
is [a353e318d13a88a08780c78c7e65853d8389bec6](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer).
[Table L](Catalogue.md) identifies the proof and model files per
position. Entries linking to Work are concurrent mathematical results
with their own replay records. For the two large universal groups the
source-dependent argument is [T11 O2](../T11/Orders.md), A. A. Ivanov,
[*Y-groups via Transitive Extension*](https://doi.org/10.1006/jabr.1999.7882),
Journal of Algebra **218** (1999), 412–435, definition on p. 413,
Table I p. 414, Lemma 3.2 p. 419 and §§3.8–3.9 pp. 429–431. T11
checks the letters and the particular quotients. Its independent rank
alternatives have their own hypotheses.

For the proof at 16 the [ATLAS presentation entry](https://brauer.maths.qmul.ac.uk/Atlas/v3/pres/Co2G1-P1)
was consulted as background only. The upper index calculation uses
exactly the ten words in the compiled file. The central kernel argument
does not require an external multiplier calculation. Likewise the K2
image tests, K6 simplicity tests, R1 subset computation and R2 new
rank tests use the given explicit matrices, permutations and words.
No correctness or generation theorem about an external representation
is assumed.
