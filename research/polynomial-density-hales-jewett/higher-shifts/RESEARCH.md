# Shifts research handoff

This folder covers §§28–31 and §63 of the variable-degree density Hales–Jewett argument in Peano arithmetic. It is a component for the joint manuscript, without a separate release. The [scope and representations](PROJECT.md) and [common brief](../higher-root/BRIEF.md) describe the target. [Source use](sources.md) identifies the originating preprint and all project dependencies at the versions actually consulted. No scanned pages, source extracts or private communications are included.

## Reading order

1. Start with the [mathematical interface](INTERFACE.md). The [tracked ledger](ledger.md) maps each argument to its dependencies and downstream uses. [Checks of inputs and consumers](notes/transfers.md) include ordinary and harmonic readings and the treatment of zero offsets.
2. In manuscript order use [Products](products.tex), [Diagonal](diagonal.tex), [Replicas](replicas.tex), [Preparation](preparation.tex) and [Visible](visible.tex). Logically, the invariant kernel argument 38.1 and the independent character enumeration 68.3 can be read early. The ordinary part of Preparation supplies Visible. The scope extensions in Preparation are implications whose hypotheses are verified later by §§64–66. This avoids assuming a conclusion about harmonic probes to construct the first harmonic sample.
3. The key difficulty is lowering the size of the primary label group in a product of two readings. The common class argument in §28 uses frequency matching and a compensating column. Direct transfer of an entire diagonal square would require extra hypotheses. Instead, §31 transfers finite lower bounds on one-copy projections. To get a one-copy contradiction, §30 works first on independent full charts with a common layout as index. The second conditional grid of §31 is essential. The [adverse examples](notes/objections.md) show what fails for weaker conditions. The [nine finite controls](checks/README.md) include a spare-pin count, a nuisance-phase obstruction and the two-copy tests.
4. The active manuscript texts match [draft 03](drafts/03/SHA256SUMS). Earlier working arguments are in [draft 01](drafts/01/SHA256SUMS) and [draft 02](drafts/02/SHA256SUMS). These are original files. The first interface proposed a fixed rate of moment growth. The project adopted adjustable arithmetic majorants before the first manuscript draft. Drafts 02 and 03 made the scope and transfer hypotheses explicit, as tracked at the end of the ledger. The diagnostic [first version](drafts/01/finite.py) and [intermediate version](drafts/02/finite.pre-comment.py) are preserved, including a rejected expected count. The current diagnostic uses corrected counting and effect notation.

## Reproduction and continuation

From this folder use the following commands with the full handoff tree.

```sh
shasum -a 256 -c SHA256SUMS
python3 checks/finite.py | cmp - checks/finite.txt
```

[Input fingerprints](INPUTS.sha256) refer to sibling folders. They are a historical inventory of versions read. A file whose active path has evolved can be compared by its digest to the sibling draft history. The local manifest binds the actual files of this component including nested manifests and excluding the top-level manifest itself. The typesetting diagnostic used temporary labels. Use the assembled TeX for references and page numbers.

The [findings](ledger.md) identify the conditional dependencies. Further work at assembly should compare the interface lemmas, especially the sampled lower marginal and the harmonic support lift, at the final hashes. The proposed arithmetic theorem is not an output of the diagnostic tests.
