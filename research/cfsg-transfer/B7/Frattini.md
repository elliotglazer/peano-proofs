# An obstruction from the Frattini subgroup in arbitrary class

Use [ClauseB.md](ClauseB.md) under the B7 uniqueness hypotheses. Write $Q=O_2(M)$, $A=\Omega_1(Z(Q))$ and $F=\Phi(Q)=Q^2[Q,Q]$. The elementary plane $U$ acts on $Q$ by conjugation and $P_0$ centralizes $U$ while acting fixed-point-freely on $Q$. This note proves
$$
            [U,A]\ne1\quad\Longrightarrow\quad [U,F]\ne1 .             \tag{1}
$$
In particular the active center case also has a large action strictly below the Frattini quotient. No bound on the nilpotence class is assumed.

## 1. Structure when $U$ fixes $F$

Suppose $[U,F]=1$. Set
$$
                          X=[Q,U],\qquad C=C_Q(U).
$$
The group $X$ is normal in $M$. In fact the difference generators give normality in $Q$ by the product formula for commutators. The complement $B$ of [ClauseB.md, §2](ClauseB.md) normalizes $U$ and $Q$, giving invariance in $M=QB$. Each coset of $X$ in $Q$ is $U$-invariant and has a fixed representative by orbit counting. Thus $Q=C X$ and $X=[X,U]$ by writing a member of $Q$ with its $C$-factor first.

Since $U$ centralizes $F$, elements $x,x^u$ for $x\in Q$ and $u\in U$ have the same action on $F$. Consequently $X$ centralizes $F$. For each $c\in C$ the map $x\mapsto[c,x]$ on $X$ is a homomorphism with values in $X\cap F$, since $X$ centralizes this subgroup. It is unchanged by $U$ and therefore kills $[X,U]=X$. We have proved
$$
                 Q=XC,\qquad [X,C]=1,\qquad [F,X]=1 .                   \tag{2}
$$
On $X/X'$ the fixed subgroup of $U$ is trivial. Indeed averaging over $U$ on this abelian 2-group kills the differences which generate the quotient and fixes every invariant. As $X\cap F$ is fixed by $U$ we get
$$
         X\cap C=X\cap F=X',\qquad X'\le A\cap F=:A_f .
$$
For the last inclusion $X'$ is central in $X$ by (2) and commutes with $C$. Its commutator generators have square one since squares in $X$ belong to $F$. In particular $X$ has class at most two even though $C$ need not have small class. Also
$$
                         C_Q(X)=Z(X)C\le A C.                          \tag{3}
$$
Indeed $Z(X)\le Z(Q)$. In the abelian group $Z(X)$ the summand of differences with $U$ has exponent at most two since $U$ fixes all squares. Averaging over $U$ gives the direct sum of that summand and the fixed subgroup, giving (3).

The subgroup $F$ is nontrivial by [Abelian.md](Abelian.md). It is normal in $Q$, so $F\cap Z(Q)$ is nontrivial by the fixed elements of conjugation on $F$. Hence $A_f\ne1$. For all $1\ne f\in C$ the centralizer $C_G(f)$ lies in $M$. For an involution this follows directly from uniqueness since the centralizer contains $U$. For higher order use its characteristic involution. In particular distinct conjugate 2-locals $M,M^g$ have
$$
                  F\cap F^g=1,\qquad Q\cap Q^g
                              \text{ elementary abelian}.             \tag{4}
$$
For a common nonidentity element of the two Frattini subgroups its centralizer would be contained in the intersection and contain $U$, contrary to the prime-line test of [ClauseB.md, §4](ClauseB.md). The second assertion follows by squaring.

## 2. A commuting pair would force a small action on $X$

Now also suppose $[U,A]\ne1$. Use the conclusions of [CenterAction.md, §§1–2](CenterAction.md) for arbitrary class. For any $D=A^g\ne A$ commuting with $A$ we have $D\le Q$ and $A\le Q_D=Q^g$, with $M_D=M^g$. Moreover
$$
                                D\cap C=1.
$$
In fact a nonidentity element there would give $Q_D\le M$ by the centralizer assertion above, impossible by [CenterAction.md, §1](CenterAction.md). This applies in particular to $D\cap F$. The same facts hold in the opposite direction.

Such a pair exists. Otherwise all distinct conjugates of $A$ would intersect trivially by [CenterAction.md, (6)](CenterAction.md). This gives $C_G(a)\le M$ for $1\ne a\in A$ by conjugating $A$ with the centralizer. Then the strong 2-embedding argument of [Spread.md, §5](Spread.md) applies, using $k=\dim A>4$ and the absence of commuting pairs. It does not use class two in that last step.

