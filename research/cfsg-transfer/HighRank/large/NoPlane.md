# A class orbit without a type \(A_2\) element

Use the hypotheses of [Irreducible](Irreducible.md) and the notation of [Tensor](Tensor.md). For a class vector \(v\) suppose
\[
              D_v\text{ contains no involution of type }A_2 .            \tag{1}
\]
This means precisely that no element has rank two after subtraction of the identity and a totally singular difference plane.

**Theorem.** Then \(V\) has plus type, \(w\ge6\), \(X_v\) has dimension \(w\), and the elementary group \(D_v\) of rank \(w-1\) acts faithfully on \(X_v\) by all additions of multiples of \(v\) fixing \(v\). The alternating trilinear form \(\tau_v\) on \(D_v\) has zero radical. The fixed space of \(D_v\) in \(V\) is precisely \(\langle v\rangle\). We have
\[
       N_\Gamma(D_v)=\Gamma_v,\qquad
       D_u\le N_\Gamma(D_v)\ \Longrightarrow\ u=v                         \tag{2}
\]
for every class vector \(u\) also satisfying (1). The class vectors satisfying (1) form a single orbit \(\mathcal O\). If (1) holds for all class vectors, this gives transitivity on the full set. The proof does not require a fusion or transitivity theorem for elementary subgroups with pairwise trivial intersections.

## 1. A perpendicular vector outside \(X_v\)

This part works without (1). Write \(\mathcal O=\Gamma v\). It spans \(V\) by [Irreducible](Irreducible.md). Thus there is \(e\in\mathcal O\) with \((e,v)=1\). By [Tensor §2](Tensor.md), \(D_v\) acts freely on \(e\), so
\[
                         |\mathcal O|\ge 1+2^{w-1}> 2w+1
\]
at \(w\ge5\). For the strict inequality start with \(16>10\) and double at each step. In particular some other member is perpendicular to \(v\). Otherwise all distinct pairs in this orbit pair to one by transitivity, whereas the matrix with zero diagonal and ones elsewhere has rank at least \(|\mathcal O|-1\) over the binary field. Its kernel lies in the line of the constant vector, and the rank of any matrix of pairings here is at most \(2w\).

For any two class vectors one has
\[
                             u\in X_v\ \Longleftrightarrow\ v\in X_u .    \tag{3}
\]
For distinct vectors this says exactly that their chosen lifts belong to one another's cores, by [Mutual §2](../../B8/Mutual.md). For equal vectors it is automatic.

Suppose every member of \(\mathcal O\) perpendicular to \(v\) belongs to \(X_v\), and choose one such \(u\ne v\). It pairs to zero with all members perpendicular to \(v\), since \(X_v\) is totally singular. If \(p\in\mathcal O\) pairs to one with \(v\), it must pair to one with \(u\) as well. Otherwise \(p,v\in X_u\) by the supposition transported to \(u\), impossible. Thus \(u,v\) give the same functional on a spanning set, a contradiction. We have proved the existence of
\[
                        u\in\mathcal O\cap v^\perp,\qquad u\notin X_v .  \tag{4}
\]

## 2. The rank-two subgroup has size at most two

Assume (1) henceforth. The group \(H_v\) of shears in \(D_v\), including the identity, has dimension \(2c+r\) by [Tensor §3](Tensor.md). The parameter space of these shears has no nonzero singular vector. Such a subspace has dimension at most two. Indeed two distinct nonzero vectors in it must pair to one, so the sum of any three independent vectors in it has norm zero. If \(c>0\), then \(c=1\) and the two-dimensional residual space \(E^\perp/E\) in \(U\) is anisotropic by the isometry in Tensor §3. If \(c=0\), the residual space vanishes. Either way \(X_v\) is maximal among totally singular spaces for inclusion, since \(X_v^\perp/X_v\) has no nonzero singular vector. The same holds at every \(u\in\mathcal O\).

For \(1\ne s\in H_v\) and \(u\in\mathcal O\) we have
\[
                           su=u\ \Longrightarrow\ u\in X_v .             \tag{5}
\]
Indeed \(s\) then preserves \(X_u\). Its difference plane has \(v\) as its only nonzero singular vector, by (1) and the shear formula. If \(v\notin X_u\), the difference on \(X_u\) must vanish. Orthogonality now puts the whole difference plane in \(X_u^\perp\). The singular vector \(v\) extends \(X_u\), contrary to maximality. Use (3) to conclude.

Take \(u\) from (4). Each member of \(H_v\) sends it to \(u\) or \(u+v\), since \(u\perp v\). By (5) the action is free at \(u\). Thus \(2c+r\le1\), giving
\[
                 c=0,\quad r\le1,\quad X_v=X_v^\perp,\quad
                 \eta:D_v\xrightarrow{\;\sim\;}E^* .                    \tag{6}
\]
This proves plus type and the stated action on \(X_v\). It remains to exclude \(r=1\).

## 3. One nonsingular shear cannot survive

Suppose \(H_v=\{1,s_v\}\). Its nonidentity member is preserved by the point stabilizer. We have the same assignment \(u\mapsto s_u\) throughout \(\mathcal O\).

