# Two MM0 proof files and five distinct results

Read [the complete specification](finite.mm0) before trying [the proof file](finite.mmb). The theorem `cancelRight` proves cancellation of an added summand. The theorem `sectionPasses` is an inference from **fourteen hypotheses**. It proves the logic that combines a family of inputs, including a guarded existential induction. It does not supply the inputs, construct a group or assert a classification. The theorem `inputBounded` checks syntactic boundedness of [the expanded input](front.py). See the [rank certificate](../notes/04-table.md) for the proof of its mathematical meaning. [Interpretation and proof](../notes/03-judgements.md).

The [second specification](rank.mm0) and [binary](rank.mmb) repeat the cancellation proof. They add two theorems without theorem premises. The first gives uniqueness of a remainder supplied by a bounded witness. The second uses the literal input of the first file to prove that a normal, product-closed mask containing zero and one or more nonzero labels covers every label. The [mathematical note](../notes/07-mask.md) and [Section 28](../parts/28-mm0.tex) give the statement, the arithmetic justification of the extra rules, and limits. Neither file proves exhaustiveness.

## Reproduce

Use a clean checkout of [digama0/mm0 at d2ba6e7d](https://github.com/digama0/mm0/tree/d2ba6e7d019bdd6134dd89b477becb7fc6e71e43/mm0-c). The `mm0-c` subtree object is `1854926bd4492927173182c4614e3961b9faa4a1`. The command below builds the normal verifier, with the parser and diagnostic checks enabled. Run from this folder, with `MM` pointing to the checkout. Use a fresh directory for the executable.

~~~sh
set -eu
test "$(git -C "$MM" rev-parse HEAD)" = d2ba6e7d019bdd6134dd89b477becb7fc6e71e43
git -C "$MM" diff --exit-code HEAD -- mm0-c
out=$(mktemp -d)
cc -O2 "$MM/mm0-c/main.c" -o "$out/mm0-c"
"$out/mm0-c" finite.mmb < finite.mm0
python3 -B check.py "$out/mm0-c" > "$out/check.txt"
diff -u replay.txt "$out/check.txt"
~~~

[check.py](check.py) regenerates both files in memory using [pilot.py](pilot.py) and [emit.py](emit.py). It demands byte identity. It then checks the original and nine invalid variants on which the executable must exit with a nonzero status without a signal. The diagnostic [output](replay.txt) includes the exit codes on the author's system. Error codes can vary across hosts. Running the script without a verifier just checks reproducibility and proof-tree counts. The `pilot.py` entry point writes the pair in the current directory. Python 3.9.6 and Apple clang 17.0.0 on arm64 were used. The C build produced format warnings in diagnostics and a linker alignment warning. No verifier files were modified.

**Implementation detail.** At this revision the [binary format table](https://github.com/digama0/mm0/blob/d2ba6e7d019bdd6134dd89b477becb7fc6e71e43/mm0-c/mmb.md#L118-L124) describes a pointer to the theorem unifier. Emitting that literal pointer failed at the very first axiom. The working emitter follows the C code, which reads the unifier **inline** at the end of the arguments, both [at application](https://github.com/digama0/mm0/blob/d2ba6e7d019bdd6134dd89b477becb7fc6e71e43/mm0-c/verifier.c#L483-L512) and [at declaration](https://github.com/digama0/mm0/blob/d2ba6e7d019bdd6134dd89b477becb7fc6e71e43/mm0-c/verifier.c#L769-L790). It writes only declarations and applications with hypothesis, term and reference instructions. A repeated proof is saved at its first use within a theorem. No hidden local lemmas, definitions, conversion commands or partial proofs occur. The ordinary C build [rejects uses of sorry](https://github.com/digama0/mm0/blob/d2ba6e7d019bdd6134dd89b477becb7fc6e71e43/mm0-c/verifier.c#L800-L810).

This experiment uses a small arithmetic fragment and the standard interpretation of its declared rules. The checker is software, and neither its correctness nor the arithmetic interpretation is proved by running it. The edited specification must always be compared to the intended statement. Never treat a fresh specification automatically exported by a generator as the independent target.

## Measuring sharing

The final emitter reuses a proof only when two or more consumers need that result. The earlier version [6de4124](https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-mm0/proof) saved every proof. The output of that version is one case of the following comparison. Run with the same checkout and scratch directory as above.

~~~sh
cc -O2 -DHIGHWATER "$MM/mm0-c/main.c" -o "$out/mm0-water"
python3 -B size.py "$out/mm0-water" > "$out/size.txt"
diff -u size.txt "$out/size.txt"
~~~

[The three runs](size.txt) all check the same specification. [The generator](size.py) counts one application per non-hypothesis node, comparing expansion as a tree with reuse of identical proof nodes. The last binary is the released one. Expression references are shared in all variants, since the checker uses pointer equality for references to the same term.

## Reproduce the mask proof

Continue in this directory with the same compiled verifier. The two generators populate their rule lists at run time. Run each in a separate process.

~~~sh
"$out/mm0-c" rank.mmb < rank.mm0
python3 -B check_rank.py "$out/mm0-c" > "$out/mask.txt"
diff -u rank.txt "$out/mask.txt"
python3 -B size.py --rank "$out/mm0-water" > "$out/mask-size.txt"
diff -u rank-size.txt "$out/mask-size.txt"
python3 -B ../tests/masks.py > "$out/examples.txt"
diff -u ../tests/masks.txt "$out/examples.txt"
~~~

[The generator](rank.py) builds each substitution explicitly and checks the bounded syntax of the induction predicate. No axiom mentions a group, a mask, a remainder or an induction on ranks. The extra arithmetic rules include elementary facts about order and multiplication that are proved on paper. The [proof tests](check_rank.py) reconstruct the binary and require rejection of twelve damaged variants. The [separate reader](../tests/masks.py) imports neither proof generator. It checks both formulas, compares the whole input subtree, and evaluates all masks of four small groups. See [replay](rank.txt), [counts](rank-size.txt), and [examples](../tests/masks.txt).

## Recheck the binaries with MM0-JS

The supplementary [check](second.mjs) uses [MM0-JS](https://github.com/digama0/mm0/blob/d2ba6e7d019bdd6134dd89b477becb7fc6e71e43/mm0-js/src/verify.ts) from the same revision. From the root of the project run the command below with Node.js 24.24.0 and the MM checkout used above.

~~~sh
python3 -E -B -X utf8 -u research/cfsg-mm0/replay.py --mm0 "$MM" --js
~~~

The C test programs write their binary cases to a fresh temporary folder when requested. Only cases with the **original specification** enter that folder. The [driver](../replay.py) compares the two originals again and loads the Git blobs of tree 7206039db02f07eafee57cb9de9637b1e8c65246 under mm0-js/src. A Node resolution hook directs the relative JavaScript import names to the TypeScript modules. The experimental type transformation runs in Node. No package downloads or modifications to the verifier source are needed. Node emits a warning that its transformation interface is experimental.

The [result](second.txt) requires exact agreement on the 17 binary cases by name. The two originals pass with 53 and 86 declarations checked, no failures, no skipped proofs and no cap reached. All 15 binary changes fail. The two counts include sorts, terms and rules. The proof-step and unifier-step counters measure interpreter instructions, distinct from the application counts in §28. This check does not read the text of either specification. Only the C replay can detect the six remaining tests in this experiment, which leave the binary fixed and change the text. The implementations share a format and design. Agreement supplies an additional software check, with no independent mathematical review implied.
