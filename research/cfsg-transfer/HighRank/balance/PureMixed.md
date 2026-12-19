# One twisted action and one pure action

Use [PureFour §5](PureFour.md) and its formula (3), under the assumptions of its theorem. We exclude a twisted action at \(E_0\) and pure action at \(E_1\). The indices and \(v,vz\) may be interchanged before the choices there, so this handles both orders of the two actions. Write \(v_1=vz,\ W=\langle z,v\rangle\). We have \(R\) of order 128 with
\[
     [s,d]=[t,x]=z,\qquad [s,x]=[t,y]=v ,
\]
all other pairings among \(s,d,t,x,y\) trivial, and \(x^2,y^2\in W\).

## 1. The three axes and the square relations

The center and the derived group are both \(W\). For each nonidentity \(w\in W\), the vectors of \(R/W\) whose commutators lie in \(\langle w\rangle\) form the indicated line:
\[
 \begin{array}{c|ccc}
       w& z&v&zv\\\hline
       \text{representative}&d&y&dxy .
 \end{array}                                                       \tag{1}
\]
Indeed for \(t^a s^b d^c x^e y^j\) the commutators with \(t,s,d,x,y\) respectively are \(z^e v^j,z^c v^e,z^b,z^a v^b,v^a\), giving (1). Thus \(A=\langle W,d,x,y\rangle\) is abelian of order 32 and characteristic in \(R\).

At each \(E_i\), a Sylow subgroup of its normalizer through \(R\) has order 256 and therefore normalizes \(R\). We use the quotient convention of PureFour §1. At \(E_0\), choose \(b\) over the twisted translation by \(s\), with
\[
                          t^b=ts,\quad s^b=s,\quad
                          z^b=zv,\quad v^b=v .
\]
Both lifts of this translation are available, and it fixes \(s\) by the alternating pairing. By (1), \(b\) must interchange the lines of \(d,dxy\) and fix that of \(y\). Thus
\[
                              x^2=y^2 .
\]
Moreover \(y^2\in\langle v\rangle\). Indeed the translation by \(v\) of \(E_0\) commutes with the linear group on \(\langle z,s\rangle\). An order-three element there fixes \(y\) modulo \(\langle W,s\rangle\), since the two cosets above the translation are interchanged or fixed and the order is odd. This subgroup is elementary and centralized by \(y\). So the square in \(W\) is fixed as well, yielding the assertion.

At \(E_1\), let \(\sigma\) cycle \(z,d,zd\) in that order, fixing \(t,v_1\). Put \(Y=xy\). The element \(Y\) is fixed by \(\sigma\) modulo \(\langle W,d\rangle\) by the same two-coset argument, now for the translation by \(v_1\). The translation preimage centralizes \(\langle W,d\rangle\) by purity. Hence \(g=x^\sigma\) centralizes \(Y\). Both \(x,g\) lie in the normal translation preimage. We have \(t^g=td\) and
\[
                    s^g=s x d^e w\quad(w\in W).
\]
Indeed \([s,g]\) induces the translation by \(z\) and so belongs to \(xE_1\), and \([s^g,Y]=[s,Y]=v\) excludes a \(t\)-coordinate. Squaring gives \(1=x^2 v z^e\), hence
\[
                    x^2=y^2=v,\qquad e=0,\qquad g^2=d z v .
\]
Here \(v^\sigma=(zv)^\sigma=d z v\). Also \(x^{\sigma^2}\) and \(gx\) agree modulo \(\langle W,d\rangle\) because both centralize \(Y\). Comparing squares gives \([x,g]=zv\). For example \(x^{\sigma^2}\) squares to \(d v\), while \(g^2x^2=dz\), and the commutator belongs to the central subgroup \(\langle W,d\rangle\) of the translation preimage. As \(Y^g=Y\) this gives \([y,g]=zv\) too. Absorb \(w\) into \(x\) so that
\[
       s^g=s x,\quad d^g=d,\quad t^g=td,\quad x^g=xzv,\quad
                     y^g=yzv,\quad [W,g]=1 .                       \tag{2}
\]
In particular applying \(g\) twice to \(s\) gives \(s x^2[x,g]=sz\), consistent with \(g^2=d z v\). An earlier version of the mixed-case argument omitted the factor \(x^2\) in this identity. The further normalizer and transfer steps below are essential.

## 2. The normalizer

Put \(N=N_G(R)\), \(O_R=O(C_G(R))\). The stabilizer in \(N\) of \(tW\) is \(R O_R\) by PureFour §1, since \(R\) is transitive on \(tW\). Thus \(\Gamma=N/(R O_R)\) acts faithfully on \(R/W\), regularly on the orbit of \(tW\).

The line of \(y\) is distinguished in (1) by having lifts of order four. An element of \(N\) therefore preserves the two cosets \(tA,tsA\) as an unordered pair: they have trivial commutator with the line of \(d,dxy\) respectively, whereas \(sA\) centralizes the line of \(y\). In each of the former two cosets there are exactly four involution cosets modulo \(W\). In fact
\[
        (t d^i x^j y^k)^2=(zv)^j,\qquad
        (ts d^i x^j y^k)^2=z^{i+j}.
\]
This bounds \(|\Gamma|\) by eight.

