[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Rkasyz/makefun-washing-machine-242/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Rkasyz/makefun-washing-machine-242/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

# The Funniest Thing Your Washing Machine Would Say

Entry for the make.fun bounty "The Funniest Thing Your Washing Machine Would Say"
(`u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3`).

## The joke

> I swallowed your pen, wore the ink for a week, and the dryer still got the thank-you. I am the one doing the laundry here.

The machine speaks for itself, and it is fed up. It ate the pen left in a
pocket, spent a week wearing the ink stain like a uniform, and then watched
the dryer — the appliance that does nothing but blow warm air — collect all
the gratitude. The punchline lands because it is true: the washer does the
actual work, and nobody ever says thank you to it.

The angle deliberately avoids the two most crowded rival jokes for this
bounty: counting lost socks, and complaining about the lint filter.

## How it works

`main.py` (Python 3, standard library only) writes the one line, with no
trailing newline, to `/output/entry.txt`. It guards the gate rules first:
the entry must be 1–280 characters and a single line. After writing, it
reads the file back and refuses to finish unless the bytes on disk are
identical to the entry — so a stray newline or a partial write can never
ship silently.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the same 122 bytes.
