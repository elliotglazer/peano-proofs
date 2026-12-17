# WU-X · The external input at the end of §27

[Version key](RESEARCH.md) · [Earlier full calculation F-08](../exceptional/F08.md) · [Exact grid and conservation](../cross/finish.md) · [Tail](../cross/finish-height.md). The operative passage is S 21002–21032, Sr 21013–21043. The four citations keyed PSPArev refer to P4. Three of these are in that passage. P4 §20 agrees with P3 §20, and the §19 comparison relevant to it agrees as well.

## WU-X1. The changed premise

P1 §19 does **not** suffice for this numerical replay. Its carry allowance at P1 19995 omits the interval width. Translating caps puts the two tops at $J,J+T$. The common-start bound with the full interval is $2U_*\sqrt{\log2}$ per real coordinate, as at P4 21156–21166. After summing squares over at most $2vN$ coordinates before normalization, $U_*\le v$ is available, and the stated $16v^2(\sigma+1/\sqrt r)$ allowance remains sufficient. In the weak argument the width is included directly, see [WU-T2](sampling.md) and [WU-W4](words.md). In this additional ordinary use Sr expressly specifies the revised edition with this correction.

I traced the margin from the comparison through F08.5–6 to the exact two tests. Use $c_0=F_2(6)$ and a step exponent $C=F_8^{[c_0-1]}(X)$ with $X\ge\max(D,c,c_0)$. The width is included before precision is set, as in F08.3–4. The active length after clipping loses at most $1/y_0<\lambda/4$ from $1-\beta\ge5\lambda/4$. Both real copies in the kernel term fit $2v_*\log 2/\log k\le1/y_0$. The resulting joint error $((v_0+1)^2+2)100(v_0+1)^3/y_0<1$ rules out $r<h$ because at $m=Ad$, $d>A^h$, the lower bound $Ad-A^h>(A-1)d$ exceeds $4C_0d/\lambda+1/(2\lambda q_*)$ for $A=\lceil 8C_0/\lambda\rceil+10$. Thus there are enough common rows. If a period coefficient is nonzero, eliminating one period gives the remaining independent rows via the distinct pivot slots. That elimination uses the same nearby tuple for all the rows. Choosing the free slots afresh after each polynomial would not suffice.

## WU-X2. Both induction alternatives

The terminal numerical assertion with $2^{-4B^2}$ alone would not imply $\mathcal S^+$. In the separated branch, P4 19788–19793 gives the **Euclidean** bound $\sqrt a\,e^{-k^2}$ on distance to the complex kernel before relaxing it. The orthogonal correction in maximum norm is smaller than or equal to this. For $B=\lfloor k^{1/3}\rfloor\ge 100(H+a+2)$ we have
$$
 k^2-\tfrac12\log a\ge B^6-\tfrac12\log B>5B^2\log 2 .
$$
In the other branch of P4 21372–21385 run the stronger induction assertion at $H_1=H_2=\lfloor k^{1/(10^4(c+1)^2)}\rfloor$. With $k=H^{\lfloor C/4\rfloor}$ the size inequalities of F08.2 give $H_1\ge H$ and $H_1^c\le k^{1/100}\le H^C$. Retain its $B$, projection and full selection, restricting just the integer tests. At the empty selection nonzero integer constants already have modulus at least one. The final step has empty higher-dimensional premise. The $D+1$ steps cost $(c_0-1)(D+1)$ iterates before the height change below. One spare iterate absorbs the extra exponent $(D+4)^2$ since $2^x\ge x(x+4)^2$ for $x\ge\max(16,D)$.

## WU-X3. Algebraic coefficients and final quantifiers

At $L=H^{(D+4)^2}$ the same choice of rows and coordinates works on the integer list. For any single tested $P$ there are at most $N_0=(H+1)^a$ coefficient slots. Multiply by the product $d_0$ of the positive leading coefficients of their primitive minimal equations. The polynomial norm over their common field is a nonzero integer polynomial of degree at most $H^2$. The embeddings act on coefficients only. By P4 302–323, the bound for log coefficient maximum and for $\log d_0$ plus the log-positive losses on other factors is
$$
 H(\log N_0+4H^3N_0+5H^3+H^2)<L.
$$
Here $N_0\le H^{2a}$ and $(D+4)^2>2a+8$. Therefore the true graph gives $|P(y)|\ge e^{-B/8-L}\ge e^{-B/4}$. The fields can vary with $P$ because the integer list is tested simultaneously. This also confirms the use of the corrected primitive minimal data in [WU-P5](prices.md). Taylor truncation at degree $B^5$ costs at most $N_0\,2^{5H^3}H(e^H+1)^H2^{-B^5}<2^{-2B}$ by telescoping, using $m!\ge(m/e)^m$ at $m=B^5+1$. As $e^{-B/4}>2^{-B/2}\ge 2^{1-B}+2^{-2B}$, both stronger margins hold on the same witnesses.

Only after the independent tail does one have a standard finite family of exceptional **pairs**. Arbitrary rational inputs at a single such pair are not yet a finite list. The exact-grid reduction at unchanged height and unchanged upper bound handles them, including equality by the strict failure tests. For the stronger projection the clearing factor includes $2^{10B^2}$ and the squared Gram determinant. See XF-3–4 of [the grid review](../cross/finish.md). The ordinary argument just checked implies truth of each resulting closed bounded test. Each such computation has a finite proof from its primitive recursive equations. This reasoning uses no internal PA reflection. I have not evaluated any cutoff, exhaustive grid or least constant. The least-constant search and the weak main assertion are separate from this input. I found no remaining dependency on the deficient P1 carry estimate in Sr.
