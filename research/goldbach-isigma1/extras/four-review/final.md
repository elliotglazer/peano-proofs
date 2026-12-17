# TG-RF11. Recheck after integration

17 December 2026. I compared the assembled fourth paper with the exact inputs in the two reader ledgers, then reproduced it using its release recipe.

| Reviewed material | SHA-256 |
|---|---|
| [TeX](../../v4/goldbach-isigma1.tex) | `2addd64df5085ad439dbe1dadf8b9e05b09f23cb0dcf291d54a047cb7e9f49cc` |
| [PDF](../../v4/goldbach-isigma1.pdf) | `72db23523fea2ac3a3b2ff641c0339568463c8bc56d4fb51233ecfa98f114cef` |
| [Assembly recipe](../../v4/combine.py) | `611835c628424f1ea1d6db8fa3fb69a5d480cffbcfdafe527bb95cec4c88dd69` |
| [Components](../../v4/components.json) | `92de54c927589de0ef2a723e850673db5b0dae9c76a5eb34e827fea4da68c895` |

I reproduced the TeX and inventory byte for byte with the recipe at its location in `v4/`, the extra files in the adjacent `extras/` layout and a separate build destination. With CPython 3.9.6, Tectonic 0.17.0 and cached resources, the equivalent commands from the fourth-paper directory using a fresh destination are

```sh
python3 -I -B combine.py build
cmp goldbach-isigma1.tex build/goldbach-isigma1.tex
cmp components.json build/components.json
cd build
SOURCE_DATE_EPOCH=1797490800 tectonic -C --keep-logs --keep-intermediates goldbach-isigma1.tex
cmp goldbach-isigma1.pdf ../goldbach-isigma1.pdf
```

The timestamp matters to exact PDF reproduction. My first rendering gave a different digest with the clock-dependent creation time. The fixed timestamp gave the exact PDF digest above. The build had no unresolved references, overfull or underfull boxes. The PDF check establishes byte identity. This review of the mathematics is based on the assembled TeX.

## Exact changes and their effects

After placing [the reviewed appendix](../odd-finite/smaller/drafts/02-appendix.tex) before the bibliography of [the first assembly](../../v4/drafts/first/goldbach-isigma1.tex), the only changes were the following.

- Lines 175–177 announce the 8192-bit alternative, 29914 greatest common divisor tests and the weaker representation bound at $2^{27}$. The data match [TG-RF09a](supplement.md), and the appendix retains $d^2\le13N$ and coefficient 100. It gives a separate proof of (1.1). The main count with coefficient six and threshold $2^{28}$ is unchanged.
- Line 1777 now introduces the gamma constant without prematurely declaring the real argument $u$. The character expansion can use $u$ for a residue, and the subsequent definition of the real $u$ is in place before (7.7). The digamma and parity calculations are unchanged.
- Line 2593 now refers expressly to the rational intervals in the Fourier integrals. The additional cumulative calculation still sorts the named endpoints by squaring and uses rational interior truncation where needed. Both editorial findings of [TG-RF08](first.md) are resolved.

The labels in the integrated Appendix A refer to (6.2), the actual odd-frequency inequalities in §7 including (7.12), (7.13) and (7.15), and Lemma 8.1. The supplementary reasoning uses the full paired estimate in its enlarged valid range, including auxiliary scales below the main proof's $T/66$ minimum for $N\ge2^{28}$. It supplies its own lower scale bound. The application at odd $2^{27}<N<2^{28}$ and the finite computation through $2^{27}-1$ meet without any omitted odd integer.

The [first-assembly ledger](first.md) and the [appendix ledger](supplement.md) therefore apply at these final hashes. The issue found in the supplementary arithmetic checker was corrected and verified before this reading. It did not change the TeX estimate. The separate $12N$ refinements of TG-RF10 require their additional arguments and are not claims of this assembly. I found no outstanding mathematical or source objection to the reviewed reduction. The unconditional statement still has exactly the qualification in Corollary 1.2. This is Protocol A tracked author verification.

