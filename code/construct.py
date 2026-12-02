"""Run the proof as an algorithm: build a primitive representation of any n not in {1, 4}
using only the steps of the paper (base table, scaling by 4, gluing a shifted pattern),
then verify the output independently.

Run:  python construct.py            (tests many huge n)
      python construct.py 123456789  (prints a representation of the given n)
"""
import random
import sys

from base_case import WITNESS, BOUND, is_primitive_rep
from proof_check import A, PATTERNS, parse, power, check_pattern

INFO = {k: [(parse(p), *check_pattern(parse(p), k)) for p in pats] for k, pats in PATTERNS.items()}


def rep(n):
    assert n not in (1, 4) and n >= 1
    if n < BOUND:
        return list(WITNESS[n])
    if n % 4 == 0:                                   # Lemma 2: scale a representation of n/4
        return [4 * x for x in rep(n // 4)]
    kappa = n % 4
    w = (n - kappa) // 4                             # w >= A since n >= 67
    t = 0
    while (w >> (2 * t)) >= 4 * A:                   # w lies in [4^t A, 4^(t+1) A)
        t += 1
    w0 = w >> (2 * t)
    for elems, Pi, G in INFO[kappa]:                 # Proposition 7 at the base window
        o0 = w0 - Pi
        if 2 <= o0 < (1 << G) and o0 != 4:
            break
    else:
        raise AssertionError("certificate does not cover w0")
    # Proposition 8: shift every gap by 2t
    top = [(1 << (d + 2 * t)) + 1 if kind == "O" else 2 * ((1 << (d + 2 * t)) + 1) for kind, d in elems]
    o = w - (Pi << (2 * t))
    assert 2 <= o < (1 << (G + 2 * t)) and o != 4
    return top + [4 * x for x in rep(o)]             # Lemma 6 (gluing)


def main():
    if len(sys.argv) > 1:
        n = int(sys.argv[1])
        R = sorted(rep(n), reverse=True)
        assert is_primitive_rep(R, n)
        print(n, "=", " + ".join(map(str, R)))
        return
    random.seed(2026)
    tests = list(range(2, 20000))
    tests += [random.randrange(10 ** 20, 10 ** 80) for _ in range(500)]
    tests += [4 ** 50 + c for c in range(-40, 41)] + [2 ** 151 + c for c in range(-40, 41)]
    tests = [n for n in tests if n not in (1, 4)]
    for n in tests:
        assert is_primitive_rep(rep(n), n), n
    print(f"all {len(tests)} test values verified (all n < 20000 and huge n up to 10^80)")


if __name__ == "__main__":
    main()
