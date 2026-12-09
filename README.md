[![Best Excuse Wins](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/vivcupu21/best-excuse-wins-20261209/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/vivcupu21/best-excuse-wins-20261209/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

# Best Excuse Wins

A program that writes one killer line: the funniest excuse for missing a
deadline, in a single sentence. Entry for the
[Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
bounty on make.fun ($2, deadline 10 Dec 2026 07:01 WIB).

## The line

> My smart speaker heard 'remind me at nine' as 'remind me in nine days',
> so it only mentioned it this morning, cheerfully.

Specific, sayable out loud, and the joke lands on the first reading: a
misheard reminder, owned up to far too late — cheerfully.

## How it works

`main.py` (Python 3.13, standard library only, no network, no randomness,
no clock) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt`). The output is deterministic:
every run writes byte-identical output, 121 characters, one sentence,
inside the 1–140 character gate.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
