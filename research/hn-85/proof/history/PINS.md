# Provenance of the working files

The manifest in the [parent directory](../SHA256SUMS) gives the distributed digests. This table records the SHA-256 digests before editing. The suffix `.txt` marks archival code or mathematical source outside the proof. An edited extract omits only local environment setup or a path insertion. The program names below describe working versions. In particular the first area program contains a rejected sign convention. Use [the current verification](../CHECKS.md) for every mathematical conclusion.

| Working file | Form | Original SHA-256 |
| --- | --- | --- |
| [area85.py](area-rejected.py.txt) | original | `1096ddb3771756264b75424fbcda93dd9fb4eae43f7329c6a2011d105410ed07` |
| [area_fix.py](area_fix.py.txt) | original | `77e6401ac11f3780626ffb01a7e39f8f3c2ab90d9f0e7b8667f10f72acb6e136` |
| [branch.py](branch.py.txt) | edited extract | `c606438b1216c00461c4d9de2da30ce873cae5192861b651405bbcea91fdf450` |
| [branch2.py](branch2.py.txt) | edited extract | `29a34fc93aa67c433e7f36986293454fc690481ec6f050009866eabc2484f949` |
| [f1.py](f1.py.txt) | original | `a04ea7b8061a950466919f36b2b74f7f5556355fa63647af969ece88fab00d5f` |
| [fit84.py](fit84.py.txt) | original | `60f94671d031b9bf42e68d0bcb113518d1b2044c2c4c7dabb2c6021cc7ef69a3` |
| [fit85.py](fit85.py.txt) | original | `a1b9e575f1e450ce1e5ebce01c203dcc74cdbdfb405328dbb98a99e4d37199a6` |
| [fitopt.py](fitopt.py.txt) | original | `126566bef798f1d2c9f9190429868429c15d495b713c8484e00c21f54565ff84` |
| [flags85.py](flags85.py.txt) | original | `e3e5c66af0645054bf653d17ff8b0927de3faefa59bdca19e8f8954620b34fba` |
| [geometry85.py](initial-split.py.txt) | original | `e248dc54c75059fe6a96e73636ea48ff88203435a90a1e08e6272be7f7ee136f` |
| [global_lp.py](global_lp.py.txt) | edited extract | `986542277c45c2af7e6612532632919e9d7a95430c655138aabb637069394f3d` |
| [psd.py](psd.py.txt) | original | `dbc8f37d20b248f0ef74b1fa5469def24e59e165c2b62a915a2a62c94854a767` |
| [psdcone.py](psdcone.py.txt) | original | `2ebe0fcdaf2b39b6ee1f184b4e75af763d6ef7860107c0e579047186b4cdc16d` |
| [trial.py](trial.py.txt) | edited extract | `c030df1d9fcffd1fe5291eea9e69387dca967e46d1c20bad1835155da3c37d4d` |
| [co85_451.txt](co85_451.txt) | original | `e83de4d79634690ae81a3452e21e4a55821c7a9338d97580667d003f87f12d7d` |
| [co85_454.txt](co85_454.txt) | original | `cca8e106060e53be23f471bc182729d8f01ced6b0fe799cf6522a6cb9c31a7a9` |
| [co85_456.txt](co85_456.txt) | original | `54b231a8ba3299807826b3e5bc0d774b380237d321140bfbea2d60d027353b97` |
| [co85_457.txt](co85_457.txt) | original | `5b7a8ca49b61f98ee8e45a34b83872d69b2c3313f61216d924bea8efaf721326` |
| [co85_458.txt](co85_458.txt) | original | `fe3f1bc15bcda4d5af5ba147d79b9cfaf8882b34a5ab70b2b85786dc2cd42eff` |
| [opt_12_3.txt](opt_12_3.txt) | original | `45b373aceb8a011e9a19bde055c9b3dff88bf4ce45a9a1ba52295834dc3e71f2` |
| [opt_16_3.txt](opt_16_3.txt) | original | `2573a1dbda05f2619449e5333c2ba67625e780b147ceea4000eb9cee159e7a72` |
| [opt_8_2.txt](opt_8_2.txt) | original | `67b0c3bc19f6a8a606ccd9aa68ddb7312d363ee2f032a862e597ca13958e9029` |
| [opt_8_4.txt](opt_8_4.txt) | original | `747f7222b64447e061ea2b6a3b45df2807805dfe14fb44a066d62d47130ae9ce` |

The [H84 notes](H84-NOTES.md) are the original file with SHA-256 `b93b27142812707da1414701eb9af8b2e5311cd91b9c3e2e7bd25b665ef2a9b7`. They refer to the [H84 inventory](https://github.com/elliotglazer/peano-proofs/blob/public-v1.44.0/research/hn-bounds/lower/INVENTORY.md). They include the earlier research narrative R01–R13 and findings F01–F16.

The [first H85 supplement](H85-supplement.tex.txt), [its notes](H85-NOTES.md), [its area verification](H85-area.py.txt) and [its distance verification](H85-dual.py.txt) are byte-for-byte copies of the corrected working version. The [original input manifest](H85-inputs.txt) has SHA-256 `989c1a44df3d7d5464deb67414dc0ac42b72911d35a860c6fb0c623b1cec5903` and refers to files as originally named. It is a historical record, not a verification command for this directory. The geometry, case table and controls in the parent directory retain their original bytes. The superseded administrative files and inventory for the dependent supplement are represented by their original digests. The parent ledger records the new standalone argument and its changed checks.
