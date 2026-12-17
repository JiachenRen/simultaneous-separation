from itertools import product
from math import prod
from random import Random

def clog(n):
    return (n - 1).bit_length()


def indices(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


def cut(f, x):
    return (f >> x) & 1


def partition(blocks, signatures):
    result = []
    for block in blocks:
        by_word = {}
        for x in block:
            by_word.setdefault(signatures[x], []).append(x)
        result.extend(by_word.values())
    return result


def rank(blocks):
    return sum(len(block) - 1 for block in blocks)


def pack_round(F, blocks, s):
    """Use the deterministic maximum-product version of the coupling."""
    n = sum(map(len, blocks))
    assert sorted(x for block in blocks for x in block) == list(range(n))
    L = 1 + clog(max(map(len, blocks)))
    assert s >= L
    fibres = [F for _ in range(s)]
    signatures = [0] * n
    exceptions = 0
    for block in blocks:
        seen = set()
        for x in block:
            counts = [sum(cut(f, x) for f in fset) for fset in fibres]
            denoms = [len(fset) for fset in fibres]
            denom = prod(denoms)
            best = 0
            for code in range(1 << s):
                if code in seen:
                    continue
                mass = prod(b if cut(code, i) else a-b
                            for i, (a, b) in enumerate(zip(denoms, counts)))
                if mass > best:
                    best, chosen = mass, code
            if (best << s) < denom:
                exceptions += 1
                chosen = sum(1 << i for i, (a,b) in enumerate(zip(denoms, counts))
                             if b*2 > a)
                assert chosen in seen
                assert (prod(max(a-b,b) for a,b in zip(denoms, counts)) << s) > (
                    denom << (s-L))
            seen.add(chosen)
            signatures[x] = chosen
            fibres = [tuple(f for f in fset if cut(f,x) == cut(chosen,i))
                      for i, fset in enumerate(fibres)]
    assert all(len(fset) == 1 for fset in fibres)
    selected = [fset[0] for fset in fibres]
    assert all(sum(cut(f,x) << i for i,f in enumerate(selected)) == signatures[x]
               for x in range(n))
    refined = partition(blocks, signatures)
    assert rank(refined) == exceptions
    assert len(F)**s << ((s-L)*exceptions) <= 1 << (s*n)
    return refined, selected


def check_product_step():
    # For each vector of conditional probabilities the minimum possible
    # best fresh mass is the (forbidden budget + 1)-st largest mass.
    checks = tight = 0
    for s in range(1, 8):
        for nums in product((0, 1, 2), repeat=s):  # probabilities 0, 1/4, 1/2
            masses = [1]
            for b in nums:
                masses = [v * f for v in masses for f in (b,4-b)]
            masses.sort(reverse=True)
            for L in range(1, s+1):
                checks += 1
                best = masses[(1 << (L-1)) - 1] << s
                if best < 4**s:
                    assert sum(4-2*b for b in nums) > 4*(s-L)
                    assert (masses[0] << s) > (4**s << (s-L))
                elif best == 4**s:
                    tight += 1
    # Two marginals 2/5 each, forbid 00. All fresh labels lose density,
    # and the best repeated label gains less than a whole bit.
    assert 4*6 < 25 < 4*9 < 2*25
    print(f'one-step product comparisons={checks} equalities={tight} stronger one-bit claim refuted')


def check_global():
    cases = nonzero = 0
    for mask in range(1, 1 << 8):
        F = tuple(indices(mask))
        for blocks in [[[0,1,2]], [[0],[1,2]], [[0,1],[2]], [[0,2],[1]]]:
            for s in (4,5):
                refined, _ = pack_round(F, blocks, s)
                cases += 1
                nonzero += int(rank(refined)>0)
    rng = Random(0x5802)
    for _ in range(200):
        n = rng.randrange(4, 13)
        X = list(range(n))
        rng.shuffle(X)
        blocks = [X[i:i+4] for i in range(0,n,4)]
        F = tuple(rng.sample(range(1 << n), rng.randrange(1, min(1 << n,150))))
        r1, _ = pack_round(F, blocks, 4)
        r2, _ = pack_round(F, r1, 5)
        cases += 2
        nonzero += int(rank(r1)>0)+int(rank(r2)>0)
    print(f'full product rounds={cases} with unresolved pairs={nonzero}')


if __name__ == '__main__':
    check_product_step()
    check_global()
