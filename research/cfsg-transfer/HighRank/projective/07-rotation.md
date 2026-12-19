# Rotation on the odd torus

## 1. A small centralizer

Keep \(q>5,\ F,P,W,R,u,\mu\) as in [05](05-moving.md). First suppose that \(w\) is an element of \(W\) of prime order \(\ell\) with
\[
          [w,\mu]=1,\qquad C_R(w)=1.                            \tag{1}
\]
Put \(X=C_G(w)\). For each \(i\in F^\#\),
\[
                   C_X(i)=FW,\qquad F\in{\rm Syl}_2(X).
\]
To see the first assertion compute in \(H_i\). The inner centralizer is the cyclic torus of order \(2d\). Any element centralizing \(w\) normalizes this torus. Representatives of field labels can be taken in \(R\), normalizing \(W\). The remaining inner normalizer acts on \(W\) by identity or inversion. No element of the odd group \(R\) inverts \(w\), so (1) forces the trivial field label. This proves the assertion. A larger Sylow two-subgroup through \(F\) would be abelian and centralize \(i\), which is impossible.

The full odd core and the quotient of \(X\) satisfy
\[
             O_{2'}(X)=W,\qquad X/W\simeq A_4\ \text{or }A_5.
                                                               \tag{2}
\]
Indeed write \(Z=O_{2'}(X)\). The three fixed subgroups in \(Z\) under \(F^\#\) lie in \(W\), so \(Z\le W\) by Part I, c02:hyperplanes. The quotient \(X/Z\) has a Sylow four with the three involutions permuted transitively by \(\mu\). Its centralizer of each such involution is the image of \(FW\), by odd kernel lifting. If the four is normal then its abelian centralizer is normal, and the odd part \(W/Z\) must vanish. The normalizer action of order three now gives \(A_4\). Otherwise a minimal normal subgroup is nonabelian simple, contains the four and has abelian involution centralizers. Here we use the same minimal normal argument as in [06 §2](06-subfield.md). By Part III, r05:overgroup, this simple group is \(A_5\), since the inverted odd factor in its involution centralizer is trivial. Its centralizer in \(X/Z\) is normal of odd order and therefore trivial. No odd outer extension is possible by \({\rm Out}(A_5)\) of order two, also immediate from III, r08:automorphisms at five. The order-four centralizer in \(A_5\) then forces \(Z=W\), proving (2).

Any element normalizing \(\langle w\rangle\) normalizes \(X\). By (2) it normalizes \(W\). Also
\[
          N_G(\langle w\rangle)=X N_G(F)=X\langle u,\mu,R\rangle.
                                                               \tag{3}
\]
Indeed \(N_G(F)=W P R\langle\mu\rangle\) by the odd action on \(F\), the three-cycle, and 01 §4. It normalizes the characteristic subgroup \(\langle w\rangle\) of \(W\). Adjustment by \(X\) to normalize its Sylow four proves equality. The image of (3) on \(\langle w\rangle\) has order \(2g\), by inversion under \(u\) and the faithful odd action of \(R\).

## 2. Three cannot divide \(d\) when \(g=1\)

Assume \(g=1\) and suppose \(3\mid d\). Take \(T\in{\rm Syl}_3(W)\), \(x\) a generator of its order-three subgroup. The element \(\mu\) centralizes \(x\) as it acts with order dividing three. By (2)–(3) at \(x\),
\[
    S=T\langle\mu\rangle\in{\rm Syl}_3(C_G(x)),\qquad
    E=\langle x,\mu\rangle\cong C_3^2.
\]
In particular \(|C_G(x)|_3=3|T|\). Also \(x\) and \(\mu\) are conjugate in \(G\). Each belongs to a local projective subgroup, and all such groups are conjugate. There is just one class of elements of order three there since \(3\ne p\) and the cyclic torus containing one has an inverting involution.

We have \(E=\Omega_1(S)\). If \(T\) has order \(3^c\) with \(c>1\), the action exponent of \(\mu\) on \(T\) is congruent to \(1\) modulo \(3^{c-1}\). This follows by cubing a unit of order dividing three after reducing modulo three. The sum of its first three powers starting at one is \(3\bmod 3^c\). Thus cubing any \(v\mu^j\) with \(v\in T\) gives \(v^3\). The claim at \(c=1\) is immediate.

If \(S\) is nonabelian, it induces a nontrivial group of transvections on \(E\) fixing \(\langle x\rangle\), by commuting the generator of \(T\) with \(\mu\). Choose a Sylow three-subgroup \(S'\) of \(C_G(\mu)\) through \(E\). By conjugacy it has the same structure, \(\Omega_1(S')=E\), and its nontrivial transvections fix \(\langle\mu\rangle\). The elementary matrix calculation of [03 §3](03-short.md) gives order four in a section, impossible.

If \(S\) is abelian and \(|T|>3\), the order-three subgroup of the nontrivial characteristic cyclic subgroup \(S^3\) is \(\langle x\rangle\). Thus \(N_G(S)\) lies in \(N_G(\langle x\rangle)\) and has Sylow three-subgroup \(S\) by (3). Normalizer growth gives that \(S\) is Sylow in \(G\). Fusion inside the abelian Sylow subgroup is then controlled by \(N_G(S)\), contradicting \(x\sim\mu\).

It remains that \(S=E\). If \(E\) were not Sylow in \(G\), normalizer growth and \(|C_G(x)|_3=9\) would give a nonidentity transvection in the image of \(N_G(E)\) on \(E\). All such transvections must have the same fixed line. Otherwise choose a basis on two different fixed lines and use the same order-four calculation. The common line is invariant under \(u\), which centralizes \(\mu\) and inverts \(x\). Thus it is \(\langle x\rangle\) or \(\langle\mu\rangle\). An element above a nontrivial transvection centralizes its fixed line pointwise. Its nontrivial three-part in the image, together with \(E\) in the kernel, would force at least 27 to divide the order of the corresponding centralizer, a contradiction. Therefore \(E\) is Sylow in \(G\). The image of \(N_G(E)\) in \({\rm GL}_2(3)\) is a group of order prime to three dividing 48, hence a two-group. Its exponent is at most two. It centralizes the action of \(u\), so preserves the two eigenlines separately. Again fusion is impossible. This proves
\[
                             3\nmid d\qquad(g=1).                \tag{4}
\]

For comparison see [Enguehard, Ch. 2 (5)–(6)](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=21). The transvection argument handles the potential nonabelian metacyclic case here.

## 3. An odd complement with an external inverting involution

Suppose \(3\nmid d\). Then either \(p=3\), or \(3\mid n\). Write \(h=q\) in the first case and \(h=n\) in the second, so
\[
                3\mid h,\qquad (h,d)=1,\qquad h^2\equiv1\bmod d.
\]
We will prove that (1) is impossible. No coprimality between \(g\) and \(h\) will be required.

Since \(\mu\in L_u\) and \(\mu\) centralizes \(R\), its centralizer in \(H_u\) has order \(2hg\) with Sylow subgroup \(\langle u\rangle\). This uses the unipotent centralizer of order \(q\) if \(p=3\), and otherwise the torus of order \(n\). The Sylow two-subgroups of \(C_G(\mu)\) are abelian, so \(\langle u\rangle\) is Sylow there as well. Write \(N=O_{2'}(C_G(\mu))\), with \(C_G(\mu)=N\rtimes\langle u\rangle\) and \(|C_N(u)|=hg\).

Under (1) we have \(w\in N\), inverted by \(u\). Furthermore
\[
                   C_N(w)=C_W(\mu)\times\langle\mu\rangle.       \tag{5}
\]
Indeed \(C_N(w)\le X\) maps into the centralizer of the image of \(\mu\) in (2), cyclic of order three in either quotient. Both factors on the right are odd and centralized by \(\mu\), and \(\mu\) cycles \(F^\#\), so its image is nontrivial. This proves equality.

We first remove the \(\ell\)-part of \(N\). By (1), \(R\) acts faithfully on \(\langle w\rangle\), so \(\ell\nmid g\). The Sylow \(\ell\)-subgroup \(V\) of \(C_W(\mu)\) is cyclic and contains \(w\). Its normalizer in \(N\) acts on \(\langle w\rangle\) with image of order dividing \(g\) by (3) and oddness, with kernel contained in (5). Therefore \(V\) is Sylow in its normalizer and hence Sylow in \(N\).

Let \(J=O_{\ell'}(N)\) and write bars for this quotient of \(N\). The nontrivial group \(\bar N\) is solvable with no nontrivial normal \(\ell'\)-subgroup. Its Fitting group is the nontrivial \(\ell\)-group \(O_\ell(\bar N)\), contained in the cyclic Sylow subgroup \(\bar V\). Thus \(\bar V\) centralizes it and equals it by the Fitting centralizer theorem. The action of \(\bar N/\bar V\) on \(\bar V\) is faithful. Also \(N=J N_N(V)\) by Sylow conjugacy in \(JV\). As \(\bar N/\bar V\) is of order prime to \(\ell\), its action on the order-\(\ell\) subgroup of \(\bar V\) is still faithful, and hence its order divides \(g\). We have proved
\[
                       [N:J]\mid |V|g .                          \tag{6}
\]
This reduction is needed since \(w\) belongs to \(N\) and fixed points in arbitrary factors of \(N\) need not lift under \(w\).

In fact \([\bar N:\bar V]=g\). Indeed \(R\le C_N(u)\) since \([R,\mu]=1\), and \(R\) acts faithfully on the order-\(\ell\) subgroup of \(V\). This action remains faithful after quotienting by \(J\). Thus \(C_N(u)\) maps onto \(\bar N/\bar V\). Its image in \(\bar N\) has trivial intersection with \(\bar V\), since \(u\) inverts \(W\) and hence \(V\). Consequently \(|C_J(u)|=h\), even if \(g\) and \(h\) share primes. Let \(\pi\) be the prime set of \(h\). From (5) and this equality, the three orders below have the indicated \(\pi\)-parts:
\[
   |C_J(u)|_\pi=h,\qquad
   |C_J(w)|_\pi=|C_J(u,w)|_\pi=3 .
\]
Indeed \(\mu\) centralizes \(V\), so its image belongs to \(\bar V\) by self-centralization of the Fitting group. It has order prime to \(\ell\), hence \(\mu\in J\). It commutes with \(u\) and gives precisely the factor of order three in (5) at primes of \(h\). The dihedral group \(\langle w,u\rangle\) acts coprimely on \(J\). Take successive invariant elementary abelian factors, using solvability and fixed-point lifting. On each factor in characteristic belonging to \(\pi\), split into the fixed and moved spaces of \(w\). On the moved space the \(u\)-fixed dimension is half the dimension. Indeed after a splitting field extension \(u\) interchanges each nontrivial weight of \(\langle w\rangle\) with its inverse. Each moved space has order congruent to one modulo \(\ell\) because nonzero vectors have full \(w\)-orbits. Multiplication of the orders gives
\[
  1\equiv [J:C_J(w)]_\pi
        =[C_J(u):C_J(u,w)]_\pi^2=(h/3)^2\pmod\ell.
\]
Since \(h^2\equiv1\bmod\ell\), this would force \(\ell\mid8\), impossible. This finishes the proof under the stated hypotheses.

## 4. Consequences

For \(g=1\), (4) and §3 prove that \(\mu\) acts fixed-point-freely on \(W^\#\). Thus \(d\equiv1\bmod3\), and [05 (1)](05-moving.md) gives \(q^2\mid r\). If \(p\ne3\) then \(3\mid n\), so
\[
                1\equiv d=(q-\epsilon)/4\equiv\epsilon\bmod3.
\]
This leaves \(\epsilon=1\) in that case.

For \(g=f=b>5\) prime and \(p\in\{3,5\}\), we again have \(3\nmid d\) and \((g,h)=1\), since \(p^b\equiv p\bmod b\). Also \(b\nmid d\). The faithful action of \(R\) on \(W\) is therefore nontrivial on the order-\(\ell\) subgroup for at least one prime \(\ell\mid d\). Otherwise it would be trivial on every cyclic primary factor by coprimality. By §3, \(\mu\) is nontrivial on that subgroup and therefore acts outside the image of \(R\) by the distinct prime orders. Thus 05 (1) and \(q^2\mid r\) hold also in this situation.

The primary tests and induced actions above take place in sections of the given table. For §3 a characteristic elementary abelian series can be built by elementary layers inside successive derived factors, with length at most \(|G|\). The only splitting fields used in the half-dimension test are the bounded fields of Part I.3 for cyclic groups of order at most \(|G|\). No induction over a completed classification of abelian Sylow groups is involved.

