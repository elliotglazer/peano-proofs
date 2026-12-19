# Part VI. Statements and conventions

## A1. The classification on abelian Sylow input

[Theorem 1.1](chapters/01-reduction.tex#L29) is one assertion in IΣ₁, uniform in the table size, group law, chosen Sylow subgroup and all auxiliary input codes. Let $G$ be a finite nonabelian simple group and let $P$ be an abelian Sylow 2-subgroup of $G$. Then $P$ is elementary abelian of rank $d\ge2$. The conclusion includes an accepting answer $C(G)$ for the [indexed catalogue](../../releases/cfsg-v2.0.0/cfsg.tex#L446-L590).

| Rank | Group | Parameters | Answer |
| --- | --- | --- | --- |
| $2$ | $\mathrm{PSL}_2(q)$ | $q=p^f\ge5$ odd, $q\equiv3,5\pmod8$ | At $q=5$ use the alternating group of degree five, tag 1. Otherwise use tag 2, index $(0,1,p,f)$. |
| $d\ge3$ | $\mathrm{PSL}_2(2^d)$ | $d$ is the rank | Tag 2, index $(0,1,2,d)$. |
| $3$ | $J_1$ | Order $175560$ | Tag 3, zero-based index 5, with the signed-word data. |
| $3$ | $^2G_2(3^f)$ | $f\ge3$ odd | Tag 2, index $(14,0,3,f)$. |

The first two rows require a list giving the isomorphism in input order. The small Ree row uses the actual labels of the derived central quotient of the matrix group. The Janko row requires generator images, a representative word for each label and derivations for the four signed transitions from each label. These are existence claims with finite constructions. No small bound on the expanded word lists or efficient recognition algorithm is claimed.

## A2. Recognition from one centralizer

[Theorem 1.2](chapters/01-reduction.tex#L53) takes a finite nonabelian simple $G$ and an involution $t$. Assume only that $C_G(t)$ is nonsoluble and has a Sylow 2-subgroup $E$ elementary abelian of order eight. An odd normal subgroup of the centralizer is allowed at entry. Then $E$ is Sylow in $G$, there is one class of involutions and $C_G(t)=\langle t\rangle\times L$, with $L\simeq\mathrm{PSL}_2(q)$. Either $q=5$ and $G\simeq J_1$, or $q=3^f$ with $f\ge3$ odd and $G\simeq {}^2G_2(q)$ of order $q^3(q-1)(q^3+1)$. Both kinds of input occur.

## Arithmetic interpretation

Use the [table and rank tests](../../releases/cfsg-v2.0.0/cfsg.tex#L370-L429). For a passing triple $(n,b,c)$, cell $j$ is the remainder of $b$ modulo $1+(j+1)c$. The first $n^2$ cells give the original multiplication law with identity zero. For each nonzero $a$, a predecessor of lower rank expresses a nonidentity label as a product by a conjugate of $a$. A least missing rank contradicts normality. Row zero is unused. Conversely the directed distances in the simple table supply these ranks. For a table initially labelled differently, normalize the identity and transport the answer back.

Section pairs $D\triangleleft U\le G$ number at most $3^n$. The first induction tests [Proposition 1.3](chapters/01-reduction.tex#L103) for every eligible marked coset table of order at most $h$, for $0\le h\le n$. For a section of order $k$ the field size is at most $k$ and no isomorphism search takes more than $k^k$ candidate maps per table pair. The second descent in [Chapter 23](chapters/23-subfield.tex) takes the least order of a simple section with a specified nontrivial field image. Both are searches on bounded finite data. A general decision procedure for word derivations never enters either test.

## Scope and distribution

The [companion results](INPUTS.md) are internal proofs. There is no further classification premise on any proper simple section. The hypotheses of the intermediate character realization result in Chapter 15 are discharged in the application at eleven. The cited historical treatments of the Janko and Ree groups are comparisons. The [calculations](COMPUTATIONS.md) use exact integers and finite-field operations. The proofs are informal and their [verification record](EDITION.md) gives the scope of author checking.

Release `abelian-sylow-v1.0.0` contains the [paper and TeX](../../releases/abelian-sylow-v1.0.0/README.md). The [working material](RESEARCH.md), computations and hash inventories are distributed in the same public repository. This paper treats A1 and A2. No extension to arbitrary simple groups is asserted here.
