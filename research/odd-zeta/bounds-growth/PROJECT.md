# Coefficient growth supplement

## OZG-01 — Target

Fix a nonnegative integer $k$. For every nonzero integer polynomial $P_0$ of degree at most $D\ge1$ evaluated at $\pi,\zeta(3),\ldots,\zeta(2k+1)$, seek an upper bound on the reciprocal absolute value of the shape
$$
       2^{(c(k,D)(1+\log_2 L))^{c(k,D)}},
       \qquad L=\|P_0\|_1\ge1.
$$
Seek explicit values of $c(k,D)$ and a single PA proof of the rational certificate with all inputs variable. Investigate reducing the growth of $c$ in $k,D$ to an elementary function. The degree refers to total degree. Coefficient lists and rational certificates have the convention of [OZ5, §1](../proof/drafts/oz5/oddzeta.tex). Fixed degree matters in the dependence on coefficient length. No bound of fixed polynomial degree in $L$ on the reciprocal is promised.

## OZG-02 — Scope and inputs

This is an extension of the [odd-zeta proposal](../proof/PROJECT.md) and its [arithmetic notes](../bounds/PROJECT.md) in a separate directory. The proof development uses the linked arguments of OZ5 and [PS 1.23.0](../../../releases/v1.23.0/schanuel.tex). The aim is to use their proofs directly at explicit parameters. Neither a claim in an unpublished abstract nor a black-box transcendence theorem is taken as input. This material is research in progress until the corresponding checks are recorded. No publication, release or formal verification is claimed. Keep the sources, mathematical notes, drafts, findings and checks in this directory.


## OZG-03 — Outputs, review scope and restrictions

The two manuscripts are [Dependence on coefficient length in the odd zeta comparison](coefficients.tex) (CG, [PDF](coefficients.pdf)) and [An elementary envelope for the odd zeta comparison](tower.tex) (ET, [PDF](tower.pdf)). The precise common rational test, polynomial conventions and size parameters are in CG §1. ET §1 changes the coefficient exponent. It leaves the rational construction in CG unchanged. CG does not use ET. The displayed target at OZG-01 follows already from CG, for instance with $c=\max(4,2C+2,4R)$ in the notation of CG §1. The stronger elementary dependence in both input dimensions is addressed in ET. The theorem sought is uniform in PA, with natural number codes for all finite data. There is no added conditional assumption. The project proofs of PS and OZ5 are linked inputs whose reasoning is used as specified in [the verification ledger](checks/ledger.md).

The author review of CG04 and ET04 is recorded as of 17 December 2026 UTC. The [handoff guide](RESEARCH.md) lists the computational diagnostics and retained drafts. Only this separate research directory is in scope, intended as `research/odd-zeta/bounds-growth/` beside `proof/` and `bounds/`. Earlier manuscripts and their receipts are unchanged. No release tag, visibility change, remote action or certification is part of the work.
