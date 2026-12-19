# Two fixed-group quotients at the four matched planes

## M1. Statement

Use [K1–K3](TwoCrossing.md) with $q\equiv3,5\bmod8$ and assume
$q\ge11$. Then $\Delta_0=\varnothing$. Consequently K2 supplies
a reciprocal internal grid. By [J1–J6](TwoGrid.md),
[T12 09](../T12/09-GridCompletion.md) and
[T08 G](../T08/05-Reciprocal.md), [H](../T08/06-Pairs.md)
this contradicts the ambient singleton hypotheses. The generation
hypothesis on the inner four there is satisfied by
[LineFour §2](../../HighRank/standard/LineFour.md), as is the
one used below.

This proof branches from K3. It uses neither K4–K10 nor a
description of the unmarked centralizer. Its key inputs are
the perfect simple quotient, generation by a four of fixed
groups and [FixedCharacters §1 (2)](../../HighRank/lifting/FixedCharacters.md).
It is important to remove the outer projection before treating
the cyclic torus quotient.

## M2. The common kernel test

Suppose $\Delta_0\ne\varnothing$ and take the four-space $V$
of K3. Choose distinct matched planes $E,F$ there, so
$V=E\times F$, and $t\in E^\#$. The unmarked plane $A$ is the
inner four on either side. Thus
$$
 \begin{gathered}
   E\le R_t,\quad A\le K_t,\quad \alpha_t(F)=\alpha_t(A),\\
   F\le R_f,\quad A\le K_f,\quad \alpha_f(E)=\alpha_f(A)
                         \qquad(f\in F^\#).
 \end{gathered}                                                  \tag{1}
$$
All displayed image fours are inner. We continue to use the
full preimages for $K_i$.

One has
$$
                      K_t=\langle C_{K_t}(f):f\in F^\#\rangle .   \tag{2}
$$
Indeed projection to $M_t$ gives the corresponding fixed groups
by parity on the odd fibres. Their generation follows from
LineFour §2. The centralizer of one inner involution is maximal
there, and another is distinct by the central involution of
the dihedral group of order $q-\eta$. The right side contains
$B_t$ as well, by coprime four generation on $B_t$.

Let $P\le B_t$ be normal in $K_t$ and normalized by $V$.
For each $f\in F^\#$ take one of the following kernels on
$P_f=C_P(f)$, using the same choice throughout the plane.
$$
 \begin{aligned}
      L_f^{\rm out}&=\ker(P_f\longrightarrow
                               \operatorname{Out}(M_f)),\\
      L_f^{\rm act}&=\ker(P_f\xrightarrow{\alpha_f}
                               \operatorname{Aut}(M_f)).
 \end{aligned}                                                  \tag{3}
$$
Suppose the chosen images are abelian. Then there is a subgroup
$P_1\triangleleft K_t$, normalized by $V$, with
$$
  P/P_1\simeq P_f/L_f,\qquad
  P_1\cap P_f=L_f,\qquad P_1=L_f[P,f]
                             \quad(f\in F^\#).                   \tag{4}
$$
Indeed $F$ acts trivially on each image since $F\le R_f$.
On $C_P(F)$ the kernels coincide by (C1). For the outer kernels
this uses the identification of the actions in the common
centralizer, hence of inner membership, established in
[T08 C §2](../T08/04-Singleton.md). It does not require that
an odd element inducing an inner automorphism belong to $K_f$.
Thus FixedCharacters gives (4) and normality in $P$.
The formula $L_f[P,f]$ shows normalization by $V$ and also by
$C_{K_t}(f)$ since $P$ is normal in $K_t$ and the respective
kernels of the two actions on $H_f$ are normal there.
Now use (2) for normality in $K_t$.

Whenever $P/P_1$ is cyclic, every involution of $K_t$ acts
trivially on it. In fact its automorphism group is abelian,
whereas $K_t$ has odd abelianization since $B_t$ is odd and
$M_t$ perfect. This argument requires no centrality of $B_t$.

## M3. The two applications

First apply (3)–(4) with $P=B_t$ and the outer kernels. The
outer images are cyclic since $P_f$ has odd order, and the
determinant and field description of the projective automorphisms
leaves only the cyclic field projection at odd order. Call the
resulting $P_1$ here $U$. Thus
$$
  [B_t,b]\le U\quad (b\in A),\qquad
  \alpha_f(C_U(f))\le\operatorname{Inn}(M_f)
                                       \quad (f\in F^\#).        \tag{5}
$$
Now take $P=U$ with the action kernels. Each image is a subgroup
of the inner centralizer of $\alpha_f(t)$, by (5). It is odd,
so lies in the cyclic odd rotation subgroup of this dihedral
group, of order
$$
                   m=(q-\eta)/4>1,\qquad \eta=\pm1,\quad
                                      q\equiv\eta\bmod4 .       \tag{6}
$$
Thus the second use of (4) gives a cyclic quotient $U/U_1$
centralized by every $b\in A$. In particular
$$
                    \alpha_f([C_U(f),b])=1
                                 \quad(f\in F^\#,\ b\in A).      \tag{7}
$$

Fix $f\in F^\#$ and choose $b\in A^\#$ with
$\alpha_f(b)\ne\alpha_f(t)$. The two images are different
commuting inner involutions, so $\alpha_f(b)$ is a reflection
in the dihedral centralizer of $\alpha_f(t)$ and inverts the
rotations. Choose a generator of the group (6) in $M_f$.
It is fixed by $F\langle t\rangle$ by (1), so has a lift
$$
                        g\in C_{K_f}(F\langle t\rangle)
$$
by parity on its odd fibre. At $t$, $\alpha_t(g)$ centralizes
$\alpha_t(F)$ and therefore $\alpha_t(b)$. Since $b\in K_t$
we have $[g,b]\in K_t\cap R_t=B_t$. It also centralizes $f$.
Consequently
$$
                  h=[[g,b],b]\in C_U(f)
$$
by (5). At $f$ each of the two displacements raises the rotation
to the power $-2$. The image of $h$ is still a generator of the
odd rotation group. One further displacement gives
$\alpha_f([h,b])\ne1$, contradicting (7). This proves M1.

The chosen quotient groups in (3) are images of explicit common
centralizers. Both applications of FixedCharacters use only
the finite lower central series and Fitting induction in its
§§2–3, the equal-kernel comparisons in (C1), and odd-order
solubility from Part I. There are four matched planes, three
fixed groups in each application and three displayed
displacements. The subgroup computations, projective operations
and the two uses of (2) are therefore uniform in $I\Sigma_1$.
No assertion that an odd field group itself acts trivially on
the rotation torus is used.
