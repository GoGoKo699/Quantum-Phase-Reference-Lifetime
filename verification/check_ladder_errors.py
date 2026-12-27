"""Finite checks of the one-ladder mistake bound, using only the standard library."""
from collections import defaultdict
from itertools import product
from math import comb, hypot, pi, prod, sin, sqrt

TOL = 1e-10


def close(x, y):
    if abs(x-y) > TOL:
        raise ArithmeticError((x, y))


def stationary(D):
    a = [sin((j+1)*pi/(D+1))**2 for j in range(D)]
    vectors = [(x/hypot(x, y), y/hypot(x, y))
               for x, y in zip(a+[0.], [0.]+a)]
    return [x/hypot(*a) for x in a], vectors


def direct_errors(D, length):
    """Branch on actual guesses and discards for a stream of plus signs."""
    token, v = stationary(D)
    law = [0.] * (length+1)

    def visit(state, left, errors):
        if not left:
            law[errors] += sum(x*x for x in state)
            return
        # Add the two possible signal numbers before squaring amplitudes.
        for g, d in product((-1, 1), (0, 1)):
            new = [0.] * D
            for m in range(D+1):
                if v[m][d]:
                    amp = (state[m] if m < D else 0.) + (g*state[m-1] if m else 0.)
                    new[m-d] = amp*v[m][d]/2
            visit(new, left-1, errors+(g == -1))

    visit(token, length, 0)
    close(sum(law), 1.)
    a = sin(pi/(D+1))**2
    mean = sum(i*p for i, p in enumerate(law))
    limit = (length*a+2*length*(length-1)*a*a)/3
    assert mean <= limit+TOL
    for K in range(1, length+1):
        assert sum(law[K:]) <= mean/K+TOL
    return law, mean, limit


def character(g, x):
    return prod(sign for sign, bit in zip(g, x) if bit)


def block(D, words):
    """Build effects from number inputs, grouping by discard record and final charge."""
    token, v = stationary(D)
    L, N = len(words[0]), len(words)
    entries = list(product(range(N), repeat=2))
    effects = {}
    for g in product((-1, 1), repeat=L):
        mat = [[0.] * N for _ in words]
        for discards in words:
            columns = [[0.] * D for _ in words]
            for x, bits in enumerate(words):
                for j, initial in enumerate(token):
                    amp = initial
                    for q, sign, d in zip(bits, g, discards):
                        amp *= sign**q * v[j+q][d]/sqrt(2)
                        if not amp:
                            break
                        j += q-d
                    if amp:
                        columns[x][j] += amp
            for x, y in entries:
                mat[x][y] += sum(a*b for a, b in zip(columns[x], columns[y]))
        effects[g] = mat
    rho = [[0.] * N for _ in words]
    for x, y in entries:
        close(sum(mat[x][y] for mat in effects.values()), int(x == y))
        rho[x][y] = sum(character(g, words[x])*character(g, words[y])*mat[y][x]
                        for g, mat in effects.items())/N
    for x in range(N):
        close(rho[x][x], 1/N)
    return effects, rho


def sign_bias(words, effects, x, y):
    """Feed both relative signs. Score the differing positions and a faulty parity."""
    correct = wrong = 0.
    for z in (-1, 1):
        mass = 0.
        for g, mat in effects.items():
            prob = (mat[x][x]+mat[y][y]+z*(mat[x][y]+mat[y][x]))/2
            assert prob >= -TOL
            mass += prob
            parity = prod(t for t, a, b in zip(g, words[x], words[y]) if a != b)
            correct += z*parity*prob/2
            wrong += z*prod(g)*prob/2
        close(mass, 1.)
    return correct, wrong


def matchings(words, effects, rho, spacing, cap):
    """Partition by column and residue, then test each color independently."""
    L, N = len(words[0]), len(words)
    rows = [[] for _ in range(L+1)]
    for i, word in enumerate(words):
        rows[sum(word)].append(i)
    groups = []
    for column in range(max(map(len, rows))):
        for residue in range(spacing):
            seq = [row[column] for row in rows[residue::spacing] if column < len(row)]
            groups.extend(seq[i:i+cap] for i in range(0, len(seq), cap))
    assert sorted(x for group in groups for x in group) == list(range(N))
    assert len(groups) <= N/cap + spacing*comb(L, L//2)
    colors = defaultdict(list)
    for group in groups:
        for i, x in enumerate(group):
            for t, y in enumerate(group[i+1:], 1):
                colors[t, (i//t) % 2].append((x, y, len(group)))
    assert len(colors) <= 2*(cap-1)
    contributions = []
    for (t, _), pairs in colors.items():
        used = set()
        averaged = [[0.] * N for _ in words]
        observed = predicted = 0.
        for x, y, size in pairs:
            assert x not in used and y not in used
            used.update((x, y))
            assert sum(words[y])-sum(words[x]) == t*spacing
            weight = 2/(N*size)
            for z in (-1, 1):
                for i, a in ((x, 1), (y, z)):
                    for j, b in ((x, 1), (y, z)):
                        averaged[i][j] += weight*a*b/4
            observed += weight*sign_bias(words, effects, x, y)[0]
            predicted += 2*rho[x][y]/size
        close(observed, predicted)
        contributions.append(observed)
        for i, row in enumerate(averaged):
            singleton = 1/N-row[i]
            assert singleton >= 0.
            row[i] += singleton
            for j, entry in enumerate(row):
                close(entry, int(i == j)/N)
    uniform = sum(map(sum, rho))/N
    projection = sum(sum(rho[x][y] for x in group for y in group)/len(group)
                     for group in groups)
    close(projection, len(groups)/N + sum(contributions))
    assert projection >= uniform-TOL
    assert max(contributions) >= (uniform-len(groups)/N)/(2*(cap-1))-TOL
    return len(colors)


def residues():
    """Exhaust all legal charge transitions, including subtractions below zero."""
    count = negative = 0
    for D, h in product(range(1, 17), range(1, 10)):
        width = (D+h-1)//h
        seen = {}
        for start, bit, end in product(range(D), range(2), range(D)):
            discard = start+h*bit-end
            j, u = divmod(start, h)
            j_out, u_out = divmod(end, h)
            assert (u-discard) % h == u_out
            coarse, remainder = divmod(discard+u_out-u, h)
            assert remainder == 0 and j_out == j+bit-coarse
            assert 0 <= j_out < width
            assert seen.setdefault((u, discard), (u_out, coarse)) == (u_out, coarse)
            count += 1
            negative += discard < 0
    assert negative > 0
    return count, negative


def main():
    D = 8
    colors = 0
    for L in (2, 3, 4):
        words = list(product((0, 1), repeat=L))
        effects, rho = block(D, words)
        law, mean, limit = direct_errors(D, L)
        clean = sum(map(sum, rho))/len(words)
        close(clean, law[0])
        for spacing, cap in product((1, 2), (2, 3, 4)):
            colors += matchings(words, effects, rho, spacing, cap)
        if L == 4:
            x, y = 0, 0b1010
            bias, wrong = sign_bias(words, effects, x, y)
            close(bias, len(words)*rho[x][y])
            close(wrong, 0.)
            assert bias > 0.1
            print(f"Four slots: clean={clean:.8f}, mean errors={mean:.8f}, bound={limit:.8f}")
            print(f"0000 and 1010: bias={bias:.8f}, whole parity={wrong:.8f}")
    count, negative = residues()
    print(f"PASS: {colors} matchings, {count} transitions, {negative} negative discards")


if __name__ == "__main__":
    main()
