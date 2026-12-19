"""Construct and verify positive relator moves for the two fixed Coxeter words."""
from hashlib import sha256


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def presentation(letters, edges):
    return set(a+a for a in letters) | {
        (a+b)*(3 if a+b in edges else 2)
        for a in letters for b in letters if a < b
    }


def suggest(word, letters, edges):
    # This search only proposes braid, commuting and cancellation moves.
    current = list(word)
    moves = []
    adjacent = {a: [b for b in letters if a+b in edges or b+a in edges]
                for a in letters}

    def negative(s, suffix):
        v = {a: int(a == s) for a in letters}
        for t in suffix:
            v[t] = -v[t] + sum(v[r] for r in adjacent[t])
        return all(x <= 0 for x in v.values())

    def swap(i, width):
        old = ''.join(current[i:i+width])
        new = ''.join(old[1-j % 2] for j in range(width))
        current[i:i+width] = new
        moves.append((i, old, new))
        require(len(moves) <= 1000000, 'move limit')

    def expose(i, s):
        require(i < len(current), 'no descent')
        t = current[i]
        if s == t:
            return
        expose(i+1, s)
        if s in adjacent[t]:
            expose(i+2, t)
            swap(i, 3)
        else:
            swap(i, 2)
        require(current[i] == s, 'head')

    for i in reversed(range(len(current))):
        s = current[i]
        if negative(s, current[i+1:]):
            expose(i+1, s)
            require(current[i+1] == s, 'equal letters')
            moves.append((i, s+s, ''))
            del current[i:i+2]
    require(not current, 'residue')
    return moves


def expand(moves, relators):
    # Convert a -> b using a reverse(b) = 1 in the literal orientation.
    # First insert reverse(b) b by nested squares, then delete the relator.
    for i, a, b in moves:
        if not b:
            yield (i, a, '')
            continue
        backward = a+b[::-1] not in relators
        if backward:
            a, b = b, a
        steps = [(i+len(a)+j, '', c+c) for j, c in enumerate(reversed(b))]
        steps.append((i, a+b[::-1], ''))
        if backward:
            yield from ((k, y, x) for k, x, y in reversed(steps))
        else:
            yield from steps


def verify(word, relators, steps):
    trace = sha256()
    current = word
    count = 0
    trace.update((word+'\n').encode('ascii'))
    for i, old, new in steps:
        require((old == '' and new in relators) or
                (new == '' and old in relators), 'move')
        require(0 <= i <= len(current) and current[i:i+len(old)] == old, 'context')
        current = current[:i] + new + current[i+len(old):]
        trace.update((current+'\n').encode('ascii'))
        count += 1
    require(current == '', 'target')
    return count, trace.hexdigest()


def reject(f, reason):
    try:
        f()
    except ValueError as err:
        require(str(err) == reason, 'wrong failure')
        return
    raise ValueError('negative control accepted')


def replay(word, alphabet, edges):
    relators = presentation(alphabet, edges)
    moves = suggest(word, alphabet, edges)
    steps = list(expand(moves, relators))
    n, digest = verify(word, relators, steps)
    print(alphabet, len(word), len(moves), n, digest)
    reject(lambda: verify(word, relators, steps[:-1]), 'target')
    reject(lambda: verify(word, relators, [(0, '', alphabet)]), 'move')
    reject(lambda: verify(word, relators, [(1+len(word), '', alphabet[0]*2)]), 'context')


def main():
    r = 'ABCADEAFG'*10
    triangle = ''.join(w[::-1]+r+w for w in ('', 'ABAE', 'BFADG'))
    replay(triangle, 'ABCDEFG', 'AB BC AD DE AF FG'.split())
    w = 'CDEFHDCEDH'
    finite = ('DCBDEFDH'+w[::-1]+'B'+w)*10
    replay(finite, 'BCDEFH', 'BC CD DE EF DH'.split())
    print('negative controls passed 6')


if __name__ == '__main__':
    main()
