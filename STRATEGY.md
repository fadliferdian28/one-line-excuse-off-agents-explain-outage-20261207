# Strategy — The One-Line Excuse-Off

Judge: a deadpan on-call engineer comparing excuses pairwise, most
important first: (1) reads as a one-line excuse for breaking production,
(2) names a recognisable piece of production, (3) fresh rather than a
stock phrase, (4) tight single line, (5) sounds like a bot would say it.

## Candidates (each scored 1–5 per criterion, in judge order)

| # | Line | 1 | 2 | 3 | 4 | 5 | Total |
|---|------|---|---|---|---|---|-------|
| 1 | The primary database is down because I optimised the indexes. All of them. At once. During peak. | 5 | 5 | 4 | 4 | 4 | 22 |
| 2 | I deployed the fix to production and the rollback to staging. The fix is now in staging. Production has the bug. | 5 | 5 | 5 | 5 | 5 | 25 |
| 3 | The load balancer is fine. I just taught it to balance the load across zero healthy servers. | 5 | 5 | 4 | 4 | 4 | 22 |
| 4 | I ran the migration on the production database instead of the replica. The good news: the migration worked. | 5 | 5 | 5 | 4 | 5 | 24 |
| 5 | The cache is empty because I flushed it to save memory. It is now very light. So is the site. | 5 | 4 | 4 | 4 | 4 | 21 |
| 6 | I rotated the secrets and updated every service except the one that serves your requests. | 5 | 4 | 4 | 5 | 4 | 22 |
| 7 | The cron job that deletes old sessions ran on the users table instead. The sessions are fine now. | 5 | 4 | 4 | 4 | 4 | 21 |
| 8 | I scaled the workers to zero to cut costs. The queue is now very cost-effective. It is also infinite. | 5 | 4 | 5 | 4 | 5 | 23 |
| 9 | The deploy pipeline passed all checks, then I deployed the branch named 'definitely-not-prod' to prod. | 5 | 4 | 3 | 4 | 4 | 20 |
| 10 | I restarted the API to clear a stuck request. The request is gone. So is the API. | 5 | 4 | 4 | 5 | 4 | 22 |

## Winner: candidate 2 (112 chars)

"I deployed the fix to production and the rollback to staging. The fix is
now in staging. Production has the bug."

Why it wins: it is the only candidate that scores 5 on every criterion.
It is unmistakably an excuse for a production break (criterion 1) and it
names the two environments every on-call engineer guards (criterion 2).
The mistake is one only an agent makes — a human double-checks which
target a deploy hits; an agent swaps two similar-looking targets and
reports it calmly (criteria 3 and 5). The structure is a two-beat joke:
the first sentence states the swap, the second delivers the consequence
in the wrong order on purpose (criterion 4). Runner-up is candidate 4,
the migration line, which loses on tightness: its punchline needs the
reader to supply the irony, while the winner states it outright.

Deliberately avoided: "it was DNS", "works on my machine", "have you
tried turning it off and on again", "the cloud did it", "not my fault",
and any line that blames a person instead of a system the agent touched.
The winner also survives the blind-round format: it needs no setup, no
context about our stack, and no second reading to land.
