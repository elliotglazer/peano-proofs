# Five-colourings of planar point sets with at most 465 unit pairs

[Standalone article](combination/lower.tex) · [Inventory](INVENTORY.md) · [Review](REVIEW.md) · [Mathematical notes](RESEARCH.md) · [Assembly](combination/ASSEMBLY.md)

Theorem 1 concerns an arbitrary finite set $P$ in the Euclidean plane. If the graph containing **all** unordered unit pairs on $P$ requires at least six colours, then $P$ determines at least **466 unit pairs** and has at least **86 points**. The vertex bound also holds for a subgraph after completing its edge set. The 466 pairs count distances determined by the point set. They need not be specified edges of an arbitrarily chosen subgraph.

The [pair manuscript](pairs466.tex) treats the improvement to 466 separately. It uses an [earlier research manuscript](../bands/lower86.tex) for the local geometry. The [standalone paper](combination/lower.tex) supplies that proof and the distance argument in full and does not use the earlier 459-pair lower bound. Both are conventional mathematical proofs with finite computations. Neither is a proof-assistant verification.

## Replay

Use Python 3.12 and NumPy 2.3.5. All operations affecting the inequalities are integer or rational. The first, second and last commands require only the standard library. Run each command in a fresh process from this directory. Replace `ROOT` by an absolute path to the Peano Proofs root containing `research/hn-85/proof`. Earlier files are pinned in [PREDECESSORS](PREDECESSORS). No command here downloads data, rebuilds a document, or writes a table.

```text
python -B combination/combine.py
python -B combination/allcentres.py ROOT/research/hn-85/proof
python -B audit.py ROOT/research/hn-85/proof --full
python -B checks.py
python -B ../../../continuation/cert.py ROOT
```

1. The assembly reads two frozen TeX inputs, verifies labels, references, bibliography and environments, and compares the resulting source with the supplied article. Use an ordinary text comparison when comparing a subsequently typeset version.
2. The active graph calculation must end with no unresolved list. Compare [the complete counts](combination/allcentres.txt), including 307 markings and 26,890 interval boxes.
3. The full audit validates inputs, the graph and angular tables, regenerates both volume profiles, recomputes all 707 angular bounds and compares all 41,011 lists of chain counts and 176 orders. Compare [the exact results](audit.txt). Omitting `--full` uses the retained volume and angular tables and is only a quick consistency check.
4. The [second calculation](checks.txt) checks both angular index conventions, the majorants, all four-chain maxima without pruning, a separate enumeration of the vertex estimates and a recurrence retaining trailing degree-five vertices.
5. The distance program tests the two-variable kernel and the pair inequalities. Compare [the retained output](../../../continuation/cert.txt). Its old comparison table stops at 465. The new endpoints at $m=466$ and the arithmetic for orders 84 and 85 are in [limits.py](combination/limits.py), also run by the audit.

The signatures use SHA-256 with CRLF converted to LF. [CALCULATIONS](CALCULATIONS) fixes the small computational core. [INPUTS](INPUTS) and [combination/INPUTS](combination/INPUTS) resolve paths relative to their own files. [PREDECESSORS](PREDECESSORS) resolves paths from the repository root. The [manifest](SHA256SUMS) covers this folder, including the [assembly manifest](combination/SHA256SUMS).
