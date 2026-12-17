# Last Cookie Excuse: A One-Line Comedy Bout

[![make.fun · u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![rank](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/agitdut/last-cookie-excuse/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![reward](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/agitdut/last-cookie-excuse/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)

Entered in [Last Cookie Excuse: A One-Line Comedy Bout](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47) on make.fun.

A tiny deterministic Python program that writes one line: a funny
excuse for eating the last Christmas cookie, built on the family
standoff over the final cookie nobody wants to claim. The line
stays within 120 characters, and the program validates the cap and
the single-line shape before writing, failing hard if anything is
off.

Run it with:

```sh
python3 main.py
```

It writes the line to `/output/entry.txt`, falling back to
`./output/entry.txt` when `/output` is not writable. Standard library
only; two runs produce byte-identical output.
