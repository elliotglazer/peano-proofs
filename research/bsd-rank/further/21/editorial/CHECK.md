# Publication draft replacement checks

**Integration readback.** A later read-only check of the working edition found all requested replacement strings with at least the intended multiplicities and none of the old strings. Do not apply the list again to that edition. Volumes I, II, III, IV, V, VII, X, XII and XV exactly matched the predicted output hashes. ML, EQ, UC, VI, VIII, IX and XI had additional differences from this isolated replay. The hashes below identify the original replay, independent of subsequent editorial changes.

The executable editorial list is [replacements.json](replacements.json). Its SHA-256 is 563c769f60fb67f0a6ade63d911d7a2da66371e7531baaf98a570df59d2a23d5. The earlier [EDIT.md](EDIT.md) uses base and interim coordinates. The JSON uses the first publication draft, including the selected finite RA and the corrected III. This draft already includes TZ. No RA, title, abstract, bibliography or date changes are in the list. The symmetric expression in EQ is outside the list.

I opened the 28 TeX sources and their existing auxiliary files in the specified build directory read-only. I decoded UTF-8 with universal newlines and replayed the saved JSON in memory, in array order. The stem excludes the extension. Every old string was present at the time of replacement. There were 108 rules, 129 matches and 16 changed texts. No old string remained. Keep the order because the special cases of printed labels precede the general rules. The following check is sufficient to fail on a stale or previously applied rule.

~~~python
for stem, old, new in rules:
    assert old in texts[stem], (stem, old)
    texts[stem] = texts[stem].replace(old, new)
~~~

The one-based rule numbers with more than one occurrence were 3 and 6 twice, 24 five times, 25 twice, 43 four times, 44 and 45 twice, 47 three times, 57 three times, 58 and 61 twice, 64 three times and 68 twice. All other rules matched once.

For the new pointers I checked statement types in the target TeX and numbers in the existing auxiliary files. The replacement strings contain 27 local \ref commands, 9 \eqref commands, 51 \outside commands and 4 \cite commands, counted before multiple matches. The citations have bibliography entries. The 74 printed label occurrences in ML, VII and VIII were checked against their named targets. No raw \textup author keys or internal packet, tape, interaction, transfer, modularity or trace-zero filenames remained in the checked forms. The ordinary typed \ref and \outside scan found no remaining conflicting theorem, proposition, lemma, corollary, remark or definition types among resolved targets. All source labels, environments, numbered section commands and counter settings agree before and after. The only heading adjustment is the unnumbered obstruction paragraph in volume II. The checks concern text and cross-references. They do not establish the underlying rank proof. No builds or changes to the publication files were performed.

## Preprint attributions

* **Volume I, lines 9183–9187.** The source citation is contextual. The revised observation assumes containment in a fixed normalizer. Its nonidentity element near 1 lies on the circle because every point of the other coset has real part zero and distance $\sqrt2$ from 1. This identifies the axis used in Proposition 8.9. In the resulting coordinates every support point has $z=0$ or $w=0$. There is no deduction of an unconditional CM theorem or non-CM distribution law.
* **Volume XII, lines 1713–1721.** The general quotient comparison is a hypothesis. The special cost comparison refers to the internal proof of (180.12), lines 20665–20723. It uses the neutral quotient at mass width, addition of the opposite square, the pencil and rank tests with tails controlled before the number of columns is chosen, and the separate twist cost. It supplies the stated smaller-packet use only. 
* **Volume XII, lines 1750–1768.** The grid pointers refer to Theorems 168.8 and 168.9. The projected depth drops and inner approximations at 8180–8260 use a common grid. The upper rank bound follows after allowing the summed relative rank errors to be arbitrarily small. This avoids treating the preprint comparison as a theorem imported without proof or treating an approximating inner span as exact containment at a fixed mesh.
* **Volume I, lines 8228–8241.** The scale result is Theorem 5.2 with the displayed parameter. The existing ratio-to-log estimate suffices. Near the earlier conditional transformation test the level divisibility follows from $16\mid\Delta$ and the level formula of ML 1.1. This preserves the distinction between PA and the conditional $\Sigma_1$-induction deduction.

## LF pins

Both hashes use UTF-8 text without a byte-order mark and with LF newlines. The output column reflects only these replacements on the identified input. It excludes separate editorial work.

