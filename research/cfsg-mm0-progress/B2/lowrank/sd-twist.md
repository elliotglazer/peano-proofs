# No nontrivial compatible odd linear character in the semidihedral case

Assume [sd-local.md](sd-local.md) and write $E=\langle z,y\rangle$. Then
$$
 \boxed{\qquad
 \lambda\in {\rm Irr}(H),\quad \lambda(1)=1,\quad |\lambda|\ {\rm odd},
 \quad \lambda|_{C_G(E)}\ {\rm invariant\ under}\ N_G(E)
       \quad\Longrightarrow\quad \lambda=1 .
 \qquad}
\tag{T}
$$
Here $|\lambda|$ denotes order under multiplication. This is a compatibility obstruction, independent of whether the odd core is solvable. The key point is that the small virtual-character calculation works even without the principal row as an anchor.

## 1. The twisted isometry and its rows

Suppose that $\lambda$ satisfies the hypotheses. In [sd-local.md §5](sd-local.md) insert multiplication by $\lambda$ immediately before induction from $H$ to $G$. Call this isometry $I_\lambda$. By [compatible.md §2](compatible.md) it takes values in the selection $P^\lambda_G$. It preserves virtual characters. Write $\rho^*$ for the selected row of $H$ corresponding to the signed local row $\rho$ of $Y$.

Use the same labels $F_i,F'_i,D,D'$ as in [sd-columns.md §1](sd-columns.md), and write their images for short by the same letters in the next argument. The Gram matrix alone, with the fact that all these functions vanish at the identity, implies that these images are obtained by replacing each row label of $Y$ by a distinct signed irreducible of $G$.

Indeed
$$
                 F_i-F'_i = D-D'=\Delta,\qquad \|\Delta\|^2=4 .
$$
The possibility that $\Delta$ is twice a signed row is excluded by its degree zero. Hence $\Delta$ is the sum of four distinct signed rows, with their signs fixed from now on. Every $F_i$ and $D$ has squared norm three and inner product two with $\Delta$. Thus it has two of these four rows with their fixed signs and a signed outside row. Its partner $F'_i$ or $D'$ has the negative of the complementary pair and the same outside row.

For every $i$ the pair in $F_i$ meets the pair in $D$ in exactly one position and the outside positions differ. Indeed their inner product is one. Equal pairs would require opposite outside terms and contradict degree zero. Complementary pairs would require equal outside terms, contradicting degree zero since the four rows of $\Delta$ have total signed degree zero. For distinct $i,j$ the pairs in $F_i,F_j$ must coincide with distinct outside positions or meet in one with identical signed outside term, since their inner product is two. A repeated pair forces all pairs to be the same, since a different pair could not share both distinct outside positions. If no pair repeats, at least three distinct pairs would be pairwise meeting and each cross the partition into the pair of $D$ and its complement. This is impossible among the four edges of a square. Here $m-1\ge3$ is essential.

The common pair in the $F_i$ is now labeled $\widehat A_0,-\widehat B_0$, in that order with $\widehat A_0$ the one shared with $D$. The other two positions of $\Delta$ are $\widehat B_1,-\widehat A_1$, in that order with $\widehat B_1$ the other one in $D$. The outside positions are $\widehat C_i$ and $-\widehat P$. This proves the assertion on the spanning set, hence on all of $\mathcal L$.

The signed rows just obtained have
$$
                       \widehat\rho(a)=\rho(a)
        \qquad(a\in S,\ \langle a\rangle\ni z).
\tag{6}
$$
For detail, the vector with coordinates $\overline{\rho(a)}$ belongs to $\mathcal L$ by the projection lemma on $Y$ and the local section support. For a row of $G$ selected by $P^\lambda_G$, reciprocity gives its coefficient in $I_\lambda$ of this vector as the conjugate of its value at $a$. Indeed apply [compatible.md (2)](compatible.md) at $a$, then [sections.md (1)](sections.md) in $H$ to the restriction twisted by $\overline{\lambda}$. This gives the sum of the values $\rho^*(a)=\rho(a)$ times the signed multiplicities of $\lambda\rho^*$ there, since $\lambda(a)=1$. As $I_\lambda$ acts by placing hats on all the coordinates of this vector, (6) follows. All labeled rows are selected since each occurs in at least one image.

In fact, when $\lambda=1$, the selected rows of $G$ are exactly the $m+4$ labeled rows, and their values on **every** element of $H$ with involution power $z$ equal the matching values $\rho^*$ there. To see this, for such an element $g$ use the vector $(\overline{\rho^*(g)})_\rho$. Projection of the corresponding scaled class indicator in $H$ is supported on its 2-section and kills no allowed coordinates in this evaluation vector. It factors through the odd kernel, and restriction to $Y$ shows the vector belongs to $\mathcal L$. The same calculation using the ordinary projection in $G$ gives the values and zero on any additional selected row. Every even-order element is conjugate to one of this form. An additional selected row would therefore vanish on all even-order elements and be nonprincipal. Orthogonality to the principal row would give selection integer zero, a contradiction.

