# A smaller finite calculation for ternary Goldbach

The [second appendix](appendix.tex) proves the following statements
with $R(N)$ the number of ordered prime triples, repetitions allowed,
and $l(N)$ the least integer $j$ with $2^j\ge N$.

* In $I\Sigma_1$, a failure of ternary Goldbach at an odd $N\ge7$
  gives a witness accepted by the specified numerical test on a
  cyclotomic polynomial $\Phi_d$ with $d^2\le13N$.
* For every odd $N\ge 2^{26}$ the absence of such a witness implies
  $100R(N)l(N)^3>N^2$ in the same theory.
* For $7\le N<2^{26}$ odd the elementary proof needs no hypothesis.
  A single 4096-bit table gives the prime indicators.
  The check uses 565 shifts and 3152 gcds against prime products.

A [finite-only alternative](higher.tex) reaches $2^{28}-1$ using
8192 prime bits, 667 shifts and 5652 such gcds. It can be used
with the original large-input theorem directly, omitting both
appendices. These two routes use different finite calculations.

The [record of applications and checks](README.md) binds the
proofs, inputs and arithmetic replays. The proof of the numerical
exclusion is a separate question. This is a paper argument,
with no claim of machine verification.
