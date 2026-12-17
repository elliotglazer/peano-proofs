# PGD checks and reproduction

These controls are independent finite diagnostics and build checks. No numerical program is used as a proof of an infinite or universal assertion. The recorded interpreter was Python 3.9.6, with its standard library only and assertions enabled. The typesetter was Tectonic 0.17.0 using a pre-existing cache. Use the project checkout with neighboring handoffs at the relative paths in [sources.sha256](sources.sha256). From the directory containing [direct.tex](../direct.tex) run

```sh
mkdir -p build
shasum -a 256 -c SHA256SUMS
shasum -a 256 -c checks/sources.sha256
for name in chain templates pins
do
    python3 checks/$name.py >build/$name.out
    cmp checks/$name.out build/$name.out
done
```

* [chain.py](chain.py), [output](chain.out). Integer exponents of roots of order 36 test a three-stage derivative list, including its scalar. It compares explicit products over mixed subsets with successive products, including the empty-set scalar. A wrong conjugation fails. A toggle test in order 12 includes higher-order cancellation. All 32,768 normalized binary truth tables on four sites are tested at every eligible degree from two through four, using coefficient inversion, every translation and integer denominators. Finally the expanded square identity is checked on all normalized fourth-root functions on the cyclic group of order four, for three nominal degrees, by exact rational pairs. That last identity is algebraic and does not require all these functions to have those degrees.
* [templates.py](templates.py), [output](templates.out). The test of fixed heads uses exact rational pairings on six nontrivial groups and the trivial group. The discrepancy threshold uses two copies of each coordinate generator. A second test uses Walsh projectors for the negative binary quadratic. Its recursion is justified in [the ordering note](../notes/ordering.md). In the Walsh basis a trace-one mixture has nonnegative weights. Deleting entries between unequal values at a loop in the word basis is averaging each weight with the weight obtained by toggling just that Walsh loop. Thus exact dephasing is the fair-loop condition. The recursion tests four sizes, with adverse controls for a single loop, nongenerating suffix and ambiguous rank predictor.
* [pins.py](pins.py), [output](pins.out). The script checks 28 pinned files and seven exact component inclusions in R37–38. It compares the two current components with their 04 snapshots and the relevant assembly excerpts after numbering the citations. It checks each R38 source label at its actual line and matches the reported numbers and pages to the integrated reading lists. These are consistency checks of the supplied index, not independent derivations of pagination. The initial harness used the wrong input header names. Following the input header `article` and `print_number` fixed that parsing error before the recorded successful run.

For a local typesetting check of the components in isolation, [scope.py](scope.py) supplies dummy declarations for missing references. It tests syntax only. With a populated Tectonic cache, use

```sh
python3 checks/scope.py direct.tex tail.tex
tectonic -C --keep-logs -o build build/scope.tex
```

I also used the parent assembler on the complete articles, without dummy references. From this same directory, when the current sibling modules are those being integrated, run

```sh
for name in gaps fifths
do
    python3 ../../phase-root/log/assemble.py "$name" --build "build/$name"
    tectonic -C --keep-logs -o "build/$name" "build/$name/$name.tex"
done
```

The two article builds succeeded with the sources then present. My [gap assembly](../../../phase-root/log/drafts/01/gaps/gaps.tex) was identical to parent 01, SHA-256 `d29f8f001af6fa4e73edcefca29dbb26dd66eac32035f6ffc2a1e16841467111`. The fifth-root build SHA-256 `0b56b7ad27f58f3cf53d6f9b1f6dc30053ddb14be60a311881066d8181d823ed` differs from [parent 02](../../../phase-root/log/drafts/02/fifths/fifths.tex) only in the bracketing and explanatory wording of the numerical section noted at PGD-F12. The pin test uses the preserved parent 02 version and the gap 01 version. Both contain the exact current PGD text after citation replacement. Later changes to unrelated sections may change a full output digest. PDF byte equality is not used. No cached packages, private paths or typesetter transcripts are required for the mathematical checks.