## 2. A second solution of the class equations

Set
$$
 d_i=\widehat A_i(1),\qquad X_i=\widehat B_i(1),\qquad
 c=X_0-d_0=X_1-d_1,\qquad b=X_0+d_1=X_1+d_0 .
$$
The two equalities follow by evaluating the images at one. The signed degrees $c,b$ are those of $\widehat C_i,\widehat P$, so neither is zero. Assume now $\lambda\ne1$. By [compatible.md §2](compatible.md) no row here is principal. Since the ambient group is simple nonabelian all absolute degrees are greater than one. By (6) and fusion, $\widehat A_0$ is one on all nonidentity elements of $S$. The same argument as [sd-columns.md (5)](sd-columns.md) applies to $\widehat A_1$, hence
$$
 d_0\equiv1\bmod4m,\qquad d_1\equiv1+2m\bmod4m,\qquad
 |d_0|,\ |d_1|\ge 2m-1,\qquad d_0\ne d_1.
\tag{7}
$$

Use $X$ for the **untwisted** parameter of [sd-columns.md](sd-columns.md), and abbreviate
$$
         R=\frac{(X-h)^2}{X(X-1)}>0 .
$$
Equation (3) in that note remains valid for the new signed rows. The extra factor $\lambda$ is one on every product of two involutions of $H$ by odd order. The local double count is unchanged. Applied to $F_i,F'_i$ this gives
$$
       R=\frac1{d_i}-\frac{h^2}{X_i}+\frac{(h-1)^2}{X_i-d_i}
            =\frac{(X_i-h d_i)^2}{d_i X_i(X_i-d_i)}
             \qquad(i=0,1).
\tag{8}
$$
Subtract and cancel $d_1-d_0\ne0$ to get $X_0 X_1=h^2 d_0 d_1$. Thus for some $i$, $t=X_i/d_i$ has $|t|\ge q$. By (8),
$$
                 0<R d_i=\frac{(t-h)^2}{t(t-1)}
                          \le\frac{4q}{q-1}.
\tag{9}
$$
For $h>0$ the bound improves to four. Indeed for $t\le-q$ use $t(t-1)>t^2$ and for $t\ge q$ use $0\le t-h\le t-1$. Thus (7) forces
$$
      R\le \frac{4q}{(q-1)(2m-1)},\qquad
      R\le \frac4{2m-1}\quad\hbox{if }h>0 .
\tag{10}
$$

## 3. The untwisted row violates (10)

Recall from [sd-columns.md](sd-columns.md) that
$$
  Y_1=\frac{X(X-1)}{h^2-X},\qquad
  |Y_1|\ge 2m-1,\qquad Y_1\equiv1+2m\bmod4m .
$$
Suppose $q\ge29$. If $m\ge8$ then $|X|\ge3q$, since otherwise
$$
      |Y_1|<\frac{3(3q+1)}{q-3}<15 .
$$
Consequently $R\ge(2/3)^2/(1+1/(3q))>4q/(15(q-1))$, a contradiction.

If $m=4$ then $|X|\ge5q$. Otherwise $Y_1$ is positive and
$$
       Y_1<\frac{5(5q+1)}{q-5}<31 .
$$
The congruence permits only 9 and 25. For either $Y_1=k^2$ the discriminant
$(Y_1-1)^2+4Y_1 q^2$ of the integral equation for $X$ is strictly between
$(2kq)^2$ and $(2kq+1)^2$. Indeed $64<12q+1$ and $576<20q+1$ for $q\ge29$. Therefore $R\ge(4/5)^2/(1+1/(5q))>4q/(7(q-1))$, again impossible.

For $q<29$ the following is the finite check. Loop over the positive and negative divisors $d$ of $h^2(h^2-1)$, set $X=h^2-d$, and compute $Y_1=X(X-1)/d$. Retain integral $Y_1$ for which $X,Y_1,X+Y_1-1,X+Y_1,X-1$ have absolute value greater than one and $X-h,Y_1-1$ are both $2m\bmod4m$. This is exhaustive by [sd-columns.md (4)–(5)](sd-columns.md). Direct integer comparison gives the following counts and a minimizing value of $X$.

| $h$ | $3$ | $-5$ | $7$ | $-9$ | $11$ | $-13$ | $-17$ | $19$ | $23$ | $-25$ | $27$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| count | 2 | 3 | 2 | 3 | 6 | 6 | 2 | 9 | 3 | 6 | 14 |
| $X$ at minimum | 11 | $-125$ | 55 | $-729$ | 99 | $-2197$ | $-4913$ | 171 | 391 | $-15625$ | 243 |

For $q=3$ the minimum $32/55$ exceeds $4/7$. In all other columns it exceeds $3/4$, whereas $4q/(7(q-1))\le5/7$. This contradicts (10) and finishes (T). See [sd-check.mjs](sd-check.mjs) for the integer check. The four-row support argument is bounded by the ordinary list, and all inequalities can be read as integer cross products. The additional finite coefficient operations for the twist were given in [compatible.md §3](compatible.md).
