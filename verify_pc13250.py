"""Small exact examples, exhaustive finite controls, and deterministic stress tests.

Run with python3 -I -B verify_pc13250.py.  No theorem about arbitrary Hilbert
spaces, compactness, or the absence of prior art is inferred from these checks.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from random import Random


def check(value, message):
    if not value:
        raise AssertionError(message)


def strict_union():
    """All integer laws on three binary events with total weight six."""
    laws = passed = weak_counter = 0
    for atoms in combinations_with_replacement(range(8), 6):
        laws += 1
        counts = [sum(1 for x in atoms if x >> i & 1) for i in range(3)]
        if min(counts) > 4:
            check(7 in atoms, "strict three-event union bound")
            passed += 1
        if min(counts) >= 4 and 7 not in atoms:
            weak_counter += 1
    check(weak_counter > 0 and passed > 0, "weak threshold should fail")
    return laws, passed, weak_counter


def ghz_weight(colours):
    d = len(set(colours))
    return F(1) if d == 1 else F(1, 2**d)


def cat_blocks():
    # Eight flag qubits, one on the first site of each block. For a fixed
    # flag colour, sum over the other sites of one complete internal graph.
    hist = defaultdict(F)
    for c in product(range(3), repeat=8):
        hist[len(set(c))] += ghz_weight(c)
    coverage = hist[3] / sum(hist.values())
    check(coverage == F(161, 204), "eight flags")
    for r in range(1, 9):
        dim = 3 ** (4*r+3)
        for d in (dim, 1):
            block = F()
            for tail in product(range(3), repeat=r-1):
                colours = (0, *tail)
                cut_edges = sum(a != b for a, b in combinations(colours, 2))
                block += F(1, d**(2*cut_edges))
            all_intact = 1/block**8
            check(1-all_intact <= F(8*3**(8*r), d*d), "split-block estimate")
            if d == dim:
                check(coverage*all_intact > F(2, 3), "coverage with intact blocks")
                check(1/block > F(2, 3), "individual block probability")
            elif r >= 2:
                check(1/block <= F(1, 3), "unentangled block control")
    return coverage


def bonded_rows():
    # For the exact phase i, the integer amplitudes are Gaussian integers
    # (1, (-1)**parity) before normalization. Check the m=8 Schmidt weights.
    m = 8
    coeff = [(1, (-1)**x.bit_count()) for x in range(1 << m)]
    norm = sum(a*a+b*b for a, b in coeff)
    for k in range(m+1):
        trace_square = 0
        for i, j in product(range(1 << k), repeat=2):
            real = imag = 0
            for tail in range(1 << (m-k)):
                x, y = coeff[i | (tail << k)]
                a, b = coeff[j | (tail << k)]
                real += x*a+y*b
                imag += y*a-x*b
            trace_square += real*real+imag*imag
        check(F(trace_square, norm*norm) == (1 if k in (0, m) else F(1, 2)),
              "row Schmidt purity")
    for r in range(2, 9):
        # A path is a spanning tree. Every split cuts at least one bond.
        for colours in product(range(3), repeat=r):
            edges = sum(a != b for a, b in zip(colours, colours[1:]))
            check((edges > 0) == (len(set(colours)) > 1), "path bond control")
        rows = [((1 << r)-1) << (r*i) for i in range(m)]
        cols = [sum(1 << (j+r*i) for i in range(m)) for j in range(r)]
        for component in (0, 1):
            state = {sum(mask for i, mask in enumerate(rows) if x >> i & 1):
                     coeff[x][component] for x in range(1 << m)}
            fx, pz = flip(state, rows[0]), phase(state, cols[0])
            check(all(flip(state, row) == fx for row in rows), "phase i row copies")
            check(all(phase(state, col) == pz for col in cols), "phase i column copies")
            check(flip(pz, rows[0]) == {x: -a for x, a in phase(fx, cols[0]).items()},
                  "phase i incompatibility")
    for r in range(16, 81):
        check(192*F(2, 3)**r < F(1, 3), "product registers, small copies pass")
        for m in (8, 12, 24):
            dim = 10*3**(m*r)
            check(F(3**(r+m-1), dim**2) <= F(1, 100), "intact nested sign")
    check(192*F(2, 3)**15 >= F(1, 3), "bound should be inconclusive at size 15")
    # Nested example in the outside X eigenbasis. The real and imaginary
    # parts have support on complementary outside words. Phase() uses Z.
    r, m = 16, 8
    inside = (1 << r)-1
    outside = ((1 << (m-1))-1) << r
    for state in ({0: 1, inside: 1}, {outside: 1, inside | outside: -1}):
        check(all(flip(state, inside) == phase(state, 1 << i)
                  for i in range(r, r+m-1)), "nested sign copies")
        check(all(phase(state, 1) == phase(state, 1 << i)
                  for i in range(r)), "nested value copies")
    for r in range(2, 129):
        corner = F(1, 2*r)
        check((1-F(1, r))*0-corner*corner < 0, "pair partial transpose")
        for kept in range(r):
            vacuum = F(r-kept, 2*r)
            check(vacuum > 0, "missing excitation gives common support")
    prev = F(3, 4)
    for m in range(8, 65):
        good = F(3**m - 3*2**m + 3, 8)
        bad = 3 + F(3*(2**m-2), 4)
        coverage = good/(good+bad)
        check(coverage > prev, "coverage increases")
        check(bad/good == F(6*(2**m+2), 3**m-3*2**m+3), "weight ratio")
        prev = coverage
        for r in range(2, 17):
            dim = 10*3**(m*r)
            bound = F(3**(m*r), dim**2)
            check(bound <= F(1, 100) and (1-bound)*coverage > F(2, 3),
                  "bonded-row purity bound")


def reduce_state(v, mask):
    """Unnormalized reduced matrix for a sparse real qubit vector."""
    groups = defaultdict(list)
    for k, a in v.items():
        groups[k & ~mask].append((k & mask, a))
    result = defaultdict(int)
    for g in groups.values():
        for (i, a), (j, b) in product(g, repeat=2):
            result[i, j] += a*b
    return dict(result)


def overlap(a, b):
    # Real symmetric reductions give Tr(ab) as a Frobenius inner product.
    value = sum(v*b.get(k, 0) for k, v in a.items())
    check(value >= 0, "positive reduced trace")
    return value


def components(vectors, n):
    full = (1 << n)-1
    indices = range(len(vectors))
    for mask in range(1, 1 << (n-1)):
        edges = set()
        for side in (mask, full ^ mask):
            d = [reduce_state(v, side) for v in vectors]
            edges.update((i, j) for i, j in combinations(indices, 2)
                         if overlap(d[i], d[j]))
        labels = list(indices)
        for i, j in edges:
            x, y = labels[i], labels[j]
            labels = [x if p == y else p for p in labels]
        # Independently enumerate all binary labels constant on graph edges.
        valid = [bits for bits in product((0, 1), repeat=len(vectors))
                 if all(bits[i] == bits[j] for i, j in edges)]
        for i, j in combinations(indices, 2):
            check((labels[i] != labels[j]) == any(z[i] != z[j] for z in valid),
                  "separation by connected components")
        yield labels


def readable(vectors, n):
    labels = list(components(vectors, n))
    return len(set(zip(*labels))) == len(vectors)


def graph_tests(rng):
    check(readable([{0: 1}, {7: 1}], 3), "three-site cat")
    check(readable([{0: 1}, {3: 1}, {12: 1}, {15: 1}], 4), "independent pairs")
    check(readable([{0: 1}, {3: 1}], 2), "Bell computational split")
    check(readable([{0: 1, 1: 1, 2: 1, 3: 1}, {0: 1, 1: -1, 2: -1, 3: 1}], 2),
          "Bell conjugate split")
    check(not readable([{0: 1, 3: 1}, {0: 1, 3: -1}], 2), "local full support")
    check(not readable([{0: 1}, {3: 1}, {1: 1}], 2), "path obstructs separation")
    for _ in range(240):
        n = rng.randrange(2, 6)
        words = rng.sample(range(2**n), rng.randrange(2, min(7, 2**n)+1))
        predicted = all((a ^ b).bit_count() >= 2 for a, b in combinations(words, 2))
        check(readable([{w: 1} for w in words], n) == predicted, "binary code distance")
    # Unnormalized Bell state. The commutator of Z and X on the first qubit
    # has norm squared 4 times the input norm squared.
    bell = {0: 1, 3: 1}
    comm = {x ^ 1: ((-1)**((x ^ 1) & 1) - (-1)**(x & 1))*v
            for x, v in bell.items()}
    check(sum(q*q for q in comm.values()) == 4*len(bell), "Bell symmetry obstruction")


def flip(v, mask):
    return {k ^ mask: a for k, a in v.items()}


def phase(v, mask):
    return {k: (-1)**((k & mask).bit_count())*a for k, a in v.items()}


def shor_tests():
    for n, m in product(range(2, 7), repeat=2):
        rows = [((1 << m)-1) << (m*i) for i in range(n)]
        cols = [sum(1 << (j + m*i) for i in range(n)) for j in range(m)]
        # Coefficients 3 and 1 give both signs nonzero under both readouts.
        state = {sum(r for i, r in enumerate(rows) if a >> i & 1):
                 2+(-1)**a.bit_count() for a in range(2**n)}
        fx, pz = flip(state, rows[0]), phase(state, cols[0])
        for v in (fx, pz):
            check(v != state and v != {k: -a for k, a in state.items()}, "nontrivial sign")
        for r, c in product(rows, cols):
            check(flip(state, r) == fx and phase(state, c) == pz, "copies on input")
            check(flip(pz, r) == {k: -a for k, a in phase(fx, c).items()},
                  "row and column should anticommute")
        if n*m <= 6:
            # Direct purity-weighted colour enumeration in small rectangles.
            norm = sum(v*v for v in state.values())
            purities = {}
            for mask in range(1 << (n*m)):
                reduced = reduce_state(state, mask)
                purities[mask] = F(overlap(reduced, reduced), norm**2)
            z = F()
            total = [F() for _ in range(2+n+m)]
            for colouring in product(range(3), repeat=n*m):
                cells = [sum(1 << i for i, a in enumerate(colouring) if a == c)
                         for c in range(3)]
                p = purities[cells[0]]*purities[cells[1]]*purities[cells[2]]
                z += p
                good = [all(any(r & s == r for r in group) for s in cells)
                        for group in (rows, cols)]
                good += [any(r & s == r for s in cells) for r in rows+cols]
                for i, yes in enumerate(good):
                    if yes:
                        total[i] += p
            check(min(total) <= z*F(2, 3), "two incompatible readouts passed")


def refinement_tests(rng):
    for _ in range(1000):
        q = [[rng.randrange(21) for _ in range(rng.randrange(1, 10))]
             for _ in range(rng.randrange(1, 12))]
        old = sum(sum(row)**2 for row in q)
        new = sum(x*x for row in q for x in row)
        gap = 2*sum(a*b for row in q for a, b in combinations(row, 2))
        check(old-new == gap, "collision gap")
        check((gap > 0) == any(sum(x > 0 for x in row) >= 2 for row in q),
              "strict refinement criterion")


def likelihood_tests(rng):
    cases = strict = 0
    for n in range(1, 7):
        for _ in range(8):
            law = {bits: rng.randint(0, 4) for bits in product((0, 1), repeat=n)}
            if not sum(law.values()):
                law[(0,)*n] = 1
            pref = defaultdict(int)
            for b, w in law.items():
                for i in range(n+1):
                    pref[b[:i]] += w
            z = pref[()]
            for mask in range(1 << n):
                subset = [i for i in range(n) if mask >> i & 1]
                marg = defaultdict(int)
                for b, w in law.items():
                    marg[tuple(b[i] for i in subset)] += w
                mean = F()
                for b, w in law.items():
                    if not w:
                        continue
                    term = F(w*marg[tuple(b[i] for i in subset)], z*z)
                    for i in subset:
                        term *= F(pref[b[:i]], pref[b[:i+1]])
                    mean += term
                check(mean <= 1, "likelihood ratio expectation")
                cases += 1
                strict += int(mean < 1)
    check(strict > 0, "missing support control")
    return cases, strict


if __name__ == "__main__":
    rand = Random(13250)
    print("Three-event laws, strict passes, weak counterexamples", *strict_union())
    print("Eight-flag coverage", cat_blocks(), "block sizes 1 through 8")
    bonded_rows()
    print("Phase i, row purities, tree bonds, nested and fixed-qubit witnesses, 855 rectangular thresholds passed")
    graph_tests(rand)
    shor_tests()
    refinement_tests(rand)
    print("Graph controls and 240 codes, Bell controls, 25 rectangles, 1000 refinements passed")
    print("Likelihood subset cases, strict inequalities", *likelihood_tests(rand))
    print("All finite exact checks passed")
