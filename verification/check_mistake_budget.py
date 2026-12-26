"""Finite checks for the error-budget proof, using only the Python standard library."""
from collections import defaultdict
from itertools import product
from math import asin, ceil, comb, cos, isclose, isqrt, log, pi, sin, sqrt
from random import Random


def close(x, y):
    if not isclose(x, y, abs_tol=1e-10, rel_tol=1e-10):
        raise ArithmeticError((x, y))


def walsh(v):
    """Normalized transform between sign and number coordinates."""
    x = list(v)
    span = 1
    while span < len(x):
        for start in range(0, len(x), 2 * span):
            for i in range(start, start + span):
                x[i], x[i + span] = x[i] + x[i + span], x[i] - x[i + span]
        span *= 2
    scale = sqrt(len(x))
    return [y / scale for y in x]


def kernel(n, m, h):
    if h == 0:
        return 1.0
    t = sqrt(h / n)
    return (sin(m * asin(t)) / (m * t)) ** 2


def check_filter():
    for n in (8, 16, 32, 64, 256):
        for k in range(n // 3 + 1):
            m = isqrt(n // (k + 1))
            f = [kernel(n, m, h) for h in range(n + 1)]
            if min(f[: k + 1]) < 4 / pi**2 - 1e-12:
                raise ArithmeticError("Filter suppresses the accepted interval")
            if max(h * y**2 for h, y in enumerate(f)) > n / m**2 + 1e-12:
                raise ArithmeticError("Filtered moment is too large")
    weights = [bin(x).count("1") for x in range(2**16)]
    for m in (2, 3, 4):
        coeff = walsh(kernel(16, m, h) for h in weights)
        close(max(abs(y) for y, h in zip(coeff, weights) if h >= m), 0)
    # A sharp cutoff has a term flipping every idler, even for a one-error budget.
    close(walsh(int(h <= 1) for h in weights)[-1], -15 / 256)


def norm2(v):
    return sum(abs(z) ** 2 for z in v)


def check_contrasts():
    # Work directly in the error basis on sixteen idlers and two tree levels.
    rng = Random(442)
    words = range(1 << 16)
    psi = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) * 0.22**bin(x).count("1")
           for x in words]
    scale = sqrt(norm2(psi))
    psi = [z / scale for z in psi]
    errors = sum(abs(z) ** 2 * bin(x).count("1") for x, z in enumerate(psi))
    annihilation = transverse = 0.0
    count = 0
    for length in (16, 4):
        m = length // 4
        for start in range(0, 16, length):
            row = [(1 << (start + i), 1 / sqrt(2 * m)) for i in range(m)]
            row += [(1 << (start + 2*m + i), -1 / sqrt(2 * m)) for i in range(m)]
            a = [sum(c * psi[x | mask] for mask, c in row if not x & mask) for x in words]
            creation = [sum(c * psi[x ^ mask] for mask, c in row if x & mask) for x in words]
            y = [1j * (u - v) for u, v in zip(a, creation)]
            # Test the commutator against its signed population formula.
            diagonal = sum(abs(psi[x])**2 * sum(c*c*(-1 if x & mask else 1)
                                                 for mask, c in row) for x in words)
            close(norm2(creation) - norm2(a), diagonal)
            annihilation += norm2(a)
            transverse += norm2(y)
            count += 1
    if annihilation > errors + 1e-10 or transverse > 4 * errors + 2 * count + 1e-10:
        raise ArithmeticError("Contrast bound failed")


