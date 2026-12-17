# PO5-F6 · Correction on the early sparse draft

17 December 2026. In preparing the cumulative index I found that the archived [sparse.tex](sparse.tex), 3a1646f3, contains the five-line [reader](../../checks/sparse.tex). The reader and the early article draft shared that file name. The [intermediate manifest](../../SPARSE-SHA256SUMS) already records the identical hashes. This is a gap in byte-level coverage of the early sparse article, distinct from the preservation of its diagnostic program and output or the first fifth-root module.

The contemporaneous [audit](../../checks/sparse.md) records a change from lowercase m for the coefficient mass and a capital per-fiber mass in 62bd280a to the convention in 385d4e14. The original D01 text could not be located in the retained files. The assembled working copies already used the D02 convention. [The reconstruction](sparse-reconstruction.tex) is made from [D02](../02/sparse.tex) by first replacing the capital M with lowercase m, then changing m with subscript w to capital M with subscript w throughout, and adding an identifying comment. This recreates the mathematical argument in the earlier convention. It does not reproduce the recorded prefix 62bd280a and no machine comparison with the first text is claimed. There is no evidence in the surviving notes of a different mathematical argument in D01.

The article uses [sparse.tex at 385d4e14](../../sparse.tex) identical to the retained D02 source. The [final claims ledger](../../checks/ledger.md), [working argument](../../notes/sparse.md), [full finite audits](../../checks/sparse.md) and [downstream checks](../../checks/application.md) refer to the surviving version. No step relies on reconstructing the earlier bytes.

## PO5-F7 · Corrected reconstruction, same day

The earlier reconstruction above is superseded. A second check identified the exact issue in the notation change. The replacement of lowercase m with subscript w had inadvertently altered four LaTeX summation commands. Dropping the identifying comment line of [the superseded file](sparse-reconstruction.tex) and changing the four occurrences of the string \(\backslash\)suM_w to \(\backslash\)sum_w gives the [corrected reconstruction](sparse-corrected.tex), SHA256 62bd280ab13dcbf7371946e24d1a0bff23e0813bd83013b1b8d33014298f9c0c. Its first eight hexadecimal digits match the digest prefix in the contemporaneous [record](../../checks/sparse.md). I have no independent full D01 digest from that time and do not assert full digest equality with a prior file.

The following comparison from the log directory confirms the reconstruction and the exact correspondence to the retained D02. The D02 manuscript and its checks are unchanged.

~~~sh
python3 - <<'PY'
from pathlib import Path
from hashlib import sha256
old = Path('drafts/01/sparse-reconstruction.tex').read_bytes().split(b'\n',1)[1]
assert old.count(b'\\suM_w') == 4
early = Path('drafts/01/sparse-corrected.tex').read_bytes()
assert old.replace(b'\\suM_w',b'\\sum_w') == early
assert sha256(early).hexdigest().startswith('62bd280a')
final = Path('sparse.tex').read_bytes()
assert final == Path('drafts/02/sparse.tex').read_bytes()
assert final.replace(b'M',b'm').replace(b'm_w',b'M_w').replace(b'\\suM_w',b'\\sum_w') == early
PY
~~~

For provenance, the first inventory is [FIRST-SHA256SUMS](../../FIRST-SHA256SUMS), SHA256 71dc7d0110af9d2775a4b6d37d9e18bca1b9bd7abd23e0eabede574f36c8d8eb. Its first versions of the [guide](../../RESEARCH-d1.md), [ledger](../../checks/ledger-d1.md) and [this note](sparse-provenance-d1.md) are preserved with suffix -d1. All remaining listed files are unchanged. The definitive current manifest is [SHA256SUMS](../../SHA256SUMS).
