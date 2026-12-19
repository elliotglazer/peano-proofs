# Removing abelian odd cores without a lifted first component

## 1. Statement and projection

Retain [Quaternion](Quaternion.md) with $r=3$, $q>5$. In this
note we assume $O_i$ **abelian**, with no assumption on the
action of either factor. Then $O_i=1$.

Use $D=C_G(E)$ for an inner $E=\langle i,j\rangle$, and write
$R_i=C_{O_i}(j)$, with the analogous notation at $j$.
The projection of $R_i$ to $X_j=H_j/O_j$ is cyclic of odd
order inside the first special linear torus at $j$. Indeed
each Sylow subgroup of $R_i$ is normal in $D$. The proof in
[InnerSocle §2](InnerSocle.md) excludes a field projection
for it, since a nonidentity field image of a $p$-group has
an element of order $p$ and the image centralizes the part
of the torus prime to $p$. The determinant image is trivial.
The second inner projection centralizes a double transposition
in $A_4$, so is trivial by oddness. The claim now follows from
centralization of $iO_j$ inside the first special linear group.
In particular $R_i/(R_i\cap R_j)$ and $R_j/(R_i\cap R_j)$
are cyclic.

## 2. The kernel of the action on a primary subgroup

For an odd prime $p$ with $P_i=O_p(O_i)\ne1$, call the first
side active on $P_i$ if its special linear group acts
nontrivially there. This is defined since $O_i$ is abelian,
and $i$ acts trivially so the action of that side factors
through $L=\mathrm{PSL}_2(q)$. We claim that in the active
case
$$
                     C_{P_i}(j)\le P_j.                 \tag{1}
$$
If not, choose $t\in C_{P_i}(j)$ with image of order $p$
at the first projective factor at $j$. This is possible by
§1, taking a power if needed. The two abelian groups $R_i,R_j$
are normal in $D$. The commutator map $a\mapsto[a,t]$ on
$R_j$ is a homomorphism, and is trivial on $R_i\cap R_j$.
Hence $[R_j,t]$ is cyclic. Set $V=P_j/pP_j$ in additive
notation. On $V$ the action of $t$ is precisely that of its
first projective coordinate $c$ since the second projection
is trivial and $O_j$ centralizes $P_j$. The image of $i$ on
the two projective factors is $(a,b)$, an involution on each.
Here $a\in L$ and $b$ is a double transposition in $A_4$.
Since fixed points lift through the odd kernel, we have
$$
                 \dim [C_V(ab),c]\le1.                 \tag{2}
$$
The two factors act by commuting groups.

To check the effect of $b$, restrict first to the fixed
space $C_V(b)$, invariant under $L$. On it $ab$ acts as $a$,
so (2) and [SimpleAxis §3](SimpleAxis.md) force $L$ to act
trivially on this fixed space. Conjugating by the second
factor gives the same for all three doubles. Their three
fixed spaces generate $V$ by four generation. Thus $L$
acts trivially on $V$ and on $P_j$, since the kernel of
the action of $\operatorname{Aut}(P_j)$ on its Frattini
quotient is a $p$-group and $L$ is perfect. This contradicts
activity transported to $j$, proving (1).

## 3. Completion

Assume some $P_i$ is active and transport it at every point.
Equation (1) supplies balance on every all-inner eight $A$.
By [OddSpan](../../B4/OddSpan.md) the group
$W=\langle P_i:i\in A^\#\rangle$ is odd and is generated
by the values on any one line in $A$, by four generation
and (1). Consequently $N_G(A)$ and $N_G(E)$ for each line
in $A$ normalize $W$.

For a fixed $i\in A^\#$, the three $C_G(E)$ through $i$
generate a subgroup containing $O_i$, by four generation
applied to $O_i$. Its image in $X_i$ contains the first
special linear factor. Indeed the centralizers map onto
the corresponding centralizers by odd lifting, and the
three odd tori there generate the first factor by
[Three §3](Three.md). The graph adjustment in that section
is also entirely in $X_i$ followed by Sylow lifting.
It shows that adjoining $N_{H_i}(A)$ gives $H_i$.
Now the inner graph is connected as in Three §3 and $W$
would be normal in $G$. This is impossible.

Thus the first factor acts trivially on every $P_i$,
and hence on $O_i$. In its full preimage the odd kernel
is central, and the last derived group is perfect over
the special linear group with central odd kernel. This
kernel is trivial by [Quaternion §2](../../B5/Quaternion.md),
since $q\ne9$ by the common 2-part condition at $r=3$.
We now have the actual first lift and [Three](Three.md)
applies.

The use of an abelian core is substantial here. It permits
both actions through $X_i$ and makes the commutator in §2
factor through a cyclic quotient. No reduction from a
general soluble core to this hypothesis is assumed.
