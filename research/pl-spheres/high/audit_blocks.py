"""Finite diagnostic for the relative order of face handles.

Use the product of a simplex boundary with the interval, triangulated
by shuffles. For each face block the common flag with a different face
exists exactly at a comparable face. The whole attaching product is
therefore present exactly when the earlier comparable blocks are
precisely the proper subfaces. The upper horizontal boundary must still
be processed when reached. A second order omits its blocks deliberately.
"""

from collections import defaultdict
from itertools import combinations


def nonempty_faces(simplex):
    return (frozenset(face) for r in range(1, len(simplex) + 1)
            for face in combinations(sorted(simplex), r))


def prism(n):
    """Triangulate S^(n-1) x I by the two layers of a boundary simplex."""
    faces = set()
    for facet in combinations(range(n + 1), n):
        for j in range(n):
            lower = [(0, x) for x in facet[:j + 1]]
            upper = [(1, x) for x in facet[j:]]
            faces.update(nonempty_faces(lower + upper))
    return faces


def check(n):
    faces = prism(n)
    bottom = {s for s in faces if all(height == 0 for height, _ in s)}
    top = {s for s in faces if all(height == 1 for height, _ in s)}
    lowers = {s: set(nonempty_faces(s)) - {s} for s in faces}
    uppers = defaultdict(set)
    for s in faces:
        for t in lowers[s]:
            uppers[t].add(s)
    vertical = frozenset([(0, 0), (1, 0)])
    assert vertical in faces
    # Corrected order. An entire initial lower collar is already present.
    done = set(bottom)
    for s in sorted(faces - bottom, key=lambda s: (len(s), sorted(s))):
        assert done.intersection(lowers[s] | uppers[s]) == lowers[s]
        if s in top:
            assert all(v in top for v in lowers[s])
        done.add(s)
    assert done == faces
    # Old order omits the outgoing collar. Its failure is required here.
    done = set(bottom)
    failures = set()
    for s in sorted(faces - bottom - top, key=lambda s: (len(s), sorted(s))):
        if done.intersection(lowers[s] | uppers[s]) != lowers[s]:
            failures.add(s)
        if s == vertical:
            assert lowers[s] - done == {frozenset([(1, 0)])}
        done.add(s)
    assert vertical in failures
    return len(faces - bottom), len(top), len(failures)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("n  corrected blocks  upper-boundary blocks  old-order failures")
    for n in range(2, 8):
        print(n, *check(n))
    print("All corrected orders passed. Every omitted-boundary control failed.")