For any two distinct perpendicular members of \(\mathcal O\), their sum also belongs to \(\mathcal O\). It suffices to take the first one to be \(v\). If the other belongs to \(X_v\), act by a suitable addition on \(X_v\) from \(D_v\). If it is outside, \(s_v\) adds \(v\) by (5). It follows that
\[
                        M=(\mathcal O\cap X_v)\cup\{0\}
\]
is a subspace. Its dimension is at most two. Take \(e\) as in §1. A nonzero \(h\in M\cap e^\perp\) cannot be in \(X_e\), since otherwise \(v,e\in X_h\) by (3). Thus by (5) at \(e\), \(s_e h=h+e\). Linearity excludes two independent such \(h\), proving the dimension bound.

Take \(u\) from (4). For \(t\in D_v\), the difference \(tu+u\) belongs to \(X_v\), hence is singular. Thus the two singular vectors \(tu,u\) are perpendicular, so their sum lies in \(M\), including when zero. Modulo \(\langle v\rangle\) these differences, as \(t\) varies, are the values
\[
                            T(\alpha,\eta(t)),\qquad
                            \alpha=(u,-)|_{X_v/\langle v\rangle}
\]
by [Tensor §1](Tensor.md). Here \(\alpha\) is well defined since \(u\perp v\). Their span has dimension at most one since \(v\in M\). But their dimension is the rank of the alternating bilinear form \(\tau_v(\alpha,-,-)\) on \(E^*\). A nonzero alternating form has rank at least two by taking a pair with nonzero value. Hence these differences vanish modulo \(v\). This gives \(|D_v:(D_v)_u|\le2\).

On the other hand the stabilizer \((D_v)_u\) centralizes \(s_u\) by uniqueness. Write \(s_u=s(u,b)\) in the shear formula. Since \(v\notin X_u\), (5) gives \(s_uv=v+u\), so \((b,v)=1\). Every element of \((D_v)_u\) fixes \(u\) and preserves the difference plane \(\langle u,b\rangle\). It therefore takes \(b\) to \(b\) or \(b+u\). The free action of \(D_v\) at \(b\) from Tensor §2 implies \(|(D_v)_u|\le2\). We conclude \(|D_v|\le4\), contradicting \(|D_v|=2^{w-1}\). Thus \(r=0\).

## 4. Width, fixed points and fusion

An alternating trilinear form on a binary four-space has nontrivial radical. If it is nonzero, start with three basis vectors on which it has value one. Add a combination of those three to the fourth to cancel its three values against pairs of the first three. The corrected vector is in the radical by alternation. Since \(\dim E^*=w-1\), this excludes \(w=5\).

The differences on \(v^\perp\) span \(X_v\). They contain \(v\) by the action on \(X_v\) and span modulo \(v\) by (1) of Tensor, since the annihilator of the values of \(T\) is the zero radical. Differences at \(e\) span \(v^\perp\) modulo \(X_v\) by Tensor §2. Consequently \([V,D_v]=v^\perp\), and orthogonality gives \(\operatorname{Fix}_V D_v=\langle v\rangle\). Normalizing \(D_v\) requires fixing \(v\), and the reverse follows from equivariance. For \(u\) as in (2) its group fixes \(v\) and has fixed line \(\langle u\rangle\), giving (2).

Every 2-subgroup \(P\) of \(\Gamma\) containing \(D_v\) fixes a nonzero vector, by counting its orbits on \(V^\#\). That vector is \(v\), so \(P\le\Gamma_v\) and \(D_v\triangleleft P\). In particular every Sylow 2-subgroup containing \(D_v\) has fixed line \(\langle v\rangle\). Applying Sylow conjugacy to such a subgroup for each class vector satisfying (1) proves the asserted single orbit. This argument leaves open the possibility of other orbits failing (1).

## 5. Comparison and checks

The pinned [target hypotheses and conclusions](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S4Defs.lean#L138-L154) are used in [the early dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Early.lean#L34-L59). The preceding proof gives the fixed line, the two orders, the full transvection action and the normalizer condition there. The required difference inclusion is in [Commuting §1](Commuting.md) and Tensor §1. The comparison uses the equality of the two local images checked in Tensor §4. It requires the maximality and perfection assumptions of [Irreducible](Irreducible.md) for the particular application here.

I checked the [cardinality step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S3bTen.lean#L42-L58), [weak closure](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S3bWeak.lean#L133-L143), [fixed-shear argument](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S3cShult.lean#L102-L122), [two independent shears](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S3cDFour.lean#L58-L87), [single shear and width five](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S3cMain.lean#L195-L276) against these arguments. Section 1 uses a free orbit and a Gram rank bound in the place where the cardinality proof uses transitivity on nonidentity members of a weakly closed group with trivial intersections. Section 2 uses maximality of a singular space **for inclusion** before proving its dimension is \(w\). Assuming that dimension at the start would lose the two-dimensional anisotropic residual case. Section 3 uses the fact that (5) is an implication. An arbitrary member of \(X_v\) need not be fixed by the shear.

The input versions were [Irreducible](Irreducible.md), SHA-256 **E7EB37B83861141C4EBBE617BF22E9065A0EB8561D21776F74E672F147B5A4A8**, and [Tensor](Tensor.md), **D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272**. All sets counted are orbits or subspaces of the original finite groups and spaces. The only size inequality growing with \(w\) uses induction from \(w=5\). The proof does not eliminate the type \(A_2\) case, identify the quotient in the complementary case, or recognize an ambient group.
