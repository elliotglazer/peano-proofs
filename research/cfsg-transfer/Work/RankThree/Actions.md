# A commuting action test with just normalization

**Lemma.** Let $q$ be odd, $Q$ a $q$-group, $T$ a $q'$-group and $P$ a $q$-group. Suppose $T\rtimes Q$ acts on $P$, with $T$ the normal factor. If $C_P(Q)\le C_P(T)$, then $[P,T]=1$. No faithfulness is required.

This is Thompson's extension of the commuting-actions lemma. See [Kurzweil and Stellmacher, Theorem 8.5.3, pp. 205–207](https://homes.psd.uchicago.edu/~sethi/Teaching/P342-W2017/Kurzweil-Stellmacher_Theory%20of%20finite%20groups.pdf#page=217). We verify the class-two argument in the finite-table setting.

Suppose otherwise and choose an invariant subgroup $Y\le P$ of smallest order with $[Y,T]\ne1$. Then $[Y,T]$ is invariant under $T\rtimes Q$, and $[Y,T,T]=[Y,T]$ by [coprime displacement](../../OddOrder/02-solvable.tex#L696-L708). Hence $Y=[Y,T]$. Every proper invariant subgroup of $Y$ is fixed pointwise by $T$, so in particular $T$ centralizes $Y'$. Then each $y^{-1}y^t$ centralizes $Y'$ since $Y$ normalizes $Y'$ and $T$ fixes every element of $Y'$. Thus $Y$ has class at most two.

Define an addition on its underlying set by
$$
                       x+y=xy[y,x]^{1/2}.
$$
Here $[y,x]=y^{-1}x^{-1}yx$ is central, and square root means raising to $(|Y|+1)/2$. This addition is commutative since $yx=xy[y,x]$ and $[x,y]=[y,x]^{-1}$. The two ways of adding $x,y,z$ both give the product $xyz$ times the square root of $[y,x][z,x][z,y]$, by the class-two commutator rules. Identity and inverses are unchanged. Thus we have an abelian $q$-group with the same actions and the same fixed sets. All automorphisms preserve the new law.

In that abelian group average over $T$, dividing by $|T|$ modulo $|Y|$. This projection onto $C_Y(T)$ commutes with the $Q$-action because $Q$ normalizes $T$. Since $T$ acts nontrivially its kernel is nonzero. The orbit count under $Q$ gives a nonzero $Q$-fixed vector in that kernel. This contradicts $C_Y(Q)\le C_Y(T)$. The lemma follows.

The choice of $Y$ uses only masks on $P$. The new operation and its commutativity and associativity are finite table identities, the inverse of $|T|$ is computed modulo $|Y|$, and the average is a sum with $|T|$ entries. All of these steps fit [the interpretation in I.1](../../OddOrder/01-arithmetic.tex). The class-two addition uses the oddness of $q$.
