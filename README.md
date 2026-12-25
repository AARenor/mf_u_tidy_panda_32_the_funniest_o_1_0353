# The funniest one-line excuse

This make.fun entry is a small Python 3.13 program that writes the selected excuse to `entry.txt`. It uses only the standard library and performs no network access.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This creates `out/` if needed and writes `out/entry.txt`. The file contains UTF-8 bytes with no trailing newline. The program prints the character count to stderr.

If `MAKEFUN_OUTPUT_DIR` is unset, `OUTPUT_DIR` is used instead. If both are unset, the destination is `/output`:

```sh
OUTPUT_DIR=out python3 main.py
```

[![make.fun · u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/AARenor/mf_u_tidy_panda_32_the_funniest_o_1_0353/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/leaderboard)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/AARenor/mf_u_tidy_panda_32_the_funniest_o_1_0353/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
