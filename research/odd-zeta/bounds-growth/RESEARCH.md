# Odd zeta values and coefficient length

17 December 2026 UTC · [Project and conventions](PROJECT.md) · [Mathematical checks](checks/ledger.md) · [Findings with original versions](checks/findings.md) · [File manifest](SHA256SUMS).

This handoff covers two supplements to the proposed paper proof of a primitive recursive lower bound for nonzero integer polynomials at $\pi,\zeta(3),\ldots,\zeta(2k+1)$. It is a research handoff under Protocol A. Both arguments have received author review at the versions below. The [findings](checks/findings.md) delimit additional project review of earlier drafts. There is no release tag, proof-assistant certification or independent external assessment associated with this directory.

## Results and scope

1. **CG04.** [Dependence on coefficient length in the odd zeta comparison](coefficients.pdf) · [TeX](coefficients.tex). The number of bits of absolute precision sufficient to separate the value from zero is bounded by a polynomial in the coefficient bit length when both $k$ and total degree are fixed. The proof gives one PA rational inequality with all inputs variable.
2. **ET04.** [An elementary envelope for the odd zeta comparison](tower.pdf) · [TeX](tower.tex). The polynomial exponent in the first argument can itself be taken elementary in degree and arity. This is a further result. The first paper can be read without it.

Take a nonzero polynomial $P_0$ in $k+1$ variables with $k\ge0$. Use $L$ for its coefficient one-norm and $D\ge\max(1,\deg P_0)$. Define
$$
 a=4\prod_{j=1}^{k}\left((2^{2j+1}-2)(2j+1)!\right)^2,\quad
 H_*=\max(100(2k+3)^2,2D),\quad
 H=\max(H_*,1+\lceil\log_2((4a)^D L^2)\rceil).
$$
For $F_1(x)=2^x$, $F_{j+1}(x)=F_j^{[x]}(1)$ with brackets denoting iteration, set $X=\max(10F_2(6),H_*)$. CG takes $C=F_9(X)$. ET takes $C=E_{2^{128}+4}(X)$, where $E_0(x)=x$ and $E_{i+1}(x)=2^{E_i(x)}$. With either choice put
$$
 K=2^{C\lceil\log_2(2H)\rceil},\qquad M=2^{10K^2}.
$$
The rational test in CG §1 lower-bounds by $2^{-3K^2}$ the modulus at the first $M$ terms of the Gregory sum for $\pi$ and each zeta series. The consequence for the exact values is
$$
  |P_0(\pi,\zeta(3),\ldots,\zeta(2k+1))|^{-1}
       <2^{3K^2+1}\le2^{4(4H)^{2C}} .
$$
All sizes are deliberately generous. The assertion about precision imposes no running-time bound on summing the rational test. ET's tower height is a fixed integer independent of the input. The result does not give a modest precision budget in practice.

## Development and dependence

The [earlier proof](../proof/oddzeta.tex), [proof history](../proof/RESEARCH.md) and [arithmetic history](../bounds/RESEARCH.md) are preserved separately. CG-V1 of the [ledger](checks/ledger.md) pins those texts and the [PS v1.23.0 source](../../../releases/v1.23.0/schanuel.tex), with the exact scope of the linked project proofs. The external preprints studied for the project do not supply an unproved theorem used by either supplement. The original proposed result remains independent of both improvements.

* The [original construction note](notes/choice.md) records why a large lattice entry or a naive variable substitution can be expensive or lose the line. CG §§2–4 use a fixed graph with separate units, solve the varying power relations by a one-variable jet, and assemble coefficients by exterior creation and contraction. The remaining argument tracks the true lattice and the normalized costs on simultaneous copies. Findings OZG-F1–F3 concern this part.
* The [original structural note](notes/structural.md) records where replacing the repeated large bounds could fail. ET counts the needed special charts, separates the raw signed-edge cost from the inherited band loss in the disk restriction, then applies one common accuracy request. This keeps a variable number of active layers from becoming a variable tower height. Findings OZG-F4–F6 concern the radius, the visible-dimension bound, phase averaging and the final order of choices.
* The [draft index](checks/findings.md) links all eight retained manuscript states, including the superseded errors. The two working notes are original files. The findings are a mathematical record of the objections, corrections and rechecks. They are separate from those original notes. There are no private transcripts in this handoff.
* [Exact arithmetic examples](checks/subset.py) and [their results](checks/subset.txt) probe the signs, operator order and jet cancellations. The [assembly check](checks/archive.py) and [its output](checks/archive.txt) provide reproducibility checks. Commands, dependencies, negative tests and limitations are in OZG-T1–T2. All the mathematical bounds are paper arguments.

## Further review

The author check found no pending premise in the revised applications. The most useful independent challenges would be to test the simultaneous graph and the point-jet restriction in CG, and the single-radius estimate against all genuine grid edges in ET. Start with CG-03–06 and ET-03–05 in the ledger. A substantially smaller explicit exponent and a useful numerical implementation remain open improvements. Earlier drafts and diagnostics do not supersede the current TeX statements.

