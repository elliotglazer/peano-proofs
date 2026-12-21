# Source pins

All digests below are SHA-256 of the original files before any editorial changes. The [archive manifest](SHA256SUMS) covers the actual distribution. The manuscripts, inventories, research notes and H83 certificate are byte-for-byte copies. The source written for independent replay is new.

Both complete historical manifests were checked against the original files. The H79 source and typeset copy match entry C04. The partial second H82 set agrees with the complete set on all six checked source or result files. No commit or release tag is assigned to a working revision.

## Original drafts

| Stage | File | Digest |
| --- | --- | --- |
| H79 | `manuscript.pdf` | `5d78763298416b3358ab0be966ad735a5487b21bc7a1236ce8157906e596474f` |
| H79 | `manuscript.tex` | `895b6390b38e9eb588e973f23849442a7e06568a36103318199fed015d74e4aa` |
| H82 | `CHECKS.md` | `ae2fbae605955d4be58b3aafb8ac2fb62581f5f5dd06ab2a115ae408776451d1` |
| H82 | `INVENTORY.md` | `7659d2cf24723cae0ca1795354044b9f90dbe70395aa10482a0a57e580087d39` |
| H82 | `manuscript.pdf` | `2829dec93c8162a810ecef4ec865c9c166053ecb230d9d82ca852802c641878d` |
| H82 | `manuscript.tex` | `91ab5c947540fc35eee1771ef5e3e409ed1286eb7ce8aff98d9abdab6d23c3c7` |
| H82 | `NOTES.md` | `2706e82b735b6d2733782d47973d8f002ab8f5089860f7393d1ba70987a1043a` |
| H82 | `PROJECT.md` | `ebc631190ce9f0f206fc307877aa0d7f55366c7ddaac28a81c4aa54997515b84` |
| H82 | `SHA256SUMS` | `9dbdb03657e5d16a725334aaa5d609273117e3a6c211636363176fe9e7238e39` |
| H83 | `bessel83.py` | `39e1c62ec12e28293e245e06ee5f93ce35921b3ad06dd9a99a20ca0f8a3c8441` |
| H83 | `CHECKS.md` | `ea83e51d15199e1babb6284497c5d2ba517b6abd223c536e99bd889e241da04f` |
| H83 | `INVENTORY.md` | `d669fe370f83fa02b3832b666ae0add0cfcb1121a61f6f8ab075c60a238f01a2` |
| H83 | `manuscript.pdf` | `a2efff4f7aac1717004ab67ab55e24384038e605990030fa08be445b7b84cd6b` |
| H83 | `manuscript.tex` | `bd278b1cfc95831addd4d6dfef10c01ff8e12f8a87109a462e5c36bc24117ec2` |
| H83 | `NOTES.md` | `c9d2d97b246f0408c5ca7de0ebd39fc9144b5c4d3a3648e24ebe99c028cb0b62` |
| H83 | `PROJECT.md` | `676040e787825dc68782bb06e690a3a9fef27a203a0930da11605c49d1ce4e20` |
| H83 | `SHA256SUMS` | `0bbc232f690cdc0fe6d5ff7b550de92d88277452c03b1424330d97455e1f040d` |

## Enumeration and checks shared with H84

Use these digests to locate the shared artifacts in the H84 distribution. The first two programs are also the H79 checker and controls. The last three first enter at H82. The final file contains the enumeration table. The historical copies are identical to the current files at the time of this handoff.

| File | Digest |
| --- | --- |
| `verify.py` | `6e00a1beb72bacd496ce992125b742c53fd2ecc996e7497e24e70b4e311df3a4` |
| `check_controls.py` | `3d796205854852e9792308a94f5b56ff7e3c3260c188fab5a0712ad04bfaa57e` |
| `mixed.py` | `632d27c039499ac898d7127b1270f7a467fa534324ba97aa0d2387656f7a49ba` |
| `mixed_controls.py` | `462aa3aa4ef1fe5acb15aed3d42d07d748d7fb7f2706d4152e852073ac4613f0` |
| `output.txt` | `4d8a3f2cf09f5551a4c269e3f32cc5294a8b3193ba625cf6a8444efb707a3a82` |

## Trial sources

The [guide](README.md) describes their status and editorial changes. Each working file has a text suffix here.

| Historical name | Digest before editing |
| --- | --- |
| `bessel83.py` | `e89d8afb9df5f79b8068d14e4b502ddedfed3ec54ad5ddda2a9b9a1772c514e8` |
| `five.py` | `614e652791ccd6eaac65e7f8565a982d46953aa92fbe883a5a6e583eca16d7b7` |
| `fivecheck.py` | `7d14f33195347cb9a2d95004d262c56d458d177347df5162dc8f6298a0f1c04f` |
| `global_lp.py` | `4e286bcc99a9dbbbdd9a44fcf65abe2be35d34f13876c8313c43f0eebff913f9` |
| `lp2.py` | `404a988fb2cd16738da4bb6af567d6fccc10229e585b027e87a66a3406f4c946` |

## Published inputs

The [H83 source inventory](H83/INVENTORY.md) gives the precise locations of the crossing estimates, the earlier averaging method and the comparison papers. The DOI, theorem numbers and publisher file identifiers remain the source pins when a local published PDF checksum was unavailable. The motivating nine-page [Zenodo paper](https://zenodo.org/records/25463517) has SHA-256 `125532550447366fbc21cd3051eb51964097d991a6be3511841024d66e38eeae`.

The original histories identify Protocol A, edition 2 of 13 November 2026, by SHA-256 `9c68dc7758b5198ba5c7188414329f63f7f7a1c41e1cee9c9a6bda36f482dc7f`.
