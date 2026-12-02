# A proof of Z.-W. Sun's conjecture on primitive sums of 2^j + 4^k (OEIS A226806)

> **Status:** preprint, not yet peer reviewed. The proof is computer-assisted, but the finite
> parts are small enough to check by hand: a covering certificate of 33 patterns and a table of
> representations for n < 67. Independent verification is welcome. If you find a problem, please
> open an issue.

## Theorem

Every positive integer n other than 1 and 4 is a sum of distinct numbers of the form
2^j + 4^k (j, k ≥ 0), no one of which divides another.

This was conjectured by Zhi-Wei Sun in May 2023 ([OEIS A226806](https://oeis.org/A226806)).

Example: 1000000007 = 268435458 + 268435457 + 134217984 + 134217732 + 67110912 + 67109120 +
16809984 + 16793600 + 8650752 + 8454144 + 4259840 + 3145728 + 2359296.

## Idea of the proof

1. The set S = {2^j + 4^k} is closed under multiplication by 4. So if n works, 4n works.
2. For n not divisible by 4, write n = (a few large summands 2^d + 1 or 2(2^d + 1)) + 4m with m small.
   The small part can't interfere with the large summands by divisibility, because
   (2^a + 1) divides (2^b + 1) only when b/a is an odd integer.
3. Choosing those large summands is self-similar under n → 4n. So one finite check
   (33 patterns on the window [16, 64)) settles every n, and the induction needs only n < 67 as its base.

The full argument is in [`paper/a226806.pdf`](paper/a226806.pdf).

## Contents

| File | Purpose |
|---|---|
| `paper/a226806.tex` | The paper (LaTeX, amsart) |
| `paper/a226806.pdf` | Compiled paper |
| `code/proof_check.py` | Verifies the covering certificate (Proposition 7, Table 2) |
| `code/base_case.py` | Verifies the base case n < 67 (Table 1), and that 1 and 4 are exceptions |
| `code/construct.py` | Runs the proof as an algorithm on any n and verifies the output |

## Reproduce

Requires Python 3 and nothing else. Run from the `code/` folder:

```
python proof_check.py        # CERTIFICATE VALID
python base_case.py          # BASE CASE VALID
python construct.py          # all 20659 test values verified
python construct.py 12345    # prints a representation of 12345
```

## Acknowledgements

The argument and code were developed with the assistance of an AI system (Claude, Anthropic).

## License

Code: MIT (see `LICENSE`). Paper: CC BY 4.0 (see `LICENSE-paper`).
