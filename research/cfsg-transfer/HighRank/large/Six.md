# The full-rank case at width six

Use [Full](Full.md) and [TensorProduct §§1–2](TensorProduct.md), now at \(w=6\). We retain the hypothesis that a shared involution \(t\) has \(P=W=(t-1)V\) in [Shared](Shared.md). Thus \(W\) has dimension six and carries the second quadratic form \(Q\) with nonsingular polar form \(\beta\), with \(I=\mathcal O\cap W\) exactly the nonzero \(Q\)-singular vectors. We will distinguish two possibilities by the positions of the class points in the six-spaces \(X_v\).

**Theorem.** One of the following holds.

* The action is the tensor action of TensorProduct (1), with \(w=6\).
* The form \(Q\) has minus type, \(c=0\) in Full (2), and \(|\mathcal O|=1701\). At a class vector \(v\), the image of \(\Gamma_v\) on \(X_v/\langle v\rangle\) is \(A_6\) or \(S_6\) with kernel \(D_v\) of order 32. The class points partition into 567 triples on the distinguished planes \(L_v\), and two different such planes pair in rank zero or two. Each \(X_v\) has 33 class points.

In particular the second possibility gives orders \(19595520\) and \(39191040\) before any further restriction on the image. We derive these orders by counting the actual points in fibers of a linear map. Group structure beyond the stated stabilizer data requires another argument.

## 1. When the exterior points are on the distinguished plane

For a class vector \(v\) in \(W\) write \(J=(v^{\perp_\beta}\cap W)/\langle v\rangle\) with induced quadratic form \(Q_0\), and write
\[
    E_v=X_v/\langle v\rangle=J\oplus\langle j\rangle ,
            \qquad L_v/\langle v\rangle=\langle j\rangle .
\]
We use \(D_v=\langle t\rangle\oplus B_v\), identifying \(B_v\) with \(J\). For \(b,a\in J\) and \(\epsilon,\lambda\in\mathbf F_2\) the evaluation pairing is
\[
                   (\epsilon t+a)(b+\lambda j)
                       =\epsilon\lambda+\beta_0(a,b),
                 \qquad \beta_0=\operatorname{pol}(Q_0).                \tag{1}
\]
Indeed \(t\) fixes \(W\) and the other evaluations are given by the point actions on \(W\) and the definition of \(L_v\). The projection of \(\Gamma_{v,t}\) on \(J\) contains \(\Omega(J,Q_0)\) by Full §4. Here \(\Gamma_{v,t}\) fixes the vector \(v\) and centralizes \(t\).

Suppose that for all \(v\in I\), every class point of \(X_v\) exterior to \(W\) is on \(L_v\). This property holds for every translate by equivariance. The uniqueness argument of TensorProduct §2 now works also at \(w=6\). For the needed count, every hyperplane in a nonsingular quadratic four-space has at least two singular vectors outside. The singular vectors span by a hyperbolic pair, so at least one occurs. Their sum is zero since in each coordinate the sum is given by summing a polynomial of degree at most three over a binary four-space, hence vanishes. This gives at least two. As there, the two exterior singular residues give four class points, impossible on one plane through \(v\).

Thus every class vector lies in a unique translate. If \(p\in\mathcal O-W\) has \(v=(t-1)p\in I\), then \(p\in X_v\) by TensorProduct (4), hence \(p\in L_v\). By mutuality \(v\in X_p\), and \(v\) is exterior to the unique translate through \(p\), so \(v\in L_p\). This proves TensorProduct (5). Its §§3–5 apply verbatim, using \(2^{6-4}-1=3>1\), proving the first alternative.

## 2. The equality case

Assume now that
\[
                     p\in(\mathcal O\cap X_v)-(W\cup L_v)
\]
for some \(v\in I\). Write \(p\) modulo \(v\) as \(j+b\), \(0\ne b\in J\). By TensorProduct (2) and the upper bound of its §2,
\[
             S=X_v\cap X_p,\quad \dim S=4,\quad
             P_0=(S\cap W)/\langle v\rangle,\quad \dim P_0=2 .
\]
Indeed \(X_p\cap W\) has the unique nonzero singular vector \(v\) for \(Q\), so is contained in \(v^{\perp_\beta}\cap W\). The plane \(P_0\) is anisotropic for \(Q_0\) and hence nonsingular. We claim
\[
                             b\in P_0^\perp,\qquad Q_0(b)=1 .            \tag{2}
\]
All perpendiculars in this claim use \(\beta_0\).

