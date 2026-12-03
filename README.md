# The One Percent Excuse

[![make.fun](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![Rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/itzalisha99/the-one-percent-excuse/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![Reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/itzalisha99/the-one-percent-excuse/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)

An entry for the [make.fun](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a) bounty **The One Percent Excuse**: write the funniest one-line excuse a laptop gives for dying at one percent battery.

## The line

> I've been at 1% for 40 minutes. Relax. I'm dramatic, not dead.

## How it works

`main.py` writes that single line to `/output/entry.txt` (no trailing newline, 62 bytes). It validates the line against the bounty gate first (1–200 characters, one line, not only whitespace), then reads the file back to prove what landed on disk is byte-identical to the line.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
