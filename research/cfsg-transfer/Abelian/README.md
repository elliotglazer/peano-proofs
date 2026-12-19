# Finite simple groups with abelian Sylow 2-subgroups in $I\Sigma_1$

**Part VI · Internal research draft · 19 December 2026**

[Paper, 126 pages](abelian-sylow.pdf) · [TeX](abelian-sylow.tex) · [Statements by page](RESULTS.md) · [Scope](PROJECT.md) · [Earlier papers](INPUTS.md) · [Review](REVIEW.md) · [Calculations](COMPUTATIONS.md) · [Research notes](RESEARCH.md)

We study a nonabelian simple group given by a finite multiplication table. Theorem 1.1 classifies the tables having abelian Sylow 2-subgroups and supplies the witnesses required by the indexed catalogue. Theorem 1.2 starts with one nonsoluble involution centralizer whose Sylow 2-subgroup is elementary abelian of order eight. The two possibilities in this case are the first Janko group and the small Ree groups. Both proofs now run through [Chapter 31](../Work/T04/02-witness.tex). The manuscript is under review.

## Reading the proof

* Chapters 1–10 reduce the problem to an actual involution centralizer. The main issue is to remove the odd kernel.
* Chapters 11–16 use ordinary characters and reduction modulo eleven to compare the group at field size five with the signed presentation of the first Janko group.
* Chapters 17–22 force characteristic three at larger field sizes. Under trivial field action they determine the order, the action on points and the multiplication in a Sylow three-group.
* Chapters 23–26 exclude nontrivial field action by descent, including the case of a field of order 27.
* Chapters 27–31 determine the exponent, prove conjugacy of the actions and construct the map to the seven-dimensional matrix model.

For the sources keep the adjacent folders [T01](../Work/T01/), [T02](../Work/T02/), [T03](../Work/T03/) and [T04](../Work/T04/). From this directory use `tectonic --untrusted abelian-sylow.tex`. The [assembly program](assemble.py) writes a self-contained source file with `python -B -X utf8 assemble.py > paper.tex` in a shell with byte-preserving redirection. See the [computation guide](COMPUTATIONS.md) for exact replays and the [digest list](SHA256SUMS) for the checked inputs.