In TensorProduct (3), the annihilator \(A\) of \(S/\langle v\rangle\) and the stabilizer \(C\) of \(p\) in \(D_v\) are
\[
              A=\{\beta_0(a,b)t+a:a\in P_0^\perp\},\qquad
              C=\{\beta_0(a,b)t+a:a\in J\}.
\]
If \(A\le B_v\), that argument makes \(P_0^\perp\) totally isotropic for \(\beta_0\), impossible. Otherwise \(A\cap B_v\) is a line contained in \((C\cap B_v)^\perp=\langle b\rangle\), giving \(b\in P_0^\perp\).

If \(b\) is singular, choose a singular partner in \(P_0^\perp\). At \(b\) the orthogonal additions in \(\Omega(J,Q_0)\) with parameters in \(P_0\) send a prescribed nonzero \(a\in P_0\) to \(a+b\) for a suitable parameter. They fix \(b\). Such an element lifts to \(\Gamma_{v,t}\), fixes \(j\), and so fixes \(p\) modulo \(v\). We can adjust by \(t\) to fix \(p\) itself. It must then preserve \(P_0\), impossible. This proves (2).

The argument proving (2) applies to every such \(p\), so no residue \(j+d\) with \(d\in J\) nonzero singular can occur. It follows that
\[
                            S\cap\mathcal O=\{v,p,p+v\}.                \tag{3}
\]
For a nonzero \(a\in P_0\), the residue \(a\) is anisotropic in \(J\) and \(b+a\) is nonzero singular, so neither \(a\) nor \(j+b+a\) has a class lift. The point \(p+v\) is present because of \(t\).

Take \(0\ne a\in P_0\). The full addition action of \(D_p\) on \(X_p\) gives \(k\in D_p\) fixing \(v\) and adding \(p\) to a representative in \(S\cap W\) of \(a\). In \(E_v\) it sends \(a\) to \(a+j+b\), fixes \(j+b\) and fixes the intrinsic \(j\), hence fixes \(b\). On \(E_v/\langle j\rangle\) it changes the norm of \(a\). This quotient action of \(\Gamma_v\) is symplectic by the invariant \(\tau=\ell\wedge\beta_0\) on \(D_v\) and duality via (1). It preserves \(Q_0\) if \(c=1\), since \(f_v|_{B_v}=cQ_0\) by Full (2). Consequently \(c=0\).

The same \(k\) carries the singular residue \(a+b\) in \(J\) to \(a+j\). Take a class lift \(z\) of \(a+b\) in \(W\). The two subspaces \(X_z,X_v\) meet in \(W\) in the common perpendicular to \(z,v\) for \(\beta\), and have no common vector outside \(W\) by Full (3). If \(W\) has plus sign this four-space has eleven nonzero singular vectors for \(Q\). Indeed modulo \(\langle z,v\rangle\) there is a hyperbolic plane, with three singular vectors including zero, each with four lifts. But \(kz\) is an exterior point off \(L_v\), so (3) gives just three points for the transported intersection. Thus \(W\) has minus sign.

## 3. The image of a point stabilizer

Write \(H\) for the image of \(\Gamma_v\) on \(B_v=J\). It lies in \(\operatorname{Sp}(J,\beta_0)\), contains \(\Omega(J,Q_0)\), and moves the form \(Q_0\) by §2. The action on the six minus refinements of \(\beta_0\) identifies the symplectic group with \(S_6\). For details the refinements are \(Q_0+\beta_0(d,-)\), \(d\in J\), with minus sign just when \(Q_0(d)=0\), by translating the argument by \(d\) and counting zeros. There are six of these including \(Q_0\), and the differences from \(Q_0\) span the dual since the singular vectors span. The action is faithful, and the order is \(15\cdot8\cdot3\cdot2=720\) by counting symplectic bases. The stabilizer of \(Q_0\) acts as \(S_5\) on the five other forms and \(\Omega(J,Q_0)\) as \(A_5\), by Shared §2.

The two alternating point stabilizers at different letters generate \(A_6\), since their three-cycles give all three-cycles by conjugation. Hence \(H=A_6\) or \(S_6\). It is transitive on the nonzero members of \(J\) and also on each sign of quadratic refinement. For the latter assertion the ten plus forms constitute one orbit of \(\Omega(J,Q_0)\) already, by its transitivity on norm-one vectors. For the former use its two orbits distinguished by \(Q_0\) and the change of norm in §2.

