# T07 verification record

The baseline of the mathematical chapters is
a353e318d13a88a08780c78c7e65853d8389bec6. See [README](README.md)
for the status of each argument. The proofs use finite identities,
dimension inequalities and table constructions. No inferred
identity over an unbounded family depends on success at sampled
parameters.

## Replay

From this directory run the following with standard Python,
without optimization, since the script uses assertions.

~~~text
python -B -X utf8 checks.py
~~~

[checks.py](checks.py) has no external inputs. It checks the
fixed-space estimates in [Exceptional](Exceptional.md), the
highest-root, subsystem and weighted cell calculations in
[Fixed](Fixed.md), the quaternion exchange and sample line
radicals in [Exchange](Exchange.md) and the boundary comparisons
in [Lower](Lower.md). The last set of comparisons concerns the
one-step thresholds. The stronger thresholds in [TwoStep](TwoStep.md)
have their own proof there. The checks do not replace that proof.

The following is the observed Python 3.12.16 output through the
positive and mutation tests line. The following line is the
SHA-256 of the script. Named hashes give the versions of working
inputs available at this checkpoint relative to Work. They are
for comparison during assembly, since these files may change.

~~~text
W(E8) 696729600 exponents [14, 5, 2, 1] fixed-space bounds [8, 5, 3, 2, 1]
E6 36 theta (1, 2, 2, 3, 2, 1) subsystems {0: 'D5', 1: 'A1+A5', 2: 'A1+A5', 4: 'A1+A5', 5: 'D5'}
E7 63 theta (2, 2, 3, 4, 3, 2, 1) subsystems {0: 'A1+D6', 1: 'A7', 5: 'A1+D6', 6: 'E6'}
E8 120 theta (2, 3, 4, 6, 5, 4, 3, 2) subsystems {0: 'D8', 7: 'A1+E7'}
E6 Weyl polynomial degree 36 sum 51840
E7 Weyl polynomial degree 63 sum 2903040
E8 Weyl polynomial degree 120 sum 696729600
parabolic indices [2, 2, 3, 10, 16, 27, 56, 240]
2E6 cell degree 36 sum 1152
F4 cell degree 24 sum 1152
B4 cell degree 16 sum 384
3D4 cell degree 12 sum 12
exchange 5 involutions 7 letters 32 elements in the generated group
line radical at 3 symplectic and unitary representatives 9 9
line radical at 5 symplectic and unitary representatives 25 25
threshold comparisons 138 fixed minima [('A*', 7), ('A3', 8), ('C*', 8), ('C3', 12), ('O*', 13), ('O3', 14)]
positive and mutation tests passed
1CF2201B2CF8982E010CBBA195F1B07C125FFBC72BF55D50E62CE0F6FF29B40D
T06/Completion.md 88EDB992F0C74B8B7DEAE570E97E6FA29F44065BC0AA7B30B2A23D935E6BFE85
T06/Frames.md C8485B52DEBC5F3A4B73DB40FB63C669F78A686DF5D362B7ACF9F469A59ECFCB
T06/Numerical.md D90485B9FC51F4B7CFB1AD39E3C4426B12A0CFF05718AF20C5D3845A0ED966B5
T06/Low.md 38C2490C1FDF468D041D337E729FC73F9B0335554B03EDE42B9725BDEFB1C3FA
T06/Three.md E4B925A5019A633133BF0E35D82DD10D6C2900E3120236839E4B53C3FC61FB96
T06/Singles.md 56E7BCE2238FEFF4D41482C7A0A3007A111D3C0049BCD4A4D99A79F1404438D8
T10/Perfect.md 2247AE98636633828D958452B892DAA75D8F0F3C546C8B5D2D79EC17F464B8B7
T11/Thompson.md FA7B4D6A3EBDB7C7E54CF9563D6C8DDB7554A7FA3664984406D43A0982F6F5F9
T11/Orders.md BBD40068DB1895E7BC2072825B501E486516AEC2D6DCC2FE1DB564456DD023AB
T11/Diagrams.md 0DCFCD987F169E6F4BCDA0BE060A1725BDC348EC66E1035550B6C674721442BD
T14/Blocks.md 184C3673724811C741A845FDEE223237260D0CB2383C8AE2FABDD4F66A8EF583
T16/Exceptional.md F6DF35B59A32219CDB747A17F10461B891028B4AFCDA3730E2F561FF7C787958
T16/Chambers.md 315D9C3FA1916081C77D12A990E6AFC5DDC337A239FE2483ACAEEFC008B498D4
T29/Catalogue.md E474EFB067F7EBA0632D464E2668C942CCF6F7A8E4E2D3B83092C77120DB66B3
~~~

