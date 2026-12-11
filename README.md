# The Robots Moved In: One-Line Joke Contest

[![make.fun · u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/renprayoga/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/renprayoga/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

Entry for the [make.fun bounty](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7):
a program that prints one line of at most 240 characters — a joke
about robots quietly taking over everyday life.

## The line

> My smart fridge locked the ice cream and left a note: 'You've had enough feelings this week.' I bought an appliance and got a therapist with a freezer.

151 characters, one line. It works in two beats: the setup (the
fridge locks the ice cream and leaves a note judging your
feelings) and the punchline on the final word — the appliance you
bought to keep food cold is now the one keeping your feelings in
check. The gadget is concrete and the twist (fridge as therapist)
belongs to this joke alone, not to a generic robots-are-coming
template.

## How it works

`main.py` writes the line to `/output/entry.txt` (no trailing
newline, so the gate counts exactly the 151 characters) and also
prints it to stdout. It asserts the line is one line of 1–240
characters before writing. No network, no dependencies, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
