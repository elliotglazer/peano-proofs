# Rank three and the odd core at an inner pair

Retain [03-local](03-local.md). Thus there is one class of involutions in \(G\), and there are two kinds of four-groups, inner and diagonal. The distinction means that for any two distinct involutions of the four-group their actions at each other are respectively inner or outer diagonal on the projective simple quotient of the designated quaternion component.

I prove that \(r_2(G)=3\), give the full actions on elementary abelian groups of order eight, and remove the odd cores when both components lift. The rank and fusion calculations require no lift of the second component.

## 1. The Sylow group

Take an inner four-group \(E=\langle z,x\rangle\) and \(S,P,Q,R,T_i,Q_i\) as in §§2–4 of 02-singleton. Write \(y=xz\), \(D=C_G(E)\). By 03-local §4 there is \(v=ab\) with \(a\in P\), \(b\in Q\) outside the cyclic groups \(T_z,Q_z\), inverting them respectively. We have
\[
 B=T_z T_x=T_z\times T_x\simeq C_m^2,\qquad
 R=C_S(E)=B\rtimes\langle v\rangle,\qquad b_0^v=b_0^{-1}\ \ (b_0\in B).
\]
Indeed \(v\) inverts \(T_x\) as proved there. The displayed product has order \(2m^2\). It is contained in \(C_S(E)\), a proper subgroup because \(a\) exchanges \(x,y\), and \(|S|=4m^2\). Thus it is the full centralizer, Sylow in \(D\). This calculation also gives \(Q_i\le B\) for all three letters by 02-singleton §2.

The group \(B\) is normal in \(S\). To see this, \(a\) normalizes \(E\) and \(R\) and carries the family \(R\cap J_i\) to itself, permuting labels, so \(a\) normalizes \(B\). Also \(S=\langle R,a\rangle\). The subgroup killed by two in \(B\) is \(E\). The quotient \(S/B\) has order four and the kernel on \(E\) is \(R\). An elementary abelian subgroup in \(R\) therefore has rank at most three. One leaving \(R\) meets \(B\) in a subgroup of \(\langle z\rangle\), so also has rank at most three. This bound is attained by \(E\langle v\rangle\).

## 2. Incidence and fusion at rank three

