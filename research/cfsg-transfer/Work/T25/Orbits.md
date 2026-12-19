# The visible 2-group stabilizes every factor

Use the maximal elementary case of [Selection V4](Selection.md), with any of its lines $B$. Work in $Y=Y_B$ and denote the images of $E,U,R$ by the same letters. Thus $E$ is elementary of rank $m=e_p\ge4$, $U$ has index $p$, $R\le D=C_Y(P)$ is an $E$-invariant 2-group with
$$
           [R,E]=R\ne1,\qquad [R,U]=1,\qquad P=O_p(Y).
$$
Write $Z=Z(P)$. The product of simple factors of the socle of $D/Z$ is denoted by $\prod_{i\in I} S_i$, with lifts $V_i$ as in Selection V1. In particular $p\mid |S_i|$. We use
$$
   \begin{split}
    &\text{every element of order }p\text{ in }C_Y(E)\text{ lies in }E,\\
    &r_p(N_Y(T))\le m\qquad(1\ne T\le Y\text{ a }2\text{-group}).       \tag{1}
   \end{split}
$$
The first assertion follows by lifting through $K_B$ to an elementary subgroup containing the original $E$, which is maximal by inclusion. The second is [Constrained C2](Constrained.md).

## F1. Orbit differences with a central kernel

**Theorem.** The group $R$ fixes every $i\in I$. This conclusion needs just the first part of (1) and the displayed action conditions on $R,E,U$.

Suppose it permutes some factors nontrivially. Every element of $E$ acting trivially on the set $I$ lies in $U$. Indeed if such an element $e$ were outside $U$ then $[R,e]=R$, since $E=\langle U,e\rangle$, and all those commutators act trivially on $I$. In particular an element of order $p$ **in the preimage of the socle in $D$** that centralizes $E$ must centralize $R$. It belongs to $E$ by (1) and fixes the factors by inner conjugation on the direct product.

Consider the induced permutation of $R$ on the set $\mathcal I$ of $U$-orbits on $I$. This is well-defined since $R$ centralizes $U$. It is nontrivial. Indeed on a single $U$-orbit any permutation commuting with $U$ is determined by the image of one point and is a translation by an element of $U$, since $U$ is abelian and transitive there. Thus if all these orbits were preserved the 2-group $R$ would act trivially on each.

Fix an $R$-orbit $\mathcal B$ on $\mathcal I$ of size greater than one. Choose $e\in E\setminus U$. Since $E$ normalizes $R$, either $e$ moves $\mathcal B$ in a cycle of length $p$, or it preserves it. We take right actions throughout.

For a $U$-orbit $O\in\mathcal B$, choose an element $w$ in the preimage of the socle with image supported exactly on $O$, of order $p$ modulo $Z$ and fixed by $U$ modulo $Z$. To make this choice, take $i\in O$. The stabilizer $U_i$ acts on $S_i$ with a fixed group of order divisible by $p$, by counting elements modulo $p$. Take an element of order $p$ there and transport it along $O$. The resulting tuple gives the required lift, which may be chosen in $\prod_{i\in O} V_i$. If $e$ preserves $O$, we can use $E_i$ instead of $U_i$ and make the tuple fixed by $E$ modulo $Z$.

For $r\in R$ with $O^r\ne O$, set
$$
                               d=w^{-1}w^r .
$$
The two factors commute, being supported on disjoint sets of mutually commuting $V_i$. Also $w^p\in Z$ and $[w,U]\le Z$, while $R$ centralizes $Z$ and $U$. Hence $d$ has order $p$ and centralizes $U$. In particular this construction imposes no splitting condition on the central $p$-extension.

## F2. The two cycle cases

Suppose first that $e$ moves $\mathcal B$. Choose any $O$ in it and $r$ as above. The conjugates of $d$ by $e^j$, $0\le j<p$, have disjoint supports and commute. Their product $v$ has order $p$ and is fixed by $E$. It does not commute with $r$. On $O^r$ its image is that of $w^r$, whereas the image of $v^r$ there is that of $(w^{-1})^r$, distinct since $p$ is odd. The other conjugates cannot contribute since $r$ preserves each of their separate $R$-orbits on $\mathcal I$. This contradicts F1.

Suppose now $e$ preserves $\mathcal B$. It fixes some $O\in\mathcal B$ since $|\mathcal B|$ is a power of two. It moves some other $O'\in\mathcal B$, since otherwise $R=[R,e]$ would act trivially on $\mathcal B$. Choose $r\in R$ with $O^r=O'$ and choose $w$ fixed by $E$ modulo $Z$. The product
$$
        v=\prod_{j=0}^{p-1}d^{e^j}
          =w^{-p}\prod_{j=0}^{p-1}w^{\,r^{e^j}}
$$
has commuting factors on the left. Indeed $d^{e^j}=w^{-1}w^{\,r^{e^j}}$ by cancelling the two central corrections, and the supports of the second factors are the distinct $O'^{\,e^j}$, disjoint from $O$. Thus $v$ centralizes $E$ and has order $p$. Its support modulo $Z$ is the union of the $O'^{\,e^j}$, a proper nonempty subset of the union of the $U$-orbits in $\mathcal B$, since the contribution at $O$ is $w^{-p}\in Z$. The support is not $R$-invariant by transitivity on $\mathcal B$. This again contradicts F1 and proves the theorem.

## F3. A rank bound for the remaining permutations by $E$

Let $E$ have an orbit of size $k=p^a>1$ on the factors and let $H$ be the stabilizer of $i$ in that orbit. The kernel $H_0$ of $H$ on $S_i$ centralizes $V_i$, since $V_i$ is perfect and commutators of such an operator with it are central. By abelianness it centralizes every $V_j$ on the orbit. Put
$$
       b=r_p(H/H_0),\qquad
       t=\max_{A\le V_i\text{ elementary at }p}
                   r_p(AZ(V_i)/Z(V_i)).
$$
Then
$$
                         (k-1)t\le a+b .                              \tag{2}
$$
Take an elementary $A_j$ of rank $t$ injecting modulo the center in each of $k-1$ factors. This is possible by choosing a complement to the central intersection in an elementary group realizing the maximum. Together with $H_0$ their product is elementary of rank $m-a-b+(k-1)t$. Independence follows by projection in $D/Z$ on the $A_j$ and the fact that $H_0$ acts trivially on every factor in the orbit. The group centralizes a nontrivial 2-subgroup of the remaining $V_j$, since its nonabelian simple quotient has even order by [Part I](../../OddOrder/11-conclusion.tex). This proves (2) by (1).

If $Z(V_i)=1$, then $t=r_p(S_i)$ and, writing $o$ for the rank of the image of $H$ in $\operatorname{Out}(S_i)$, one has $b\le t+o$. Therefore
$$
                            (p^a-2)t\le a+o .                          \tag{3}
$$
In particular if the action is inner, the only possibility is $p=3,\ a=1,\ t=1$. This follows since $t\ge1$ and $p^a-2>a$ except in that case. If $o\le1$, the only possibilities have $p=3,\ a=1,\ t\le2$. These bounds concern the residual permutation by $E$. The theorem F1–F2 did not assume an outer rank estimate.

## F4. Arithmetic

All orbits and stabilizers here are computed on at most $n=|G|$ factors, since these are nontrivial direct factors in a quotient of a subgroup of $G$. Transport is by a finite search through $E$ of size at most $n$, and the products over a cycle have length $p\le n$. The searches, subgroup maxima and table bounds of [Selection V5](Selection.md) apply unchanged. The theorem and (2) use no catalogue properties beyond the odd-order input for (2).
