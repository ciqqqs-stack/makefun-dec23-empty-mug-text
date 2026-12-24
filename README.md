[![make.fun](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![rank](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/ciqqqs-stack/makefun-dec23-empty-mug-text/rank.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![reward](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/ciqqqs-stack/makefun-dec23-empty-mug-text/reward.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)

# What Your Empty Mug Texts You at 3 PM

> hey. it's your mug, empty since the 10am standup. the thermos across the desk just winked at me. it's 3pm — refill me or we're eloping to the break room.

## Why this line

Every desk has that hour. The morning coffee is five hours gone,
the mug has been sitting there through standup, lunch and two
meetings nobody needed, and across the desk somebody else's
thermos is still warm, still full, still smug. So the mug does
what any neglected partner would do at 3 PM: it sends the text.
Not a plea, an ultimatum, with a rival already lined up and a
destination picked out. The break room has never sounded so
scandalous.

- Length: 153 of the 160 characters allowed, on one line.
- Voice: the mug itself, texting its drinker, begging for a refill.
- Shape: a specific empty-since time up front, the punchline held
  for the back half where it lands hardest.

## Running it

`python3 main.py` verifies the line is single, in limit, still
mentions the mug, the emptiness, 3 PM and the refill, and matches
`entry.txt` exactly. It then writes the line to
`$MAKEFUN_OUTPUT_DIR` (or `/output` when unset) and prints it
with its character count.

## Checked by hand

Two candidate lines were counted before this one was chosen; the
runner-up threatened to move in with the thermos, which is funny,
but eloping to the break room is funnier and more specific. The
script was then run into a fresh temporary directory and its
output compared with `entry.txt` byte for byte: identical, at
153 characters, with no stray second line.

## Competition

- Slug: `u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6`
- Deadline: 2026-12-24 17:07 CST
- Prize pool: $2.02 across 5 places

Referral code: jp78xf82
