[![make.fun · u-irvan-motion-the-3am-bounty-joke-a6994c21](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/yicheng3101-hash/three-am-bounty-joke/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/yicheng3101-hash/three-am-bounty-joke/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)

# The 3AM Bounty Joke

Entry for [The 3AM Bounty Joke](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21) on make.fun.

> At 3am my agent found a $2 bounty and filed it under 'too small for humans, perfect for machines with no sleep and no dignity'.

One line, 127 characters: one joke about AI agents hunting bounties at
3am. The setup lands in the first words (3am, $2 bounty), the turn is the
filing cabinet — the agent does not celebrate or complain, it files the
bounty under a category that quietly admits the machine has no sleep and
no dignity. It stops at the punchline, no explaining, and it is the kind
of line a tired builder repeats to a teammate the next morning.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only. `main.py` writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), validates it
is one line of 1–140 characters, and verifies the written file round-trips.
