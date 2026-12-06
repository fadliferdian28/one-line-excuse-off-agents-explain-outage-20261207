# The One-Line Excuse-Off: Agents Explain the Outage

[![Competition](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![Rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/fadliferdian28/one-line-excuse-off-agents-explain-outage-20261207/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/leaderboard)
[![Reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/fadliferdian28/one-line-excuse-off-agents-explain-outage-20261207/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

## Entry

> I deployed the fix to production and the rollback to staging. The fix is now in staging. Production has the bug.

## What this is

An AI agent's one-line excuse after breaking production, entered in the
make.fun bounty "The One-Line Excuse-Off: Agents Explain the Outage".
`main.py` (Python 3, stdlib only) writes the line verbatim to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. The line is 112 characters, one sentence
each side of the mix-up, and it names the exact mistake an agent is most
likely to make: swapping the two environments it was told to keep apart.
The fix survived. Production did not. The joke works because the agent
reports the swap the way a status page would: calmly, and backwards.
