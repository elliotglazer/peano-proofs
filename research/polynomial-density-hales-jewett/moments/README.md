# Research guide for the moment arguments

The mathematical guide is [PROJECT.md](PROJECT.md). Read the [source and verification ledger](checks/application.md) with the [full binary proof](binary.tex). The [joined research PDF](build/binary-read.pdf) is a typesetting check, including chapters that define its inputs. It has its own numbering. The [article assembly](../join/drafts/02/ordered-squares.tex) has all the surrounding arguments. Neither these research PDFs nor their wrappers are substitute release manuscripts.

The [additive reduction](small.tex) and [polar transfer](flags.tex) are earlier separate results. See the [research PDF](build/read.pdf) with those two sections for the short singular-vector route and the more general transfer. Only the sampling portion of the latter is required for the binary assembly. The [additive notes](notes/route.md), [interpolation alternatives](notes/flags-and-loops.md), [covariance calculations](notes/local.md) and drafts are retained with the results. HJ-M08 records the restriction on attempts to pass to other alphabets. The next potential extension would have to preserve a common exterior across the full alphabet of edits, or prove comparable separation estimates directly there.

## Revision trail

* [Additive 01](drafts/01/small.tex), [02](drafts/02/small.tex) and [03](drafts/03/small.tex) are successive manuscript drafts, with the last equal to the current result. [Polar 01](drafts/01-flags/flags.tex) is the current polar transfer. [Additive driver 02](drafts/02/read.tex) and [driver 03](drafts/03/read.tex) are historical snapshots. In the current reader the external additive sources changed after build 03. The older sources used there are in [the earlier Weyl directory](../arrays/drafts/weyl-03/waves.tex), with [a version crosswalk](checks/inputs-03.txt). Builds 04 and 05 used the updated sources. Only the page bottom style changed in the current reader after 04. [Build 04](checks/build-04.txt) had a vertically underfilled page.
* [Binary 01](drafts/01-binary.tex), [02](drafts/02-binary.tex), [03](drafts/03-binary.tex) and [04](drafts/04-binary.tex) are successive source snapshots. Builds 02–04 use the corresponding manuscript number. Build 05 uses 04 with the new clarification of the orbit law in the separation chapter. [Binary inputs 03](checks/inputs-binary-03.txt) use [the older separation text](../root/drafts/03/plateau.tex) and [the older diffuse argument](../bridge/drafts/03-short.tex). [Inputs 04](checks/inputs-binary-04.txt) include the current diffuse clarification. [Inputs 05](checks/inputs-binary-05.txt) are the subsequent test with the updated separation text.
* The failed compilations remain as [additive build 01](checks/build-01.txt) and [binary build 02](checks/build-binary-02.txt). The corresponding draft readers need the same relative inputs as their current counterparts and are retained for provenance. [HJ-M19](checks/application.md) explains the corrections. The current [additive](checks/build-05.txt) and [binary](checks/build-binary-05.txt) builds passed.
* [SHA256SUMS](SHA256SUMS) covers the local handoff. The input lists preserve paths and hashes at each recorded build. A later edit to a sibling module may require the snapshot with the listed hash. Historical tags and draft hashes identify the original review scope.

## Reproduction

With Tectonic 0.17.0, a populated package cache and Python 3.9.6, use this directory as the current directory. Run with Python assertions enabled.

```sh
shasum -a 256 -c SHA256SUMS
shasum -a 256 -c checks/inputs-binary-05.txt
shasum -a 256 -c checks/inputs-05.txt
python3 checks/relations.py | diff -u checks/relations.txt -
tectonic -C --keep-logs -o build binary-read.tex
tectonic -C --keep-logs -o build read.tex
```

The last two commands rebuild typesetting only. The exact integer diagnostic and its negative controls are explained in HJ-M18. No numerical computation is a premise. The files are original mathematical notes, source drafts, typed checks and build artifacts except for indicated reproductions of the local sections by their drivers. The sibling preprint materials are cited by edition and digest in the project guide.

