# HA-C · Auxiliary finite checks

17 December 2026 UTC. Run from the component directory, Python 3.9.6 standard library with assertions enabled. The test inputs and deliberately incorrect controls are deterministic and in the source files. The three outputs were regenerated after the last edits and compared byte for byte to the linked records.

    python3 checks/replay.py >build/replay-run2.txt && cmp checks/replay.txt build/replay-run2.txt
    python3 checks/bias.py >build/bias-run2.txt && cmp checks/bias.txt build/bias-run2.txt
    python3 checks/time.py >build/time-run2.txt && cmp checks/time.txt build/time-run2.txt

Use an empty local build directory if needed. The tests neither generate article inputs nor certify the universal claims.

* **HA-C1** [replay.py](replay.py), [replay.txt](replay.txt). Exact finite instances of offset composition and exterior inheritance, the mixed pool alphabet at reduced height, ordered tuples with repeats, class row addresses and weighted projection differences. The counts are 11,600 composed cells, 7,320 lower-height cells, 720 collapsed supports with offsets, 67,320 tuple addresses, 46,760 profile addresses and nine exact projection increments. Use in HA-A1 to HA-A8 as a diagnostic for losing a surviving factor or wrongly sharing cells.
* **HA-C2** [bias.py](bias.py), [bias.txt](bias.txt). Integer pairs in third roots distinguish the defective sign from the corrected formula in HA-B. Exhaustive multiaffine leading-monomial and overlap tests give the recorded minima, 1,920 comparisons and 6,400 counts involving a nonsplit group. Scope and proof explanations in [bias](bias.md).
* **HA-C3** [time.py](time.py), [time.txt](time.txt). At the threshold a uniform plane can have other planes at ratio \(1/\sqrt2\), so an argument using a strictly larger threshold cannot simply include equality. The example reports 30 ties. The non-split group has no additive section agreeing identically with the chosen lift and best agreement \(3/4\). The 1,188 axis checks include four subgroups on which forgetting the conjugation would change the annihilator. Each mixed group order tested has 249 subgroups. The two directions give 9,408 and 7,296 valid slices respectively. There are 435 invalid size controls in each direction. The core and doubled-offset counts distinguish injectivity and preserved parallelism from mere agreement on a particular slice. Residual tests count 84 and 42. These examples probe HA-T3, HA-T7–9 and HA-T13.
* **HA-C4** [read.tex](read.tex) and [planes.tex](planes.tex), Tectonic 0.17.0 in cached mode, using the arity preamble listed in inputs.sha256. From this directory run the two commands below with a populated local cache. The readers include files relative to their own paths. Local compilation after the final edits had 21 and 18 pages, respectively, and neither log showed undefined labels, underfull or overfull boxes or error messages. These numbers refer to the local readers with their stated bibliography or external-label placeholders. They have no role in the proof.

    tectonic -C --keep-logs -o build --chatter minimal checks/read.tex
    tectonic -C --keep-logs -o build --chatter minimal checks/planes.tex

The component manifest lists all actual check scripts, output transcripts, note and witness versions, sources and readers. The external preprint and working project papers are identified by [input digests](inputs.sha256) without reproducing them.
