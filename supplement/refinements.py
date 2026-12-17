"""Finite checks for the coset step, two successive rounds and sharpness."""
from itertools import combinations
from checks import clog, cut, indices, pack_round, partition, rank


def partitions(points):
    if not points:
        yield []
        return
    x, *tail = points
    for blocks in partitions(tail):
        yield [[x]] + blocks
        for i, block in enumerate(blocks):
            yield blocks[:i] + [[x] + block] + blocks[i+1:]


def preserves(blocks, family, chosen):
    return all(any(cut(q, x) != cut(q, y) for q in chosen)
               for block in blocks for x, y in combinations(block, 2)
               if any(cut(q, x) != cut(q, y) for q in family))


def audit(F, blocks):
    n = sum(map(len, blocks))
    b = clog(max(map(len, blocks)))
    labels = {x: i for block in blocks for i, x in enumerate(block)}
    E = [sum((bin(labels[x] & t).count("1") % 2) << x for x in range(n))
         for t in range(1 << b)]
    # Count parameter values with multiplicity even if the image has a kernel.
    C = max(F, key=lambda c: sum((c ^ q) in F for q in E))
    valid = [t for t, q in enumerate(E) if C ^ q in F]
    assert len(valid) * (1 << n) >= len(F) * (1 << b)
    span = {0}
    selected = [C]
    for t in valid:
        if t not in span:
            selected.append(C ^ E[t])
            span |= {t ^ u for u in span}
    m = b - (len(selected) - 1)
    assert 0 <= m and len(F) * (1 << m) <= 1 << n
    current = partition(blocks, [tuple(cut(q, x) for q in selected) for x in range(n)])
    assert max(map(len, current)) <= 1 << m
    first, round1 = pack_round(F, current, m + 2)
    assert len(F)**(m+2) << rank(first) <= 1 << (n*(m+2))
    assert len(selected) + len(round1) == b + 3
    # Use the actual maximum size after round one. It can only reduce J.
    J = clog(max(map(len, first)))
    assert 1 << J <= 2 * (rank(first) + 1)
    current, round2 = pack_round(F, first, J + 2)
    assert len(F)**(J+2) << rank(current) <= 1 << (n*(J+2))
    selected += round1 + round2
    initial = rank(current)
    for q in F:
        after = partition(current, [cut(q, x) for x in range(n)])
        if rank(after) < rank(current):
            selected.append(q)
            current = after
    assert len(selected) <= b + 3 + J + 2 + initial
    assert set(selected) <= set(F) and preserves(blocks, F, set(selected))
    return m, initial


def example():
    blocks = [[0, 1, 2, 3], [4, 5], [6, 7]]
    F = [q for q in range(256) if cut(q, 4) == cut(q, 5) and cut(q, 6) == cut(q, 7)]
    F += [1 << 4, 1 << 6]
    assert len(F) == 66 and preserves(blocks, F, [3*4, 10, 16, 64])
    count = 0
    for trio in combinations(F, 3):
        assert not preserves(blocks, F, trio)
        count += 1
    print(f"66-question example: {count} triples fail, displayed four suffice")


if __name__ == "__main__":
    cases = positive = unresolved = 0
    for n in (1, 2, 3):
        for blocks in partitions(list(range(n))):
            for mask in range(1, 1 << (1 << n)):
                F = tuple(indices(mask))
                m, residual = audit(F, blocks)
                positive += m > 0
                unresolved += residual > 0
                cases += 1
    assert cases == 1308 and positive and unresolved
    print(f"all partitions and nonempty question families up to three points: {cases}")
    print(f"positive codimension={positive}, positive rank after two rounds={unresolved}")
    example()
