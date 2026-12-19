"""Find sparse integer left inverses. This is search, outside the checker."""
from pathlib import Path
import json


def solution(words, d, by_length=True):
    s = len(words)
    mat = [[w.count(2*i) - w.count(2*i+1) for i in range(d)] +
           [int(j == h) for j in range(s)] for h, w in enumerate(words)]
    for i in range(d):
        while True:
            # Pick a small pivot. Subtract nearest integer multiples.
            candidates = [j for j in range(i, s) if mat[j][i]]
            if not candidates:
                raise ValueError(f"no pivot at {i}")
            j = min(candidates, key=lambda j: (abs(mat[j][i]), sum(map(abs, mat[j])), j))
            mat[j], mat[i] = mat[i], mat[j]
            if mat[i][i] < 0:
                mat[i] = [-t for t in mat[i]]
            p = mat[i][i]
            for j in range(s):
                if j != i:
                    q = (mat[j][i] + p//2) // p
                    if q:
                        mat[j] = [a - q*b for a, b in zip(mat[j], mat[i])]
            if p == 1:
                break
            if all(mat[j][i] == 0 for j in range(i+1, s)):
                raise ValueError(f"nonunit pivot {p} at {i}")

    # Shorten combinations by adding integer multiples of rows in the kernel.
    # Compare the concatenated word length with the unweighted sum.
    weights = list(map(len, words)) if by_length else [1] * len(words)

    def cost(x):
        return sum(weights[j] * abs(a) for j, a in x.items())

    def shrink(x, null):
        score = cost(x)
        progress = True
        while progress:
            progress = False
            for r in null:
                if not x.keys() & r.keys() or cost(r) >= 2*score:
                    continue
                for q in sorted({x[j]//r[j] + k for j in x.keys() & r.keys() for k in (0, 1)}-{0}):
                    y = dict(x)
                    for j, a in r.items():
                        y[j] = y.get(j, 0) - q*a
                        if not y[j]:
                            del y[j]
                    s = cost(y)
                    if s < score:
                        x, score, progress = y, s, True
        return x

    def sparse(row):
        return {j: v for j, v in enumerate(row[d:]) if v}

    null = [sparse(r) for r in mat[d:]]
    # Reduce even the relations among the rows before reducing the answers.
    changed = True
    while changed:
        changed = False
        null.sort(key=cost)
        for i, u in enumerate(null):
            v = shrink(u, null[:i] + null[i+1:])
            if v != u:
                null[i], changed = v, True
    answers = []
    for row in mat[:d]:
        x = shrink(sparse(row), null)
        answers.append([[i, x[i]] for i in sorted(x)])
    return answers


if __name__ == "__main__":
    data = json.loads((Path(__file__).resolve().parents[1] / "words.json").read_bytes())
    for row in data["rows"]:
        answer = solution(row["words"], row["generators"])
        print(json.dumps([row["name"], answer], separators=(",", ":")))
