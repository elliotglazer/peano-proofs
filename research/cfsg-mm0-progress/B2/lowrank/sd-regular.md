# Determining the degree and removing an inverted factor

Use [sd-layer.md](sd-layer.md) through (7) for $q\ge5$. Let $a=|C_O(y)|$, $e=|O|/a$ and $r=[G:H]$ as before. In this note assume
$$
                 a>1,\qquad (e,r)=1,\qquad O\text{ solvable}.
\tag{9}
$$
The solvability assumption here is supplied by B1, or by [B4 §1](../../B4/CatalogueParity.md) under the proper-section hypothesis of the combined induction. The preceding normal-layer and smaller SD hypotheses remain in force.

We prove
$$
     X=h^3,\quad e=1,\quad O=C_a\le Z(H),\quad
     H\cong O\times Y,\qquad r=h^2(h^2+h+1).
\tag{10}
$$
No decomposition of $O$ into an abelian inverted part and a fixed complement is assumed. The only use of solvability in this note is to choose a minimal elementary abelian normal section in §2.

## 1. An ordinary degree fact

If $V$ is abelian normal in a finite group $M$, an irreducible degree $n$ of $M$ divides $[M:V]$. We include the proof for the arithmetic use below. Take a linear weight of $V$ and let $W$ be its stabilizer. Its isotypic space is irreducible under $W$ by transitivity of the translates, with character $\psi$ of degree $b=n/[M:W]$. On this space $V$ acts by scalars.

For a conjugacy class of $W/V$ represented by $xV$, the value $|\psi(x)|^2$ is constant on the full preimage. If $\psi(x)\ne0$, conjugating by any lift of a centralizer element of $xV$ preserves the representing matrix of $x$. Indeed the conjugation only multiplies it by a scalar, which trace forces to be one. Thus the sum of one conjugated matrix per member of the class commutes with $W$ and is scalar. Its scalar $|\mathrm{cl}(xV)|\psi(x)/b$ is an algebraic integer, as an eigenvalue of the sum of the corresponding group elements in the regular representation. Multiplying by $\overline{\psi(x)}$ and summing over the quotient classes gives $[W:V]/b$ by ordinary orthogonality. This rational algebraic integer is an integer, as required.

## 2. A linear character survives from the fixed subgroup

Put $A=C_O(y)$. We show $A\not\le O'$. Suppose to the contrary that $A\le O'$. Choose a maximal $y$-invariant normal subgroup $U$ of $O$ for which the image of $A$ in $M=O/U$ remains nontrivial. Let $\bar A$ denote that image. It equals $C_M(y)$ since a fixed coset has an odd number of members and so a fixed representative. Every nonidentity $y$-invariant normal subgroup of $M$ contains $\bar A$.

Take a minimal nontrivial such normal subgroup $V$. It is elementary abelian of some odd prime order exponent $\ell$ by solvability and characteristicity of the derived, primary and power subgroups. In particular $\bar A\le V$ is cyclic of order $\ell$. The action of $y$ is fixed-point-free on $M/V$ by the same coset lifting argument. Thus it is inversion there and $M/V$ is abelian. Indeed the map $g\mapsto g^{-1}g^y$ is injective when the fixed points are trivial, hence onto, and its values are inverted. Therefore $M'\le V$ and $M'$ contains $\bar A$, so $M'=V$ by minimality.

Choose a nonprincipal character of $\bar A$ and pull it back to $\alpha$ on $A$. The corresponding invariant character of [sd-six.md §1](sd-six.md) is inflated from $M$, since the extension for $M$ inflates to one with the required values on $yA$. Thus $n_\alpha$ is an irreducible degree of $M$. We have
$$
                       \nu_\ell(n_\alpha)<\nu_\ell(e).
\tag{11}
$$
Here $\nu_\ell$ denotes the prime exponent. If $|V|\ge\ell^2$, §1 gives $\nu_\ell(n_\alpha)\le \nu_\ell(|M|)-2$ and $|M|/\ell=[M:\bar A]$ divides $e$. If $|V|=\ell$ then $V=\bar A$ is fixed pointwise by $y$. Conjugation on $V$ factors through the inverted group $M/V$, and $y$ also preserves this action. The image is therefore of exponent at most two and odd, hence trivial. Consequently $M'=V$ is central. This makes $M$ nilpotent of class two. Its Sylow subgroups at primes other than $\ell$ are abelian, while its Sylow $\ell$-subgroup $P$ is nonabelian. In this direct product an irreducible degree is a degree of $P$, since the other factors are central. The bound $n_\alpha^2\le |P|/\ell$ follows by taking the contribution of $V$ in row orthogonality. Since $|P|>\ell$, (11) follows again.

