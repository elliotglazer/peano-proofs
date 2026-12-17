# The three-letter test, sparse planting, and limits of direct covering

Work in the symmetric model. Write \(L=\{0,1,\beta\}\) with
\(b(0)=0,\ b(1)=b(\beta)=1\). A word has a singleton in \(L\)
per site and a bit on each proper unordered pair. A block
takes one constant singleton and that singleton's bit on the
pairs within it. All cells not wholly in the block are fixed.
Let \(f\) be a Boolean response avoiding three successful
endpoints. Maps from words of length \(d\) use disjoint
nonempty such blocks, with between-block bits prescribed by
the input. Composition by unions of blocks preserves avoidance.

The binary-square theorem of the sibling manuscript gives a
pair with common background when two prescribed assignments
are required. The combinatorial method for ordinary words
in ../arity/unary.tex changes the sampling law and packs
insensitive sets by charts. Here one analogue of the
substitution is \(\tau_i\), \(i=0,1\), changing all singleton
\(\beta\)'s to \(i\) and setting all the edges between them
to \(i\). Put \(C=\{f\circ\tau_0=f\circ\tau_1=1\}\).
On a nonempty \(\beta\)-support inducing a complete 1-graph,
\(C\) implies \(f=0\). For arbitrary support it implies only
that the response at its completion to a complete 1-graph
vanishes.

Two literal attempts to use the unary covering fail.

* No whole chart of dimension two is supported on words
  whose \(\beta\)-sites induce complete 1-graphs. Input two
  \(\beta\)'s with the pair bit zero. This applies to
  arbitrary exterior and all nonempty block sizes. Thus
  the sampling law with that support condition is not a
  mixture of full uniform charts even when the intended
  application allows a small exceptional mass.
* With a fixed exterior \(\beta\), changing an active
  singleton to \(\beta\) also changes a crossing pair in
  \(\tau_0\) if the pair was 1. Allowing arbitrary
  backgrounds in a claimed commutation of the quotient
  with restrictions is therefore invalid.

Finite sparse laws clarify the issue. Let \(\mu_n^k\) choose
a uniform \(k\)-set of sites, label them \(\beta\), make their
internal pairs 1, and fill all other cells by independent binary
letters. For \(k\le d\le n\), pick a uniform \(d\)-set of
sites and insert a \(\mu_d^k\) word there with independent
binary exterior. The resulting law is exactly \(\mu_n^k\),
by symmetry, and the \(\tau_i\)'s commute with this insertion.
The binary law of \(\tau_i\) is a uniform binary word with a
planted \(k\)-set of constant \(i\), including loops and
proper pairs. Its total variation distance from the binary
product law is at most
\[
  \tfrac12\sqrt{\frac{2^{k(k+1)/2}-1}{\lfloor n/k\rfloor}},
     \qquad k\ge 1 .
\]
Indeed randomize a list of disjoint \(k\)-sets by a uniform
permutation. For each list average the density ratios of
planting on its members. They have mean one, variance
\(2^{k(k+1)/2}-1\), and are independent. Apply
Cauchy--Schwarz and average over the lists. The case \(k=0\)
is exact. These arguments use finite averaging in PA.

A measure at fixed positive \(k\) cannot itself force a
three-endpoint line. The set of *all* words with exactly
\(k\) occurrences has full measure and avoids lines because
every switch \(0\to\beta\) increases the count strictly.
Moreover regrouping sites into blocks of different sizes
changes the count nonuniformly. The exact insertion statement
above is for unit blocks. A proof by this route would need a
count mixture and a compatible covering procedure.
