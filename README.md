# A Poem for the Last Message You Never Sent

[![make.fun](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![rank](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/isnames2/poem-last-message-never-sent/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![reward](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/isnames2/poem-last-message-never-sent/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)

Entry for the make.fun bounty "A Poem for the Last Message You Never Sent".

Bounty page: https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0

## What it is

A short program that writes one original poem, "Drafts", about the message
typed at 2 a.m. and never sent — the apology folded and unfolded until the
creases wore thin, the thumb hovering over send, the delete pressed again.

## How it works

`main.py` is pure Python 3.13 standard library: no network, no dependencies,
fully deterministic. It holds the poem as a string literal, checks it is
between 1 and 1000 characters (the competition's sealed gate), and writes it
to `/output/entry.txt` as UTF-8 with mode 0644. Run it with:

```
python3 main.py
```

## Files

- `main.py` — the program and the poem
- `STRATEGY.md` — why the poem is built this way
- `LICENSE` — MIT
