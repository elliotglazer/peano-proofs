# Algebraic independence of $\pi$ and the odd zeta values in PA

**[Proposed proof, 23 pages](proof/oddzeta.pdf)** · [Standalone TeX](proof/oddzeta.tex) · [Review of the argument](READING.md) · [Proof history](proof/RESEARCH.md) · [Bound calculations](bounds/RESEARCH.md)

The target is **one arithmetic statement with variable $k$**. Put $x=(\pi,\zeta(3),\ldots,\zeta(2k+1))$. For every nonzero integer polynomial $P$ in these variables the proposed argument gives

$$
  0<\frac{1}{|P(x)|}<2^{3K^2+1}.
$$

The bound is intentionally large. Combine equal monomials first, put $D=\max(1,\deg P)$, $L=\sum |P_\alpha|$ and define

$$
 a=4\prod_{j=1}^k \left((2^{2j+1}-2)(2j+1)!\right)^2,
 \qquad H=\max\left(100(2k+3)^2,2D,1+\lceil\log_2((4a)^DL^2)\rceil\right).
$$

With $F_1(u)=2^u$ and $F_{j+1}(u)$ the result of applying $F_j$ to 1 successively $u$ times, take
$$
 X=\max(10F_2(6),H),\qquad K=2^{F_9(X)}.
$$

The level 9 is fixed. Hence this bound is primitive recursive in the numerical input, including the exponents and arity. It also covers $k=0$. Rational coefficients can be treated by first clearing their denominators and charging the common denominator in the reciprocal bound.

In PA the test uses only integer and rational calculations. Take $M=2^{10K^2}$. Replace $\pi$ by the first $M$ terms of the Gregory series for $\pi$ and each zeta value by its first $M$ summands. Theorem 1.1 asserts that the absolute polynomial value on this rational tuple, multiplied by $2^{3K^2}$, is at least one. Section 7 controls the truncation error uniformly. The proof does not call for evaluating the enormous test at any particular sample.

**Status on 17 December 2026.** This is an author-checked research proposal. It uses the intermediate word-space and measurement arguments of [Primitive Recursive Schanuel in PA, v1.23.0](../../releases/v1.23.0/schanuel.tex), with the qualifications and supplemental proof in Appendix A. The ordinary statement of Schanuel alone would not give the proposed result. The [logical review](proof/checks/uniformity.md), [mathematical ledger](proof/checks/ledger.md), [arithmetic ledger](bounds/checks/ledger.md) and [checksums](SHA256SUMS) are part of the handoff. No independent refereeing, machine verification or release tag is claimed.

