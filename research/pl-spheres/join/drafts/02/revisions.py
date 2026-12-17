"""Local clarifications. Require a unique match against the specified frozen input."""

changes = [
('lo:diameter', 'low/ancient', r'''These upper bounds extend to
earlier times in the same scaling. By smooth compactness at
the bounded diameter the time-zero convergence, and therefore
the convergence on fixed earlier slabs, is on the whole surface.''',
r'''An upper scalar bound $K$ extends to
earlier times by Lemma~\ref{lo:trace}. On $[-A,0]$ in this
scaling, integration of the metric equation with
$0\le\operatorname{Ric}\le K g$ gives
$\operatorname{diam}_t\le e^{KA}\operatorname{diam}_0$.
We need no bound for the diameter independent of $A$.
By smooth compactness at the bounded time-zero diameter
the time-zero convergence, and therefore the convergence on
fixed earlier slabs, is on the whole surface.'''),
('lo:composition', 'low/canonical', r'''Further derivatives through order six are
bounded by differentiating the identity for the connection
under pullback, using the six controlled derivatives of the
pullback metric and fixed smooth bounds on the compact target.''',
r'''Further derivatives through order seven
are bounded by differentiating the identity for the connection
under pullback up to five times, as in the proof of
Theorem~\ref{co:compact}. This uses at most six derivatives
of the pullback metric and fixed smooth bounds on the target.
Indeed the undifferentiated identity gives two derivatives of
the map using one derivative of the metrics, and the terms
on the right at each new order involve only previously bounded
derivatives of the map. The seventh derivative is needed
when six derivatives fall on a differential in a pullback.'''),
('co:complete', 'core/limits', r'''For $R_*=\infty$ the limit at zero is complete. An earlier
whole slice is complete if its metric dominates a positive
multiple of the time-zero metric.''',
r'''For $R_*=\infty$ the limit at zero is complete. If that
slice is complete, an earlier whole slice is complete when
its metric dominates a positive multiple of the time-zero
metric.'''),
('co:slab', 'core/limits', r'''propagates completeness forwards.''',
r'''propagates completeness forwards. In these conclusions
about successive whole slices the intervening domain is a
product with the entire time-zero manifold.'''),
('co:pictures-domain', 'core/limits', r'''For a pointed
smooth manifold with compact inner balls one can test''',
r'''For a pointed smooth
manifold of that dimension with compact inner balls one can test'''),
('co:pictures-result', 'core/limits', r'''property. If the whole limiting manifold is compact and
covered by an inner ball, it is diffeomorphic to one of the
family members.''',
r'''property. If the test holds and the whole limiting
manifold is compact and covered by an inner ball, it is
diffeomorphic to one of the family members.'''),
('co:parabolic-dimension', 'core/evolution', r'''Let $D$ be a fixed smooth metric connection on a tensor bundle''',
r'''For the analytic estimates and existence results of this
section the manifold has dimension two or three. We state
the pointwise curvature calculation separately since it
also applies to the higher-dimensional auxiliary metric.
The short-time argument uses the change of gauge of
Dennis DeTurck \cite{DeTurck}. The difference estimate
uses the energy method of Brett Kotschwar \cite{Kotschwar}.

Let $D$ be a fixed smooth metric connection on a tensor bundle'''),
('co:polar-dimension', 'core/comparison', r'''The geometry in this section is local to compactly contained''',
r'''Use dimension $m\ge2$ in the curvature and density
comparisons. The geometry in this section is local to compactly contained'''),
('co:buffer', 'core/comparison', r'''assumption in this last assertion includes the minimizing
segments from the first endpoint to points of the second side.''',
r'''assumption in this last assertion includes the minimizing
segments from the first endpoint to points of the second side.
As above, use the segment assertions where the required
minimizers exist and use compact buffers for the families
of segments in the weak inequalities.'''),
('co:estimates-method', 'core/estimates', r'''\begin{lemma}\label{co:shi}''',
r'''We give a local derivative estimate of the type introduced
by Wan-Xiong Shi \cite{Shi}. In the continuation and stopping
arguments we also need effective bounds for the smooth names.

\begin{lemma}\label{co:shi}'''),
('co:transfer-method', 'core/transfer', r'''We give the finite argument. We will use the elementary''',
r'''For the height-slicing method compare \cite[Chapter~1]{Hatcher3}.
We give the finite argument. We will use the elementary'''),
('lo:join', 'low/third', r'''With the uniform tests of \S\ref{lo:tests}, the part still
needed for~\eqref{lo:goal} beyond this corollary is a single
proof of $\forall d\ge5\,P_d$ with $d$ variable.''',
r'''The remaining range is handled uniformly in
Corollary~\ref{v:allhigh}.'''),
('hi:finite-uses', 'five/cerf', r'''diffeomorphisms of $S^3$ with effective compact $C^1$ descriptions
and verified positive margins, $\PA$ proves that each is in the
identity component.''',
r'''diffeomorphisms of $S^3$ with effective compact $C^1$ descriptions
and verified positive margins, $\PA$ proves that each is in the
identity component in the finite-chain sense above. For this
interpretation the given descriptions and margins are certified
in arithmetic, or are hypotheses on the data. Ordinary totality
of an arbitrary program is not inferred in $\PA$.'''),
]

def apply(source):
    result = dict(source)
    seen = set()
    for number, file, old, new in changes:
        if number in seen or not old or old == new or result[file].count(old) != 1:
            raise ValueError('edit '+number)
        seen.add(number)
        result[file] = result[file].replace(old, new)
    # The shorter F4 manuscript names labels in another document.
    # All ten uses now have destinations in this document.
    macro = '\\providecommand{\\VHigh}[1]{\\ref{#1}}\n'
    if not result['five/cerf'].startswith(macro):
        raise ValueError('VHigh declaration')
    result['five/cerf'] = result['five/cerf'][len(macro):]
    for f,n in [('five/collar',3),('five/level',1),('five/surgery',6)]:
        if result[f].count(r'\VHigh{hi:') != n:
            raise ValueError('VHigh labels')
        result[f] = result[f].replace(r'\VHigh{hi:',r'\ref{hi:')
    return result

