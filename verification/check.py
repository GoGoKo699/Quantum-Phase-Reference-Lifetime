"""Finite consistency tests for phase-sign readout. Uses the standard library."""
from cmath import exp
from collections import defaultdict
from itertools import product
from math import cos, hypot, pi, prod, sin, sqrt

TOL = 2e-10


def equal(x, y):
    assert abs(x - y) < TOL, (x, y)


def ladder(D):
    """Propagate the populations and the first off-diagonal separately."""
    angle = pi / (D + 1)
    A = [sin((j + 1) * angle)**2 for j in range(D)]
    normalizer = sum(a*a for a in A)
    p = [x*x/normalizer for x in A]
    edge = [sqrt(x*y) for x, y in zip(p, p[1:])]
    equal(sum(edge), 1 - 2*sin(angle)**2/3)
    v = [(x / hypot(x, y), y / hypot(x, y))
         for x, y in zip(A + [0], [0] + A)]
    pop = [0.] * D
    steps = []
    for j, q, d in product(range(D), range(2), range(2)):
        m = j + q
        k = m - d
        a = v[m][d]
        if a:
            assert 0 <= k < D
            pop[k] += p[j] * a*a/2
            if j + 1 < D and v[m+1][d]:
                assert k + 1 < D
                steps.append((j, k, a*v[m+1][d]/2))
    for x, y in zip(pop, p):
        equal(x, y)
    n = max(2, D**4 // 1000)
    for _ in range(n - 1):
        new = [0.] * (D - 1)
        for j, k, weight in steps:
            new[k] += edge[j] * weight
        assert -TOL <= sum(edge) - sum(new) <= 8*sin(angle)**4/3 + TOL
        edge = new
    if D == 32:
        print(f"Ladder: D={D}, slot={n}, success={(1+sum(edge))/2:.8f}")


def adaptive():
    """Compare a physical receiver to the two number-path laws on each edge."""
    D, n = 4, 4
    r = [sqrt(2/(D+1))*sin((j+1)*pi/(D+1)) for j in range(D)]
    lower, upper = {}, {}
    # The entries of a memory vector are indexed by the final charge.
    vectors = defaultdict(lambda: [0j]*D)

    def visit(start, j, path, amp):
        if len(path) == n:
            record = tuple((g, d) for q, g, d in path)
            bits = tuple(q for q, g, d in path)
            vectors[record, bits][j] += r[start] * amp
            if start < D - 1:
                lower[start, path] = r[start]*r[start+1]*abs(amp)**2
            if start:
                upper[start-1, path] = r[start-1]*r[start]*abs(amp)**2
            return
        # Choose a different sector rotation and phase after each prior record.
        # Summing the two guesses cancels cross terms between q=0 and q=1.
        h = sum(g + 2*d for q, g, d in path)
        for q in (0, 1):
            m = j + q
            a = 0.28*m + 0.09*q + 0.03*h
            split = (1, 0) if m == 0 else (0, 1) if m == D else (cos(a), sin(a))
            for d, w in enumerate(split):
                if w:
                    for g in (-1, 1):
                        phase = exp(0.13j * (m + h) * q)
                        # One factor 1/sqrt(2) for q and one for g.
                        visit(start, m-d, path + ((q, g, d),),
                              amp * phase * g**q * w / 2)

    for start in range(D):
        visit(start, start, (), 1)
    equal(sum(abs(x)**2 for v in vectors.values() for x in v), 1)
    # Purifying the fresh number bits lets X on each idler read the true sign.
    coherence = defaultdict(complex)
    biases = [0.] * n
    for (record, bits), v in vectors.items():
        for j in range(D-1):
            coherence[record, j] += v[j] * v[j+1].conjugate()
        for i, (g, _) in enumerate(record):
            flip = bits[:i] + (1-bits[i],) + bits[i+1:]
            w = vectors.get((record, flip), ())
            biases[i] += g*sum((x.conjugate()*y).real for x, y in zip(v, w))

    C = sum(lower.values())
    equal(C, sum(upper.values()))
    end = sum(map(abs, coherence.values()))
    S = C - end
    affinity = sum(sqrt(x * upper.get(k, 0)) for k, x in lower.items())
    assert end <= affinity + TOL <= C + 2*TOL
    F = {k: sum(d for q, g, d in k[1]) - n/2 for k in lower}
    second = sum(x * F[k]**2 for k, x in lower.items())
    assert second <= C*(n/2 + 2*D**2)
    total_z = defaultdict(float)
    V = 0.
    missing = 0
    for i in range(n):
        # Group paths by the shared past and present instrument outcome.
        # The three maps contain the two lower tails and the shifted q=0 tail.
        groups = defaultdict(lambda: ({}, {}, {}))
        for offset, law in enumerate((lower, upper)):
            for (j, path), mass in law.items():
                q, g, d = path[i]
                if not (offset and q):
                    tails = groups[j, path[:i], g, d]
                    tails[2*offset + q][path[i+1:]] = mass
        cross = local = variance = cost = correlation = distance = 0.
        for (j, past, g, d), (a, c, shifted) in groups.items():
            eta, delta, xi = (sum(x.values()) for x in (a, c, shifted))
            distance += 2*(sqrt(eta) - sqrt(xi))**2
            cross += 2*sqrt(delta*xi)
            local += 2*sqrt(eta*delta)
            if not (eta and delta):
                continue
            weight = eta*delta/(eta+delta)
            variance += weight
            if xi:
                assert c.keys() == shifted.keys()
                for tail in c:
                    equal(c[tail]/delta, shifted[tail]/xi)
            else:
                missing += 1
            overlap = sum(sqrt(x*c.get(tail, 0)) for tail, x in a.items())
            cost += weight * (1 - overlap/sqrt(eta*delta))
            for q, law in enumerate((a, c)):
                z = q - delta/(eta+delta)
                for tail, x in law.items():
                    k = (j, past + ((q, g, d),) + tail)
                    total_z[k] += z
                    correlation += x*F[k]*z
        assert 0 < biases[i] <= cross + TOL
        assert distance <= 4*S + TOL
        assert local + 2*sqrt(C*S) + TOL >= cross
        assert variance + TOL >= local**2/(4*C)
        assert cost <= 2*S + TOL
        assert abs(correlation) <= sqrt(8*S*second) + TOL
        V += variance
    assert missing > 0  # A lower path can survive after its upper partner exits.
    equal(sum(x*total_z[k]**2 for k, x in lower.items()), V)
    moment = sum(x*F[k]*total_z[k] for k, x in lower.items())
    assert moment + TOL >= V - (D-1)*sqrt(C*V)/2
    print(f"Adaptive: minimum bias={min(biases):.8f}, loss={S:.8f}")


def counters():
    """Four signs, a three-level token and all seven dyadic counter seeds."""
    n, W, L = 4, 1, 3
    modulus = 6*W + 1
    packet = {-1: 0.5, 0: sqrt(0.5), 1: 0.5}
    guard = L*W
    D = 2*guard + 3
    # Each key is a full classical readout plus the final ladder charge.
    # Retain the amplitudes over the incoming number words in each branch.
    branches = defaultdict(lambda: [0.] * (2**n))
    wraps = set()
    for noise in product(packet, repeat=7):
        amplitude = prod(packet[x] for x in noise)/sqrt(2**n)
        for bits in product(range(2), repeat=n):
            read = []
            total = 0
            prefix = []
            for t in range(1, n+1):
                size = 1
                while t % size == 0:
                    value = sum(bits[t-size:t]) + noise[len(read)]
                    residue = value % modulus
                    base = 0
                    if size > 1:
                        base = prefix.pop() + prefix.pop()
                    residual = (residue-base+3*W) % modulus - 3*W
                    equal(base+residual, value)
                    wraps.add(residual)
                    read.append(value)
                    prefix.append(value)
                    size *= 2
                dump = sum(prefix) - total
                total += dump
                shift = sum(bits[:t]) - total
                assert abs(shift) <= guard
            word = sum(q << i for i, q in enumerate(bits))
            for j, x in packet.items():
                final = guard + 1 + j + shift
                assert 0 <= final < D
                branches[tuple(read), final][word] += x*amplitude
    assert {-3, 3} <= wraps
    # The true and reported signs enter as their product. A normalized
    # Walsh transform gives the amplitudes indexed by the complete error word.
    errors = [0.] * (2**n)
    for v in branches.values():
        for i in range(n):
            for j in range(2**n):
                k = j ^ (1 << i)
                if j < k:
                    v[j], v[k] = (v[j]+v[k])/sqrt(2), (v[j]-v[k])/sqrt(2)
        for j, x in enumerate(v):
            errors[j] += x*x
    equal(sum(errors), 1)
    expected = cos(pi/4)**(L+1)
    for i in range(n):
        equal(sum((-1)**((j >> i) & 1)*x for j, x in enumerate(errors)), expected)
    print(f"Counters: marginal success={(1+expected)/2:.8f}, "
          f"whole word={errors[0]:.8f}")


def ceiling():
    """Check multiscale coefficient orthogonality and the clipped flip rule."""
    n = 16
    rows = []
    for m in (1, 4):
        for start in range(0, n, 4*m):
            row = [0]*n
            row[start:start+m] = [1]*m
            row[start+2*m:start+3*m] = [-1]*m
            assert sum(x*x for x in row) == 2*m
            for earlier in rows:
                assert sum(x*y for x, y in zip(row, earlier)) == 0
            rows.append(row)
            for word in range(257):
                heights = []
                a = 0
                for t in range(n):
                    a += ((word*251 >> t) & 1) - (t % 2)
                    heights.append(a)
                maxima = [max(heights[j:j+m]) for j in range(start, start+4*m, m)]
                delta = maxima[1] - maxima[3]
                assert 4*max(maxima) - sum(maxima) >= abs(delta)
                for i, sign in enumerate(row):
                    if not sign:
                        continue
                    change = 1 - 2*((word*251 >> i) & 1)
                    flipped = [x + change*(t >= i) for t, x in enumerate(heights)]
                    other = (max(flipped[start+m:start+2*m])
                             - max(flipped[start+3*m:start+4*m]))
                    assert other - delta == (0 if sign == 1 else -change)
                    for R in (1, 2):
                        clipped = max(-R, min(R, other)) - max(-R, min(R, delta))
                        assert abs(other - delta - clipped) <= int(abs(delta) >= R)
    print(f"Ceiling: {len(rows)} orthogonal contrasts, 257 height paths")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to keep assertions enabled.")
    for dimension in (2, 3, 4, 8, 16, 32):
        ladder(dimension)
    adaptive()
    counters()
    ceiling()
