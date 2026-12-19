# An alternative ending for the intrinsic double-cover argument

Use the source pin and the suffixes for `Solomon75` in
[T07 S1–S2](../T07/Solomon.md). This is the unrestricted
`Solomon2AnInput` of CC `GSThmBInputs` 43–50. In particular
OS `HigherRank/BlowUpBC` 14–46 needs it on a **2-component**
$L$ at an involution lying in $L$. Neither standardness of $L$
nor rank one for a centralizer can be assumed at this call.

Keep S2, S5, S6 of T07 and the start of S3 through Lemma 5.5 and
Corollary 5.6, including the strong embedding and Goldschmidt inputs.
We give the central cover comparison and a replacement from that
point in S3 through the end of S4. In particular one can omit the
unbalanced degree-eleven classification from this application.

## 1. The comparison over the specified map

At `GH71Pairing` 97–103 take the given projection $\pi:D\to A_n$
from a perfect double cover, $n\ge8$. Use [T16 H1–H2](../T16.md)
and [Multiplier §§1–2](Multiplier.md). The finite Hopf cover maps
onto $D$ over $\pi$ and both kernels have order two. Thus this
map is an isomorphism over the **specified** alternating group.
The same holds for the derived subgroup of the finite spin
extension $B$ in Multiplier §2. Its central kernel contains $-1$
by the indicated commutator calculation and is an image of the
same order-two multiplier.

Suppose $\pi(x)$ interchanges $a_i,b_i$ for $i=1,2$, all four
letters distinct. Let $\pi(y)=(a_1\,a_2)(b_1\,b_2)$. In $B$ the
element $r_{a_1a_2}r_{b_1b_2}$ lifts $\pi(y)$. Conjugating by
a lift of $\pi(x)$ reverses those factors, hence multiplies it by
$-1$. The calculation allows arbitrary action on the remaining
letters. Every other lift, in particular the one in $B'$
corresponding to $y$, differs by a central element. This gives
$[x,y]\ne1$ in $D$ and replaces the two Hopf maps and the
rational algebra in `GH71Pairing` 104–179. In the application
at 258ff. every noncentral involution has at least two such
pairs. Multiplication by the central involution acts freely on
its class by this calculation. Its class size is even, so it
cannot centralize a Sylow 2-subgroup.

## 2. The centralizer at the maximal witness

Let $X$ be the simple nonabelian marked failure of T07 S2 in
`HypA`. In `Ys04Assembly` 19–22 retain `hF`, `hN`, the
construction of `Sec5Data` in `Sec5FinalAssembly` 20–32, and
the proofs through `lemma57_of_certificate`. For this witness
$n,z,Z,S$ we have `Sec5One` and $Z=\langle z\rangle$
by `Sec5Final` 103–104. Use the conclusion at 106 directly.
Line 105 is unnecessary for that conclusion. In particular
we use Lemma 5.7 also when $n\ge12$.

Here is the verification at the extra degrees in `Sec5QAsm`
150–163. Use the pair $z,s$ of lines 62ff. and work at the
interchanged endpoint. By `Sec5QMod` 84–95 the even permutation
$\sigma$ acting there, with at most three fixed points,
has $k\ge6$ transpositions. The image subgroup $\bar R$
in `Sec5QPair` 239–276 contains $\sigma$, centralizes it and
is normalized by each flip of two of its $k$ pairs. Every
nonidentity involution in $\bar R$ fixes at most three letters.
These are exactly the hypotheses passed at 254–273.

For such a flip $d$ and $r\in\bar R$, $d d^r$ belongs to
$\bar R$ and flips at most four pairs. A nontrivial product
would fix at least $n-8\ge4$ letters, impossible. Thus $r$
preserves every two-subset of the pairs and hence each pair.
For an involution $r\ne \sigma$ in $\bar R$, both $r$ and
$r\sigma$ would have to flip at least $k-1$ pairs each, though
the two sets are complementary. Also no square in $\bar R$
equals $\sigma$, since a square fixes every moved letter of
$\sigma$. This proves the required `RCore` on all 2-elements
and replaces `Sec5QFive` 178ff. For $8\le n\le11$ keep the
four closed tests of T07 S3, `Sec5QFC` 16–51 and `Sec5QCert`
10–12. The passage from `RCore` at the opposite endpoint
to the centralizer equality is `Sec5QFin` 217–244 in either
case.

## 3. Passage to the projected component

Put $H=C_X(z)=N_X(Z)$, $B=O(H)$, $A=K_0(H)$ at the chosen
degree. By uniqueness, `Sec5QAsm` 35–40 and `Sec5Final` 37–47,
$A$ is normal in $H$, contains $z$, and $A/O(A)$ is a perfect
double cover of $A_n$. Thus $O(A)=A\cap B$, by characteristicity
in one direction and odd normality in the other. Consequently
$M=AB/B$ is a normal quasisimple subgroup of $H/B$.
For $h\in H$ the commutators $[A,h]$ already lie in $A$.
By `Sec5Defs` 18–31 and Lemma 5.7 at 148–155 this gives
$$
 C_{H/B}(M)=(H\cap QOf(A))/B=B\langle z\rangle/B .
$$
This has order two because $B$ is odd. This is the first point
where we use the projected rank-one hypothesis in
[DQ](../../T13/DoubleQuotient.md). DQ §§2–7 apply to the simple
$X$ without any hypothesis on $B$, other components, or
maximality of $A$ in the ambient group. In particular DQ §4
uses the two configurations of elementary abelian eights at
degree eleven to obtain balance before removal of the odd core.

DQ gives a literal identification at index 10 or 22 on $X$.
Use [T29](../T29.md) to obtain the native isomorphism and then
`Sec5FinalAssembly` 49–53, the contradiction `false_of_equiv`
at $z$. This proves the required case of T07 S2 without using
`lemma58`, `AlternatingBalanceData` or any of the three
`Solomon44` inputs from `Sec5FinalAssembly` 34–38.
All additional searches here use finite subgroup masks or
permutations on $n\le n!\le|X|$ letters and the explicit bounds
of Multiplier §2 and DQ §7.
