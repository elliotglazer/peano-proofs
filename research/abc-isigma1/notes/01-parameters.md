# 1. The two occurrences of a third

20 December 2026 · Working calculations for the passage to a variable exponent

Set A = [the rational abc paper](../../../releases/v1.28.0/abc4.tex), F = [the Fermat paper](../../../releases/flt-isigma1-v1.0.0/flt.tex), E = [the induction paper on the extended Riemann hypothesis](../../../releases/v1.28.0/erh-isigma1.tex). The calculation starts with *the proof* preceding F §§8.2–8.3. The sentence F proves in Theorem 1.2 does not by itself let us vary the exponent.

## What has to move

* The height in F §1 is closed because the later application asks for a single finite Fermat calculation. The variable-height proof to be extracted ends in F §8.1. The model construction keeps a code of one failure in its cut. Put $N$ in that code at the very beginning.
* The obstruction in F uses no $N$ once $s$ has been chosen. Take $s=2^{4N}$, set $L=2^{s^2}$, $R=2^{80}s^6$, $B=2^{24}R^6$, $k=2^{RB}$, $n=k^{20}$ and $X=nB$. The sole use of the four exponentials in A §11 is to ensure $H=\log c>2^{X^3}$. In fact $RB=2^{584}s^{42}$. So $\log_2(X^3)=60RB+3\log_2 B<63RB<2^{168N+590}$. There is a whole integer step between $X^3$ and $2^{2^{168N+590}}$, which pays for the change to natural logarithms. Taking $N=3$ gives $RB=2^{1088}$ and index 1094. Taking $N=2$ gives $RB=2^{920}$ and index 926.
* In F §6, $D=\lceil\tau(\log s+7/4)\rceil$, where $\tau=600s^2$. The fixed bound $12\tau$ fails, for instance at $N=4$, since $16(0.69)+7/4>12$. Replacing $D$ itself by $4N\tau$ would be wrong as well. The *count* needs $D/\tau-\log s$ close to $7/4$, even though the degree estimate only needs $D\le4N\tau$. In particular $A=D+1.34\tau\le s^4$. For the eliminant use $(2s+1)(3+20N)\le s^2$. One can prove $3+20N\le s/3$ by starting at $N=2$ and multiplying the right side by 16 per step.
* In F §7 the first $1/3$ is the difference between $1$ and the radical exponent $2/3$. For the target theorem use $1/N$. The second $1/3$ comes from $\log |v_i|\le MH+1-H/2$ for the rows. It applies at **every** $N$, and the same third is subtracted in the degree of the low part of the gluing construction. The Taylor gap $1/4$ is unaffected.

## Weighted contacts

Write $r$ for the radical, $x_1=a,x_2=b$, $w_y=\log\max(1,|y|)/H$. Start with $\log r<(1-\eta)H$. In a prime power $p^v$ on one mark put $j=\max(1,\lfloor v/s\rfloor)$, $e=\lfloor v/j\rfloor$. If $j>1$ the remainder of the division by $j$ and $j-1$ together cost at most $2v/s$. At $j=1$ the cost vanishes. Sum with weights $\log p/H$. Group by mark and exponent as in A §11.1. The sum of $w_{g_\nu}$ is at most 3. With $b_e=\max(0,(e-1)D-3s(3s+1))$ one has
$$
 \sum b_{e_\nu}w_{g_\nu} - D(w_{x_1}+w_{x_2})
 > D\eta-6D/s-9s(3s+1).
$$
For $\eta=1/N$, $6D/s\le24N\tau/s\le(2/5)\tau/N$. The last comparison is $60N^2\le16^N$, true at 2, with growth factor at most $9/4$ on the left. Also $9s(3s+1)/\tau=(27+9/s)/600<0.047$. The lower bound is therefore larger than $(4\cdot0.69-0.047)\tau>2.71\tau$. This recovers the original margin in A.

The only use of the extra $0.03\tau$ in A is to absorb $1+4A/k$ when substituting the digit polynomials. This costs less than 2. There is room to improve the exponent. See [the next calculation](02-saving.md).
