# A four fixing a second active lift

Use the maximum and the class of components of
[Defect](Defect.md). Suppose at a maximum with $B\ne1$ there
is just one active lift. Write $K_i$ for its conjugates, with
$$
 I_i=O(K_i),\quad M_i=K_i/I_i,\quad
 C_i=C_G(K_i),\quad N_i=N_G(K_i),\quad R_i=O(N_i).
$$
Here and throughout $O$ denotes the odd core. By Defect every
involution $s\in C_i$ has $H_s=C_G(s)\le N_i$, and $K_i$ is
the unique active lift of a selected component in
$X_s=H_s/O(H_s)$. No other $C_j$ contains $s$. We use
the odd-order theorem of I.

## 1. A containment test

Let $i\ne j$ and let $U\le C_i\cap N_j$ be a four-group. Then
$$
 R_j\le N_i,\qquad
 K_j\le N_i\ \Longrightarrow\ [K_j,K_i]=1.                 \tag{1}
$$
In particular if the two groups do not commute, $U$ acts
faithfully on $M_j$ and
$$
         \langle C_{M_j}(u):u\in U^\#\rangle<M_j .           \tag{2}
$$

The first inclusion follows by four-group generation of the
odd group $R_j$, since $C_{R_j}(u)\le H_u\le N_i$ for
each $u\in U^\#$. We have $I_j\le R_j$ by characteristicity.
Each $C_{K_j}(u)$ maps onto $C_{M_j}(u)$ by parity on
the fibers. Thus generation of $M_j$ would give
$K_j\le N_i$, as would a nonidentity kernel on $U$.

Assume $K_j\le N_i$. If some $u\in U$ acts nontrivially on
$M_j$, then $[K_j,u]\le K_j\cap C_i$, since $C_i$ is normal
in $N_i$. The commutators have noncentral image in $M_j$.
Indeed central displacements would be trivial by perfectness.
The normal subgroup $K_j\cap C_i$ therefore covers $M_j$
and has odd solvable quotient in the perfect $K_j$. It equals
$K_j$.

It remains to treat $[U,M_j]=1$. Take an involution $t$ of
$C_j$ fixed by $U$, possible by parity. Thus $t\in N_i$ and
$t\notin U$. For $u\in U^\#$ put
$$
                     P_u=C_{K_j}(u)^{(\infty)}.
$$
It maps onto $M_j$. Applying [Universal §§1–2](Universal.md)
at $t,u$, the image of $P_u$ in $X_u$ has single or paired
support by components all selected, since they map onto
$M_j$. As in Defect §3, $P_u$ lies in the product of their
canonical lifts.

If the support misses the image of $K_i$, all those lifts
are inactive. Each centralizes $K_i$. Indeed its commutator
with $K_i$ lies in its own intersection with $O(H_u)$, central
in it by inactivity. The commutator vanishes by perfectness.
Hence $P_u\le C_i$, and once again $K_j\cap C_i$ covers $M_j$.

