# P4-T06 · Replaying historical assemblies

Run with Python 3.9 or later from the directory containing `combine.py`. The program uses the standard library and reads the preserved files in this handoff. A copy of [the output](check_history.tsv) gives exact assembly line ranges (one-based, inclusive, excluding the marker), source files and hashes.

```sh
python3 -I -B checks/check_history.py > history.tsv
cmp checks/check_history.tsv history.tsv
```

The check verifies the `checks/g*-manifest.txt`, `checks/a*-manifest.txt` and [review-01](review-01-manifest.txt) entries for the preserved drafts. It compares each self-contained `drafts/a*/pl4.tex` against the available individual sources. Each module in the assembly must equal the UTF-8 source with trailing whitespace stripped and one newline appended, the transformation used in [the assembler](../combine.py). The snapshot hash in the last column refers to the original source before that operation. Each assembled draft must reproduce byte for byte, including the inserted document wrappers. If multiple snapshots agree after normalization the table gives one match. This does not claim chronological priority or identify which copy was used on disk. In particular the two early disk modules are given by [the first reading copy](../drafts/review-01/cloud-disk.tex), with one extra trailing newline before assembly. The category module of a0 matches [this version](../drafts/review-01/cloud-calc.tex), while [the P4-A04 inspection](arithmetic-review.md) expressly covers [the second category draft](../drafts/cloud/02-cloud-calc.tex). The later a1 uses [the fourth version](../drafts/cloud/04-cloud-calc.tex).

The hashes of all files selected in the final column are included in the output and therefore checked in an exact replay. Negative controls reject a directory traversal, a path in a different version, a duplicate module and a truncated document ending. This verifies the source correspondence only. It cannot validate the proofs, the content of changed passages or the mathematical interpretation of a review.

## Initial result through a1

The two draft assemblies comprise 70 module occurrences. Each one matched. These are the hashes at this stage.

| File | SHA-256 |
| --- | --- |
| [Program](check_history.py) | `32078a2a2e6d1a82c24c64ba782804319d2c0b3f28ca94628426a7beb6639b2c` |
| Table through a1 | `98e49a6e5e71b75b4b0ad28653a1191f3dac03b5fdedbf4898a6989778a848e7` |
| [a0](../drafts/a0/pl4.tex) | `49bfd42ee53510274ead57591ead030bf8a0301465469262214fa74139ea58a5` |
| [a1](../drafts/a1/pl4.tex) | `8ba20e14daf2a828bcb565442f25e46ea285bb6012850e0931fe4992d662ae56` |

If a later assembly has been added, the initial table is the header and the rows of a0 and a1. See [the offline replay manifest](replay-manifest.txt) for the full table in the handoff.

## Further binding through a2

[The original table through a1](../drafts/a1/check_history.tsv) keeps the preceding hash. [The table through a2](../drafts/a2/check_history.tsv) has SHA-256 `126eb0b127a9e51d1470c93165d77963cf84a85c377c7351d7fe8345dfbd7251`. All 105 source occurrences match. The [third assembly](../drafts/a2/pl4.tex), SHA-256 `f093d9bb7158cb0d8f8fa4ca56862126c8a1db1b1778a6d94f4f727ea70ec0fa`, includes the symmetric kernel and mixed-row changes, the new winding calculation in g11, the gauge and cut-order changes in g12 and the choice of square root in g13. The category, grid and weight sources used are 06, 04 and 04. P4-T08 and the g14 marked-turn correction postdate it.

The [replay table at a1](../drafts/a1/replay.tsv) and [its manifest](../drafts/a1/replay-manifest.txt) describe ten scripts. At a2 the [table](../drafts/a2/replay.tsv) and [manifest](../drafts/a2/replay-manifest.txt) describe twelve, adding P4-T07 and P4-C05. Use the [current table](replay.tsv) when running the checks over the full history. In particular, the history script discovers the preserved versions, so a replay of an earlier row count uses the corresponding initial block of the full output.


## Further binding through a3

| File | SHA-256 |
| --- | --- |
| [Fourth assembly](../drafts/a3/pl4.tex) | `c4d408c1df103b1f10c9ede0b6a9c96302c7f6f8d3dcfb59eb293a1ebd4eb0c1` |
| [Assembly source table](../drafts/a3/check_history.tsv) | `352cb12e7bb707ddf8d4a8af7664139818adc49d6132f514a12e96f3174154a1` |
| [Commands](../drafts/a3/replay.tsv) | `93ed3aea9adba7eb914ce18767393229893cae6335201a6d278cfbb8faed0304` |
| [Program and output inventory](../drafts/a3/replay-manifest.txt) | `4ae95c3c46a1fb00df4926c835e4a20f24f3a36d4fd4f5fc827bbad5173d275e` |