Negative controls include the stronger false pointwise bound
at codimension four, a changed highest root, omission of the affine
node, an equal-degree change to polynomial factors, folding
changes, a deleted letter of the exchange relation, reversal
of quaternion multiplication in the test, changed line data and
an insufficient reserve at a dimension boundary. See the assertions
in the script for the exact changes. This checks the indicated
calculations. It does not test the abstract group arguments by
enumerating examples.

## Use of literal witnesses

The table inputs are [T06 N1](../T06/Numerical.md) with their
reduction recorded in [T06 README](../T06/README.md) and
[T06 Checks](../T06/Checks.md). Use the supplied identification
with the indexed presentation, as in [T29](../T29/Catalogue.md).
In the upper-bound comparisons the important odd valuations are
20 at three, 9 at five and at most 6 above five. At valuation
at least 16 at three one also uses the indicated absences of
61, 73 and 1181 and the restriction on 41. The additional
[T06 P1](../T06/Three.md) application is separately conditional
on the perfect-cover test there. This record uses the cross-row
proofs for literal inputs. It does not certify a rerun here of
the coset enumeration at position 23 or the perfect-cover proof.

At position 23 the direct calculation is
[T11 Thompson T1–T8](../T11/Thompson.md). For the upper bounds
at 24 and 25 see [T11 Orders O2](../T11/Orders.md),
[Diagrams](../T11/Diagrams.md) and the fixed-input standard in
[Fixed F1–F3](../../HighRank/transfer/Fixed.md).
I checked the matching published statements in A. A. Ivanov,
[Y-groups via Transitive Extension](https://doi.org/10.1006/jabr.1999.7882),
*Journal of Algebra* **218** (1999), 412–435
([journal PDF](https://old.math.nsc.ru/conference/g2/g2s2/exptext/A.%20A.%20Ivanov-%281999%29-Y-groups%20via%20transitive%20extension.pdf)).
The defining diagram and relation are on pp. 412–413, Table I
on p. 414 gives the subdiagram indices including 2370830336,
27143910000 and 97239461142009186000 and identifications for
the two large groups. The words and Lemma 3.2 appear on p. 419.
Sections 3.8–3.9, pp. 429–431, concern the corresponding quotients
of $Y_{433}$ and $Y_{443}$. The direction of the presentation
comparison and central factors is significant. Only the fixed
orders or upper bounds enter T07. This is a source check on those
statements. The full reduction to arithmetic for those fixed
witnesses belongs to the cited rows.

## Review boundaries

For [Normalizer](Normalizer.md) and [TwoStep](TwoStep.md) the
critical interfaces are equality of canonical lists after recovery,
lifting of each simultaneous sign system over an odd kernel,
recognition of the actual supporting coordinate, and the difference
between a component and a quotient section. The displayed
thresholds are implications with the indicated inputs. Final
independent review and reconciliation of working dependencies
remain with the integrating team. Smaller fixed-block tests have
their own hypotheses, including the lift in [LowInner](LowInner.md).
No endpoint beyond the README table is inferred merely from
those tests.

## Additional maximum checks

From this directory also run

~~~text
python -B -X utf8 endpoints.py
~~~

[endpoints.py](endpoints.py) reads only the factorization
column of [45-orders](../../HighRank/projective/45-orders.md).
It uses the factor six relaxation at index 14 as in
[T06](../T06/Checks.md). These numbers test the arithmetic
on the recorded bounds. Their applicability to a supplied
literal witness is the separate issue treated in the
ledger. The recorded input hash is over the file as read.

The signed exchanges are integer actions on the three
lines and on the quaternion basis of the three binary
planes. The checks enumerate all 155 three-spaces of
the compact five-dimensional system of ShortExchange V2
and the hyperplane omissions in Maximum P2. For the fixed
blocks they cover all $d$ through 40, all $d\le n\le d+a$
of the required parity, at parameters 3, 5, 7, 9, 25,
27, 49. The splits, polarities, scalar and descent cases
are generated by the matrix alternatives, and at the
small signatures the simple order divisibility tests
include either sign. Partial recovery in P6 checks only
the K1 dimension. Its proof does not use full recovery
at arbitrary involutions. Negative controls change a
quaternion sign, retain a smaller testing subspace, omit
a third position, lower a dimension, drop the order
exclusion, remove the second quadratic block or drop
membership of the central involution in the second
symplectic block.

Observed output, followed by SHA-256 of the script and
the corresponding cross-row input versions, was

~~~text
signed exchange A and O passed
P2 omissions 75 V2 witnesses 3600
order input SHA256 e552c4814ce0e3f64dbf12189e941090dc69731fac78d9cb5f5bc6315070a3e4
divisibility rows [((13, 1), [19, 20, 24, 25]), ((16, 41), [25]), ((10, 121), [25]), ((10, 61), []), ((18, 1), [25]), ((16, 73), []), ((16, 1181), [])]
natural cases [('P2', 1008), ('P4', 1736), ('P6', 6712), ('descent', 528), ('dual', 448), ('extension', 616), ('polarity', 672), ('split', 16688)] minima [('A', 5), ('C', 6), ('O', 9)]
small signatures 69 total 28408
positive and mutation tests passed
2CB1C43EE9003C436E84388B4537250B7F1BDA98A45D86C78C2FACADA0EBF64C
T06/Corollary.md BD25A80B722234E4C9959B63654AF9AA2E54BED342BF7EB3C15B4CDA0F77B7C5
T06/Ten.md 7ADBD34A1296FEA0F059C2A4D524189B49652DFE293C9517EA0B1CC50C41EC3B
T06/Singles.md 56E7BCE2238FEFF4D41482C7A0A3007A111D3C0049BCD4A4D99A79F1404438D8
T06/Maximum.md A6A7D7D1510B80F92E46A27FA321DCB1F869EDB8D23265763EB0F2C5C5D67E2D
T06/Endpoints.md BE4227C491F0604FC290280DDAFFCF0C448C7358DD5CC206DA03B9B9FE44798F
T06/README.md F79E9FF9AF04ECAC8598ABD433BDB4D30730FD4CD2744847312D680336D2BD08
T10/Perfect.md 2247AE98636633828D958452B892DAA75D8F0F3C546C8B5D2D79EC17F464B8B7
T11/Orders.md BBD40068DB1895E7BC2072825B501E486516AEC2D6DCC2FE1DB564456DD023AB
T14/Blocks.md 184C3673724811C741A845FDEE223237260D0CB2383C8AE2FABDD4F66A8EF583
~~~

The new maximum argument uses the four-position conclusion
of [Z1](../T06/Corollary.md), including its vanishing statement.
In P2 only the containment from the diagonal value into the
pure value on the larger component is required. The reverse
comparison of unequal lists is avoided. K3 uses singleton
support in the layer after the operators have been shown
to be inner. The special central-involution test in K4
is restricted to the pure double case in P4. The original
all-occurrence claims have the separate input scopes in
[README](README.md).
