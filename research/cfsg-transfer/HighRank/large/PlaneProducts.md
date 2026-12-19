# An elementary test for a family of binary plane shears

**Lemma.** Let \(V\) be a finite-dimensional binary space with a nonsingular alternating form \((\, ,\, )\). For a totally isotropic plane \(P=\langle a,b\rangle\) set
\[
       N_P r=(r,a)b+(r,b)a,\qquad s_P=I+N_P .
\]
Let \(\mathcal P\) be a family of such planes, stable under each \(s_P\) for \(P\in\mathcal P\). Assume that the pairing between any two planes of the family has rank at most one. Then \(\langle s_P:P\in\mathcal P\rangle\) is a 2-group. In particular a group with trivial normal 2-core cannot normalize a nonempty such family while containing its shears.

These maps are independent of the basis of the plane, since all binary invertible matrices have determinant one. They are symplectic involutions, as follows by expanding the pairing and using \(N_P^2=0\). The proof establishes nilpotence of the algebra of differences directly.

## 1. A shortest cycle

Use a directed graph on the pairs \((P,x)\), \(0\ne x\in P\in\mathcal P\), with edges
\[
              (P,x)\longrightarrow(Q,N_Q x)
                          \quad\text{when }N_Qx\ne0 .
\]
Suppose a shortest directed cycle has successive vertices \((P_i,x_i)\), with indices modulo its length \(k\). Between consecutive planes the pairing has rank one. The image of \(P_i\) under \(N_{P_{i+1}}\) is exactly the line of \(P_{i+1}\) perpendicular to \(P_i\). Indeed the restrictions of the functionals from \(P_i\) to \(P_{i+1}\) span one line, and on a binary plane the vector assigned to a nonzero functional by the displayed formula spans its kernel. Thus \(x_{i+1}\) is perpendicular to \(P_i\). This excludes a cycle of length two, and length one is already impossible.

Let \(y_i\) be the nonzero vector of \(P_i\) perpendicular to \(P_{i+1}\). Then \(x_i,y_i\) form a basis of \(P_i\), and the only nonzero pairing between consecutive bases is
\[
                              (x_i,y_{i+1})=1.                           \tag{1}
\]
For every \(i\),
\[
                              (x_i,y_{i+2})=0.                           \tag{2}
\]
When \(k=3\), this follows from \(x_i\perp P_{i-1}\). When \(k\ge4\), a value one would make \(N_{P_{i+2}}x_i=x_{i+2}+c y_{i+2}\) for some \(c\). Applying \(N_{P_{i+3}}\) next gives \(x_{i+3}\) by (1), producing a shorter closed directed walk, hence a shorter cycle.

## 2. A conjugate plane shortens the cycle

Replace \(P_i\) by
\[
         P'_i=s_{P_{i+1}}P_i=\langle x_i+x_{i+1},y_i\rangle .
\]
This plane belongs to the family. In a triangle it pairs in rank two with \(P_{i+2}=P_{i-1}\), because \(x_i+x_{i+1}\) pairs to one with \(y_{i+2}\) by (1)–(2), and \(y_i\) pairs to one with \(x_{i+2}\) and zero with \(y_{i+2}\). Thus \(k\ge4\).

Use the new plane and omit \(P_{i+1}\). The incoming vector from \(x_{i-1}\) is
\[
       x'_i=N_{P'_i}x_{i-1}=x_i+x_{i+1}+c_i y_i,\qquad
                            c_i=(x_{i-1},x_{i+1}).
\]
In particular it is nonzero. Its pairing with \(y_{i+2}\) is \(1+c_i(y_i,y_{i+2})\). If this is one, applying the next two maps gives first \(x_{i+2}+c y_{i+2}\), then \(x_{i+3}\), again a shorter closed walk. This also works at length four when \(i+3=i-1\). Consequently
\[
              (x_{i-1},x_{i+1})=(y_i,y_{i+2})=1
                                                \quad\text{for every }i .
\]
The matrix of the pairing of \(P_i,P_{i+2}\) thus has both diagonal entries one and its upper right entry zero by (2). Its rank is two, the final contradiction.

## 3. Passage to a group

There are \(3|\mathcal P|\) vertices and no directed cycles. Every product of more than \(3|\mathcal P|\) differences \(N_P\) therefore vanishes. Otherwise applying the factors successively to a vector with nonzero final image would give a longer sequence of vertices without repetition than the number available. The binary span \(J\) of products of positive length is a nilpotent algebra. Hence \(I+J\) is a group, by the finite geometric series, of order \(2^{\dim J}\). It contains the generated group. Conjugation by a symplectic element permuting the planes permutes the corresponding shears, proving the last assertion.

## Tests and scope

The failure of the first attempted shortcut at one vertex would only show that two different chords have nonzero pairings. One must run the argument around **every** vertex to force a rank-two pairing on the same chord. The direct triangle calculation avoids using a nonexistent fourth vertex. Pairwise zero pairing is the immediate special case in which every product of two differences vanishes. Without closure under the shears, the conjugate-plane step is unavailable. No simplicity or classification theorem is used.