| Stem | Rules | Matches | Input SHA-256 | In-memory output SHA-256 |
|---|---|---|---|---|
| modularity | 14 | 19 | 95452364a23f0e8f4d7ee3482738933c3d668e1b18f0bee84492759295cab410 | 2a979b7021a0ab6d8b1f267fc00a680f3de66bb69bdd9be783cdb5ab86cdfd6d |
| rank-equality | 3 | 3 | b7cffe09c8c6257d13f53d962f41788ecaecab0fc0eda481177324415b7f9369 | 5089d5350c573776188bb55e5e0f7d94fd9510d95b4b6580bbb91046f9bd335b |
| upper | 1 | 1 | da861bebc7a633949556c67b475ac879d1127012bbad6a33ea2259978dd760cd | 20e5d0a830ccbb472767743dfb7c545509429e57e7a9c1d1ac6a314e08f3247d |
| vol01 | 6 | 6 | e1ca2d927eac5d68cebeb59811d634bba5f159a3380cd8896a37bb604fbfb137 | d6725cdc343faffa80d1238a2a5f0d017da0bda166f26b7cdfa3b32f0af180b2 |
| vol02 | 2 | 2 | 627a2cc2c3f8df1e5158be83e1823fe6b964a90db732302fb2a3fb499562c5e2 | 59215c7c91538d32f5e78ec3019c1c77b019b964e6e56ce51679ff24305a2ca8 |
| vol03 | 1 | 1 | b757bf7b55855ea1b931a6c10821236ac8710466b5061bec861b4ba12a4b7d7e | 1075b6b83c08d33dc534d855ed149ba5719c867d6bfe87cbe4aae26238c79a97 |
| vol04 | 3 | 3 | 81fd9293278c0524c896f552dd2d15677a9009b508c7d29f5f030aa92af5cf50 | 10c8e5a28aa4ecac7a26761968ac9695f0f341a6d00098c5921e61a69b30e59b |
| vol05 | 2 | 2 | 23c5954fb15cc00c0c9245d43737c323113fff5a64de97fa8d3c0b8d447c400e | c0f09820266a5c225fecfdfaec8de2a0b6642a5d406dd7ebf04b81f19cd2a300 |
| vol06 | 3 | 3 | 1e5e2ee87a71d4743a847cf0e763c81c333f2ab9c93546f8edf52b7b317ef5b9 | 53ce8d0ff40e37dd3a26b17e13bf4990021fc20fd012d3b7a81dbd780d2be174 |
| vol07 | 4 | 4 | 80e58c05e7b4fb339869ad8e0d2f757be534add213e5a15f7de6a1c8d1f29471 | b897321ada4eb0579c9f04fbe54d88a565d848f8003fa851fb0b6371d6d37deb |
| vol08 | 48 | 62 | 61e8634d1a6121d37d1aa9f0f128aec354e547417fdc3db346e3dab4f2137bd4 | f2cb09f55518ee2f56dc89a418901323c9c9759d6b846aaf53e65f74c62c0536 |
| vol09 | 4 | 5 | e9e9ad13d30aaefc9f02d99bb40cd18211bb85f226c7b36a505de83cb3cc09ff | 4ba8df4ad3e081e2895486f763a331090d5ce7ecc668c713f29945a50d089334 |
| vol10 | 2 | 2 | 27a9cf7d12b61517f79cb5d82b4f71782b27fe59437ec5cd102857c214ee30a6 | a21c1ace43846c08c5f07a5f84aad5d957735815e0dcd3f62d4b4c66e7481cbe |
| vol11 | 3 | 4 | 20df3164eb967438e6502c0c555e2459fea25c4210cdaa49defcea8a81e7d6d9 | aa7391684e16823ecac731a60246464596bb42e893e4ba2b711545675575c6aa |
| vol12 | 4 | 4 | 9a7c0437fbc50d3da3e71e6a13c1b1893970c7d27a0cc92d1eb8d3c6a156c002 | 9623410e36a4bab2f37ab51defb2bdb1d322251f626ac6edd64da1cc4c0719ce |
| vol15 | 8 | 8 | fe4bb5115da4702005a656bd1a6b435fd87d51a07d295adf5c193a2f31029950 | 0fc74aa2d44c69ae5b0b19d6de696cb4f942ba3b86a0b9c40e4e8ca05b5a2709 |
