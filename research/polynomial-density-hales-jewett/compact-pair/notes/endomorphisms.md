# CP-N2. Alternative transfer tests in prime characteristic

17 December 2026. Edited mathematical extract of independent research. Optional arguments outside the proof chain. This records what extra conclusions might hold if a smaller module or quotient were needed. The actual need for [the joint lemma](../drafts/01/diagonal.tex) is weaker.

## Approximate endomorphisms

Let $H$ be a finite vector space over $\mathbb F_p$ with perfect symmetric form $B$. Fix the coefficient support $a_*+S$ and polar $b$ of a pure wave. Let $M$ be an endomorphism of $H$, with $B$-adjoint $M^\dagger$. Suppose for a subsequence of good finite data there is $S'\le S$ of bounded index such that $M S',M^\dagger S'\le S$ and
\[
                   b(Mx,y)=b(x,M^\dagger y)\quad(x,y\in S').
\]
The polar contribution of any edge matrix $C$ cancels in this equation. On two copies use
\[
 T=\begin{pmatrix}0&M\\M^\dagger&0\end{pmatrix},
 \qquad E=T(H\oplus H),\qquad S_T=T(S'\oplus S').
\]
This endomorphism is self-adjoint. Define $B_T(Tx,Ty)=B^{\oplus2}(Tx,y)$ on $E$, and $b_T(Ts,Tu)=b^{\oplus2}(Ts,u)$ on $S_T$. Both are well defined by the adjoint equations, and $B_T$ is nondegenerate. The radical of $b_T+(B_T)_C$ is measured by testing $Ts$ against $S'\oplus S'$. Extending the tests to $S\oplus S$ loses a factor at most $[S:S']^2$ on the size. The resulting bound is
\[
      I_T(C)\le [S:S']^2 J_{\ker M^\dagger}(C)J_{\ker M}(C).
\]
If $M\ne0$ and both kernels are nonisotropic, partial flatness makes the two factors tend to one in probability. High moments on the positive-$R$ event give uniform integrability at each fixed order. The frequent-generation property for $S$ used in `cp:force` passes to $S'\oplus S'$ by bounded index and then to $S_T$ by the quotient. The lower radical moments in `en:rad` grow faster than any fixed exponential in the moment order. This contradicts the displayed bound on suitable deterministic tables obtained by the same union-bound selection as `cp:force`. In particular the two kernels cannot both have dimension exceeding half that of $H$.

One source of the hypothesis is a self-adjoint extension $Q$ of the $h$-polar for which $[Q,M]$ has bounded rank. On the support direction $L=D(C)^\perp$, $s=-Qu$ solves $b_C(s,z)=[u,z]$ on $S$. Restrict $u$ to the bounded-codimension subspace on which $u,Mu,M^\dagger u\in L$ and both commutators vanish. The image in $S$ has bounded codimension since $L$ parametrizes all solutions modulo $D(C)$. This uses a fixed bound on the support codimension. Then the adjoint identity follows by testing two such solutions. If only bounded rank *modulo block diagonal* is known, the commutator argument alone does not supply this bounded-codimension statement.

## Rectangular variant

Suppose a simple nonzero module $W\le H$ for the joint algebra in a particular word component is given, with nonzero action. The diagonal lemma implies $Q(W^n)\subseteq W^n$ modulo bounded rank. Consider
\[
 V=\pi_W S\subseteq(\widehat W)^n,\qquad
 S'=\{s\in S\cap W^n:b(s,z)=0
                        \text{ for every }z\in S\cap(W^\perp)^n\}.
\]
For $s\in S'$ set $b'(s,\pi_Wz)=b(s,z)$. This is well defined. The equation $b_C(-Qu,z)=[u,z]$ on all of $S$ for $u\in W^n$ in a subspace of bounded codimension gives $-Qu\in S'$ there. Its kernel there has dimension at most $n\dim W-\dim V$. Thus $\dim S'\ge\dim V-O(1)$. The kernel of $s\mapsto b'(s,\cdot)+(Cs,\cdot)$ on $S'$ is exactly $D(C)\cap W^n$.

If $S'$ has the frequent-generation property in $W$ for one row, the rectangular analogue of the *first* moment in `en:rad` suffices. For good $s$ the random-edge density calculation gives
\[
   \Pr_C(s\text{ belongs to this kernel})
    =|V|^{-1}\!\left(\sum_{\substack{T:W\to\widehat W\ \mathrm{skew}\\
                                      Ts\in V}}
                 \mathrm e(b'(s,Ts))+o(1)\right)
\]
using normalized $\mathbb F_p$ characters. Identify $W$ with its dual by any perfect symmetric form solely for applying the density calculation. As in `en:rad` the sum is nonnegative. For each $T$, pass to a subsequence deciding bounded index or divergence of $[S':\{s:Ts\in V\}]$. On the common bounded-index restriction for the first alternatives, classify the ranks of the polar forms of $s\mapsto b'(s,Ts)$ the same way. On a further bounded-index subspace the bounded alternatives vanish, by passing to their radicals and the kernels of the resulting linear functions. The others have exponential mean tending to zero by differencing. The contribution $T=0$ is one. Thus the mean of the parenthesized expression on all rows is bounded below, even after deleting a sufficiently small bad fraction. The good rows are **nonzero**. With $|S'|/|V|$ bounded below, this gives $\liminf\E_C(J_{W^\perp}-1)>0$. It would force $W^\perp$ isotropic by the partial flatness test.

To prove the needed row property one can seek growing prefix ranks on the projected images of the good $-Q(W^n)$ vectors, using the positive action of the simple algebra on every functional of $W$. Full tests over a jointly thinned system would require preserving these lower bounds when choosing the deterministic $S'$ and a conditioning event where the rank defects are bounded. This is a possible refinement, **not** a premise or a claimed conclusion of the manuscript.

