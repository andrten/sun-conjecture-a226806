"""Covering certificate (Proposition 7 of the paper).

Top elements:  O_d = 2^d + 1  (d >= 2),   V_d = 2(2^d + 1)  (d odd).
A pattern is a set of top elements with pairwise distinct gaps d and max gap < 3 * min gap.
For a pattern P:  kappa = #O + 2 #V,  Pi = (sum of powers)/4  (power of O_d is 2^d, of V_d is 2^(d+1)),
G = min gap.

Claim: for kappa in {1, 2, 3}, every integer w in [A, 4A) = [16, 64) can be written as
w = Pi(P) + o with kappa(P) = kappa and o in [2, 2^G) minus {4}, using the patterns listed below
(the same list as Table 2 of the paper).

Run:  python proof_check.py      (expected last line: CERTIFICATE VALID)
"""

A = 16

PATTERNS = {
    1: ["O4", "O5", "O6", "O7"],
    2: ["O3 O5", "O4 O5", "V5", "O3 O6", "O4 O6", "O5 O6", "O3 O7", "O4 O7", "O5 O7", "O6 O7"],
    3: ["O5 V3", "O2 O4 O5", "O3 O4 O5", "O2 V5", "O3 V5", "O6 V3", "O4 V5", "O3 O4 O6",
        "O3 O5 O6", "O4 O5 O6", "O6 V5", "O7 V3", "O3 O4 O7", "O3 O5 O7", "O4 O5 O7", "O7 V5",
        "O3 O6 O7", "O4 O6 O7", "O5 O6 O7"],
}


def parse(pattern):
    """Return list of (kind, d) for a pattern string like 'O3 V5'."""
    return [(tok[0], int(tok[1:])) for tok in pattern.split()]


def value(kind, d):
    return (1 << d) + 1 if kind == "O" else 2 * ((1 << d) + 1)


def power(kind, d):
    return 1 << d if kind == "O" else 1 << (d + 1)


def in_S(x):
    """Is x = 2^j + 4^k for some j, k >= 0?"""
    k = 0
    while 4 ** k < x:
        r = x - 4 ** k
        if r & (r - 1) == 0:
            return True
        k += 1
    return False


def check_pattern(elems, kappa):
    for kind, d in elems:
        assert kind in "OV"
        assert (kind == "O" and d >= 2) or (kind == "V" and d % 2 == 1), (kind, d)
        assert in_S(value(kind, d))
    gaps = [d for _, d in elems]
    assert len(set(gaps)) == len(gaps), "gaps must be distinct"
    assert max(gaps) < 3 * min(gaps), "gap ratio condition"
    vals = [value(*e) for e in elems]
    assert all(a % b for a in vals for b in vals if a != b), "pattern must be primitive"
    assert sum(1 if k == "O" else 2 for k, _ in elems) == kappa
    pw = sum(power(*e) for e in elems)
    assert pw % 4 == 0
    return pw // 4, min(gaps)  # (Pi, G)


def main():
    ok = True
    for kappa, pats in PATTERNS.items():
        info = [check_pattern(parse(p), kappa) for p in pats]
        uncovered = []
        for w in range(A, 4 * A):
            if not any(2 <= w - Pi < (1 << G) and w - Pi != 4 for Pi, G in info):
                uncovered.append(w)
        print(f"kappa={kappa}: {len(pats)} patterns, uncovered w in [{A},{4*A}): {uncovered}")
        ok &= not uncovered
    print("CERTIFICATE VALID" if ok else "CERTIFICATE FAILED")
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
