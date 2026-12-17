"""Produce the first R36 modules from the R35 source readings in INPUTS.sha256."""
from pathlib import Path

def edit(src, pairs):
    p = Path(__file__).resolve().parent
    prev = p.parent.parent
    t = (prev / src).read_text()
    for a, b in pairs:
        if a not in t:
            raise ValueError((src,a))
        t = t.replace(a,b)
    (p / ('01-'+Path(src).name)).write_text(t)

edit('ramsey/ordered.tex',[
    (r'$d=2$ the map we use is $b:L\to\{0,1\}$.',
     r'''$d=2$ we use the map $b:L\to E_*$, or its extension
$(\alpha,a)\mapsto b(\alpha)$ when auxiliary site letters are present.'''),
    (r'$L\to\{0,1\}$ onto',
     r'$L\to E_*$ onto'),
])

edit('frames/geometry.tex',[
    ('coordinates, with $b$ its surjection to bits. Here and below',
     r'''coordinates, with $b$ its surjection to the pair alphabet $E_*$.
Here and below'''),
    ('switch the bit if the two resulting words on these sites are',
     r'''change one specified pair letter to another if the two
resulting words on these sites are'''),
    ('one pool receives the bit of the copied singleton. Thus,',
     r'one pool receives the pair letter of the copied singleton. Thus,'),
    ('changes are available there, keeping the bit. The necessary bit\nchange with the final singleton context is therefore allowed.',
     r'''changes are available there, retaining the original pair letter.
Transitivity gives the desired single change of this letter
with the final ordered singleton context.'''),
    ('change.\n\\end{lemma}\n\n\\begin{proof}\nWe first describe',
     r'''change. A pair kind includes the ordered context and its particular
source and target pair letters. Thus the counts can be taken
at most $|L|^2$ and $|L|^2|E_*|^2$ respectively.
\end{lemma}

\begin{proof}
We first describe'''),
    ('a pair let it be two.', 'a pair let it be $|E_*|$.'),
    ('As in Lemma~\\ref{ga:covariance}, the conditional probabilities',
     r'''The measurements are chosen separately in the two local
dimensions, using the coordinate basis and both changes of
basis on each coordinate pair, as in Lemma~\ref{ga:covariance}.
In dimension one the coordinate basis suffices.
The conditional probabilities'''),
    ('pair diagonals are identically one almost surely. For\n$f(x,y)=V(x,y)_{bb}-1$',
     r'''pair diagonals are identically one almost surely. For
each $u\in E_*$, set $f(x,y)=V(x,y)_{uu}-1$. Then'''),
    ('Consider the two local means at fixed $z$',
     r'''At fixed $z$ consider, for $a,a',d\in L$ and $u,v\in E_*$,
the two local means'''),
    (r'\E_{x,y}p_a(x)p_b(y)V(x,y)_{01}.',
     r'\E_{x,y}p_a(x)p_d(y)V(x,y)_{uv}.'),
    ('For one allowed pair kind repeat its sites in two pools of',
     r'''For one allowed pair change $u\to v$ with ordered context
$(a,d)$ repeat its sites in two pools of'''),
    ('assignment within each pool copies the corresponding singleton.',
     r'''sites in each pool carry its singleton letter and the pairs
within the pools use $b(a)$ and $b(d)$ on both sides.'''),
    ('D(x,y)=V(x,y)_{01},','D(x,y)=V(x,y)_{uv},'),
    ('$p_a,p_b$.', '$p_a,p_d$.'),
    (r'''b(a')$, the switch on the ordered context $(a,a)$ is
allowed.''',
     r'''b(a')$, the change $b(a)\to b(a')$ on the ordered context
$(a,a)$ is allowed.'''),
    ('both singleton letters back without changing their top bit.',
     r'''both singleton letters back while keeping the edge letter
$b(a')$.'''),
    ('With equal bits use the pair diagonal directly.',
     'With equal edge letters use the pair diagonal directly.'),
])

edit('frames/frames.tex',[
    ("so pairs within a column use its singleton\nbit.",
     r'''so pairs within a column use
the image under $b$ of that column's singleton letter.'''),
])

edit('lower-pair/profile.tex',[
    (r'''It obtains an algebra directly from the available binary edits.''',
     r'''All edits in this section take place in the common reservoir
$O$. Its sites have letter $\beta$ and its pair letters have
the two available values, coded by $0$ and $1$. In contrast,
every setting of the marks is allowed, including arbitrary
letters in $E_*$ within the marks. The proof obtains an algebra
directly from the available binary edits.'''),
    (r'''Use the active sites off the marks as positions, in their
enumeration.''',
     r'''Use the sites of $O$ as positions, in their enumeration.'''),
    (r'''$*$-closed, and is unchanged by finite permutations of the
unmarked sites, by the active translations and by the active
binary switches off the marks. It has the $R$ equalities
off the marks.''',
     r'''$*$-closed, and is unchanged by finite permutations of the
reservoir, by the translations and by the coded pair switches
there. It is unchanged by any $R$ switch on common exterior
settings that preserves the whole translated orbit.'''),
    (r'''The earlier $R$ switches
leave the entire translated orbit unchanged and preserve its
list of active positions. This proves the required equalities,
including after fixed finite prescriptions.''',
     r'''The comparison uses only the joint relations. In particular
an exterior $R$ switch leaving every translated reading fixed
preserves $T$. The assertions hold after fixed finite
prescriptions in the stated reservoir experiment.'''),
    (r'''Here one can first enumerate the active sites in the raw setup.
Finite permutations of these positions are realized by selected
permutations of the underlying sites according to the original
letters. The raw product law and the simultaneous law of the
charts are preserved.''',
     r'''Indeed finite permutations of $O$ preserve the joint law of
the reservoir and all marked readings. This use of the raw
product law concerns only the prescribed reservoir edges.
We never ask that the whole chart use only two edge letters.'''),
])

