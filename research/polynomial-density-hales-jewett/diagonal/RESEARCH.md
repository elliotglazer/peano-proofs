# Guide to the conditional line argument

The [project brief](PROJECT.md) specifies the conditional result in the quadratic binary arity investigation, the source and the limits of this handoff. This component covers the two partial-reader editions and the uses recorded for arity assembly 02. It has no separate tag. It does not verify the full induction or the separate pair assertion.

## Route through the mathematics

1. [Ordered projections](projection.tex) uses the supplied conditional law at its actual marginals. In particular the projection to a leaf system must be proved to be the whole output. A restriction tested only against that system would give a weaker fact. The argument moves the line axis in the opposing factors to an old position of matching default.
2. [Original finite-corner note](notes/decomposition.md) records the route around two infinite choices in the proposed preprint identified in DG-S1. [Diagonal expansion](diagonal.tex) gives the complete proof. Overlapping cyclic spaces suffice, because only their spanning vectors must be orthonormal. Positive compact contractions also handle the missing identities when separating operator factors in a transverse comparison.
3. The ordered duplication proves a nonzero conditional joining on the branches of a proper decision tree. For a commutator witness, the compressed transverse joining instead vanishes on all branch inputs. This proves commutativity. Matching follows by rank-one slice products, also supplying the measurable list of perfect lines for the later trial laws where full diagonalization has not been assumed.
4. [Verification inventory](LEDGER.md), [mathematical checks](checks/proof.md), [actual uses](checks/applications.md) and [findings](FINDINGS.md) give the qualified claims and versioned scope. The [finite checks](checks/finite.md) include the [first test](drafts/check-01/finite.py) whose extra prediction about signs failed, with the [failure excerpt](drafts/check-01/failure.log), and the [repaired test](checks/finite.py). These are author diagnostics. No numerical fact from them is necessary to the proof.

The [first partial reader](drafts/01/reader.pdf) and [revised reader](drafts/02/reader.pdf) are original local builds. Their source snapshots and hashes are in the same folders. For a current partial build run the following from this directory with Tectonic 0.17.0 and its standard resource bundle available. The original run used an existing offline cache. The partial wrapper takes the environmental conditions as input and includes the shared arithmetic section.

```sh
mkdir -p build
tectonic -C --keep-logs -o build reader.tex
python3 checks/finite.py > build/finite.actual
diff -u checks/finite.log build/finite.actual
shasum -a 256 -c SHA256SUMS
```

The manuscript components themselves are [projection.tex](projection.tex) followed by [diagonal.tex](diagonal.tex). An integrated build uses the common preamble and original environmental input as in DG-A6, omitting the partial wrapper. All markdown files and proof sources in this directory are original author work. The recorded diagnostic traceback is abbreviated to remove local paths. The third-party source is linked in [PROJECT.md](PROJECT.md) and identified by edition and hash, with no redistribution of its text. For a later revision first compare the chapter inputs and the direct consumer versions in the inventory, then recheck any new use of a movement, conditional projection or phase convention against its full hypotheses.

