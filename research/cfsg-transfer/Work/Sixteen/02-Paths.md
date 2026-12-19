# Exclusion by extending paths

Assume the [order-sixteen case](PROJECT.md). Use
[the three neighboring actions](01-Three.md), in particular
(1) and (2). We derive a contradiction. Only §§1–2 of that
note are needed here.

## 1. Labels and extensions

Use the bipartite coset graph of $H$ and $YT$ in
$\langle H,YT\rangle$ of [T19/03 §1](../T19/03-distance.md).
Call the $H$-vertices points and the $YT$-vertices lines.
Both valencies are three. At a point $p$ use the labels
$H(p),P(p),K(p),A(p),Z(p)$ given by conjugation. At a line
$\ell$ use $N(\ell),V(\ell)$ and the full conjugate of $YT$
as stabilizer. The local actions on the incident objects are
the symmetric groups of degree three. Their kernels are
$P(p)$ and $N(\ell)$ respectively. Through a fixed point $p$
the three incident $V$ labels are the inverse images of the
three basis points in $A(p)/Z(p)$. At a line $\ell$ the three
incident $Z$ labels are the three different order-two subgroups
of $V(\ell)$. This follows from the full action on $V$ and
the three incident points with representatives $1,c,c^2$.

A path of $k$ steps means an ordered walk
$$
        p_0,\ell_1,p_1,\ldots,\ell_k,p_k
$$
without immediate reversal, so it uses $2k$ edges. We permit
repetition elsewhere. For $k\ge1$ the four ways to extend at
$p_0$ correspond to the two other lines through $p_0$, and for
each, the two other points of that line. In coordinates
$z,v,x,y$ based at the flag $(p_0,\ell_1)$ these four
extensions are labeled bijectively by
$$
                       x,\quad xz,\quad y,\quad yz.
$$
The label is the nonidentity member of the new point's $Z$.
The correspondence respects the action of the path stabilizer.
The stabilizer here and throughout fixes every vertex of the path.

For a flag $(p,\ell)$ write
$$
      B(p,\ell)=[A(p),N(\ell)]=\langle z,xy\rangle .
$$
For distinct points $p,p'$ on $\ell$ we have
$$
                       B(p,\ell)\cap B(p',\ell)=1           \tag{6}
$$
by [01 (2)](01-Three.md). For the same flag write
$\lambda_{p,\ell}:N(\ell)\to\mathbf F_2$ for the character
defined by $[xy,n]=z^{\lambda_{p,\ell}(n)}$.
This is independent of the two lifts and their order. It is
nonzero by [01 (1)](01-Three.md).

## 2. A shortest pair and the inductive action

By [T19/03 §§1–2](../T19/03-distance.md), take a shortest path
with $[A(p_0),A(p_d)]\ne1$. We have $d\ge2$ by [01 (2)](01-Three.md).
Reverse the path if needed so $A(p_d)$ acts nontrivially on
$A(p_0)/Z(p_0)$. Indeed both endpoint groups normalize one another,
and if they both acted trivially on these quotients their
commutator would lie in the intersection of the two distinct
$Z$ labels. Further, $A(p_d)$ fixes the entire path and belongs
to $N(\ell_1)$ by the backward propagation in T19/03. In detail,
at an interior point the shorter distance gives commutation with
its $A$ group, whence membership in $K$ there. This gives
membership in each incident edge stabilizer and in the adjacent
$N$ groups since their $V$ labels lie in the interior $A$.
The start of this propagation is $A(p_d)\le N(\ell_d)$.
The same propagation in reverse gives
$A(p_0)\le N(\ell_d)$.

We prove the following for $1\le k\le d-1$.

* The group $\langle H,YT\rangle$ is transitive on ordered
  paths of $k$ steps.
* At each such path the stabilizer contains an element with
  $\lambda_{p_0,\ell_1}=1$.
* At each such path the subgroup of its stabilizer centralizing
  $A(p_k)$ is transitive on the four extensions at $p_0$.
  In fact it induces the permutation interchanging $x,xz$
  and simultaneously $y,yz$.

The first two assertions hold for $k=1$ by transitivity on flags,
the symmetric action at the line, and the nonzero character on
$N(\ell_1)$, which fixes all three points of the line.
Assume the first two assertions at $k$. By transitivity it
suffices to prove the third on the initial $k$ steps of the
chosen shortest path. Take $t\in A(p_d)$ acting nontrivially
on $A(p_0)/Z(p_0)$. It fixes the path and centralizes $A(p_k)$
by the shorter distance, and acts by
$$
                    x\mapsto yz^e,\qquad y\mapsto xz^e
$$
for one bit $e$ since it is an involution centralizing $V(\ell_1)$.
Take $a$ in the $k$-step stabilizer with
$\lambda_{p_0,\ell_1}(a)=1$. In particular $a$ normalizes
$A(p_k)$. Its action on $x,y$ is a possible transposition
followed by lifts with different $z$ factors, since it
moves $xy$ by $z$. Consequently $t^a$ has the displayed
action with $e$ replaced by $e+1$. Both $t,t^a$ centralize
$A(p_k)$. Their product switches the two lifts over each
unmarked point. This proves the third assertion.

To advance the first two assertions from $k$ to $k+1$ when
$k<d-1$, apply the third assertion to the reversed $k$-step
path. It gives transitivity on the four continuations at
$p_k$ by elements centralizing $A(p_0)$. This gives path
transitivity. Also, given any particular continuation, the
element $a$ from the second assertion at $k$ sends it to a
continuation at $p_k$. Follow $a$ by a member of the reversed
path stabilizer taking that image back and centralizing
$A(p_0)$. The product fixes the extended path and retains
$\lambda_{p_0,\ell_1}=1$. This completes the induction.

## 3. The contradictory intersection

Apply the third assertion at $k=d-1$ to the subpath from
$p_1$ to $p_d$. The backward extension through $\ell_1$ to
$p_0$ is one of its four extensions. The simultaneous switch
of lifts is induced by an element $b$ centralizing $A(p_d)$,
fixing $\ell_1$, and sending $p_0$ to the third point $p'_0$
on $\ell_1$. But
$$
 1\ne [A(p_0),A(p_d)]\le B(p_0,\ell_1)\cap A(p_d)
$$
since $A(p_d)\le N(\ell_1)$ and $A(p_0)$ normalizes $A(p_d)$.
The commutator group is fixed pointwise by $b$, so belongs
also to $B(p'_0,\ell_1)$. This contradicts (6).

The exclusion applies to the actual group under the stated
hypotheses without assuming $H=C$. There is no surviving
recognition input on this branch.

## 4. Uniformity

For a group table of order $n$ there are at most $2n$ vertices.
The shortest pair and shortest path use the bounded searches in
[T19/03 §4](../T19/03-distance.md#4-verification-scope).
Ordered walks of at most $2n$ edges can be encoded in at most
$(2n+1)^{2n+1}$ possibilities including a termination symbol.
Path action, stabilizer, commutation and character tests are
bounded on these sets and the original table. The induction
in §2 is thus bounded induction in $I\Sigma_1$. No classification
of graph automorphisms or of completions of local amalgams enters.
