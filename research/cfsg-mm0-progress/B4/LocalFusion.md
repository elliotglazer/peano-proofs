# Local normalizers and fusion in a minimal odd simple group

Here $G$ is finite, nonabelian simple of odd order, and every proper subgroup is solvable. Fix $p\mid|G|$, a Sylow $p$-subgroup $P$, and put
$$
D(T)=\bigcap\{A\le T:A\text{ abelian of maximum order in }T\},
\qquad M=N_G(D(P)).
$$
The subgroup $D(T)$ is characteristic and contains $Z(T)$ for any nontrivial $p$-group $T$. We use right conjugation. The only local input beyond finite group arithmetic is the formula
$$
H=O_{p'}(H)N_H(D(T))\qquad (1\ne T\in{\rm Syl}_p(H),\ H<G).        \tag{1}
$$
This is [Normalizer.md](Normalizer.md) at $p\ge5$ and [Three.md](Three.md) at $p=3$. An alternative proof at three is [B2's odd normalizer lemma](../B2/odd-normalizer.md). The hypotheses hold since $H$ is solvable of odd order.

**Theorem.** Every conjugation by $G$ from a subgroup of $P$ into $P$ agrees on its domain with conjugation by a member of $M$. Consequently $P\le M'$ and every maximal subgroup $L$ containing $M$ satisfies $P\le L'$.

## 1. Deleting a normal subgroup of coprime order

Suppose $H=V N$ where $V\triangleleft H$ is a $p'$-group. For $X\le N$ a $p$-group and $h\in H$ such that $X^h\le N$, conjugation by $h$ on $X$ agrees with that by some member of $N$.

Choose $n\in N$ with $hV=nV$. The subgroups $X^h,X^n$ project to the same subgroup modulo $V$, and both lie in $N$. They are Sylows in $(V\cap N)X^h$, of order $|X|$. Hence we can conjugate $X^n$ to $X^h$ by $v\in V\cap N$, removing the final $X^h$ factor from any conjugator. For each $x\in X$, the elements $x^{nv}$ and $x^h$ now lie in $X^h$ and have equal images modulo $V$. Projection is injective there, proving the claim. This adjustment is necessary because the chosen $n$ need not send $X$ into a previously specified Sylow subgroup.

## 2. Two descending inductions

For each possible order $m$ between $1$ and $|P|$ consider these assertions.

* $F(m)$ says that conjugations in $G$ from a subgroup of $P$ of order $m$ into $P$ can be realized inside $M$.
* $L(m)$ concerns any $H=N_G(B)$ with $1\ne B\le P$ such that $T=P\cap H$ is Sylow in $H$ and $|T|=m$. It says that **all** conjugations in $H$ between subgroups of $T$ can be realized inside $M$, regardless of the orders of the two subgroups.

Assume both assertions at larger orders and prove $L(m)$ first. The normalizer $H$ is proper by simplicity and $T\ge B$. By (1) and §1 it suffices to realize conjugations on subgroups of $T$ supplied by
$$
                      N_H(D(T))\le K=N_G(D(T)).
$$
If $T=P$ this is already inside $M$. Otherwise
$$
                      W=P\cap K\ \ge N_P(T)>T .
$$
Choose a Sylow of $K$ containing $W$, and take $v\in G$ carrying that Sylow into $P$. Thus $K^v=N_G(D(T)^v)$ meets $P$ in a Sylow of order greater than $m$, with $1\ne D(T)^v\le P$. By $F(|W|)$ the map of $v$ on all of $W$ agrees with some $a\in M$. A conjugation by $k\in N_H(D(T))$ taking $X\le T$ into $T$ becomes a conjugation by $k^v$ between subgroups of $P\cap K^v$. By $L(|P\cap K^v|)$ this last map agrees with one by $c\in M$. The original map is therefore induced by $aca^{-1}$ on $X$. This proves $L(m)$.

For $F(m)$ the case $m=1$ is immediate. Otherwise choose in each conjugacy class a representative $B\le P$ such that $N_P(B)$ is Sylow in $N_G(B)$. This follows by transporting a Sylow of the normalizer of any representative into $P$. Consider $x\in G$ carrying $U\le P$ to $B$. By conjugating Sylows in $N_G(B)$ there exists $y\in N_G(B)$ with
$$
                         N_P(U)^{xy}\le N_P(B).
$$
If $U=P$ then $x\in N_G(P)\le M$. Otherwise $N_P(U)>U$, so $F(|N_P(U)|)$ realizes the map of $xy$ on $U$ inside $M$. By $L(|N_P(B)|)$ the adjustment by $y^{-1}$ on $B$ is likewise realized inside $M$. This handles every transporter to $B$. Composing with the inverse of a second such transporter handles arbitrary conjugations inside $P$. This proves $F(m)$, closing the induction.

## 3. Transfer and a consequence for maximal subgroups

Since $P\le M$, the theorem on $P$ gives control of conjugation between arbitrary $p$-subgroups of $M$ by first conjugating the two subgroups into $P$ inside $M$. The transfer from $G$ to the $p$-primary part of $M/M'$ therefore restricts on $p$-elements of $M$ to the power $[G:M]$ of their canonical images, as in [B2 transfer §3](../B2/transfer.md). The transfer is trivial by perfectness of $G$, and the index is prime to $p$. This proves $P\le M'$ and hence $P\le L'$ for every $L\ge M$.

In particular, if $L$ is maximal and $P$ is outside its normal nilpotent Hall core $H$, then the image of $P$ is a full Sylow subgroup of $L/H$ contained in $(L/H)'$. To exclude that case it would suffice to exhibit a nontrivial $p$-quotient of $L/H$. Solvability alone does not supply such a quotient for a specified prime.

## 4. Bounds

The two inductions in §2 use the same list of subgroup masks of $G$ and conjugations by group elements. Both predicates can be tested by bounded loops over this list and the finite table, including finding the elements giving the equal conjugations. At most $|G|$ descending steps are needed, with $L(m)$ preceding $F(m)$. The proof of (1), the quotient in §1 and the transfer in §3 have the finite arithmetic bounds in the cited arguments. Thus the induction can be carried out with the checked partial list of conjugation witnesses and its computation trace as an existential invariant in $I\Sigma_1$.
