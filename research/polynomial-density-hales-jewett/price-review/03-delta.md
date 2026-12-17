# HB-08. Fresh-flip clarification

The separation input to [HB-01 through HB-07](01-bridge.md) is now available as [plateau in draft 03](../root/drafts/03/plateau.tex), SHA-256 `a6c87794f78dc7e5963078622d4f013cd3e6f1642b3ae0309fa281a750b3291d`. The [updated file](../root/plateau.tex) at SHA-256 `95af438ebc2edfb4ecd2e8fe8ba40147cf39b4984a362d41f4dc174bd1ddcaf5` changes only the opening of the paragraph below (B5). It explicitly includes fresh-flip invariant exterior data and simultaneous simple approximants. This is sufficient for the inputs at lines 62–115 of the atom argument for the reasons in [HB-06](02-conditioning.md). No proof or quantifier changes are necessary. To replay the previous source list on the updated tree, redirect its one plateau path to the draft before checking from the price directory.

```sh
cd ../price
sed 's|  ../root/plateau.tex|  ../root/drafts/03/plateau.tex|' ../price-review/01-SHA256SUMS | shasum -a 256 -c -
```
