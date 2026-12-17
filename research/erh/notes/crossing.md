# ERPR-X1. Integral coefficients in the crossing identity

## Scope

This is a bounded diagnostic for ERPR-A2 and the crossing calculation in the proof of Proposition `erpr-flat` of the price argument. It compares the exterior basis formula with the signed determinant in the [crossing appendix, lines 7–140](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex#L7-L140) and [the arithmetic reduction, lines 1408–1463](../../../verification/r32/earlier/schanuel-review.tex.txt#L1408-L1463). The calculation checks signs, divided derivatives and energy shifts. The proof in the article is independent of this test. The run gives no result about larger index sets, asymptotic state counts or curvature.

## Identity and finite range

For a finite set $I$ of nonnegative integers put $h(I)=\sum_{i\in I}(i+1/2)$. Let $c_j$ denote exterior multiplication on the left and $a_j$ signed deletion. Form

$$
 \psi(z)=\sum_{j\ge0}(c_jz^j+a_jz^{-j-1}),\qquad
 Y_I(z)={:}\prod_{i\in I}\partial_z^{(i)}\psi(z){:}.
$$

Order $I$ increasingly and place all creation operators first by a stable signed permutation. The divided derivative acts on $z^b$ with coefficient $\binom bi$. For $m=|I|=|J|\ge1$ and $L=h(I)+h(J)-1$ the checked matrix equality is

$$
\begin{aligned}
 [z^{-s-1} w^s](z-w)^L
 &\big(Y_I(z)Y_J(w)-(-1)^{m^2}Y_J(w)Y_I(z)\big)_{A,B}\\
 &=\mathbf1_{A=B}(-1)^{\binom m2+\sum_{i\in I}i}
     \det\left[\binom{i+j}i\right]_{i\in I,\,j\in J}.
\end{aligned}
$$

The run takes all $h(I),h(J)\le11/2$, all $h(A)=h(B)\le4$, and every integer $-4\le s\le4$. There are 76 ordered pairs $(I,J)$ and 11 ordered pairs $(A,B)$, including off-diagonal pairs of equal energy. The left side preserves energy since the total Laurent degree is $-1$ after multiplication by $(z-w)^L$.

The script stores doubled energy as an integer and enumerates the states at an exact level by their greatest index. For the term $z^{L-a}w^a$, the two intermediate energies are $h(B)+s-a+h(J)$ and $h(B)-s+a-h(J)$. Negative levels contribute no states. The intermediate sum includes every state at the indicated level even when that level exceeds the external cutoff.

In a normally ordered block the modes of a deletion belong to the input and those of a creation to the output. The code enumerates these possibilities, computes each divided derivative using $\binom{-j-1}i=(-1)^i\binom{j+i}i$, applies the reordered exterior operators right to left, and rejects any illegal creation or deletion. This evaluates each required Laurent mode directly. The right side is obtained separately by expanding a determinant over permutations. All arithmetic uses integers.

## Replay

From the directory containing `crossing.py` run

```sh
python -B -X utf8 crossing.py
```

Only the standard library is required. The run used CPython 3.14.7. The SHA-256 digest of `crossing.py` is `a5b19d252dc9c062c67cbdb09e1ab7fd0ca060d84a6dcaa2b497932cd38f5933`. It completed with exit status zero.

```text
m  field_pairs  checked_entries  reversed_sign_failures
1  36  3564  1693
2  36  3564  2943
3  4  396  343
Verified entries 7524
Reversed-sign failures 4979
```

For the negative control the second product enters with the opposite sign. For example, $I=J=\{0\}$, $A=B=\varnothing$ and $s=-1$ give first product zero and second product one. The prescribed left side equals one while the altered one equals minus one. The program signals an error on any mismatch in the original identity, any change in coverage, or any change in the failure counts for the negative control. The control is evaluated over the integers, where the two signs can be distinguished.