All 140 source occurrences match. The a3 assembly changes just five sources from a2, to disk 03, top 03, grid 07, weight 05 and g14 page. At that stage `python3 -I -B combine.py --draft --verify drafts/a3/pl4.tex` confirmed 35 modules, 305 labels, 1,073 references and six sources with the explicit working marker still present. Tectonic 0.17.0 with `--only-cached --keep-logs` produced 215 pages. All 13 commands matched the archived outputs on Python 3.9.6, adding P4-T08 to the a2 list.

The historical reconstruction via `check_history.py` works from the preserved module copies even after revisions to the live modules. Running `combine.py` against a historical file requires running it at that file's version of the modules instead. No PDF byte comparison is used in P4-T06.


## Further binding through a4

| File | SHA-256 |
| --- | --- |
| [Fifth assembly](../drafts/a4/pl4.tex) | `6262d5f3edce130a7074e7089bfd11f3d204b3876977fe6e6ee90751cd332a33` |
| [Assembly source table](../drafts/a4/check_history.tsv) | `c17f4998e73fe74738d3e38c79d7eef865b80581f125820749eed8bd85b5cb5a` |
| [Commands](../drafts/a4/replay.tsv) | `9e6eea28887f1581cb12c9fc4b899b0c84d329d718dae550118afa10707a8e44` |
| [Program and output inventory](../drafts/a4/replay-manifest.txt) | `2072627c5cbeaef50cbabfc18a60d99762e8a8df79a3db104a64352a976717b4` |

All 175 source occurrences match. Compared to a3, the inputs changed to calculation 08, cap 05, graphs 04, g15 handles, g16 assembly and g17 charge. At that stage `python3 -I -B combine.py --draft --verify drafts/a4/pl4.tex` confirmed 35 modules, 305 labels, 1,079 references, six sources and the working marker. Tectonic 0.17.0 with `--only-cached --keep-logs` produced 217 pages. All 14 commands matched on Python 3.9.6, adding P4-C06. In the table each uses `python3 -I -B`. The separate invocation of that last diagnostic with `-X utf8` gives the same bytes.


## Further binding through a5

| File | SHA-256 |
| --- | --- |
| [Sixth assembly](../drafts/a5/pl4.tex) | `7e850572fcba84e2a3f39ab76986d6440b357953cf722a14891932bb8d67b30e` |
| [Assembly source table](../drafts/a5/check_history.tsv) | `9809adcde023a82cde7bcc2361b02eb7b78ce7402e362f4c2afd8f78d6a59e36` |
| [Commands](../drafts/a5/replay.tsv) | `9e6eea28887f1581cb12c9fc4b899b0c84d329d718dae550118afa10707a8e44` |
| [Program and output inventory](../drafts/a5/replay-manifest.txt) | `356066dfbc0b61c79ebe1396526ee57bfafbd993e3b186d28d7bf623d8e85de4` |

All 210 source occurrences match. Compared to a4, the inputs changed to g21 front, g18 pins, calculation 10, cap 06, g20 polygon and g20 sew. At that stage `python3 -I -B combine.py --draft --verify drafts/a5/pl4.tex` confirmed 35 modules, 306 labels, 1,096 references, six sources and the working marker. Tectonic 0.17.0 with `--only-cached --keep-logs` produced 220 pages. All 14 commands matched on Python 3.9.6. The [history script](check_history.py) includes the new complete assembly in the comparison, so its tab-separated output and the program and output inventory change from a4.


## Further binding through a6

| File | SHA-256 |
| --- | --- |
| [Seventh assembly](../drafts/a6/pl4.tex) | `b3cb9215c4a5cc6e0e8cd48fbb8407648ac9d73dbb9beef8661506174b1d9748` |
| [Assembly source table](../drafts/a6/check_history.tsv) | `84a73efb0af888d4479c444f2633b620732f1150d9b7821cf917fd0e8629313d` |
| [Commands](../drafts/a6/replay.tsv) | `9e6eea28887f1581cb12c9fc4b899b0c84d329d718dae550118afa10707a8e44` |
| [Program and output inventory](../drafts/a6/replay-manifest.txt) | `7867d7c3d3b82b3f39b8f34f7a578860dae5532a92a833277cb6d4c11121df81` |

All 245 source occurrences match. Compared to a5, the inputs changed to cap 07, g22 charge and g22 page. At that stage `python3 -I -B combine.py --draft --verify drafts/a6/pl4.tex` confirmed 35 modules, 306 labels, 1,099 references, six sources and the working marker. Tectonic 0.17.0 with `--only-cached --keep-logs` produced 220 pages. All 14 commands matched on Python 3.9.6. Only the assembly table in P4-T06 changed among the outputs.


## Further binding through a7

