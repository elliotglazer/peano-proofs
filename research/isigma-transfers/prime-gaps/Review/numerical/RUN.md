# Recombination at 256 frequencies

Author check of 19 December 2026. The [source](endpoint.py) was supplied on standard input to 64-bit CPython 3.12.16, using its standard library and assertions. The two arguments are a checkout of [6edd00c8](https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378) and the original [verification ZIP](https://jihaoliu.org/papers/prime-gaps-156-verification.zip). The equivalent invocation with those paths in the two environment variables is

```sh
python -B -X utf8 -I - "$CHECKOUT" "$ZIP" < endpoint.py
```

The check reads inert data. No archive member is extracted or executed. The proof of enclosure and the earlier full run are addressed in the [application note](../numerical.md). The two altered row tests change the first high radius to a negative value and transpose the first two pairs. The two decreased caps are tests of the radical comparisons with the specified input bounds.

| File or stream | SHA-256 |
| --- | --- |
| `endpoint.py` | `3f85f087ab8a39522f6b834252e6fc22b67a20cc8c9c730d3b217d6a43e608a2` |
| `research/prime-gaps-156/SHA256SUMS` | `3f7578e8a732c68eb8c9635088a89b9a7cdef21dc3c0587967956a96dd25e0ab` |
| Verification ZIP | `356e3b1e6a5bc5b8177694fff1e8a786735658d92a7b67b98186470122a3fbcc` |
| Output in UTF-8 with LF including final newline | `8067d7092783cd7a33d4ff21209a9344ecda2992934688a2740db8d4f7a2fff5` |

The exit status was zero. The three dyadics below are the low center sum, high center sum and sum of all errors, with total-frequency multiplicities already applied.

```text
Release 55, ZIP 613, internal pins 612, input digests 6, recorded width change matched
Witness, prices and shares, mixture, corrected rows, forms and Gauss rules matched
low centers identical, changed errors and maximum 571 1/9444732965739290427392
high centers identical, changed errors and maximum 1474 5/9444732965739290427392
Exact dyadic -57093654324989611440684719119 times 2^(-100)
Exact dyadic -7519067387625812416955 times 2^(-93)
Exact dyadic 333968011305874689699713612830389881504797 times 2^(-154)
Signed ceilings -45038951833186840 -759231783144 16087628109819
Negative high radius and transposed pairs rejected
Norm upper and base lower 999999664309128360 955507995706169844
Correction inputs 133000692806734 12167617920776337
Loss ceilings 19679649802718 302887000899400 135521313791279
Both one-unit reductions in the radical tests rejected
Cost upper, margin lower and lower after mesh loss 954976963730268195 72944011408252 62944011408252
Separate radius ceilings summed, Appendix L cost for errors, coarser tail comparison 14624651918023 14770898948204 954975647003106580
```
