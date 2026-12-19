# Bounding the three varying half-Frobenius indices

This supplements [Q1–Q5](README.md) and uses their coefficient tables. Let $q=p^{2m+1}$ with $m\ge1$, $S=\tau^{2m+1}$, $G$ the fixed subgroup, and $D=[G,G]$. In each of the Suzuki, Ree $G_2$ and Ree $F_4$ cases,
$$
q\ \le\ |D/Z(D)|.
$$
The separately specified Tits index requires no parameter search. The argument below does not assume an order formula, simplicity or perfectness.

Use nodes $0$ and $\ell=r-1$, interchanged by the reversal. Set $a=e_0 p^m$ and $b=e_\ell p^m$, so $ab=q$. For each sign $\epsilon$ let $X_\epsilon(t)$ and $Y_\epsilon(t)$ be the following polynomial matrices.

* In type $F_4$, take $x_{\epsilon 0}(t)$ and $x_{\epsilon\ell}(t)$ themselves.
* In types $C_2$ and $G_2$, take the conjugates $w_\ell(1)x_{\epsilon 0}(t)w_\ell(1)^{-1}$ and $w_0(1)x_{\epsilon\ell}(t)w_0(1)^{-1}$, using $w_i$ of Q2.

Write $h_i(c)=w_i(c)w_i(-1)$. By the pinning action from Q3, $S$ maps $X_\epsilon(t)$ to $Y_\epsilon(t^a)$ and $Y_\epsilon(t)$ to $X_\epsilon(t^b)$. It also maps $h_0(c)$ to $h_\ell(c^a)$ and $h_\ell(c)$ to $h_0(c^b)$. Indeed the signs in $w_i$ are unchanged by the parameter powers.

## Finite matrix checks

[order.py](order.py) checks the following identities by comparing all coefficients over the prime field, starting from the [certificate](half-certificate.json). Both pairs commute within each sign,
$$
X_\epsilon(t)Y_\epsilon(z)=Y_\epsilon(z)X_\epsilon(t)
$$
for independent variables $t,z$. Each factor is additive by Q2 and conjugation. The first two columns in the table give the weights for conjugation by $h_0(c)h_\ell(d)$. A weight $(u,v)$ means the positive parameter scales by $c^u d^v$, and the negative parameter by its inverse.

| Type | $X_+$ | $Y_+$ | Test entry |
|---|---|---|---|
| $C_2$ | $(0,1)$ | $(2,0)$ | $(1,0)$ |
| $G_2$ | $(-1,1)$ | $(3,-1)$ | $(3,1)$ |
| $F_4$ | $(2,0)$ | $(0,2)$ | $(3,3)$ |

For the weight check, a nonzero position $(j,k)$ of coefficient degree $i$ in a positive letter must have weight differences on nodes $(0,\ell)$ equal to $i(u,v)$. This follows immediately from multiplying on the left and right by the diagonal torus matrices of Q2. The negative letters are checked separately.

Write $M=X_+(t)Y_+(z)$ and $V=X_-(1)Y_-(1)$. The last column is a zero-based position at which
$$
(MV-VM)_{\rm test}=t
$$
as a polynomial in both variables. There are only nine possible coefficient pairs, of bidegree at most $(2,2)$. Multiply the two coefficient matrices for each pair, multiply the result by $V$ in both orders and subtract. [The output](order.txt) records exactly the nonzero coefficient at the indicated entry.

## Passage to the derived central quotient

For $t\in\mathbf F_q$ and $c\in\mathbf F_q^\times$ define
$$
U_\epsilon(t)=X_\epsilon(t)Y_\epsilon(t^a),\qquad H(c)=h_0(c)h_\ell(c^a).
$$
These matrices lie in $G$ by the formulas for $S$, since the appropriate factors commute and $ab=q$. Both $U_\epsilon$ are additive homomorphisms. The torus element $H(c)$ scales $U_+(t)$ to $U_+(\lambda t)$ and $U_-(t)$ to $U_-(\lambda^{-1}t)$ under conjugation. The first weight gives
$$
\lambda=c^a\quad(C_2),\qquad
\lambda=c^{a-1}\quad(G_2),\qquad
\lambda=c^2\quad(F_4).
$$
The second weight scales the second positive parameter by $\lambda^a$. This follows also by applying $S$ to the first factor. In both rank-two cases $a=p^{m+1}$ and $a^2=pq$.

Choose $c$ with $\lambda\ne1$. The displayed exponents are positive and strictly less than $q-1$ for $m\ge1$, so the univariate root bound gives a choice by finite search. For either sign the commutators of $H(c)$ and $U_\epsilon(s)$ therefore produce every $U_\epsilon(t)$ by varying $s$. This places both additive images in $D$.

If two $U_+(t)$ have the same image in $D/Z(D)$, their quotient $U_+(t-t')$ commutes with $U_-(1)=V$. The test entry above forces $t-t'=0$. Thus the quotient contains at least $q$ elements. For an input multiplication table of size $N$ it suffices to consider $q\le N$, hence $m\le N$, in these three families.