| File | SHA-256 |
| --- | --- |
| [Eighth assembly](../drafts/a7/pl4.tex) | `54f31193a633f7bc67c7a50a367c93839d116e23fae25825c2e1a7e76daa8175` |
| [Assembly source table](../drafts/a7/check_history.tsv) | `80dd5ffcf097d476ab55a701eae6538ccaf94dfe7ea5980df6e2e8bb9365afe2` |
| [Commands](../drafts/a7/replay.tsv) | `9e6eea28887f1581cb12c9fc4b899b0c84d329d718dae550118afa10707a8e44` |
| [Program and output inventory](../drafts/a7/replay-manifest.txt) | `f2034e3e3039c0c3d483918220cc7c9da2ae7f40690f0630d390a919afff74b6` |

All 280 source occurrences match. Compared to a6, the inputs changed to top 04 and cap 09. At that stage `python3 -I -B combine.py --draft --verify drafts/a7/pl4.tex` confirmed 35 modules, 306 labels, 1,101 references, six sources and the working marker. Tectonic 0.17.0 with `--only-cached --keep-logs` produced 221 pages. All 14 commands matched on Python 3.9.6. Only the assembly table in P4-T06 changed among the outputs.


## Release input comparison for v1.27.0

The [standalone source](../../../releases/v1.27.0/pl4.tex), SHA-256 `8ea1aec35f21a73e214ed06104b75e5b31fed1ce29c278d88ca12a0ad6cd63e0`, contains 35 modules. It reproduces a7 with exactly the following three substitutions in the same order. Source-line numbers use the same convention as [the a7 table](../drafts/a7/check_history.tsv).

| Source | Standalone lines | SHA-256 of source before assembling |
| --- | --- | --- |
| [g25 opening](../drafts/g25/front.tex) | 56–275 | `02a34f0b3c4b3bea7781140f17b515943aa96ba1deb3b4e4760720a49cc25bcf` |
| [g26 motions](../drafts/g26/motions.tex) | 1542–1945 | `9d9367e31e718cd92c96b31840a6922dcade2d02c0e6b86c1dd26c695aa4a125` |
| [g26 page](../drafts/g26/page.tex) | 18483–19593 | `bb4c1a0e3b199e45111d55e2651a310ae0c351d77f29293f518135bf173d9fae` |

The other 32 modules agree after normalization. In the a7 column of ranges subtract one from both ends for `numbers`, `linear` and `chains`. Add one to both ends for `polygon`, `sew`, `assembly`, `end` and `references`. The remaining unchanged modules keep their old line ranges. The three files above are included in [the g25 digest](g25-manifest.txt) and [the g26 digests](g26-manifest.txt) tested by P4-T06. The current program gives the identical a7 history output, including all 280 earlier source occurrences.

To compare without editing any input, run from `research/pl4/` on the recorded release. The last command of the first group also checks all the label, citation and draft conditions.

```sh
LC_ALL=C shasum -a 256 -c checks/g25-manifest.txt
LC_ALL=C shasum -a 256 -c checks/g26-manifest.txt
python3 -I -B combine.py --verify ../../releases/v1.27.0/pl4.tex
```

This further comparison uses the parsing function of P4-T06 and reads just the preserved assemblies, sources and input table. Python 3.9.6 gave `35 modules, 32 unchanged, 3 replacements`. The path names in this recipe are for the published tree.

```sh
python3 -I -B - <<'PY'
import csv, hashlib, pathlib, runpy
parse = runpy.run_path('checks/check_history.py')['parse']
old = [r for r in csv.DictReader(
    pathlib.Path('drafts/a7/check_history.tsv').read_text().splitlines(),
    delimiter='\t') if r['assembly'] == 'a7']
new = parse(pathlib.Path('../../releases/v1.27.0/pl4.tex').read_text())
assert len(new) == len(old) == 35
changes = {'front.tex': ('g25', 56, 275), 'motions.tex': ('g26', 1542, 1945),
           'page.tex': ('g26', 18483, 19593)}
seen = set()
for previous, (name, first, last, text, _) in zip(old, new):
    assert previous['module'] == name
    prior = pathlib.Path(previous['snapshot']).read_bytes()
    assert hashlib.sha256(prior).hexdigest() == previous['snapshot_sha256']
    assert (prior.decode().rstrip() + '\n' != text) == (name in changes)
    if name in changes:
        tag, i, j = changes[name]
        assert (first, last) == (i, j)
        assert (pathlib.Path('drafts') / tag / name).read_text().rstrip() + '\n' == text
        seen.add(name)
    else:
        delta = (-1 if name in {'numbers.tex', 'linear.tex', 'chains.tex'}
                 else 1 if name in {'polygon.tex', 'sew.tex', 'assembly.tex',
                                    'end.tex', 'references.tex'} else 0)
        assert (first, last) == (int(previous['first']) + delta,
                                int(previous['last']) + delta)
assert seen == set(changes)
print(len(new), 'modules,', len(new) - len(seen), 'unchanged,', len(seen), 'replacements')
PY
```

All 14 local replays and the separate full upstream byte comparison also passed on this version. The [verification inventory](../VERIFICATION.md) binds the executable inputs and outputs. P4-R18–19 address the mathematical changes. The extra comparison here is an audit of the edition only.

