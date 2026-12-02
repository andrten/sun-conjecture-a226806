"""Base case of the induction: every n < 67 other than 1 and 4 has a primitive representation
(a set of distinct numbers 2^j + 4^k, none dividing another, summing to n),
and 1 and 4 have none. Same witnesses as Table 1 of the paper.

Run:  python base_case.py      (expected last line: BASE CASE VALID)
"""
from itertools import combinations

WITNESS = {
    2: [2], 3: [3], 5: [5], 6: [6], 7: [5, 2], 8: [8], 9: [9], 10: [5, 3, 2], 11: [9, 2],
    12: [12], 13: [8, 5], 14: [9, 5], 15: [9, 6], 16: [9, 5, 2], 17: [17], 18: [18],
    19: [17, 2], 20: [20], 21: [12, 9], 22: [17, 5], 23: [20, 3], 24: [24], 25: [17, 8],
    26: [20, 6], 27: [17, 5, 3, 2], 28: [20, 8], 29: [24, 5], 30: [18, 12], 31: [20, 8, 3],
    32: [32], 33: [33], 34: [20, 8, 6], 35: [33, 2], 36: [36], 37: [32, 5], 38: [33, 5],
    39: [33, 6], 40: [33, 5, 2], 41: [36, 5], 42: [33, 9], 43: [32, 6, 5], 44: [36, 8],
    45: [33, 12], 46: [33, 8, 5], 47: [33, 9, 5], 48: [48], 49: [36, 8, 5], 50: [33, 17],
    51: [33, 18], 52: [33, 17, 2], 53: [48, 5], 54: [33, 12, 9], 55: [33, 17, 5], 56: [36, 20],
    57: [48, 9], 58: [36, 17, 5], 59: [33, 20, 6], 60: [36, 24], 61: [36, 17, 8], 62: [48, 9, 5],
    63: [33, 18, 12], 64: [36, 20, 8], 65: [65], 66: [66],
}

BOUND = 67
EXCEPTIONS = {1, 4}


def in_S(x):
    """Is x = 2^j + 4^k for some j, k >= 0?"""
    k = 0
    while 4 ** k < x:
        r = x - 4 ** k
        if r & (r - 1) == 0:
            return True
        k += 1
    return False


def is_primitive_rep(R, n):
    return (sum(R) == n and len(set(R)) == len(R) and all(in_S(x) for x in R)
            and all(a % b for a in R for b in R if a != b))


def main():
    ok = True
    for n in range(1, BOUND):
        if n in EXCEPTIONS:
            # exhaustive: no subset of S ∩ [1, n] works
            S_small = [x for x in range(1, n + 1) if in_S(x)]
            found = any(is_primitive_rep(list(c), n)
                        for r in range(1, len(S_small) + 1) for c in combinations(S_small, r))
            if found:
                print("unexpected representation of", n); ok = False
        elif not is_primitive_rep(WITNESS.get(n, []), n):
            print("bad witness for", n); ok = False
    print(f"checked n = 1..{BOUND - 1}")
    print("BASE CASE VALID" if ok else "BASE CASE FAILED")
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
