# Excluding the elementary pair

**Theorem.** Let \(G\) be a finite nonabelian simple group of odd order with all proper subgroups solvable. The following conditions are incompatible.

1. For distinct odd primes \(q<p\) there are maximal subgroups
\[
      S=P\rtimes(U\rtimes B),\qquad T=Q\rtimes(V\rtimes A)
\]
with \(P,Q\) elementary abelian of orders \(p^q,q^p\), respectively, \(A=C_P(B)\) of order \(p\), and \(B=C_Q(A)\) of order \(q\).
2. The groups \(U,V\) are nontrivial abelian of orders prime to \(p,q\), respectively. The action of \(B\) on \(U^\#=U\setminus\{1\}\) is free. The combined action of \(U\rtimes B\) on \(P\) is irreducible, with \(U\) acting nontrivially. The reciprocal assertions hold for \(V,A,Q\).
3. For every nontrivial elementary abelian subgroup \(D\), the normalizer \(N_G(D)\) is contained in an **allowed maximal**. This means a conjugate of \(S\) or \(T\), or a maximal subgroup of the form \(L=H\rtimes E\) with \(H,E\ne1\) and \(E\) acting freely on \(H^\#\). We call the last possibility split Frobenius.

These are precisely the entry conditions used in [the B1 ordered-pair argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/ordered-pair.md), after orienting by the primes. The same normalizer conclusion holds for any nonidentity prime-power subgroup \(R\), by taking \(D\) to be the characteristic subgroup of the center of \(R\) killed by its prime. This is nontrivial by the class equation. Exponents on groups indicate right conjugation.

## 1. Initial normalizers

We use the following elementary facts for a split Frobenius maximal \(L=H\rtimes E\) of odd order. The proof is included to specify the solvability restriction. Compare [the B1 noncovering proof, §§2–3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/odd-order.md).

* The orders of \(E,H\) are coprime since \(|E|\mid |H|-1\). For \(b\in E^\#\) its \(H\)-conjugates fill \(Hb\). Every element outside \(H\) therefore centralizes no nonidentity member of \(H\), and its centralizer lies in a conjugate complement. For the last assertion one can conjugate the element into \(E\), where projecting a centralizing product onto \(E\) shows that its \(H\)-part is fixed.
* The solvable kernel \(H\) is nilpotent. Take an element of prime order acting freely, with automorphism \(\sigma\). Freeness passes to invariant sections since \(x\mapsto x^{-1}\sigma(x)\) is bijective on each invariant subgroup. Choose a nontrivial characteristic elementary abelian \(s\)-subgroup \(D\) in the last nontrivial derived group of \(H\), using a prime divisor of that abelian group's order. By induction on order \(H/D\) has normal Sylow subgroups. The Sylow \(s\)-subgroup lifts to a normal Sylow subgroup. For \(r\ne s\) the Sylow \(r\)-subgroup \(R\) of \(H/D\) acts on \(D\), compatibly with \(\sigma\). Over a field splitting \(X^{|R|}-1\) simultaneously diagonalize its center. On the nontrivial weights \(\sigma\) has no fixed point by surjectivity of \(z^{-1}\sigma(z)\) on the center. Any such weight space would therefore give a nonzero fixed vector by summing the translates of a nonzero vector around a prime-length orbit of distinct spaces. The kernel of \(\sigma-1\) stays zero under scalar extension, a contradiction. Thus the center acts trivially, and repeating on the smaller quotient of \(R\) by its center proves triviality on all of \(R\). Its preimage is then \(D\) times a commuting Sylow \(r\)-subgroup, which is unique and normal in \(H\). This proves nilpotence.
* All abelian subgroups of \(E\) are cyclic. On the characteristic space \(D\) just used, every abelian subgroup has a simultaneous eigenvector over a splitting field. Its weight is faithful by freeness and field units form a cyclic group. Moreover an element of prime order \(l\) normalizing a cyclic \(r\)-subgroup, \(l\ne r\), centralizes it. Otherwise it would act nontrivially on the subgroup of order \(r\), since the restriction kernel has \(r\)-power order, and cycle all its nontrivial weights in orbits of length \(l\). There is no trivial weight. The same fixed-vector sum is impossible.
* Every Sylow subgroup of \(E\) is cyclic. Otherwise take a cyclic subgroup \(\langle a\rangle\) of maximal order \(r^j\) in a noncyclic Sylow \(r\)-subgroup. In its strictly larger normalizer choose \(x\) whose image modulo \(\langle a\rangle\) has order \(r\). Write \(xax^{-1}=a^t,\ x^r=a^{rb}\), using maximality of \(j\). Since \(t\equiv1\bmod r\) and \(r\) is odd, \(1+t+\cdots+t^{r-1}\equiv r\bmod r^2\). Thus one can choose \(i\) making \((a^ix)^r=1\). The element \(a^ix\) centralizes \(a^{r^{j-1}}\) and lies outside \(\langle a\rangle\), contradicting cyclicity of abelian subgroups.
* Every subgroup of prime order of \(E\) is normal in \(E\). Take a maximal normal cyclic subgroup \(Z\) of \(E\). Its centralizer equals \(Z\). Otherwise a minimal nontrivial normal subgroup of the solvable group \(E/Z\) inside \(C_E(Z)/Z\) is elementary abelian, and cyclic since the Sylow subgroups of any quotient of \(E\) are cyclic. Its preimage is abelian, being cyclic modulo a central subgroup, and hence cyclic, impossible. Any element of prime order centralizes every Sylow factor of \(Z\) by the two preceding facts. It belongs to \(Z\), proving the assertion.

The kernel of \(L\) is intrinsic. It is the product of the normal Sylow subgroups, since a nontrivial normal Sylow subgroup at a prime of \(E\) would centralize \(H\) by disjoint normality. Each Sylow subgroup of \(H\) has normalizer \(L\) in \(G\) by maximality and simplicity, and is Sylow in \(G\) by normalizer growth in a prime-power group.

Since \(q\nmid |U|\) and \(p\nmid |V|\) by freeness, \(P,Q\) are Sylow subgroups of \(S,T\) respectively. They have normalizers \(S,T\) in \(G\), again by maximality and simplicity, so are also Sylow in \(G\). The subgroups \(S,T\) are nonconjugate by their distinct \(p\)-parts. Neither is split Frobenius. For example the noncyclic \(P\) would have to lie in the kernel of \(S\), and \(B\) centralizing \(A\ne1\) would also lie there. By nilpotence \(B\) would centralize \(P\), impossible. Thus \(p,q\) do not divide the kernel order of **any** split Frobenius maximal, by Sylow conjugacy and the normalizer assertions. No such maximal contains \(P\) or \(Q\).

The only allowed maximal containing \(P\) is \(S\). A conjugate of \(T\) has insufficient \(p\)-part, and in a conjugate of \(S\) the Sylow \(p\)-subgroup is unique and determines its normalizer. The reciprocal conclusion holds for \(Q\). Put
\[
 C=C_U(P),\quad C'=C_V(Q),\quad F=P\times C,\quad K=Q\times C'.
\]
If a prime-order \(x\) lies in \(F\cap F^z\), then \(P,P^z\le C_G(x)\) by abelianness. An allowed maximal over \(N_G(\langle x\rangle)\) must equal \(S\), so \(P=P^z\) and \(z\in S\). This proves trivial intersections for \(F^\#\) outside \(S\) and for \(K^\#\) outside \(T\) by symmetry, including for \(P,Q\) themselves.

## 2. Numerical consequences and possible overgroups

Apply [Reduction.md, §1](Reduction.md), then [Characters.md](Characters.md), then [Reduction.md, §§2–4](Reduction.md). We now have the entire numerical list there, including
\(c'=1,\ K=Q,\ |V|=v=(q^p-1)/(q-1)\), with \(V\) acting by field scalars. Use \(c=|C|,\ u=|U/C|\). In particular for \(1\ne s\in A\) and \(y\in Q\),
\[
           s^y\ \text{cannot normalize }U
                 \text{ and act freely on }U^\#.                  \tag{27}
\]

No conjugate of \(T\) contains \(UB\). In such a conjugate \(B\) would lie in its normal \(q\)-subgroup, forcing \(U=[U,B]\) in the same subgroup. If \(U\le S^z\), its projection to \(S^z/P^z\) is exactly the image of \(U^z\), by orders and the quotient by \(P^zU^z\). Thus \(U\) is conjugate inside \(P^zU^z\) to \(U^z\). Indeed a complement acts on \(P^z\) by affine transformations and has a fixed point by averaging the orbit of zero since \(p\nmid |U|\). Conjugate that point to zero. Consequently, if \(R\) is characteristic in \(U\), \(C_P(R)=1\), and \(N_G(R)\le S^z\), then \(N_G(R)=UB\). The normalizer contains \(UB\) and intersects \(P^z\) trivially, since any normalizing translation centralizes \(R\) and the transported fixed space is zero. Compare orders in the quotient. Both arguments work with the roles reversed.

If \(UB\le L=H\rtimes E\) is split Frobenius, then \(U\le H\). In the quotient the image of \(U\) is cyclic by §1 and the image of \(B\) has order \(q\). It centralizes the image of \(U\) by the prime-order assertion in §1, forcing that image trivial since \(U=[U,B]\). Choose the complement so that \(B\le E\), using a generator of \(B\) and the first fact of §1. Then \(E\le N_G(B)\) by normality of the prime-order subgroup. By trivial intersections for \(Q\), \(N_G(B)\le T\). Since only prime-field scalars can preserve the line \(B\) and \(V\) has trivial intersection with them, \(N_G(B)=QA\). The cyclic Sylow subgroups of \(E\) give \(E\cap Q=B\). Thus
\[
                       E=B\quad\text{or}\quad E=B\times A^y
                               \quad(y\in Q).                       \tag{28}
\]
Here an order-\(p\) subgroup of \(QA\) is a \(Q\)-conjugate of \(A\) and centralizes \(B\). If \(U\) is characteristic in \(H\), the second option contradicts (27) by freeness. In the reciprocal scalar case with \(c=1\), the same argument for \(VA\) gives \(V\le H\) and \(E=A\) or \(A\times B^z\) with \(z\in P\).

## 3. Removing the exceptional kernel and split diagonal action

If \(PU\) has trivial intersections outside \(S\), the second construction in [Support.md, §1](Support.md) with \(H=U/C,\ e=q\) contradicts Claim S there. Its hypotheses hold since \(H\) is abelian of order \(u\) and \(K=Q\). We now force these trivial intersections in two cases.

**Exceptional kernel.** Here \(p=5,\ q=3,\ c=7,\ u=31\). Take the characteristic subgroup \(D_0\) of \(U\) of order 31, so \(C_P(D_0)=1\). An allowed maximal containing \(N_G(D_0)\) contains \(UB\). If split Frobenius it puts \(U\) in its kernel by §2. But \(C\) of order 7 is normal in \(S\) and is Sylow there, hence Sylow in \(G\) with normalizer \(S\). In the kernel it would have the split Frobenius maximal as normalizer. Therefore §2 gives \(N_G(D_0)=UB\). Any element of order 5 or 7 in \(PU\) belongs to \(F\) by the quotient of order 31, and all order-31 subgroups of \(PU\) are conjugate there. In an intersection with \((PU)^z\) an element of the first two orders gives \(z\in S\) by trivial intersections for \(F\). In the last case adjust on both sides by members of \(PU\) to normalize \(D_0\), again giving \(z\in S\).

**Split diagonal action.** Here \(q=3,\ p\equiv11\bmod12,\ a=(p-1)/2\). For \(r\mid a\) prime, take \(R\) the Sylow \(r\)-subgroup of \(U\), the product of two cyclic groups of order the \(r\)-part of \(a\). In its elementary plane of elements killed by \(r\) there are exactly three lines with nonzero fixed vectors in \(P\), namely the kernels of the three diagonal entries. They are distinct as two entries 1 force the third to equal 1. Call these lines singular. We have \(C_P(R)=1\).

For a singular line \(D_0\) the only allowed maximal containing \(C_G(D_0)\) is \(S\). Such a maximal exists by the normalizer test. It contains \(U\) and a nontrivial subgroup of \(P\). A conjugate of \(T\) is excluded as all primes dividing \(v\) exceed \(2p\) and \(r<p,\ r\ne q\). In a split Frobenius maximal the noncyclic abelian \(R\) would belong to the kernel, since the centralizer of an element outside it lies in a conjugate complement and abelian subgroups there are cyclic. Then the nonidentity \(p\)-elements centralizing \(D_0\) would also be in the kernel, impossible. Finally a conjugate of \(S\) containing a nonidentity element of \(P\) equals \(S\) by trivial intersections for \(P\). Thus any conjugator taking a singular line to another singular line normalizes \(S\), hence belongs to \(S\).

We claim \(N_G(R)=UB\). It suffices by §2 to exclude a split Frobenius maximal \(L=H\rtimes E\) over \(N_G(R)\). In that case \(U\le H\). Let \(R_*\) be the Sylow \(r\)-subgroup of \(H\). If \(R<R_*\), choose \(z\in N_{R_*}(R)\setminus R\). Then \(z\notin S\) since \(R_*\cap S=R\) by the Sylow order in \(S\). On the \(r+1\) lines of the plane the \(r\)-element \(z\) acts trivially or has one orbit of size \(r\) and one fixed line. Some \(z^i,\ 1\le i<r\), carries a singular line to a singular line. Indeed either a singular line is fixed or two of them lie on the large orbit. Hence \(z^i\in S\), forcing \(z\in S\), a contradiction. Thus \(R_*=R\). All other Sylow factors of \(H\) centralize the singular lines, so lie in \(S\). Hence \(H\le S\), and \(H=U\) by the \(p',q'\) orders. In (28) the first case gives \(L=UB<S\), impossible by maximality, and the other contradicts (27). This proves the claim, including that \(R\) is Sylow in \(G\) by normalizer growth.

For any \(x\in R\) of order \(r\), an allowed maximal over \(N_G(\langle x\rangle)\) contains \(U\). As above no conjugate of \(T\) can occur. In a split Frobenius maximal, \(R\) would belong to its kernel and be Sylow there, impossible by \(N_G(R)=UB<S\). In \(S^z\), the conjugacy assertion in §2 gives \(U^{z w}=U\) for some \(w\in S^z\). Since \(N_G(U)\le N_G(R)\le S\), this forces \(S^z=S^{z w}=S\). Thus \(C_G(x)\le S\). If \(x^b\in R\), adjust \(b\) on the right by a member of \(C_G(x^b)\) to take \(R^b\) to \(R\), using Sylow conjugacy there. Both the adjustment and the resulting element of \(N_G(R)\) lie in \(S\), so \(b\in S\). This works for each \(r\mid a\). Every prime-order element of \(PU\) lies in \(P\) or is conjugate by \(PU\) into such an \(R\). Applying the same adjustments as in the exceptional case proves the required trivial intersections.

## 4. Obtaining the two supports

Now \(U,V\) are cyclic scalar groups with \(C=C'=1\). We first check the first construction of [Support.md](Support.md) for every split Frobenius maximal \(L=H\rtimes E\). Fix \(r\mid |H|\). If two distinct Sylow \(r\)-subgroups of \(G\) have nontrivial intersection, choose a pair \(R_1,R_2\) maximizing its order and put \(D_0=R_1\cap R_2\). An allowed maximal \(M\) over \(N_G(D_0)\) contains both \(N_{R_i}(D_0)>D_0\). If \(M\) is split Frobenius with \(r\) in its kernel then its unique Sylow \(r\)-subgroup is Sylow in \(G\) and meets each \(R_i\) in more than \(D_0\), impossible by maximality of the intersection. In all remaining cases the Sylow \(r\)-subgroups of \(M\) are cyclic. This uses \(r\ne p,q\) and the scalar actions for \(S,T\). Thus \(D_0\) is characteristic in the cyclic group \(N_{R_1}(D_0)\), making this group self-normalizing in \(R_1\), hence equal to \(R_1\). Now \(N_G(R_1)\le N_G(D_0)\le M\). But \(N_G(R_1)\) is conjugate to \(L\), a maximal with \(r\) in its kernel. This contradicts the choice of case.

Consequently \(H^\#\) has trivial intersections outside \(L\), since a common prime-order element would identify the unique Sylow factors at its prime in both kernels, hence their normalizers by §1. Maximals are self-normalizing by simplicity. The support misses \(\mathcal F,\mathcal K,\mathcal W\) by \(p,q\nmid |H|\).

For each prime \(r\mid u\) let \(D_r\) be the subgroup of order \(r\) in the cyclic \(U\). If every \(N_G(D_r)\le S\) then \(PU\) has trivial intersections outside \(S\), using Sylow conjugacy in \(PU\) for these subgroups and the trivial intersections of \(P\). This was excluded at the start of §3. Thus for some \(r\) an allowed maximal over \(N_G(D_r)\) is split Frobenius by §2, since \(C_P(D_r)=1\). By (28) it has kernel \(H\) containing \(U\), with complement \(B\) or \(B\times A^y\). The first option contradicts Claim S by the first construction in [Support.md](Support.md), using that \(B\) normalizes the cyclic \(U\) of order \(u\). Hence
\[
               U\le H,\qquad E=B\times A^y,\quad y\in Q.
\]
By (27) \(U\) is not characteristic in \(H\). In particular \(H\) is noncyclic.

On the other side, if every normalizer of a subgroup of prime order in \(V\) lies in \(T\), the group \(QV\) has trivial intersections outside \(T\). Its quotient construction with \(e=p,\ h=v\) violates Claim T in [Support.md](Support.md). Otherwise the reciprocal version of §2 produces a split Frobenius maximal with kernel \(H_1\) containing \(V\) and complement \(A\) or \(A\times B^z,\ z\in P\). Claim T excludes the first case. If \(H_1>V\), then \(|H_1|,v\) are both \(1\bmod 2p\) by freeness of \(A\), giving \(|H_1|/v\ge 2p+1\). Claim T excludes this as well. In each application \(A\) normalizes the cyclic \(V\). Thus
\[
                       H_1=V,\qquad E_1=A\times B^z,\quad z\in P .
\]

## 5. The last count

The kernels \(H,H_1\) have coprime orders. A common prime would make their maximals conjugate by Sylow conjugacy in \(G\) and §1, then identify their kernels up to conjugacy, impossible since exactly one is cyclic. Their supports are therefore disjoint. Put \(e=pq\).

At \(p=5,\ q=3\), \(V\) is cyclic of order \(121\). Its characteristic subgroup of order 11 would admit a free action of a group of order 3 on ten nonidentity elements, impossible. Hence \(p\ge7\) and \(v>e^2\) by (8).

Suppose \(A_H=|H/H'|\le e^2\). Apply the first part of [the cyclic subgroup lemma](Support.md) in §3 to the cyclic \(U\) and \(B\). Here we use the version for **any** \(u>1\). The group \(H\) is noncyclic, so \(u\) is prime, \(H\) is a group of \(u\)-power order, and \(A_H\ge u^2\). For \(q\ge5\) we have \(u\ge m/q>pq=e\), since \(m>p^{q-1}\) and \(p^{q-2}>q^2\). For \(q=3,\ p\ge11\), \(u\ge(p^2+p+1)/3>3p\). At \(p=7,\ q=3\), \(u=19,\ e=21\), so \(A_H\) is a power of 19 in \([19^2,21^2]\), necessarily \(19^2\). But \(21\nmid 19^2-1\), contradicting freeness on the abelianization. This proves \(A_H>e^2\).

The disjoint supports of the two kernels now violate Claim C of [Support.md, §7](Support.md), since both abelianizations have order greater than \(e^2\). This completes the exclusion. \(\square\)

## 6. Arithmetic scope

All maximals, normalizers, complements, conjugators and intersections can be chosen by finite searches on group tables. At size \(g\) use at most \(2^g\) masks, \(g^g\) candidate maps on a subgroup, and \(g\) strict inclusions in any chain. Simultaneous diagonalization in §1 needs only a splitting field of \(X^{|R|}-1\) or \(X^{|E|}-1\) in coprime characteristic, followed by bounded row reduction, as in [the fields and modules notes](../fields-modules/README.md). The kernel induction can range over the sections of the given group with their automorphism tables, ordered by size, and decreases at the quotient by \(D\). Its inner induction decreases by the nontrivial center of \(R\). The singular-line calculation uses \(r+1\) lines and at most \(r\) powers. The other arithmetic bounds and trace conditions are given where each character and field argument is proved. These inductions use checked finite lists, without induction on the general odd-order theorem.
