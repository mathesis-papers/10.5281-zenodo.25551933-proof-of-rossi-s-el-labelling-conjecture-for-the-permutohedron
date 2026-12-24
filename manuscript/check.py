"""Exhaustive interval checks for the cut rule and the four-letter table."""
from collections import defaultdict, Counter
from itertools import permutations, combinations
from math import comb, factorial
from pathlib import Path


def pair_table():
    labels = {}
    for line in Path(__file__).with_name('pairs.txt').read_text().splitlines():
        value, *pairs = line.split()
        for pair in pairs:
            assert pair not in labels
            labels[pair] = int(value)
    assert len(labels) == 3**4 - 2 * 2**4 + 1
    return labels


def check(n, local=False):
    N = comb(n, 2)
    table = pair_table() if local else {}
    used = set()
    edges = {(): []}
    for p in permutations('123456'[:n]):
        inv = sum(a > b for a, b in combinations(p, 2))
        edges[()].append((p, inv, inv))
    assert {k for _, k, _ in edges[()]} == set(range(N + 1))
    todo = [a for a, _, _ in edges[()]]
    while todo:
        x = todo.pop()
        if x in edges:
            continue
        edges[x] = []
        bad = [max(a) > min(b) for a, b in zip(x, x[1:])]
        r = n - len(x)
        for i, status in enumerate(bad):
            y = x[:i] + (''.join(sorted(x[i] + x[i+1])),) + x[i+2:]
            if local:
                key = x[i] + '|' + x[i+1]
                used.add(key)
                s = table[key]
                w = s - 1
            else:
                c = bad[i+1:].count(status)
                s = r + c if status else N - c
                w = s - r
            edges[x].append((y, s, w))
            todo.append(y)
    assert used == set(table)
    for index, expected in [(1, range(-1, 9)), (2, range(-2, 8))]:
        assert {edge[index] for row in edges.values() for edge in row} == (
            set(expected) if local else set(range(N + 1)))
    intervals, paths = Counter(), Counter()
    for start in edges:
        groups = defaultdict(list)

        def visit(x, s, w):
            groups[x].append((s, w))
            for y, u, v in edges[x]:
                if local and len(s) and (start or len(s) > 1):
                    assert s[-1] != u
                visit(y, s+(u,), w+(v,))

        visit(start, (), ())
        if not start:
            assert len(groups[( ''.join('123456'[:n]), )]) == factorial(n)*factorial(n-1)
        for rows in groups.values():
            length = len(rows[0][0])
            assert all(len(s) == len(w) == length for s, w in rows)
            intervals[length] += 1
            paths[length] += len(rows)
            strict = [i for i,(s,_) in enumerate(rows) if all(a < b for a,b in zip(s,s[1:]))]
            weak = [i for i,(_,w) in enumerate(rows) if all(a <= b for a,b in zip(w,w[1:]))]
            assert len(strict) == 1 and strict == weak
            j = strict[0]
            s, w = rows[j]
            assert all(s < u and w < v for i,(u,v) in enumerate(rows) if i != j)
    print('pair' if local else 'cut', n, len(edges), sum(intervals.values()), sum(paths.values()))
    if local:
        print('length intervals paths')
        for k in sorted(intervals):
            print(k, intervals[k], paths[k])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled.')
    print('rule n faces intervals paths')
    for n in range(2, 7):
        check(n)
    check(4, local=True)
