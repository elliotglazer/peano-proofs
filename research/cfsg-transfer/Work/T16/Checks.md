# Finite checks and sources

## 1. Replaying the numerical arguments

Start in the transfer directory containing `B5`, `B6`,
`HighRank`, `Shared` and `Work`. The source tree used for
the common files is the baseline
`a353e318d13a88a08780c78c7e65853d8389bec6`.
The arithmetic specification is [v2 §3](../../../../releases/cfsg-v2.0.0/cfsg.tex).
All six runs completed with exit code zero using CPython
3.12.16, NumPy 2.3.5 and unsigned byte strings for the
small permutations. The commands use the same interpreter
for all files. They print the data, with no output path
or installation required.

```text
python -B -X utf8 Work/T16/signed.py
python -B -X utf8 Work/T16/residual.py
python -B -X utf8 Work/T16/exceptions.py
python -B -X utf8 Work/T16/reciprocal.py
python -B -X utf8 Work/T16/eleven.py
python -B -X utf8 Work/T16/spin.py
```

The observed standard outputs are stored with LF endings.
For a byte-level comparison the following Python fragment
uses the current interpreter and leaves all inputs intact.

```python
from pathlib import Path
import subprocess
import sys

for stem in ("signed", "residual", "exceptions", "reciprocal", "eleven", "spin"):
    source = Path("Work/T16") / (stem + ".py")
    run = subprocess.run([sys.executable, "-B", "-X", "utf8", str(source)],
                         check=True, stdout=subprocess.PIPE)
    if run.stdout != source.with_suffix(".txt").read_bytes():
        raise ValueError(stem)
    print(stem, "matches")
```

| Replay | Observed output | Mathematical use |
| --- | --- | --- |
| [signed.py](signed.py) | [106 lines](signed.txt) | All signed images at 0–6,9,10, centralizers and outer bounds, inner and outer four orbits, the lifting tests, spread and narrow witnesses of [Signed §§1–4](Signed.md). |
| [residual.py](residual.py) | [22 lines](residual.txt) | Orbits at all three distinguished points of the exceptional inner fours in [Reciprocal §3](Reciprocal.md). Sizes are 1, 7 or 15. |
| [exceptions.py](exceptions.py) | [30 lines](exceptions.txt) | The complementary classes at 1,6 and the central-extension test in [Sixty §2](Sixty.md). The four constrained dimensions are 13,60,124,124 in order 0,1,3,6, equal to the respective coboundary dimensions. |
| [reciprocal.py](reciprocal.py) | [96 lines](reciprocal.txt) | Internal fours and opposite rank in [Reciprocal §§2–5](Reciprocal.md). The outer partner at 2 gives an eight, a subgroup of order 192 and six witnesses. |
| [eleven.py](eleven.py) | [6 lines](eleven.txt) | The local group of order 48 in [Eleven §1](Eleven.md) has derived group of order 24, semidihedral Sylow subgroup of order 16 and quaternion intersection of order 8. |
| [spin.py](spin.py) | [9 lines](spin.txt) | [Spin V1–V3](Spin.md) uses [T11 L2–L3](../T11/Local23.md) as its entire matrix input. The fixed spaces, an inconsistent sum of four lift equations and an explicit involution product are checked. |

In the signed output a false inner flag is an orbit left
for the residual checks. The outer tuple lists orbit length,
generation flag, number of conjugates reached and either the
quaternion or perfect-pair check. The parameter scans for a
possible outer coset have the conditional meaning in
Signed §3. The replay does not infer an automorphism exists
from an order signature. In the reciprocal output the last
entry on a processed inner or outer line is the size of a
centralizer upper bound. A dash marks a residual inner orbit
at index 2 for which only the internal inclusion is checked.
The 'opposite' line gives the class number, the two subgroup
orders in Reciprocal §5 and the three involution class numbers
of a successful choice.

## 2. Controls and scope

