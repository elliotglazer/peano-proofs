# Odd ranks only in an escaping local

Here is a sharpening of [Theorem U](Unique.md), for applications outside the global quasithin setting. Keep its hypotheses of simplicity, $K_C(G)$, characteristic two of all entire 2-locals, binary rank at least three and no strongly embedded subgroup. Drop $e(G)\le2$. Let $T$ be Sylow and suppose the maximal 2-local $M$ over $T$ is unique.

**Theorem U2.** There exists a nonidentity $P\le T$ with $J\le N_G(P)$ as in Unique §2 and, writing $S$ for the witness there,

$$
 \begin{gathered}
  S\in{\rm Syl}_2(N_G(P)),\quad N_T(P)=S<T,\quad N_G(P)\not\le M,
  \qquad P=O_2(J)=O_2(N_G(P)),\\
  \text{some odd prime }r\text{ has }r_r(J)\ge3 .
 \end{gathered}
$$

Here $r_r$ denotes elementary abelian rank at $r$. Thus the same rank conclusion holds in $N_G(P)$ and in a maximal 2-local escaping $M$ with a Sylow subgroup contained in $T$. No odd rank hypothesis on $M$ is needed.

**Proof.** The maximal intersection and greatest confining witness arguments of Unique §2 use no odd rank test. They give an escaping maximal local $H$ with Sylow $S\le T$ and a minimal $J\le H$ over $S$ escaping $M$. With $P=O_2(J)$ we obtain $S\in{\rm Syl}_2(N_G(P))$ and $N_T(P)=S$ by (U2) there. Since $J\le N_G(P)$ and $O_2(N_G(P))\le S\le J$, the cores agree.

Suppose every elementary odd rank in $J$ were at most two. Every application of that condition in the proof of U is now available. The elementary ranks bound those in $D=J/P$ because Sylows at odd primes lift over $P$. The sectional bound three in [B6 Lemma 2](../../B6/B6.md) applies to subsequent quotients. These are exactly the rank inputs for the solvable action, socle, central-kernel and indexed simple-factor arguments of Unique §§3–4. The same bounds at $J$ supply any further tests on its own subquotients. The later production arguments use its binary action and the maximality property for escaping normalizers. The contradiction for paired or deleted blocks uses the binary core in such a normalizer, never its odd rank.

In particular in the single natural case [Fusion](../../B6/Fusion.md) §1 uses characteristic two in $M$ to prove $M=N_G(UV)$. The later use of characteristic two in the centralizer of a nonidentity element in $Z(L)$ in §2 is at an escaping 2-local. The odd-order calculations in §§4–6 are a coset count and a complement argument over a normal binary Sylow subgroup, independent of odd rank. Thus the contradiction of U applies with no rank condition outside $J$, proving the assertion.

The rank conclusion is an existence statement at this specific escaping normalizer. It does not assert that $M\cap N_G(P)$ has order divisible by three, or impose any such condition in selecting $P$. A criterion restricted to escaping locals with a 3-element in the intersection needs a further argument for the other possibility. No additional arithmetic or catalogue assumptions enter U2.
