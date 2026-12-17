# Reader guide for the fourth draft

17 December 2026. [Scope](PROJECT.md) and [final integration record](final.md) for the [fourth paper](../../v4/goldbach-isigma1.tex). I read the integrated application as a separate reader and contributed earlier analytic modules. The scope is Protocol A tracked author verification.

1. [TG-RF01–08](first.md) verifies the reduction in the first assembly, including the main $2^{28}$ analytic range, the finite proof below it and the first-order transfer. It records two editorial suggestions.
2. [TG-RF09–10](supplement.md) checks the $2^{27}$ extension and its alternative smaller conductor argument. It documents an overestimate in an early auxiliary checker and its repair. Independent arithmetic confirms the unchanged lower bounds in the paper.
3. [TG-RF11](final.md) checks incorporation of the editorial changes and Appendix A into the assembled paper and records exact reconstruction of the TeX and PDF. The $12N$ refinement remains a separate result.

The ledgers give the input versions, invocations and outputs. The [file inventory](files.sha256) covers the scripts, transcripts and reader notes. Each successive reader script includes all earlier comparisons. In the installed layout this invocation reproduces all checks and includes the comparison with the optional conductor refinement.

```sh
python3 -I -B harmonic.py ../../v4/drafts/first/goldbach-isigma1.tex ../odd-finite/smaller/drafts/02-appendix.tex ../odd-finite/smaller/twelve.md
```

Compare the result with [the complete transcript](harmonic.out). The submitted checks identify specific numerical inequalities and explicit finite sums. The proofs of uniformity in the number variables and the logic of the reduction are separate mathematical checks in the ledgers and the paper. No verification of the proposed ERH theorem itself is claimed in this record.