Modulo \(W\), \(b\) sends \(t\) to \(ts\), \(d\) to \(dxy\) and fixes \(s,x,y\). The last two fixings follow from (1). Using (2), \(h=[g,b]=g^{-1}g^b\) therefore shifts \(t\) by \(y\) and fixes all the other basis vectors. In particular \(g,b\) induce involutions with product of order four and with all eight group elements distinct. Thus \(\Gamma\) is dihedral of order eight. The quotient \(N/O_R\) is a two-group of order 1024, isomorphic to a Sylow subgroup \(P\) of \(N\) through \(R\). All subsequent lifts can be read within it.

Multiply \(b\) on the right by powers of \(s,t\) to make it centralize \(x\), using \([x,s]=v,\ [x,t]=z\). The action on \(E_0\) is unchanged. The square \(b^2\) lies in \(R\) by the action on \(R/W\) and the faithful \(\Gamma\)-action. It centralizes \(s,t,x\), hence lies in \(W\) by the pairings. In fact \(b^2\in\langle v\rangle\) and replacing \(b\) by \(bz\) toggles this square. Arrange \(b^2=1\). The remaining action is
\[
       d^b=dxy z^i v^j,\qquad y^b=y v^i ,
                    \quad i,j\in\{0,1\},                            \tag{3}
\]
where the second equation follows by applying \(b\) twice to \(d\). Continue to write \(h=[g,b]\) with the new lifts. It has the same action modulo \(W\), and
\[
          h^2\in R,\qquad h^g=(g^2)^{-1}(g^2)^b h^{-1},
                    \qquad h^b=h^{-1},\qquad g^b=g h .             \tag{4}
\]
For the second equality use \((gh)^2=(g^2)^b\).

## 3. The table and possible enlargement

Use [field_mixed.py](field_mixed.py) with the modules in PureFour §8. The normal form order is \(z,v,d,x,y,s,t,h,g,b\), least bit first. Extend the order-128 table by \(h\), using its action from (2)–(3) and all 128 squares, then by \(g,b\) using (4). Check the full extension law at each stage as in [HF §4](HSFours.md). For each pair of bits \(i,j\) the passing squares \(h^2\) are exactly \(1,v\), giving eight tables.

In each table \(Z(P)=\langle v\rangle\), the elements \(t,g,b\) generate \(P\), and the only possible full class representatives by the centralizer test in PureFour §8 are \(64=t\) and \(336\), least representatives in the indicated bit ordering. The bit of \(t\) is a homomorphism, checked on all products, taking value one on both. By transfer \(P\) is not a global Sylow subgroup.

Take an enlargement \(P^+\) with index two over \(P\). An element outside \(P\) cannot fix the \(P\)-class of \(t\), since correction inside \(P\) would enlarge its centralizer. Thus \(336\) is a full label and by adjustment inside \(P\) we can choose \(c\in P^+-P\) sending \(t\) to \(a=336\). Write \(\phi\) for its conjugation and primes for images. We check every possible pair \((\phi,c^2)\) as follows.

1. In \(J_a=C_P(a)\), \(z'\) is the unique nonidentity member of \(\Phi(J_a)\). Also \(v'=v\) by the center of \(P\). The noncommuting noncentral involutions \(s',d'\) in \(J_a\) can be taken to be the lesser of their two shifts by \(z'\) by multiplying \(c\) on the right by elements of \(\langle s',d'\rangle\). Multiplying by \(a\) then allows the lesser of \(x',x'z'\) for \(x'\).
2. Enumerate \(b'\) over the involutions, \(g'\) over the elements of order four. They determine
\[
 \begin{gathered}
   s'=[a,b'],\quad d'=[a,g'],\quad
   x'=[s',g'],\quad y'=[d',b'](x')^{-1}(z')^i v^j,\qquad
   h'=[g',b'] .
 \end{gathered}
\]
The pretests above and \((z')^{b'}=z'v,\ (g')^2=d'z'v,\ (x')^2=(y')^2=v,\ [x',b']=1\) are all necessary.
3. Extend by normal forms, check bijectivity and all left multiplication edges for \(t,g,b\). Check every candidate \(c^2=k\in P\) fixed by \(\phi\) with \(\phi^2\) conjugation by \(k\) on the three generators. Each original table gives sixteen such marked enlargements.

## 4. Transfer

For each of the 128 marked enlargements the following checks hold, by the direct coset tests also used in [PureAxis §3](PureAxis.md).

* No involution in \(P\) with centralizer order 16 has its class fixed by \(\phi\). Thus none can become full.
* An outside involution \(cu\) requires \(k\phi(u)u=1\). In every such case the fixed group \(\{x\in P:\phi(x)^u=x\}\) fails to have both order 16 and twelve elements of square one. The full centralizer in \(P^+\) is its direct product with \(\langle cu\rangle\), so cannot be isomorphic to \(J\).
* The \(t\)-bit on \(P\) is invariant under \(\phi\) and kills \(k\). It therefore extends to a homomorphism on \(P^+\).

Consequently just one full class occurs in \(P^+\), from the two original classes. No index-two enlargement can fix a full class, so \(P^+\) is Sylow in \(G\). The extending homomorphism is one on that class, contrary to [31 §1](../projective/31-transfer.md).

From this directory run

~~~text
python -B -X utf8 field_mixed.py
~~~

The output is

~~~text
order 1024 8 full candidates 64 and 336
order 2048 128 one full class, t-bit detected
~~~

The last order is tested by an automorphism, a square and fixed-point sets on the two cosets. The largest explicit group table in the computation has order 1024. All additional selections are among elements or tuples in that table.