Since \(c=0\), the function \(f_v\) on the coset \(t+B_v\) is \(Q_0\) in those coordinates. Every induced affine action \(d\mapsto g d+e\) there preserves \(Q_0\), where \(g\in H\). Thus \(Q_0(e)=0\) and
\[
                       Q_0(gd)=Q_0(d)+\beta_0(gd,e).
\]
This determines \(e\) from \(g\). In particular the action on \(D_v\) and the dual \(E_v\) has image isomorphic to \(H\). It has orbits of sizes 6 and 10 on \(t+B_v\), by identifying \(t+d\) with the refinement \(Q_0+\beta_0(d,-)\).

The kernel on \(E_v\) is \(D_v\). Indeed it centralizes \(t\), fixes \(v\), and acts trivially on \(J\). Its possible actions on \(W\) are exactly the orthogonal additions at \(v\), by the formula of Shared §1, all realized by \(D_v\). The residual kernel on \(W\) is \(\langle t\rangle\) by Full (1). Thus
\[
                            |\Gamma_v|=32|H| .                            \tag{4}
\]
There are exactly six conjugates of \(t\) in \(D_v\). They must have difference rank six and \(f_v=0\), and all six such parameters are conjugate by the preceding orbit computation. Each conjugate belongs to 27 point groups, since a minus six-space has 27 nonzero singular vectors. Indeed splitting off a hyperbolic plane leaves six singular vectors including zero in the minus four-space, so gives \(3\cdot6+10=28\) including zero. Counting incidences yields
\[
                            9\mid n,\qquad n=|\mathcal O| .              \tag{5}
\]

## 4. Counts in the fibers

By §2 and the transitive action in §3 the nonzero residues in \(E_v\) with class lifts consist of the fifteen
\[
                         b+Q_0(b)j,\qquad 0\ne b\in J ,
\]
and possibly \(j\). Indeed the five nonzero singular residues inside \(J\) occur, the outside ones with nonzero singular parameter cannot occur, and \(H\) is transitive after projection modulo \(j\). Each occurring nonzero residue has both lifts by the action of \(D_v\). Put \(\epsilon=1\) if \(j\) occurs and zero otherwise. Thus
\[
                          |\mathcal O\cap X_v|=31+2\epsilon .
\]

Map \(p\in v^\perp\) to \(\alpha=(p,-)|_{E_v}\in D_v\). The kernel is \(X_v\); each nonzero fiber contains 32 singular vectors of the original space, by adding elements of \(X_v\) to toggle the norm. The numbers of class points in the fibers are as follows.