The signed run requires rejection of the identity tuple,
a relator consisting of the single nonidentity first
generator, the identity seed, and a duplicated involution
as a four. It checks that adding no generators to the
centralizer test fails the generation bound. At row 2 it
also requires rejection of a repeated input to the spread
test. The exceptions run rejects a purported simple group
with one entry removed and checks a dependent list of binary
vectors with a repeated vector and a zero. The reciprocal
run tests empty differences, a cyclic group in place of a
four, and the identity group in place of the extra eight.
The residual run must keep every listed orbit below its
bound. The eleven run verifies the defining conjugation
relation and tests the claimed quaternion centralizer
against the entire Sylow list. The spin run rejects
the single letter j as a permutation relation and
requires a nonidentity inner displacement at the
sixth power of the product of the two lifts. Its
additional binary equations use the two L2 actions
and multiplication law and the two L3 permutations
given directly in the script.

These are constant calculations on specified images. The
variable-input bridge is evaluation along the **given**
signed transitions, as in [Signed §2](Signed.md) and
[T29 table L](../T29/Catalogue.md). The order and
centralizer computations are shared with
[SmallImages §§1–3](../../HighRank/balance/SmallImages.md).
The use of odd cores at each class in Reciprocal §4 invokes
the subgroup argument of SmallImages §2. The numerical
checks do not certify a signed presentation in the reverse
direction, solve the residual rank-one cases, or verify
the general theorems of other rows. They accompany paper
proofs in the arithmetic conventions of
[I.1](../../OddOrder/01-arithmetic.tex).

The exceptional root, chamber and covering arguments use
the local sources linked where each assertion is used,
at the same baseline. The contextual source for opposition
is linked in [Chambers §4](Chambers.md). All required
obstructions for the parameters used are proved there.
No other external recognition theorem is a computational
input.

## 3. SHA-256 of input, replay and observed output bytes

| Relative file | SHA-256 |
| --- | --- |
| `HighRank/balance/small_images.py` | `12e61adcc25baec8ab9fc668cd6154d1f6c72c3357b26e12ceed09657169f4c1` |
| `B5/eights.json` | `5d3a69d9b29b60a8b900ad3c90763c12c2dfe394e6e8b826e1a1178e5a1ce75a` |
| `B6/rank-data.json` | `dbcfd6ae9155a36900767df33b5a40d34851183703c76390785a647efbe5727d` |
| `Shared/catalogue_data/words.json` | `49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198` |
| `Work/T16/signed.py` | `7718bd3bc62b154b2c96a418c43837fc9a1f4f9e90668d0273e9ea7267240a24` |
| `Work/T16/signed.txt` | `13d302ec91dae552560e2275f438710139dbffecf9d59a619d8602f9361447ba` |
| `Work/T16/residual.py` | `a6d7c21266644d4762622164f695bca9ce58236d7ddbb5a20e74b25b080af82b` |
| `Work/T16/residual.txt` | `21d64b31db9183e10b1c3702ea019b6fae38619254355a169d758a5e3b5763e9` |
| `Work/T16/exceptions.py` | `7ab52c2c66475089d9c85affc64aba392207922201be517ff831b8602e364e9b` |
| `Work/T16/exceptions.txt` | `b12e40cb1627716f1b01580ed13862dba75040eab15d4462f59b02ff573a1fb7` |
| `Work/T16/reciprocal.py` | `3a94fa731b64043392f8e4f66392b7ad5466f8bf9ab11ed729405bcc3a4c40b4` |
| `Work/T16/reciprocal.txt` | `9c18257b6bf7ce6f6d13487d60b07195af7fd40e0e16366da8e8dd02e51451d3` |
| `Work/T16/eleven.py` | `5a0a4d1ef6853411dc92e191e3f7823703f573c75fb6b268d8d6621ead700552` |
| `Work/T16/eleven.txt` | `853c08d7210eb6a66925571bcf4f8c57e8d28770ecf5985bd93a2a6cdf565265` |
| `Work/T16/spin.py` | `0fba582392caabe8447262ad22022e85949e42b0800faac0e24dc950b2ba233b` |
| `Work/T16/spin.txt` | `00e8541eddf07eedf44719764bf98445a304a14d86e8e3424fc4812617c03f35` |