def receiver(levels):
    # Two leaves of four slots each. Enumerate the joint amplitudes before
    # measuring the idlers. A branch recording overflow is counted separately.
    n = 8
    packet = [0.5, sqrt(0.5), 0.5]
    states = defaultdict(lambda: [0.0] * (2**n))
    overflow = 0.0
    for bits in product((0, 1), repeat=n):
        word = sum(b << i for i, b in enumerate(bits))
        left, right = sum(bits[:4]), sum(bits[4:])
        for a, b, c, j in product((-1, 0, 1), repeat=4):
            yl, yr, root = left + a, right + b, left + right + c
            # All three counters have modulus seven.
            close((yl + 1) % 7 - 1, yl)
            close((yr + 1) % 7 - 1, yr)
            close(yl + yr + (root - yl - yr + 3) % 7 - 3, root)
            initial = (levels - 1) // 2 + j
            amp = packet[a+1] * packet[b+1] * packet[c+1] * packet[j+1] / sqrt(2**n)
            prefix = 0
            for t, bit in enumerate(bits, 1):
                prefix += bit
                estimate = t // 2 if t < 4 else yl + (t-4) // 2 if t < 8 else root
                final = initial + prefix - estimate
                if not 0 <= final < levels:
                    overflow += amp**2
                    break
            else:
                # Previous guesses do not change subsequent controls. Sign
                # phases are absorbed in the definition of the error string.
                states[yl, yr, root, final][word] += amp
    probs = [0.0] * (n + 1)
    for row in states.values():
        for e, amp in enumerate(walsh(row)):
            probs[e.bit_count()] += abs(amp) ** 2
    close(sum(probs) + overflow, 1.0)
    return probs, overflow


def angle_law():
    """Integrate the joint sign law independently of the number-path code.

    The initial token, root and two leaves all have amplitude vector
    (1/2, 1/sqrt(2), 1/2). Each angle therefore has density proportional
    to (1/sqrt(2) + cos(t))^2. The common angles affect every input.
    Equally spaced quadrature integrates degree at most ten exactly.
    """
    size = 11
    angles = [2 * pi * i / size for i in range(size)]
    weights = [(1 / sqrt(2) + cos(t))**2 / size for t in angles]
    close(sum(weights), 1.0)
    # Condition on the sum of the initial token and root angles.
    leaf = []
    for shared in angles:
        law = [0.0] * 5
        for w, t in zip(weights, angles):
            q = sin((t + shared) / 2)**2
            for i in range(5):
                law[i] += w * comb(4, i) * q**i * (1 - q)**(4-i)
        leaf.append(law)
    result = [0.0] * 9
    for i, j in product(range(size), repeat=2):
        law = leaf[(i + j) % size]
        for a, b in product(range(5), repeat=2):
            result[a + b] += weights[i] * weights[j] * law[a] * law[b]
    return result


def check_guards():
    """Count paths through each block before checking the analytic guard."""
    cases = 0
    for n in (8, 31, 128, 257):
        for blocks in {1, isqrt(n), n // 3, n // 2}:
            for p in (0.05, 0.5, 0.95):
                eta = (1 - p)**2 / 16
                h = (n + blocks - 1) // blocks
                u = ceil(sqrt(h * log(2 * blocks / eta) / 2))
                # States are twice the centered prefix counts.
                survivors = {0: 1}
                for _ in range(h):
                    after = defaultdict(int)
                    for x, count in survivors.items():
                        for y in (x - 1, x + 1):
                            if abs(y) <= 2 * u:
                                after[y] += count
                    survivors = after
                unsafe = (1 << h) - sum(survivors.values())
                if blocks * unsafe / (1 << h) > eta:
                    raise ArithmeticError("Unsafe path probability exceeds the allowance")
                cases += 1
    return cases


def check_receiver():
    probs, overflow = receiver(9)
    close(overflow, 0)
    for direct, angles in zip(probs, angle_law()):
        close(direct, angles)
    close(sum(h*y for h, y in enumerate(probs)), 4 - sqrt(2))
    close(sum(probs[:2]), 0.404906532768871)
    close(probs[0], 0.222024366469617)
    close(((1 + sqrt(0.5)**3) / 2)**8, 0.044011195265708)
    close(receiver(7)[1], 1/128)
    print(f"Eight slots: P(H<=1)={sum(probs[:2]):.8f}, P(H=0)={probs[0]:.8f}")


if __name__ == "__main__":
    check_filter()
    check_contrasts()
    check_receiver()
    print(f"PASS: filter, contrasts, two error laws, overflow and {check_guards()} guards")
