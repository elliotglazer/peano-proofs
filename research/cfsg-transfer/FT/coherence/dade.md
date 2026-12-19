# Integrality and the inverse pairing for the Dade map

This lemma is stated for the full data in [IsDadeData](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/DadeData.lean). It uses ordinary character arithmetic and Sylow conjugacy. No assumption on the existence of a coherent map enters.

## 1. The data and the packet count

Let \(L\le G\) be finite and \(S\subset L\setminus\{1\}\) a union of \(L\)-classes. Assume two members of \(S\) conjugate in \(G\) are conjugate in \(L\). For each \(x\in S\) assume
\[
 C_G(x)=H_x\rtimes C_L(x),\qquad
 (|H_x|,|C_L(y)|)=1\quad (x,y\in S).
 \tag{1}
\]
Here \(H_x\) is the normal factor.

Put \(\pi=\bigcup_{x\in S}\pi(C_L(x))\). Every \(x\in S\) is a \(\pi\)-element and \(H_x\) consists of exactly the \(\pi'\)-elements of its centralizer. Indeed the quotient in (1) is a \(\pi\)-group. In particular \(H_{x^l}=H_x^l\) for \(l\in L\).

For any class function \(f\) of \(L\) supported in \(S\), put
\[
 \tau f(g)= f(x)\quad\text{if }g\text{ is conjugate to some }xh,\quad h\in H_x,
\]
and put zero elsewhere. The \(\pi\)-part of \(xh\) equals \(x\), so fusion makes the definition unambiguous. The packet above a single local class of \(x\) has \([G:C_G(x)]|H_x|\) elements. Distinct conjugates of \(x\) have distinct \(\pi\)-parts, and its centralizer normalizes \(H_x\). Its fraction of the ambient group is therefore \(1/|C_L(x)|\). This proves preservation of inner products and of the coefficient at the trivial character. For every ambient class function \(\chi\),
\[
 [\tau f,\chi]_G=\frac{1}{|L|}\sum_{x\in S}f(x)
       \overline{\operatorname{av}_{h\in H_x}\chi(xh)}.
 \tag{2}
\]
The normalized inner product is linear in the first variable. Formula (2) is the inverse pairing used for estimates. On any union of packets with \(H_x=1\), the extension of a function supported there agrees with ordinary induction from \(L\).

## 2. A coset average

Suppose \(x\) normalizes \(U\), and \((|x|,|U|)=1\). Put \(V=C_U(x)\). Then
\[
             \operatorname{av}_{u\in U}\chi(xu)
                 =\operatorname{av}_{v\in V}\chi(xv).
 \tag{3}
\]
In \(U\rtimes\langle x\rangle\), the part \(y\) of any \(xu\) supported on the primes of \(m=|x|\) projects to \(x\) and has order \(m\). Every such \(y\) is \(U\)-conjugate to \(x\). For a direct proof induct on \(m\), with \(m=1\) clear. Choose a prime \(r\mid m\). In \(U\rtimes\langle x^r\rangle\) first conjugate \(y^r\) to \(x^r\) by induction. Now \(y\in C_U(x^r)\rtimes\langle x\rangle\) because it commutes with its \(r\)-th power. Modulo the central subgroup \(\langle x^r\rangle\), the images of \(\langle y\rangle,\langle x\rangle\) are Sylow \(r\)-subgroups. A conjugator carrying the first to the second can be taken in \(C_U(x^r)\), by dropping a final power of \(x\) on the right. Upstairs this puts \(y\) in \(\langle x\rangle\), hence at \(x\) by its projection.

Thus every \(U\)-class in \(xU\) meets \(xV\). Any \(U\)-conjugator between \(xv\) and \(xv'\) lies in \(V\), by taking that same part. Consequently each \(V\)-class in \(xV\) corresponds to a \(U\)-class in \(xU\) of size \([U:V]\) times its size. This proves (3).

## 3. An integral formula

For each nonempty subset \(B\subseteq S\), define
\[
 U_B=\bigcap_{b\in B}H_b,\qquad
 P_B=\{l\in L:B^l=B\},\qquad J_B=U_B\rtimes P_B .
\]
The indicated semidirect product is internal by equivariance and \(H_b\cap L=1\). Write \(f_B\) for the restriction of \(f\) to \(P_B\), inflated to \(J_B\). Take one representative of each \(L\)-orbit of nonempty subsets. Then
\[
              \boxed{\displaystyle\tau f=
                 \sum_{B\bmod L}(-1)^{|B|+1}\operatorname{Ind}_{J_B}^G f_B.}
 \tag{4}
\]
In particular \(\tau\) sends integral virtual characters in its domain to integral virtual characters.

Indeed pair the right side with any irreducible \(\chi\) of \(G\). By reciprocity the term before the sign is
\[
 \frac1{|P_B|}\sum_{x\in P_B\cap S} f(x)
               \overline{\operatorname{av}_{u\in U_B}\chi(xu)}.
\]
It is unchanged on an \(L\)-orbit of subsets. Replacing the representatives by all nonempty subsets changes \(1/|P_B|\) to \(1/|L|\). Fix \(x\in S\) in the resulting double sum. Exactly the \(x\)-stable subsets occur. For any such nonempty \(B\) omitting \(x\), we have
\[
   C_{U_B}(x)=U_B\cap H_x=U_{B\cup\{x\}}.
\]
The first equality uses the \(\pi'\)-element description in §1. The order of \(U_B\) is prime to \(|x|\), and \(x\) normalizes it. Formula (3) therefore makes the summands at \(B\) and \(B\cup\{x\}\) equal before the signs. They cancel. The singleton \(\{x\}\) remains and gives precisely (2). Completeness of the ordinary character list gives (4).

In the application \(S=K^\#\cup(\,A^\#B^\#\,)^M\), \(L=M\), \(K=M'\), and the subgroups in (1) are the prescribed signalizers on \(K^\#\) and trivial on the mixed part. Here the letter \(B\) in the mixed part denotes the second cyclic factor. The same formula applies separately on \(K^\#\).

## 4. Arithmetic size and source comparison

All averages, inner products and finite sums use the same cyclotomic basis and bar as [the ordinary character construction](../ordinary-characters/foundations.md). The inner products on the complete integral lists are integers. For \(|G|=g\), enumerate at most \(2^g\) subsets, find the least mask in each orbit by at most \(g\) conjugations, and compute the intersections, stabilizers, quotients and inductions by the given tables. Products on disjoint sets of primes are extracted by powers using the Chinese remainder algorithm. For coprime conjugation take a least failing \(m\) among powers in the fixed finite group, with subgroups represented by masks. The invariant in \(I\Sigma_1\) asserts existence of the partial list of masks, orbit tests, accumulated exact rational coordinates and computation traces with the displayed bounded checks. The cancellation is an explicit involution on an already bounded list. Finite character coordinates from the ordinary construction and sums of at most \(2^g\) induced vectors have primitive recursive bounds. No induction over a space of all virtual characters is used.

The comparison points are [DadeMapInductionExpansion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/DadeMapInductionExpansion.lean) and [DadeMapPreservesGenChars](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/DadeMapPreservesGenChars.lean). The inner product in (2) lets the subset cancellation run on coset averages by (3). The result applies to finite groups of either parity.