But $\ell\mid a$ and $a\mid(q-\delta)/2$, so $\ell\nmid h(h+1)$. By (11) it divides $e$, so by (9) it does not divide $r$. The degree in [sd-six.md (8)](sd-six.md) would have negative $\ell$-valuation. This contradiction proves $A\not\le O'$.

On the abelian quotient $O/O'$ the $y$-fixed subgroup is the image of $A$ and is nontrivial. It is a direct factor, the complementary factor being inverted by $y$. This follows by separating any element into the square roots of its product and quotient with its $y$-image, using odd order. A nontrivial linear character of the fixed factor extends trivially across the other factor and across $y$. Thus for some nonprincipal $\alpha$ on $A$ we have $n_\alpha=1$.

## 3. The prime exponent forces the regular parameter

For this $\alpha$, (8) of [sd-six.md](sd-six.md) gives
$$
                        \nu_p(r/e^2)\ge 2 f
$$
since $h=\delta p^f$ and $p\nmid h+1$. Substituting [sd-columns.md (1)](sd-columns.md) yields
$$
              \nu_p(X)+\nu_p(X-1)-2\nu_p(X-h)\ge f .
\tag{12}
$$
If $p\nmid X$, this means $X\equiv1\bmod q$. If $p\mid X$ then $\nu_p(X)\le f$ is impossible by (12), and otherwise $\nu_p(X-h)=f$ so $q^3\mid X$.

Recall that $q^2-X$ divides $q^2(q^2-1)$ by [sd-columns.md (4)](sd-columns.md). Suppose first that $X\equiv1\bmod q$. Then $d=q^2-X$ divides $q^2-1$ and is $-1\bmod q$. If $d>0$ it is at least $q-1$ and the complementary positive divisor is $1\bmod q$ and at most $q+1$. Thus $X=1$ or $q^2-q+1$. If $d<0$ then $-d=1$ gives even $X$ and otherwise $-d\ge q+1$, so the complementary divisor must be $q-1$ by its residue and size. This gives $X=q^2+q+1$. Of the two nontrivial odd possibilities, the requirement $X\equiv h\bmod4$ selects $X=q^2-h+1$. But $X-h=(h-1)^2$ has 2-part four, contradicting [sd-columns.md (5)](sd-columns.md) since $2m\ge8$.

It follows that $X=q^3 b$ for a nonzero integer $b$. Now $1-qb$ divides $q^2-1$. For $b>0$ the complementary positive divisor to $qb-1$ is $1\bmod q$ and at most $q+1$, giving $b=q$ or $1$. The first gives $X=q^4\equiv1\bmod4$, impossible. For $b<0$ the complementary divisor to $1-qb$ is $-1\bmod q$ and at most $q-1$, so $b=-1$. Finally $X\equiv h\bmod4$ gives $X=h^3$.

Substitution gives $r=e^2 h^2(h^2+h+1)$. By (9), $e=1$. Hence $O=A$ is cyclic, centralized by $y$ and $D_z$ and so central in $H$. The possible nontrivial kernel in [sd-layer.md (1)](sd-layer.md) is excluded since $y$ would invert it. Thus $D_z\langle y\rangle$ maps isomorphically onto $Y$ with central complement $O$, proving (10).

## 4. One sufficient condition for coprimeness

The following weaker local condition than confinement of all normalizers suffices for $(e,r)=1$. For each prime $\ell\mid e$ and Sylow $\ell$-subgroup $P$ of $H$, suppose some nonidentity $b\in O\cap Z(P)$ has
$$
                             C_G(b)\le H .
\tag{13}
$$
There are nonidentity candidates since $P\cap O$ is a nontrivial normal subgroup of $P$. If $g\in N_G(P)$ then $b,b^g$ commute. Hence $b^g\in H$ and $b\in H^g$ by (13) and its conjugate. Consequently $z,z^g$ commute since $z^g\in C_G(b)\le H$. If distinct, they give a four-group $E'$ centralized by $P$, as $P$ lies in both $H,H^g$. Yet $[H:C_G(E')]=e h(h+1)$ by the size of the noncentral involution class in [sd-columns.md §2](sd-columns.md), divisible by $\ell$. This is impossible for a Sylow subgroup $P$ of $H$. Thus $N_G(P)\le H$ and $P$ is already Sylow in $G$ by the normalizer condition in a larger $\ell$-group. This proves the assertion.

The remaining hypotheses in this route are (C), the presence of a nontrivial fixed subgroup $A$ and the coprimeness in (9) or a sufficient condition such as (13). The degree comparison and prime exponents use only the bounded character lists and integer operations of the preceding notes. In §2 the quotient is obtained by masks in $O$ and the ordinary extensions are found by checking restrictions on those finite lists.