Otherwise for every $u$ the support contains the image of
$K_i$. As $t\in N_i$, that component cannot belong to a pair
interchanged by $t$. Formula (6) of Universal now gives
$$
                 P_u=C_{K_i}(t)^{(\infty)}
                     \qquad(u\in U^\#).
$$
Every $C_{I_j}(u)$ normalizes this *same* subgroup $P$, so
$I_j$ normalizes $P$ by four-group generation. As $K_j=I_jP$,
perfectness and odd-order solvability give $K_j=P$. Then
$U\le C_j$, impossible. This proves (1) and (2). In
particular the criterion needs no injectivity hypothesis on
the action of a general involution normalizing $K_j$.

## 2. Reciprocal fours and odd cores

Suppose there are fours
$$
                V_i\le C_i\cap K_j,\qquad
                V_j\le C_j\cap K_i.                         \tag{3}
$$
Then $C_i\le N_j$ and $C_j\le N_i$ by centralization of the
opposite four. Write $X=N_i/R_i$ with bars for this quotient.
The image $\bar K_i$ identifies with $M_i$, since
$K_i\cap R_i=I_i$. It is normal in $X$.

Here is a test involving only the natural automorphism group
of $M_i$. Suppose no nontrivial odd subgroup of
$\operatorname{Aut}(M_i)$ is normalized by the inner images
of all $C_{M_i}(\bar v)$ for $v\in V_j^\#$. Then
$$
                            R_j\le R_i.                     \tag{4}
$$
Consequently the test in both directions gives equality.

Indeed (1) puts $R_j$ in $N_i$. Its image $\Gamma$ in $X$
is normalized by each $C_X(\bar v)$. Every member has a
representative centralizing $v$ by parity on the fiber,
and $H_v\le N_j$. The image of $\Gamma$ in
$\operatorname{Aut}(M_i)$ is therefore trivial by the test.
Put $W=C_X(\bar K_i)$. Then $\Gamma\le W$, and $W$
normalizes $\Gamma$ since it centralizes $\bar V_j$.
But $O(W)=1$ by normality in $X$ and $O(X)=1$, proving (4).
There is no assumption that $W$ is the image of $C_i$.

When $R_i=R_j=R$ we can work in
$$
                         Y=N_G(R)/R .
$$
For each conjugate index $h$ with $R_h=R$, the normalizer in
$Y$ of $\bar K_h$ is $N_h/R$. Indeed $K_h$ is the terminal
derived group of $K_hR$ by perfectness and the solvable
quotient. Also
$$
 C_Y(\bar s)\le N_h/R\qquad
      (s\text{ an involution of }C_h),                       \tag{5}
$$
by the same odd adjustment. More generally if $s$ is any
involution in $C_hR$ it is conjugate by $R$ to an
involution in $C_h$, by lifting the order-two group and
Sylow conjugacy. This proves attachment also for these
images. Distinct indices cannot give the same image
$\bar K_h$, by recovery of $K_h$ as the terminal derived
group. In particular when $s$ and $s'$ belong to $C_h$ and
$C_k$ respectively and have the same nonidentity involution
image, taking their involution lifts there gives $h=k$ by
$R$-conjugacy and $R\le N_h\cap N_k$.

## 3. Centralizing both quotient actions

Still assume (3) and $R_i=R_j=R$. Suppose that
$\langle\bar K_i,\bar K_j\rangle$ in $Y$ has a nonabelian
simple quotient larger than $M_i$. Then
$$
                 C_Y(\bar K_i)\cap C_Y(\bar K_j)
                 \quad\text{has odd order}.                 \tag{6}
$$

For an involution $\bar a$ in this intersection,
$\bar V_i,\bar V_j,\bar a$ commute. They generate an
elementary abelian group. Lift it in its preimage by a Sylow
subgroup containing $V_iV_j$, which is a 2-group by (3).
The resulting involution $a$ centralizes both fours and
normalizes both lifts by §2. It acts trivially on $M_i,M_j$.

Put $D_i=C_{K_i}(a)^{(\infty)}$. Its image in $Y$ is
$\bar K_i$ by parity and perfectness. Its image in
$X_a$ is a *single* component isomorphic to $M_i$. If
$a\in C_i$ this is immediate. Otherwise apply Universal
§§1–2 starting from each $s\in V_i^\#$. In case of a pair
the two components of $X_a$ moved by $s$ in the support are
intrinsic to the image of $D_i$, since they are precisely
the components not centralized by it. All three $s$ cannot
interchange this same pair. This proves the assertion, and
likewise for $D_j$.

The group $\langle D_i,D_j\rangle$ maps in $X_a$ to the
product of one or two components isomorphic to $M_i$,
with odd kernel. It cannot map onto a larger nonabelian
simple group. The odd kernel would map trivially by
solvability and at least one component would have to
surject by normality. This contradicts its image in $Y$,
giving (6).

All the comparisons concern subgroups and quotients of
the input table, their normalizers and conjugates. The
automorphism test can be stated over permutations of a
section. On a table of size $n$ these have at most $n^n$
entries in their full list. The generation and last-derived
chains used in (1)–(6) are bounded by $n$ strict steps.