For each \(i\in E^\#\) let \(\delta_i:H_i\to\mathbb F_2\) be the determinant-square character on the designated projective action. We use additive notation. On \(B/B^2\) the three restrictions are the three distinct nonzero linear forms. Indeed \(\delta_i(T_i)=0\) and the generators of each \(T_j\) for \(j\ne i\) induce the full projective torus at two by 02-singleton §2. Their sum vanishes on \(B\). It vanishes at \(v\) as well since \(v\in P Q\) and \(a\) centralizes \(v\) while exchanging \(x,y\).

An elementary abelian group \(A\) of order eight containing \(E\) lies in \(D\). After conjugation in \(D\) take \(A\le R\). Thus \(A=\langle E,vc\rangle\) for \(c\in B\), determined by \(c\bmod E\). Conjugation by \(B\) varies \(c\) by squares. Since \(m\ge4\), \(E\le B^2\). There are four such \(B\)-orbits, distinguished precisely by the three determinant values at \(vc\), which run over the four triples of even sum. Every other line of \(A\), meaning a four-group, meets \(E\) in one nonidentity point \(i\). It is inner exactly when \(\delta_i(vc)=0\). Thus there is a unique orbit in which all seven lines are inner. The other three have three inner lines through a unique point of \(E\), with the remaining four lines diagonal.

Every elementary abelian group of order eight contains an inner four-group, since at any point \(i\) the determinant character has kernel of rank at least two containing \(i\). All inner four-groups are conjugate by 03-local §4. Therefore the two types above exhaust all groups of order eight, and each type forms one conjugacy class, using also the full permutations on \(E^\#\).

We now compute the images on \(A\).

* If all seven lines are inner the image is \({\rm GL}_3(2)\). For every line in \(A\), its stabilizer in the image induces all six permutations of its points. Indeed one may adjust a transporter from the line normalizer inside its centralizer by uniqueness of the all-inner orbit. Also the four maps fixing the line pointwise and translating the remaining coset by members of the line are induced, by the squares calculation. Since this applies to every line, the image is transitive on nonzero elements and contains a subgroup of order at least \(4\cdot6=24\) stabilizing any given line. Transitivity on points alone does not automatically give transitivity on lines. Here the order of the image is divisible by seven by transitivity on points, and by 24 from the line stabilizer. This is the full order 168.
* In the other case the image is the order-24 stabilizer of the common point \(w\) of the inner lines. Every diagonal four-group \(E'\) in \(A\) has \(A\) as Sylow subgroup of \(C_G(E')\) by 02-singleton §3. Thus its normalizer realizes the six permutations on \((E')^\#\) inside \(N_G(A)\) by Sylow adjustment. This induces all of \({\rm GL}(A/\langle w\rangle)\). For each inner line the square calculation supplies a map fixing that line and adding \(w\) on the remaining coset. These maps realize the full four-group of additions into \(\langle w\rangle\). The common point is intrinsic, giving equality.

The graph with all involutions as vertices and **inner** pairs as edges is connected. First, each diagonal pair lies on a diagonal line \(E'\) in a group of order eight by 02-singleton §3 and the existence of a diagonal crossing in 03-local §4. Thus its two points are joined by an inner path of length two through the common point \(w\) of the three inner lines. Second, the full commuting graph is connected by Part II, e12:graph and e12:strong. Otherwise the stabilizer of a graph component would be strongly embedded and solvable. But the stabilizer of the component of \(z\) contains \(H_z\), with nontrivial perfect subgroup \(J_z\). This proves the assertion for the inner graph.

## 3. Removing the odd core when both factors lift

Assume \(r\ge5\) and the second factor \({\cal K}_i\) of 03-local has a true component lift \(K_i\) in \(H_i\). This holds if the lifting premise of Components is available. The terminal derived construction gives a unique lift, since the odd core is soluble. In particular the \(K_i\) are permuted by transport. Like \(J_i\), each \(K_i\) centralizes \(O_i=O(H_i)\), by the component lemma. Their product is central and normal in the sense that the two distinct factors commute and the product is normal. Each contains \(i\). For \(K_i\), a Sylow subgroup lifts the unique central involution of \({\cal K}_i\) to an involution of \(K_i\), and there is just one involution in \(i O_i\) because \(i\) is central in \(H_i\). In particular the Sylow group \(Q\) at \(z\) is contained in \(K_z\), since \(K_z\le C_z\) is normal there and its Sylow order is the full \(2m\).

For an inner \(E=\langle i,j\rangle\), \(k=ij\), we have \(O_i\le D=C_G(E)\). Indeed \(j\) maps into \({\cal J}_i{\cal K}_i\). Its preimage \(J_i K_i O_i\) is a product of commuting subgroups \(J_iK_i\) and \(O_i\). The odd factor commutes with \(j\), so \(O_i\) centralizes \(j\). More explicitly write \(j=g u\) with \(g\in J_i K_i,\ u\in O_i\). Since \(g,u\) commute and \(u\) is odd, \(j\) is the \(2\)-part of \(g\), hence in \(J_i K_i\). The assertion follows. Similarly \(O_j,O_k\le D\).

Choose either of the two *families* of lifted components and denote it by \(L_a\), \(a\in E^\#\). Write \(s\) for its field size, \(\sigma\equiv s\bmod4\) with \(\sigma=\pm1\). Put \(X_a=C_{L_a}(E)\). The groups \(X_a\) are cyclic, with images in \({\rm SL}_2(s)\) the full cyclic order-\((s-\sigma)\) tori. In fact the involution action on the other letter is inner, induced by an order-four lift. The fixed groups surject by odd fibers and have central odd kernel. If the latter kernel is nontrivial then \(s=9\) and its order is at most three by Quaternion §2, while \(s-\sigma=8\), giving the cyclic assertion also in this case. The kernel is fixed since the acting element is inner on the lifted component by perfectness. Each \(X_a\) is normal in \(D\).

There is an element of \(L_i\) exchanging \(j,k\), by the inner quaternion calculation of 01-crossings §2 applied to this family. It centralizes \(O_i\), so \(X_j\cap O_i\le X_j\cap X_k\). An analogous exchange in \(L_j\) normalizes \(X_j\) and maps \(X_k\) to \(X_i\). It preserves the subgroup \(X_j\cap X_k\) of the cyclic \(X_j\), which therefore lies in \(X_i\). Thus
\[
                      [O_i,X_j]\le O_i\cap X_j\le O_i\cap L_i
                                      \le Z(L_i).
\]
When \(s\ne9\) this forces \([O_i,X_j]=1\) since \(Z(L_i)\) has order two. At \(s=9\) the characteristic order-eight subgroup of \(X_j\) still centralizes \(O_i\) by oddness of the intersection. In either case \(O_i\) centralizes the full torus **on passing to** \(L_j/O(L_j)\). At nine it is the image of just the order-eight subgroup.

In the projective action of \(H_j\) at \(L_j\), it follows that the image of \(O_i\) lies in the preserving torus. For clarity, if \(s=p^f\), a field power fixing a generator on the special linear cover would require \(p^d\equiv\pm1\bmod (s-\sigma)\). For \(0<d<f\) the positive numbers \(p^d\pm1\) are both too small, since \(s/p+1<s-1\) for \(s\ge9\). Thus the action is projective linear. A matrix fixing a torus generator on the cover is diagonal on the eigenlines and belongs to the preserving torus.

Choose the element \(v=ab\) of §1 for the inner line \(E\), now with \(i\) as base letter. It belongs to \(J_i K_i\) and centralizes \(O_i\). It inverts \(B\), in particular the cyclic groups \(T_j,Q_j\), which are the Sylow \(2\)-groups of the two \(X_j\)'s. For the second of these use \(Q_j\le B\) of order \(m\) and Sylow intersection with \(K_j\). Hence \(v\), of order two and with trivial field projection, interchanges the two eigenlines for either torus and acts by inversion on the preserving projective torus. The odd image of \(O_i\) in each such torus commutes with \(v\), and is therefore trivial. By the kernel calculation of 03-local §3,
\[
                      O_i\le O_j\langle j\rangle,\qquad O_i=O_j
\]
by oddness and equal sizes. This holds on every inner edge. Connectivity proves that all the \(O_i\) coincide. Their common group is normal in \(G\), so is trivial.

Thus under the two actual lifts we have
\[
       H_z\ \text{with normal central product}\ 
               {\rm SL}_2(q)*{\rm SL}_2(r)
\]
and only the simultaneous diagonal and odd field extension of 03-local §3 remain. This also excludes sixfold centers under these hypotheses. At \(r=3\) the proof would work with an equivariant family of normal lifts \({\rm SL}_2(3)\) centralizing \(O_i\) and mapping isomorphically onto the second factor. Such a lift has not been deduced here. The obstruction is already present at the step \(O_i\le D\), since the second group in the odd-core quotient in this case is soluble.