Choose a commuting pair with $I=A\cap D$ of largest order, allowing $I=1$. Write $r=\dim A-\dim I$. The subgroup $D$ cannot centralize $X$. Otherwise by (3) it would embed into $AC/C$ since $D\cap C=1$. But $A\cap C\ge A_f\ne1$ and $|D|=|A|$. Thus some $x\in X$ has $[D,x]\ne1$. All commutators with $x$ on $D$ are in $X'\le A_f$ by (2). The map $D\to A_f$ taking commutators with $x$ is linear and its kernel contains $I$. Since $D\cap A_f=1$, it sends $D$ onto a nonzero subgroup exactly when $D^x\ne D$. In that case the kernel is $D\cap D^x$ up to reversing $x$, so it has dimension at most $\dim I$ by (6) of CenterAction.md and the maximal choice. Consequently
$$
                r\le\dim A_f,\qquad I\cap A_f=1,\qquad
                A=I\oplus A_f,\qquad r=\dim A_f.                       \tag{5}
$$
The equalities follow from $\dim A=\dim I+r$. The same argument gives $D=I\oplus (A_f)^g$. In particular $I\ne1$ since $U$ acts on $A$ and fixes $A_f$.

The kernel of $M$ acting on $A/A_f$ is exactly $Q$. To check this, the action of $U$ on the quotient is nontrivial, since its action on $A_f$ is trivial and an odd-order automorphism trivial on both sections would be trivial on $A$. The quotient has fixed-point-free $P_0$-action and indeed fixed-point-free action of every nonidentity element of $V=C_G(L)$, by fixed-coset lifting. Here $V$ has odd order by ClauseB.md. The kernel argument of [CenterAction.md, §1](CenterAction.md) therefore applies without change. It follows from (5) that
$$
                       C_M(I)=Q,\qquad C_{M_D}(I)=Q_D .                \tag{6}
$$

## 3. Opposite shears give an elementary subgroup of index two

Put $X_D=X^g$, independent of the chosen $g$ since $X\lhd M$. The group $H=\langle X,X_D\rangle$ centralizes $I$ pointwise, normalizes $AD$ and acts on
$$
                          (AD)/I=\bar A\oplus\bar D .
$$
The images $J_1,J_2$ of $X,X_D$ are nontrivial groups of upper and lower shears. Each nonidentity shear has an invertible map by (5) and the same maximality argument for every parameter. The stabilizer of $\bar D$ in the induced group $J$ lifts to $H\cap M_D$ and therefore acts trivially on $\bar D$ and has 2-power order by (6).

For nonidentity $x\in J_1$, $y\in J_2$, their product has odd order. Otherwise the involution in its cyclic subgroup commutes with both, hence preserves their fixed spaces $\bar A,\bar D$. It fixes $\bar D$ pointwise and commutes with $x-1$, mapping $\bar D$ onto $\bar A$, so it is trivial. Thus $x$ and $y$ are conjugate by the dihedral calculation, and the conjugator carries $\bar A$ to $\bar D$. It lifts to an element sending $A$ to $D$ and hence $X$ to $X_D$. All nonidentity members of $J_2$ are now conjugate within the stabilizer of $\bar D$, a 2-group normalizing $J_2$. Their number is odd, hence one. Thus both shear groups have order two.

The kernel of $X$ projecting to $J_1$ is $C_X(D)=X\cap Q_D$. In fact any invisible shear has image in $I\cap A_f=1$, and $C_G(D)=Q_D$ by [CenterAction.md, (1)](CenterAction.md). Consequently $X$ has an elementary abelian subgroup of index two by (4).

This is impossible for a nonabelian $X$ with the fixed-point-free action of $P_0$ of order at least five. If that abelian subgroup is unique among abelian subgroups of index two, its quotient is a fixed group of order two and a nonzero coset has a fixed representative. If two distinct abelian subgroups of index two exist, their intersection centralizes both and hence all of $X$. The quotient by the center then has order at most four. It is elementary abelian of order four for a nonabelian $X$, and $P_0$ acts trivially there, giving the same fixed-coset contradiction. Finally $X$ is indeed nonabelian since $[D,X]\ne1$ and $D\le Q=XC$ with $[X,C]=1$. This proves (1).

## 4. Quantitative consequence

For any abelian elementary section of $Q$ invariant under $B$, a nontrivial $U$-action forces dimension at least $(p^2-1)\operatorname{ord}_{p^a}(2)/2$, where $p^a=|P\cap V|$. Indeed every section still has fixed-point-free $P_0$-action by fixed-coset lifting, so the character count of [ClauseB.md, §3](ClauseB.md) applies. In particular this holds for $Q/\Phi(Q)$ and, under the active center assumption, for $F/\Phi(F)$. The latter action is nontrivial by (1) and generation modulo the Frattini subgroup.

Thus in the active center case
$$
             v_2([G:N_G(P)])\ge \log_2|Q|
                       \ge (p^2-1)\operatorname{ord}_{p^a}(2).
$$
The first inequality uses $Q\cap N_G(P)=1$ as in ClauseB.md. All choices above concern finite subgroups of the input table and their linear actions. Averaging requires only inverses of odd integers modulo powers of two, and the two shear groups are finite images of subgroups of the original table. This is the same $I\Sigma_1$ paper interpretation as in the preceding notes.
