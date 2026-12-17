# AA-B. Additive paper, handoff record

17 December 2026. This record covers the additive result AA-01 only. The archive contains no tagged release or claim of formal verification. The author has checked the argument, the changes and the consumers at the scope of [AA-03–09](paired.md). The surviving doubts and alternatives from the development are separated in the [findings](../FINDINGS.md).

## AA-B1. Signed-off mathematical content

I checked the assembled manuscript including the opening theorem, final theorem and corollary. The version identified here is the one I submit for the joint handoff.

| Item | SHA-256 |
|---|---|
| [06 TeX](../drafts/06/paired.tex) | `6c6c86c6c168895caab5bd5e8aa46bdcd6e55a4a3ba890cbecffd2fcc22771dd` |
| [06 PDF](../drafts/06/paired.pdf) | `23e99bb9e2e7f8ee70389197cd4e2a5f0ba2251cb7d9bbd98233f74102f4da16` |
| [06 part map](../drafts/06/paired.tsv) | `675e9465889ce134f9a90b0c49cddbaa3b8012a380a6bced0f6e8183f8b2d7ee` |
| [06 draft manifest](../drafts/06/SHA256SUMS) | `54a923473929939cc6331e10dd8480c78f429aa3a80993d69a2fea6e0fbf5509` |

The [signed-off content manifest](../ADDITIVE-SHA256SUMS) covers these files, prior additive drafts, numerical diagnostics, the join and splice scripts, local mathematical sources and the application and assembly checks. It is a checksum inventory, with no cryptographic signature. The ten incorporated proof inputs are preserved verbatim inside the standalone TeX file at the line ranges of the part map. Their hashes bind the argument to the source roles. The three contributing sections on [Weyl tests](../../arrays/PROJECT.md), [conditional atoms](../../rank-recurrence/PROJECT.md) and [small Weyl moments](../../moments/PROJECT.md) are the settled versions provided for assembly. Further review reported on the 05 atom join is limited to that scope. This record does not claim an independent review of every step.

## AA-B2. Revision checks

The manifests of [01](../drafts/01/SHA256SUMS), [02](../drafts/02/SHA256SUMS), [03](../drafts/03/SHA256SUMS), [04](../drafts/04/SHA256SUMS) and [05](../drafts/05/SHA256SUMS) are preserved. The first three were local sections successively adding the rectangle and paired-law arguments. The local version in 04 makes the smaller positive lower bound $a_{**}$ explicit for the paired group. Its descendants through 06 agree. In 04–05 the two unchanged endpoints of this change are the Weyl pure-state statement and its positive lower correlation output. The revised treatment of finite-order eigenprojections and compatibility of the linear edit are checked in AA-05 and AA-08. The exact change to the two array inputs is visible by comparing 04 and 05 via their maps. The 05–06 change is confined to the wrapper as shown by AA-B3. It separates the binary result and adds versioned source attribution. AA-09 checks this in context. The former [driver](../notes/drivers/paired-05.tex) is retained. The final [driver](../paired.tex) is also included.

## AA-B3. Reproduction

Use Python 3.9.6 or a compatible Python 3 with the standard library, Tectonic 0.17.0 for the reading copy, a populated local TeX bundle for cached mode, and a SHA-256 utility. Run from the arithmetic folder. The first block only needs the additive archive.

```sh
shasum -a 256 -c ADDITIVE-SHA256SUMS
for d in 01 02 03 04 05 06
do
  (cd "drafts/$d" && shasum -a 256 -c SHA256SUMS) || exit 1
done
python3 -I -B checks/splice.py | cmp - checks/splice.txt
python3 -I -O -B checks/splice.py | cmp - checks/splice.txt
mkdir -p build
tectonic -C --keep-logs -o build drafts/06/paired.tex
```

The typeset 06 PDF was produced from the inlined source in a scratch build directory. Byte identity of a rebuilt PDF is unnecessary because PDF metadata and the typesetting bundle can vary. The final compilation completed without diagnostics. A prior URL font request missed a cached font. The links use text labels with the preprint version and give the same URLs. The numerical tests and their negative controls are documented in [AA-T1–3](finite.md). The proof itself needs none of the scripts or their outputs.

With the exact sibling files of the map in position, a second check regenerates the assembled bytes.

```sh
python3 -I -B join.py | cmp - drafts/06/paired.tex
python3 -I -B join.py --map | cmp - drafts/06/paired.tsv
```

I replayed both checks. [join.py](../join.py) expands the permitted one-line inputs without changing any constituent bytes. [splice.py](splice.py) independently inverts the indexed ranges into drivers and input hashes. It rejects a missing header, duplicate part, malformed boundary, mismatched hash, wrong driver, duplicate label, unknown reference, missing citation or unexpected change of proof input across the specified versions. Its [output](splice.txt) has ten parts, 96 labels and 192 references in the latest draft. These are integrity checks only. The mathematical signoff above rests on the arguments and [application checks](paired.md).

