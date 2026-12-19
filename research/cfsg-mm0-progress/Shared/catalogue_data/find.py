"""Find sparse integer left inverses. This is search, outside the checker."""
from pathlib import Path
import json


def solution(words, d):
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

    # Add combinations of the kernel rows when they reduce the l1 cost.
    null = [r[d:] for r in mat[d:]]
    answers = []
    for row in mat[:d]:
        x = row[d:]
        progress = True
        while progress:
            progress = False
            for r in null:
                for q in sorted(set(a//b + k for a, b in zip(x, r) if b for k in (0, 1))):
                    y = [a - q*b for a, b in zip(x, r)]
                    if sum(map(abs, y)) < sum(map(abs, x)):
                        x = y
                        progress = True
        answers.append([[i, v] for i, v in enumerate(x) if v])
    return answers


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_name("words.json").read_bytes())
    for row in data["rows"]:
        answer = solution(row["words"], row["generators"])
        print(json.dumps([row["name"], answer], separators=(",", ":")))
