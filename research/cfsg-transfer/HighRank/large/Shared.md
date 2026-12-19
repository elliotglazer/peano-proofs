# The action belonging to a shared involution

Use [Overlap](Overlap.md) and the same hypotheses and notation. Fix a nonidentity element \(t\) shared by two point groups. Put
\[
 \begin{gathered}
    I=\{v\in\mathcal O:t\in D_v\},\quad P=\langle I\rangle,\quad
    R=\langle D_v:v\in I\rangle,\qquad N=\ker(R\longrightarrow\mathrm{GL}(P)),\\
    W=(t-1)V,\qquad m=\dim W,\qquad n=w-1 .
 \end{gathered}
\]
Thus \(R\le C_\Gamma(t)\) and it permutes \(I\) by equivariance. The space \(W\) is totally singular for the original quadratic form, and \(4\le m\le w\) is even. It carries a second form, the nonsingular alternating pairing \(\beta\) defined below.

**Theorem.** We have \(P\le W\) and one of the following alternatives. In every row \(R\) is transitive on \(I\).

| Condition | Point set \(I\) | Group \(R/N\) in its action on \(P\) | Order of the image of \(D_v\), \(v\in I\) |
|---|---|---|---|
| \(P\) totally isotropic for \(\beta\) | \(P^\#\) | \(\mathrm{GL}(P)\) | \(2^{\dim P-1}\) |
| \(P=W\) | \(W^\#\) | \(\operatorname{Sp}(W,\beta)\) | \(2^{m-1}\) |
| \(P=W\) | nonzero singular vectors of \(Q\) | \(\Omega(W,Q)\), with polar form \(\beta\) | \(2^{m-2}\) |
| \(P=W,\ m=4\) | \(W^\#\) | \(A_6\) on the fifteen pairs of six letters | \(4\) |
| \(P=W,\ m=4\) | \(W^\#\) | \(S_5\) stabilizing a partition of those pairs into five perfect matchings | \(4\) |

In particular, in the symplectic row the rank of \(D_v\cap N\) is \(w-m\). In the orthogonal row and the last two rows it is \(w-m+1\). These are ranks of **intersections** with the kernel. The theorem makes no assertion yet that these pointwise stabilizers generate all of \(N\).

## 1. The second form and the point actions

Define
\[
                    \beta((t-1)p,(t-1)q)=((t-1)p,q).
\]
The operator \(t-1\) is self-adjoint for the original pairing, and its kernel is the perpendicular of \(W\). This makes \(\beta\) well defined, symmetric and nonsingular. It is alternating since \(((t-1)p,p)=q_V((t-1)p)=0\). The centralizer of \(t\) preserves it.

For every \(v\in I\), the action of \(t\) on \(X_v\) adds \(v\) to some vector, so \(v\in W\). Moreover
\[
               W\cap X_v=\{z\in W:\beta(z,v)=0\}.                        \tag{1}
\]
Indeed for \(z=(t-1)p\) this last condition is \((p,v)=0\). Such differences lie in \(X_v\), and a difference at a dual vector lies outside \(X_v\) by the parameter isomorphism of [Tensor §2](Tensor.md). The action of \(D_v\) on (1) consists of all additions of multiples of \(v\) with \(v\) fixed, by restriction from \(X_v\).

If \(P\) is totally isotropic for \(\beta\), the sum of any distinct two points belongs to \(I\) by these additions. Thus \(I=P^\#\), and the additions give the full linear group and the image orders stated. If \(P\) is not totally isotropic, take \(v,u\in I\) with \(\beta(v,u)=1\). Write \(J=\langle v,u\rangle^{\perp_\beta}\) inside \(W\). All members of the image \(L_v\) of \(D_v\) on \(W\) have the following form in the symplectic space:
\[
   n_v(a,\epsilon) v=v,\quad n_v(a,\epsilon)u=u+a+\epsilon v,\quad
   n_v(a,\epsilon)b=b+\beta(b,a)v\quad(b\in J).
\]
Here \(a\in J\), \(\epsilon\in\mathbf F_2\). This follows from (1) and pairing with the image of \(u\). Every \(a\) occurs. The multiplication law is
\[
         (a,\epsilon)(b,\delta)=(a+b,\epsilon+\delta+\beta(a,b)).
\]
Thus either \(L_v\) is this whole elementary group or it consists of the maps \(n_v(a,q_v(a))\) for a quadratic form \(q_v\) on \(J\) with polar form \(\beta|_J\). In this latter case the form on \(v^{\perp_\beta}/\langle v\rangle\) is intrinsic. Replacing the partner \(u\) changes the representative \(a\) of the image parameter in \(J\) by a multiple of \(v\), but the coefficient is recovered as \(\beta(n_v(a,\epsilon)u,u)\). Pairing with any new partner \(u+b+c v\) gives the same value by the formula. Hence this form is preserved by the stabilizer of \(v\) in \(R\).

Already \(P=W\), since \(u\) and \(v\) are in \(P\), and the translates of \(u\) give every parameter modulo their span. The parameters and the choice between the two image sizes can also be computed from the original cubic:
\[
 \begin{split}
       m-2 &= \operatorname{rank}\tau_v(t,-,-),\\
       \beta(s z,z) &= f_v(t+s)+f_v(s)
                \qquad(s\in D_v,\ z=(t-1)e,\ (v,e)=1).
 \end{split}                                                              \tag{2}
\]
Indeed \(\beta(sz,z)=(s(t-1)e,e)\). The parameter of \(s\) in \(v^{\perp_\beta}/\langle v\rangle\) is the class of \((s-1)z\), given by \(T(s,t)\) modulo \(v\) by Tensor (2). Thus the full image occurs exactly when the binary difference on the right in (2) is nonzero somewhere in the contraction radical. Here \(t\) is shared, so \(f_v(t)=0\).

## 2. The full image or a common quadratic form

Write \(L_u\) similarly. If \(L_v\) is full, \(v,u\) are in the same orbit. Indeed choose \(a\) for which \(n_u(a,1)\) belongs to \(L_u\), possible since a quadratic form with nonzero polar form is nonzero somewhere. The element
\[
                         n_v(a,1)n_u(a,1)n_v(a,1)
\]
interchanges \(v,u\) and induces the symplectic transvection of \(J\) at \(a\), by substitution. Thus \(L_u\) too is full. The orbit now includes all vectors pairing to one with \(v\), via \(L_v\). Each vector \(p\ne0,v\) perpendicular to \(v\) has a common dual with \(v\) by linear algebra. Acting at that dual gives \(p\) as well. The action contains every symplectic transvection, since it contains \(n_v(0,1)\) at each point, so is the full symplectic group by pair alignment as in [Tori §4](../../B8/Tori.md#L87).

Suppose both images have quadratic forms. A parameter \(a\) of norm one for both gives the same interchange. Its transvection on \(J\) preserves \(q_v\) because \(q_v(a)=1\). Equivariance of the intrinsic forms then implies \(q_v=q_u\). If \(m\ge6\), such a parameter always exists. The two forms differ by a linear functional. On its kernel they agree, and the polar rank there is at least \(m-4\ge2\), so the restriction is nonzero. In dimension \(m=4\) a failure of this argument requires two different hyperbolic forms on \(J\), with different unique norm-one vectors.

For equal forms write
\[
                 Q(\lambda v+b+\mu u)=\lambda\mu+q_v(b)\qquad (b\in J).
\]
Then \(L_v,L_u\) preserve \(Q\). The group generated by these two images is \(\Omega(W,Q)\) and is transitive on the nonzero \(Q\)-singular vectors. Here and below \(\Omega\) means the difference-rank-even subgroup.

To see transitivity, they interchange \(v,u\) as above and \(L_v\) gives every singular dual of \(v\). A nonzero singular vector different from and perpendicular to \(v\) has a common singular dual with it, obtained by correcting a dual by \(v\). This proves the assertion as in the symplectic case. Thus every orthogonal shear at a singular point is present by conjugation. In dimension at least six this gives the even subgroup by the two-symmetry argument of [Natural §1](Natural.md). The generators themselves have even difference rank since each nonidentity one has rank two.

For dimension four and minus type, the five nonzero singular vectors pair to one in every distinct pair. This follows by counting in a hyperbolic plane plus an anisotropic plane and observing that two perpendicular singular vectors would give plus type. They span, by the rank-four matrix of their pairings. Each transposition is realized by the symmetry at the sum of the two points. Thus the full group is \(S_5\) and its even subgroup \(A_5\), generated by the even symmetry products, which again belong to the shear group by the proof of Natural §1. For plus type use the determinant form on binary two-by-two matrices. The nine nonzero singular matrices are the rank-one tensors. Its two families of maximal singular planes are the choices of a fixed left or a fixed right direction, since two independent rank-one matrices sum to rank one exactly when one direction is common. The group preserving the two families individually is \(\mathrm{GL}_2(2)\times\mathrm{GL}_2(2)\) by its action on the grid, with both factors realized. Transpose interchanges the families and has odd difference rank. The common stabilizers of the two directions of a singular tensor in the two factors give its four-element shear group. Indeed both elementary generators fix the tensor and act by adding its multiples on its perpendicular. They have even difference rank. At the two dual points the two pairs of directions differ in both factors, so their groups generate both full factors. This proves the claim in all dimensions.

If \(I\) comprises just the nonzero \(Q\)-singular vectors, we have the orthogonal row. All the point images are conjugate under the orthogonal subgroup just generated, so the group is exactly the indicated one. Otherwise there is a point \(p\in I\) of \(Q\)-norm one. Since \(\Omega(W,Q)\) is transitive on such vectors, \(I=W^\#\). For this transitivity in dimension at least six use [Tori §4](../../B8/Tori.md#L87-L89), correcting parity by a symmetry at the target. For minus four use the ten unordered sums of two of the five singular vectors. For plus four use transitivity on invertible matrices by left multiplication.

The image \(L_p\) cannot be full, since the full case above would give transitivity with every image full. Its intrinsic quadratic form on \(p^{\perp_\beta}/\langle p\rangle\) is invariant under the stabilizer of \(p\) in \(\Omega(W,Q)\). But that stabilizer induces the full symplectic group. Every nonzero quotient vector has a unique norm-one representative \(c\), and the product of the two symmetries at \(p,c\) is even, fixes \(p\), and induces the required transvection. The only possible invariant form is constant one off zero, by transitivity and the prescribed nonzero polar form. In dimension at least four this fails the polarization identity on two independent perpendicular vectors. Thus \(m=4\) and the intrinsic form at \(p\) is anisotropic. To see also that the whole group is transitive on \(W^\#\), choose a \(Q\)-singular vector \(z\) dual to \(p\), available since singular vectors span. The two intrinsic plane forms at \(p,z\) share a norm-one vector because the first is anisotropic. The interchange in §2 puts \(p,z\) in the same orbit. Thus all images have anisotropic forms.

## 3. The two four-dimensional exceptions

Model the symplectic four-space by the even subsets of six letters, with symmetric difference, modulo complementation, and with pairing the parity of intersection. The parity subspace has the all-ones vector as its polar radical, giving the required nonsingular quotient. Nonzero vectors are the fifteen unordered pairs. The six-letter symmetric group acts faithfully, and is the full symplectic group since the number of ordered symplectic bases is \(15\cdot 8\cdot3\cdot2=720\).

At \(v=12\), the full eight-element group of §1 is
\[
                  \langle(12)\rangle\times
                 \{1,(34)(56),(35)(46),(36)(45)\}.
\]
Indeed these fix the pair and add multiples of it on its perpendicular. The first factor is the transvection at \(12\). An order-four complement is the graph of a homomorphism from the second factor to the first. The zero homomorphism gives the anisotropic form. Each of its nonidentity elements sends \(u=13\) to a different pair with first letter \(1\), so the pairing with \(u\) is one. A nonzero homomorphism marks the partition of the remaining four letters given by the unique nonidentity double transposition in its kernel. If that partition is \(3a\mid bc\), the unique norm-one parameter in the common perpendicular of \(12,13\) is \(bc\). Indeed the parameter for that element is \(1a+13+12=bc\) in the quotient. The other two elements include the flip \((12)\), giving value zero.

If all the images have anisotropic forms and \(I=W^\#\), they generate \(A_6\). Each consists of the double transpositions on the four remaining letters together with the identity. Every double transposition occurs and they generate all three-cycles by cancellation of a common transposition. This proves the fourth row.

It remains to treat two different hyperbolic forms in §2, hence two distinct marked parameters in the three-element common perpendicular. Relabel to take \(v=12,\ u=13\), with marked partitions \(34\mid56,\ 25\mid46\), respectively. This is possible by permuting \(4,5,6\). The subgroups are
\[
 \begin{aligned}
 L_v&=\{1,(34)(56),(12)(35)(46),(12)(36)(45)\},\\
 L_u&=\{1,(25)(46),(13)(24)(56),(13)(26)(45)\}.
 \end{aligned}
\]
They are transitive together on the fifteen pairs. Starting at \(12\), the second subgroup gives \(12,15,34,36\). The first adds \(16,23,24,56,45\). From \(16\) the second gives \(14,35\). The first applied to \(14,35\) adds \(13,26,25,46\). Thus \(I=W^\#\), with all its marked partitions equivariant for \(R/N\).

Attach to each pair the perfect matching made of itself and its two marked complementary pairs. The three pairs of any such matching have the same matching. In fact if the three are \(e,f,g\), the double transposition flipping \(f,g\) separately, fixing the two letters of \(e\), belongs to \(L_e\) and fixes \(f\) as a pair. It must preserve the matching attached to \(f\). On the remaining four letters the only invariant partition into pairs is \(e,g\). The same applies to \(g\). Thus the fifteen pairs are partitioned into five matchings.

The induced action on the five matchings is faithful. The kernel acts freely on the six letters, since fixing one letter and all matchings fixes its five partners. Its order divides six. An involution in the kernel would be three transpositions, fixing only three pairs, but it would fix at least one pair in each of the five matchings. An element of order three would be two three-cycles. Each invariant matching would be an orbit of three pairs, necessarily crossing the two cycles, and there are only nine crossing pairs. Hence the kernel is trivial.

The order of the action on the five matchings is divisible by 15 and by 4, by transitivity on pairs and the point group. The image contains a transposition. Indeed \((12)(35)(46)\) fixes as pairs \(12,35,46\), which belong to three distinct matchings. If two shared a matching, that matching would have to contain all three, contrary to the marking at \(12\). Thus this nonidentity involution fixes at least three matchings and must transpose the remaining two. A subgroup of order 60 in \(S_5\) is normal of index two and cannot contain a transposition, since the transpositions are conjugate and generate \(S_5\). The image therefore has order 120. This proves the last row.

## 4. Interface, tests and remaining obligations

The definitions of \(R,N,P\) agree with [the pinned definitions of the generated group and its module](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S4Defs.lean#L155-L180) because the points form a single \(\Gamma\)-orbit and \(D_v\) depends only on \(v\). I checked the [five alternatives](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S4FiveMain.lean#L49-L121) and the [later dispatch](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LargeExtraspecial/S14Five.lean#L41-L90). The transvections without the pole flip in the four-dimensional anisotropic case are excluded because every nonidentity parameter has norm one. In the hyperbolic case a nonidentity element with zero flip coefficient exists. The actions are transitive and generated by the conjugates of a single point image, as required there. The elementary identification of the final action with a faithful \(S_5\) on matchings is additional to those requirements.

The proof does not identify \(R\) from its image \(R/N\). In particular no splitting, extraspecial structure, or order of \(N\) is assumed. Also \(\beta\) is a pairing **on** the difference space, entirely different from the original pairing, which is zero there. The initial \(P\) can be proper in \(W\) in the linear row. In the common-form case generation of the even orthogonal subgroup alone does not exclude additional points. The stabilizer at a norm-one point is needed before concluding the table.

The local inputs include [Overlap](Overlap.md), SHA-256 **46F43A0DE298A9844AEF4EC30E3F9A7C6BD88D430AB2A63205B56C94E3F6A23D**, [Tensor](Tensor.md), **D1235ADEF861C13082F1A0695BF2B76F9968B3E88B56B2CBBA7EFE51DFDCD272**, and [Natural](Natural.md), **7DEAB251B6FC97913450334FF5922B367E125FFA267621BA3095971C35B997DF**. The exceptional actions were checked by the displayed short orbit and matching arguments, with no large enumeration or external classification.
