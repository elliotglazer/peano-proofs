# The order-192 centralizer

**Result.** [Exclusion, §1](Exclusion.md#1-statement) states a
finite group configuration which cannot occur. It includes the
order-$64$ Sylow case of [T19, (56)–(66)](../T19/13-neighbor.md#L3-L113).
[Sections 2–4](Exclusion.md#2-involutions-in-the-two-local-groups)
determine the involution classes and the second centralizer.
[Section 5](Exclusion.md#5-counting-products) counts two kinds of
ordered pairs to give $97\le |z^G|\le93$. Section 6 gives the
uniform $I\Sigma_1$ proof bounds and the consequence for the
original catalogue input. No further hypothesis is open for this
particular exit. This result does not classify an arbitrary
group with an involution centralizer of order $192$.

* [Project](PROJECT.md) identifies the local problem.
* [Sources](Sources.md) checks the published characterization
  of $M_{12}$ and the adjacent parameters. The proof here is
  independent of that theorem.
* [Checks](Checks.md) records the argument checks, the separate
  order-$128$ comparison and the reproducible model calculations.
* [Replay](check.py) uses only the standard library. Run
  `python -B -X utf8 check.py` in this directory and compare
  standard output with [the saved output](checks.txt).
* [Digests](SHA256SUMS) identify the files in this directory.