| Parameter | Number of parameters | Class points per fiber |
|---|---:|---:|
| \(0\) | 1 | \(31+2\epsilon\) |
| \(t+d,\ Q_0(d)=0\) | 6 | 16 |
| \(t+d,\ Q_0(d)=1\) | 10 | \(32\delta\), \(\delta\in\{0,1\}\) |
| \(B_v^\#\) | 15 | \(k\), \(0\le k\le32,\ 4\mid k\) |

To prove the second row take \(\alpha=t\). All singular members of the fiber are fixed by \(t\). Indeed write \(p=\lambda v+a_t+b\) with \(b\in E_v\) as in [Tensor (2)](Tensor.md). The term \(L_t p\) vanishes by alternation, and \((p,a_t)=(b,a_t)=f_v(t)=0\) by the norm equation. Thus these points are in \(W\), and the class points among them are just the sixteen singular duals to \(v\) for the second form. This uses \((p,-)|_{E_v}=t\) on \(W\) exactly when \(\beta(p,v)=1\), by Full (3) and the definition of \(\beta\). The other five fibers have the same counts.

For the third row the differences modulo \(v\) have rank four under \(D_v\), since the contraction at \(\alpha\) has rank four. The stabilizer is thus contained in \(\langle\alpha\rangle\). The preceding norm calculation gives coefficient \(f_v(\alpha)=1\), so \(\alpha\) does not fix a singular member. The free orbit fills the 32 singular vectors. For the last row the same contraction has rank two, so all orbits there have size divisible by four. The constancy in each row uses §3.

For a fixed class vector \(z\), write
\[
                 r=\sum_{p\in\mathcal O}(-1)^{(p,z)} .
\]
This is independent of \(z\). In particular \(n+r=2|\mathcal O\cap v^\perp|\). For \(z\in X_v\cap\mathcal O-\{v\}\), also \(z+v\) is a class point. Averaging the two sums gives
\[
                 r=\sum_{p\in\mathcal O\cap v^\perp}(-1)^{(p,z)} .         \tag{6}
\]
Take \(z\) with residue \(b+Q_0(b)j\), \(b\ne0\). Over the six parameters \(t+d\) with \(Q_0(d)=0\) the sum of the signs of the evaluations at this residue is \(-2\). Indeed the sum of \((-1)^{Q_0(d)+\beta_0(d,b)}\) over \(J\) is \(-4(-1)^{Q_0(b)}\) by translation; the unweighted linear sum vanishes. Restricting to the zeros and including \((-1)^{Q_0(b)}\) gives the claim. The sum for the other ten parameters is \(2\), and for \(B_v^\#\) it is \(-1\). Hence
\[
 \begin{aligned}
              r&=-1+2\epsilon+64\delta-k,\\
              n&=255+2\epsilon+576\delta+31 k .                         \tag{7}
 \end{aligned}
\]
All these sums are over finite binary spaces, with integer values.

If \(\epsilon=0\), (5) gives \(k\equiv6\bmod9\), hence \(k=24\). The two values \(999,1575\) of \(n\) are impossible. The first supplies a factor 37, the second together with (4) a factor \(5^3\), neither dividing the order of \(O^+_{12}(2)\). For clarity the order at dimension \(2d\) is
\[
                    2\cdot2^{d(d-1)}(2^d-1)
                                  \prod_{i=1}^{d-1}(4^i-1).
\]
Count hyperbolic bases, with \((2^d-1)(2^{d-1}+1)\) choices for the first nonzero singular vector by the dot-product model and \(2^{2d-2}\) choices of a singular dual. The complement is plus by counting zeros and the recursion starts at dimension two. At \(d=6\) the odd factors displayed are \(63,3,15,63,255,1023\).

Thus \(\epsilon=1\). Apply (6) again with the residue \(j\). Its value is \(33-96-320\delta+15k\). Equating this with (7) gives \(k=4+24\delta\). The choice \(\delta=0\) gives \(n=381\), with the forbidden factor 127. We obtain
\[
                       \delta=1,\quad k=28,\quad n=1701,\quad r=37 .     \tag{8}
\]

## 5. The distinguished triples

Each \(L_v\) now has all three of its nonzero vectors in \(\mathcal O\). For any \(p\in L_v^\#-\{v\}\), mutuality gives \(v\in X_p\). The two other members of \(L_v^\#\) are an orbit under \(\Gamma_v\), and the other 30 members of \(X_v\cap\mathcal O-\{v\}\) are also an orbit by §3 and the toggles in \(D_v\). For each point \(p\), there are exactly two \(v\ne p\) for which \(p\in L_v\), by transitivity and counting ordered pairs. These two lie in \(X_p\), so must be the two members of its orbit of length two. Thus \(L_p=L_v\), proving the partition.

Suppose two of the planes pair in rank one. Choose a nonzero \(v\) of the first plane annihilating the second, and a nonzero \(p\) of the second not annihilating the first. Then \(p\in v^\perp\) and \(v\in p^\perp\) with \(v\) annihilating \(L_p\). The parameter of \(v\) at \(p\) belongs to \(B_p\), so its contraction rank is at most two. The \(D_p\)-orbit of \(v\) has size at most eight including the possible toggle by \(p\). Hence \((D_p)_v\) has order at least four. This group preserves \(L_v\) and fixes \(v\), so has a nontrivial member fixing \(L_v\) pointwise. That member fixes a vector pairing to one with \(p\), contradicting the freeness in Tensor §2. This proves the final assertion.

## 6. Checks and scope

The width-six equality is essential to §2. In particular the residual plane \(P_0\) is anisotropic for the **second** form. A conclusion from the original norm on \(W\) alone would give no restriction. The class points outside \(W\) are used as lifts in \(X_v\), not arbitrary singular vectors of \(V\). The orbit calculation in §4 retains the toggle along \(\langle v\rangle\) in the nonzero fibers. Omitting this toggle would lose the all-or-none third row. The integer comparison (6) uses no assumption of transitivity on pairs of class points.

The pinned [full-rank dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Early.lean#L120-L142) uses a separate [fourth alternative](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/BridgeConclusion.lean#L97-L112) involving the layer and odd core. The counts above do not yet prove those assertions. They give additional geometry for addressing them. The inputs are [TensorProduct](TensorProduct.md), SHA-256 **E2839EE8F9E47C17162051711FF0099825C58C87DE44B293F3068B4C3FB5C461**, [Full](Full.md), **B1A809D8E1B340C2DB03A0DB4E9D5E5313A4E14A75BF0FF29D6CE10AB648208E**, and their stated predecessors.
