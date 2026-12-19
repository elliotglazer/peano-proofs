# Closing review of Chapter 16. Seven dimensions over eleven

**Verdict.** The revised Lemma VI.16.1 (`a16:seven`) forces the required edge directly. The six-order calculation in Review 10 is an independent check. The revised proof needs no path enumeration. No correction is required.

## VI.10.5. Labels and multiplicities

Theorem VI.14.1 and Proposition VI.14.2 give a single factor eleven, self-centralizing Sylow eleven with full automizer, and inverse conjugacy. Lemma VI.15.2 permits $M=15960$. Theorem VI.15.1 removes $209$ and the three $77$ rows, then gives one path from the principal row. By Lemmas VI.14.3–4 the negative residue labels are $3,4,5,5,5$ and the remaining positive labels are $1,2,6,7,8$. Since $|H|=120$, the edge restrictions are ordinary characters.

Put $A=a+\eta w,\ B=b+\eta u$ in (`a14:multiple`). The trivial $L$ multiplicity at sign $\eta$, multiplied by $120$, is

$$
 d+\eta t_0+15(1+\eta)t_0+20(z+\eta h)+12(2A-B).
$$

For labels zero through eight the multiplicities are $(1,1,1,2,0,1,2,0,0)$ and $(0,1,1,1,1,1,1,1,1)$ at signs $+,-$. For the two positive-sign threes in order $-X,1+X$, the numerators are $3(d+t_0)-30t_0$ plus $12(A-3B,A+2B)$ componentwise. Labels $1,2,3$ give $(2,1),(1,2),(1,1)$ after division.

## VI.10.6. Degree and lifted traces

The last edge $Q_5$ fits inside $N_5$, so has degree $56$. Labels $4,3$ fail containment by the positive trivial and degree-three counts respectively. Hence $E_8=120-56=64$, forcing $Q_4(1)=133$ and $d_3=1$. At the left $E_1\ge75$. If $c_2=2$, the positive trivial count forces labels $3,6,4$ at $N_1,Q_1,N_2$, impossible since $v_2$ still contains one such constituent.

Each pair contributes $133-120=13$, adjusted by $44$ for degree $76$ and $-77$ for degree $56$. Thus $d_2\ge1$ would give $E_4\le27+44-77=-6$. Hence $Q_3(1)=56$ and $E_6=44c_3-37$. Every noninitial edge is faithful and has all seven nonprincipal weights by rotation. Thus $c_3=0$ is impossible and $c_3=2$ gives $E_5=5$. This leaves $E_6=7$.

The weights give lifted involution trace $-1$. The positive three-space has trace $-1$ at an involution of $L$ by averaging, so is irreducible. The negative trivial multiplicity alternates $0,1,0,\ldots$ from $v_0$, making the negative four-space irreducible too. Thus $(x_3,tx_3)$ gives $(1,-1)$ and $(x_5,tx_5)$ gives $(X,2+X)$ or $(-1-X,1-X)$. These give exactly both printed vectors in (`a14:coords`). Squaring the group element exchanges the two five-classes, whose traces reduce to $3,7$.

The added check in Lemma VI.16.3 also holds. A cyclic Sylow four would put its generator and square in classes of lengths dividing $15$. The unique nonidentity class of such length cannot contain elements of different orders.
