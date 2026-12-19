# The central involution and the all-central eights

## 1. The subgroup of order 32

Continue [24, (1) and §5](24-sylow.md), still permitting the [quotient hypotheses of 23](23-even.md). We will prove
\[
    X=C_G(z),\qquad O_z=O_{2'}(X),\qquad
    QO_z/O_z\triangleleft X/O_z,\qquad
    X/(QO_z)\simeq S_3,\qquad |X/O_z|=192                         \tag{1}
\]
for a specified extraspecial \(Q\) of order 32. In addition every pair of distinct commuting members \(j,k\in\mathcal Z=z^G\) satisfies
\[
          C_{O_j}(k)=O_{2'}(C_G(j,k))=C_{O_k}(j),
          \qquad O_j=O_{2'}(C_G(j)).                              \tag{2}
\]
The odd groups in (2) will be used before any bound on their orders. The other class is \(\mathcal T=t^G\).

Use a basis \(b,c=b^d\) of \(B\simeq C_4^2\) in the Sylow group \(P=B\rtimes\langle t,d\rangle\), where \(t\) inverts \(B\). Write
\[
       v=bc,\quad i=b^2,\quad z=v^2,\quad K=\langle i,z\rangle,
       \quad A=B\langle t\rangle,\quad
       Q=\langle i,v,t,d\rangle .
\]
Then \(Q\) has index two in \(P\). Its center and derived subgroup are \(\langle z\rangle\). In fact it is the central product of the two dihedral groups \(\langle t,tv\rangle,\langle d,i\rangle\) of order eight, with common central involution \(z\) and other cross commutators trivial. Thus \(Q/\langle z\rangle\) is a binary four-space with a nonsingular commutator pairing and the associated square form. Put
\[
               W=\langle z,i,tv\rangle,\qquad E_*=\langle z,t,d\rangle .
\]
Both are elementary abelian of order eight. In \(Q\) the involutions of class \(\mathcal Z\) are precisely \(W^\#\), by 24 §5, whereas \(E_*-\langle z\rangle\) consists of six members of \(\mathcal T\). The two images of the eights are complementary totally singular planes in the four-space. In \(P\), \(W\) is normal. In fact \(b\) sends \(tv\) to \(tvi\) and fixes \(K\).

There is a member of \(N_X(Q)\) acting as a three-cycle on the nonzero vectors of \(E_*/\langle z\rangle\), hence also on those of \(W/\langle z\rangle\). To see this, first \(N_G(E_*)\) fixes \(z\) and is transitive on the other six involutions. For each of the latter, a Sylow subgroup of its centralizer through \(E_*\) has type \(C_2\times D_8\), with just two elementary abelian eights. One contains three members of \(\mathcal Z\) and the other only one, by 24 §5. Hence conjugacy of two letters followed by Sylow adjustment in the target centralizer preserves \(E_*\).

The stabilizer of \(t\) in \(N_G(E_*)\) has two-part sixteen, since \(C_P(t)\) normalizes \(E_*\). The centralizer of the eight has two-part eight by the same Sylow description. Consequently \(N_G(E_*)\) has two-part 32, with \(Q\) Sylow. Its image on the eight has two-part four. The image contains the full four of translations fixing \(z\) and acting trivially modulo \(z\), by the commutator pairing in \(Q\). Hence its quotient action on the plane has order three by transitivity. Lift a generator. The preimage of the translation four is normal, so adjust the lift by a member of that preimage to normalize \(Q\), by Sylow conjugacy. This preserves the quotient action. As \(W^\#\) is distinguished in \(Q\) by the \(G\)-class, the assertion on the other plane follows by duality.

In particular
\[
      N_X(Q)\ \text{induces }S_3\text{ on }W/\langle z\rangle
      \text{ and on } Q/\langle z\rangle\text{ has the same image
      up to isomorphism}.                                          \tag{3}
\]
Indeed \(b\) supplies a transposition on the first plane. In the isometry group of the four-space an element fixing the first plane pointwise acts trivially modulo it by duality. This kernel is a two-group, by the block triangular form. But \(Q\) acts trivially on the four-space and \(|N_X(Q):Q|_2=2\), so there is no further kernel in the image. On the four-space a member of order three in this image fixes no nonzero vector, as is seen on the plane and its dual quotient.

## 2. A distinguished involution of an eight

We call an elementary abelian eight all-central when its nonidentity members belong to \(\mathcal Z\). We distinguish a line in each conjugate of \(W\). First,
\[
         {\rm Aut}_G(W)=({\rm GL}(W))_z\simeq S_4.                  \tag{4}
\]
The stabilizer on the right is already induced by \(N_X(Q)\), since \(Q\) induces all four translations by the pairing and (3) gives the quotient. To see that the full linear group is impossible, consider its action on the four \(K\) in \(W\). The full group would give an element normalizing \(W,K\) and inducing a three-cycle on \(K^\#\). We now exclude this.

The group \(A\) is Sylow in \(C_G(K)\) by [24 §1](24-sylow.md). Use Sylow conjugacy in \(N_{C_G(K)}(W)\), which contains \(A\), to adjust the proposed element to normalize \(A\) while retaining its action on \(K\) and preserving \(W\). On \(A/K\) every element of \(N_G(A)\cap N_G(K)\) inducing a three-cycle on \(K\) permutes the three lines
\[
                        taK,\qquad 1\ne aK\in B/K,
\]
cyclically. Indeed \(B\) is the unique abelian subgroup of order sixteen in \(A\) since a member of \(tB\) has centralizer of order eight there. The square map \(B/K\to K\) is an equivariant isomorphism. The coset \(tK\) is distinguished among the other cosets by its class. Thus the three-cycle cannot stabilize \(W/K=tvK\). This excludes the full group. Its point stabilizer has prime index seven, proving (4).

Every conjugate of \(W\) therefore has a distinguished involution, transported from \(z\). For every all-central eight containing \(K\), that involution exists and lies in \(K\). In fact the eight centralizes \(K\), so can be conjugated into \(A\) by \(C_G(K)\). Inside \(A\) the three such eights are \(\langle K,ta\rangle\) for the three indicated cosets. They are permuted transitively by the three-cycle \(y\) of 24 §1, and their distinguished involutions are the three different members of \(K^\#\). Thus the property holds for every such eight. It holds also with \(K\) replaced by any of its \(G\)-conjugates.

Every involution of \(P-Q\) has the form \(w=ta\), with \(aK\) equal to \(bK\) or \(cK\). Indeed the involutions in either \(dB\) or \(tdB\) are conjugate in \(B\) to the indicated representatives and \(Q\) is normal. These \(w\) are in \(\mathcal Z\). In \(\langle K,w\rangle\) the distinguished involution is different from \(z\). Hence the four \(\langle z,w\rangle\) is **not** conjugate to \(K\), since it misses the distinguished involution. On the other hand every four in \(W\) containing \(z\) is conjugate to \(K\) by (3). It follows that no involution of \(P-Q\) is \(X\)-conjugate into \(Q\).

Transfer of \(P\to P/Q\) to \(X\) at \(tb\) is now nontrivial. The fixed cosets are odd in number and detect \(tb\), while the two-cycles give identity. Let \(X_0\) be the kernel of this transfer. Thus \(X_0\triangleleft X\) has index two. Its intersection with \(P\) is \(Q\). To justify the last assertion, the restriction to \(Q\) is invariant under \(N_X(Q)\), and (3) allows no nonzero invariant linear functional on the abelianization \(Q/\langle z\rangle\). In particular \(Q\) is Sylow in \(X_0\).

## 3. Elementary abelian Sylow groups with this normalizer

We give the argument passing from (3) to (1), since the size of the normalizer image alone would not permit a conclusion about the whole group. Write \(Y=X_0/\langle z\rangle\) and \(V=Q/\langle z\rangle\). Thus \(V\) is elementary abelian of order sixteen, Sylow in \(Y\), with normalizer image of order three acting without nonzero fixed points. Indeed \(N_X(Q)\cap X_0\) has odd image in (3) since its Sylow subgroup is \(Q\), and retains the order-three action.

For \(a\in V^\#\) let \(D_a=O_{2'}(C_Y(a))\). The Sylow subgroup \(V\) is central in its normalizer in \(C_Y(a)\) by the fixed-point property. The normal complement theorem of Part I yields
\[
                   C_Y(a)=D_a V .
\]
In particular \(D_a\) contains every odd-order element of this centralizer. Thus \(C_{D_a}(b)\le D_b\) for \(a,b\in V^\#\). It follows that
\[
                       D=\langle D_a:a\in V^\#\rangle
                       \quad\text{has odd order}.
\]
Here use [OddSpan §1, (1)–(2)](../../B4/OddSpan.md) first on a fixed eight \(U\le V\). This uses odd-order solvability from Part I. For each \(a\) outside \(U\), the group \(D_a\) is generated by its fixed subgroups under nonidentity members of a four in \(U\), by coprime generation in Part I. These fixed subgroups belong to the corresponding \(D_b\), \(b\in U^\#\). Thus the subgroup obtained from the eight is already \(D\).

The subgroup \(M=D N_Y(V)\) contains \(C_Y(a)\) for all \(a\in V^\#\), and \(N_Y(V)\) normalizes \(D\). If \(M\) is proper it is strongly embedded. Indeed if \(a^g=b\) with \(a,b\in V^\#\), adjust by \(C_Y(b)\le M\) to carry \(V^g\) to \(V\); hence \(g\in M\). Conjugating involutions of \(M\) into \(V\) gives the intersection test. Yet \(Y\) has more than one involution class, since fusion in \(V\) is controlled by \(N_Y(V)\) by the same adjustment, whereas a strongly embedded subgroup gives just one class by [Part II, e01:points](../../Embedding/01-reduction.tex). Consequently \(Y=M\). In particular
\[
                      D\triangleleft Y,\qquad |Y:D|=48 .
\]
For the index note that \(C_Y(V)=V C_D(V)\) by intersecting with a single \(D_a V\) and using abelianness of \(V\). Thus the normalizer has order \(3\cdot16\cdot |C_D(V)|\), with \(D\cap N_Y(V)=C_D(V)\) since the commutators are in \(D\cap V\). The factor \(Y/D\) has a normal four-space with centralizer equal to itself, so has no nonidentity normal odd subgroup. This proves \(D=O_{2'}(Y)\).

The preimage of \(D\) in \(X_0\) has central Sylow subgroup \(\langle z\rangle\), so its normal odd complement is characteristic in it and normal in \(X\). This complement equals \(O_z\), since any normal odd subgroup of \(X\) lies inside \(X_0\) and maps into \(D\). It follows from the factor description that \(QO_z/O_z\) is the normal Sylow subgroup in \(X_0/O_z\), hence normal in \(X/O_z\). We have \(|X:O_z|=2\cdot2\cdot48=192\) and \(X=O_z N_X(Q)\) by Sylow adjustment inside \(QO_z\). Formula (3) gives \(X/(O_zQ)\cong S_3\), since \(O_z\cap N_X(Q)\) centralizes \(Q\) and both orders are six. This proves (1).

## 4. Commuting central involutions

Take \(w\in\mathcal Z\cap X\) distinct from \(z\), and conjugate it into \(P\) inside \(X\). We show that \(C_X(w)\) maps to a two-group modulo \(O_z\). For \(w\in Q\), it belongs to \(W-\langle z\rangle\). The image in \(S_3\) fixes a nonzero vector in the plane \(W/\langle z\rangle\), hence has order at most two by (3). This action is taken on the image of the plane in \(X/O_z\), which identifies with the original plane since \(O_z\) has odd order. For \(w\notin Q\), its image in \(S_3\) is a transposition, whose centralizer has order two. In either case \(C_{O_z}(w)\) is the entire normal odd complement in \(C_X(w)\). Interchanging the two conjugate central involutions proves (2).

We also need the following mixed statement for a letter \(a\in\mathcal T\) centralizing \(z\):
\[
                     C_X(a)/C_{O_z}(a)
                     \quad\text{is a two-group}.                 \tag{5}
\]
Conjugate \(a\) into \(P\) inside \(X\). It now lies in \(Q\). Its image in \(Q/\langle z\rangle\) is nonzero. Thus an element of order three in \(S_3\) cannot centralize this image by (3). This proves (5), with no assumption that \(C_{O_z}(a)\) equals the odd core at \(a\).

The arguments above use subgroup masks, transfer on cosets of \(P\) in \(X\), and the quotient \(X_0/\langle z\rangle\) of order at most \(|G|\). The two elementary linear actions have dimensions at most four. OddSpan is used on a single eight with its ordinary odd-subgroup hypotheses, in the quotient group supplied to it. In particular (1) is established without an assumption of odd-core triviality or an external theorem on simple groups of a specified Sylow type.

