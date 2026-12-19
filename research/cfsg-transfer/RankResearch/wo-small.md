# A direct removal of the odd core when the diagonal torus has odd part one

This argument uses the wreathed local quotient, the global degree calculation and the ordinary character projection at two. It has no hypothesis about a normal component in an involution centralizer.

## 1. An averaging test

Let $H$ be a finite group with normal odd subgroup $N$ and Sylow 2-subgroup $S$. Let $V$ be an ordinary representation of $H$ with character $\chi$. Suppose
$$
   \chi(sv)=\chi(s)\quad(s\in S^\#,\ v\in C_N(s)).
\tag{1}
$$
Then
$$
   \chi(1)-\dim V^N\ \in\ |S|\mathbf Z_{\ge0}.
\tag{2}
$$
In particular $N$ acts trivially if $\chi(1)<|S|$.

In fact every $su$ with $u\in N$ is $N$-conjugate to $sv$ as in (1). Write $su=ab$ with $a$ its 2-part and $b$ its odd part. Then $a$ maps to $sN$ and $b\in N$. The subgroup $\langle a\rangle$ is Sylow at two in $N\langle s\rangle$. Conjugate it to $\langle s\rangle$ by an element of $N$, using the factorization $N\langle s\rangle=\langle s\rangle N$. The unique lift of $sN$ there is $s$, and the conjugate of $b$ centralizes $s$. Thus the projector $|N|^{-1}\sum_{u\in N}u$ shows that $\chi$ and the character of $V^N$ agree on $S^\#$. Their difference on $S$ is the character of the kernel of that projector, supported at one. Its inner product with the trivial row is the quotient in (2).

The same assertion holds with any 2-subgroup $S$ of $H$ in place of a Sylow subgroup. In the wreathed application it is important to take the entire Sylow subgroup.

## 2. Application to the wreathed case

Use [the plane model and selection](w-local.md). Write $H_i=C_G(i)$ and $O_i=O_{2'}(H_i)$ for each involution $i$ in the nonabelian simple group $G$. All involutions are conjugate. For $H=H_z$, the Sylow subgroup $S=C_m\wr C_2$ has central involution $z$, and
$$
 h=\delta q\equiv1\pmod4,\quad \delta\in\{1,-1\},\quad
 q=p^f,\quad m=(q-\delta)_2\ge4,\quad k=(q-\delta)/m .
$$
The quotient $H_i/O_i$ has plane subgroup $Y_i$ with scalar center of order $m$ and odd field quotient $\Gamma$ of order dividing $f$.

Assume $k=1$. Then $\Gamma=1$. If an odd prime $r$ divides $f$, put $u=p^{f/r}$. The integer
$$
                   \frac{u^r-\delta}{u-\delta}
$$
is odd and greater than one and divides $q-\delta$, impossible.

For a selected ordinary global row $\chi$ and any 2-element $s\ne1$ with involution power $i$, we have
$$
                 \chi(sv)=\chi(s)\qquad(v\in C_{O_i}(s)).
\tag{3}
$$
Indeed $C_G(s)\le H_i$. The ordinary [projection on sections](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md) identifies the restriction on this section with the projection of the restriction to $H_i$ onto its selected rows. Each selected local row kills the odd normal subgroup $O_i$. This also explains why (3) applies when $s$ itself is an involution.

Take $s\in S^\#$. Its involution power $i$ commutes with $z$. We claim $C_{O_z}(s)\le O_i$. This is immediate if $i=z$. Otherwise $zO_i$ is a noncentral involution in $Y_i$. Indeed distinct commuting involutions remain distinct modulo the odd subgroup, and $iO_i$ is the unique central involution. Its centralizer in $Y_i$ is the diagonal torus of order $m^2 k=m^2$ by the plane model. The image of $C_{O_z}(s)$ is odd and centralizes $zO_i$, proving the claim. The argument includes the involutions outside the base $C_m^2$.

By (3), condition (1) now holds for $H=H_z$, $N=O_z$. Use the signed coordinate $p$ of [the Gram calculation](w-gram.md), with sign chosen to give an actual character. The global degree calculation in configuration I gives degree
$$
                 h(h+1)=q(q+\delta).
$$
Indeed $D_0=1-a_{m/2}+p$ has degree zero and $a_{m/2}$ has degree $h^2+h+1$. This is the only input needed from the global degree calculation besides existence of the selected row. More generally any nonprincipal selected row of degree below $2m^2$ suffices.

For $\delta=1$ this degree is $(m+1)(m+2)<2m^2$ since $m\ge4$. For $\delta=-1$ it is $(m-1)(m-2)<2m^2$. Thus (2) and faithfulness of a nonprincipal irreducible of $G$ give
$$
                             O_z=1 .
$$
This proves the assertion even at $q=3$, where the degree used is six, the Sylow order is $32$, and the determinant-one subgroup is not perfect. The same test gives degrees $30,42,90$ against Sylow orders $32,128,128$ at $q=5,7,9$ respectively. No appeal to recognition of smaller wreathed sections or to the odd-order theorem is needed in this last deduction once the indicated character and quotient data hold.
