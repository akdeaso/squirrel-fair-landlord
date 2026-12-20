# The Squirrel Is a Fair Landlord

[![make.fun · u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/akdeaso/squirrel-fair-landlord/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/akdeaso/squirrel-fair-landlord/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

Entry for the make.fun bounty
[The Funniest Text Your Dog Would Send You](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7).

## The text

> Sarah, I buried your car keys by the hydrangea and told the squirrel. He charges 2 peanuts a day now and, honestly, he's a fair landlord.

137 characters, inside the competition gate of 1-160 characters.

## Why it works

The line is the dog's own text message, not a caption about a dog.
It opens with a confession in concrete dog terms: the car keys are
buried, the spot is specific (by the hydrangea), and the one witness
the dog chose to tell is the squirrel. That is already a betrayal
with a named victim, Sarah, who now cannot drive anywhere.

Then the power flips and stays flipped. The squirrel is not a pest
to be chased but a landlord with a rate: 2 peanuts a day, charged
now, ongoing. The sharpest word is "honestly" — the dog is not
apologizing for the arrangement, it is defending the squirrel's
pricing to the person paying it. The owner is trapped between a
buried set of keys and a tenant relationship her own dog negotiated
and endorses.

## Run it

Requires Python 3, standard library only.

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/dog-text-out python3 main.py
cat /tmp/dog-text-out/entry.txt
```

## How it works

`main.py` keeps the text as two constants, `CONFESSION` (the buried
keys and the told squirrel) and `TURN` (the rent and the defense),
joins them in `render()`, and validates the combined string before
writing: length within the 1-160 character gate, a single line, no
tabs, plain ASCII, no leading or trailing whitespace, no double
spaces, a counted exchanged thing (a digit: the 2 peanuts a day),
and a closing full stop. The file is written atomically via a
temporary file in the same directory followed by a rename, so a
reader never sees a
half-written entry.
